#!/usr/bin/env python3
"""Testes da ponte API por perfil (Fase B3, ordem IF-20261223-017).

Roda o script de verdade por subprocesso contra um stub HTTP local (127.0.0.1:0).
Nenhum POST a perfil real; chaves falsas; diretorio temporario.

Uso: python scripts/testes/test_ponte_api_perfil.py -v
"""
from __future__ import annotations

import datetime as dt
import hashlib
import importlib.util
import json
import os
import secrets
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

AQUI = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.normpath(os.path.join(AQUI, "..", "ponte_api_perfil.py"))

CHAVE_ALFA = "chave-alfa-falsa-0123456789abcdef"
CHAVE_BETA = "chave-beta-falsa-0123456789abcdef"
CHAVE_FANTASMA = "chave-fantasma-falsa-0123456789abcdef"
CHAVE_401 = "chave-real-do-stub-0123456789abcdef"
CHAVE_401_ERRADA = "chave-errada-no-env-0123456789abcdef"


def iso(d: dt.datetime) -> str:
    return d.astimezone(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


class Estado:
    def __init__(self):
        self.lock = threading.Lock()
        self.perfis = {}
        self.runs = {}
        self.sessoes = {}
        self.contador = 0
        self.requests = []
        self.falha_get_sessions = None

    def add_perfil(self, nome, chave, auto_status="running"):
        self.perfis[nome] = {"key": chave, "auto_status": auto_status}

    def novo_id(self, prefixo):
        self.contador += 1
        return f"{prefixo}_{secrets.token_hex(4)}_{self.contador}"

    def set_run(self, run_id, **campos):
        with self.lock:
            self.runs[run_id].update(campos)

    def posts(self, sufixo=None):
        with self.lock:
            itens = [r for r in self.requests if r["method"] == "POST"]
        if sufixo is not None:
            itens = [r for r in itens if r["path"].endswith(sufixo)]
        return list(itens)

    def reqs(self, metodo=None, sufixo=None):
        with self.lock:
            itens = list(self.requests)
        if metodo:
            itens = [r for r in itens if r["method"] == metodo]
        if sufixo is not None:
            itens = [r for r in itens if r["path"].endswith(sufixo)]
        return itens


class Stub:
    def __init__(self, estado: Estado):
        self.estado = estado

        st = estado

        class Handler(BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"

            def log_message(self, fmt, *args):  # silencioso
                return

            def _responder(self, code, obj=None):
                corpo = b"" if obj is None else json.dumps(obj).encode("utf-8")
                self.send_response(code)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(corpo)))
                self.end_headers()
                if corpo:
                    self.wfile.write(corpo)

            def _ler_corpo(self):
                n = int(self.headers.get("Content-Length") or 0)
                bruto = self.rfile.read(n) if n else b""
                if not bruto:
                    return None, ""
                txt = bruto.decode("utf-8", "replace")
                try:
                    return json.loads(txt), txt
                except ValueError:
                    return None, txt

            def _registrar(self, metodo, corpo_json, corpo_bruto):
                hdrs = {k.lower(): v for k, v in self.headers.items()}
                with st.lock:
                    st.requests.append(
                        {
                            "method": metodo,
                            "path": self.path.split("?")[0],
                            "query": urllib.parse.urlparse(self.path).query,
                            "headers": hdrs,
                            "body": corpo_json,
                            "raw": corpo_bruto,
                        }
                    )

            def _auth(self, perfil):
                esperada = st.perfis.get(perfil, {}).get("key")
                auth = self.headers.get("Authorization") or ""
                if auth != "Bearer " + str(esperada):
                    self._responder(
                        401,
                        {
                            "error": {
                                "message": "Invalid API key",
                                "code": "gateway_auth_failed",
                            },
                            "code": "gateway_auth_failed",
                        },
                    )
                    return False
                return True

            def _partes(self):
                caminho = urllib.parse.urlparse(self.path).path
                # /p/<perfil>/resto
                partes = caminho.split("/")
                if len(partes) >= 4 and partes[1] == "p":
                    return partes[2], "/" + "/".join(partes[3:])
                return None, caminho

            def _perfil_ou_404(self, perfil):
                if perfil not in st.perfis:
                    self._responder(
                        404,
                        {
                            "error": {
                                "message": "Unknown or unconfigured profile",
                                "code": "profile_unknown",
                            },
                            "code": "profile_unknown",
                        },
                    )
                    return False
                return True

            def do_GET(self):
                perfil, resto = self._partes()
                self._registrar("GET", None, "")
                if not self._perfil_ou_404(perfil):
                    return
                if not self._auth(perfil):
                    return
                if resto == "/v1/models":
                    self._responder(200, {"data": [{"id": "stub-model"}]})
                    return
                if resto == "/api/sessions":
                    if st.falha_get_sessions:
                        self._responder(
                            int(st.falha_get_sessions),
                            {"error": {"message": "falha simulada em sessions"}},
                        )
                        return
                    qs = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
                    titulo = (qs.get("title") or [None])[0]
                    try:
                        limite = int((qs.get("limit") or ["100"])[0])
                    except ValueError:
                        limite = 100
                    with st.lock:
                        itens = [
                            {"object": "hermes.session", "id": sid, "title": s.get("title")}
                            for sid, s in st.sessoes.items()
                            if s.get("perfil") == perfil
                            and (titulo is None or s.get("title") == titulo)
                        ]
                    self._responder(200, {"object": "list", "data": itens[:limite]})
                    return
                if resto.startswith("/v1/runs/"):
                    rid = resto[len("/v1/runs/"):]
                    with st.lock:
                        run = st.runs.get(rid)
                        if not run or run["perfil"] != perfil:
                            run = None
                        else:
                            run = dict(run)
                    if not run:
                        self._responder(404, {"error": {"message": "run not found"}})
                        return
                    self._responder(
                        200,
                        {
                            "run_id": rid,
                            "status": run["status"],
                            "session_id": run["session_id"],
                            "created_at": run["created_at"],
                            "updated_at": run["updated_at"],
                            "output": None,
                            "error": None,
                        },
                    )
                    return
                self._responder(404, {"error": {"message": "not found"}})

            def do_POST(self):
                perfil, resto = self._partes()
                corpo, bruto = self._ler_corpo()
                self._registrar("POST", corpo, bruto)
                if not self._perfil_ou_404(perfil):
                    return
                if not self._auth(perfil):
                    return
                if resto == "/v1/runs":
                    corpo = corpo if isinstance(corpo, dict) else {}
                    agora = iso(dt.datetime.now(dt.timezone.utc))
                    with st.lock:
                        rid = st.novo_id("run")
                        session_id = corpo.get("session_id") or st.novo_id("api_test")
                        status = st.perfis[perfil].get("auto_status", "running")
                        st.runs[rid] = {
                            "perfil": perfil,
                            "status": status,
                            "session_id": session_id,
                            "created_at": agora,
                            "updated_at": agora,
                            "input": corpo.get("input"),
                            "idempotency_key": (self.headers.get("Idempotency-Key") or ""),
                        }
                    self._responder(
                        202, {"run_id": rid, "status": "started", "session_id": session_id}
                    )
                    return
                if resto.startswith("/v1/runs/") and resto.endswith("/stop"):
                    rid = resto[len("/v1/runs/"):-len("/stop")]
                    with st.lock:
                        run = st.runs.get(rid)
                        if run:
                            run["status"] = "cancelled"
                            run["updated_at"] = iso(dt.datetime.now(dt.timezone.utc))
                    self._responder(200, {"ok": True})
                    return
                if resto == "/api/sessions":
                    corpo = corpo if isinstance(corpo, dict) else {}
                    with st.lock:
                        sid = st.novo_id("api_sess")
                        st.sessoes[sid] = {
                            "title": corpo.get("title"),
                            "perfil": perfil,
                        }
                    self._responder(
                        201,
                        {
                            "object": "hermes.session",
                            "session": {"id": sid, "title": corpo.get("title")},
                        },
                    )
                    return
                self._responder(404, {"error": {"message": "not found"}})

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


class TestPonteApiPerfil(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="ponte_api_perfil_")
        self.hermes_home = os.path.join(self.tmp.name, "hermes")
        self.perfis_dir = os.path.join(self.hermes_home, "profiles")
        os.makedirs(self.perfis_dir, exist_ok=True)
        self.registro = os.path.join(self.tmp.name, "logs", "ponte-registro.jsonl")
        self.estado = Estado()
        self.estado.add_perfil("perfil-alfa", CHAVE_ALFA, auto_status="running")
        self.estado.add_perfil("perfil-beta", CHAVE_BETA, auto_status="running")
        self.estado.add_perfil("perfil-401", CHAVE_401, auto_status="running")
        self._gravar_env("perfil-alfa", CHAVE_ALFA)
        self._gravar_env("perfil-beta", CHAVE_BETA)
        self._gravar_env("perfil-401", CHAVE_401_ERRADA)
        self._gravar_env("perfil-fantasma", CHAVE_FANTASMA)
        self.stub = Stub(self.estado)

    def tearDown(self):
        self.stub.fechar()
        self.tmp.cleanup()

    # ------------------------------------------------------------------ helpers
    def _gravar_env(self, perfil, chave=None, com_linha=True):
        pasta = os.path.join(self.perfis_dir, perfil)
        os.makedirs(pasta, exist_ok=True)
        texto = "OPCAO=1\n"
        if com_linha:
            texto += f"API_SERVER_KEY={chave}\n"
        with open(os.path.join(pasta, ".env"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(texto)

    def cli(self, *args):
        env = dict(os.environ)
        env.pop("HERMES_HOME", None)
        cmd = [
            sys.executable,
            SCRIPT,
            *args,
            "--hermes-home",
            self.hermes_home,
            "--base-url",
            self.stub.base_url,
            "--registro",
            self.registro,
            "--limite-min",
            "20",
        ]
        return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", env=env)

    def despachar(self, order, perfil, projeto, texto, *extra):
        return self.cli(
            "despachar",
            "--order",
            order,
            "--perfil",
            perfil,
            "--projeto",
            projeto,
            "--mensagem",
            texto,
            *extra,
        )

    def ler_bytes_registro(self):
        if not os.path.exists(self.registro):
            return b""
        with open(self.registro, "rb") as fh:
            return fh.read()

    def ler_eventos(self):
        if not os.path.exists(self.registro):
            return []
        with open(self.registro, "r", encoding="utf-8") as fh:
            return [json.loads(l) for l in fh if l.strip()]

    def run_por_order(self, order):
        evs = self.ler_eventos()
        aberturas = [
            e for e in evs if e.get("order_id") == order and e.get("evento") in ("despacho", "contingencia")
        ]
        return aberturas[-1]["run_id"] if aberturas else None

    def envelhecer(self, order, minutos=30, atualizar_updated_at=True):
        """Reescreve o inicio do despacho no registro temporario e o run no stub."""
        rid = self.run_por_order(order)
        antigo = dt.datetime.now(dt.timezone.utc) - dt.timedelta(minutes=minutos)
        linhas = []
        with open(self.registro, "r", encoding="utf-8") as fh:
            for linha in fh:
                if not linha.strip():
                    continue
                ev = json.loads(linha)
                if ev.get("order_id") == order and ev.get("evento") in ("despacho", "contingencia"):
                    ev["ts"] = iso(antigo)
                    ev["inicio"] = iso(antigo)
                linhas.append(json.dumps(ev, ensure_ascii=False, separators=(",", ":")))
        with open(self.registro, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("\n".join(linhas) + "\n")
        if atualizar_updated_at and rid:
            self.estado.set_run(rid, updated_at=iso(antigo))
        return rid

    def criar_ordem_antiga(self, order, perfil, projeto, texto):
        r = self.despachar(order, perfil, projeto, texto)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        rid = self.run_por_order(order)
        self.envelhecer(order, 30)
        return rid

    # 1 ------------------------------------------------------------------------
    def test_duas_ordens_sequenciais_perfis_diferentes(self):
        self.estado.perfis["perfil-alfa"]["auto_status"] = "completed"
        self.estado.perfis["perfil-beta"]["auto_status"] = "completed"
        token_a = "TOKEN_SO_DA_ORDEM_ALFA_111"
        token_b = "TOKEN_SO_DA_ORDEM_BETA_222"

        ra = self.despachar("IF-TEST-A", "perfil-alfa", "P-AA", f"execute {token_a}")
        self.assertEqual(ra.returncode, 0, ra.stdout + ra.stderr)
        self.assertIn("despacho ok order=IF-TEST-A", ra.stdout)

        rb = self.despachar("IF-TEST-B", "perfil-beta", "P-BB", f"execute {token_b}")
        self.assertEqual(rb.returncode, 0, rb.stdout + rb.stderr)
        self.assertIn("despacho ok order=IF-TEST-B", rb.stdout)

        rs = self.cli("sincronizar")
        self.assertEqual(rs.returncode, 0, rs.stdout + rs.stderr)
        self.assertIn("fim order=IF-TEST-B", rs.stdout)

        evs = self.ler_eventos()
        idx = {}
        for i, e in enumerate(evs):
            idx.setdefault((e["order_id"], e["evento"]), i)
        self.assertIn((("IF-TEST-A", "despacho")), idx)
        self.assertIn((("IF-TEST-A", "fim")), idx)
        self.assertIn((("IF-TEST-B", "despacho")), idx)
        self.assertIn((("IF-TEST-B", "fim")), idx)
        self.assertLess(idx[("IF-TEST-A", "despacho")], idx[("IF-TEST-A", "fim")])
        self.assertLess(idx[("IF-TEST-A", "fim")], idx[("IF-TEST-B", "despacho")])
        self.assertLess(idx[("IF-TEST-B", "despacho")], idx[("IF-TEST-B", "fim")])

        desp_a = next(e for e in evs if e["order_id"] == "IF-TEST-A" and e["evento"] == "despacho")
        desp_b = next(e for e in evs if e["order_id"] == "IF-TEST-B" and e["evento"] == "despacho")
        self.assertEqual(desp_a["perfil"], "perfil-alfa")
        self.assertEqual(desp_a["projeto"], "P-AA")
        self.assertEqual(desp_b["perfil"], "perfil-beta")
        self.assertEqual(desp_b["projeto"], "P-BB")
        self.assertNotEqual(desp_a["run_id"], desp_b["run_id"])
        self.assertNotEqual(desp_a["session_id"], desp_b["session_id"])

        posts = self.estado.posts("/v1/runs")
        self.assertEqual(len(posts), 2)
        corpo_alfa = [p for p in posts if p["path"] == "/p/perfil-alfa/v1/runs"]
        corpo_beta = [p for p in posts if p["path"] == "/p/perfil-beta/v1/runs"]
        self.assertEqual(len(corpo_alfa), 1)
        self.assertEqual(len(corpo_beta), 1)
        self.assertIn(token_a, corpo_alfa[0]["body"]["input"])
        self.assertNotIn(token_b, corpo_alfa[0]["body"]["input"])
        self.assertIn(token_b, corpo_beta[0]["body"]["input"])
        self.assertNotIn(token_a, corpo_beta[0]["body"]["input"])
        self.assertEqual(corpo_alfa[0]["headers"].get("idempotency-key"), "IF-TEST-A")
        self.assertEqual(corpo_beta[0]["headers"].get("idempotency-key"), "IF-TEST-B")

    # 2 ------------------------------------------------------------------------
    def test_segunda_ordem_recusada_enquanto_primeira_roda(self):
        ra = self.despachar("IF-TEST-A", "perfil-alfa", "P-AA", "ordem A em andamento")
        self.assertEqual(ra.returncode, 0, ra.stdout + ra.stderr)
        rb = self.despachar("IF-TEST-B", "perfil-beta", "P-BB", "ordem B nao pode sair")
        self.assertEqual(rb.returncode, 2, rb.stdout + rb.stderr)
        self.assertIn("skip: ordem-em-andamento IF-TEST-A", rb.stdout)
        posts = self.estado.posts("/v1/runs")
        self.assertEqual(len(posts), 1)
        self.assertEqual(posts[0]["path"], "/p/perfil-alfa/v1/runs")
        self.assertFalse(any(e.get("order_id") == "IF-TEST-B" for e in self.ler_eventos()))

    # 3 ------------------------------------------------------------------------
    def test_fim_destrava_sincronizar_e_despacha_proxima(self):
        ra = self.despachar("IF-TEST-A", "perfil-alfa", "P-AA", "ordem A")
        self.assertEqual(ra.returncode, 0, ra.stdout + ra.stderr)
        rid_a = self.run_por_order("IF-TEST-A")
        self.estado.set_run(rid_a, status="completed")

        rs = self.cli("sincronizar")
        self.assertEqual(rs.returncode, 0, rs.stdout + rs.stderr)
        self.assertIn("fim order=IF-TEST-A status=completed", rs.stdout)
        fim = next(e for e in self.ler_eventos() if e["order_id"] == "IF-TEST-A" and e["evento"] == "fim")
        self.assertEqual(fim["status"], "completed")
        self.assertIsInstance(fim["duracao_s"], int)

        rb = self.despachar("IF-TEST-B", "perfil-beta", "P-BB", "ordem B")
        self.assertEqual(rb.returncode, 0, rb.stdout + rb.stderr)
        self.assertIn("despacho ok order=IF-TEST-B", rb.stdout)
        self.assertEqual(len(self.estado.posts("/v1/runs")), 2)

    # 4 ------------------------------------------------------------------------
    def test_travamento_por_inatividade(self):
        ra = self.despachar("IF-TEST-A", "perfil-alfa", "P-AA", "ordem A")
        self.assertEqual(ra.returncode, 0, ra.stdout + ra.stderr)
        rid = self.envelhecer("IF-TEST-A", 30, atualizar_updated_at=True)

        # updated_at antigo -> travada=s
        st = self.cli("status", "--order", "IF-TEST-A")
        self.assertEqual(st.returncode, 0, st.stdout + st.stderr)
        self.assertIn("travada=s", st.stdout)
        stj = self.cli("status", "--order", "IF-TEST-A", "--json")
        self.assertEqual(stj.returncode, 0, stj.stdout + stj.stderr)
        item = json.loads(stj.stdout)[0]
        self.assertTrue(item["travada"])
        self.assertEqual(item["status"], "running")
        self.assertGreaterEqual(item["inatividade_s"], 20 * 60)

        sc = self.cli("sincronizar")
        self.assertEqual(sc.returncode, 0, sc.stdout + sc.stderr)
        self.assertIn("aberta order=IF-TEST-A status=running", sc.stdout)
        self.assertIn("travada=s", sc.stdout)
        self.assertFalse(any(e["evento"] == "fim" for e in self.ler_eventos()))

        # updated_at recente -> travada=n
        self.estado.set_run(rid, updated_at=iso(dt.datetime.now(dt.timezone.utc)))
        st2 = self.cli("status", "--order", "IF-TEST-A")
        self.assertIn("travada=n", st2.stdout)
        stj2 = self.cli("status", "--order", "IF-TEST-A", "--json")
        self.assertFalse(json.loads(stj2.stdout)[0]["travada"])
        sc2 = self.cli("sincronizar")
        self.assertIn("travada=n", sc2.stdout)

        # recente e terminal -> fim e destrava
        self.estado.set_run(rid, status="completed", updated_at=iso(dt.datetime.now(dt.timezone.utc)))
        sc3 = self.cli("sincronizar")
        self.assertEqual(sc3.returncode, 0, sc3.stdout + sc3.stderr)
        self.assertIn("fim order=IF-TEST-A status=completed", sc3.stdout)

    # 5 ------------------------------------------------------------------------
    def test_contingencia_para_run_travado_sem_reenviar_ordem(self):
        original = "ORDEM ORIGINAL TOKEN_UNICO_ORIGINAL_555"
        rid_antigo = self.criar_ordem_antiga("IF-TEST-A", "perfil-alfa", "P-AA", original)
        desp = next(e for e in self.ler_eventos() if e["evento"] == "despacho")
        self.assertEqual(desp["run_id"], rid_antigo)

        nota = "NOTA DE RETOMADA NOVA: contexto e proximo passo, sem repetir a ordem."
        nota_path = os.path.join(self.tmp.name, "nota.txt")
        with open(nota_path, "w", encoding="utf-8", newline="") as fh:
            fh.write(nota)

        r = self.cli(
            "contingencia",
            "--order",
            "IF-TEST-A",
            "--arquivo",
            nota_path,
            "--motivo",
            "run travado sem atividade",
        )
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("contingencia ok order=IF-TEST-A", r.stdout)
        self.assertIn(f"run_anterior={rid_antigo}", r.stdout)

        # run antigo foi parado
        stops = self.estado.reqs("POST", f"/v1/runs/{rid_antigo}/stop")
        self.assertEqual(len(stops), 1)
        self.assertEqual(stops[0]["path"], "/p/perfil-alfa/v1/runs/%s/stop" % rid_antigo)
        self.assertEqual(self.estado.runs[rid_antigo]["status"], "cancelled")

        # sessao nova criada (a sessao Gestor persistente do despacho e outra)
        sessoes = [
            s
            for s in self.estado.reqs("POST", "/api/sessions")
            if str((s["body"] or {}).get("title") or "").startswith("Contingencia")
        ]
        self.assertEqual(len(sessoes), 1)
        self.assertEqual(sessoes[0]["body"]["title"], "Contingencia IF-TEST-A")
        sids_criados = [
            sid
            for sid, s in self.estado.sessoes.items()
            if str(s.get("title") or "").startswith("Contingencia")
        ]
        self.assertEqual(len(sids_criados), 1)
        sid_novo = sids_criados[0]

        # POSTs de /v1/runs: original + contingencia
        runs_posts = self.estado.posts("/v1/runs")
        self.assertEqual(len(runs_posts), 2)
        cont_post = runs_posts[1]
        self.assertEqual(cont_post["headers"].get("idempotency-key"), "IF-TEST-A-c1")
        self.assertEqual(cont_post["body"]["input"], nota)
        self.assertNotEqual(cont_post["body"]["input"], original)
        self.assertEqual(cont_post["body"]["session_id"], sid_novo)
        self.assertNotIn("TOKEN_UNICO_ORIGINAL_555", cont_post["raw"])
        self.assertIn("TOKEN_UNICO_ORIGINAL_555", runs_posts[0]["raw"])

        ev = next(e for e in self.ler_eventos() if e["evento"] == "contingencia")
        self.assertEqual(ev["order_id"], "IF-TEST-A")
        self.assertEqual(ev["run_anterior"], rid_antigo)
        self.assertEqual(ev["session_anterior"], desp["session_id"])
        self.assertNotEqual(ev["run_id"], rid_antigo)
        self.assertEqual(ev["session_id"], sid_novo)
        self.assertEqual(ev["perfil"], "perfil-alfa")
        self.assertEqual(ev["projeto"], "P-AA")
        self.assertEqual(ev["idempotency_key"], "IF-TEST-A-c1")
        self.assertEqual(ev["input_sha256"], hashlib.sha256(nota.encode("utf-8")).hexdigest())
        self.assertEqual(ev["stop_http"], 200)
        self.assertEqual(ev["motivo"], "run travado sem atividade")
        # o run novo existe no stub com a sessao nova
        self.assertEqual(self.estado.runs[ev["run_id"]]["session_id"], sid_novo)

    # 6 ------------------------------------------------------------------------
    def test_contingencia_recusas_e_teto(self):
        original = "ORDEM ORIGINAL QUE NAO PODE SER REENVIADA"
        r0 = self.despachar("IF-TEST-A", "perfil-alfa", "P-AA", original)
        self.assertEqual(r0.returncode, 0, r0.stdout + r0.stderr)

        # texto igual ao da ordem -> recusa exit 2, sem POST novo
        p_igual = os.path.join(self.tmp.name, "igual.txt")
        with open(p_igual, "w", encoding="utf-8", newline="") as fh:
            fh.write(original)
        posts_antes = len(self.estado.posts())
        r_igual = self.cli("contingencia", "--order", "IF-TEST-A", "--arquivo", p_igual)
        self.assertEqual(r_igual.returncode, 2, r_igual.stdout + r_igual.stderr)
        self.assertIn("recusa: texto igual ao da ordem ja despachada", r_igual.stdout)
        self.assertEqual(len(self.estado.posts()), posts_antes)

        # ordem nao travada (recente) sem --forcar -> skip exit 2; com --forcar passa
        p1 = os.path.join(self.tmp.name, "nota_a_1.txt")
        with open(p1, "w", encoding="utf-8", newline="") as fh:
            fh.write("nota de retomada numero 1 para a ordem A")
        r_skip = self.cli("contingencia", "--order", "IF-TEST-A", "--arquivo", p1)
        self.assertEqual(r_skip.returncode, 2, r_skip.stdout + r_skip.stderr)
        self.assertIn("skip: ordem-nao-travada IF-TEST-A", r_skip.stdout)
        self.assertEqual(len(self.estado.posts()), posts_antes)
        r_forca = self.cli("contingencia", "--order", "IF-TEST-A", "--arquivo", p1, "--forcar")
        self.assertEqual(r_forca.returncode, 0, r_forca.stdout + r_forca.stderr)
        self.assertIn("contingencia ok order=IF-TEST-A", r_forca.stdout)

        # teto de 2 contingencias: c2 ok, c3 recusada exit 2
        p2 = os.path.join(self.tmp.name, "nota_a_2.txt")
        with open(p2, "w", encoding="utf-8", newline="") as fh:
            fh.write("nota de retomada numero 2 para a ordem A")
        r_c2 = self.cli("contingencia", "--order", "IF-TEST-A", "--arquivo", p2, "--forcar")
        self.assertEqual(r_c2.returncode, 0, r_c2.stdout + r_c2.stderr)
        self.assertIn("contingencia ok order=IF-TEST-A", r_c2.stdout)
        posts_depois_c2 = len(self.estado.posts())
        p3 = os.path.join(self.tmp.name, "nota_a_3.txt")
        with open(p3, "w", encoding="utf-8", newline="") as fh:
            fh.write("nota de retomada numero 3 para a ordem A")
        r_teto = self.cli("contingencia", "--order", "IF-TEST-A", "--arquivo", p3, "--forcar")
        self.assertEqual(r_teto.returncode, 2, r_teto.stdout + r_teto.stderr)
        self.assertIn("skip: teto-contingencias IF-TEST-A", r_teto.stdout)
        self.assertIn("escale ao MegaMan", r_teto.stdout)
        self.assertEqual(len(self.estado.posts()), posts_depois_c2)
        conts = [e for e in self.ler_eventos() if e["evento"] == "contingencia" and e["order_id"] == "IF-TEST-A"]
        self.assertEqual(len(conts), 2)
        self.assertEqual([e["idempotency_key"] for e in conts], ["IF-TEST-A-c1", "IF-TEST-A-c2"])

    # 7 ------------------------------------------------------------------------
    # 7 ------------------------------------------------------------------------
    def test_chave_ausente_401_e_perfil_desconhecido(self):
        self._gravar_env("perfil-sem-chave", None, com_linha=False)
        r_sem = self.despachar("IF-TEST-SEM", "perfil-sem-chave", "P-XX", "texto")
        self.assertEqual(r_sem.returncode, 1, r_sem.stdout + r_sem.stderr)
        self.assertIn("API_SERVER_KEY", r_sem.stdout)
        self.assertIn("perfil-sem-chave", r_sem.stdout)
        self.assertEqual(len(self.estado.requests), 0)
        self.assertFalse(os.path.exists(self.registro))

        r_401 = self.despachar("IF-TEST-401", "perfil-401", "P-XX", "texto")
        self.assertEqual(r_401.returncode, 1, r_401.stdout + r_401.stderr)
        self.assertIn("HTTP 401", r_401.stdout)
        self.assertNotIn(CHAVE_401, r_401.stdout + r_401.stderr)
        self.assertNotIn(CHAVE_401_ERRADA, r_401.stdout + r_401.stderr)
        self.assertFalse(os.path.exists(self.registro))

        r_404 = self.despachar("IF-TEST-404", "perfil-fantasma", "P-XX", "texto")
        self.assertEqual(r_404.returncode, 1, r_404.stdout + r_404.stderr)
        self.assertIn("HTTP 404", r_404.stdout)
        self.assertIn("profile_unknown", r_404.stdout)
        self.assertFalse(os.path.exists(self.registro))
        self.assertFalse(any(r["method"] == "POST" for r in self.estado.requests))

    # 8 ------------------------------------------------------------------------
    def test_ordem_ja_registrada_nao_reenvia(self):
        r1 = self.despachar("IF-TEST-A", "perfil-alfa", "P-AA", "texto original")
        self.assertEqual(r1.returncode, 0, r1.stdout + r1.stderr)
        antes = self.ler_bytes_registro()
        r2 = self.despachar("IF-TEST-A", "perfil-alfa", "P-AA", "texto original")
        self.assertEqual(r2.returncode, 2, r2.stdout + r2.stderr)
        self.assertIn("skip: ordem-ja-registrada IF-TEST-A", r2.stdout)
        self.assertEqual(len(self.estado.posts("/v1/runs")), 1)
        self.assertEqual(self.ler_bytes_registro(), antes)

    # 9 ------------------------------------------------------------------------
    def test_simular_nao_faz_post_nem_grava(self):
        r = self.despachar("IF-TEST-A", "perfil-alfa", "P-AA", "texto simulado", "--simular")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("simular: despacharia order=IF-TEST-A perfil=perfil-alfa", r.stdout)
        self.assertEqual(len(self.estado.posts()), 0)
        self.assertFalse(os.path.exists(self.registro))

    # 10 -----------------------------------------------------------------------
    def test_status_somente_leitura_e_json_valido(self):
        r = self.despachar("IF-TEST-A", "perfil-alfa", "P-AA", "texto status")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        antes = self.ler_bytes_registro()
        st = self.cli("status")
        self.assertEqual(st.returncode, 0, st.stdout + st.stderr)
        self.assertIn("order=IF-TEST-A", st.stdout)
        self.assertIn("travada=", st.stdout)
        self.assertEqual(self.ler_bytes_registro(), antes)
        stj = self.cli("status", "--json")
        self.assertEqual(stj.returncode, 0, stj.stdout + stj.stderr)
        dados = json.loads(stj.stdout)
        self.assertIsInstance(dados, list)
        self.assertEqual(dados[0]["order_id"], "IF-TEST-A")
        self.assertEqual(dados[0]["perfil"], "perfil-alfa")
        self.assertIn("inatividade_s", dados[0])
        self.assertEqual(self.ler_bytes_registro(), antes)
        # order inexistente: exit 0, sem gravar
        stx = self.cli("status", "--order", "IF-NAO-EXISTE")
        self.assertEqual(stx.returncode, 0, stx.stdout + stx.stderr)
        self.assertEqual(self.ler_bytes_registro(), antes)


    # 11 -----------------------------------------------------------------------
    def test_sessao_persistente_reusa_mesmo_session_id_no_mesmo_perfil(self):
        self.estado.perfis["perfil-alfa"]["auto_status"] = "completed"
        r1 = self.despachar("IF-TEST-A", "perfil-alfa", "P-AA", "primeira ordem")
        self.assertEqual(r1.returncode, 0, r1.stdout + r1.stderr)
        r2 = self.despachar("IF-TEST-B", "perfil-alfa", "P-AA", "segunda ordem")
        self.assertEqual(r2.returncode, 0, r2.stdout + r2.stderr)

        evs = self.ler_eventos()
        desp_a = next(e for e in evs if e["order_id"] == "IF-TEST-A" and e["evento"] == "despacho")
        desp_b = next(e for e in evs if e["order_id"] == "IF-TEST-B" and e["evento"] == "despacho")
        self.assertTrue(desp_a["session_id"])
        self.assertEqual(desp_a["session_id"], desp_b["session_id"])

        runs = self.estado.posts("/v1/runs")
        self.assertEqual(len(runs), 2)
        self.assertEqual(runs[0]["body"].get("session_id"), desp_a["session_id"])
        self.assertEqual(runs[1]["body"].get("session_id"), desp_a["session_id"])

        criadas = [
            s
            for s in self.estado.reqs("POST", "/api/sessions")
            if s["path"] == "/p/perfil-alfa/api/sessions" and s["body"].get("title") == "Gestor"
        ]
        self.assertEqual(len(criadas), 1)
        gestor = [
            sid
            for sid, s in self.estado.sessoes.items()
            if s.get("perfil") == "perfil-alfa" and s.get("title") == "Gestor"
        ]
        self.assertEqual(len(gestor), 1)
        self.assertEqual(gestor[0], desp_a["session_id"])
        gets = self.estado.reqs("GET", "/api/sessions")
        self.assertEqual(len(gets), 2)
        qs = urllib.parse.parse_qs(gets[0]["query"])
        self.assertEqual(qs.get("title"), ["Gestor"])

    # 12 -----------------------------------------------------------------------
    def test_dois_perfis_sessoes_gestor_distintas(self):
        self.estado.perfis["perfil-alfa"]["auto_status"] = "completed"
        self.estado.perfis["perfil-beta"]["auto_status"] = "completed"
        r1 = self.despachar("IF-TEST-A", "perfil-alfa", "P-AA", "ordem alfa")
        self.assertEqual(r1.returncode, 0, r1.stdout + r1.stderr)
        r2 = self.despachar("IF-TEST-B", "perfil-beta", "P-BB", "ordem beta")
        self.assertEqual(r2.returncode, 0, r2.stdout + r2.stderr)

        evs = self.ler_eventos()
        desp_a = next(e for e in evs if e["order_id"] == "IF-TEST-A" and e["evento"] == "despacho")
        desp_b = next(e for e in evs if e["order_id"] == "IF-TEST-B" and e["evento"] == "despacho")
        self.assertNotEqual(desp_a["session_id"], desp_b["session_id"])
        gestor_alfa = [
            sid
            for sid, s in self.estado.sessoes.items()
            if s.get("perfil") == "perfil-alfa" and s.get("title") == "Gestor"
        ]
        gestor_beta = [
            sid
            for sid, s in self.estado.sessoes.items()
            if s.get("perfil") == "perfil-beta" and s.get("title") == "Gestor"
        ]
        self.assertEqual(gestor_alfa, [desp_a["session_id"]])
        self.assertEqual(gestor_beta, [desp_b["session_id"]])
        criadas = [
            s
            for s in self.estado.reqs("POST", "/api/sessions")
            if (s["body"] or {}).get("title") == "Gestor"
        ]
        self.assertEqual(len(criadas), 2)

    # 13 -----------------------------------------------------------------------
    def test_post_v1_runs_corpo_contem_session_id(self):
        self.estado.perfis["perfil-alfa"]["auto_status"] = "completed"
        r = self.despachar("IF-TEST-A", "perfil-alfa", "P-AA", "texto com sessao")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        runs = self.estado.posts("/v1/runs")
        self.assertEqual(len(runs), 1)
        corpo = runs[0]["body"]
        self.assertIn("session_id", corpo)
        self.assertTrue(str(corpo["session_id"]).strip())
        self.assertEqual(corpo["input"], "texto com sessao")
        self.assertEqual(runs[0]["headers"].get("idempotency-key"), "IF-TEST-A")

    # 14 -----------------------------------------------------------------------
    def test_falha_get_api_sessions_fail_closed_sem_post_nem_evento(self):
        self.estado.falha_get_sessions = 500
        r = self.despachar("IF-TEST-FALHA", "perfil-alfa", "P-AA", "nao deve sair")
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("GET /api/sessions", r.stdout)
        self.assertEqual(self.estado.posts("/v1/runs"), [])
        self.assertEqual(self.estado.posts("/api/sessions"), [])
        self.assertFalse(
            any(
                e.get("order_id") == "IF-TEST-FALHA" and e.get("evento") == "despacho"
                for e in self.ler_eventos()
            )
        )
        self.assertFalse(os.path.exists(self.registro))

    # 15 -----------------------------------------------------------------------
    def _carregar_modulo(self):
        spec = importlib.util.spec_from_file_location("ponte_api_perfil_teste", SCRIPT)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

    def _gravar_env_raiz(self, chave):
        with open(os.path.join(self.hermes_home, ".env"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(f"API_SERVER_KEY={chave}\n")

    def test_ler_chave_perfil_default_le_env_da_raiz(self):
        chave = "chave-default-falsa-0123456789abcdef"
        self._gravar_env_raiz(chave)
        mod = self._carregar_modulo()
        self.assertEqual(mod.ler_chave_perfil(self.hermes_home, "default"), chave)

    def test_ler_chave_perfil_alfa_le_profiles_e_nao_raiz(self):
        chave_raiz = "chave-raiz-falsa-0123456789abcdef"
        chave_alfa = "chave-alfa-falsa-0123456789abcdef"
        self._gravar_env_raiz(chave_raiz)
        self._gravar_env("alfa", chave_alfa)
        mod = self._carregar_modulo()
        self.assertEqual(mod.ler_chave_perfil(self.hermes_home, "alfa"), chave_alfa)

    def test_ler_chave_perfil_default_sem_env_raiz_erro_cita_caminho(self):
        mod = self._carregar_modulo()
        caminho = os.path.join(self.hermes_home, ".env")
        with self.assertRaises(mod.Erro) as ctx:
            mod.ler_chave_perfil(self.hermes_home, "default")
        self.assertIn(caminho, str(ctx.exception))


if __name__ == "__main__":
    unittest.main(verbosity=2)
