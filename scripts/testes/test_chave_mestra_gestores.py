#!/usr/bin/env python3
"""Testes de chave_mestra_gestores.py (IF-20261225-001).

Roda o script por subprocesso contra um HERMES_HOME temporario. Nenhum .env real
e nenhum valor real de chave: chaves falsas em diretorio temporario.

Uso: python scripts/testes/test_chave_mestra_gestores.py -v
"""
from __future__ import annotations

import codecs
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest

AQUI = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.normpath(os.path.join(AQUI, "..", "chave_mestra_gestores.py"))

MESTRA = "mestra-falsa-0123456789abcdef0123456789abcdef"  # 47 chars, fake
OUTRA = "antiga-falsa-abcdef0123456789abcdef0123456789"  # fake
OUTRA2 = "outra-falsa-99999999999999999999999999999999"  # fake
CURTA = "curta123"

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
PROTEGIDOS = ["default", "fiscal", "manager-developer-hermes", "p05-painel"]


def hash12(valor: str) -> str:
    return hashlib.sha256(valor.encode("utf-8")).hexdigest()[:12]


def sha256_bytes(dados: bytes) -> str:
    return hashlib.sha256(dados).hexdigest()


class TestChaveMestraGestores(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="chave_mestra_")
        self.hermes_home = os.path.join(self.tmp.name, "hermes")
        self.profiles_dir = os.path.join(self.hermes_home, "profiles")
        os.makedirs(self.profiles_dir, exist_ok=True)
        self._gravar_mestra(f"API_SERVER_KEY={MESTRA}\n")

    def tearDown(self):
        self.tmp.cleanup()

    # ------------------------------------------------------------------ helpers
    def _gravar_mestra(self, texto: str):
        with open(
            os.path.join(self.hermes_home, ".env"), "w", encoding="utf-8", newline=""
        ) as fh:
            fh.write(texto)

    def _gravar(self, perfil: str, conteudo, binario: bool = False):
        pasta = os.path.join(self.profiles_dir, perfil)
        os.makedirs(pasta, exist_ok=True)
        path = os.path.join(pasta, ".env")
        if binario:
            with open(path, "wb") as fh:
                fh.write(conteudo)
        else:
            with open(path, "w", encoding="utf-8", newline="") as fh:
                fh.write(conteudo)

    def _ler_bytes(self, perfil: str) -> bytes:
        with open(os.path.join(self.profiles_dir, perfil, ".env"), "rb") as fh:
            return fh.read()

    def _criar_todos_gestores(self):
        for perfil in PERFIS_GESTOR:
            self._gravar(perfil, f"API_SERVER_KEY={MESTRA}\n")

    def cli(self, *args):
        env = dict(os.environ)
        env.pop("HERMES_HOME", None)
        cmd = [sys.executable, SCRIPT, "--hermes-home", self.hermes_home, *args]
        return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", env=env)

    def _assert_sem_chave(self, resultado, *chaves):
        for chave in chaves:
            self.assertNotIn(chave, resultado.stdout)
            self.assertNotIn(chave, resultado.stderr)

    def _hashes_gestores(self):
        return {
            perfil: sha256_bytes(self._ler_bytes(perfil)) for perfil in PERFIS_GESTOR
        }

    # (a) ----------------------------------------------------------------------
    def test_verificar_todos_iguais_exit0_e_sem_valor(self):
        self._criar_todos_gestores()
        r = self.cli("verificar")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self._assert_sem_chave(r, MESTRA)
        for perfil in PERFIS_GESTOR:
            self.assertIn(f"{perfil} status=ok ", r.stdout)
        self.assertIn(f"sha256_12={hash12(MESTRA)}", r.stdout)
        self.assertIn(f"len={len(MESTRA)}", r.stdout)
        self.assertEqual(r.stdout.count("status=ok"), len(PERFIS_GESTOR))

        rj = self.cli("verificar", "--json")
        self.assertEqual(rj.returncode, 0, rj.stdout + rj.stderr)
        self._assert_sem_chave(rj, MESTRA)
        dados = json.loads(rj.stdout)
        self.assertEqual(len(dados["perfis"]), len(PERFIS_GESTOR))
        self.assertTrue(all(p["status"] == "ok" for p in dados["perfis"]))

    # (b) ----------------------------------------------------------------------
    def test_aplicar_variados_preserva_linhas_eol_e_idempotente(self):
        self._gravar(
            "jessica-p03",
            "# observação\nCANAL=1\nAPI_SERVER_KEY=%s\nexport X=2\n" % OUTRA,
        )
        self._gravar("techfinder-p04", "A=1\nB=2\n")
        self._gravar("painel-p05", f"export API_SERVER_KEY={OUTRA2}\nFOO=bar\n")
        self._gravar("ctm-p06", f"API_SERVER_KEY={OUTRA}\r\nX=1\r\n")
        self._gravar("pdf-tts", f"API_SERVER_KEY={OUTRA}")
        self._gravar("matematico", "API_SERVER_KEY=%s\n" % MESTRA)
        for perfil in PERFIS_GESTOR:
            if not os.path.exists(os.path.join(self.profiles_dir, perfil, ".env")):
                self._gravar(perfil, "SO=1\n")

        r = self.cli("aplicar")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self._assert_sem_chave(r, MESTRA, OUTRA, OUTRA2)
        self.assertEqual(r.stdout.count("status=ok"), len(PERFIS_GESTOR))
        self.assertNotIn("status=diferente", r.stdout)

        # jessica: preserva outras linhas, UTF-8 e LF
        txt = self._ler_bytes("jessica-p03").decode("utf-8")
        self.assertIn("# observação\n", txt)
        self.assertIn("CANAL=1\n", txt)
        self.assertIn("export X=2\n", txt)
        self.assertIn(f"API_SERVER_KEY={MESTRA}\n", txt)
        self.assertNotIn(OUTRA, txt)
        self.assertNotIn("\r\n", txt)

        # techfinder: sem linha -> acrescenta ao final
        txt = self._ler_bytes("techfinder-p04").decode("utf-8")
        self.assertEqual(txt, f"A=1\nB=2\nAPI_SERVER_KEY={MESTRA}\n")

        # painel: mantem prefixo export
        txt = self._ler_bytes("painel-p05").decode("utf-8")
        self.assertIn(f"export API_SERVER_KEY={MESTRA}\n", txt)
        self.assertIn("FOO=bar\n", txt)
        self.assertNotIn(OUTRA2, txt)

        # ctm: preserva CRLF
        dados = self._ler_bytes("ctm-p06")
        self.assertIn(f"API_SERVER_KEY={MESTRA}\r\n".encode("utf-8"), dados)
        self.assertIn(b"X=1\r\n", dados)
        self.assertNotIn(b"\n", dados.replace(b"\r\n", b""))
        self.assertNotIn(OUTRA.encode("utf-8"), dados)

        # pdf-tts: sem newline final -> continua sem newline final
        dados = self._ler_bytes("pdf-tts")
        self.assertEqual(dados, f"API_SERVER_KEY={MESTRA}".encode("utf-8"))

        # sem BOM novo
        for perfil in PERFIS_GESTOR:
            self.assertFalse(self._ler_bytes(perfil).startswith(codecs.BOM_UTF8), perfil)

        # verificar depois -> todos ok
        rv = self.cli("verificar")
        self.assertEqual(rv.returncode, 0, rv.stdout + rv.stderr)
        self._assert_sem_chave(rv, MESTRA, OUTRA, OUTRA2)

        # idempotente: segunda rodada nao muda bytes
        antes = self._hashes_gestores()
        r2 = self.cli("aplicar")
        self.assertEqual(r2.returncode, 0, r2.stdout + r2.stderr)
        self._assert_sem_chave(r2, MESTRA, OUTRA, OUTRA2)
        self.assertEqual(self._hashes_gestores(), antes)
        for perfil in PERFIS_GESTOR:
            pasta = os.path.join(self.profiles_dir, perfil)
            self.assertEqual(
                [n for n in os.listdir(pasta) if n.startswith(".env.tmp.")], [], perfil
            )

    # (c) ----------------------------------------------------------------------
    def test_mestra_ausente_ou_curta_exit1_sem_alterar(self):
        self._gravar("jessica-p03", f"API_SERVER_KEY={OUTRA}\n")
        antes = self._ler_bytes("jessica-p03")

        # ausente
        os.remove(os.path.join(self.hermes_home, ".env"))
        for cmd in ("aplicar", "verificar"):
            r = self.cli(cmd)
            self.assertEqual(r.returncode, 1, f"{cmd}: {r.stdout}{r.stderr}")
            self._assert_sem_chave(r, MESTRA, OUTRA)
            self.assertIn("chave mestra", r.stdout)
        self.assertEqual(self._ler_bytes("jessica-p03"), antes)

        # curta (<16)
        self._gravar_mestra(f"API_SERVER_KEY={CURTA}\n")
        for cmd in ("aplicar", "verificar"):
            r = self.cli(cmd)
            self.assertEqual(r.returncode, 1, f"{cmd}: {r.stdout}{r.stderr}")
            self._assert_sem_chave(r, MESTRA, OUTRA, CURTA)
            self.assertIn("chave mestra", r.stdout)
        self.assertEqual(self._ler_bytes("jessica-p03"), antes)

        # vazia
        self._gravar_mestra("API_SERVER_KEY=\n")
        r = self.cli("aplicar")
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertEqual(self._ler_bytes("jessica-p03"), antes)

    # (d) ----------------------------------------------------------------------
    def test_protegidos_nao_sao_alterados_no_aplicar_default(self):
        self._criar_todos_gestores()
        # raiz default (mestra) + perfis protegidos com sentinelas
        raiz_env = os.path.join(self.hermes_home, ".env")
        with open(raiz_env, "rb") as fh:
            raiz_antes = fh.read()
        self._gravar("fiscal", "FISCAL=1\n")
        self._gravar("manager-developer-hermes", "GERENTE=1\n")
        self._gravar("p05-painel", f"API_SERVER_KEY={OUTRA}\nRESTOS=1\n")
        protegidos_antes = {
            p: self._ler_bytes(p)
            for p in ("fiscal", "manager-developer-hermes", "p05-painel")
        }

        r = self.cli("aplicar")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self._assert_sem_chave(r, MESTRA, OUTRA)
        with open(raiz_env, "rb") as fh:
            self.assertEqual(fh.read(), raiz_antes)
        for p, antes in protegidos_antes.items():
            self.assertEqual(self._ler_bytes(p), antes, p)
            self.assertNotIn(p, r.stdout)

        # mesmo pedido explicito por --perfil: recusa, exit 1, sem escrever
        for p in PROTEGIDOS:
            if p == "default":
                continue
            antes = self._ler_bytes(p)
            rp = self.cli("aplicar", "--perfil", p)
            self.assertEqual(rp.returncode, 1, f"{p}: {rp.stdout}{rp.stderr}")
            self.assertIn("protegido", rp.stdout)
            self.assertEqual(self._ler_bytes(p), antes, p)
            self._assert_sem_chave(rp, MESTRA, OUTRA)

    # (e) ----------------------------------------------------------------------
    def test_perfil_novo_aplica_e_perfil_ausente_exit2(self):
        self._gravar("perfil-novo-teste", f"API_SERVER_KEY={OUTRA}\nOUTRA=1\n")
        r = self.cli("aplicar", "--perfil", "perfil-novo-teste")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self._assert_sem_chave(r, MESTRA, OUTRA)
        txt = self._ler_bytes("perfil-novo-teste").decode("utf-8")
        self.assertIn(f"API_SERVER_KEY={MESTRA}\n", txt)
        self.assertIn("OUTRA=1\n", txt)

        rv = self.cli("verificar", "--perfil", "perfil-novo-teste")
        self.assertEqual(rv.returncode, 0, rv.stdout + rv.stderr)
        self.assertIn("status=ok", rv.stdout)
        self._assert_sem_chave(rv, MESTRA, OUTRA)

        # perfil existe mas .env ausente: verificar=arquivo_ausente; aplicar cria
        os.makedirs(os.path.join(self.profiles_dir, "perfil-sem-env"), exist_ok=True)
        rva = self.cli("verificar", "--perfil", "perfil-sem-env")
        self.assertEqual(rva.returncode, 2, rva.stdout + rva.stderr)
        self.assertIn("status=arquivo_ausente", rva.stdout)
        raa = self.cli("aplicar", "--perfil", "perfil-sem-env")
        self.assertEqual(raa.returncode, 0, raa.stdout + raa.stderr)
        self.assertEqual(
            self._ler_bytes("perfil-sem-env"), f"API_SERVER_KEY={MESTRA}\n".encode("utf-8")
        )

        # perfil inexistente: exit 2, sem criar diretorio
        rna = self.cli("aplicar", "--perfil", "perfil-que-nao-existe")
        self.assertEqual(rna.returncode, 2, rna.stdout + rna.stderr)
        self.assertIn("status=perfil_ausente", rna.stdout)
        self._assert_sem_chave(rna, MESTRA, OUTRA)
        self.assertFalse(
            os.path.exists(os.path.join(self.profiles_dir, "perfil-que-nao-existe"))
        )
        rnv = self.cli("verificar", "--perfil", "perfil-que-nao-existe")
        self.assertEqual(rnv.returncode, 2, rnv.stdout + rnv.stderr)
        self.assertIn("status=perfil_ausente", rnv.stdout)

    # (f) ----------------------------------------------------------------------
    def test_chave_nunca_aparece_em_stdout_stderr(self):
        self._gravar("jessica-p03", f"API_SERVER_KEY={OUTRA}\n")
        self._gravar("techfinder-p04", "SEM_CHAVE=1\n")
        for args in (
            ("verificar",),
            ("aplicar",),
            ("verificar", "--json"),
            ("aplicar", "--json"),
            ("verificar", "--perfil", "jessica-p03"),
            ("aplicar", "--perfil", "jessica-p03"),
            ("aplicar", "--perfil", "nao-existe"),
        ):
            r = self.cli(*args)
            self._assert_sem_chave(r, MESTRA, OUTRA)

    def test_hermes_home_por_env(self):
        self._criar_todos_gestores()
        env = dict(os.environ)
        env["HERMES_HOME"] = self.hermes_home
        cmd = [sys.executable, SCRIPT, "verificar"]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", env=env)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self._assert_sem_chave(r, MESTRA)
        self.assertEqual(r.stdout.count("status=ok"), len(PERFIS_GESTOR))


if __name__ == "__main__":
    unittest.main(verbosity=2)
