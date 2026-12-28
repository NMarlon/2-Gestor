#!/usr/bin/env python3
"""Testes unitarios de scripts/varrer_janelas.py (IF-20261228-002).

So fixtures em memoria: nunca consulta tarefas, registry, Startup nem o cron
real do sistema.
Uso: python scripts/testes/test_varrer_janelas.py -v
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
import varrer_janelas as vj  # noqa: E402


def tarefa(origem: str, nome: str, estado: str, execute: str, arguments: str = "") -> dict:
    return {
        "origem": origem,
        "nome": nome,
        "estado": estado,
        "execute": execute,
        "arguments": arguments,
    }


class ClassificarTest(unittest.TestCase):

    def assertClassifica(self, t: dict, esperado: str, trecho: str = "") -> None:
        r = vj.classificar(t)
        self.assertEqual(r["classificacao"], esperado, r)
        if trecho:
            self.assertIn(trecho, r["motivo"])

    def test_pythonw_e_oculto(self) -> None:
        self.assertClassifica(
            tarefa("Tarefa Agendada", r"\IF-Motor", "Ready",
                   r"C:\Python311\pythonw.exe", "-m motor.despachante --loop"),
            "oculto", "pythonw",
        )

    def test_wscript_com_b_e_oculto(self) -> None:
        self.assertClassifica(
            tarefa("Tarefa Agendada", r"\IF-Motor-Watchdog", "Ready",
                   r"C:\Windows\System32\wscript.exe",
                   r'//B //Nologo "C:\MarlonScripts\2.1 - Industries Flow\motor\rodar_oculto.vbs"'),
            "oculto", "//B",
        )

    def test_wscript_sem_b_e_visivel_capaz(self) -> None:
        self.assertClassifica(
            tarefa("Tarefa Agendada", r"\Qualquer", "Ready",
                   "wscript.exe", "script.vbs"),
            "visivel-capaz", "sem //B",
        )

    def test_python_exe_e_visivel_capaz(self) -> None:
        self.assertClassifica(
            tarefa("Tarefa Agendada", r"\AgendadorToDo-KeepAlive", "Ready",
                   r"C:\Projeto\.venv\Scripts\python.exe", "keepalive.py"),
            "visivel-capaz", "python.exe",
        )

    def test_cmd_e_visivel_capaz(self) -> None:
        self.assertClassifica(
            tarefa("Tarefa Agendada", r"\CmdTask", "Ready", "cmd.exe", "/c echo oi"),
            "visivel-capaz", "cmd.exe",
        )

    def test_powershell_direto_e_visivel_capaz_mesmo_com_hidden(self) -> None:
        self.assertClassifica(
            tarefa("Tarefa Agendada", r"\OpenCode Mobile - Iniciar", "Ready",
                   "powershell.exe", "-NoProfile -WindowStyle Hidden -File x.ps1"),
            "visivel-capaz", "WindowStyle Hidden",
        )
        self.assertClassifica(
            tarefa("Tarefa Agendada", r"\PwshTask", "Running", "pwsh.exe", "-c 1"),
            "visivel-capaz", "powershell",
        )

    def test_bat_cmd_script_e_visivel_capaz(self) -> None:
        for nome in ("rotina.bat", "rotina.cmd"):
            self.assertClassifica(
                tarefa("Tarefa Agendada", r"\Script", "Ready", rf"C:\x\{nome}"),
                "visivel-capaz", "console",
            )

    def test_ps1_solto_em_startup_e_nao_executado(self) -> None:
        r = vj.classificar(
            tarefa("Startup usuario", "liga-hotspot.ps1", "Presente",
                   r"C:\Users\Marlon\Startup\liga-hotspot.ps1")
        )
        self.assertEqual(r["classificacao"], "nao-executado", r)
        self.assertIn("não executado pelo Windows", r["motivo"])

    def test_ps1_em_tarefa_agendada_e_visivel_capaz(self) -> None:
        self.assertClassifica(
            tarefa("Tarefa Agendada", r"\PS1Task", "Ready", r"C:\x\script.ps1"),
            "visivel-capaz", ".ps1",
        )

    def test_disabled_nao_conta(self) -> None:
        self.assertClassifica(
            tarefa("Tarefa Agendada", r"\Hermes Mobile", "Disabled",
                   "powershell.exe", "-File x.ps1"),
            "desativado", "nao conta",
        )
        self.assertClassifica(
            tarefa("Hermes cron", "Backup", "Disabled", "hermes_backup.sh"),
            "desativado",
        )

    def test_gui_e_vbs_startup_sao_ocultos(self) -> None:
        self.assertClassifica(
            tarefa("Startup usuario", "ShareX.lnk", "Presente",
                   r"C:\Program Files\ShareX\ShareX.exe"),
            "oculto", "GUI",
        )
        self.assertClassifica(
            tarefa("Startup usuario", "Hermes_Gateway.vbs", "Presente",
                   r"C:\Users\Marlon\Startup\Hermes_Gateway.vbs"),
            "oculto", "wscript",
        )

    def test_registry_linha_completa_aspas(self) -> None:
        self.assertClassifica(
            tarefa("HKCU\\...\\Run", "App", "Ativo",
                   r'"C:\Users\Marlon\AppData\Local\Programs\Python\Python311\python.exe" "C:\x\app.py"'),
            "visivel-capaz", "python.exe",
        )
        self.assertClassifica(
            tarefa("HKCU\\...\\Run", "Tray", "Ativo",
                   r'"C:\Python311\pythonw.exe" "C:\x\tray.py"'),
            "oculto", "pythonw",
        )

    def test_mshta_nao_e_aceito_como_oculto(self) -> None:
        self.assertClassifica(
            tarefa("Tarefa Agendada", r"\Mshta", "Ready", "mshta.exe", "x.hta"),
            "visivel-capaz", "mshta",
        )

    def test_hermes_cron(self) -> None:
        self.assertClassifica(
            tarefa("Hermes cron", "HAIFBE", "Ativo", ""),
            "oculto", "agente",
        )
        self.assertClassifica(
            tarefa("Hermes cron", "Vigia Modelos", "Ativo", "vigia_modelos_free.py"),
            "oculto", "gateway",
        )
        self.assertClassifica(
            tarefa("Hermes cron", "Backup", "Ativo", "hermes_backup.sh"),
            "visivel-capaz", "console",
        )

    def test_allowlist_nao_esconde_achado(self) -> None:
        entradas = [
            tarefa("Tarefa Agendada", r"\AgendadorToDo-KeepAlive", "Ready",
                   r"C:\x\python.exe", "k.py"),
            tarefa("Tarefa Agendada", r"\IF-Motor", "Ready",
                   r"C:\Python311\pythonw.exe", "--loop"),
        ]
        avaliadas = vj.avaliar(entradas, ["AgendadorToDo-KeepAlive"])
        self.assertEqual(vj.contar_visivel_capaz(avaliadas), 1)
        por_nome = {e["nome"]: e for e in avaliadas}
        achado = por_nome[r"\AgendadorToDo-KeepAlive"]
        self.assertEqual(achado["classificacao"], "visivel-capaz")
        self.assertIs(achado["na_allowlist"], True)
        self.assertEqual(por_nome[r"\IF-Motor"]["classificacao"], "oculto")
        self.assertIs(por_nome[r"\IF-Motor"]["na_allowlist"], False)


if __name__ == "__main__":
    unittest.main(verbosity=2)
