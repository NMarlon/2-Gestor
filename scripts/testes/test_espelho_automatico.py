#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Testes de scripts/espelho_automatico.py (IF-20261228-010).

Nao tocam rede: GitHub API, downloads de assets e html sao substituidos por
fakes em diretorio temporario. O modulo real (espelho_automatico.py) e o
espelhar-pacote-continuidade.py (reextraido/verificado) rodam de verdade.

Uso: python scripts/testes/test_espelho_automatico.py -v
"""
from __future__ import annotations

import contextlib
import hashlib
import io
import json
import os
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

AQUI = Path(__file__).resolve().parent
SCRIPTS = AQUI.parent
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import espelho_automatico as ea  # noqa: E402

TOKEN = "tok-segredo-nunca-logar-123"


def _asset(name, url):
    return {"name": name, "url": url}


def _release(tag, data, created, published=None, has_zip=True, has_sha=True, draft=False):
    zip_name = "pacote-continuidade-megaman-%s.zip" % data
    assets = []
    if has_zip:
        assets.append(_asset(zip_name, "https://api.github.com/assets/%s-zip" % data))
    if has_sha:
        assets.append(_asset("sha256.txt", "https://api.github.com/assets/%s-sha" % data))
    return {
        "tag_name": tag,
        "created_at": created,
        "published_at": published,
        "draft": draft,
        "assets": assets,
    }


def _sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def _montar_pacote_zip():
    """Zip minimo valido: MANIFESTO, UTF-8 e 07-avatar."""
    arquivos = {
        "pacote-continuidade-megaman/COMECE-AQUI.md": "# Ola\n".encode("utf-8"),
        "pacote-continuidade-megaman/EXPERIENCIA-E-APRENDIZADOS.md": "# Exp\n".encode("utf-8"),
        "pacote-continuidade-megaman/07-avatar/avatar.txt": b"avatar",
    }
    linhas = ["# MANIFESTO", "", "| arquivo | bytes | sha256 |", "|---|---|---|"]
    for nome, conteudo in arquivos.items():
        linhas.append("| %s | %d | %s |" % (nome, len(conteudo), _sha256_bytes(conteudo)))
    arquivos["pacote-continuidade-megaman/MANIFESTO.md"] = ("\n".join(linhas) + "\n").encode("utf-8")

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        for nome, conteudo in arquivos.items():
            zf.writestr(nome, conteudo)
    return buf.getvalue(), arquivos


class FakeAssets:
    """Substitui baixar_asset: grava zip/sha256.txt em disco sem rede."""

    def __init__(self, zip_bytes=None, sha_text=None, fail_zip=False, fail_sha=False):
        self.zip_bytes = zip_bytes
        self.sha_text = sha_text
        self.fail_zip = fail_zip
        self.fail_sha = fail_sha
        self.chamadas = []

    def __call__(self, url, destino, token):
        self.chamadas.append(url)
        if url.endswith("-sha"):
            if self.fail_sha:
                return {"error": "http_error", "http_status": 500, "bytes": 0}
            data = (self.sha_text if self.sha_text is not None else "").encode("utf-8")
        elif url.endswith("-zip"):
            if self.fail_zip:
                return {"error": "http_error", "http_status": 404, "bytes": 0}
            data = self.zip_bytes or b""
        else:
            return {"error": "http_error", "http_status": 404, "bytes": 0}
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        with open(destino, "wb") as f:
            f.write(data)
        return {"bytes": len(data), "sha256": _sha256_bytes(data)}


class TestEspelhoAutomatico(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self.espelho_dir = self.tmp / "espelho-muse"
        self.log_dir = self.tmp / "logs"
        self.token_file = self.tmp / "token.txt"
        self.token_file.write_text(TOKEN, encoding="utf-8")
        self.config_path = self.tmp / "config.json"
        self.config_path.write_text(
            json.dumps({
                "repositorio": "NMarlon/MegaMan-Estado",
                "token_file": str(self.token_file),
                "espelho_dir": str(self.espelho_dir),
                "log_dir": str(self.log_dir),
            }),
            encoding="utf-8",
        )

    def tearDown(self):
        self._tmp.cleanup()

    # --- selecao de release / sha256.txt ------------------------------------

    def test_seleciona_release_mais_recente_por_data_iso(self):
        releases = [
            _release("pacote-2026-12-23", "2026-12-23", "2026-12-23T10:00:00Z", "2026-12-23T10:05:00Z"),
            _release("pacote-2026-12-26", "2026-12-26", "2026-12-29T04:28:28Z", "2026-12-29T04:28:30Z"),
            _release("v1.0-teste", "2026-12-28", "2026-12-30T00:00:00Z", "2026-12-30T00:00:00Z"),
        ]
        sel = ea.selecionar_release(releases)
        self.assertIsNotNone(sel)
        self.assertEqual(sel["release"], "pacote-2026-12-26")
        self.assertEqual(sel["data"], "2026-12-26")
        self.assertEqual(sel["zip_name"], "pacote-continuidade-megaman-2026-12-26.zip")

    def test_seleciona_por_created_at_quando_published_ausente_e_ordem_invertida(self):
        releases = [
            _release("pacote-2026-12-26", "2026-12-26", "2026-12-29T04:28:28Z", None),
            _release("pacote-2026-12-23", "2026-12-23", "2026-12-23T10:00:00Z", None),
        ]
        sel = ea.selecionar_release(releases)
        self.assertEqual(sel["data"], "2026-12-26")
        # lista invertida (mais nova primeiro) da o mesmo resultado
        sel2 = ea.selecionar_release(list(reversed(releases)))
        self.assertEqual(sel2["data"], "2026-12-26")

    def test_release_fora_do_padrao_e_ignorada(self):
        releases = [
            _release("v2026-12-26", "2026-12-26", "2026-12-29T04:28:28Z"),
            _release("pacote-2026-12-26-extra", "2026-12-26", "2026-12-29T04:28:28Z"),
        ]
        self.assertIsNone(ea.selecionar_release(releases))

    def test_asset_falta_retorna_none(self):
        sem_sha = _release("pacote-2026-12-26", "2026-12-26", "2026-12-29T04:28:28Z", has_sha=False)
        sem_zip = _release("pacote-2026-12-26", "2026-12-26", "2026-12-29T04:28:28Z", has_zip=False)
        self.assertIsNone(ea.selecionar_release([sem_sha]))
        self.assertIsNone(ea.selecionar_release([sem_zip]))

    def test_draft_e_ignorado(self):
        draft = _release("pacote-2026-12-26", "2026-12-26", "2026-12-29T04:28:28Z", draft=True)
        self.assertIsNone(ea.selecionar_release([draft]))

    def test_parse_sha256_txt(self):
        h = "a" * 64
        nome = "pacote-continuidade-megaman-2026-12-26.zip"
        self.assertEqual(ea.parse_sha256_txt("%s  %s\n" % (h, nome), nome), h)
        self.assertEqual(ea.parse_sha256_txt("%s  %s\n" % (h.upper(), nome), nome), h)
        self.assertEqual(ea.parse_sha256_txt("%s *%s\n" % ("B" * 64, nome), nome), "b" * 64)
        self.assertIsNone(ea.parse_sha256_txt("%s  outro.zip\n" % h, nome))
        self.assertIsNone(ea.parse_sha256_txt("nao eh hash  %s\n" % nome, nome))
        self.assertIsNone(ea.parse_sha256_txt("", nome))

    # --- execucao (main) com fakes -------------------------------------------

    def _rodar(self, releases_ou_resposta, fake_assets, extra_args=None, cfg_path=None):
        if isinstance(releases_ou_resposta, dict):
            resposta_api = releases_ou_resposta
        else:
            resposta_api = {"ok": True, "data": releases_ou_resposta}
        args = ["--once", "--config", str(cfg_path or self.config_path)]
        if extra_args:
            args.extend(extra_args)
        saida = io.StringIO()
        with mock.patch.object(ea, "api_listar_releases", return_value=resposta_api), \
             mock.patch.object(ea, "baixar_asset", side_effect=fake_assets), \
             contextlib.redirect_stdout(saida):
            codigo = ea.main(args)
        registro = json.loads(saida.getvalue())
        return codigo, registro, saida.getvalue()

    def test_sem_token_status_sem_token_exit_0_log_escrito(self):
        self.token_file.unlink()
        fake = FakeAssets()
        codigo, reg, _out = self._rodar([], fake)
        self.assertEqual(codigo, 0)
        self.assertEqual(reg["status"], "sem_token")
        self.assertEqual(fake.chamadas, [])
        self.assertTrue((self.log_dir / "espelho-automatico.jsonl").is_file())
        ultimo = json.loads((self.log_dir / "ultimo.json").read_text(encoding="utf-8"))
        self.assertEqual(ultimo, reg)
        self.assertEqual(list(reg.keys()), list(ea.CAMPOS_LOG))
        self.assertNotIn(TOKEN, (self.log_dir / "espelho-automatico.jsonl").read_text(encoding="utf-8"))

    def test_token_vazio_e_sem_config_nao_falham(self):
        self.token_file.write_text("   \n", encoding="utf-8")
        codigo, reg, _ = self._rodar([], FakeAssets())
        self.assertEqual(codigo, 0)
        self.assertEqual(reg["status"], "sem_token")
        # config ausente: cai no log_dir padrao (apontado para tmp no teste)
        with mock.patch.object(ea, "LOG_DIR_PADRAO", str(self.log_dir / "fallback")):
            codigo2, reg2, _ = self._rodar([], FakeAssets(), cfg_path=self.tmp / "nao-existe.json")
        self.assertEqual(codigo2, 0)
        self.assertEqual(reg2["status"], "sem_token")
        self.assertEqual(reg2["motivo"], "config_ausente")
        self.assertTrue((self.log_dir / "fallback" / "ultimo.json").is_file())

    def test_asset_falta_vira_sem_release_exit_0(self):
        releases = [_release("pacote-2026-12-26", "2026-12-26", "2026-12-29T04:28:28Z", has_sha=False)]
        fake = FakeAssets()
        codigo, reg, _ = self._rodar(releases, fake)
        self.assertEqual(codigo, 0)
        self.assertEqual(reg["status"], "sem_release")
        self.assertEqual(fake.chamadas, [])
        ultimo = json.loads((self.log_dir / "ultimo.json").read_text(encoding="utf-8"))
        self.assertEqual(ultimo["status"], "sem_release")

    def test_api_falha_status_falha_exit_1(self):
        codigo, reg, _ = self._rodar({"ok": False, "erro": "api_http_401"}, FakeAssets())
        self.assertEqual(codigo, 1)
        self.assertEqual(reg["status"], "falha")
        self.assertEqual(reg["motivo"], "api_http_401")
        self.assertTrue((self.log_dir / "espelho-automatico.jsonl").is_file())

    def test_hash_mismatch_falha_hash_sem_extrair(self):
        zip_bytes, _ = _montar_pacote_zip()
        sha_text = "%s  pacote-continuidade-megaman-2026-12-26.zip\n" % ("0" * 64)
        fake = FakeAssets(zip_bytes=zip_bytes, sha_text=sha_text)
        releases = [_release("pacote-2026-12-26", "2026-12-26", "2026-12-29T04:28:28Z")]
        codigo, reg, _out = self._rodar(releases, fake)
        self.assertEqual(codigo, 1)
        self.assertEqual(reg["status"], "falha_hash")
        self.assertEqual(reg["motivo"], "hash_divergente")
        self.assertFalse((self.espelho_dir / "pacote-continuidade-megaman-2026-12-26").exists())
        self.assertFalse((self.espelho_dir / "pacote-continuidade-megaman-2026-12-26.zip").exists())
        ultimo = json.loads((self.log_dir / "ultimo.json").read_text(encoding="utf-8"))
        self.assertEqual(ultimo["status"], "falha_hash")

    def test_idempotencia_pasta_e_zip_existentes_ja_espelhado(self):
        zip_bytes, _ = _montar_pacote_zip()
        sha = _sha256_bytes(zip_bytes)
        self.espelho_dir.mkdir(parents=True)
        (self.espelho_dir / "pacote-continuidade-megaman-2026-12-26.zip").write_bytes(zip_bytes)
        dest = self.espelho_dir / "pacote-continuidade-megaman-2026-12-26"
        dest.mkdir()
        (dest / "arquivo.txt").write_text("ja extraido", encoding="utf-8")
        fake = FakeAssets(zip_bytes=zip_bytes,
                          sha_text="%s  pacote-continuidade-megaman-2026-12-26.zip\n" % sha)
        releases = [_release("pacote-2026-12-26", "2026-12-26", "2026-12-29T04:28:28Z")]
        codigo, reg, _ = self._rodar(releases, fake)
        self.assertEqual(codigo, 0)
        self.assertEqual(reg["status"], "ja_espelhado")
        self.assertEqual(reg["zip_sha256"], sha)
        # nao rebaixa o zip: so o sha256.txt foi buscado
        self.assertTrue(all(url.endswith("-sha") for url in fake.chamadas))
        self.assertEqual(len(fake.chamadas), 1)

    def test_sucesso_extrai_verifica_e_grava_log(self):
        zip_bytes, _ = _montar_pacote_zip()
        sha = _sha256_bytes(zip_bytes)
        fake = FakeAssets(zip_bytes=zip_bytes,
                          sha_text="%s  pacote-continuidade-megaman-2026-12-26.zip\n" % sha)
        releases = [_release("pacote-2026-12-26", "2026-12-26", "2026-12-29T04:28:28Z")]
        codigo, reg, out = self._rodar(releases, fake)
        self.assertEqual(codigo, 0)
        self.assertEqual(reg["status"], "ok")
        self.assertEqual(reg["release"], "pacote-2026-12-26")
        self.assertEqual(reg["data"], "2026-12-26")
        self.assertEqual(reg["zip_sha256"], sha)
        self.assertEqual(reg["arquivos"], 4)
        esperado_bytes = sum(len(c) for c in _montar_pacote_zip()[1].values())
        self.assertEqual(reg["bytes"], esperado_bytes)
        dest = self.espelho_dir / "pacote-continuidade-megaman-2026-12-26"
        self.assertTrue((dest / "pacote-continuidade-megaman" / "MANIFESTO.md").is_file())
        self.assertTrue((self.espelho_dir / "pacote-continuidade-megaman-2026-12-26.zip").is_file())
        self.assertFalse((self.espelho_dir / "pacote-continuidade-megaman-2026-12-26.zip.part").exists())
        ultimo = json.loads((self.log_dir / "ultimo.json").read_text(encoding="utf-8"))
        self.assertEqual(ultimo, reg)
        self.assertEqual(list(reg.keys()), list(ea.CAMPOS_LOG))
        jsonl = (self.log_dir / "espelho-automatico.jsonl").read_text(encoding="utf-8")
        self.assertNotIn(TOKEN, jsonl)
        self.assertNotIn(TOKEN, out)
        self.assertNotIn("https://", out)

    def test_verificacao_falhou_limpa_destino_novo_e_exit_1(self):
        arquivos = {
            "pacote-continuidade-megaman/COMECE-AQUI.md": b"# Ola\n",
            "pacote-continuidade-megaman/EXPERIENCIA-E-APRENDIZADOS.md": b"# Exp\n",
            "pacote-continuidade-megaman/07-avatar/avatar.txt": b"avatar",
            "pacote-continuidade-megaman/MANIFESTO.md": (
                "| pacote-continuidade-megaman/COMECE-AQUI.md | 6 | %s |\n" % ("f" * 64)
            ).encode("utf-8"),
        }
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
            for nome, conteudo in arquivos.items():
                zf.writestr(nome, conteudo)
        zip_bytes = buf.getvalue()
        sha = _sha256_bytes(zip_bytes)
        fake = FakeAssets(zip_bytes=zip_bytes,
                          sha_text="%s  pacote-continuidade-megaman-2026-12-26.zip\n" % sha)
        releases = [_release("pacote-2026-12-26", "2026-12-26", "2026-12-29T04:28:28Z")]
        codigo, reg, _ = self._rodar(releases, fake)
        self.assertEqual(codigo, 1)
        self.assertEqual(reg["status"], "falha")
        self.assertEqual(reg["motivo"], "verificacao_falhou")
        self.assertFalse((self.espelho_dir / "pacote-continuidade-megaman-2026-12-26").exists())

    def test_dry_run_nao_baixa_zip_nem_escreve_log(self):
        zip_bytes, _ = _montar_pacote_zip()
        sha = _sha256_bytes(zip_bytes)
        fake = FakeAssets(zip_bytes=zip_bytes,
                          sha_text="%s  pacote-continuidade-megaman-2026-12-26.zip\n" % sha)
        releases = [_release("pacote-2026-12-26", "2026-12-26", "2026-12-29T04:28:28Z")]
        codigo, reg, _ = self._rodar(releases, fake, extra_args=["--dry-run"])
        self.assertEqual(codigo, 0)
        self.assertEqual(reg["status"], "dry_run")
        self.assertEqual(reg["zip_sha256"], sha)
        self.assertFalse(self.espelho_dir.exists())
        self.assertFalse(self.log_dir.exists())
        self.assertTrue(all(url.endswith("-sha") for url in fake.chamadas))

    def test_log_append_jsonl_acumula_e_ultimo_e_o_ultimo(self):
        releases = [_release("pacote-2026-12-26", "2026-12-26", "2026-12-29T04:28:28Z", has_sha=False)]
        self._rodar(releases, FakeAssets())
        self._rodar(releases, FakeAssets())
        linhas = (self.log_dir / "espelho-automatico.jsonl").read_text(encoding="utf-8").strip().splitlines()
        self.assertEqual(len(linhas), 2)
        ultimo = json.loads((self.log_dir / "ultimo.json").read_text(encoding="utf-8"))
        self.assertEqual(ultimo, json.loads(linhas[-1]))

    def test_falha_download_zip_exit_1_sem_pasta(self):
        zip_bytes, _ = _montar_pacote_zip()
        sha = _sha256_bytes(zip_bytes)
        fake = FakeAssets(zip_bytes=zip_bytes,
                          sha_text="%s  pacote-continuidade-megaman-2026-12-26.zip\n" % sha,
                          fail_zip=True)
        releases = [_release("pacote-2026-12-26", "2026-12-26", "2026-12-29T04:28:28Z")]
        codigo, reg, _ = self._rodar(releases, fake)
        self.assertEqual(codigo, 1)
        self.assertEqual(reg["status"], "falha")
        self.assertEqual(reg["motivo"], "download_zip_http_404")
        self.assertFalse((self.espelho_dir / "pacote-continuidade-megaman-2026-12-26").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
