#!/usr/bin/env python3
"""Teste da identidade de commit do OpenCode no filho do oc-brief.ps1 (E-084).

Le o script (sem chamar o OpenCode de verdade) e afirma que as 4 variaveis de
ambiente de identidade estao definidas com os valores canonicos antes do start
do opencode. Depois roda `oc-brief.ps1 -Check` uma vez, que valida caminhos e
sai 0 sem chamar o OpenCode.

Uso: python scripts/testes/test_oc_brief_identidade.py -v
"""
from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SCRIPT = AQUI.parent / "oc-brief.ps1"
REPO_21 = Path(r"C:/MarlonScripts/2.1 - Industries Flow")
REPO_GESTOR = AQUI.parent.parent

VALORES = {
    "GIT_AUTHOR_NAME": "OPENCODE-WORKSPACE",
    "GIT_AUTHOR_EMAIL": "opencode-workspace@2gestor.local",
    "GIT_COMMITTER_NAME": "OPENCODE-WORKSPACE",
    "GIT_COMMITTER_EMAIL": "opencode-workspace@2gestor.local",
}


class TestOcBriefIdentidade(unittest.TestCase):
    def test_identidade_commit_e_check(self):
        texto = SCRIPT.read_text(encoding="utf-8")

        for var, valor in VALORES.items():
            padrao = f"$env:{var} = '{valor}'"
            self.assertIn(padrao, texto, f"falta {padrao} em oc-brief.ps1")
            self.assertLess(
                texto.index(padrao),
                texto.index("$proc.Start()"),
                f"{padrao} deveria vir antes de $proc.Start()",
            )

        briefs = sorted((REPO_GESTOR / "briefs").glob("*.md"))
        self.assertTrue(briefs, "nenhum brief existente em briefs/")
        brief = briefs[0]

        cmd = [
            "powershell",
            "-NoProfile",
            "-ExecutionPolicy",
            "Bypass",
            "-File",
            str(SCRIPT),
            "-Check",
            "-Dir",
            str(REPO_21),
            "-Brief",
            str(brief),
        ]
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=60,
        )
        self.assertEqual(
            proc.returncode,
            0,
            f"-Check saiu {proc.returncode}\nstdout={proc.stdout}\nstderr={proc.stderr}",
        )
        self.assertIn("[oc-brief] check ok", proc.stdout)


if __name__ == "__main__":
    unittest.main()
