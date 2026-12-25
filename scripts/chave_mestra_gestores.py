#!/usr/bin/env python3
"""Chave-mestra (API_SERVER_KEY unica) para os perfis de gestor do Hermes.

Decisao do NMarlon em 2026-12-25 (IF-20261225-001): a credencial do perfil
`default` (`<hermes-home>\\.env`, API_SERVER_KEY) e a chave-mestra; o mesmo valor
e gravado no `.env` de cada perfil de gestor. Perda de isolamento entre perfis
aceita (rede privada Tailscale). O gateway nao precisa de restart (o `.env` e
relido por bytes a quente).

Subcomandos:
  verificar [--perfil <nome>]... [--json]   somente leitura
  aplicar   [--perfil <nome>]... [--json]   grava a mestra nos perfis (atomico)

Defaults:
  --hermes-home  %LOCALAPPDATA%\\hermes (env HERMES_HOME tem prioridade)
  --perfil       os 11 perfis de gestor (PERFIS_GESTOR), na ordem da constante

Nunca imprime a chave (nem trecho): a saida usa apenas sha256-12 e len.
Exit codes: 0 ok · 2 divergencia/perfil ausente · 1 erro de uso/ambiente.
"""
from __future__ import annotations

import argparse
import codecs
import hashlib
import json
import os
import re
import stat
import sys
import tempfile
from typing import Any

PERFIS_GESTOR = [
    "jessica-p03",
    "techfinder-p04",
    "painel-p05",
    "ctm-p06",
    "pdf-tts",
    "matematico",
    "filefuse",
    "researcher",
    "macrohard-p16",
    "plusplus-p17",
    "curriculos-p18",
]

# Nunca tocados pelo aplicar (mesmo se pedidos por --perfil).
PROTEGIDOS = {"default", "fiscal", "manager-developer-hermes", "p05-painel"}

_RE_PERFIL = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}")
_RE_LINHA = re.compile(r"^(\s*(?:export\s+)?)API_SERVER_KEY\s*=.*$")


class Falha(Exception):
    """Erro de uso/ambiente: exit 1."""


def caminho_padrao_hermes_home() -> str:
    env = os.environ.get("HERMES_HOME")
    if env:
        return env
    local = os.environ.get("LOCALAPPDATA")
    if local:
        return os.path.join(local, "hermes")
    return os.path.join(os.path.expanduser("~"), "AppData", "Local", "hermes")


def hash12(valor: str | None) -> str | None:
    if not valor:
        return None
    return hashlib.sha256(valor.encode("utf-8")).hexdigest()[:12]


def _split_ending(linha: str) -> tuple[str, str]:
    if linha.endswith("\r\n"):
        return linha[:-2], "\r\n"
    if linha.endswith("\n"):
        return linha[:-1], "\n"
    if linha.endswith("\r"):
        return linha[:-1], "\r"
    return linha, ""


def extrair_chave(raw: bytes) -> str | None:
    """Le API_SERVER_KEY do bytes de um .env. Devolve o valor ou None."""
    corpo = raw[3:] if raw.startswith(codecs.BOM_UTF8) else raw
    texto = corpo.decode("utf-8", errors="surrogateescape")
    chave: str | None = None
    for linha in texto.splitlines():
        body, _end = _split_ending(linha)
        m = re.match(r"^\s*(?:export\s+)?API_SERVER_KEY\s*=\s*(.*)$", body)
        if not m:
            continue
        valor = m.group(1).strip()
        if len(valor) >= 2 and valor[0] == valor[-1] and valor[0] in ("'", '"'):
            valor = valor[1:-1].strip()
        if valor:
            chave = valor
    return chave


def ler_arquivo(path: str, rotulo: str) -> bytes:
    try:
        with open(path, "rb") as fh:
            return fh.read()
    except OSError as exc:
        raise Falha(f"{rotulo}: nao consegui ler arquivo ({type(exc).__name__})") from None


def ler_mestra(hermes_home: str) -> str:
    env_path = os.path.join(hermes_home, ".env")
    if not os.path.isfile(env_path):
        raise Falha(f"chave mestra ausente: {env_path} nao encontrado")
    chave = extrair_chave(ler_arquivo(env_path, "chave mestra"))
    if not chave or len(chave) < 16:
        raise Falha(f"chave mestra ausente ou invalida (<16 chars) em {env_path}")
    return chave


def validar_perfil(nome: str) -> str:
    if not nome or not _RE_PERFIL.fullmatch(nome):
        raise Falha(f"nome de perfil invalido: {str(nome)[:80]!r}")
    return nome


def estado_verificacao(hermes_home: str, perfil: str, mestra: str) -> dict[str, Any]:
    pasta = os.path.join(hermes_home, "profiles", perfil)
    if not os.path.isdir(pasta):
        return {"nome": perfil, "status": "perfil_ausente", "sha256_12": None, "len": 0}
    env_path = os.path.join(pasta, ".env")
    if not os.path.isfile(env_path):
        return {"nome": perfil, "status": "arquivo_ausente", "sha256_12": None, "len": 0}
    chave = extrair_chave(ler_arquivo(env_path, f"perfil {perfil}"))
    if not chave or len(chave) < 16:
        return {
            "nome": perfil,
            "status": "ausente",
            "sha256_12": hash12(chave),
            "len": len(chave) if chave else 0,
        }
    status = "ok" if chave == mestra else "diferente"
    return {"nome": perfil, "status": status, "sha256_12": hash12(chave), "len": len(chave)}


def reescrever_env(raw: bytes, mestra: str) -> bytes:
    """Troca/acrescenta API_SERVER_KEY preservando o resto, EOL dominante e UTF-8."""
    bom = raw.startswith(codecs.BOM_UTF8)
    corpo = raw[3:] if bom else raw
    texto = corpo.decode("utf-8", errors="surrogateescape")
    crlf = texto.count("\r\n")
    lf = texto.count("\n") - crlf
    eol = "\r\n" if crlf > lf else "\n"
    achou = False
    novas: list[str] = []
    for linha in texto.splitlines(keepends=True):
        body, end = _split_ending(linha)
        m = _RE_LINHA.match(body)
        if m:
            achou = True
            novas.append(f"{m.group(1)}API_SERVER_KEY={mestra}{end}")
        else:
            novas.append(linha)
    if not achou:
        s = "".join(novas)
        if s and not s.endswith(("\n", "\r")):
            s += eol
        s += f"API_SERVER_KEY={mestra}{eol}"
        novas = [s]
    dados = "".join(novas).encode("utf-8", errors="surrogateescape")
    if bom:
        dados = codecs.BOM_UTF8 + dados
    return dados


def gravar_atomico(path: str, dados: bytes, modo: int | None) -> None:
    pasta = os.path.dirname(path) or "."
    fd, tmp = tempfile.mkstemp(prefix=".env.tmp.", dir=pasta)
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(dados)
            fh.flush()
            os.fsync(fh.fileno())
        if modo is not None:
            try:
                os.chmod(tmp, modo)
            except OSError:
                pass
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def aplicar_perfil(hermes_home: str, perfil: str, mestra: str) -> dict[str, Any]:
    pasta = os.path.join(hermes_home, "profiles", perfil)
    if not os.path.isdir(pasta):
        return {
            "nome": perfil,
            "status": "perfil_ausente",
            "antes": {"sha256_12": None, "len": 0},
            "depois": {"sha256_12": None, "len": 0},
        }
    env_path = os.path.join(pasta, ".env")
    if os.path.isfile(env_path):
        raw = ler_arquivo(env_path, f"perfil {perfil}")
        modo: int | None = stat.S_IMODE(os.stat(env_path).st_mode)
    else:
        raw = b""
        modo = 0o600
    antes_chave = extrair_chave(raw)
    antes = {
        "sha256_12": hash12(antes_chave),
        "len": len(antes_chave) if antes_chave else 0,
    }
    novo = reescrever_env(raw, mestra)
    try:
        if novo != raw:
            gravar_atomico(env_path, novo, modo)
    except OSError as exc:
        raise Falha(f"perfil {perfil}: falha ao gravar .env ({type(exc).__name__})") from None
    depois_chave = extrair_chave(novo)
    return {
        "nome": perfil,
        "status": "ok" if depois_chave == mestra else "diferente",
        "antes": antes,
        "depois": {
            "sha256_12": hash12(depois_chave),
            "len": len(depois_chave) if depois_chave else 0,
        },
    }


def perfis_selecionados(args: argparse.Namespace) -> list[str]:
    brutos = list(args.perfis) if args.perfis else list(PERFIS_GESTOR)
    vistos: set[str] = set()
    saida: list[str] = []
    for nome in brutos:
        validar_perfil(nome)
        if nome in vistos:
            continue
        vistos.add(nome)
        saida.append(nome)
    return saida


def _fmt_hash_len(d: dict[str, Any]) -> str:
    return f"{d.get('sha256_12') or '-'}/{int(d.get('len') or 0)}"


def cmd_verificar(args: argparse.Namespace) -> int:
    hermes_home = args.hermes_home or caminho_padrao_hermes_home()
    mestra = ler_mestra(hermes_home)
    perfis = perfis_selecionados(args)
    resultados = [estado_verificacao(hermes_home, p, mestra) for p in perfis]
    if args.json:
        print(
            json.dumps(
                {
                    "acao": "verificar",
                    "mestra": {"sha256_12": hash12(mestra), "len": len(mestra)},
                    "perfis": resultados,
                },
                ensure_ascii=False,
            )
        )
    else:
        for r in resultados:
            print(
                f"{r['nome']} status={r['status']} "
                f"sha256_12={r['sha256_12'] or '-'} len={r['len']}"
            )
    return 0 if all(r["status"] == "ok" for r in resultados) else 2


def cmd_aplicar(args: argparse.Namespace) -> int:
    hermes_home = args.hermes_home or caminho_padrao_hermes_home()
    mestra = ler_mestra(hermes_home)
    perfis = perfis_selecionados(args)
    protegidos = [p for p in perfis if p in PROTEGIDOS]
    if protegidos:
        raise Falha(
            "recusado: perfil protegido nao pode ser alterado: " + ", ".join(protegidos)
        )
    resultados = [aplicar_perfil(hermes_home, p, mestra) for p in perfis]
    if args.json:
        print(
            json.dumps(
                {
                    "acao": "aplicar",
                    "mestra": {"sha256_12": hash12(mestra), "len": len(mestra)},
                    "perfis": resultados,
                },
                ensure_ascii=False,
            )
        )
    else:
        for r in resultados:
            print(
                f"{r['nome']} status={r['status']} "
                f"antes={_fmt_hash_len(r['antes'])} depois={_fmt_hash_len(r['depois'])}"
            )
    if any(r["status"] == "perfil_ausente" for r in resultados):
        return 2
    return 0 if all(r["status"] == "ok" for r in resultados) else 2


def adicionar_comuns(parser: argparse.ArgumentParser, suppress: bool = True) -> None:
    d = argparse.SUPPRESS if suppress else None
    parser.add_argument("--hermes-home", dest="hermes_home", default=d)
    parser.add_argument("--perfil", dest="perfis", action="append", default=d)
    parser.add_argument("--json", dest="json", action="store_true", default=d)


def montar_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="chave_mestra_gestores.py",
        description="Garante a chave-mestra (API_SERVER_KEY do default) nos perfis de gestor. Nunca imprime a chave.",
    )
    adicionar_comuns(parser, suppress=False)
    sub = parser.add_subparsers(dest="comando", required=True)
    p_ver = sub.add_parser("verificar", help="confere a chave dos perfis (somente leitura)")
    adicionar_comuns(p_ver, suppress=True)
    p_ver.set_defaults(func=cmd_verificar)
    p_apl = sub.add_parser("aplicar", help="grava a chave-mestra nos perfis")
    adicionar_comuns(p_apl, suppress=True)
    p_apl.set_defaults(func=cmd_aplicar)
    return parser


def main(argv: list[str] | None = None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass
    parser = montar_parser()
    args = parser.parse_args(argv)
    if not hasattr(args, "perfis"):
        args.perfis = None
    if not hasattr(args, "hermes_home"):
        args.hermes_home = None
    if not hasattr(args, "json"):
        args.json = False
    try:
        return int(args.func(args) or 0)
    except Falha as exc:
        print(f"erro: {exc}")
        return 1
    except KeyboardInterrupt:
        print("erro: interrompido")
        return 1


if __name__ == "__main__":
    sys.exit(main())
