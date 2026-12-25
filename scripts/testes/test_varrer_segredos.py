#!/usr/bin/env python3
"""Testes de scripts/varrer_segredos.py (IF-20261225-002).

Fixtures obviamente falsas, em diretorios/repos temporarios; nunca segredo real.
Uso: python scripts/testes/test_varrer_segredos.py -v
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SCRIPT = AQUI.parent / "varrer_segredos.py"
sys.path.insert(0, str(AQUI.parent))
import varrer_segredos as scanner  # noqa: E402

GIT = scanner.GIT
FAKE_AWS = "AKIA" + "FAKE" * 4
FAKE_KEY_HEADER = "-----BEGIN " + "RSA PRIVATE KEY-----"
FAKE_PASSWORD = "Abc123def456ghi"


def rodar(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )


def git(repo: Path, *args: str) -> None:
    env = os.environ.copy()
    env.update(
        {
            "GIT_AUTHOR_NAME": "Teste",
            "GIT_AUTHOR_EMAIL": "teste@example.local",
            "GIT_COMMITTER_NAME": "Teste",
            "GIT_COMMITTER_EMAIL": "teste@example.local",
        }
    )
    proc = subprocess.run(
        [GIT, "-C", str(repo), *args],
        capture_output=True,
        text=True,
        env=env,
    )
    if proc.returncode != 0:
        raise AssertionError(f"git {args} falhou: {proc.stderr}")


class VarrerSegredosTest(unittest.TestCase):
    def test_tree_limpa_com_falsos_positivos(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            (raiz / "docs").mkdir()
            (raiz / "docs" / "regras.md").write_text(
                "Senha: `subject:{boas-vindas}`\n"
                "exemplo de doc: `https://user:pass@`\n"
                'password = "YOUR_PASSWORD_123"\n'
                "token: ${TOKEN}\n"
                "api_key = os.environ['API_KEY']\n",
                encoding="utf-8",
            )
            proc = rodar("--tree", str(raiz))
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            self.assertIn("FINDINGS=0", proc.stdout)

    def test_tree_detecta_fixtures_sem_vazar_valor(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            (raiz / ".env").write_text("APP_MODE=dev\n", encoding="utf-8")
            (raiz / "docs").mkdir()
            (raiz / "docs" / "chave.txt").write_text(
                f"{FAKE_KEY_HEADER}\nMIIFAKEFAKEFAKE\n", encoding="utf-8"
            )
            (raiz / "config").mkdir()
            (raiz / "config" / "aws.conf").write_text(
                f"aws_access_key_id = {FAKE_AWS}\n", encoding="utf-8"
            )
            (raiz / "app").mkdir()
            (raiz / "app" / "settings.py").write_text(
                f'password = "{FAKE_PASSWORD}"\n', encoding="utf-8"
            )
            proc = rodar("--tree", str(raiz))
            self.assertEqual(proc.returncode, 2, proc.stdout + proc.stderr)
            saida = proc.stdout + proc.stderr
            for esperado in (
                "nome:.env",
                "conteudo:chave-privada",
                "conteudo:aws-access-key",
                "conteudo:atribuicao-sensivel",
                "FINDINGS=4",
            ):
                self.assertIn(esperado, saida)
            for segredo in (FAKE_AWS, FAKE_PASSWORD, FAKE_KEY_HEADER, "MIIFAKE"):
                self.assertNotIn(segredo, saida)

    def test_url_basic_auth(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            segredo = "Abc123def456"
            (raiz / "conexao.txt").write_text(
                f"url = https://admin:{segredo}@db.example.local/x\n",
                encoding="utf-8",
            )
            proc = rodar("--tree", str(raiz))
            self.assertEqual(proc.returncode, 2, proc.stdout + proc.stderr)
            self.assertIn("conteudo:url-basic-auth", proc.stdout)
            self.assertNotIn(segredo, proc.stdout + proc.stderr)

    def test_json_mascarado(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            (raiz / "config.txt").write_text(
                f"token: {FAKE_AWS}\n", encoding="utf-8"
            )
            proc = rodar("--tree", str(raiz), "--json")
            self.assertEqual(proc.returncode, 2, proc.stdout + proc.stderr)
            self.assertNotIn(FAKE_AWS, proc.stdout)
            dados = json.loads(proc.stdout)
            self.assertGreaterEqual(dados["findings_count"], 1)
            self.assertEqual(dados["findings_count"], len(dados["findings"]))
            for item in dados["findings"]:
                self.assertEqual(set(item), {"path", "line", "rule", "len"})
            self.assertIn("skipped_binaries", dados)
            self.assertIn("skipped_large", dados)

    def test_binario_e_grande_ignorados(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            (raiz / "bin").mkdir()
            (raiz / "bin" / "dados.bin").write_bytes(
                b"\x00" + FAKE_AWS.encode("ascii")
            )
            (raiz / "grande").mkdir()
            (raiz / "grande" / "blob.dat").write_bytes(b"x" * 3_100_000)
            proc = rodar("--tree", str(raiz), "--json")
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            dados = json.loads(proc.stdout)
            self.assertEqual(dados["findings_count"], 0)
            self.assertEqual(dados["skipped_binaries"], 1)
            self.assertEqual(dados["skipped_large"], 1)

    def test_git_history_pega_blob_removido(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            git(repo, "init")
            (repo / "limpo.txt").write_text("nada aqui\n", encoding="utf-8")
            git(repo, "add", "--", "limpo.txt")
            git(repo, "commit", "-m", "limpo")
            proc = rodar("--git-history", str(repo))
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            self.assertIn("FINDINGS=0", proc.stdout)

            (repo / "notas.txt").write_text(
                f"chave {FAKE_AWS}\n", encoding="utf-8"
            )
            git(repo, "add", "--", "notas.txt")
            git(repo, "commit", "-m", "fixture")
            git(repo, "rm", "--", "notas.txt")
            git(repo, "commit", "-m", "remove fixture")

            proc = rodar("--git-history", str(repo))
            self.assertEqual(proc.returncode, 2, proc.stdout + proc.stderr)
            saida = proc.stdout + proc.stderr
            self.assertIn("conteudo:aws-access-key", saida)
            self.assertIn("notas.txt:1", saida)
            self.assertNotIn(FAKE_AWS, saida)
            self.assertNotIn("FINDINGS=0", proc.stdout)

    def test_erro_de_uso(self) -> None:
        proc = rodar("--tree", "C:/caminho/que/nao/existe/xyz")
        self.assertEqual(proc.returncode, 1)
        proc = rodar()
        self.assertEqual(proc.returncode, 1)


if __name__ == "__main__":
    unittest.main()
