#!/usr/bin/env python3
"""Testes de scripts/cron-disparar.py (gate pulado no disparo automatico).

Python puro (unittest), fixtures em diretorio temporario. Nunca toca o log real
do Fiscal nem o log do launcher real: todo cenario usa um JSONL temporario
montado via despachante.py --log <tmp> registrar-ordem.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import re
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


def rodar_cron_raw(
    despachante_log: Path,
    log_arquivo: Path,
    claims_dir: Path,
    *,
    dry_run: bool = False,
    comando_disparo: str | None = None,
    claim_ttl_min: str | None = None,
    ponte: Path | None = None,
) -> subprocess.CompletedProcess:
    cmd = [
        sys.executable,
        str(CRON),
        "--simular-agora", "2026-12-24T12:00",
        "--despachante", str(DESPACHANTE),
        "--despachante-log", str(despachante_log),
        "--log-arquivo", str(log_arquivo),
        "--claims-dir", str(claims_dir),
    ]
    if dry_run:
        cmd.append("--dry-run")
    if comando_disparo:
        cmd += ["--comando-disparo", comando_disparo]
    if claim_ttl_min is not None:
        cmd += ["--claim-ttl-min", claim_ttl_min]
    if ponte is not None:
        cmd += ["--ponte", str(ponte)]
    return subprocess.run(
        cmd, capture_output=True, text=True, encoding="utf-8",
        errors="replace", shell=False,
    )


def escrever_fake_ponte(caminho: Path, captura: Path, *, saida: str,
                        exit_code: int, stderr: bool = False) -> Path:
    stream = "sys.stderr" if stderr else "sys.stdout"
    codigo = (
        "import json, sys\n"
        "from pathlib import Path\n"
        f"CAMINHO = Path({str(captura)!r})\n"
        "try:\n"
        "    dados = json.loads(CAMINHO.read_text(encoding='utf-8'))\n"
        "except Exception:\n"
        "    dados = {'chamadas': []}\n"
        "dados['chamadas'].append(sys.argv[1:])\n"
        "CAMINHO.write_text(json.dumps(dados, ensure_ascii=False), encoding='utf-8')\n"
        f"{stream}.write({saida!r} + '\\n')\n"
        f"sys.exit({exit_code})\n"
    )
    caminho.write_text(codigo, encoding="utf-8")
    return caminho


def escrever_claim(caminho: Path, order_id: str, *, pid, ts_epoch: float) -> str:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    dados = {
        "order_id": order_id,
        "projeto": "IF",
        "perfil": "default",
        "pid": pid,
        "ts": "2026-12-24T10:00:00-03:00",
        "ts_epoch": ts_epoch,
    }
    texto = json.dumps(dados, ensure_ascii=False, sort_keys=True) + "\n"
    caminho.write_text(texto, encoding="utf-8")
    return texto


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


class CronClaimTest(unittest.TestCase):

    def test_tick_duplo_segundo_pula(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            log = base / "industries-flow.jsonl"
            saida_log = base / "estado-disparo.jsonl"
            claims = base / "cron-disparo-claims"
            registrar_ordem(log, "IF-20261224-301")
            kwargs = dict(
                despachante_log=log, log_arquivo=saida_log, claims_dir=claims,
                comando_disparo="cmd /c echo",
            )
            cp1 = rodar_cron_raw(**kwargs)
            self.assertEqual(cp1.returncode, 2, cp1.stdout + cp1.stderr)
            m = re.match(
                r"^disparo: IF-20261224-301 projeto=IF perfil=default pid=(\d+)$",
                cp1.stdout.strip(),
            )
            self.assertIsNotNone(m, cp1.stdout)
            pid1 = int(m.group(1))

            claim_path = claims / "IF-20261224-301.json"
            self.assertTrue(claim_path.exists())
            claim = json.loads(claim_path.read_text(encoding="utf-8"))
            self.assertEqual(claim["order_id"], "IF-20261224-301")
            self.assertEqual(claim["projeto"], "IF")
            self.assertEqual(claim["perfil"], "default")
            self.assertEqual(claim["pid"], pid1)
            self.assertIn("ts", claim)
            self.assertIn("ts_epoch", claim)

            cp2 = rodar_cron_raw(**kwargs)
            self.assertEqual(cp2.returncode, 0, cp2.stdout + cp2.stderr)
            self.assertEqual(
                cp2.stdout.strip(),
                f"skip: disparo-em-andamento IF-20261224-301 pid={pid1}",
            )
            linhas = [
                json.loads(linha)
                for linha in saida_log.read_text(encoding="utf-8").splitlines()
                if linha.strip()
            ]
            disparos = [l for l in linhas if l.get("acao") == "disparo"]
            self.assertEqual(len(disparos), 1)
            self.assertEqual(disparos[0]["order_id"], "IF-20261224-301")
            claim2 = json.loads(claim_path.read_text(encoding="utf-8"))
            self.assertEqual(claim2["pid"], pid1)
            self.assertEqual(claim2["ts"], claim["ts"])
            self.assertEqual(claim2["ts_epoch"], claim["ts_epoch"])

    def test_claim_pid_vivo_pula_mesmo_vencido(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            log = base / "industries-flow.jsonl"
            saida_log = base / "estado-disparo.jsonl"
            claims = base / "cron-disparo-claims"
            registrar_ordem(log, "IF-20261224-302")
            pid = os.getpid()
            claim_path = claims / "IF-20261224-302.json"
            antes = escrever_claim(claim_path, "IF-20261224-302", pid=pid, ts_epoch=1000.0)
            cp = rodar_cron_raw(
                log, saida_log, claims, dry_run=True, comando_disparo="cmd /c echo",
            )
            self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
            self.assertEqual(
                cp.stdout.strip(),
                f"skip: disparo-em-andamento IF-20261224-302 pid={pid}",
            )
            self.assertFalse(saida_log.exists())
            self.assertEqual(claim_path.read_text(encoding="utf-8"), antes)

    def test_claim_vencido_e_pid_morto_retoma(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            log = base / "industries-flow.jsonl"
            saida_log = base / "estado-disparo.jsonl"
            claims = base / "cron-disparo-claims"
            registrar_ordem(log, "IF-20261224-303")
            claim_path = claims / "IF-20261224-303.json"
            escrever_claim(claim_path, "IF-20261224-303", pid=999999, ts_epoch=1000.0)
            cp = rodar_cron_raw(
                log, saida_log, claims, comando_disparo="cmd /c echo",
            )
            self.assertEqual(cp.returncode, 2, cp.stdout + cp.stderr)
            m = re.match(
                r"^disparo: IF-20261224-303 projeto=IF perfil=default pid=(\d+)$",
                cp.stdout.strip(),
            )
            self.assertIsNotNone(m, cp.stdout)
            pid1 = int(m.group(1))
            claim = json.loads(claim_path.read_text(encoding="utf-8"))
            self.assertNotEqual(claim["pid"], 999999)
            self.assertEqual(claim["pid"], pid1)
            self.assertGreater(claim["ts_epoch"], 1000.0)

    def test_dry_run_com_claim_ativo_pula_sem_gravar(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            log = base / "industries-flow.jsonl"
            saida_log = base / "estado-disparo.jsonl"
            claims = base / "cron-disparo-claims"
            registrar_ordem(log, "IF-20261224-304")
            timestamp = dt.datetime(2026, 12, 24, 12, 0, tzinfo=dt.timezone(dt.timedelta(hours=-3)))
            claim_path = claims / "IF-20261224-304.json"
            antes = escrever_claim(
                claim_path, "IF-20261224-304", pid=None, ts_epoch=timestamp.timestamp(),
            )
            cp = rodar_cron_raw(log, saida_log, claims, dry_run=True)
            self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
            self.assertEqual(
                cp.stdout.strip(),
                "skip: disparo-em-andamento IF-20261224-304 pid=None",
            )
            self.assertFalse(saida_log.exists())
            self.assertEqual(claim_path.read_text(encoding="utf-8"), antes)

    def test_claim_stale_dry_run_nao_grava(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            log = base / "industries-flow.jsonl"
            saida_log = base / "estado-disparo.jsonl"
            claims = base / "cron-disparo-claims"
            registrar_ordem(log, "IF-20261224-305")
            claim_path = claims / "IF-20261224-305.json"
            antes = escrever_claim(claim_path, "IF-20261224-305", pid=999999, ts_epoch=1000.0)
            cp = rodar_cron_raw(log, saida_log, claims, dry_run=True)
            self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
            self.assertEqual(
                cp.stdout.strip(),
                "dry-run: dispararia IF-20261224-305 projeto=IF perfil=default",
            )
            self.assertFalse(saida_log.exists())
            self.assertEqual(claim_path.read_text(encoding="utf-8"), antes)


class CronPonteTest(unittest.TestCase):
    """Caminho novo (IF-20261225-005): disparo por ponte_api_perfil.py despachar."""

    TEXTO = (
        "Voce e o gestor do projeto IF. Execute a ordem {oid} ja aprovada e "
        "registrada no despachante (status em 2.3 - Fiscal). Fluxo normal; "
        "relato curto ao final. Nao repasse a ordem a outro perfil."
    )

    def test_disparo_usa_ponte_e_sessao_persistente(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            log = base / "industries-flow.jsonl"
            saida_log = base / "estado-disparo.jsonl"
            claims = base / "cron-disparo-claims"
            captura = base / "captura.json"
            oid = "IF-20261224-401"
            registrar_ordem(log, oid)
            fake = escrever_fake_ponte(
                base / "fake_ponte.py", captura,
                saida=json.dumps({
                    "evento": "despacho", "order_id": oid, "perfil": "default",
                    "run_id": "run_teste_1", "session_id": "ses_teste_1",
                }),
                exit_code=0,
            )
            cp = rodar_cron_raw(
                log, saida_log, claims, ponte=fake,
            )
            self.assertEqual(cp.returncode, 2, cp.stdout + cp.stderr)
            m = re.match(
                rf"^disparo: {oid} projeto=IF perfil=default pid=(\d+)$",
                cp.stdout.strip(),
            )
            self.assertIsNotNone(m, cp.stdout)
            pid = int(m.group(1))

            chamadas = json.loads(captura.read_text(encoding="utf-8"))["chamadas"]
            self.assertEqual(len(chamadas), 1)
            argv = chamadas[0]
            self.assertEqual(
                argv,
                [
                    "despachar", "--order", oid, "--perfil", "default",
                    "--projeto", "IF", "--mensagem", self.TEXTO.format(oid=oid),
                    "--json",
                ],
            )
            self.assertNotIn("-z", argv)

            claim = json.loads(
                (claims / f"{oid}.json").read_text(encoding="utf-8")
            )
            self.assertEqual(claim["pid"], pid)
            self.assertEqual(claim["run_id"], "run_teste_1")
            self.assertEqual(claim["session_id"], "ses_teste_1")

            linhas = [
                json.loads(linha)
                for linha in saida_log.read_text(encoding="utf-8").splitlines()
                if linha.strip()
            ]
            disparos = [l for l in linhas if l.get("acao") == "disparo"]
            self.assertEqual(len(disparos), 1)
            self.assertEqual(disparos[0]["order_id"], oid)
            self.assertEqual(disparos[0]["run_id"], "run_teste_1")
            self.assertEqual(disparos[0]["session_id"], "ses_teste_1")

    def test_ponte_skip_vira_skip_e_remove_claim(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            log = base / "industries-flow.jsonl"
            saida_log = base / "estado-disparo.jsonl"
            claims = base / "cron-disparo-claims"
            captura = base / "captura.json"
            oid = "IF-20261224-402"
            registrar_ordem(log, oid)
            fake = escrever_fake_ponte(
                base / "fake_ponte.py", captura,
                saida="skip: ordem-em-andamento IF-20261224-999 status=running",
                exit_code=2,
            )
            cp = rodar_cron_raw(log, saida_log, claims, ponte=fake)
            self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
            self.assertIn("skip: ponte:", cp.stdout)
            self.assertIn("ordem-em-andamento IF-20261224-999", cp.stdout)
            self.assertFalse((claims / f"{oid}.json").exists())

            linhas = [
                json.loads(linha)
                for linha in saida_log.read_text(encoding="utf-8").splitlines()
                if linha.strip()
            ]
            skips = [l for l in linhas if l.get("acao") == "skip"]
            self.assertEqual(len(skips), 1)
            self.assertIn("ordem-em-andamento IF-20261224-999", skips[0]["motivo"])

    def test_ponte_erro_sai_1_e_remove_claim(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            log = base / "industries-flow.jsonl"
            saida_log = base / "estado-disparo.jsonl"
            claims = base / "cron-disparo-claims"
            captura = base / "captura.json"
            oid = "IF-20261224-403"
            registrar_ordem(log, oid)
            fake = escrever_fake_ponte(
                base / "fake_ponte.py", captura,
                saida="erro: falha de rede", exit_code=1, stderr=True,
            )
            cp = rodar_cron_raw(log, saida_log, claims, ponte=fake)
            self.assertEqual(cp.returncode, 1, cp.stdout + cp.stderr)
            saida = cp.stdout + cp.stderr
            self.assertIn("erro:", saida)
            self.assertIn("ponte_api_perfil.py despachar falhou", saida)
            self.assertFalse((claims / f"{oid}.json").exists())
            linhas = []
            if saida_log.exists():
                linhas = [
                    json.loads(linha)
                    for linha in saida_log.read_text(encoding="utf-8").splitlines()
                    if linha.strip()
                ]
            self.assertEqual(
                [l for l in linhas if l.get("acao") == "disparo"], []
            )

    def test_disparo_duplo_ponte_uma_vez(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            log = base / "industries-flow.jsonl"
            saida_log = base / "estado-disparo.jsonl"
            claims = base / "cron-disparo-claims"
            captura = base / "captura.json"
            oid = "IF-20261224-404"
            registrar_ordem(log, oid)
            fake = escrever_fake_ponte(
                base / "fake_ponte.py", captura,
                saida=json.dumps({
                    "evento": "despacho", "order_id": oid, "perfil": "default",
                    "run_id": "run_teste_2", "session_id": "ses_teste_2",
                }),
                exit_code=0,
            )
            cp1 = rodar_cron_raw(log, saida_log, claims, ponte=fake)
            self.assertEqual(cp1.returncode, 2, cp1.stdout + cp1.stderr)
            cp2 = rodar_cron_raw(log, saida_log, claims, ponte=fake)
            self.assertEqual(cp2.returncode, 0, cp2.stdout + cp2.stderr)
            self.assertIn("skip: disparo-em-andamento", cp2.stdout)

            chamadas = json.loads(captura.read_text(encoding="utf-8"))["chamadas"]
            self.assertEqual(len(chamadas), 1)
            linhas = [
                json.loads(linha)
                for linha in saida_log.read_text(encoding="utf-8").splitlines()
                if linha.strip()
            ]
            self.assertEqual(
                len([l for l in linhas if l.get("acao") == "disparo"]), 1
            )
            self.assertGreaterEqual(
                len([
                    l for l in linhas
                    if l.get("acao") == "skip"
                    and "disparo-em-andamento" in str(l.get("motivo"))
                ]),
                1,
            )
            self.assertEqual(
                len(list(claims.glob(f"{oid}.json"))), 1
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
