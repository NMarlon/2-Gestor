#!/usr/bin/env python3
"""Testes de scripts/certificacao_eficiencia.py (Fase C, IF-20261224-004).

Roda o script real por subprocesso, com fixtures em diretorio temporario:
log do Fiscal, stats.jsonl, log do sync, opencode.db (sqlite minimo) e arvore
de docs. Nunca toca estado/logs/stats/db reais.

Uso: python scripts/testes/test_certificacao_eficiencia.py -v
"""
from __future__ import annotations

import datetime as dt
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SCRIPT = AQUI.parent / "certificacao_eficiencia.py"

UTC = dt.timezone.utc


def T(valor: str) -> dt.datetime:
    s = valor.strip()
    if s.endswith(("Z", "z")):
        s = s[:-1] + "+00:00"
    d = dt.datetime.fromisoformat(s)
    if d.tzinfo is None:
        d = d.replace(tzinfo=UTC)
    return d.astimezone(UTC)


def iso(d: dt.datetime) -> str:
    return d.astimezone(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


class TestCertificacaoEficiencia(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="certificacao_")
        self.base = Path(self.tmp.name)
        self.estado = self.base / "estado"
        self.log_fiscal = self.base / "fiscal.jsonl"
        self.stats = self.base / "stats.jsonl"
        self.sync = self.base / "sync.log"
        self.db = self.base / "opencode.db"
        self.docs = self.base / "docs"

        self.log_fiscal.write_text("", encoding="utf-8")
        self.stats.write_text("", encoding="utf-8")
        self.sync.write_text("", encoding="utf-8")
        self.criar_docs()
        self.criar_db()
        self.teto_cfg = self.base / "teto-vigente.json"
        self.teto_cfg.write_text(
            json.dumps({"teto_pct": 90, "ate": "2099-01-01T00:00:00Z"}),
            encoding="utf-8",
        )
        self._teto_env_anterior = os.environ.get("IF_TETO_VIGENTE_JSON")
        os.environ["IF_TETO_VIGENTE_JSON"] = str(self.teto_cfg)

    def tearDown(self):
        if self._teto_env_anterior is None:
            os.environ.pop("IF_TETO_VIGENTE_JSON", None)
        else:
            os.environ["IF_TETO_VIGENTE_JSON"] = self._teto_env_anterior
        self.tmp.cleanup()

    # ------------------------------------------------------------------ helpers
    def criar_docs(self):
        arquivos = {
            r"2.1 - Industries Flow\README.md": "ok",
            r"2.1 - Industries Flow\MAPA.md": "ok",
            r"2.1 - Industries Flow\REGRAS.md": "\n".join(
                f"{n}. regra {n}" for n in range(18, 25)
            ) + "\n",
            r"2.1 - Industries Flow\RESUMO-1-PAGINA.md": (
                "Fase B1, Fase B2, Fase B3, Fase B4 e Fase B5\n"
            ),
            r"2.1 - Industries Flow\DOCS\CERTIFICACAO-EFICIENCIA.md": "ok",
            r"2-Gestor\AGENTS.md": (
                "trailer `Ordem: <order_id>`\nRelato curto fixo v1\n"
            ),
            r"2-Gestor\DOCS\07-GESTORES.md": "ok",
            r"2-Gestor\DOCS\08-GERENTE\REGRAS.md": "ok",
            r"2.3 - Fiscal\DOCS\REGRAS.md": "ok",
            r"2.3 - Fiscal\DOCS\CHECAGENS-F1-F14.md": "ok",
            r"2.3 - Fiscal\DOCS\FASE-0.md": "ok",
        }
        for rel, conteudo in arquivos.items():
            p = self.docs / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(conteudo, encoding="utf-8")

    def criar_db(self):
        con = sqlite3.connect(str(self.db))
        con.execute(
            "CREATE TABLE session_v2 ("
            "id TEXT PRIMARY KEY, directory TEXT, "
            "time_created INTEGER, time_updated INTEGER)"
        )
        con.commit()
        con.close()

    def add_session(self, sid, directory, criada_ms, atualizada_ms):
        con = sqlite3.connect(str(self.db))
        con.execute(
            "INSERT INTO session_v2 (id, directory, time_created, time_updated) "
            "VALUES (?, ?, ?, ?)",
            (sid, directory, int(criada_ms), int(atualizada_ms)),
        )
        con.commit()
        con.close()

    def cli(self, *args):
        cmd = [
            sys.executable,
            str(SCRIPT),
            *args,
            "--log-fiscal", str(self.log_fiscal),
            "--stats", str(self.stats),
            "--sync-log", str(self.sync),
            "--opencode-db", str(self.db),
            "--estado-dir", str(self.estado),
            "--docs-dir", str(self.docs),
        ]
        return subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            shell=False,
        )

    def set_eventos(self, eventos):
        linhas = []
        for i, e in enumerate(eventos):
            obj = dict(e)
            obj.setdefault("seq", i + 1)
            linhas.append(json.dumps(obj, ensure_ascii=False))
        self.log_fiscal.write_text(
            "\n".join(linhas) + ("\n" if linhas else ""), encoding="utf-8"
        )

    def set_stats(self, linhas_obj):
        texto = "\n".join(json.dumps(x, ensure_ascii=False) for x in linhas_obj)
        self.stats.write_text(texto + ("\n" if texto else ""), encoding="utf-8")

    def stats_line(self, ts, percent, resets="2027-01-13T00:45:05Z", status="disponivel"):
        return {
            "coletado_em": ts,
            "cota_oficial": {
                "status": status,
                "monthly": {"percent": percent, "resets_at": resets},
            },
        }

    def set_sync(self, linhas):
        self.sync.write_text(
            "\n".join(linhas) + ("\n" if linhas else ""), encoding="utf-8"
        )

    def sync_line(self, ts, nivel="ok"):
        return f"{ts} {nivel} bytes=21495 fila=11 exec=0 domingo=0 eficiencia=1"

    def ler_amostras(self):
        p = self.estado / "amostras.jsonl"
        if not p.exists():
            return []
        saida = []
        for linha in p.read_text(encoding="utf-8").splitlines():
            if linha.strip():
                saida.append(json.loads(linha))
        return saida

    def jsonl_linhas(self, path):
        if not path.exists():
            return []
        return [
            json.loads(l)
            for l in path.read_text(encoding="utf-8").splitlines()
            if l.strip()
        ]

    # 1 -----------------------------------------------------------------------
    def test_01_abrir_semana_idempotente(self):
        r = self.cli("abrir-semana", "--now", "2026-12-24T12:00:00Z", "--json")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        sem = json.loads(r.stdout)
        self.assertEqual(sem["schema"], 1)
        self.assertEqual(sem["inicio"], "2026-12-24T12:00:00Z")
        self.assertEqual(sem["fim"], "2026-12-31T12:00:00Z")
        self.assertEqual(sem["dias"], 7)
        self.assertEqual(sem["aberta_em"], "2026-12-24T12:00:00Z")
        self.assertIsNone(sem["finalizado_em"])
        path = self.estado / "semana.json"
        self.assertTrue(path.exists())
        antes = path.read_bytes()

        r2 = self.cli("abrir-semana", "--now", "2026-12-25T00:00:00Z", "--dias", "2")
        self.assertEqual(r2.returncode, 0, r2.stdout + r2.stderr)
        self.assertEqual(path.read_bytes(), antes)
        self.assertIn("2026-12-24T12:00:00Z", r2.stdout)
        self.assertIn("2026-12-31T12:00:00Z", r2.stdout)

    # 2 -----------------------------------------------------------------------
    def test_02_amostrar_sem_semana(self):
        r = self.cli("amostrar", "--now", "2026-12-24T12:00:00Z", "--json")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(
            json.loads(r.stdout),
            {"amostrado": False, "motivo": "sem semana aberta"},
        )
        self.assertFalse(self.estado.exists())
        self.assertFalse((self.estado / "amostras.jsonl").exists())

    # 3 -----------------------------------------------------------------------
    def test_03_amostrar_na_janela(self):
        self.cli("abrir-semana", "--now", "2026-12-24T12:00:00Z")
        self.set_sync([self.sync_line("2026-12-24T11:59:00Z", "ok")])
        self.set_stats([
            self.stats_line("2026-12-24T08:50:00-03:00", 14),
        ])
        self.set_eventos([
            {"tipo": "ordem", "order_id": "IF-TEST-1", "projeto": "IF",
             "ts": "2026-12-24T11:00:00Z"},
            {"tipo": "despacho", "order_id": "IF-TEST-1", "projeto": "IF",
             "ts": "2026-12-24T11:30:00Z",
             "repos": [{"caminho": r"C:\work\repo-a"}]},
            {"tipo": "brief", "order_id": "IF-TEST-1", "projeto": "IF",
             "ts": "2026-12-24T11:55:00Z"},
        ])
        r = self.cli("amostrar", "--now", "2026-12-24T12:00:00Z", "--json")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        sample = json.loads(r.stdout)
        self.assertEqual(sample["ts"], "2026-12-24T12:00:00Z")
        self.assertEqual(sample["painel"]["ok_ts"], "2026-12-24T11:59:00Z")
        self.assertEqual(sample["painel"]["idade_s"], 60)
        self.assertTrue(sample["painel"]["em_fluxo"])
        self.assertFalse(sample["painel"]["velho"])
        self.assertEqual(sample["cota"]["percent"], 14)
        self.assertEqual(sample["cota"]["coletado_em"], "2026-12-24T08:50:00-03:00")
        self.assertEqual(sample["cota"]["resets_at"], "2027-01-13T00:45:05Z")
        self.assertEqual(len(sample["ordens"]), 1)
        o = sample["ordens"][0]
        self.assertEqual(o["order_id"], "IF-TEST-1")
        self.assertEqual(o["projeto"], "IF")
        self.assertEqual(o["ts_despacho"], "2026-12-24T11:30:00Z")
        self.assertEqual(o["ultima_atividade_ts"], "2026-12-24T11:55:00Z")
        self.assertEqual(o["inativo_s"], 300)
        self.assertFalse(o["parada"])
        self.assertFalse(o["aviso"])
        self.assertIsNone(o["aviso_arquivo"])
        amostras = self.ler_amostras()
        self.assertEqual(len(amostras), 1)
        self.assertEqual(amostras[0], sample)

    # 4a ----------------------------------------------------------------------
    def test_04a_tempo_morto_elegivel_120s_ok(self):
        self.set_eventos([
            {"tipo": "ordem", "order_id": "IF-A", "projeto": "IF",
             "ts": "2026-12-24T10:00:00Z"},
            {"tipo": "despacho", "order_id": "IF-A", "projeto": "IF",
             "ts": "2026-12-24T10:01:00Z", "repos": []},
            {"tipo": "fechamento", "order_id": "IF-A", "projeto": "IF",
             "ts": "2026-12-24T11:00:00Z"},
            {"tipo": "ordem", "order_id": "IF-B", "projeto": "IF",
             "ts": "2026-12-24T10:30:00Z"},
            {"tipo": "despacho", "order_id": "IF-B", "projeto": "IF",
             "ts": "2026-12-24T11:02:00Z", "repos": []},
        ])
        r = self.cli(
            "relatorio", "--desde", "2026-12-24T10:00:00Z",
            "--ate", "2026-12-24T12:00:00Z", "--json",
        )
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        tm = json.loads(r.stdout)["metas"]["tempo_morto"]
        self.assertTrue(tm["ok"])
        self.assertEqual(tm["n"], 1)
        self.assertEqual(tm["violacoes"], 0)
        self.assertEqual(tm["mediana_s"], 120)
        self.assertEqual(tm["media_s"], 120)
        self.assertEqual(tm["max_s"], 120)
        self.assertEqual(tm["pares"][0]["anterior"], "IF-A")
        self.assertEqual(tm["pares"][0]["proxima"], "IF-B")
        self.assertEqual(tm["pares"][0]["gap_s"], 120)
        self.assertFalse(tm["pares"][0]["viola"])

    # 4b ----------------------------------------------------------------------
    def test_04b_tempo_morto_elegivel_420s_falhou(self):
        self.set_eventos([
            {"tipo": "ordem", "order_id": "IF-A", "projeto": "IF",
             "ts": "2026-12-24T10:00:00Z"},
            {"tipo": "despacho", "order_id": "IF-A", "projeto": "IF",
             "ts": "2026-12-24T10:01:00Z", "repos": []},
            {"tipo": "fechamento", "order_id": "IF-A", "projeto": "IF",
             "ts": "2026-12-24T11:00:00Z"},
            {"tipo": "ordem", "order_id": "IF-B", "projeto": "IF",
             "ts": "2026-12-24T10:30:00Z"},
            {"tipo": "despacho", "order_id": "IF-B", "projeto": "IF",
             "ts": "2026-12-24T11:07:00Z", "repos": []},
        ])
        r = self.cli(
            "relatorio", "--desde", "2026-12-24T10:00:00Z",
            "--ate", "2026-12-24T12:00:00Z", "--json",
        )
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        tm = json.loads(r.stdout)["metas"]["tempo_morto"]
        self.assertFalse(tm["ok"])
        self.assertEqual(tm["n"], 1)
        self.assertEqual(tm["violacoes"], 1)
        self.assertEqual(tm["pares"][0]["gap_s"], 420)
        self.assertTrue(tm["pares"][0]["viola"])

    # 4c ----------------------------------------------------------------------
    def test_04c_tempo_morto_espera_nova_ordem_nao_conta(self):
        self.set_eventos([
            {"tipo": "ordem", "order_id": "IF-A", "projeto": "IF",
             "ts": "2026-12-24T10:00:00Z"},
            {"tipo": "despacho", "order_id": "IF-A", "projeto": "IF",
             "ts": "2026-12-24T10:01:00Z", "repos": []},
            {"tipo": "fechamento", "order_id": "IF-A", "projeto": "IF",
             "ts": "2026-12-24T11:00:00Z"},
            {"tipo": "ordem", "order_id": "IF-B", "projeto": "IF",
             "ts": "2026-12-24T11:10:00Z"},
            {"tipo": "despacho", "order_id": "IF-B", "projeto": "IF",
             "ts": "2026-12-24T11:02:00Z", "repos": []},
        ])
        r = self.cli(
            "relatorio", "--desde", "2026-12-24T10:00:00Z",
            "--ate", "2026-12-24T12:00:00Z", "--json",
        )
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        tm = json.loads(r.stdout)["metas"]["tempo_morto"]
        self.assertIsNone(tm["ok"])
        self.assertEqual(tm["n"], 0)
        self.assertEqual(len(tm["espera_nova_ordem"]), 1)
        self.assertEqual(tm["espera_nova_ordem"][0]["proxima"], "IF-B")
        self.assertEqual(tm["pares"], [])

    # 4d ----------------------------------------------------------------------
    def test_04d_tempo_morto_atravessa_domingo_excluido(self):
        self.set_eventos([
            {"tipo": "ordem", "order_id": "IF-A", "projeto": "IF",
             "ts": "2026-12-27T01:00:00Z"},
            {"tipo": "despacho", "order_id": "IF-A", "projeto": "IF",
             "ts": "2026-12-27T01:30:00Z", "repos": []},
            {"tipo": "fechamento", "order_id": "IF-A", "projeto": "IF",
             "ts": "2026-12-27T02:30:00Z"},
            {"tipo": "ordem", "order_id": "IF-B", "projeto": "IF",
             "ts": "2026-12-27T02:00:00Z"},
            {"tipo": "despacho", "order_id": "IF-B", "projeto": "IF",
             "ts": "2026-12-28T03:30:00Z", "repos": []},
        ])
        r = self.cli(
            "relatorio", "--desde", "2026-12-27T00:00:00Z",
            "--ate", "2026-12-29T00:00:00Z", "--json",
        )
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        tm = json.loads(r.stdout)["metas"]["tempo_morto"]
        self.assertIsNone(tm["ok"])
        self.assertEqual(tm["n"], 0)
        self.assertEqual(len(tm["excluidos_domingo"]), 1)
        self.assertEqual(tm["excluidos_domingo"][0]["anterior"], "IF-A")
        self.assertEqual(tm["excluidos_domingo"][0]["proxima"], "IF-B")

    # 4e ----------------------------------------------------------------------
    def test_04e_tempo_morto_sem_pares_null(self):
        self.set_eventos([])
        r = self.cli(
            "relatorio", "--desde", "2026-12-24T10:00:00Z",
            "--ate", "2026-12-24T12:00:00Z", "--json",
        )
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        tm = json.loads(r.stdout)["metas"]["tempo_morto"]
        self.assertIsNone(tm["ok"])
        self.assertEqual(tm["n"], 0)
        self.assertIn("motivo", tm)
        self.assertTrue(tm["motivo"])

    # 5a ----------------------------------------------------------------------
    def test_05a_ordem_parada_aviso_unico(self):
        self.cli("abrir-semana", "--now", "2026-12-24T12:20:00Z", "--dias", "1")
        self.set_eventos([
            {"tipo": "ordem", "order_id": "IF-PARADA", "projeto": "IF",
             "ts": "2026-12-24T11:00:00Z"},
            {"tipo": "despacho", "order_id": "IF-PARADA", "projeto": "IF",
             "ts": "2026-12-24T11:00:00Z",
             "repos": [{"caminho": r"C:\work\repo-a"}]},
            {"tipo": "brief", "order_id": "IF-PARADA", "projeto": "IF",
             "ts": "2026-12-24T12:00:00Z"},
        ])
        r = self.cli("amostrar", "--now", "2026-12-24T12:20:00Z", "--json")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        sample = json.loads(r.stdout)
        o = sample["ordens"][0]
        self.assertEqual(o["order_id"], "IF-PARADA")
        self.assertEqual(o["inativo_s"], 1200)
        self.assertTrue(o["parada"])
        self.assertTrue(o["aviso"])
        self.assertIsNotNone(o["aviso_arquivo"])
        aviso_path = Path(o["aviso_arquivo"])
        self.assertTrue(aviso_path.exists())
        self.assertEqual(aviso_path.parent.name, "avisos")
        self.assertTrue(
            aviso_path.name.startswith("aviso-IF-PARADA-")
            and aviso_path.name.endswith(".md")
        )
        txt = aviso_path.read_text(encoding="utf-8")
        self.assertIn("IF-PARADA", txt)
        self.assertIn("1200", txt)
        self.assertIn("MegaMan", txt)
        self.assertIn("decisao", txt.lower())

        avisos = self.jsonl_linhas(self.estado / "avisos.jsonl")
        self.assertEqual(len(avisos), 1)
        self.assertEqual(avisos[0]["order_id"], "IF-PARADA")
        self.assertEqual(avisos[0]["projeto"], "IF")
        self.assertEqual(avisos[0]["inativo_s"], 1200)
        self.assertEqual(avisos[0]["arquivo"], str(aviso_path))

        # 2a amostra: nao duplica aviso
        r2 = self.cli("amostrar", "--now", "2026-12-24T12:21:00Z", "--json")
        self.assertEqual(r2.returncode, 0, r2.stdout + r2.stderr)
        o2 = json.loads(r2.stdout)["ordens"][0]
        self.assertEqual(o2["inativo_s"], 1260)
        self.assertTrue(o2["parada"])
        self.assertTrue(o2["aviso"])
        self.assertEqual(o2["aviso_arquivo"], str(aviso_path))
        self.assertEqual(len(list((self.estado / "avisos").glob("*.md"))), 1)
        self.assertEqual(len(self.jsonl_linhas(self.estado / "avisos.jsonl")), 1)

    # 5b ----------------------------------------------------------------------
    def test_05b_sessao_opencode_recente_nao_para(self):
        self.cli("abrir-semana", "--now", "2026-12-24T12:00:00Z", "--dias", "1")
        self.set_eventos([
            {"tipo": "ordem", "order_id": "IF-ATIVA", "projeto": "IF",
             "ts": "2026-12-24T11:00:00Z"},
            {"tipo": "despacho", "order_id": "IF-ATIVA", "projeto": "IF",
             "ts": "2026-12-24T11:00:00Z",
             "repos": [{"caminho": r"C:\work\repo-a"}]},
        ])
        criada = int(T("2026-12-24T11:30:00Z").timestamp() * 1000)
        atualizada = int(T("2026-12-24T11:58:00Z").timestamp() * 1000)
        self.add_session(
            "ses_fake_1", "C:/WORK/REPO-A/", criada, atualizada
        )
        r = self.cli("amostrar", "--now", "2026-12-24T12:00:00Z", "--json")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        o = json.loads(r.stdout)["ordens"][0]
        self.assertEqual(o["ultima_atividade_ts"], "2026-12-24T11:58:00Z")
        self.assertEqual(o["inativo_s"], 120)
        self.assertFalse(o["parada"])
        self.assertFalse(o["aviso"])
        self.assertIsNone(o["aviso_arquivo"])
        self.assertFalse((self.estado / "avisos.jsonl").exists())

    # 6 -----------------------------------------------------------------------
    def test_06_cobertura_baixa_metas2_e_4_null(self):
        self.cli("abrir-semana", "--now", "2026-12-24T12:00:00Z", "--dias", "1")
        self.set_sync([self.sync_line("2026-12-24T12:04:00Z", "ok")])
        self.set_stats([self.stats_line("2026-12-24T12:04:00Z", 14)])
        self.set_eventos([])
        r = self.cli("amostrar", "--now", "2026-12-24T12:05:00Z", "--json")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        sample = json.loads(r.stdout)
        self.assertTrue(sample["painel"]["em_fluxo"])
        self.assertIsNotNone(sample["painel"]["idade_s"])

        rel = self.cli("relatorio", "--now", "2026-12-24T12:30:00Z", "--json")
        self.assertEqual(rel.returncode, 0, rel.stdout + rel.stderr)
        dados = json.loads(rel.stdout)
        self.assertFalse(dados["amostras"]["cobertura_ok"])
        self.assertLess(dados["amostras"]["cobertura_pct"], 80)
        self.assertIsNone(dados["metas"]["ordem_parada"]["ok"])
        self.assertEqual(
            dados["metas"]["ordem_parada"]["motivo"],
            "cobertura de amostras < 80%",
        )
        self.assertIsNone(dados["metas"]["painel"]["ok"])
        self.assertEqual(
            dados["metas"]["painel"]["motivo"],
            "cobertura de amostras < 80%",
        )

    # 7a ----------------------------------------------------------------------
    def test_07a_custo_dentro_ok(self):
        self.set_stats([
            self.stats_line("2026-12-24T00:10:00Z", 14),
            self.stats_line("2026-12-24T12:00:00Z", 17),
        ])
        self.set_eventos([
            {"tipo": "fechamento", "order_id": "IF-A", "projeto": "IF",
             "ts": "2026-12-24T10:00:00Z"},
        ])
        r = self.cli(
            "relatorio", "--desde", "2026-12-24T00:00:00Z",
            "--ate", "2026-12-25T00:00:00Z", "--json",
        )
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        cu = json.loads(r.stdout)["metas"]["custo"]
        self.assertTrue(cu["ok"])
        self.assertEqual(cu["pp_inicio"], 14)
        self.assertEqual(cu["pp_fim"], 17)
        self.assertAlmostEqual(cu["consumo_pp"], 3.0, places=4)
        self.assertAlmostEqual(cu["dias_janela"], 1.0, places=4)
        self.assertEqual(cu["dias_restantes_inicio"], 21)
        self.assertAlmostEqual(cu["media_permitida_pp_dia"], 76 / 21, places=3)
        self.assertAlmostEqual(cu["orcamento_pp"], 76 / 21, places=3)
        self.assertEqual(cu["ordens_concluidas"], 1)
        self.assertAlmostEqual(cu["custo_medio_pp_por_ordem"], 3.0, places=4)
        self.assertAlmostEqual(cu["teto_medio_pp_por_ordem"], 76 / 21, places=3)
        self.assertEqual(cu["resets_at"], "2027-01-13T00:45:05Z")

    # 7b ----------------------------------------------------------------------
    def test_07b_custo_fora_falhou(self):
        self.set_stats([
            self.stats_line("2026-12-24T00:10:00Z", 14),
            self.stats_line("2026-12-24T12:00:00Z", 20),
        ])
        self.set_eventos([
            {"tipo": "fechamento", "order_id": "IF-A", "projeto": "IF",
             "ts": "2026-12-24T10:00:00Z"},
        ])
        r = self.cli(
            "relatorio", "--desde", "2026-12-24T00:00:00Z",
            "--ate", "2026-12-25T00:00:00Z", "--json",
        )
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        cu = json.loads(r.stdout)["metas"]["custo"]
        self.assertFalse(cu["ok"])
        self.assertAlmostEqual(cu["consumo_pp"], 6.0, places=4)
        self.assertLess(cu["orcamento_pp"], cu["consumo_pp"])

    # 7c ----------------------------------------------------------------------
    def test_07c_custo_sem_cota_null(self):
        self.set_stats([])
        self.set_eventos([])
        r = self.cli(
            "relatorio", "--desde", "2026-12-24T00:00:00Z",
            "--ate", "2026-12-25T00:00:00Z", "--json",
        )
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        cu = json.loads(r.stdout)["metas"]["custo"]
        self.assertIsNone(cu["ok"])
        self.assertIsNone(cu["consumo_pp"])
        self.assertIsNone(cu["orcamento_pp"])
        self.assertIsNone(cu["custo_medio_pp_por_ordem"])
        self.assertIn("motivo", cu)

    # 7d ----------------------------------------------------------------------
    def test_07d_custo_com_teto_120(self):
        self.teto_cfg.write_text(
            json.dumps({"teto_pct": 120, "ate": "2099-01-01T00:00:00Z"}),
            encoding="utf-8",
        )
        self.set_stats([
            self.stats_line("2026-12-24T00:10:00Z", 14),
            self.stats_line("2026-12-24T12:00:00Z", 17),
        ])
        self.set_eventos([
            {"tipo": "fechamento", "order_id": "IF-A", "projeto": "IF",
             "ts": "2026-12-24T10:00:00Z"},
        ])
        r = self.cli(
            "relatorio", "--desde", "2026-12-24T00:00:00Z",
            "--ate", "2026-12-25T00:00:00Z", "--json",
        )
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        cu = json.loads(r.stdout)["metas"]["custo"]
        self.assertTrue(cu["ok"])
        self.assertAlmostEqual(cu["media_permitida_pp_dia"], 106 / 21, places=3)
        self.assertAlmostEqual(cu["orcamento_pp"], 106 / 21, places=3)

    # 8a ----------------------------------------------------------------------
    def test_08a_painel_velho_violacao_falhou(self):
        t = "2026-12-24T12:00:00Z"
        ok_ts = iso(T(t) - dt.timedelta(seconds=2000))
        self.cli("abrir-semana", "--now", t, "--dias", "1")
        self.set_sync([self.sync_line(ok_ts, "ok")])
        self.set_eventos([])
        r = self.cli("amostrar", "--now", t, "--json")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        sample = json.loads(r.stdout)
        self.assertEqual(sample["painel"]["idade_s"], 2000)
        self.assertTrue(sample["painel"]["em_fluxo"])
        self.assertTrue(sample["painel"]["velho"])

        rel = self.cli("relatorio", "--now", t, "--json")
        self.assertEqual(rel.returncode, 0, rel.stdout + rel.stderr)
        pa = json.loads(rel.stdout)["metas"]["painel"]
        self.assertTrue(json.loads(rel.stdout)["amostras"]["cobertura_ok"])
        self.assertFalse(pa["ok"])
        self.assertEqual(pa["violacoes"], 1)
        self.assertEqual(pa["idade_max_s"], 2000)
        self.assertEqual(pa["amostras_em_fluxo"], 1)

    # 8b ----------------------------------------------------------------------
    def test_08b_painel_domingo_ignorado(self):
        t = "2026-12-27T18:00:00Z"  # domingo 15:00 local (UTC-3)
        ok_ts = iso(T(t) - dt.timedelta(seconds=3600))
        self.cli("abrir-semana", "--now", t, "--dias", "1")
        self.set_sync([self.sync_line(ok_ts, "ok")])
        self.set_eventos([])
        r = self.cli("amostrar", "--now", t, "--json")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        sample = json.loads(r.stdout)
        self.assertFalse(sample["painel"]["em_fluxo"])
        self.assertEqual(sample["painel"]["idade_s"], 3600)
        self.assertIsNone(sample["painel"]["velho"])

        rel = self.cli("relatorio", "--now", t, "--json")
        self.assertEqual(rel.returncode, 0, rel.stdout + rel.stderr)
        dados = json.loads(rel.stdout)
        pa = dados["metas"]["painel"]
        self.assertIsNone(pa["ok"])
        self.assertEqual(pa["violacoes"], 0)
        self.assertEqual(pa["amostras_em_fluxo"], 0)
        self.assertIsNone(pa["idade_max_s"])
        self.assertTrue(dados["amostras"]["cobertura_ok"])

    # 8c ----------------------------------------------------------------------
    def test_08c_painel_sem_ok_no_log_null(self):
        t = "2026-12-24T12:00:00Z"
        self.cli("abrir-semana", "--now", t, "--dias", "1")
        self.set_sync([self.sync_line("2026-12-24T11:59:00Z", "erro")])
        self.set_eventos([])
        r = self.cli("amostrar", "--now", t, "--json")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        sample = json.loads(r.stdout)
        self.assertIsNone(sample["painel"]["ok_ts"])
        self.assertIsNone(sample["painel"]["idade_s"])
        self.assertIsNone(sample["painel"]["velho"])

        rel = self.cli("relatorio", "--now", t, "--json")
        self.assertEqual(rel.returncode, 0, rel.stdout + rel.stderr)
        dados = json.loads(rel.stdout)
        self.assertTrue(dados["amostras"]["cobertura_ok"])
        pa = dados["metas"]["painel"]
        self.assertIsNone(pa["ok"])
        self.assertIsNone(pa["idade_max_s"])
        self.assertEqual(pa["violacoes"], 0)

    # 9 -----------------------------------------------------------------------
    def test_09_finalizacao_aprovado_e_noop(self):
        inicio = T("2026-12-24T00:00:00Z")
        fim = T("2026-12-25T00:00:00Z")
        self.cli("abrir-semana", "--now", iso(inicio), "--dias", "1")

        # 289 amostras cobrindo 100% da janela (a cada 5 min)
        linhas = []
        for i in range(289):
            ts = inicio + dt.timedelta(seconds=i * 300)
            sample = {
                "ts": iso(ts),
                "painel": {
                    "ok_ts": iso(ts), "idade_s": 0,
                    "em_fluxo": True, "velho": False,
                },
                "cota": {
                    "percent": 14, "coletado_em": iso(ts),
                    "resets_at": "2027-01-13T00:45:05Z",
                },
                "ordens": [],
            }
            linhas.append(json.dumps(sample, ensure_ascii=False))
        (self.estado / "amostras.jsonl").write_text(
            "\n".join(linhas) + "\n", encoding="utf-8"
        )

        self.set_stats([
            self.stats_line("2026-12-24T00:10:00Z", 14),
            self.stats_line("2026-12-24T12:00:00Z", 15),
        ])
        self.set_eventos([
            {"tipo": "ordem", "order_id": "IF-A", "projeto": "IF",
             "ts": "2026-12-24T00:00:00Z"},
            {"tipo": "despacho", "order_id": "IF-A", "projeto": "IF",
             "ts": "2026-12-24T00:10:00Z", "repos": []},
            {"tipo": "fechamento", "order_id": "IF-A", "projeto": "IF",
             "ts": "2026-12-24T01:00:00Z"},
            {"tipo": "veredito", "escopo": "IF-A", "order_id": "IF-A",
             "gravidade": "sem_achado", "seq": 10,
             "ts": "2026-12-24T01:05:00Z"},
            {"tipo": "ordem", "order_id": "IF-B", "projeto": "IF",
             "ts": "2026-12-24T00:30:00Z"},
            {"tipo": "despacho", "order_id": "IF-B", "projeto": "IF",
             "ts": "2026-12-24T01:01:00Z", "repos": []},
            {"tipo": "fechamento", "order_id": "IF-B", "projeto": "IF",
             "ts": "2026-12-24T02:00:00Z"},
            {"tipo": "veredito", "escopo": "IF-B", "order_id": "IF-B",
             "gravidade": "sem_achado", "seq": 11,
             "ts": "2026-12-24T02:05:00Z"},
        ])

        r = self.cli("amostrar", "--now", iso(fim), "--json")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        res = json.loads(r.stdout)
        self.assertTrue(res["finalizado"])
        md_path = Path(res["relatorio_md"])
        json_path = Path(res["relatorio_json"])
        self.assertTrue(md_path.exists())
        self.assertTrue(json_path.exists())
        self.assertEqual(md_path.name, "relatorio-final-20261225.md")
        self.assertEqual(json_path.name, "relatorio-final-20261225.json")
        self.assertGreater(md_path.stat().st_size, 0)

        rel = json.loads(json_path.read_text(encoding="utf-8"))
        self.assertEqual(rel["veredito"], "APROVADO")
        self.assertEqual(rel["janela"]["estado"], "final")
        for nome in ("tempo_morto", "ordem_parada", "custo", "painel"):
            self.assertTrue(rel["metas"][nome]["ok"], (nome, rel["metas"][nome]))
        self.assertTrue(rel["c2"]["fiscal_sem_achado"]["ok"])
        self.assertTrue(rel["c2"]["docs_sem_contradicao"]["ok"])
        md = md_path.read_text(encoding="utf-8")
        self.assertIn("# Relatório de eficiência — final", md)
        self.assertIn("APROVADO", md)
        self.assertIn("## Certificação (C2)", md)
        self.assertIn("## Bloco para o diário", md)
        self.assertIn("## Não medido", md)

        semana = json.loads((self.estado / "semana.json").read_text(encoding="utf-8"))
        self.assertEqual(semana["finalizado_em"], iso(fim))

        # 2a chamada: no-op, nao altera nada
        antes_md = md_path.read_bytes()
        r2 = self.cli("amostrar", "--now", "2026-12-25T00:05:00Z", "--json")
        self.assertEqual(r2.returncode, 0, r2.stdout + r2.stderr)
        self.assertEqual(
            json.loads(r2.stdout),
            {"amostrado": False, "motivo": "semana finalizada"},
        )
        self.assertEqual(md_path.read_bytes(), antes_md)
        semana2 = json.loads((self.estado / "semana.json").read_text(encoding="utf-8"))
        self.assertEqual(semana2["finalizado_em"], iso(fim))
        self.assertEqual(len(list(self.estado.glob("relatorio-final-*"))), 2)

    # 10 ----------------------------------------------------------------------
    def test_10_relatorio_avulsa_e_exit2_sem_semana(self):
        r = self.cli(
            "relatorio", "--desde", "2026-12-24T00:00:00Z",
            "--ate", "2026-12-24T01:00:00Z", "--json",
        )
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        rel = json.loads(r.stdout)
        self.assertEqual(rel["janela"]["estado"], "avulsa")
        self.assertEqual(rel["veredito"], "PARCIAL")
        self.assertEqual(
            set(rel.keys()),
            {"schema", "gerado_em", "janela", "amostras", "metas", "c2",
             "veredito", "nao_medido"},
        )
        self.assertEqual(
            set(rel["metas"].keys()),
            {"tempo_morto", "ordem_parada", "custo", "painel"},
        )

        sem = self.cli("relatorio", "--json")
        self.assertEqual(sem.returncode, 2, sem.stdout + sem.stderr)
        self.assertIn("sem semana aberta", sem.stdout + sem.stderr)

        so_desde = self.cli("relatorio", "--desde", "2026-12-24T00:00:00Z", "--json")
        self.assertEqual(so_desde.returncode, 2, so_desde.stdout + so_desde.stderr)
        so_ate = self.cli("relatorio", "--ate", "2026-12-24T00:00:00Z", "--json")
        self.assertEqual(so_ate.returncode, 2, so_ate.stdout + so_ate.stderr)

    # 11 ----------------------------------------------------------------------
    def test_11_corrompidos_nao_derrubam(self):
        self.estado.mkdir(parents=True, exist_ok=True)
        (self.estado / "semana.json").write_text("{ isto nao e json", encoding="utf-8")
        r = self.cli("amostrar", "--now", "2026-12-24T12:00:00Z", "--json")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(
            json.loads(r.stdout),
            {"amostrado": False, "motivo": "sem semana aberta"},
        )
        self.assertFalse((self.estado / "amostras.jsonl").exists())

        # abrir-semana substitui semana.json corrompido
        r_abrir = self.cli(
            "abrir-semana", "--now", "2026-12-24T12:00:00Z",
            "--dias", "1", "--json",
        )
        self.assertEqual(r_abrir.returncode, 0, r_abrir.stdout + r_abrir.stderr)
        self.assertEqual(json.loads(r_abrir.stdout)["inicio"], "2026-12-24T12:00:00Z")

        # fontes corrompidas/ausentes: stats lixo, sync lixo, db ausente
        self.stats.write_text("nao json\n{\"coletado_em\":\"xx\"}\n", encoding="utf-8")
        self.sync.write_text(
            "lixo\n2026-12-24T12:00:00Z erro algo\n", encoding="utf-8"
        )
        self.db.unlink()
        (self.estado / "amostras.jsonl").write_text(
            "{linha corrompida\n", encoding="utf-8"
        )
        r2 = self.cli("amostrar", "--now", "2026-12-24T12:05:00Z", "--json")
        self.assertEqual(r2.returncode, 0, r2.stdout + r2.stderr)
        sample = json.loads(r2.stdout)
        self.assertIsNone(sample["painel"]["ok_ts"])
        self.assertIsNone(sample["painel"]["idade_s"])
        self.assertIsNone(sample["painel"]["velho"])
        self.assertIsNone(sample["cota"]["percent"])
        self.assertIsNone(sample["cota"]["coletado_em"])
        self.assertIsNone(sample["cota"]["resets_at"])
        self.assertEqual(sample["ordens"], [])
        self.assertTrue(sample["painel"]["em_fluxo"])

        st = self.cli("status", "--json")
        self.assertEqual(st.returncode, 0, st.stdout + st.stderr)
        self.assertEqual(json.loads(st.stdout)["amostras"], 1)

        rel = self.cli("relatorio", "--now", "2026-12-24T12:05:00Z", "--json")
        self.assertEqual(rel.returncode, 0, rel.stdout + rel.stderr)
        dados = json.loads(rel.stdout)
        self.assertIsNone(dados["metas"]["custo"]["ok"])
        self.assertIsNone(dados["metas"]["painel"]["ok"])
        self.assertEqual(dados["veredito"], "PARCIAL")

    # 12 ----------------------------------------------------------------------
    def test_12_status_json_saida(self):
        self.cli("abrir-semana", "--now", "2026-12-24T12:00:00Z", "--dias", "1")
        self.set_sync([self.sync_line("2026-12-24T12:00:00Z", "ok")])
        self.set_stats([self.stats_line("2026-12-24T12:00:00Z", 14)])
        self.set_eventos([])

        am = self.cli("amostrar", "--now", "2026-12-24T12:00:00Z", "--json")
        self.assertEqual(am.returncode, 0, am.stdout + am.stderr)
        self.assertIsInstance(json.loads(am.stdout), dict)
        self.assertEqual(len(self.ler_amostras()), 1)

        st = self.cli("status", "--json")
        self.assertEqual(st.returncode, 0, st.stdout + st.stderr)
        obj = json.loads(st.stdout)
        self.assertEqual(obj["semana"]["inicio"], "2026-12-24T12:00:00Z")
        self.assertEqual(obj["semana"]["fim"], "2026-12-25T12:00:00Z")
        self.assertIsNone(obj["semana"]["finalizado_em"])
        self.assertEqual(obj["amostras"], 1)
        self.assertEqual(obj["ultima_ts"], "2026-12-24T12:00:00Z")
        self.assertIsNone(obj["ultimo_veredito"])

        st_txt = self.cli("status")
        self.assertEqual(st_txt.returncode, 0, st_txt.stdout + st_txt.stderr)
        self.assertIn("amostras: 1", st_txt.stdout)

        rel_json = self.cli("relatorio", "--now", "2026-12-24T12:00:00Z", "--json")
        self.assertEqual(rel_json.returncode, 0, rel_json.stdout + rel_json.stderr)
        self.assertEqual(json.loads(rel_json.stdout)["veredito"], "PARCIAL")

        saida_md = self.base / "saida" / "sub" / "rel.md"
        rel_md = self.cli(
            "relatorio", "--now", "2026-12-24T12:00:00Z",
            "--saida", str(saida_md),
        )
        self.assertEqual(rel_md.returncode, 0, rel_md.stdout + rel_md.stderr)
        self.assertTrue(saida_md.exists())
        self.assertGreater(saida_md.stat().st_size, 0)
        texto = saida_md.read_text(encoding="utf-8")
        self.assertIn("# Relatório de eficiência — em_curso", texto)

        saida_json = self.base / "saida2" / "rel.json"
        rel_j = self.cli(
            "relatorio", "--now", "2026-12-24T12:00:00Z",
            "--json", "--saida", str(saida_json),
        )
        self.assertEqual(rel_j.returncode, 0, rel_j.stdout + rel_j.stderr)
        self.assertTrue(saida_json.exists())
        self.assertEqual(json.loads(saida_json.read_text(encoding="utf-8"))["veredito"], "PARCIAL")

    # 13 ----------------------------------------------------------------------
    def test_13_docs_sem_contradicao_marcador_faltando(self):
        (self.docs / r"2.1 - Industries Flow" / "DOCS" / "CERTIFICACAO-EFICIENCIA.md").unlink()
        r = self.cli(
            "relatorio", "--desde", "2026-12-24T00:00:00Z",
            "--ate", "2026-12-24T01:00:00Z", "--json",
        )
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        dc = json.loads(r.stdout)["c2"]["docs_sem_contradicao"]
        self.assertFalse(dc["ok"])
        por_id = {c["id"]: c for c in dc["checagens"]}
        self.assertTrue(por_id["regras_18_24"]["ok"])
        self.assertTrue(por_id["resumo_fases"]["ok"])
        self.assertTrue(por_id["agente_trailer"]["ok"])
        self.assertFalse(por_id["docs_existem"]["ok"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
