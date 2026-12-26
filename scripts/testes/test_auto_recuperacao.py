#!/usr/bin/env python3
"""Testes de scripts/auto_recuperacao.py (Fase B5, IF-20261224-003).

Roda o script real por subprocesso, com fakes em diretorio temporario:
despachante, ponte, cron e hermes falsos; log do Fiscal fixture; stub HTTP
local para /health. Nunca toca log/registro/gateway/Hermes reais.

Uso: python scripts/testes/test_auto_recuperacao.py -v
"""
from __future__ import annotations

import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SCRIPT = AQUI.parent / "auto_recuperacao.py"

FAKE_DESPACHANTE = r'''
import json, os, sys
argv = sys.argv[1:]
if "status" in argv:
    path = os.environ.get("FAKE_STATUS_JSON")
    if path and os.path.exists(path):
        print(open(path, "r", encoding="utf-8").read())
    else:
        print(json.dumps({"em_execucao": [], "proxima_aprovada": None, "ordens": [], "pausa": False}))
    sys.exit(int(os.environ.get("FAKE_STATUS_EXIT", "0")))
if "ociosidade" in argv:
    rec = os.environ.get("FAKE_OCIOSIDADE_RECORD")
    if rec:
        with open(rec, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(argv) + "\n")
    path = os.environ.get("FAKE_OCIOSIDADE_JSON")
    if path and os.path.exists(path):
        print(open(path, "r", encoding="utf-8").read())
    else:
        print(json.dumps({"proxima": None, "em_execucao": [], "pausa": False}))
    sys.exit(int(os.environ.get("FAKE_OCIOSIDADE_EXIT", "0")))
sys.exit(0)
'''

FAKE_PONTE = r'''
import json, os, sys
argv = sys.argv[1:]
rec = os.environ.get("FAKE_PONTE_RECORD")
if rec:
    with open(rec, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(argv) + "\n")
if "contingencia" in argv:
    code = int(os.environ.get("FAKE_PONTE_CONTINGENCIA_EXIT", "0"))
    out = os.environ.get("FAKE_PONTE_CONTINGENCIA_OUT")
    if out:
        print(out)
    elif code == 2:
        print("skip: teto-contingencias fake (escale ao MegaMan)")
    else:
        print("contingencia ok fake")
    sys.exit(code)
if "status" in argv:
    path = os.environ.get("FAKE_PONTE_STATUS")
    if path and os.path.exists(path):
        print(open(path, "r", encoding="utf-8").read())
    else:
        print("[]")
    sys.exit(0)
sys.exit(0)
'''

FAKE_CRON = r'''
import json, os, sys
argv = sys.argv[1:]
rec = os.environ.get("FAKE_CRON_RECORD")
if rec:
    with open(rec, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(argv) + "\n")
print(os.environ.get("FAKE_CRON_OUT", "disparo: fake IF-NEXT projeto=IF perfil=default pid=123"))
sys.exit(int(os.environ.get("FAKE_CRON_EXIT", "2")))
'''

FAKE_HERMES = r'''
import json, os, sys
rec = os.environ.get("FAKE_HERMES_RECORD")
if rec:
    with open(rec, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(sys.argv[1:]) + "\n")
'''


class HealthStub:
    def __init__(self):
        self.code = 200
        self.corpo = {"status": "ok", "platform": "hermes-agent", "version": "1.0.5"}
        stub = self

        class Handler(BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"

            def log_message(self, fmt, *args):
                return

            def do_GET(self):
                corpo = json.dumps(stub.corpo).encode("utf-8")
                self.send_response(stub.code)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(corpo)))
                self.end_headers()
                self.wfile.write(corpo)

        self.servidor = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.servidor.daemon_threads = True
        self.thread = threading.Thread(target=self.servidor.serve_forever, daemon=True)
        self.thread.start()
        self.base_url = f"http://127.0.0.1:{self.servidor.server_address[1]}"

    def fechar(self):
        try:
            self.servidor.shutdown()
            self.servidor.server_close()
        except Exception:
            pass
        self.thread.join(timeout=5)


class TestAutoRecuperacao(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="auto_recuperacao_")
        self.base = Path(self.tmp.name)
        self.saida_dir = self.base / "saida"
        self.journal = self.base / "auto-recuperacao.jsonl"
        self.estado = self.base / "auto-recuperacao-estado.json"
        self.log_fiscal = self.base / "industries-flow.jsonl"
        self.registro_ponte = self.base / "ponte-registro.jsonl"
        self.hermes_home = self.base / "hermes"

        self.fake_despachante = self.base / "fake_despachante.py"
        self.fake_ponte = self.base / "fake_ponte.py"
        self.fake_cron = self.base / "fake_cron.py"
        self.fake_hermes = self.base / "fake_hermes.py"
        self.fake_despachante.write_text(FAKE_DESPACHANTE, encoding="utf-8")
        self.fake_ponte.write_text(FAKE_PONTE, encoding="utf-8")
        self.fake_cron.write_text(FAKE_CRON, encoding="utf-8")
        self.fake_hermes.write_text(FAKE_HERMES, encoding="utf-8")

        self.status_json = self.base / "status.json"
        self.ponte_status_json = self.base / "ponte_status.json"
        self.ociosidade_json = self.base / "ociosidade.json"
        self.ponte_record = self.base / "ponte-record.jsonl"
        self.ociosidade_record = self.base / "ociosidade-record.jsonl"
        self.cron_record = self.base / "cron-record.jsonl"
        self.hermes_record = self.base / "hermes-record.jsonl"

        self.stub = HealthStub()
        self.hermes_cmd = f'"{sys.executable}" "{self.fake_hermes}"'

        # defaults: sem bloqueios
        self.set_status()
        self.set_ponte_status([])
        self.set_ociosidade({"proxima": None, "em_execucao": [], "pausa": False})
        self.log_fiscal.write_text("", encoding="utf-8")

    def tearDown(self):
        self.stub.fechar()
        self.tmp.cleanup()

    # ------------------------------------------------------------------ helpers
    def set_status(self, **over):
        obj = {
            "em_execucao": [],
            "proxima_aprovada": None,
            "pausa": False,
            "pausa_motivo": None,
            "ordens": [],
        }
        obj.update(over)
        self.status_json.write_text(json.dumps(obj), encoding="utf-8")

    def set_ponte_status(self, itens):
        self.ponte_status_json.write_text(json.dumps(itens), encoding="utf-8")

    def set_ociosidade(self, obj):
        self.ociosidade_json.write_text(json.dumps(obj), encoding="utf-8")

    def ordem(self, oid, projeto="IF", estado="em_execucao", despachada=True, fechada=False):
        return {
            "order_id": oid,
            "projeto": projeto,
            "estado": estado,
            "despachada": despachada,
            "fechada": fechada,
            "gate": None,
        }

    def cli(self, *args, env_extra=None):
        env = dict(os.environ)
        env.pop("HERMES_HOME", None)
        env.update({
            "FAKE_STATUS_JSON": str(self.status_json),
            "FAKE_PONTE_STATUS": str(self.ponte_status_json),
            "FAKE_OCIOSIDADE_JSON": str(self.ociosidade_json),
            "FAKE_PONTE_RECORD": str(self.ponte_record),
            "FAKE_OCIOSIDADE_RECORD": str(self.ociosidade_record),
            "FAKE_CRON_RECORD": str(self.cron_record),
            "FAKE_HERMES_RECORD": str(self.hermes_record),
            "FAKE_CRON_EXIT": "2",
            "FAKE_PONTE_CONTINGENCIA_EXIT": "0",
        })
        if env_extra:
            env.update({k: str(v) for k, v in env_extra.items()})
        cmd = [
            sys.executable,
            str(SCRIPT),
            *args,
            "--despachante-script", str(self.fake_despachante),
            "--ponte-script", str(self.fake_ponte),
            "--cron-script", str(self.fake_cron),
            "--hermes-cmd", self.hermes_cmd,
            "--log-fiscal", str(self.log_fiscal),
            "--registro-ponte", str(self.registro_ponte),
            "--saida-dir", str(self.saida_dir),
            "--journal", str(self.journal),
            "--estado", str(self.estado),
            "--base-url", self.stub.base_url,
            "--hermes-home", str(self.hermes_home),
            "--timeout", "1",
        ]
        return subprocess.run(
            cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
            shell=False, env=env,
        )

    def ler_jsonl(self, path):
        if not path.exists():
            return []
        return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

    def esperar_linhas(self, path, n, timeout=5.0):
        fim = time.time() + timeout
        while time.time() < fim:
            if path.exists() and len(self.ler_jsonl(path)) >= n:
                return self.ler_jsonl(path)
            time.sleep(0.05)
        return self.ler_jsonl(path)

    def arquivos(self, pasta):
        if not pasta.exists():
            return []
        return sorted(str(p.relative_to(pasta)) for p in pasta.rglob("*") if p.is_file())

    def escalacoes(self):
        if not self.saida_dir.exists():
            return []
        return sorted(self.saida_dir.glob("escalacao-*.md"))

    # 1 -----------------------------------------------------------------------
    def test_1_detectar_sem_bloqueio(self):
        r = self.cli("detectar", "--json")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(json.loads(r.stdout), {"bloqueios": []})
        self.assertFalse(self.saida_dir.exists())
        self.assertFalse(self.journal.exists())
        self.assertFalse(self.estado.exists())

    # 2 -----------------------------------------------------------------------
    def test_2_hermes_fora_detecta_dry_run_e_executa(self):
        self.stub.code = 503
        self.set_status(proxima_aprovada="IF-NEXT")

        d = self.cli("detectar", "--json")
        self.assertEqual(d.returncode, 0, d.stdout + d.stderr)
        dados = json.loads(d.stdout)
        self.assertEqual(len(dados["bloqueios"]), 1)
        b = dados["bloqueios"][0]
        self.assertEqual(b["tipo"], "hermes_fora")
        self.assertIsNone(b["order_id"])
        self.assertEqual(set(b.keys()), {"tipo", "order_id", "projeto", "evidencia"})
        self.assertIn("503", b["evidencia"])

        dry = self.cli("executar", "--dry-run", "--json", "--now", "2026-12-24T12:00:00Z")
        self.assertEqual(dry.returncode, 2, dry.stdout + dry.stderr)
        self.assertFalse(self.saida_dir.exists())
        self.assertFalse(self.journal.exists())
        self.assertFalse(self.estado.exists())
        self.assertFalse(self.cron_record.exists())

        r = self.cli("executar", "--json", "--now", "2026-12-24T12:00:00Z")
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
        esc = self.saida_dir / "escalacao-hermes_fora-global-20261224T120000Z.md"
        self.assertTrue(esc.exists())
        txt = esc.read_text(encoding="utf-8")
        self.assertIn("hermes_fora", txt)
        self.assertIn("503", txt)
        self.assertIn("exit=2", txt)
        self.assertIn("IF-NEXT", txt)
        self.assertEqual(len(self.ler_jsonl(self.cron_record)), 1)
        journal = self.ler_jsonl(self.journal)
        self.assertTrue(any(j["acao"] == "rio" and j["exit"] == 2 for j in journal))
        self.assertTrue(any(j["acao"] == "escalacao" for j in journal))

    # 3 -----------------------------------------------------------------------
    def test_3_sessao_parada_inventario_e_contingencia(self):
        self.set_status(em_execucao=["IF-TEST-1"], ordens=[self.ordem("IF-TEST-1")])
        self.set_ponte_status([{
            "order_id": "IF-TEST-1", "perfil": "default", "run_id": "run-1",
            "status": "running", "idade_s": 3600, "inatividade_s": 3000, "travada": True,
        }])
        self.set_ociosidade({
            "proxima": {"order_id": "IF-NEXT", "projeto": "IF"},
            "em_execucao": ["IF-TEST-1"],
            "pausa": False,
        })
        eventos = [
            {"seq": 1, "tipo": "despacho", "order_id": "IF-TEST-1", "projeto": "IF",
             "resultado": "despachada", "ts": "2026-12-24T09:00:00Z",
             "repos": [{"caminho": r"C:\MarlonScripts\2-Gestor", "base": "abc123"}]},
            {"seq": 2, "tipo": "brief", "order_id": "IF-TEST-1", "resultado": "registrado",
             "ts": "2026-12-24T09:05:00Z"},
            {"seq": 3, "tipo": "comentario", "order_id": "IF-TEST-1", "resultado": "sem relato ainda",
             "ts": "2026-12-24T09:10:00Z"},
        ]
        self.log_fiscal.write_text(
            "\n".join(json.dumps(e) for e in eventos) + "\n", encoding="utf-8"
        )

        r = self.cli("executar", "--json", "--now", "2026-12-24T12:00:00Z")
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)

        nota = self.saida_dir / "retomada-IF-TEST-1-1.md"
        self.assertTrue(nota.exists())
        txt = nota.read_text(encoding="utf-8")
        self.assertIn("IF-TEST-1", txt)
        self.assertIn("projeto:** IF", txt)
        self.assertIn("estado=em_execucao", txt)
        self.assertIn("em_execucao=sim", txt)
        self.assertIn("seq", txt)
        self.assertIn("despacho", txt)
        self.assertIn("2-Gestor", txt)
        self.assertIn("abc123", txt)
        self.assertIn("relato: ausente", txt)
        self.assertIn("fechamento: ausente", txt)
        self.assertIn("brief: presente", txt)
        self.assertIn("não reenvie a ordem; continue do inventário", txt)

        # fake ponte gravou argv; o contingencia foi chamado com a nota
        calls = self.ler_jsonl(self.ponte_record)
        conts = [c for c in calls if "contingencia" in c]
        self.assertEqual(len(conts), 1)
        argv = conts[0]
        self.assertIn("--order", argv)
        self.assertEqual(argv[argv.index("--order") + 1], "IF-TEST-1")
        self.assertEqual(argv[argv.index("--arquivo") + 1], str(nota))
        self.assertIn("--motivo", argv)
        self.assertIn("sessao parada", argv[argv.index("--motivo") + 1])
        self.assertIn("20 min", argv[argv.index("--motivo") + 1])

        # ociosidade chamada e registrada na escalacao
        ocio = self.ler_jsonl(self.ociosidade_record)
        self.assertEqual(len(ocio), 1)
        self.assertIn("ociosidade", ocio[0])
        self.assertIn("--limite-min", ocio[0])
        escs = self.escalacoes()
        self.assertEqual(len(escs), 1)
        etxt = escs[0].read_text(encoding="utf-8")
        self.assertIn("IF-NEXT", etxt)
        self.assertIn("ociosidade", etxt)

        journal = self.ler_jsonl(self.journal)
        ret = [j for j in journal if j["acao"] == "retomada"]
        self.assertEqual(len(ret), 1)
        self.assertEqual(ret[0]["exit"], 0)
        self.assertEqual(ret[0]["resultado"], "ok")
        est = json.loads(self.estado.read_text(encoding="utf-8"))
        self.assertEqual(est["ordens"]["IF-TEST-1"]["retomadas"], 1)

    # 4 -----------------------------------------------------------------------
    def test_4_sessao_parada_contingencia_exit2_sem_retry(self):
        self.set_status(em_execucao=["IF-TEST-1"], ordens=[self.ordem("IF-TEST-1")])
        self.set_ponte_status([{
            "order_id": "IF-TEST-1", "perfil": "default", "run_id": "run-1",
            "status": "running", "idade_s": 3600, "inatividade_s": 3000, "travada": True,
        }])
        r = self.cli(
            "executar", "--json", "--now", "2026-12-24T12:00:00Z",
            env_extra={"FAKE_PONTE_CONTINGENCIA_EXIT": "2"},
        )
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
        calls = [c for c in self.ler_jsonl(self.ponte_record) if "contingencia" in c]
        self.assertEqual(len(calls), 1)
        escs = self.escalacoes()
        self.assertEqual(len(escs), 1)
        etxt = escs[0].read_text(encoding="utf-8").lower()
        self.assertIn("teto", etxt)
        self.assertIn("exit=2", etxt)
        ret = [j for j in self.ler_jsonl(self.journal) if j["acao"] == "retomada"]
        self.assertEqual(len(ret), 1)
        self.assertEqual(ret[0]["exit"], 2)
        self.assertEqual(ret[0]["resultado"], "skip-teto")

    # 5 -----------------------------------------------------------------------
    def test_5_teto_max_retomadas_nao_chama_contingencia(self):
        self.set_status(em_execucao=["IF-TEST-2"], ordens=[self.ordem("IF-TEST-2")])
        self.set_ponte_status([{
            "order_id": "IF-TEST-2", "perfil": "default", "run_id": "run-2",
            "status": "running", "idade_s": 3600, "inatividade_s": 3000, "travada": True,
        }])
        self.estado.write_text(json.dumps({
            "schema": 1,
            "atualizado_em": "2026-12-24T08:00:00Z",
            "ordens": {"IF-TEST-2": {"retomadas": 2, "ultima_retomada": "2026-12-24T08:00:00Z"}},
            "bloqueios": {},
        }), encoding="utf-8")
        r = self.cli("executar", "--json", "--now", "2026-12-24T12:00:00Z")
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
        calls = [c for c in self.ler_jsonl(self.ponte_record) if "contingencia" in c]
        self.assertEqual(calls, [])
        self.assertFalse((self.saida_dir / "retomada-IF-TEST-2-3.md").exists())
        escs = self.escalacoes()
        self.assertEqual(len(escs), 1)
        etxt = escs[0].read_text(encoding="utf-8")
        self.assertIn("teto de retomadas atingido — decisão do MegaMan", etxt)
        journal = self.ler_jsonl(self.journal)
        self.assertTrue(any(j["acao"] == "skip" and j["resultado"] == "teto-retomadas" for j in journal))

    # 6 -----------------------------------------------------------------------
    def test_6_agents_soul_sinal_escalacao_nota_hermes_cooldown_teto(self):
        self.set_status(em_execucao=["IF-TEST-3"], ordens=[self.ordem("IF-TEST-3", projeto="IF")])
        self.set_ponte_status([])

        s = self.cli(
            "sinalizar", "--tipo", "agents_soul", "--order", "IF-TEST-3",
            "--perfil", "default", "--detalhe", "bloqueio AGENTS/SOUL",
            "--now", "2026-12-24T10:00:00Z",
        )
        self.assertEqual(s.returncode, 0, s.stdout + s.stderr)
        sinal_path = self.saida_dir / "sinais" / "agents_soul-IF-TEST-3.json"
        self.assertTrue(sinal_path.exists())
        self.assertIn(f"sinal ok {sinal_path}", s.stdout)
        sinal = json.loads(sinal_path.read_text(encoding="utf-8"))
        self.assertEqual(sinal["tipo"], "agents_soul")
        self.assertEqual(sinal["order_id"], "IF-TEST-3")
        self.assertEqual(sinal["perfil"], "default")
        self.assertEqual(sinal["detalhe"], "bloqueio AGENTS/SOUL")
        self.assertEqual(sinal["ts"], "2026-12-24T10:00:00Z")

        r = self.cli("executar", "--json", "--now", "2026-12-24T10:00:00Z")
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)

        escs = self.escalacoes()
        self.assertEqual(len(escs), 1)
        etxt = escs[0].read_text(encoding="utf-8")
        for trecho in ("AGENTS.md", "SOUL.md", "OpenCode", "regras 14/15", "texto literal"):
            self.assertIn(trecho, etxt)

        nota = self.saida_dir / "retomada-IF-TEST-3-1.md"
        self.assertTrue(nota.exists())
        ntxt = nota.read_text(encoding="utf-8")
        for trecho in ("OpenCode", "AGENTS.md", "SOUL.md", "brief", "não use a ferramenta do Hermes"):
            self.assertIn(trecho.lower(), ntxt.lower())

        chamadas = self.esperar_linhas(self.hermes_record, 1)
        self.assertEqual(len(chamadas), 1)
        argv = chamadas[0]
        self.assertEqual(argv[0:2], ["-p", "default"])
        self.assertEqual(argv[2], "-z")
        self.assertEqual(argv[3], ntxt)

        journal = self.ler_jsonl(self.journal)
        ret = [j for j in journal if j["acao"] == "retomada"]
        self.assertEqual(len(ret), 1)
        self.assertEqual(ret[0]["exit"], 0)
        self.assertTrue(self.estado.exists())

        # segunda execucao dentro do cooldown: nao repete escalacao nem retomada
        antes_esc = len(self.escalacoes())
        journal_antes = len(self.ler_jsonl(self.journal))
        r2 = self.cli("executar", "--json", "--now", "2026-12-24T10:05:00Z")
        self.assertEqual(r2.returncode, 0, r2.stdout + r2.stderr)
        self.assertEqual(len(self.escalacoes()), antes_esc)
        self.assertEqual(len(self.ler_jsonl(self.hermes_record)), 1)
        journal_depois = self.ler_jsonl(self.journal)
        esc_lines = [j for j in journal_depois if j["acao"] == "escalacao"]
        self.assertEqual(len(esc_lines), 1)
        self.assertGreaterEqual(len(journal_depois), journal_antes)

        # passado o cooldown: segunda retomada
        r3 = self.cli("executar", "--json", "--now", "2026-12-24T10:20:00Z")
        self.assertEqual(r3.returncode, 2, r3.stdout + r3.stderr)
        self.assertTrue((self.saida_dir / "retomada-IF-TEST-3-2.md").exists())
        chamadas = self.esperar_linhas(self.hermes_record, 2)
        self.assertEqual(len(chamadas), 2)
        est = json.loads(self.estado.read_text(encoding="utf-8"))
        self.assertEqual(est["ordens"]["IF-TEST-3"]["retomadas"], 2)

        # no teto de 2 retomadas nao dispara mais
        r4 = self.cli("executar", "--json", "--now", "2026-12-24T10:40:00Z")
        self.assertEqual(r4.returncode, 2, r4.stdout + r4.stderr)
        self.assertEqual(len(self.ler_jsonl(self.hermes_record)), 2)
        escs = self.escalacoes()
        self.assertTrue(any(
            "teto de retomadas atingido — decisão do MegaMan" in p.read_text(encoding="utf-8")
            for p in escs
        ))

    # 7 -----------------------------------------------------------------------
    def test_7_agents_soul_com_run_aberto_usa_contingencia(self):
        self.set_status(em_execucao=["IF-TEST-4"], ordens=[self.ordem("IF-TEST-4")])
        self.set_ponte_status([{
            "order_id": "IF-TEST-4", "perfil": "default", "run_id": "run-4",
            "status": "running", "idade_s": 10, "inatividade_s": 10, "travada": False,
        }])
        s = self.cli(
            "sinalizar", "--tipo", "agents_soul", "--order", "IF-TEST-4",
            "--detalhe", "bloqueio", "--now", "2026-12-24T12:00:00Z",
        )
        self.assertEqual(s.returncode, 0, s.stdout + s.stderr)
        r = self.cli("executar", "--json", "--now", "2026-12-24T12:00:00Z")
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
        conts = [c for c in self.ler_jsonl(self.ponte_record) if "contingencia" in c]
        self.assertEqual(len(conts), 1)
        argv = conts[0]
        self.assertEqual(argv[argv.index("--order") + 1], "IF-TEST-4")
        self.assertTrue(argv[argv.index("--arquivo") + 1].endswith("retomada-IF-TEST-4-1.md"))
        self.assertFalse(self.hermes_record.exists())
        ret = [j for j in self.ler_jsonl(self.journal) if j["acao"] == "retomada"]
        self.assertEqual(ret[0]["exit"], 0)
        self.assertEqual(ret[0]["resultado"], "ok")

    # 8 -----------------------------------------------------------------------
    def test_8_dry_run_nao_grava_nem_chama_fakes_de_acao(self):
        self.set_status(em_execucao=["IF-TEST-5"], ordens=[self.ordem("IF-TEST-5")])
        self.set_ponte_status([])
        self.cli("sinalizar", "--tipo", "agents_soul", "--order", "IF-TEST-5",
                 "--now", "2026-12-24T12:00:00Z")
        antes = self.arquivos(self.saida_dir)
        r = self.cli("executar", "--dry-run", "--json", "--now", "2026-12-24T12:00:00Z")
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
        dados = json.loads(r.stdout)
        self.assertTrue(dados["dry_run"])
        self.assertEqual(self.arquivos(self.saida_dir), antes)
        self.assertFalse(self.journal.exists())
        self.assertFalse(self.estado.exists())
        self.assertFalse(self.hermes_record.exists())
        self.assertFalse(self.cron_record.exists())
        self.assertFalse(self.ociosidade_record.exists())
        conts = [c for c in self.ler_jsonl(self.ponte_record) if "contingencia" in c]
        self.assertEqual(conts, [])

    # 9 -----------------------------------------------------------------------
    def test_9_estado_corrompido_nao_derruba(self):
        self.stub.code = 503
        self.set_status(proxima_aprovada="IF-NEXT")
        self.estado.write_text("{ isto nao e json", encoding="utf-8")
        r = self.cli("executar", "--json", "--now", "2026-12-24T12:00:00Z")
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
        est = json.loads(self.estado.read_text(encoding="utf-8"))
        self.assertEqual(est["schema"], 1)
        self.assertIn("hermes_fora|global", est["bloqueios"])
        self.assertTrue(self.journal.exists())

    # 10 ----------------------------------------------------------------------
    def test_10_json_e_executar_sem_bloqueio_silencioso(self):
        d = self.cli("detectar", "--json")
        self.assertEqual(d.returncode, 0, d.stdout + d.stderr)
        dados = json.loads(d.stdout)
        self.assertIsInstance(dados, dict)
        self.assertEqual(dados, {"bloqueios": []})

        r = self.cli("executar", "--json")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(r.stdout.strip(), "")
        r2 = self.cli("executar")
        self.assertEqual(r2.returncode, 0, r2.stdout + r2.stderr)
        self.assertEqual(r2.stdout.strip(), "")

        # formato do bloco no JSON quando ha bloqueio
        self.stub.code = 503
        self.set_status(proxima_aprovada="IF-NEXT")
        dj = self.cli("detectar", "--json")
        bloco = json.loads(dj.stdout)["bloqueios"][0]
        self.assertEqual(set(bloco.keys()), {"tipo", "order_id", "projeto", "evidencia"})


    # ------------------------------------------------------------------ helpers novos
    def criar_state_db(self, *, sessions=None, leases=None, admissions=None, messages=None):
        path = self.hermes_home / "state.db"
        path.parent.mkdir(parents=True, exist_ok=True)
        con = sqlite3.connect(str(path))
        try:
            con.execute(
                "CREATE TABLE IF NOT EXISTS sessions ("
                "id TEXT PRIMARY KEY, title TEXT, message_count INTEGER, "
                "api_call_count INTEGER, last_activity_at REAL, archived INTEGER DEFAULT 0, "
                "ended_at REAL)"
            )
            con.execute(
                "CREATE TABLE IF NOT EXISTS messages ("
                "id INTEGER PRIMARY KEY AUTOINCREMENT, session_id TEXT, timestamp REAL)"
            )
            con.execute(
                "CREATE TABLE IF NOT EXISTS session_turn_leases ("
                "conversation_id TEXT PRIMARY KEY, holder TEXT, acquired_at REAL, "
                "expires_at REAL)"
            )
            con.execute(
                "CREATE TABLE IF NOT EXISTS session_admissions ("
                "seq INTEGER PRIMARY KEY AUTOINCREMENT, admission_id TEXT UNIQUE, "
                "target_session_id TEXT, status TEXT, outcome TEXT, owner_epoch INTEGER)"
            )
            for sess in sessions or []:
                con.execute(
                    "INSERT OR REPLACE INTO sessions (id, title, message_count, "
                    "api_call_count, last_activity_at, archived, ended_at) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?)",
                    (
                        sess["id"], sess.get("title"), sess.get("message_count", 0),
                        sess.get("api_call_count", 0), sess.get("last_activity_at", 0),
                        sess.get("archived", 0), sess.get("ended_at"),
                    ),
                )
            for sid, ts in (messages or {}).items():
                con.execute("DELETE FROM messages WHERE session_id = ?", (sid,))
                con.execute(
                    "INSERT INTO messages (session_id, timestamp) VALUES (?, ?)", (sid, ts)
                )
            for lease in leases or []:
                con.execute(
                    "INSERT OR REPLACE INTO session_turn_leases "
                    "(conversation_id, holder, acquired_at, expires_at) VALUES (?, ?, ?, ?)",
                    (
                        lease["conversation_id"], lease["holder"],
                        lease.get("acquired_at", 0), lease["expires_at"],
                    ),
                )
            for adm in admissions or []:
                con.execute(
                    "INSERT INTO session_admissions "
                    "(seq, admission_id, target_session_id, status, outcome, owner_epoch) "
                    "VALUES (?, ?, ?, ?, ?, ?)",
                    (
                        adm["seq"], adm["admission_id"], adm["target_session_id"],
                        adm.get("status", "unknown"), adm.get("outcome"),
                        adm.get("owner_epoch"),
                    ),
                )
            con.commit()
        finally:
            con.close()
        return path

    def atualizar_admission(self, admission_id, status):
        con = sqlite3.connect(str(self.hermes_home / "state.db"))
        try:
            con.execute(
                "UPDATE session_admissions SET status = ? WHERE admission_id = ?",
                (status, admission_id),
            )
            con.commit()
        finally:
            con.close()

    # 11 ---------------------------------------------------------------------
    def test_11_sessao_presa_detecta_dry_run_escala_e_cooldown(self):
        t0 = 1798285200.0  # 2026-12-26T11:40:00Z (sabado)
        now0 = "2026-12-26T11:40:00Z"
        now1 = "2026-12-26T11:41:00Z"
        now6 = "2026-12-26T11:46:00Z"
        now62 = "2026-12-26T12:42:00Z"
        sid = "api_sessao_presa_1"
        holder = f"pid={os.getpid()}:turn={sid}:platform=api_server"
        ult_msg = t0 - 20 * 60  # 20 min antes
        self.criar_state_db(
            sessions=[{
                "id": sid, "title": "Sessao de ordem",
                "message_count": 42, "api_call_count": 17,
                "last_activity_at": ult_msg, "archived": 0, "ended_at": None,
            }],
            leases=[{
                "conversation_id": sid, "holder": holder,
                "acquired_at": t0, "expires_at": t0 + 7200,
            }],
            messages={sid: ult_msg},
        )
        self.set_status(em_execucao=["IF-TEST-PRESA"],
                        ordens=[self.ordem("IF-TEST-PRESA", projeto="IF")])
        self.set_ponte_status([{
            "order_id": "IF-TEST-PRESA", "projeto": "IF", "session_id": sid,
            "perfil": "default", "run_id": "run-p", "status": "running",
            "travada": False,
        }])

        # primeira leitura: so grava snapshot de contadores
        r0 = self.cli("executar", "--json", "--now", now0)
        self.assertEqual(r0.returncode, 0, r0.stdout + r0.stderr)
        self.assertTrue(self.estado.exists())
        est = json.loads(self.estado.read_text(encoding="utf-8"))
        self.assertEqual(est["sessoes"][sid]["message_count"], 42)
        self.assertEqual(est["sessoes"][sid]["api_call_count"], 17)

        # segunda leitura: contadores estaticos + mensagem velha + lease vivo
        d = self.cli("detectar", "--json", "--now", now1)
        self.assertEqual(d.returncode, 0, d.stdout + d.stderr)
        blocos = json.loads(d.stdout)["bloqueios"]
        presa = [b for b in blocos if b["tipo"] == "sessao_presa"]
        self.assertEqual(len(presa), 1, blocos)
        b = presa[0]
        self.assertEqual(set(b.keys()), {"tipo", "order_id", "projeto", "evidencia"})
        self.assertEqual(b["order_id"], "IF-TEST-PRESA")
        self.assertEqual(b["projeto"], "IF")
        for trecho in (sid, holder, "ultima_mensagem_ha_min=21.0",
                       "message_count=42", "api_call_count=17"):
            self.assertIn(trecho, b["evidencia"])

        # dry-run nao grava escalacao, journal nem altera estado
        status_antes = self.estado.read_text(encoding="utf-8")
        dry = self.cli("executar", "--dry-run", "--json", "--now", now1)
        self.assertEqual(dry.returncode, 2, dry.stdout + dry.stderr)
        self.assertEqual(self.escalacoes(), [])
        self.assertFalse(self.journal.exists())
        self.assertEqual(self.estado.read_text(encoding="utf-8"), status_antes)

        # execucao real grava escalacao de 1 pagina e journal
        r1 = self.cli("executar", "--json", "--now", now1)
        self.assertEqual(r1.returncode, 2, r1.stdout + r1.stderr)
        esc = self.saida_dir / f"escalacao-sessao_presa-{sid}-20261226T114100Z.md"
        self.assertTrue(esc.exists(), self.escalacoes())
        txt = esc.read_text(encoding="utf-8")
        self.assertIn("sessao_presa", txt)
        self.assertIn(sid, txt)
        self.assertIn("nao mata processo nem reenvia", txt)
        self.assertIn("message_count=42", txt)
        self.assertEqual(len(self.escalacoes()), 1)
        journal = self.ler_jsonl(self.journal)
        self.assertTrue(any(j["tipo"] == "sessao_presa" and j["acao"] == "escalacao" for j in journal))

        # dentro do cooldown de 60 min nao repete
        r2 = self.cli("executar", "--json", "--now", now6)
        self.assertEqual(r2.returncode, 0, r2.stdout + r2.stderr)
        self.assertEqual(len(self.escalacoes()), 1)
        self.assertTrue(any(j["acao"] == "skip" and j["resultado"] == "cooldown"
                            for j in self.ler_jsonl(self.journal)))

        # passado o cooldown, escala de novo
        r3 = self.cli("executar", "--json", "--now", now62)
        self.assertEqual(r3.returncode, 2, r3.stdout + r3.stderr)
        self.assertEqual(len(self.escalacoes()), 2)

    # 12 ---------------------------------------------------------------------
    def test_12_sessao_presa_contadores_mudando_nao_e_presa(self):
        t0 = 1798285200.0
        sid = "api_sessao_muda"
        holder = f"pid={os.getpid()}:turn={sid}"
        ult_msg = t0 - 20 * 60
        db = self.criar_state_db(
            sessions=[{
                "id": sid, "title": "Sessao ativa",
                "message_count": 10, "api_call_count": 5,
                "last_activity_at": ult_msg, "archived": 0, "ended_at": None,
            }],
            leases=[{
                "conversation_id": sid, "holder": holder,
                "acquired_at": t0, "expires_at": t0 + 3600,
            }],
            messages={sid: ult_msg},
        )
        r0 = self.cli("executar", "--json", "--now", "2026-12-26T11:40:00Z")
        self.assertEqual(r0.returncode, 0, r0.stdout + r0.stderr)

        # contadores evoluem entre as duas leituras -> nao e presa
        con = sqlite3.connect(str(db))
        try:
            con.execute(
                "UPDATE sessions SET message_count = 11, api_call_count = 6 WHERE id = ?",
                (sid,),
            )
            con.commit()
        finally:
            con.close()

        d = self.cli("detectar", "--json", "--now", "2026-12-26T11:41:00Z")
        self.assertEqual(d.returncode, 0, d.stdout + d.stderr)
        self.assertEqual(json.loads(d.stdout), {"bloqueios": []})
        r1 = self.cli("executar", "--json", "--now", "2026-12-26T11:41:00Z")
        self.assertEqual(r1.returncode, 0, r1.stdout + r1.stderr)
        self.assertEqual(self.escalacoes(), [])

    # 13 ---------------------------------------------------------------------
    def test_13_unknown_execution_detecta_escala_e_some_quando_status_muda(self):
        sid = "api_sessao_gestor_unknown"
        adm_id = "adm_unknown_128"
        self.criar_state_db(
            sessions=[{
                "id": sid, "title": "Gestor", "message_count": 20,
                "api_call_count": 8, "last_activity_at": 1798290000.0,
                "archived": 0, "ended_at": None,
            }],
            admissions=[{
                "seq": 128, "admission_id": adm_id, "target_session_id": sid,
                "status": "unknown", "outcome": None, "owner_epoch": 23,
            }],
        )

        d = self.cli("detectar", "--json", "--now", "2026-12-26T12:00:00Z")
        self.assertEqual(d.returncode, 0, d.stdout + d.stderr)
        blocos = json.loads(d.stdout)["bloqueios"]
        unk = [b for b in blocos if b["tipo"] == "unknown_execution"]
        self.assertEqual(len(unk), 1, blocos)
        b = unk[0]
        self.assertEqual(set(b.keys()), {"tipo", "order_id", "projeto", "evidencia"})
        for trecho in ("seq=128", f"admission_id={adm_id}",
                       f"target_session_id={sid}", "owner_epoch=23"):
            self.assertIn(trecho, b["evidencia"])

        r = self.cli("executar", "--json", "--now", "2026-12-26T12:00:00Z")
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
        esc = self.saida_dir / f"escalacao-unknown_execution-{sid}-20261226T120000Z.md"
        self.assertTrue(esc.exists(), self.escalacoes())
        txt = esc.read_text(encoding="utf-8")
        self.assertIn("unknown_execution", txt)
        self.assertIn("/discard", txt)
        self.assertIn("decisao do MegaMan", txt)
        self.assertIn(adm_id, txt)
        journal = self.ler_jsonl(self.journal)
        self.assertTrue(any(j["tipo"] == "unknown_execution" and j["acao"] == "escalacao"
                            for j in journal))
        self.assertEqual([c for c in self.ler_jsonl(self.ponte_record) if "contingencia" in c], [])
        self.assertFalse(self.hermes_record.exists())

        # status muda -> some o bloqueio
        self.atualizar_admission(adm_id, "terminal")
        d2 = self.cli("detectar", "--json", "--now", "2026-12-26T12:01:00Z")
        self.assertEqual(d2.returncode, 0, d2.stdout + d2.stderr)
        self.assertEqual(json.loads(d2.stdout), {"bloqueios": []})

    # 14 ---------------------------------------------------------------------
    def test_14_sessao_antiga_arquivada_e_sem_lease_ignorada(self):
        self.criar_state_db(
            sessions=[
                {
                    "id": "sess_gestor_arquivada", "title": "Gestor",
                    "message_count": 1, "api_call_count": 1, "last_activity_at": 1.0,
                    "archived": 1, "ended_at": None,
                },
                {
                    "id": "sess_antiga_morta", "title": "Redesenho antigo",
                    "message_count": 1, "api_call_count": 1, "last_activity_at": 1.0,
                    "archived": 0, "ended_at": 2.0,
                },
                {
                    "id": "sess_outra_viva", "title": "Outra sessao",
                    "message_count": 3, "api_call_count": 2, "last_activity_at": 1798290000.0,
                    "archived": 0, "ended_at": None,
                },
            ],
            leases=[{
                "conversation_id": "sess_outra_viva",
                "holder": f"pid={os.getpid()}:turn=1",
                "acquired_at": 1798290000.0, "expires_at": 1798290000.0 + 3600,
            }],
            admissions=[
                {
                    "seq": 1, "admission_id": "adm_arquivada",
                    "target_session_id": "sess_gestor_arquivada", "status": "unknown",
                    "outcome": None, "owner_epoch": 1,
                },
                {
                    "seq": 2, "admission_id": "adm_morta",
                    "target_session_id": "sess_antiga_morta", "status": "unknown",
                    "outcome": None, "owner_epoch": 2,
                },
            ],
        )
        d = self.cli("detectar", "--json", "--now", "2026-12-26T12:00:00Z")
        self.assertEqual(d.returncode, 0, d.stdout + d.stderr)
        self.assertEqual(json.loads(d.stdout), {"bloqueios": []})

    # 15 ---------------------------------------------------------------------
    def test_15_domingo_local_sem_acao(self):
        sid = "api_gestor_domingo"
        self.criar_state_db(
            sessions=[{
                "id": sid, "title": "Gestor", "message_count": 1,
                "api_call_count": 1, "last_activity_at": 1798290000.0,
                "archived": 0, "ended_at": None,
            }],
            admissions=[{
                "seq": 9, "admission_id": "adm_dom", "target_session_id": sid,
                "status": "unknown", "outcome": None, "owner_epoch": 1,
            }],
        )
        # 2026-12-27T12:00:00Z e domingo em America/Sao_Paulo
        r = self.cli("executar", "--json", "--now", "2026-12-27T12:00:00Z")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(r.stdout.strip(), "")
        self.assertFalse(self.saida_dir.exists())
        self.assertFalse(self.journal.exists())
        self.assertFalse(self.estado.exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
