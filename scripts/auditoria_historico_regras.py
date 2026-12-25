#!/usr/bin/env python3
"""Auditoria do historico de regras do Industries Flow (IF-20261225-003).

Somente leitura. Calcula da fonte:
  1. ordens: plano previo comprovavel (brief antes do 1o commit da propria ordem)
  2. sessoes_hermes: sessoes por perfil, antes/depois do corte de 2026-12-24 09:34 BRT
  3. sessoes_opencode: sessoes por bucket de diretorio, antes/depois do corte
  4. duplicadas_006: as 9 sessoes de IF-20261224-006 no perfil macrohard-p16
  5. nao_medido: limites declarados da fonte

Uso:
  python scripts/auditoria_historico_regras.py          # tabelas markdown
  python scripts/auditoria_historico_regras.py --json   # JSON com as secoes
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sqlite3
import sys
import unicodedata
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

BASE = Path(r"C:\MarlonScripts")
FISCAL_DIR = BASE / "2.3 - Fiscal"
FISCAL_SCRIPTS = FISCAL_DIR / "scripts"
FISCAL_LOG = FISCAL_DIR / "log" / "industries-flow.jsonl"
HERMES_HOME = Path(os.environ.get("LOCALAPPDATA") or (Path.home() / "AppData" / "Local")) / "hermes"
OPENCODE_DB = Path.home() / ".local" / "share" / "opencode" / "opencode.db"

# Parametros do brief (nao sao resultados medidos).
TZ = timezone(timedelta(hours=-3))  # America/Sao_Paulo (sem DST desde 2019)
CORTE = datetime(2026, 12, 24, 9, 34, 0, tzinfo=TZ)
PERIODO_INICIO = datetime(2026, 12, 21, 0, 0, 0, tzinfo=TZ)
PERIODO_FIM = datetime(2026, 12, 25, 8, 49, 0, tzinfo=TZ)
ORDEM_AUDITORIA = "IF-20261225-003"

BUCKETS_OPENCODE = [
    "2-Gestor",
    "2.3-Fiscal",
    "2.1-IndustriesFlow",
    "MacroHard-Todo(P-16)",
    "Site-TechFinder(P-04)",
    "Plus-Plus-3D(P-17)",
    "Curriculos(P-18)",
    "scratch/temp",
    "outros",
]

FMT_GIT = "%H%x1f%aI%x1f%B%x1e"
_GIT_CACHE: dict[tuple[str, str], list[dict]] = {}


def _preparar_fiscal_lib():
    if FISCAL_SCRIPTS.is_dir() and str(FISCAL_SCRIPTS) not in sys.path:
        sys.path.insert(0, str(FISCAL_SCRIPTS))
    git_conhecido = Path(r"C:\Program Files\Git\cmd\git.exe")
    if git_conhecido.is_file():
        os.environ.setdefault("FISCAL_GIT", str(git_conhecido))
    import fiscal_lib as fl  # noqa: PLC0415

    return fl


fl = _preparar_fiscal_lib()


def utc_str(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def local_str(dt: datetime) -> str:
    return dt.astimezone(TZ).isoformat(timespec="seconds")


def local_de_epoch(epoch: float) -> str:
    return local_str(datetime.fromtimestamp(float(epoch), tz=TZ))


def normalizar_texto_caminho(valor: str | None) -> str:
    s = unicodedata.normalize("NFKD", valor or "")
    s = s.encode("ascii", "ignore").decode("ascii")
    return s.lower().replace("\\", "/").rstrip("/")


def conectar_ro(path: Path) -> sqlite3.Connection:
    con = sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    return con


# ---------------------------------------------------------------------------
# 1. Ordens: plano previo
# ---------------------------------------------------------------------------

def commits_intervalo(repo: str, base: str) -> list[dict]:
    chave = (os.path.normcase(str(Path(repo))), str(base))
    if chave in _GIT_CACHE:
        return _GIT_CACHE[chave]
    cp = fl.run_git(repo, ["log", "--reverse", f"--format={FMT_GIT}", f"{base}..HEAD"], check=False)
    commits: list[dict] = []
    if cp.returncode == 0:
        for chunk in cp.stdout.split("\x1e"):
            chunk = chunk.lstrip("\r\n")
            if not chunk.strip():
                continue
            partes = chunk.split("\x1f", 2)
            if len(partes) < 3:
                continue
            sha, data_iso, msg = partes
            sha = sha.strip()
            if not re.fullmatch(r"[0-9a-fA-F]{40}", sha):
                continue
            try:
                dtc = fl.parse_iso(data_iso.strip())
            except Exception:  # noqa: BLE001
                continue
            commits.append(
                {
                    "sha": sha,
                    "dt": dtc,
                    "data": data_iso.strip(),
                    "mensagem": msg.rstrip("\r\n"),
                }
            )
    _GIT_CACHE[chave] = commits
    return commits


def coletar_ordens(eventos: list[dict]) -> dict:
    ordens_ev = [e for e in eventos if e.get("tipo") == "ordem"]
    audit_seq = None
    for e in ordens_ev:
        if e.get("order_id") == ORDEM_AUDITORIA:
            audit_seq = e.get("seq")
            break
    if audit_seq is not None:
        ordens_ev = [
            e for e in ordens_ev
            if isinstance(e.get("seq"), int) and e["seq"] < audit_seq
        ]
    else:
        ordens_ev = [e for e in ordens_ev if e.get("order_id") != ORDEM_AUDITORIA]

    despachos: dict[str, list[dict]] = {}
    briefs: dict[str, list[dict]] = {}
    for e in eventos:
        if e.get("tipo") == "despacho" and e.get("order_id"):
            despachos.setdefault(str(e["order_id"]), []).append(e)
        elif e.get("tipo") == "brief" and e.get("order_id"):
            briefs.setdefault(str(e["order_id"]), []).append(e)

    linhas: list[dict] = []
    for ev in ordens_ev:
        oid = str(ev.get("order_id") or "")
        try:
            ordem_dt = fl.parse_iso(str(ev.get("ts")))
        except Exception:  # noqa: BLE001
            ordem_dt = None
        fase = "antes" if (ordem_dt is not None and ordem_dt < CORTE) else "depois"

        # brief: menor ts legivel (mesma regra do fiscal.py)
        brief = None
        brief_dt = None
        for b in briefs.get(oid, []):
            try:
                dtb = fl.parse_iso(str(b.get("ts")))
            except Exception:  # noqa: BLE001
                continue
            if brief_dt is None or dtb < brief_dt:
                brief_dt = dtb
                brief = b
        if brief is None and briefs.get(oid):
            brief = briefs[oid][0]

        brief_arquivo_existe = False
        brief_com_order_id = False
        brief_caminho = None
        if brief is not None:
            brief_caminho = brief.get("caminho")
            if brief_caminho:
                p_brief = Path(str(brief_caminho))
                if p_brief.is_file():
                    brief_arquivo_existe = True
                    try:
                        texto = p_brief.read_text(encoding="utf-8", errors="replace")
                        brief_com_order_id = f"Ordem: {oid}" in texto
                    except OSError:
                        brief_com_order_id = False

        # commits da propria ordem: trailer "Ordem: <order_id>" nos repos do despacho
        commits_ordem: list[tuple[str, dict]] = []
        vistos: set[tuple[str, str]] = set()
        for desp in despachos.get(oid, []):
            for entry in desp.get("repos") or []:
                if not isinstance(entry, dict):
                    continue
                caminho = entry.get("caminho")
                base = entry.get("base")
                if not caminho or not base:
                    continue
                try:
                    cs = commits_intervalo(str(caminho), str(base))
                except Exception:  # noqa: BLE001
                    continue
                for c in cs:
                    if oid not in fl.trailers_ordem(c["mensagem"]):
                        continue
                    chave = (os.path.normcase(str(Path(str(caminho)))), c["sha"])
                    if chave in vistos:
                        continue
                    vistos.add(chave)
                    commits_ordem.append((str(caminho), c))
        commits_ordem.sort(key=lambda x: (x[1]["dt"], x[1]["sha"]))
        primeiro = commits_ordem[0] if commits_ordem else None

        if brief is None:
            motivo = "sem_brief"
        elif not brief_arquivo_existe or not brief_com_order_id:
            motivo = "brief_sem_order_id"
        elif primeiro is None:
            motivo = "sem_commit"
        elif brief_dt is not None and brief_dt > primeiro[1]["dt"]:
            motivo = "brief_depois_do_primeiro_commit"
        else:
            motivo = "ok"
        plano_previo = "sim" if motivo == "ok" else "nao"

        partes_fonte = []
        if brief is not None:
            partes_fonte.append(f"brief: {brief_caminho} (seq {brief.get('seq')})")
        else:
            partes_fonte.append("brief: nenhum")
        if primeiro is not None:
            partes_fonte.append(f"commit: {primeiro[0]}@{primeiro[1]['sha']}")
        else:
            partes_fonte.append("commit: nenhum com trailer Ordem")

        linhas.append(
            {
                "order_id": oid,
                "projeto": ev.get("projeto"),
                "ordem_ts": utc_str(ordem_dt) if ordem_dt is not None else None,
                "fase": fase,
                "brief_ts": utc_str(brief_dt) if brief_dt is not None else None,
                "brief_arquivo_existe": brief_arquivo_existe,
                "brief_com_order_id": brief_com_order_id,
                "primeiro_commit_ts": utc_str(primeiro[1]["dt"]) if primeiro is not None else None,
                "primeiro_commit_sha": primeiro[1]["sha"] if primeiro is not None else None,
                "fonte": "; ".join(partes_fonte),
                "plano_previo": plano_previo,
                "motivo": motivo,
            }
        )

    por_fase = {}
    for fase in ("antes", "depois"):
        rows = [r for r in linhas if r["fase"] == fase]
        por_fase[fase] = {
            "total": len(rows),
            "sim": sum(1 for r in rows if r["plano_previo"] == "sim"),
            "nao": sum(1 for r in rows if r["plano_previo"] == "nao"),
        }
    contagem = Counter(r["motivo"] for r in linhas)
    ordem_motivos = [
        "ok",
        "brief_depois_do_primeiro_commit",
        "brief_sem_order_id",
        "sem_brief",
        "sem_commit",
    ]
    por_classificacao = {m: contagem[m] for m in ordem_motivos if contagem.get(m)}
    for m, n in sorted(contagem.items()):
        if m not in por_classificacao:
            por_classificacao[m] = n

    return {
        "linhas": linhas,
        "totais": {
            "total": len(linhas),
            "plano_previo_sim": sum(1 for r in linhas if r["plano_previo"] == "sim"),
            "plano_previo_nao": sum(1 for r in linhas if r["plano_previo"] == "nao"),
            "por_fase": por_fase,
            "por_classificacao": por_classificacao,
        },
        "nao": [
            {"order_id": r["order_id"], "motivo": r["motivo"]}
            for r in linhas
            if r["plano_previo"] == "nao"
        ],
    }


# ---------------------------------------------------------------------------
# 2. Sessoes Hermes
# ---------------------------------------------------------------------------

def listar_dbs_hermes() -> list[tuple[str, Path]]:
    dbs: list[tuple[str, Path]] = []
    root = HERMES_HOME / "state.db"
    if root.is_file():
        dbs.append(("default", root))
    prof_dir = HERMES_HOME / "profiles"
    if prof_dir.is_dir():
        for d in sorted(prof_dir.iterdir(), key=lambda p: p.name.lower()):
            db = d / "state.db"
            if db.is_file():
                dbs.append((d.name, db))
    return dbs


def primeira_mensagem_usuario(con: sqlite3.Connection, session_id: str) -> str | None:
    row = con.execute(
        "select content from messages where session_id = ? and role = 'user' "
        "order by timestamp asc, id asc limit 1",
        (session_id,),
    ).fetchone()
    if row is None:
        return None
    conteudo = row["content"]
    return conteudo if isinstance(conteudo, str) else ("" if conteudo is None else str(conteudo))


def primeiro_order_id(texto: str | None) -> str | None:
    if not texto:
        return None
    m = re.search(r"IF-\d{8}-\d{3}", texto)
    return m.group(0) if m else None


def agregar_hermes(rows: list[sqlite3.Row]) -> dict:
    return {
        "sessoes": len(rows),
        "mensagens": sum(int(r["message_count"] or 0) for r in rows),
        "input": sum(int(r["input_tokens"] or 0) for r in rows),
        "output": sum(int(r["output_tokens"] or 0) for r in rows),
        "cache_read": sum(int(r["cache_read_tokens"] or 0) for r in rows),
    }


def coletar_sessoes_hermes() -> dict:
    ini_ts = PERIODO_INICIO.timestamp()
    fim_ts = PERIODO_FIM.timestamp()
    corte_ts = CORTE.timestamp()
    por_perfil: dict[str, dict] = {}
    pos_corte: list[dict] = []
    totais_antes = {"sessoes": 0, "mensagens": 0, "input": 0, "output": 0, "cache_read": 0}
    totais_depois = {"sessoes": 0, "mensagens": 0, "input": 0, "output": 0, "cache_read": 0}

    for perfil, db in listar_dbs_hermes():
        con = conectar_ro(db)
        try:
            rows = con.execute(
                "select id, source, title, started_at, ended_at, end_reason, "
                "message_count, input_tokens, output_tokens, cache_read_tokens "
                "from sessions where started_at >= ? and started_at <= ? "
                "order by started_at asc",
                (ini_ts, fim_ts),
            ).fetchall()
            if not rows:
                continue
            antes = [r for r in rows if float(r["started_at"]) < corte_ts]
            depois = [r for r in rows if float(r["started_at"]) >= corte_ts]
            agg_antes = agregar_hermes(antes)
            agg_depois = agregar_hermes(depois)
            por_perfil[perfil] = {"antes": agg_antes, "depois": agg_depois}
            for k in totais_antes:
                totais_antes[k] += agg_antes[k]
                totais_depois[k] += agg_depois[k]
            for r in depois:
                primeira = primeira_mensagem_usuario(con, str(r["id"]))
                pos_corte.append(
                    {
                        "perfil": perfil,
                        "id": str(r["id"]),
                        "inicio_local": local_de_epoch(r["started_at"]),
                        "source": r["source"],
                        "titulo": r["title"],
                        "order_id": primeiro_order_id(primeira),
                        "mensagens": int(r["message_count"] or 0),
                        "input": int(r["input_tokens"] or 0),
                        "output": int(r["output_tokens"] or 0),
                        "cache_read": int(r["cache_read_tokens"] or 0),
                        "total_tokens": int(r["input_tokens"] or 0)
                        + int(r["output_tokens"] or 0)
                        + int(r["cache_read_tokens"] or 0),
                    }
                )
        finally:
            con.close()

    pos_corte.sort(key=lambda s: (s["inicio_local"], s["perfil"], s["id"]))
    por_source = Counter(s["source"] for s in pos_corte)
    oneshot = [s for s in pos_corte if s["source"] == "oneshot"]
    oneshot_por_perfil = Counter(s["perfil"] for s in oneshot)
    oneshot_por_order = Counter(s["order_id"] for s in oneshot if s["order_id"])
    resumo_pos = {
        "por_source": dict(sorted(por_source.items())),
        "oneshot_total": len(oneshot),
        "oneshot_por_perfil": dict(sorted(oneshot_por_perfil.items())),
        "oneshot_ordens_distintas": len(oneshot_por_order),
        "oneshot_por_order_id": dict(sorted(oneshot_por_order.items())),
    }
    return {
        "periodo": {
            "inicio_local": local_str(PERIODO_INICIO),
            "fim_local": local_str(PERIODO_FIM),
        },
        "corte_local": local_str(CORTE),
        "por_perfil": por_perfil,
        "totais": {"antes": totais_antes, "depois": totais_depois},
        "pos_corte": pos_corte,
        "resumo_pos_corte": resumo_pos,
    }


# ---------------------------------------------------------------------------
# 3. Sessoes OpenCode
# ---------------------------------------------------------------------------

def bucket_opencode(directory: str | None) -> str:
    n = normalizar_texto_caminho(directory)
    if n == "c:/marlonscripts/2-gestor" or n.startswith("c:/marlonscripts/2-gestor/"):
        return "2-Gestor"
    if n == "c:/marlonscripts/2.3 - fiscal" or n.startswith("c:/marlonscripts/2.3 - fiscal/"):
        return "2.3-Fiscal"
    if n == "c:/marlonscripts/2.1 - industries flow" or n.startswith("c:/marlonscripts/2.1 - industries flow/"):
        return "2.1-IndustriesFlow"
    if n == "c:/marlonscripts/macrohard-todo" or n.startswith("c:/marlonscripts/macrohard-todo/"):
        return "MacroHard-Todo(P-16)"
    if n == "c:/marlonscripts/site techfinder servicos" or n.startswith("c:/marlonscripts/site techfinder servicos/"):
        return "Site-TechFinder(P-04)"
    if n == "c:/marlonscripts/plus-plus-3d" or n.startswith("c:/marlonscripts/plus-plus-3d/"):
        return "Plus-Plus-3D(P-17)"
    if "curriculos" in n:
        return "Curriculos(P-18)"
    if "scratch" in n or "/temp/" in n or n.startswith("c:/temp/") or "appdata/local/temp" in n:
        return "scratch/temp"
    return "outros"


def _agg_oc_vazio() -> dict:
    return {"sessoes": 0, "input": 0, "output": 0, "reasoning": 0, "cache_read": 0}


def coletar_sessoes_opencode() -> dict:
    ini_ms = int(PERIODO_INICIO.timestamp() * 1000)
    fim_ms = int(PERIODO_FIM.timestamp() * 1000)
    corte_ms = int(CORTE.timestamp() * 1000)
    por_bucket = {
        b: {"antes": _agg_oc_vazio(), "depois": _agg_oc_vazio()}
        for b in BUCKETS_OPENCODE
    }
    con = conectar_ro(OPENCODE_DB)
    try:
        rows = con.execute(
            "select id, directory, title, tokens_input, tokens_output, "
            "tokens_reasoning, tokens_cache_read, time_created "
            "from session_v2 where time_created >= ? and time_created <= ? "
            "order by time_created asc",
            (ini_ms, fim_ms),
        ).fetchall()
    finally:
        con.close()
    for r in rows:
        bucket = bucket_opencode(r["directory"])
        fase = "antes" if int(r["time_created"]) < corte_ms else "depois"
        a = por_bucket[bucket][fase]
        a["sessoes"] += 1
        a["input"] += int(r["tokens_input"] or 0)
        a["output"] += int(r["tokens_output"] or 0)
        a["reasoning"] += int(r["tokens_reasoning"] or 0)
        a["cache_read"] += int(r["tokens_cache_read"] or 0)
    totais = {"antes": _agg_oc_vazio(), "depois": _agg_oc_vazio()}
    for b in BUCKETS_OPENCODE:
        for fase in ("antes", "depois"):
            for k in totais[fase]:
                totais[fase][k] += por_bucket[b][fase][k]
    return {
        "periodo": {
            "inicio_local": local_str(PERIODO_INICIO),
            "fim_local": local_str(PERIODO_FIM),
        },
        "corte_local": local_str(CORTE),
        "por_bucket": por_bucket,
        "totais": totais,
    }


# ---------------------------------------------------------------------------
# 4. Duplicadas IF-20261224-006
# ---------------------------------------------------------------------------

def _totais_duplicadas(lista: list[dict]) -> dict:
    return {
        "sessoes": len(lista),
        "msgs": sum(int(s["msgs"]) for s in lista),
        "input": sum(int(s["input"]) for s in lista),
        "output": sum(int(s["output"]) for s in lista),
        "cache_read": sum(int(s["cache_read"]) for s in lista),
        "total_tokens": sum(int(s["input"]) + int(s["output"]) + int(s["cache_read"]) for s in lista),
    }


def coletar_duplicadas_006() -> dict:
    db = HERMES_HOME / "profiles" / "macrohard-p16" / "state.db"
    lo = datetime(2026, 12, 24, 3, 55, 0, tzinfo=TZ)
    hi = datetime(2026, 12, 24, 6, 15, 0, tzinfo=TZ)
    tardia_utc = datetime(2026, 12, 24, 8, 0, 0, tzinfo=timezone.utc)
    con = conectar_ro(db)
    try:
        rows = con.execute(
            "select id, source, title, started_at, ended_at, end_reason, "
            "message_count, input_tokens, output_tokens, cache_read_tokens "
            "from sessions where started_at >= ? and started_at <= ? "
            "order by started_at asc",
            (lo.timestamp(), hi.timestamp()),
        ).fetchall()
        sessoes: list[dict] = []
        for r in rows:
            primeira = primeira_mensagem_usuario(con, str(r["id"]))
            if "IF-20261224-006" not in (primeira or ""):
                continue
            sessoes.append(
                {
                    "id": str(r["id"]),
                    "inicio_local": local_de_epoch(r["started_at"]),
                    "fim_local": local_de_epoch(r["ended_at"]) if r["ended_at"] is not None else None,
                    "msgs": int(r["message_count"] or 0),
                    "input": int(r["input_tokens"] or 0),
                    "output": int(r["output_tokens"] or 0),
                    "cache_read": int(r["cache_read_tokens"] or 0),
                    "total_tokens": int(r["input_tokens"] or 0)
                    + int(r["output_tokens"] or 0)
                    + int(r["cache_read_tokens"] or 0),
                    "end_reason": r["end_reason"],
                    "_started_at": float(r["started_at"]),
                }
            )
    finally:
        con.close()

    sessoes.sort(key=lambda s: (s["_started_at"], s["id"]))
    for idx, s in enumerate(sessoes):
        s["tipo"] = "trabalho_real" if idx == 0 else "duplicada"
    duplicadas = [s for s in sessoes if s["tipo"] == "duplicada"]
    tardias = [s for s in sessoes if s["_started_at"] >= tardia_utc.timestamp()]
    for s in sessoes:
        s.pop("_started_at", None)

    # OpenCode no mesmo intervalo em MacroHard-Todo (inclui sessoes com token 0)
    con_oc = conectar_ro(OPENCODE_DB)
    try:
        oc_rows = con_oc.execute(
            "select id, directory, title, tokens_input, tokens_output, "
            "tokens_reasoning, tokens_cache_read, time_created "
            "from session_v2 where time_created >= ? and time_created <= ? "
            "order by time_created asc",
            (int(lo.timestamp() * 1000), int(hi.timestamp() * 1000)),
        ).fetchall()
    finally:
        con_oc.close()
    oc_linhas = []
    for r in oc_rows:
        if bucket_opencode(r["directory"]) != "MacroHard-Todo(P-16)":
            continue
        inp = int(r["tokens_input"] or 0)
        out = int(r["tokens_output"] or 0)
        rea = int(r["tokens_reasoning"] or 0)
        cr = int(r["tokens_cache_read"] or 0)
        oc_linhas.append(
            {
                "id": str(r["id"]),
                "inicio_local": local_de_epoch(int(r["time_created"]) / 1000.0),
                "titulo": r["title"],
                "input": inp,
                "output": out,
                "reasoning": rea,
                "cache_read": cr,
                "total_tokens": inp + out + cr,
            }
        )
    oc_totais = {
        "input": sum(x["input"] for x in oc_linhas),
        "output": sum(x["output"] for x in oc_linhas),
        "reasoning": sum(x["reasoning"] for x in oc_linhas),
        "cache_read": sum(x["cache_read"] for x in oc_linhas),
        "total_tokens": sum(x["total_tokens"] for x in oc_linhas),
    }
    oc_com_tokens = sum(
        1 for x in oc_linhas
        if (x["input"] + x["output"] + x["reasoning"] + x["cache_read"]) > 0
    )
    return {
        "perfil": "macrohard-p16",
        "order_id": "IF-20261224-006",
        "intervalo_local": {
            "inicio": local_str(lo),
            "fim": local_str(hi),
        },
        "sessoes": sessoes,
        "totais_duplicadas": _totais_duplicadas(duplicadas),
        "subtotal_tardias": {
            "criterio": "inicio >= 2026-12-24T08:00:00Z",
            **_totais_duplicadas(tardias),
        },
        "opencode_mesmo_intervalo": {
            "diretorio_bucket": "MacroHard-Todo(P-16)",
            "sessoes": len(oc_linhas),
            "sessoes_com_tokens": oc_com_tokens,
            "sessoes_token_zero": len(oc_linhas) - oc_com_tokens,
            "totais": oc_totais,
            "linhas": oc_linhas,
        },
    }


# ---------------------------------------------------------------------------
# 5. Nao medido
# ---------------------------------------------------------------------------

def resumo_custos_hermes() -> dict:
    ini_ts = PERIODO_INICIO.timestamp()
    fim_ts = PERIODO_FIM.timestamp()
    total = 0
    est_pos = 0
    actual_preench = 0
    status: Counter = Counter()
    for _perfil, db in listar_dbs_hermes():
        con = conectar_ro(db)
        try:
            rows = con.execute(
                "select estimated_cost_usd, actual_cost_usd, cost_status from sessions "
                "where started_at >= ? and started_at <= ?",
                (ini_ts, fim_ts),
            ).fetchall()
        finally:
            con.close()
        for r in rows:
            total += 1
            try:
                if float(r["estimated_cost_usd"] or 0) > 0:
                    est_pos += 1
            except (TypeError, ValueError):
                pass
            if r["actual_cost_usd"] is not None:
                actual_preench += 1
            status[str(r["cost_status"])] += 1
    return {
        "sessoes": total,
        "estimated_cost_usd_positivo": est_pos,
        "actual_cost_usd_preenchido": actual_preench,
        "cost_status": dict(sorted(status.items())),
    }


def montar_nao_medido() -> list[str]:
    custos = resumo_custos_hermes()
    return [
        "Separar tokens de verificacao vs escrita de artefato dentro da mesma sessao: "
        "a fonte registra tokens por sessao, nao por tipo de acao.",
        "Atribuir os commits GESTOR-P16 de 2026-12-24 07:59-08:10Z a uma das sessoes "
        "sobrepostas: a identidade e compartilhada e nao ha vinculo commit->sessao na fonte.",
        "Custo em US$: "
        f"{custos['estimated_cost_usd_positivo']} de {custos['sessoes']} sessoes Hermes do "
        f"periodo tem estimated_cost_usd > 0; actual_cost_usd preenchido em "
        f"{custos['actual_cost_usd_preenchido']}; cost_status={custos['cost_status']}; "
        "sem preco confiavel na fonte.",
    ]


# ---------------------------------------------------------------------------
# Saida
# ---------------------------------------------------------------------------

def coletar_tudo() -> dict:
    eventos = fl.ler_eventos(FISCAL_LOG)
    return {
        "meta": {
            "ordem_auditoria_excluida": ORDEM_AUDITORIA,
            "fontes": {
                "fiscal_log": str(FISCAL_LOG),
                "hermes_home": str(HERMES_HOME),
                "opencode_db": str(OPENCODE_DB),
            },
            "parametros": {
                "corte_local": local_str(CORTE),
                "periodo_inicio_local": local_str(PERIODO_INICIO),
                "periodo_fim_local": local_str(PERIODO_FIM),
            },
        },
        "ordens": coletar_ordens(eventos),
        "sessoes_hermes": coletar_sessoes_hermes(),
        "sessoes_opencode": coletar_sessoes_opencode(),
        "duplicadas_006": coletar_duplicadas_006(),
        "nao_medido": montar_nao_medido(),
    }


def _md_table(headers: list[str], rows: list[list]) -> list[str]:
    def cel(v) -> str:
        if v is None:
            return ""
        if isinstance(v, bool):
            return "sim" if v else "nao"
        return str(v).replace("|", "\\|").replace("\n", " ")

    linhas = [
        "| " + " | ".join(headers) + " |",
        "|" + "|".join("---" for _ in headers) + "|",
    ]
    for row in rows:
        linhas.append("| " + " | ".join(cel(v) for v in row) + " |")
    return linhas


def render_markdown(dados: dict) -> str:
    out: list[str] = []
    meta = dados["meta"]
    out.append("# Auditoria do historico de regras — IF-20261225-003")
    out.append("")
    out.append(f"- Fonte Fiscal: `{meta['fontes']['fiscal_log']}`")
    out.append(f"- Fonte Hermes: `{meta['fontes']['hermes_home']}`")
    out.append(f"- Fonte OpenCode: `{meta['fontes']['opencode_db']}`")
    out.append(f"- Corte: `{meta['parametros']['corte_local']}`")
    out.append(
        f"- Periodo auditado: `{meta['parametros']['periodo_inicio_local']}` -> "
        f"`{meta['parametros']['periodo_fim_local']}`"
    )
    out.append(f"- Ordem da propria auditoria excluida do escopo: `{meta['ordem_auditoria_excluida']}`")
    out.append("")

    # 1. Ordens
    ordens = dados["ordens"]
    t = ordens["totais"]
    out.append("## 1. Ordens: plano previo")
    out.append("")
    out.append(
        f"Totais: **{t['total']}** ordens | antes: {t['por_fase']['antes']['total']} "
        f"(sim {t['por_fase']['antes']['sim']}, nao {t['por_fase']['antes']['nao']}) | "
        f"depois: {t['por_fase']['depois']['total']} "
        f"(sim {t['por_fase']['depois']['sim']}, nao {t['por_fase']['depois']['nao']}) | "
        f"plano_previo: sim {t['plano_previo_sim']} / nao {t['plano_previo_nao']}"
    )
    out.append("")
    out.append("Classificacao: " + ", ".join(f"{k}={v}" for k, v in t["por_classificacao"].items()))
    out.append("")
    out.extend(
        _md_table(
            [
                "order_id", "projeto", "fase", "ordem_ts", "brief_ts",
                "brief_arquivo_existe", "brief_com_order_id", "primeiro_commit_ts",
                "primeiro_commit_sha", "plano_previo", "motivo", "fonte",
            ],
            [
                [
                    r["order_id"], r["projeto"], r["fase"], r["ordem_ts"], r["brief_ts"],
                    r["brief_arquivo_existe"], r["brief_com_order_id"], r["primeiro_commit_ts"],
                    r["primeiro_commit_sha"], r["plano_previo"], r["motivo"], r["fonte"],
                ]
                for r in ordens["linhas"]
            ],
        )
    )
    out.append("")
    out.append("Ordens com `plano_previo=nao`:")
    out.append("")
    if ordens["nao"]:
        for item in ordens["nao"]:
            out.append(f"- `{item['order_id']}` — `{item['motivo']}`")
    else:
        out.append("- nenhuma")
    out.append("")

    # 2. Hermes
    hermes = dados["sessoes_hermes"]
    out.append("## 2. Sessoes Hermes")
    out.append("")
    out.append(
        f"Periodo: `{hermes['periodo']['inicio_local']}` -> `{hermes['periodo']['fim_local']}` | "
        f"corte: `{hermes['corte_local']}`"
    )
    out.append("")
    linhas_h = []
    for perfil in sorted(hermes["por_perfil"]):
        for fase in ("antes", "depois"):
            a = hermes["por_perfil"][perfil][fase]
            linhas_h.append(
                [perfil, fase, a["sessoes"], a["mensagens"], a["input"], a["output"], a["cache_read"]]
            )
    for fase in ("antes", "depois"):
        a = hermes["totais"][fase]
        linhas_h.append(
            ["TOTAL", fase, a["sessoes"], a["mensagens"], a["input"], a["output"], a["cache_read"]]
        )
    out.extend(
        _md_table(
            ["perfil", "fase", "sessoes", "mensagens", "input", "output", "cache_read"],
            linhas_h,
        )
    )
    out.append("")
    rp = hermes["resumo_pos_corte"]
    out.append(
        f"Pos-corte: {hermes['totais']['depois']['sessoes']} sessoes | por source: "
        + ", ".join(f"{k}={v}" for k, v in rp["por_source"].items())
        + f" | oneshot: {rp['oneshot_total']} sessoes para {rp['oneshot_ordens_distintas']} ordens "
        + "(" + ", ".join(f"{k}={v}" for k, v in rp["oneshot_por_order_id"].items()) + ")"
    )
    out.append("")
    out.append("Sessoes pos-corte:")
    out.append("")
    out.extend(
        _md_table(
            [
                "perfil", "inicio_local", "source", "titulo", "order_id",
                "mensagens", "input", "output", "cache_read", "total_tokens",
            ],
            [
                [
                    s["perfil"], s["inicio_local"], s["source"], s["titulo"], s["order_id"],
                    s["mensagens"], s["input"], s["output"], s["cache_read"], s["total_tokens"],
                ]
                for s in hermes["pos_corte"]
            ],
        )
    )
    out.append("")

    # 3. OpenCode
    oc = dados["sessoes_opencode"]
    out.append("## 3. Sessoes OpenCode")
    out.append("")
    out.append(
        f"Periodo: `{oc['periodo']['inicio_local']}` -> `{oc['periodo']['fim_local']}` | "
        f"corte: `{oc['corte_local']}`"
    )
    out.append("")
    linhas_oc = []
    for bucket in BUCKETS_OPENCODE:
        for fase in ("antes", "depois"):
            a = oc["por_bucket"][bucket][fase]
            linhas_oc.append(
                [bucket, fase, a["sessoes"], a["input"], a["output"], a["reasoning"], a["cache_read"]]
            )
    for fase in ("antes", "depois"):
        a = oc["totais"][fase]
        linhas_oc.append(
            ["TOTAL", fase, a["sessoes"], a["input"], a["output"], a["reasoning"], a["cache_read"]]
        )
    out.extend(
        _md_table(
            ["bucket", "fase", "sessoes", "input", "output", "reasoning", "cache_read"],
            linhas_oc,
        )
    )
    out.append("")

    # 4. Duplicadas 006
    dup = dados["duplicadas_006"]
    out.append("## 4. Duplicadas IF-20261224-006 (perfil macrohard-p16)")
    out.append("")
    out.append(
        f"Intervalo: `{dup['intervalo_local']['inicio']}` -> `{dup['intervalo_local']['fim']}` | "
        f"sessoes: {len(dup['sessoes'])}"
    )
    out.append("")
    out.extend(
        _md_table(
            [
                "#", "id", "inicio_local", "fim_local", "msgs", "input", "output",
                "cache_read", "total_tokens", "end_reason", "tipo",
            ],
            [
                [
                    idx + 1, s["id"], s["inicio_local"], s["fim_local"], s["msgs"],
                    s["input"], s["output"], s["cache_read"], s["total_tokens"],
                    s["end_reason"], s["tipo"],
                ]
                for idx, s in enumerate(dup["sessoes"])
            ],
        )
    )
    out.append("")
    td = dup["totais_duplicadas"]
    out.append(
        f"Totais das 8 duplicadas: sessoes={td['sessoes']} msgs={td['msgs']} "
        f"input={td['input']} output={td['output']} cache_read={td['cache_read']} "
        f"total_tokens={td['total_tokens']}"
    )
    out.append("")
    tt = dup["subtotal_tardias"]
    out.append(
        f"Subtotal das 5 tardias ({tt['criterio']}): sessoes={tt['sessoes']} msgs={tt['msgs']} "
        f"input={tt['input']} output={tt['output']} cache_read={tt['cache_read']} "
        f"total_tokens={tt['total_tokens']}"
    )
    out.append("")
    ocm = dup["opencode_mesmo_intervalo"]
    out.append(
        f"OpenCode no mesmo intervalo em MacroHard-Todo: sessoes={ocm['sessoes']} "
        f"(com tokens={ocm['sessoes_com_tokens']}, token zero={ocm['sessoes_token_zero']}) | "
        f"totais: input={ocm['totais']['input']} output={ocm['totais']['output']} "
        f"reasoning={ocm['totais']['reasoning']} cache_read={ocm['totais']['cache_read']} "
        f"total_tokens={ocm['totais']['total_tokens']}"
    )
    out.append("")
    out.extend(
        _md_table(
            ["id", "inicio_local", "titulo", "input", "output", "reasoning", "cache_read", "total_tokens"],
            [
                [
                    x["id"], x["inicio_local"], x["titulo"], x["input"], x["output"],
                    x["reasoning"], x["cache_read"], x["total_tokens"],
                ]
                for x in ocm["linhas"]
            ],
        )
    )
    out.append("")

    # 5. Nao medido
    out.append("## 5. Nao medido")
    out.append("")
    for item in dados["nao_medido"]:
        out.append(f"- {item}")
    out.append("")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001
        pass
    parser = argparse.ArgumentParser(description="Auditoria do historico de regras (IF-20261225-003).")
    parser.add_argument("--json", action="store_true", help="imprime JSON com as secoes")
    args = parser.parse_args(argv)
    dados = coletar_tudo()
    if args.json:
        print(json.dumps(dados, ensure_ascii=False, indent=2))
    else:
        print(render_markdown(dados))
    return 0


if __name__ == "__main__":
    sys.exit(main())
