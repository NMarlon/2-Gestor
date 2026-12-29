#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Testes de config/teto-ciclos.json + scripts/ciclos.py + integracao oc-brief.ps1.

Ordem IF-20261229-001. Tudo roda em diretorio temporario: estado, config,
brief e copia do ledger real; nunca escreve no ledger/estado/logs reais.
O despachante so e usado de verdade contra uma copia do ledger real em tmp.

Uso: python scripts/testes/test_ciclos.py -v
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SCRIPTS = AQUI.parent
REPO = SCRIPTS.parent
CICLOS = SCRIPTS / "ciclos.py"
OC_BRIEF = SCRIPTS / "oc-brief.ps1"
DESPACHANTE = Path(r"C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py")
LEDGER_REAL = Path(r"C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl")
BRIEF_COM_ORDEM = REPO / "briefs" / "2026-12-29-teto-ciclos-gestor-opencode.md"
ESTADO_REAL = REPO / "logs" / "ciclos" / "estado.json"

ORDEM = "IF-20261229-001"
ORDEM_B = "IF-20261228-010"


def ler_jsonl(path: Path) -> list[dict]:
    if not path.is_file():
        return []
    saida = []
    for linha in path.read_text(encoding="utf-8").splitlines():
        linha = linha.strip()
        if linha:
            saida.append(json.loads(linha))
    return saida


class CiclosTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self.estado_dir = self.tmp / "estado"
        self.config = self.tmp / "teto-ciclos.json"
        self.config.write_text('{"ativo": true}\n', encoding="utf-8")
        self.ledger = self.tmp / "ledger.jsonl"
        self.brief = self.tmp / "brief.md"
        self.brief.write_text("# Brief\n\nOrdem: %s\n" % ORDEM, encoding="utf-8")
        self.log_oc = self.tmp / "oc.log"

    def tearDown(self):
        self._tmp.cleanup()

    # --- helpers -------------------------------------------------------------

    def run_ciclos(self, *args):
        return subprocess.run(
            [sys.executable, str(CICLOS), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=30,
        )

    def contar(
        self,
        order=ORDEM,
        *,
        config=None,
        estado_dir=None,
        ledger=None,
        despachante=None,
        limite=None,
        brief=None,
        log_oc=None,
    ):
        args = [
            "contar",
            "--order",
            order,
            "--brief",
            str(brief or self.brief),
            "--log-oc",
            str(log_oc or self.log_oc),
            "--config",
            str(config or self.config),
            "--estado-dir",
            str(estado_dir or self.estado_dir),
        ]
        if limite is not None:
            args += ["--limite", str(limite)]
        if despachante is not None:
            args += ["--despachante", str(despachante)]
        if ledger is not None:
            args += ["--ledger", str(ledger)]
        return self.run_ciclos(*args)

    def status(self, order=ORDEM, **kw):
        args = [
            "status",
            "--order",
            order,
            "--config",
            str(kw.get("config") or self.config),
            "--estado-dir",
            str(kw.get("estado_dir") or self.estado_dir),
        ]
        if kw.get("limite") is not None:
            args += ["--limite", str(kw["limite"])]
        cp = self.run_ciclos(*args)
        self.assertEqual(cp.returncode, 0, cp.stderr)
        return json.loads(cp.stdout)

    def copiar_ledger(self):
        shutil.copyfile(LEDGER_REAL, self.ledger)
        return self.ledger

    def contar_eventos_aguardando(self, order=ORDEM):
        return [
            e
            for e in ler_jsonl(self.ledger)
            if e.get("tipo") == "aguardando_decisao" and e.get("order_id") == order
        ]

    def escalar_com_ledger_real(self):
        self.copiar_ledger()
        for n in (1, 2, 3):
            cp = self.contar(ledger=self.ledger)
            self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
            self.assertIn("ciclos: %d/3" % n, cp.stdout)
        return self.contar(ledger=self.ledger)

    # --- testes --------------------------------------------------------------

    def test_tres_ciclos_e_quarta_escala_com_resumo_e_evento(self):
        antes = len(self.contar_eventos_aguardando())
        cp4 = self.escalar_com_ledger_real()

        self.assertEqual(cp4.returncode, 3, cp4.stdout + cp4.stderr)
        self.assertIn(
            "teto de ciclos esgotado (3 idas e voltas sem teste passar)", cp4.stdout
        )

        resumo = self.estado_dir / ("resumo-%s.md" % ORDEM)
        self.assertTrue(resumo.is_file(), "resumo nao criado: %s" % resumo)
        texto = resumo.read_text(encoding="utf-8")
        self.assertIn(ORDEM, texto)
        self.assertIn("Limite: 3 idas e voltas", texto)
        self.assertEqual(texto.count(str(self.brief)), 3)
        self.assertIn("Continuar", texto)
        self.assertIn("Zerar contagem", texto)
        self.assertIn("Encerrar", texto)

        eventos = self.contar_eventos_aguardando()
        self.assertEqual(len(eventos), antes + 1)
        ev = eventos[-1]
        self.assertEqual(ev.get("ator"), "gestor")
        self.assertEqual(ev.get("resultado"), "registrada")
        self.assertIn(
            "Teto de ciclos Gestor<->OpenCode: 3 idas e voltas sem teste passar "
            "(IF-20261229-001)",
            ev.get("motivo", ""),
        )
        self.assertIn("resumo-%s.md" % ORDEM, ev.get("ref", ""))
        self.assertIn("DOCS/18-TETO-CICLOS-GESTOR-OPENCODE.md", ev.get("ref", ""))

        st = self.status()
        self.assertEqual(st["ciclos"], 3)
        self.assertEqual(st["restantes"], 0)
        self.assertIsNotNone(st["escalado_em"])

        # 4a chamada nao conta como ciclo
        linhas = ler_jsonl(self.estado_dir / "ciclos.jsonl")
        self.assertEqual(len([x for x in linhas if x["tipo"] == "ciclo"]), 3)
        self.assertEqual(len([x for x in linhas if x["tipo"] == "escalacao"]), 1)

    def test_quarta_repetida_idempotente_nao_duplica_evento_nem_resumo(self):
        cp4 = self.escalar_com_ledger_real()
        self.assertEqual(cp4.returncode, 3)
        resumo = self.estado_dir / ("resumo-%s.md" % ORDEM)
        texto1 = resumo.read_text(encoding="utf-8")
        eventos1 = len(self.contar_eventos_aguardando())
        linhas1 = (self.estado_dir / "ciclos.jsonl").read_text(encoding="utf-8")

        cp = self.contar(ledger=self.ledger)
        self.assertEqual(cp.returncode, 3, cp.stdout + cp.stderr)
        self.assertIn(
            "teto de ciclos esgotado (3 idas e voltas sem teste passar)",
            cp.stdout,
        )

        self.assertEqual(len(self.contar_eventos_aguardando()), eventos1)
        self.assertEqual(resumo.read_text(encoding="utf-8"), texto1)
        self.assertEqual(
            (self.estado_dir / "ciclos.jsonl").read_text(encoding="utf-8"), linhas1
        )

    def test_ativo_false_seis_chamadas_exit0_sem_estado(self):
        self.config.write_text('{"ativo": false}\n', encoding="utf-8")
        for i in range(6):
            cp = self.contar(ledger=self.ledger)
            self.assertEqual(cp.returncode, 0, "chamada %d: %s" % (i, cp.stdout))
            self.assertIn("teto-ciclos DESLIGADO (ativo=false)", cp.stdout)
        self.assertFalse(self.estado_dir.exists())
        self.assertFalse(self.ledger.exists())
        self.assertFalse((self.estado_dir / ("resumo-%s.md" % ORDEM)).exists())

    def test_ativo_false_desliga_apos_ciclos_ja_contados(self):
        for _ in range(2):
            cp = self.contar()
            self.assertEqual(cp.returncode, 0)
        antes = (self.estado_dir / "estado.json").read_text(encoding="utf-8")
        self.config.write_text('{"ativo": false}\n', encoding="utf-8")
        for _ in range(4):
            cp = self.contar(ledger=self.ledger)
            self.assertEqual(cp.returncode, 0, cp.stdout)
            self.assertIn("teto-ciclos DESLIGADO (ativo=false)", cp.stdout)
        self.assertEqual(
            (self.estado_dir / "estado.json").read_text(encoding="utf-8"), antes
        )
        st = self.status()
        self.assertEqual(st["ciclos"], 2)
        self.assertIsNone(st["escalado_em"])
        self.assertFalse(self.ledger.exists())

    def test_chave_ausente_default_ligado(self):
        self.config.write_text("{}\n", encoding="utf-8")
        cp = self.contar()
        self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
        self.assertIn("ciclos: 1/3", cp.stdout)
        self.assertTrue(self.status()["ativo"])

    def test_config_ausente_default_ligado(self):
        cp = self.contar(config=self.tmp / "nao-existe.json")
        self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
        self.assertIn("ciclos: 1/3", cp.stdout)

    def test_status_imprime_json_com_campos_exatos(self):
        for _ in range(2):
            self.assertEqual(self.contar().returncode, 0)
        st = self.status()
        self.assertEqual(
            set(st.keys()),
            {"order_id", "ativo", "limite", "ciclos", "restantes", "escalado_em"},
        )
        self.assertEqual(st["order_id"], ORDEM)
        self.assertIs(st["ativo"], True)
        self.assertEqual(st["limite"], 3)
        self.assertEqual(st["ciclos"], 2)
        self.assertEqual(st["restantes"], 1)
        self.assertIsNone(st["escalado_em"])

    def test_zerar_volta_a_permitir(self):
        cp4 = self.escalar_com_ledger_real()
        self.assertEqual(cp4.returncode, 3)

        cpz = self.run_ciclos(
            "zerar",
            "--order",
            ORDEM,
            "--motivo",
            "NMarlon autorizou mais ciclos",
            "--estado-dir",
            str(self.estado_dir),
        )
        self.assertEqual(cpz.returncode, 0, cpz.stdout + cpz.stderr)

        st = self.status()
        self.assertEqual(st["ciclos"], 0)
        self.assertEqual(st["restantes"], 3)
        self.assertIsNone(st["escalado_em"])

        eventos_z = [
            e
            for e in ler_jsonl(self.estado_dir / "ciclos.jsonl")
            if e["tipo"] == "zerar"
        ]
        self.assertEqual(len(eventos_z), 1)
        self.assertEqual(eventos_z[0]["motivo"], "NMarlon autorizou mais ciclos")

        cp = self.contar(ledger=self.ledger)
        self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
        self.assertIn("ciclos: 1/3", cp.stdout)

    def test_ordem_a_nao_afeta_ordem_b(self):
        for _ in range(3):
            self.assertEqual(self.contar(ORDEM).returncode, 0)
        cp_b = self.contar(ORDEM_B)
        self.assertEqual(cp_b.returncode, 0, cp_b.stdout + cp_b.stderr)
        self.assertIn("ciclos: 1/3", cp_b.stdout)

        st_a = self.status(ORDEM)
        st_b = self.status(ORDEM_B)
        self.assertEqual(st_a["ciclos"], 3)
        self.assertEqual(st_b["ciclos"], 1)
        self.assertEqual(st_b["restantes"], 2)
        self.assertIsNone(st_b["escalado_em"])

    def test_despachante_falha_mantem_bloqueio_fail_closed(self):
        self.assertEqual(self.contar(limite=1).returncode, 0)
        self.copiar_ledger()
        fake_falha = self.tmp / "despachante_falha.py"
        fake_falha.write_text(
            "import sys\nprint('falha simulada', file=sys.stderr)\nsys.exit(7)\n",
            encoding="utf-8",
        )
        cp4 = self.contar(limite=1, despachante=fake_falha, ledger=self.ledger)
        self.assertEqual(cp4.returncode, 3, cp4.stdout + cp4.stderr)
        self.assertIn("teto de ciclos esgotado", cp4.stdout)
        self.assertIn("erro ao registrar aguardando_decisao", cp4.stderr)
        self.assertTrue((self.estado_dir / ("resumo-%s.md" % ORDEM)).is_file())

        st = self.status(limite=1)
        self.assertIsNotNone(st["escalado_em"])
        self.assertEqual(st["ciclos"], 1)
        self.assertEqual(len(self.contar_eventos_aguardando()), 0)

        erros = [
            e
            for e in ler_jsonl(self.estado_dir / "ciclos.jsonl")
            if e["tipo"] == "erro_escalacao"
        ]
        self.assertEqual(len(erros), 1)
        self.assertFalse(erros[0]["ledger_ok"])
        self.assertIn("7", erros[0]["erro"])

        # continua bloqueado e sem duplicar registro de erro
        cp5 = self.contar(limite=1, despachante=fake_falha, ledger=self.ledger)
        self.assertEqual(cp5.returncode, 3)
        erros2 = [
            e
            for e in ler_jsonl(self.estado_dir / "ciclos.jsonl")
            if e["tipo"] == "erro_escalacao"
        ]
        self.assertEqual(len(erros2), 1)

    def test_limite_customizado_e_comando_do_despachante(self):
        rec = self.tmp / "argv.json"
        fake_ok = self.tmp / "despachante_ok.py"
        fake_ok.write_text(
            "import json, sys\n"
            "open(%s, 'w', encoding='utf-8').write(json.dumps(sys.argv[1:]))\n"
            "sys.exit(0)\n" % json.dumps(str(rec)),
            encoding="utf-8",
        )
        for n in (1, 2):
            cp = self.contar(limite=2, despachante=fake_ok)
            self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
            self.assertIn("ciclos: %d/2" % n, cp.stdout)
        cp3 = self.contar(limite=2, despachante=fake_ok)
        self.assertEqual(cp3.returncode, 3, cp3.stdout + cp3.stderr)
        self.assertIn(
            "teto de ciclos esgotado (2 idas e voltas sem teste passar)", cp3.stdout
        )
        resumo = self.estado_dir / ("resumo-%s.md" % ORDEM)
        self.assertIn("Limite: 2 idas e voltas", resumo.read_text(encoding="utf-8"))

        argv = json.loads(rec.read_text(encoding="utf-8"))
        self.assertEqual(argv[0], "aguardando-decisao")
        self.assertEqual(argv[argv.index("--order") + 1], ORDEM)
        self.assertEqual(argv[argv.index("--ator") + 1], "gestor")
        self.assertIn(
            "Teto de ciclos Gestor<->OpenCode: 2 idas e voltas sem teste passar "
            "(IF-20261229-001)",
            argv[argv.index("--motivo") + 1],
        )
        ref = argv[argv.index("--ref") + 1]
        self.assertIn("resumo-%s.md" % ORDEM, ref)
        self.assertIn("DOCS/18-TETO-CICLOS-GESTOR-OPENCODE.md", ref)
        self.assertNotIn("--log", argv)

        st = self.status(limite=2)
        self.assertEqual(st["limite"], 2)
        self.assertEqual(st["restantes"], 0)
        self.assertIsNotNone(st["escalado_em"])

    def test_contar_registra_ts_brief_e_log_oc_no_estado_e_jsonl(self):
        log_custom = self.tmp / "meu-oc.log"
        cp = self.contar(log_oc=log_custom)
        self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
        estado = json.loads(
            (self.estado_dir / "estado.json").read_text(encoding="utf-8")
        )
        ciclos = estado["ordens"][ORDEM]["ciclos"]
        self.assertEqual(len(ciclos), 1)
        self.assertTrue(ciclos[0]["ts"].endswith("Z"))
        self.assertEqual(ciclos[0]["brief"], str(self.brief))
        self.assertEqual(ciclos[0]["log_oc"], str(log_custom))
        linhas = ler_jsonl(self.estado_dir / "ciclos.jsonl")
        self.assertEqual(len(linhas), 1)
        self.assertEqual(linhas[0]["tipo"], "ciclo")
        self.assertEqual(linhas[0]["order_id"], ORDEM)
        self.assertEqual(linhas[0]["ciclos"], 1)
        self.assertEqual(linhas[0]["limite"], 3)

    def test_oc_brief_check_mostra_ciclos_e_nao_incrementa(self):
        antes = ESTADO_REAL.read_bytes() if ESTADO_REAL.is_file() else None
        log_check = self.tmp / "check.log"
        cmd = [
            "powershell",
            "-NoProfile",
            "-ExecutionPolicy",
            "Bypass",
            "-File",
            str(OC_BRIEF),
            "-Dir",
            str(REPO),
            "-Brief",
            str(BRIEF_COM_ORDEM),
            "-LogPath",
            str(log_check),
            "-Check",
        ]
        linhas = []
        for _ in range(2):
            cp = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=60,
            )
            self.assertEqual(
                cp.returncode, 0, "stdout=%s\nstderr=%s" % (cp.stdout, cp.stderr)
            )
            self.assertIn("[oc-brief] check ok", cp.stdout)
            m = re.search(
                r"\[oc-brief\] ciclos: (\d+)/(\d+) ativo=(true|false)", cp.stdout
            )
            self.assertIsNotNone(m, "linha de ciclos ausente:\n%s" % cp.stdout)
            self.assertEqual(m.group(2), "3")
            linhas.append(m.group(0))
        self.assertEqual(linhas[0], linhas[1])
        self.assertFalse(log_check.exists(), "-Check nao deveria gravar log")
        depois = ESTADO_REAL.read_bytes() if ESTADO_REAL.is_file() else None
        self.assertEqual(antes, depois)


if __name__ == "__main__":
    unittest.main(verbosity=2)
