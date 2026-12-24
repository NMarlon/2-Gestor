#!/usr/bin/env python3
"""Testes de scripts/cron-disparar.py (gate pulado no disparo automatico).

Python puro (unittest), fixtures em diretorio temporario. Nunca toca o log real
do Fiscal nem o log do launcher real: todo cenario usa um JSONL temporario
montado via despachante.py --log <tmp> registrar-ordem.
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT_DIR = HERE.parent
CRON = SCRIPT_DIR / "cron-disparar.py"
DESPACHANTE = Path(r"C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py")


def registrar_ordem(log: Path, order_id: str, gate: str | None = None) -> None:
    cmd = [
        sys.executable,
        str(DESPACHANTE),
        "--log", str(log),
        "registrar-ordem",
        "--order-id", order_id,
        "--projeto", "IF",
        "--origem", "DEV via MegaMan",
        "--decisao", "2026-12-24 03:00",
        "--descricao", f"Ordem de teste {order_id}",
        "--ator", "megaman",
    ]
    if gate:
        cmd += ["--gate", gate]
    cp = subprocess.run(
        cmd, capture_output=True, text=True, encoding="utf-8",
        errors="replace", shell=False,
    )
    if cp.returncode != 0:
        raise AssertionError(
            f"registrar-ordem falhou ({cp.returncode}): {order_id}\n"
            f"stdout={cp.stdout}\nstderr={cp.stderr}"
        )


def rodar_cron(despachante_log: Path, log_arquivo: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [
            sys.executable,
            str(CRON),
            "--dry-run",
            "--simular-agora", "2026-12-24T12:00",
            "--despachante", str(DESPACHANTE),
            "--despachante-log", str(despachante_log),
            "--log-arquivo", str(log_arquivo),
        ],
        capture_output=True, text=True, encoding="utf-8",
        errors="replace", shell=False,
    )


class CronGateTest(unittest.TestCase):

    def test_gate_e_pulado_e_proxima_sem_gate_e_escolhida(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            log = base / "industries-flow.jsonl"
            saida_log = base / "estado-disparo.jsonl"
            registrar_ordem(log, "IF-20261224-201", gate="GATE: aguardando decisao")
            registrar_ordem(log, "IF-20261224-202")
            cp = rodar_cron(log, saida_log)

            self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
            self.assertEqual(
                cp.stdout.strip(),
                "dry-run: dispararia IF-20261224-202 projeto=IF perfil=default",
            )
            self.assertFalse(saida_log.exists())

    def test_so_ordem_com_gate_gera_skip_gate(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            log = base / "industries-flow.jsonl"
            saida_log = base / "estado-disparo.jsonl"
            registrar_ordem(log, "IF-20261224-211", gate="GATE: aguardando decisao")
            cp = rodar_cron(log, saida_log)

            self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
            self.assertEqual(cp.stdout.strip(), "skip: gate IF-20261224-211")
            self.assertFalse(saida_log.exists())

    def test_ordem_sem_gate_continua_sendo_disparada(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            log = base / "industries-flow.jsonl"
            saida_log = base / "estado-disparo.jsonl"
            registrar_ordem(log, "IF-20261224-221")
            cp = rodar_cron(log, saida_log)

            self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
            self.assertEqual(
                cp.stdout.strip(),
                "dry-run: dispararia IF-20261224-221 projeto=IF perfil=default",
            )
            self.assertFalse(saida_log.exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
