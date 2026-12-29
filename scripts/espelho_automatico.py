#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Espelho automatico deterministico do pacote de continuidade do MegaMan
(IF-20261228-010).

100% stdlib, sem IA e sem chamada a LLM. Le a fonte estavel (repositorio
privado NMarlon/MegaMan-Estado, GitHub Releases com tag pacote-AAAA-MM-DD e os
assets pacote-continuidade-megaman-AAAA-MM-DD.zip + sha256.txt), baixa o zip
para .part e renomeia, confere o sha256 contra o sha256.txt, extrai e verifica
com as MESMAS funcoes de scripts/espelhar-pacote-continuidade.py.

Nunca imprime, loga ou grava token nem URL assinada. Log local (append JSONL +
ultimo.json) em log_dir com os campos ts, status, release, data, zip_sha256,
arquivos, bytes, motivo.

Uso:
  python scripts/espelho_automatico.py --once [--config <json>] [--dry-run]

Exit codes:
  0  ok | ja_espelhado | sem_token | sem_release | dry_run
  1  falha | falha_hash (rede/API/hash/verificacao) - rastro no log para o
     vigia/gestor ler; o script NAO chama IA.
"""

import argparse
import datetime
import importlib.util
import json
import os
import re
import shutil
import sys
import tempfile
import urllib.error
import urllib.request
import zipfile

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
CONFIG_PADRAO = os.path.join(AQUI, "espelho-automatico.json")
LOG_DIR_PADRAO = os.path.join(RAIZ, "logs", "espelho-automatico")

API_BASE = "https://api.github.com"
TAG_RE = re.compile(r"^pacote-(\d{4}-\d{2}-\d{2})$")
HEX64_RE = re.compile(r"^[0-9a-fA-F]{64}$")
USER_AGENT = "espelho-automatico-2gestor"

CAMPOS_LOG = ("ts", "status", "release", "data", "zip_sha256", "arquivos", "bytes", "motivo")


def _carregar_modulo_espelho():
    caminho = os.path.join(AQUI, "espelhar-pacote-continuidade.py")
    spec = importlib.util.spec_from_file_location("espelhar_pacote_continuidade", caminho)
    if spec is None or spec.loader is None:
        raise RuntimeError("nao consegui carregar espelhar-pacote-continuidade.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ESPELHO = _carregar_modulo_espelho()


# --------------------------------------------------------------------------- #
# Config, token e log
# --------------------------------------------------------------------------- #

def carregar_config(caminho):
    """Le o JSON de config (sem segredo). Retorna (cfg, None) ou (None, motivo)."""
    try:
        with open(caminho, "r", encoding="utf-8") as f:
            cfg = json.load(f)
    except FileNotFoundError:
        return None, "config_ausente"
    except Exception:  # noqa: BLE001 - nunca vazar conteudo/caminho sensivel
        return None, "config_invalida"
    if not isinstance(cfg, dict):
        return None, "config_invalida"
    return cfg, None


def ler_token(caminho):
    """Le o token do arquivo fora do git. Retorna str ou None. Nunca loga."""
    if not isinstance(caminho, str) or not caminho:
        return None
    try:
        with open(caminho, "r", encoding="utf-8") as f:
            token = f.read().strip()
    except OSError:
        return None
    return token or None


def agora_iso():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def montar_registro(status, release=None, data=None, zip_sha256=None,
                    arquivos=None, bytes_=None, motivo=None):
    return {
        "ts": agora_iso(),
        "status": status,
        "release": release,
        "data": data,
        "zip_sha256": zip_sha256,
        "arquivos": arquivos,
        "bytes": bytes_,
        "motivo": motivo,
    }


def gravar_log(log_dir, registro):
    """Append JSONL + ultimo.json atomico. Log sempre escrito (fora dry-run)."""
    os.makedirs(log_dir, exist_ok=True)
    jsonl = os.path.join(log_dir, "espelho-automatico.jsonl")
    ultimo = os.path.join(log_dir, "ultimo.json")
    linha = json.dumps(registro, ensure_ascii=False)
    with open(jsonl, "a", encoding="utf-8") as f:
        f.write(linha + "\n")
    tmp = ultimo + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(registro, f, ensure_ascii=False, indent=2)
        f.write("\n")
    os.replace(tmp, ultimo)


# --------------------------------------------------------------------------- #
# GitHub API + selecao de release + sha256.txt (funcoes puras testaveis)
# --------------------------------------------------------------------------- #

def _parse_iso(valor):
    if not isinstance(valor, str) or not valor.strip():
        return None
    texto = valor.strip()
    if texto.endswith("Z"):
        texto = texto[:-1] + "+00:00"
    try:
        dt = datetime.datetime.fromisoformat(texto)
    except ValueError:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=datetime.timezone.utc)
    return dt.astimezone(datetime.timezone.utc)


def selecionar_release(releases):
    """Escolhe a release mais recente por created_at/published_at (ISO desc)
    cuja tag case ^pacote-(AAAA-MM-DD)$ e que tenha os dois assets
    (pacote-continuidade-megaman-<data>.zip e sha256.txt).

    Retorna dict {release, data, zip_name, zip_url, sha_url} ou None.
    """
    if not isinstance(releases, list):
        return None
    candidatas = []
    for rel in releases:
        if not isinstance(rel, dict) or rel.get("draft"):
            continue
        tag = rel.get("tag_name")
        if not isinstance(tag, str):
            continue
        m = TAG_RE.match(tag)
        if not m:
            continue
        data = m.group(1)
        zip_name = "pacote-continuidade-megaman-%s.zip" % data
        zip_asset = None
        sha_asset = None
        assets = rel.get("assets")
        if not isinstance(assets, list):
            continue
        for asset in assets:
            if not isinstance(asset, dict):
                continue
            nome = asset.get("name")
            if nome == zip_name and zip_asset is None:
                zip_asset = asset
            elif nome == "sha256.txt" and sha_asset is None:
                sha_asset = asset
        if zip_asset is None or sha_asset is None:
            continue
        zip_url = zip_asset.get("url")
        sha_url = sha_asset.get("url")
        if not isinstance(zip_url, str) or not zip_url or not isinstance(sha_url, str) or not sha_url:
            continue
        marcos = [t for t in (_parse_iso(rel.get("created_at")), _parse_iso(rel.get("published_at"))) if t is not None]
        if marcos:
            ts = max(marcos)
        else:
            ts = datetime.datetime.min.replace(tzinfo=datetime.timezone.utc)
        candidatas.append((ts, data, {
            "release": tag,
            "data": data,
            "zip_name": zip_name,
            "zip_url": zip_url,
            "sha_url": sha_url,
        }))
    if not candidatas:
        return None
    candidatas.sort(key=lambda item: (item[0], item[1]), reverse=True)
    return candidatas[0][2]


def parse_sha256_txt(texto, zip_name):
    """Le a linha '<64 hex>  <nome do zip>' e devolve o hash em minusculas."""
    if not isinstance(texto, str):
        return None
    for linha in texto.splitlines():
        linha = linha.strip()
        if not linha:
            continue
        partes = linha.split(None, 1)
        if len(partes) != 2:
            continue
        digest, nome = partes[0], partes[1].strip()
        if nome.startswith("*"):
            nome = nome[1:].strip()
        if not HEX64_RE.match(digest):
            continue
        if nome.replace("\\", "/").split("/")[-1] != zip_name:
            continue
        return digest.lower()
    return None


def _headers(token, aceite):
    return {
        "Authorization": "Bearer " + token,
        "User-Agent": USER_AGENT,
        "Accept": aceite,
        "X-GitHub-Api-Version": "2022-11-28",
    }


def api_listar_releases(repositorio, token):
    """GET /repos/<repo>/releases?per_page=20. Retorna {ok, data} ou {ok:False, erro}."""
    url = "%s/repos/%s/releases?per_page=20" % (API_BASE, repositorio)
    req = urllib.request.Request(url, headers=_headers(token, "application/vnd.github+json"))
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            dados = json.loads(resp.read().decode("utf-8"))
        return {"ok": True, "data": dados}
    except urllib.error.HTTPError as exc:
        # Nao usar str(exc): pode carregar URL/ detalhe sensivel.
        return {"ok": False, "erro": "api_http_%s" % exc.code}
    except Exception:  # noqa: BLE001
        return {"ok": False, "erro": "api_rede"}


def baixar_asset(url, destino, token):
    """Baixa um asset autenticado via download() do espelhar (usa .part + replace).
    Nunca ecoa a URL. Retorna {bytes, sha256} ou {error, ...}.
    """
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    return ESPELHO.download(
        url,
        destino,
        headers={
            "Authorization": "Bearer " + token,
            "Accept": "application/octet-stream",
            "User-Agent": USER_AGENT,
        },
    )


def _motivo_download(res, prefixo):
    err = res.get("error") if isinstance(res, dict) else None
    if err == "http_error":
        return "%s_http_%s" % (prefixo, res.get("http_status"))
    return "%s_rede" % prefixo


# --------------------------------------------------------------------------- #
# Fluxo principal
# --------------------------------------------------------------------------- #

def rodar(config, erro_config=None, dry_run=False, log_dir_fallback=None):
    """Executa um ciclo. Retorna (registro, exit_code). Grava log fora dry-run."""
    log_dir = LOG_DIR_PADRAO
    if isinstance(config, dict) and isinstance(config.get("log_dir"), str) and config.get("log_dir"):
        log_dir = config["log_dir"]
    elif log_dir_fallback:
        log_dir = log_dir_fallback

    def finalizar(registro, codigo):
        if not dry_run:
            gravar_log(log_dir, registro)
        return registro, codigo

    if config is None:
        return finalizar(montar_registro("sem_token", motivo=erro_config or "config_ausente"), 0)

    token = ler_token(config.get("token_file"))
    if not token:
        return finalizar(montar_registro("sem_token", motivo="token_ausente"), 0)

    repositorio = config.get("repositorio")
    espelho_dir = config.get("espelho_dir")
    if not isinstance(repositorio, str) or not repositorio.strip() or "/" not in repositorio:
        return finalizar(montar_registro("sem_release", motivo="config_sem_repositorio"), 0)
    if not isinstance(espelho_dir, str) or not espelho_dir.strip():
        return finalizar(montar_registro("sem_release", motivo="config_sem_espelho_dir"), 0)
    repositorio = repositorio.strip()

    resposta = api_listar_releases(repositorio, token)
    if not resposta.get("ok"):
        return finalizar(montar_registro("falha", motivo=resposta.get("erro") or "api_falhou"), 1)

    sel = selecionar_release(resposta.get("data"))
    if sel is None:
        return finalizar(montar_registro("sem_release", motivo="nenhuma_release_valida"), 0)

    release = sel["release"]
    data = sel["data"]
    zip_name = sel["zip_name"]
    zip_path = os.path.join(espelho_dir, zip_name)
    dest_root = os.path.join(espelho_dir, "pacote-continuidade-megaman-%s" % data)

    # sha256.txt vai para um tmp e morre no fim.
    with tempfile.TemporaryDirectory(prefix="espelho-sha-") as tmpdir:
        sha_path = os.path.join(tmpdir, "sha256.txt")
        baixou_sha = baixar_asset(sel["sha_url"], sha_path, token)
        if not isinstance(baixou_sha, dict) or "error" in baixou_sha:
            motivo = _motivo_download(baixou_sha, "download_sha256")
            return finalizar(montar_registro("falha", release=release, data=data, motivo=motivo), 1)
        try:
            with open(sha_path, "r", encoding="utf-8", errors="replace") as f:
                texto_sha = f.read()
        except OSError:
            return finalizar(montar_registro("falha", release=release, data=data,
                                             motivo="sha256_txt_ilegivel"), 1)

    esperado = parse_sha256_txt(texto_sha, zip_name)
    if not esperado:
        return finalizar(montar_registro("falha", release=release, data=data,
                                         motivo="sha256_txt_invalido"), 1)

    # Idempotencia: pasta extraida existe E zip local confere com o sha256 do asset.
    if os.path.isdir(dest_root) and os.path.isfile(zip_path):
        try:
            sha_local = ESPELHO.sha256_file(zip_path)
        except OSError:
            sha_local = None
        if sha_local == esperado:
            arquivos = None
            total_bytes = None
            try:
                arquivos, total_bytes = ESPELHO.tree_stats(dest_root)
            except OSError:
                pass
            return finalizar(montar_registro("ja_espelhado", release=release, data=data,
                                             zip_sha256=esperado, arquivos=arquivos,
                                             bytes_=total_bytes), 0)

    if dry_run:
        return montar_registro("dry_run", release=release, data=data, zip_sha256=esperado,
                               motivo="baixaria_extrairia_verificaria"), 0

    os.makedirs(espelho_dir, exist_ok=True)

    # Reaproveita zip local integro (ex.: tentativa anterior falhou na verificacao).
    zip_sha256 = None
    if os.path.isfile(zip_path):
        try:
            if ESPELHO.sha256_file(zip_path) == esperado:
                zip_sha256 = esperado
        except OSError:
            zip_sha256 = None

    baixou_zip = False
    if zip_sha256 is None:
        baixou = baixar_asset(sel["zip_url"], zip_path, token)
        if not isinstance(baixou, dict) or "error" in baixou:
            motivo = _motivo_download(baixou, "download_zip")
            return finalizar(montar_registro("falha", release=release, data=data, motivo=motivo), 1)
        baixou_zip = True
        try:
            zip_sha256 = ESPELHO.sha256_file(zip_path)
        except OSError:
            return finalizar(montar_registro("falha", release=release, data=data,
                                             motivo="zip_ilegivel"), 1)

    if zip_sha256 != esperado:
        if baixou_zip:
            try:
                os.remove(zip_path)
            except OSError:
                pass
        return finalizar(montar_registro("falha_hash", release=release, data=data,
                                         zip_sha256=zip_sha256, motivo="hash_divergente"), 1)

    # Extrai/verifica com as funcoes do espelhar-pacote-continuidade.py.
    dest_existia = os.path.isdir(dest_root)
    try:
        with zipfile.ZipFile(zip_path) as zf:
            infos = [i for i in zf.infolist() if not i.is_dir()]
            expected_files = len(infos)
            expected_bytes = sum(i.file_size for i in infos)
        resultado = ESPELHO.verificar_pacote(zip_path, dest_root, expected_files, expected_bytes)
    except Exception as exc:  # noqa: BLE001 - zip invalido ou erro de extracao
        if baixou_zip and os.path.isfile(zip_path):
            try:
                os.remove(zip_path)
            except OSError:
                pass
        if not dest_existia and os.path.isdir(dest_root):
            shutil.rmtree(dest_root, ignore_errors=True)
        motivo = "zip_invalido" if isinstance(exc, zipfile.BadZipFile) else "erro_extracao"
        return finalizar(montar_registro("falha", release=release, data=data,
                                         zip_sha256=zip_sha256, motivo=motivo), 1)

    extracao = resultado.get("extraction") or {}
    arquivos = extracao.get("files_on_disk")
    total_bytes = extracao.get("bytes_on_disk")
    if not resultado.get("ok"):
        if not dest_existia and os.path.isdir(dest_root):
            shutil.rmtree(dest_root, ignore_errors=True)
        return finalizar(montar_registro("falha", release=release, data=data,
                                         zip_sha256=zip_sha256, arquivos=arquivos,
                                         bytes_=total_bytes, motivo="verificacao_falhou"), 1)

    return finalizar(montar_registro("ok", release=release, data=data,
                                     zip_sha256=zip_sha256, arquivos=arquivos,
                                     bytes_=total_bytes), 0)


def parse_args(argv=None):
    ap = argparse.ArgumentParser(
        description="Espelho automatico deterministico do pacote de continuidade do MegaMan."
    )
    ap.add_argument("--once", action="store_true", help="executa um ciclo (padrao)")
    ap.add_argument("--config", default=CONFIG_PADRAO, help="caminho do JSON de configuracao")
    ap.add_argument("--dry-run", action="store_true",
                    help="consulta a fonte e informa o que faria; nao baixa, nao extrai, nao grava log")
    return ap.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    cfg, erro = carregar_config(args.config)
    try:
        registro, codigo = rodar(cfg, erro_config=erro, dry_run=args.dry_run)
    except Exception as exc:  # noqa: BLE001 - nunca vazar token/URL; deixa rastro
        registro = montar_registro("falha", motivo="erro_%s" % type(exc).__name__)
        log_dir = LOG_DIR_PADRAO
        if isinstance(cfg, dict) and isinstance(cfg.get("log_dir"), str) and cfg.get("log_dir"):
            log_dir = cfg["log_dir"]
        if not args.dry_run:
            try:
                gravar_log(log_dir, registro)
            except Exception:  # noqa: BLE001
                pass
        codigo = 1
    print(json.dumps(registro, ensure_ascii=False, indent=2))
    return codigo


if __name__ == "__main__":
    sys.exit(main())
