#!/usr/bin/env python3
"""Testes de scripts/vigia_despacho.py.

Python puro (unittest), fixtures em diretorio temporario. Nunca toca o log real
do Fiscal, a fila real, claims reais nem abre sessao Hermes: todo cenario usa
--fila/--fiscal-log/--estado/--log-vigia/--claims-dir/--estado-disparo em tmp e
--comando-disparo "cmd /c echo".
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT_DIR = HERE.parent
VIGIA = SCRIPT_DIR / "vigia_despacho.py"
CRON = SCRIPT_DIR / "cron-disparar.py"
DESPACHANTE = Path(r"C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py")
FISCAL_SCRIPTS = DESPACHANTE.parent
if str(FISCAL_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(FISCAL_SCRIPTS))

import fiscal_lib as fl  # noqa: E402

# Sabado 2026-12-26 12:00 BRT (evita domingo; futuro em relacao ao relogio real)
NOW = "2026-12-26T15:00:00Z"


def registrar_ordem(
    log: Path,
    order_id: str,
    *,
    gate: str | None = None,
    descricao: str | None = None,
    projeto: str = "IF",
) -> None:
    cmd = [
        sys.executable,
        str(DESPACHANTE),
        "--log", str(log),
        "registrar-ordem",
        "--order-id", order_id,
        "--projeto", projeto,
        "--origem", "DEV via MegaMan",
        "--decisao", "2026-12-25 10:00",
        "--descricao", descricao or f"Ordem de teste {order_id}",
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
            f"registrar-ordem falhou ({cp.returncode}): {cp.stdout}\n{cp.stderr}"
        )


def ler_jsonl(caminho: Path) -> list[dict]:
    if not caminho.is_file():
        return []
    saida = []
    for linha in caminho.read_text(encoding="utf-8").splitlines():
        linha = linha.strip()
        if linha:
            saida.append(json.loads(linha))
    return saida


def escrever_fila(caminho: Path, itens: list[dict]) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(
        json.dumps({"atualizado_em": "2026-12-25T15:40:00Z", "itens": itens},
                   ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def item_fila(item_id: str, *, gate: str = "", order_id: str = "",
              projeto: str = "IF", aprovacao: str = "aprovado teste",
              descricao: str = "descricao de teste", titulo: str = "Titulo teste") -> dict:
    return {
        "posicao": 20.99,
        "id": item_id,
        "titulo": titulo,
        "projeto": projeto,
        "order_id": order_id,
        "aprovacao": aprovacao,
        "descricao": descricao,
        "gate": gate,
    }


class VigiaTest(unittest.TestCase):

    def paths(self, base: Path) -> dict[str, Path]:
        return {
            "fila": base / "fila-pendente.json",
            "log": base / "fiscal.jsonl",
            "estado": base / "estado" / "ociosidade.json",
            "log_vigia": base / "logs" / "vigia-despacho.jsonl",
            "estado_disparo": base / "cron" / "estado-disparo.jsonl",
            "claims": base / "cron" / "claims",
            "motor_flag": base / "motor" / "ativado.flag",
        }

    def cmd_vigia(self, paths: dict[str, Path], *, now: str = NOW,
                  dry_run: bool = False) -> list[str]:
        cmd = [
            sys.executable, str(VIGIA), "executar",
            "--fila", str(paths["fila"]),
            "--despachante", str(DESPACHANTE),
            "--fiscal-log", str(paths["log"]),
            "--estado", str(paths["estado"]),
            "--log-vigia", str(paths["log_vigia"]),
            "--limite-min", "20",
            "--now", now,
            "--cron-script", str(CRON),
            "--estado-disparo", str(paths["estado_disparo"]),
            "--claims-dir", str(paths["claims"]),
            "--comando-disparo", "cmd /c echo",
            "--motor-flag", str(paths["motor_flag"]),
        ]
        if dry_run:
            cmd.append("--dry-run")
        return cmd

    def rodar(self, paths: dict[str, Path], *, now: str = NOW,
              dry_run: bool = False) -> subprocess.CompletedProcess:
        return subprocess.run(
            self.cmd_vigia(paths, now=now, dry_run=dry_run),
            capture_output=True, text=True, encoding="utf-8",
            errors="replace", shell=False,
        )

    def eventos_ordem(self, log: Path) -> list[dict]:
        return [ev for ev in ler_jsonl(log) if ev.get("tipo") == "ordem"]

    # 1 -------------------------------------------------------------------
    def test_promove_primeiro_item_e_e_idempotente(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            paths = self.paths(Path(tmp))
            escrever_fila(paths["fila"], [
                item_fila("promovivel", descricao="descricao promovivel"),
                item_fila("com-gate", gate="GATE — nao despachar",
                          descricao="descricao com gate"),
            ])
            cp1 = self.rodar(paths)
            self.assertEqual(cp1.returncode, 0, cp1.stdout + cp1.stderr)
            ordens1 = self.eventos_ordem(paths["log"])
            self.assertEqual(len(ordens1), 1, ordens1)
            evento = ordens1[0]
            self.assertIn("[fila:promovivel]", evento.get("descricao", ""))
            self.assertEqual(evento.get("ator"), "megaman")
            self.assertEqual(evento.get("fila"), "aprovada")
            self.assertRegex(evento.get("order_id", ""), r"^IF-\d{8}-\d{3}$")

            cp2 = self.rodar(paths)
            self.assertEqual(cp2.returncode, 0, cp2.stdout + cp2.stderr)
            ordens2 = self.eventos_ordem(paths["log"])
            self.assertEqual(len(ordens2), 1, ordens2)
            self.assertFalse(any("com-gate" in (ev.get("descricao") or "")
                                 for ev in ordens2))

    # 2 -------------------------------------------------------------------
    def test_nao_promove_se_ja_existe_pendente(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            paths = self.paths(Path(tmp))
            registrar_ordem(paths["log"], "IF-20261225-902",
                            descricao="Pendente ja registrada")
            escrever_fila(paths["fila"], [item_fila("fila-nao-promover")])
            cp = self.rodar(paths)
            self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
            ordens = self.eventos_ordem(paths["log"])
            self.assertEqual([o["order_id"] for o in ordens], ["IF-20261225-902"])
            self.assertFalse(any("fila-nao-promover" in (o.get("descricao") or "")
                                 for o in ordens))

    # 3 -------------------------------------------------------------------
    def test_nao_duplica_promocao_com_marcador(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            paths = self.paths(Path(tmp))
            registrar_ordem(
                paths["log"], "IF-20261225-903",
                gate="GATE — aguardando decisao",
                descricao="[fila:item-marcado] descricao ja promovida",
            )
            escrever_fila(paths["fila"], [item_fila("item-marcado")])
            cp = self.rodar(paths)
            self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
            ordens = self.eventos_ordem(paths["log"])
            self.assertEqual(len(ordens), 1, ordens)
            self.assertEqual(ordens[0]["order_id"], "IF-20261225-903")

    # 4 -------------------------------------------------------------------
    def test_push_concorrente_promove_uma_vez(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            paths = self.paths(Path(tmp))
            escrever_fila(paths["fila"], [item_fila("concorrente")])
            cmd = self.cmd_vigia(paths)
            p1 = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                  text=True, encoding="utf-8", errors="replace")
            p2 = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                  text=True, encoding="utf-8", errors="replace")
            out1, err1 = p1.communicate(timeout=60)
            out2, err2 = p2.communicate(timeout=60)
            self.assertEqual(p1.returncode, 0, out1 + err1)
            self.assertEqual(p2.returncode, 0, out2 + err2)
            self.assertNotIn("Traceback", err1)
            self.assertNotIn("Traceback", err2)
            ordens = [o for o in self.eventos_ordem(paths["log"])
                      if "[fila:concorrente]" in (o.get("descricao") or "")]
            self.assertEqual(len(ordens), 1, ordens)
            self.assertEqual(len(self.eventos_ordem(paths["log"])), 1)

    # 5 -------------------------------------------------------------------
    def test_disparo_duplo_recusado(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            paths = self.paths(Path(tmp))
            registrar_ordem(paths["log"], "IF-20261225-905",
                            descricao="Pendente para disparo duplo")
            cmd_vigia = self.cmd_vigia(paths)
            cmd_cron = [
                sys.executable, str(CRON),
                "--simular-agora", NOW,
                "--despachante", str(DESPACHANTE),
                "--despachante-log", str(paths["log"]),
                "--log-arquivo", str(paths["estado_disparo"]),
                "--claims-dir", str(paths["claims"]),
                "--comando-disparo", "cmd /c echo",
            ]
            p1 = subprocess.Popen(cmd_vigia, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                  text=True, encoding="utf-8", errors="replace")
            p2 = subprocess.Popen(cmd_cron, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                  text=True, encoding="utf-8", errors="replace")
            out1, err1 = p1.communicate(timeout=60)
            out2, err2 = p2.communicate(timeout=60)
            self.assertEqual(p1.returncode, 0, out1 + err1)
            self.assertIn(p2.returncode, (0, 2), out2 + err2)
            self.assertNotIn("Traceback", err1 + err2)
            linhas = ler_jsonl(paths["estado_disparo"])
            disparos = [l for l in linhas if l.get("acao") == "disparo"]
            self.assertEqual(len(disparos), 1, linhas)
            self.assertEqual(disparos[0]["order_id"], "IF-20261225-905")
            skips = [
                l for l in linhas
                if l.get("acao") == "skip"
                and "disparo-em-andamento" in str(l.get("motivo") or "")
            ]
            self.assertGreaterEqual(len(skips), 1, linhas)
            claims = sorted(p for p in paths["claims"].iterdir() if p.is_file())
            self.assertEqual([p.name for p in claims], ["IF-20261225-905.json"])

    # 6 -------------------------------------------------------------------
    def test_domingo_nao_promove_nem_dispara(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            paths = self.paths(Path(tmp))
            registrar_ordem(paths["log"], "IF-20261225-906",
                            descricao="Pendente de sabado")
            antes = paths["log"].read_bytes()
            escrever_fila(paths["fila"], [item_fila("domingo-item")])
            cp = self.rodar(paths, now="2026-12-27T10:00")
            self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
            self.assertEqual(paths["log"].read_bytes(), antes)
            self.assertFalse(any(
                "[fila:domingo-item]" in (o.get("descricao") or "")
                for o in self.eventos_ordem(paths["log"])
            ))
            self.assertFalse(
                paths["estado_disparo"].exists()
                and any(l.get("acao") == "disparo"
                        for l in ler_jsonl(paths["estado_disparo"]))
            )
            estado = json.loads(paths["estado"].read_text(encoding="utf-8"))
            self.assertIs(estado["domingo"], True)
            self.assertIs(estado["alerta"], False)
            self.assertIs(estado["ocioso"], False)
            linhas = ler_jsonl(paths["log_vigia"])
            self.assertTrue(any(l.get("evento") == "domingo" for l in linhas), linhas)

    # 7 -------------------------------------------------------------------
    def test_alerta_ociosidade_acima_do_limite(self) -> None:
        def cenario(nome: str, ts_ordem: str, ts_veredito: str) -> dict:
            tmp = tempfile.TemporaryDirectory()
            self.addCleanup(tmp.cleanup)
            paths = self.paths(Path(tmp.name))
            fl.append_event(
                paths["log"], "ordem", "megaman", "IF", "registrada",
                order_id="IF-20261225-907", ts=ts_ordem,
                extra={
                    "fila": "aprovada",
                    "origem": "teste",
                    "decisao_em": "teste",
                    "descricao": f"Ordem antiga {nome}",
                },
            )
            fl.append_event(
                paths["log"], "fechamento", "megaman", "IF", "fechada",
                order_id="IF-20261225-000", ts=ts_ordem,
            )
            fl.append_event(
                paths["log"], "veredito", "fiscal", "IF", "sem_achado",
                order_id="IF-20261225-000", ts=ts_veredito,
                extra={"escopo": "IF-20261225-000", "gravidade": "sem_achado",
                       "pausa": False},
            )
            cp = self.rodar(paths, now="2026-12-25T15:00:00Z")
            self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
            return json.loads(paths["estado"].read_text(encoding="utf-8"))

        antigo = cenario("antiga", "2026-12-25T13:00:00Z", "2026-12-25T13:06:00Z")
        self.assertIs(antigo["alerta"], True)
        self.assertIs(antigo["ocioso"], True)
        self.assertEqual(antigo["limite_min"], 20)
        self.assertGreater(antigo["minutos_ocioso"], 20)
        self.assertIn("IF-20261225-907",
                      [p.get("order_id") for p in antigo["pendentes"]
                       if isinstance(p, dict)])

        recente = cenario("recente", "2026-12-25T14:55:00Z", "2026-12-25T14:56:00Z")
        self.assertIs(recente["alerta"], False)
        self.assertIs(recente["ocioso"], False)
        self.assertLessEqual(recente["minutos_ocioso"], 20)

    # 8 -------------------------------------------------------------------
    def test_estado_e_log_json_validos(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            paths = self.paths(Path(tmp))
            escrever_fila(paths["fila"], [item_fila("json-item")])
            antes_log = paths["log"].read_bytes() if paths["log"].exists() else None
            antes_fila = paths["fila"].read_bytes()
            cp_dry = self.rodar(paths, dry_run=True)
            self.assertEqual(cp_dry.returncode, 0, cp_dry.stdout + cp_dry.stderr)
            self.assertIn("dry-run: promoveria [fila:json-item]", cp_dry.stdout)
            self.assertFalse(paths["estado"].exists())
            self.assertFalse(paths["log_vigia"].exists())
            self.assertEqual(
                paths["log"].read_bytes() if paths["log"].exists() else None,
                antes_log,
            )
            self.assertEqual(paths["fila"].read_bytes(), antes_fila)

            cp = self.rodar(paths)
            self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
            self.assertEqual(paths["fila"].read_bytes(), antes_fila)
            linhas = ler_jsonl(paths["log_vigia"])
            self.assertTrue(linhas)
            ticks = [l for l in linhas if l.get("evento") in ("tick", "domingo")]
            self.assertTrue(ticks)
            campos = {
                "ts", "evento", "domingo", "promovido", "promovido_order_id",
                "despacho_exit", "despacho_saida", "alerta", "minutos_ocioso",
                "pendentes",
            }
            for linha in ticks:
                self.assertTrue(campos.issubset(linha.keys()), linha)
                self.assertRegex(linha["ts"], r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}-03:00$")
            despachos = [l for l in linhas if l.get("evento") == "despacho"]
            self.assertTrue(despachos)
            for linha in despachos:
                self.assertIn("exit", linha)
                self.assertIn("saida", linha)
            estado = json.loads(paths["estado"].read_text(encoding="utf-8"))
            self.assertEqual(estado["schema"], 1)
            self.assertEqual(estado["fonte"], "vigia_despacho.py")
            self.assertRegex(estado["atualizado_em"], r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
            self.assertEqual(estado["limite_min"], 20)
            for chave in (
                "ocioso", "alerta", "minutos_ocioso", "pendentes", "proxima",
                "em_execucao", "pausa", "pausa_motivo", "domingo",
            ):
                self.assertIn(chave, estado)

    # 9 -------------------------------------------------------------------
    def test_fila_sem_candidato_aparece_no_log_e_no_estado(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            paths = self.paths(Path(tmp))
            escrever_fila(paths["fila"], [
                item_fila("com-gate", gate="GATE — nao despachar"),
                {
                    "posicao": 20.99,
                    "id": "sem-campos",
                    "titulo": "Titulo sem campos",
                    "order_id": "",
                    "gate": "",
                },
            ])
            cp = self.rodar(paths)
            self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
            ticks = [l for l in ler_jsonl(paths["log_vigia"])
                     if l.get("evento") == "tick"]
            self.assertTrue(ticks)
            ultimo = ticks[-1]
            self.assertEqual(ultimo["fila_itens"], 2)
            self.assertEqual(ultimo["fila_sem_ordem"], 2)
            self.assertEqual(ultimo["fila_com_gate"], 1)
            self.assertEqual(ultimo["fila_sem_campos"], 1)
            self.assertEqual(ultimo["fila_promoviveis"], 0)
            self.assertIs(ultimo["sem_candidato"], True)
            self.assertIsNone(ultimo["promovido"])
            estado = json.loads(paths["estado"].read_text(encoding="utf-8"))
            self.assertEqual(estado["fila_itens"], 2)
            self.assertEqual(estado["fila_sem_ordem"], 2)
            self.assertEqual(estado["fila_com_gate"], 1)
            self.assertEqual(estado["fila_sem_campos"], 1)
            self.assertEqual(estado["fila_promoviveis"], 0)
            self.assertIs(estado["sem_candidato"], True)
            self.assertEqual(self.eventos_ordem(paths["log"]), [])

    # 10 ------------------------------------------------------------------
    def test_fila_com_promovivel_nao_marca_sem_candidato(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            paths = self.paths(Path(tmp))
            escrever_fila(paths["fila"], [item_fila("json-item")])
            antes_fila = paths["fila"].read_bytes()
            cp = self.rodar(paths)
            self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
            self.assertEqual(paths["fila"].read_bytes(), antes_fila)
            ticks = [l for l in ler_jsonl(paths["log_vigia"])
                     if l.get("evento") == "tick"]
            self.assertTrue(ticks)
            ultimo = ticks[-1]
            self.assertIs(ultimo["sem_candidato"], False)
            self.assertEqual(ultimo["fila_promoviveis"], 1)
            estado = json.loads(paths["estado"].read_text(encoding="utf-8"))
            self.assertIs(estado["sem_candidato"], False)
            self.assertEqual(estado["fila_promoviveis"], 1)

    # 11 ------------------------------------------------------------------
    def test_motor_ativo_nao_promove_mas_mede_ociosidade(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            paths = self.paths(Path(tmp))
            paths["motor_flag"].parent.mkdir(parents=True, exist_ok=True)
            paths["motor_flag"].write_text("ativado\n", encoding="utf-8")
            escrever_fila(paths["fila"], [item_fila("motor-ativo-item")])
            cp = self.rodar(paths)
            self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
            self.assertIn("skip: promocao-motor-ativo", cp.stdout)
            ordens = self.eventos_ordem(paths["log"])
            self.assertFalse(any(
                "[fila:motor-ativo-item]" in (o.get("descricao") or "")
                for o in ordens
            ))
            estado = json.loads(paths["estado"].read_text(encoding="utf-8"))
            self.assertEqual(estado["fila_promoviveis"], 1)
            self.assertIs(estado["sem_candidato"], False)
            ticks = [l for l in ler_jsonl(paths["log_vigia"])
                     if l.get("evento") == "tick"]
            self.assertTrue(ticks)
            self.assertIsNone(ticks[-1]["promovido"])

    # 12 ------------------------------------------------------------------
    def test_fila_com_todos_registrados(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            paths = self.paths(Path(tmp))
            escrever_fila(paths["fila"], [
                item_fila("registrado", order_id="IF-20261226-900"),
            ])
            cp = self.rodar(paths)
            self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
            ticks = [l for l in ler_jsonl(paths["log_vigia"])
                     if l.get("evento") == "tick"]
            self.assertTrue(ticks)
            ultimo = ticks[-1]
            self.assertEqual(ultimo["fila_sem_ordem"], 0)
            self.assertIs(ultimo["sem_candidato"], False)
            estado = json.loads(paths["estado"].read_text(encoding="utf-8"))
            self.assertEqual(estado["fila_sem_ordem"], 0)
            self.assertIs(estado["sem_candidato"], False)


if __name__ == "__main__":
    unittest.main(verbosity=2)
