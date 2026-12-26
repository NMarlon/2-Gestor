#!/usr/bin/env python3
"""Ponte API por perfil do Hermes (Fase B3) — despacho, status, sincronizacao, contingencia.

Fala com o gateway do Hermes em /p/<perfil>/... usando a API_SERVER_KEY do proprio
perfil (arquivo <hermes-home>/profiles/<perfil>/.env; o perfil default usa <hermes-home>/.env). Nunca imprime chave.
Desde IF-20261225-001 os perfis de gestor compartilham a chave unica (a chave-mestra
do perfil default; ver chave_mestra_gestores.py).
O despacho usa uma sessao persistente por perfil titulada "Gestor" (GET/POST
/p/<perfil>/api/sessions; o session_id vai no POST /v1/runs) — uma sessao viva por
gestor; contingencia continua criando sessao nova propria.

Subcomandos:
  despachar    --order <id> --perfil <perfil> --projeto <P> (--mensagem <txt> | --arquivo <path>)
               [--simular] [--json]
  status       [--order <id>] [--json]           (somente leitura; nao grava)
  sincronizar  [--json]                          (grava so evento fim)
  contingencia --order <id> --arquivo <nota> [--motivo <txt>] [--forcar] [--simular] [--json]

Defaults:
  --base-url    http://127.0.0.1:8642
  --registro    <pasta do script>/../logs/ponte-registro.jsonl
  --hermes-home %LOCALAPPDATA%\\hermes (env HERMES_HOME tem prioridade sobre o default)
  --limite-min  20
  timeout HTTP  30 s

Exit codes: 0 ok · 2 recusa/skip (nada enviado e nada gravado) · 1 erro.
Registro JSONL append-only: eventos despacho, fim e contingencia.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

TERMINAIS = {"completed", "failed", "cancelled", "interrupted"}
TIMEOUT_PADRAO = 30.0
LIMITE_MIN_PADRAO = 20.0
TITULO_SESSAO = "Gestor"

_SEGREDOS: list[str] = []


class Skip(Exception):
    """Recusa/skip: exit 2, nada enviado e nada gravado."""


class Erro(Exception):
    """Erro: exit 1."""


# ---------------------------------------------------------------------------
# utilidades
# ---------------------------------------------------------------------------


def agora() -> _dt.datetime:
    return _dt.datetime.now(_dt.timezone.utc)


def iso(dt: _dt.datetime) -> str:
    return dt.astimezone(_dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def parse_tempo(valor: Any) -> _dt.datetime | None:
    """Aceita ISO-8601 (com Z/offset) ou epoch numerico (s/ms). Devolve UTC ou None."""
    if valor is None:
        return None
    if isinstance(valor, bool):
        return None
    if isinstance(valor, (int, float)):
        n = float(valor)
        if n > 1e11:  # milissegundos
            n = n / 1000.0
        try:
            return _dt.datetime.fromtimestamp(n, _dt.timezone.utc)
        except (OverflowError, OSError, ValueError):
            return None
    if isinstance(valor, str):
        s = valor.strip()
        if not s:
            return None
        try:
            n = float(s)
            return parse_tempo(n)
        except ValueError:
            pass
        texto = s[:-1] + "+00:00" if s.endswith(("Z", "z")) else s
        try:
            dt = _dt.datetime.fromisoformat(texto)
        except ValueError:
            return None
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=_dt.timezone.utc)
        return dt.astimezone(_dt.timezone.utc)
    return None


def sanitizar(texto: Any, limite: int = 200) -> str:
    s = str(texto)
    for segredo in _SEGREDOS:
        if segredo:
            s = s.replace(segredo, "***")
    s = s.replace("\r", " ").replace("\n", " ").strip()
    return s[:limite]


def sha256_texto(texto: str) -> str:
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


def caminho_padrao_registro() -> str:
    base = os.path.dirname(os.path.abspath(__file__))
    return os.path.normpath(os.path.join(base, "..", "logs", "ponte-registro.jsonl"))


def caminho_padrao_hermes_home() -> str:
    env = os.environ.get("HERMES_HOME")
    if env:
        return env
    local = os.environ.get("LOCALAPPDATA")
    if local:
        return os.path.join(local, "hermes")
    return os.path.join(os.path.expanduser("~"), "AppData", "Local", "hermes")


# ---------------------------------------------------------------------------
# chave do perfil
# ---------------------------------------------------------------------------


def ler_chave_perfil(hermes_home: str, perfil: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", perfil or ""):
        raise Erro(f"perfil invalido: {sanitizar(perfil, 80)!r}")
    if perfil == "default":
        env_path = os.path.join(hermes_home, ".env")
    else:
        env_path = os.path.join(hermes_home, "profiles", perfil, ".env")
    if not os.path.isfile(env_path):
        raise Erro(f"perfil {perfil}: API_SERVER_KEY ausente (.env nao encontrado em {env_path})")
    try:
        with open(env_path, "r", encoding="utf-8", errors="replace") as fh:
            linhas = fh.readlines()
    except OSError as exc:
        raise Erro(f"perfil {perfil}: nao consegui ler .env ({type(exc).__name__})") from None
    chave: str | None = None
    for linha in linhas:
        m = re.match(r"^\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)$", linha)
        if not m or m.group(1) != "API_SERVER_KEY":
            continue
        valor = m.group(2).strip()
        if len(valor) >= 2 and valor[0] == valor[-1] and valor[0] in ("'", '"'):
            valor = valor[1:-1].strip()
        if valor:
            chave = valor
    if not chave or len(chave) < 16:
        raise Erro(f"perfil {perfil}: API_SERVER_KEY ausente ou invalida (<16 chars) em {env_path}")
    _SEGREDOS.append(chave)
    return chave


# ---------------------------------------------------------------------------
# HTTP
# ---------------------------------------------------------------------------


class Resposta:
    def __init__(self, status: int, dados: Any, bruto: bytes):
        self.status = status
        self.dados = dados
        self.bruto = bruto

    @property
    def erro_msg(self) -> str | None:
        return _extrair_msg_erro(self.dados)

    @property
    def erro_code(self) -> str | None:
        return _extrair_code_erro(self.dados)


def _extrair_msg_erro(dados: Any) -> str | None:
    if isinstance(dados, dict):
        err = dados.get("error")
        if isinstance(err, dict):
            msg = err.get("message") or err.get("detail")
            if msg:
                return sanitizar(msg)
        elif isinstance(err, str) and err:
            return sanitizar(err)
        for campo in ("message", "detail", "mensagem"):
            if dados.get(campo):
                return sanitizar(dados.get(campo))
    return None


def _extrair_code_erro(dados: Any) -> str | None:
    if isinstance(dados, dict):
        err = dados.get("error")
        if isinstance(err, dict):
            c = err.get("code") or err.get("type")
            if c:
                return sanitizar(c, 80)
        for campo in ("code", "codigo"):
            if dados.get(campo):
                return sanitizar(dados.get(campo), 80)
    return None


def http_json(
    metodo: str,
    url: str,
    *,
    chave: str | None = None,
    corpo: Any = None,
    cabecalhos: dict[str, str] | None = None,
    timeout: float = TIMEOUT_PADRAO,
    aceitar_erro_http: bool = False,
) -> Resposta:
    headers = {"Accept": "application/json"}
    if chave:
        headers["Authorization"] = "Bearer " + chave
    data: bytes | None = None
    if corpo is not None:
        data = json.dumps(corpo, ensure_ascii=False).encode("utf-8")
        headers["Content-Type"] = "application/json"
    if cabecalhos:
        headers.update(cabecalhos)
    req = urllib.request.Request(url, data=data, headers=headers, method=metodo)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            bruto = resp.read()
            status = resp.status
    except urllib.error.HTTPError as exc:
        bruto = exc.read()
        status = exc.code
        if not aceitar_erro_http:
            try:
                dados_err = json.loads(bruto.decode("utf-8", "replace")) if bruto else None
            except ValueError:
                dados_err = None
            resp_err = Resposta(status, dados_err, bruto)
            detalhe = f"HTTP {status}"
            msg = resp_err.erro_msg
            code = resp_err.erro_code
            if msg:
                detalhe += f" {msg}"
            if code:
                detalhe += f" ({code})"
            raise Erro(detalhe) from None
        dados_err = None
        try:
            dados_err = json.loads(bruto.decode("utf-8", "replace")) if bruto else None
        except ValueError:
            dados_err = None
        return Resposta(status, dados_err, bruto)
    except (urllib.error.URLError, OSError, TimeoutError) as exc:
        motivo = getattr(exc, "reason", exc)
        raise Erro(f"falha de rede: {sanitizar(motivo, 120)}") from None

    dados: Any = None
    if bruto:
        try:
            dados = json.loads(bruto.decode("utf-8", "replace"))
        except ValueError:
            dados = None
    return Resposta(status, dados, bruto)


def url_base(base_url: str, perfil: str, caminho: str) -> str:
    return base_url.rstrip("/") + f"/p/{perfil}/" + caminho.lstrip("/")


def get_run(base_url: str, perfil: str, chave: str, run_id: str, timeout: float) -> dict[str, Any]:
    r = http_json("GET", url_base(base_url, perfil, f"v1/runs/{run_id}"), chave=chave, timeout=timeout)
    if not isinstance(r.dados, dict):
        raise Erro(f"GET run {run_id}: resposta invalida (HTTP {r.status})")
    return r.dados


def _listar_sessoes(dados: Any) -> list[Any]:
    if isinstance(dados, list):
        return dados
    if isinstance(dados, dict):
        for campo in ("data", "sessions"):
            lista = dados.get(campo)
            if isinstance(lista, list):
                return lista
    return []


def _extrair_id_sessao_criada(dados: Any) -> str:
    if isinstance(dados, dict):
        sess = dados.get("session")
        if isinstance(sess, dict):
            sid = sess.get("id") or sess.get("session_id")
            if sid:
                return str(sid)
        sid = dados.get("session_id") or dados.get("id")
        if sid:
            return str(sid)
    return ""


def resolver_sessao_persistente(base_url: str, perfil: str, chave: str, timeout: float) -> str:
    """Resolve (ou cria) a sessao persistente titulada TITULO_SESSAO do perfil."""
    query = urllib.parse.urlencode({"title": TITULO_SESSAO, "limit": 10})
    url_get = url_base(base_url, perfil, "api/sessions") + "?" + query
    try:
        resp = http_json("GET", url_get, chave=chave, timeout=timeout)
    except Erro as exc:
        raise Erro(f"perfil {perfil} GET /api/sessions: {exc}") from None
    if resp.status != 200:
        raise Erro(f"perfil {perfil} GET /api/sessions HTTP {resp.status}")
    for item in _listar_sessoes(resp.dados):
        if not isinstance(item, dict):
            continue
        if str(item.get("title") or "") != TITULO_SESSAO:
            continue
        sid = item.get("id") or item.get("session_id")
        if sid:
            return str(sid)
    try:
        resp_post = http_json(
            "POST",
            url_base(base_url, perfil, "api/sessions"),
            chave=chave,
            corpo={"title": TITULO_SESSAO},
            timeout=timeout,
        )
    except Erro as exc:
        raise Erro(f"perfil {perfil} POST /api/sessions: {exc}") from None
    if resp_post.status not in (200, 201):
        raise Erro(f"perfil {perfil} POST /api/sessions HTTP {resp_post.status}")
    sid = _extrair_id_sessao_criada(resp_post.dados)
    if not sid:
        raise Erro(f"perfil {perfil} sem session.id ao criar sessao {TITULO_SESSAO}")
    return sid


# ---------------------------------------------------------------------------
# registro JSONL
# ---------------------------------------------------------------------------


def carregar_registro(path: str) -> list[dict[str, Any]]:
    if not os.path.exists(path):
        return []
    eventos: list[dict[str, Any]] = []
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            for n, linha in enumerate(fh, 1):
                s = linha.strip()
                if not s:
                    continue
                try:
                    ev = json.loads(s)
                except ValueError:
                    raise Erro(f"registro invalido na linha {n}: JSON ilegivel") from None
                if not isinstance(ev, dict):
                    raise Erro(f"registro invalido na linha {n}: evento nao e objeto")
                eventos.append(ev)
    except OSError as exc:
        raise Erro(f"nao consegui ler registro: {type(exc).__name__}") from None
    return eventos


def anexar_evento(path: str, evento: dict[str, Any]) -> None:
    try:
        pasta = os.path.dirname(os.path.abspath(path))
        os.makedirs(pasta, exist_ok=True)
        with open(path, "a", encoding="utf-8", newline="\n") as fh:
            fh.write(json.dumps(evento, ensure_ascii=False, separators=(",", ":")) + "\n")
            fh.flush()
    except OSError as exc:
        raise Erro(f"nao consegui gravar no registro: {type(exc).__name__}") from None


class Ordem:
    """Estado derivado do registro para um order_id."""

    def __init__(self, order_id: str, eventos_order: list[dict[str, Any]]):
        self.order_id = order_id
        self.eventos = eventos_order
        aberturas = [e for e in eventos_order if e.get("evento") in ("despacho", "contingencia")]
        fins = {e.get("run_id"): e for e in eventos_order if e.get("evento") == "fim"}
        self.tem_registro = bool(eventos_order)
        self.abertura = aberturas[-1] if aberturas else None
        self.fins = fins
        self.aberta = bool(self.abertura) and self.abertura.get("run_id") not in fins
        self.fim = fins.get(self.abertura.get("run_id")) if self.abertura else None
        self.contingencias = sum(1 for e in eventos_order if e.get("evento") == "contingencia")

    @property
    def run_id(self) -> str:
        return str((self.abertura or {}).get("run_id") or "")

    @property
    def perfil(self) -> str:
        return str((self.abertura or {}).get("perfil") or "")

    @property
    def projeto(self) -> str:
        return str((self.abertura or {}).get("projeto") or "")

    @property
    def session_id(self) -> str:
        return str((self.abertura or {}).get("session_id") or "")

    @property
    def inicio_dt(self) -> _dt.datetime:
        dt = parse_tempo((self.abertura or {}).get("inicio")) or parse_tempo((self.abertura or {}).get("ts"))
        return dt or agora()

    @property
    def inicio_iso(self) -> str:
        return str((self.abertura or {}).get("inicio") or (self.abertura or {}).get("ts") or "")

    @property
    def input_sha256(self) -> str:
        return str((self.abertura or {}).get("input_sha256") or "")

    def hashes_registrados(self) -> set[str]:
        return {str(e.get("input_sha256")) for e in self.eventos if e.get("input_sha256")}


def derivar_ordens(eventos: list[dict[str, Any]]) -> dict[str, Ordem]:
    por_ordem: dict[str, list[dict[str, Any]]] = {}
    for ev in eventos:
        oid = ev.get("order_id")
        if oid:
            por_ordem.setdefault(str(oid), []).append(ev)
    return {oid: Ordem(oid, evs) for oid, evs in por_ordem.items()}


# ---------------------------------------------------------------------------
# avaliacao de travamento
# ---------------------------------------------------------------------------


def avaliar_run(
    dados_run: dict[str, Any] | None,
    inicio_dt: _dt.datetime,
    agora_dt: _dt.datetime,
    limite_min: float,
) -> tuple[str, int, int, bool]:
    """Devolve (status, idade_s, inatividade_s, travada) a partir do run vivo."""
    status = str((dados_run or {}).get("status") or "desconhecido")
    updated_dt = parse_tempo((dados_run or {}).get("updated_at"))
    ref = updated_dt if (updated_dt and updated_dt > inicio_dt) else inicio_dt
    inatividade_s = int(max(0.0, (agora_dt - ref).total_seconds()))
    idade_s = int(max(0.0, (agora_dt - inicio_dt).total_seconds()))
    travada = (status not in TERMINAIS) and (inatividade_s >= float(limite_min) * 60.0)
    return status, idade_s, inatividade_s, travada


def duracao_s(inicio_dt: _dt.datetime, agora_dt: _dt.datetime) -> int:
    return int(max(0.0, (agora_dt - inicio_dt).total_seconds()))


# ---------------------------------------------------------------------------
# subcomandos
# ---------------------------------------------------------------------------


def ler_texto(args: argparse.Namespace, exigir: bool = True) -> str:
    if getattr(args, "mensagem", None) is not None and getattr(args, "arquivo", None) is not None:
        raise Erro("use --mensagem ou --arquivo, nao os dois")
    if getattr(args, "mensagem", None) is not None:
        texto = args.mensagem
    elif getattr(args, "arquivo", None) is not None:
        try:
            with open(args.arquivo, "r", encoding="utf-8") as fh:
                texto = fh.read()
        except OSError as exc:
            raise Erro(f"nao consegui ler arquivo {args.arquivo}: {type(exc).__name__}") from None
    else:
        if exigir:
            raise Erro("informe --mensagem ou --arquivo")
        return ""
    if not texto.strip():
        raise Erro("texto vazio")
    return texto


def cmd_despachar(args: argparse.Namespace) -> int:
    order_id = (args.order or "").strip()
    perfil = (args.perfil or "").strip()
    projeto = (args.projeto or "").strip()
    if not order_id:
        raise Erro("--order vazio")
    if not perfil:
        raise Erro("--perfil vazio")
    if not projeto:
        raise Erro("--projeto vazio")
    texto = ler_texto(args, exigir=True)

    eventos = carregar_registro(args.registro)
    ordens = derivar_ordens(eventos)

    # 1) ordem ja registrada nunca e reenviada
    if order_id in ordens and ordens[order_id].tem_registro:
        raise Skip(f"skip: ordem-ja-registrada {order_id}")

    # 2) uma ordem por vez: avalia as ordens abertas no registro
    fechamentos: list[tuple[Ordem, str]] = []
    for oid, ordem in ordens.items():
        if not ordem.aberta:
            continue
        try:
            chave_aberta = ler_chave_perfil(args.hermes_home, ordem.perfil)
            dados = get_run(args.base_url, ordem.perfil, chave_aberta, ordem.run_id, args.timeout)
            status = str(dados.get("status") or "desconhecido")
            if status in TERMINAIS:
                fechamentos.append((ordem, status))
                continue
            raise Skip(f"skip: ordem-em-andamento {oid} status={status}")
        except Skip:
            raise
        except Erro:
            # fail closed: sem confirmacao de status, nao despacha
            raise Skip(f"skip: ordem-em-andamento {oid} status=desconhecido") from None
    for ordem, status in fechamentos:
        agora_dt = agora()
        anexar_evento(
            args.registro,
            {
                "evento": "fim",
                "ts": iso(agora_dt),
                "order_id": ordem.order_id,
                "perfil": ordem.perfil,
                "run_id": ordem.run_id,
                "status": status,
                "duracao_s": duracao_s(ordem.inicio_dt, agora_dt),
            },
        )

    # 3) valida alvo (chave e perfil existem no gateway)
    chave = ler_chave_perfil(args.hermes_home, perfil)
    try:
        http_json(
            "GET",
            url_base(args.base_url, perfil, "v1/models"),
            chave=chave,
            timeout=args.timeout,
        )
    except Erro as exc:
        raise Erro(f"perfil {perfil} {exc}") from None

    # 4) simular: nada de POST nem registro
    if args.simular:
        print(f"simular: despacharia order={order_id} perfil={perfil}")
        return 0

    # 4b) sessao persistente por perfil (titulo Gestor): uma sessao viva por gestor
    sessao_id = resolver_sessao_persistente(args.base_url, perfil, chave, args.timeout)

    # 5) POST /p/<perfil>/v1/runs
    sha = sha256_texto(texto)
    inicio_dt = agora()
    inicio = iso(inicio_dt)
    try:
        resp = http_json(
            "POST",
            url_base(args.base_url, perfil, "v1/runs"),
            chave=chave,
            corpo={"input": texto, "session_id": sessao_id},
            cabecalhos={"Idempotency-Key": order_id},
            timeout=args.timeout,
        )
    except Erro as exc:
        raise Erro(f"perfil {perfil} {exc}") from None
    if resp.status not in (200, 201, 202):
        raise Erro(f"perfil {perfil} HTTP {resp.status} no POST /v1/runs")
    dados = resp.dados if isinstance(resp.dados, dict) else {}
    run_id = dados.get("run_id") or dados.get("id")
    if not run_id:
        raise Erro(f"perfil {perfil} sem run_id na resposta do POST /v1/runs")
    run_id = str(run_id)
    status = str(dados.get("status") or "")
    session_id = str(dados.get("session_id") or sessao_id)

    # 6) GET do run para session_id/status
    try:
        dados_run = get_run(args.base_url, perfil, chave, run_id, args.timeout)
        status = str(dados_run.get("status") or status or "desconhecido")
        session_id = str(dados_run.get("session_id") or session_id)
    except Erro:
        status = status or "desconhecido"

    evento = {
        "evento": "despacho",
        "ts": inicio,
        "order_id": order_id,
        "projeto": projeto,
        "perfil": perfil,
        "run_id": run_id,
        "session_id": session_id,
        "idempotency_key": order_id,
        "input_sha256": sha,
        "inicio": inicio,
    }
    anexar_evento(args.registro, evento)
    if args.json:
        print(json.dumps(evento, ensure_ascii=False))
    else:
        print(
            f"despacho ok order={order_id} perfil={perfil} run_id={run_id} "
            f"session_id={session_id} status={status}"
        )
    return 0


def _ordens_para_mostrar(ordens: dict[str, Ordem], filtro: str | None) -> list[Ordem]:
    lista = list(ordens.values())
    if filtro:
        lista = [o for o in lista if o.order_id == filtro]
    return lista


def cmd_status(args: argparse.Namespace) -> int:
    eventos = carregar_registro(args.registro)
    ordens = derivar_ordens(eventos)
    lista = _ordens_para_mostrar(ordens, args.order)
    agora_dt = agora()
    saida: list[dict[str, Any]] = []
    for ordem in lista:
        if not ordem.abertura:
            continue
        if ordem.aberta:
            status = "desconhecido"
            updated_dt: _dt.datetime | None = None
            try:
                chave = ler_chave_perfil(args.hermes_home, ordem.perfil)
                dados = get_run(args.base_url, ordem.perfil, chave, ordem.run_id, args.timeout)
                status = str(dados.get("status") or "desconhecido")
                updated_dt = parse_tempo(dados.get("updated_at"))
            except Erro:
                status = "desconhecido"
            ref = updated_dt if (updated_dt and updated_dt > ordem.inicio_dt) else ordem.inicio_dt
            inatividade_s = int(max(0.0, (agora_dt - ref).total_seconds()))
            idade_s = int(max(0.0, (agora_dt - ordem.inicio_dt).total_seconds()))
            travada = (status not in TERMINAIS) and (inatividade_s >= float(args.limite_min) * 60.0)
        else:
            fim = ordem.fim or {}
            status = str(fim.get("status") or "desconhecido")
            fim_dt = parse_tempo(fim.get("ts")) or agora_dt
            inatividade_s = int(max(0.0, (agora_dt - fim_dt).total_seconds()))
            idade_s = int(max(0.0, (agora_dt - ordem.inicio_dt).total_seconds()))
            travada = False
        item = {
            "order_id": ordem.order_id,
            "perfil": ordem.perfil,
            "run_id": ordem.run_id,
            "status": status,
            "idade_s": idade_s,
            "inatividade_s": inatividade_s,
            "travada": bool(travada),
        }
        saida.append(item)
    if args.json:
        print(json.dumps(saida, ensure_ascii=False))
    else:
        for item in saida:
            print(
                f"order={item['order_id']} perfil={item['perfil']} run_id={item['run_id']} "
                f"status={item['status']} idade_s={item['idade_s']} inatividade_s={item['inatividade_s']} "
                f"travada={'s' if item['travada'] else 'n'}"
            )
    return 0


def cmd_sincronizar(args: argparse.Namespace) -> int:
    eventos = carregar_registro(args.registro)
    ordens = derivar_ordens(eventos)
    agora_dt = agora()
    saida: list[dict[str, Any]] = []
    for ordem in ordens.values():
        if not ordem.aberta:
            continue
        chave = ler_chave_perfil(args.hermes_home, ordem.perfil)
        try:
            dados = get_run(args.base_url, ordem.perfil, chave, ordem.run_id, args.timeout)
        except Erro as exc:
            raise Erro(f"order {ordem.order_id}: {exc}") from None
        status, idade_s, inatividade_s, travada = avaliar_run(
            dados, ordem.inicio_dt, agora_dt, args.limite_min
        )
        if status in TERMINAIS:
            dur = duracao_s(ordem.inicio_dt, agora_dt)
            ev = {
                "evento": "fim",
                "ts": iso(agora_dt),
                "order_id": ordem.order_id,
                "perfil": ordem.perfil,
                "run_id": ordem.run_id,
                "status": status,
                "duracao_s": dur,
            }
            anexar_evento(args.registro, ev)
            saida.append(
                {
                    "evento": "fim",
                    "order_id": ordem.order_id,
                    "perfil": ordem.perfil,
                    "run_id": ordem.run_id,
                    "status": status,
                    "duracao_s": dur,
                }
            )
            if not args.json:
                print(f"fim order={ordem.order_id} status={status} duracao_s={dur}")
        else:
            saida.append(
                {
                    "evento": "aberta",
                    "order_id": ordem.order_id,
                    "perfil": ordem.perfil,
                    "run_id": ordem.run_id,
                    "status": status,
                    "inatividade_s": inatividade_s,
                    "travada": bool(travada),
                }
            )
            if not args.json:
                print(
                    f"aberta order={ordem.order_id} status={status} inatividade_s={inatividade_s} "
                    f"travada={'s' if travada else 'n'}"
                )
    if args.json:
        print(json.dumps(saida, ensure_ascii=False))
    return 0


def cmd_contingencia(args: argparse.Namespace) -> int:
    order_id = (args.order or "").strip()
    if not order_id:
        raise Erro("--order vazio")
    if not args.arquivo:
        raise Erro("--arquivo obrigatorio")
    texto = ler_texto(args, exigir=True)

    eventos = carregar_registro(args.registro)
    ordens = derivar_ordens(eventos)
    ordem = ordens.get(order_id)
    if ordem is None or not ordem.aberta:
        raise Skip(f"sem-ordem-aberta {order_id}")

    # nunca reenvia o texto ja despachado (ordem original ou contingencia anterior)
    sha = sha256_texto(texto)
    if sha in ordem.hashes_registrados():
        raise Skip(
            "recusa: texto igual ao da ordem ja despachada; contingencia nao reenvia a ordem"
        )

    # teto de 2 contingencias por ordem
    if ordem.contingencias >= 2:
        raise Skip(f"skip: teto-contingencias {order_id} (escale ao MegaMan)")
    numero_contingencia = ordem.contingencias + 1

    perfil = ordem.perfil
    chave = ler_chave_perfil(args.hermes_home, perfil)
    agora_dt = agora()

    # estado vivo do run aberto
    dados_vivo: dict[str, Any] | None = None
    try:
        dados_vivo = get_run(args.base_url, perfil, chave, ordem.run_id, args.timeout)
        status_vivo = str(dados_vivo.get("status") or "desconhecido")
    except Erro:
        status_vivo = "desconhecido"
    status, _idade, inatividade_s, travada = avaliar_run(
        dados_vivo, ordem.inicio_dt, agora_dt, args.limite_min
    )
    if not travada and not args.forcar:
        raise Skip(
            f"skip: ordem-nao-travada {order_id} status={status} inatividade_s={inatividade_s}"
        )

    if args.simular:
        print(
            f"simular: contingencia order={order_id} perfil={perfil} "
            f"run_anterior={ordem.run_id} travada={'s' if travada else 'n'} "
            f"status={status} inatividade_s={inatividade_s}"
        )
        return 0

    # 1) para o run anterior
    try:
        resp_stop = http_json(
            "POST",
            url_base(args.base_url, perfil, f"v1/runs/{ordem.run_id}/stop"),
            chave=chave,
            corpo={},
            timeout=args.timeout,
            aceitar_erro_http=True,
        )
        stop_http = resp_stop.status
    except Erro:
        stop_http = 0

    # 2) sessao nova no mesmo perfil
    try:
        resp_sessao = http_json(
            "POST",
            url_base(args.base_url, perfil, "api/sessions"),
            chave=chave,
            corpo={"title": f"Contingencia {order_id}"},
            timeout=args.timeout,
        )
    except Erro as exc:
        raise Erro(f"perfil {perfil} {exc}") from None
    dados_sessao = resp_sessao.dados if isinstance(resp_sessao.dados, dict) else {}
    sessao_obj = dados_sessao.get("session")
    if isinstance(sessao_obj, dict):
        session_id_novo = sessao_obj.get("id") or sessao_obj.get("session_id")
    else:
        session_id_novo = dados_sessao.get("id") or dados_sessao.get("session_id")
    if not session_id_novo:
        raise Erro(f"perfil {perfil} sem session.id ao criar sessao de contingencia")
    session_id_novo = str(session_id_novo)

    # 3) manda a nota nova no run novo, na sessao nova
    idem_key = f"{order_id}-c{numero_contingencia}"
    inicio_dt = agora()
    inicio = iso(inicio_dt)
    try:
        resp_run = http_json(
            "POST",
            url_base(args.base_url, perfil, "v1/runs"),
            chave=chave,
            corpo={"input": texto, "session_id": session_id_novo},
            cabecalhos={"Idempotency-Key": idem_key},
            timeout=args.timeout,
        )
    except Erro as exc:
        raise Erro(f"perfil {perfil} {exc}") from None
    if resp_run.status not in (200, 201, 202):
        raise Erro(f"perfil {perfil} HTTP {resp_run.status} no POST /v1/runs (contingencia)")
    dados_run = resp_run.dados if isinstance(resp_run.dados, dict) else {}
    run_id_novo = dados_run.get("run_id") or dados_run.get("id")
    if not run_id_novo:
        raise Erro(f"perfil {perfil} sem run_id na resposta do POST /v1/runs (contingencia)")
    run_id_novo = str(run_id_novo)
    status_novo = str(dados_run.get("status") or "")
    session_id_resp = str(dados_run.get("session_id") or session_id_novo)
    try:
        dados_novo = get_run(args.base_url, perfil, chave, run_id_novo, args.timeout)
        status_novo = str(dados_novo.get("status") or status_novo or "desconhecido")
        session_id_resp = str(dados_novo.get("session_id") or session_id_resp)
    except Erro:
        status_novo = status_novo or "desconhecido"

    evento = {
        "evento": "contingencia",
        "ts": inicio,
        "order_id": order_id,
        "projeto": ordem.projeto,
        "perfil": perfil,
        "motivo": args.motivo if args.motivo is not None else "contingencia",
        "run_anterior": ordem.run_id,
        "session_anterior": ordem.session_id,
        "run_id": run_id_novo,
        "session_id": session_id_resp,
        "idempotency_key": idem_key,
        "input_sha256": sha,
        "inicio": inicio,
        "stop_http": stop_http,
    }
    anexar_evento(args.registro, evento)
    if args.json:
        print(json.dumps(evento, ensure_ascii=False))
    else:
        print(
            f"contingencia ok order={order_id} run_anterior={ordem.run_id} "
            f"run_id={run_id_novo} session_id={session_id_resp}"
        )
    return 0


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def adicionar_comuns(parser: argparse.ArgumentParser, suppress: bool = True) -> None:
    d = argparse.SUPPRESS if suppress else None
    parser.add_argument("--base-url", dest="base_url", default=d)
    parser.add_argument("--registro", dest="registro", default=d)
    parser.add_argument("--hermes-home", dest="hermes_home", default=d)
    parser.add_argument("--limite-min", dest="limite_min", type=float, default=d)
    parser.add_argument("--timeout", dest="timeout", type=float, default=d)


def montar_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ponte_api_perfil.py",
        description="Ponte API por perfil do Hermes (Fase B3). Nunca imprime chave.",
    )
    adicionar_comuns(parser)
    sub = parser.add_subparsers(dest="comando", required=True)

    p_desp = sub.add_parser("despachar", help="despacha uma ordem num perfil")
    adicionar_comuns(p_desp)
    p_desp.add_argument("--order", required=True)
    p_desp.add_argument("--perfil", required=True)
    p_desp.add_argument("--projeto", required=True)
    p_desp.add_argument("--mensagem")
    p_desp.add_argument("--arquivo")
    p_desp.add_argument("--simular", action="store_true")
    p_desp.add_argument("--json", action="store_true")
    p_desp.set_defaults(func=cmd_despachar)

    p_status = sub.add_parser("status", help="mostra estado das ordens (somente leitura)")
    adicionar_comuns(p_status)
    p_status.add_argument("--order")
    p_status.add_argument("--json", action="store_true")
    p_status.set_defaults(func=cmd_status)

    p_sinc = sub.add_parser("sincronizar", help="fecha ordens terminais no registro")
    adicionar_comuns(p_sinc)
    p_sinc.add_argument("--json", action="store_true")
    p_sinc.set_defaults(func=cmd_sincronizar)

    p_cont = sub.add_parser("contingencia", help="retoma ordem travada sem reenviar a ordem")
    adicionar_comuns(p_cont)
    p_cont.add_argument("--order", required=True)
    p_cont.add_argument("--arquivo", required=True)
    p_cont.add_argument("--motivo")
    p_cont.add_argument("--forcar", action="store_true")
    p_cont.add_argument("--simular", action="store_true")
    p_cont.add_argument("--json", action="store_true")
    p_cont.set_defaults(func=cmd_contingencia)

    return parser


def main(argv: list[str] | None = None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass
    parser = montar_parser()
    args = parser.parse_args(argv)

    # defaults aplicados depois do parse (permite opcao antes ou depois do subcomando)
    if not hasattr(args, "base_url"):
        args.base_url = "http://127.0.0.1:8642"
    if not hasattr(args, "registro"):
        args.registro = caminho_padrao_registro()
    if not hasattr(args, "hermes_home"):
        args.hermes_home = caminho_padrao_hermes_home()
    if not hasattr(args, "limite_min"):
        args.limite_min = LIMITE_MIN_PADRAO
    if not hasattr(args, "timeout"):
        args.timeout = TIMEOUT_PADRAO
    if not hasattr(args, "json"):
        args.json = False
    if not hasattr(args, "simular"):
        args.simular = False
    if not hasattr(args, "forcar"):
        args.forcar = False

    try:
        return int(args.func(args) or 0)
    except Skip as exc:
        print(str(exc))
        return 2
    except Erro as exc:
        print(f"erro: {exc}")
        return 1
    except KeyboardInterrupt:
        print("erro: interrompido")
        return 1


if __name__ == "__main__":
    sys.exit(main())
