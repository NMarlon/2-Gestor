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
_GIT_ALL_CACHE: dict[str, list[dict]] = {}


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


def commits_todos(repo: str) -> list[dict]:
    """Todos os commits alcancaveis por qualquer ref (git log --all)."""
    chave = os.path.normcase(str(Path(repo)))
    if chave in _GIT_ALL_CACHE:
        return _GIT_ALL_CACHE[chave]
    commits: list[dict] = []
    try:
        cp = fl.run_git(repo, ["log", "--all", f"--format={FMT_GIT}"], check=False)
    except Exception:  # noqa: BLE001
        cp = None
    if cp is not None and cp.returncode == 0:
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
    _GIT_ALL_CACHE[chave] = commits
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
    vereditos_por_ordem: dict[str, dict[int, dict]] = {}
    for e in eventos:
        if e.get("tipo") == "despacho" and e.get("order_id"):
            despachos.setdefault(str(e["order_id"]), []).append(e)
        elif e.get("tipo") == "brief" and e.get("order_id"):
            briefs.setdefault(str(e["order_id"]), []).append(e)
        elif e.get("tipo") == "veredito":
            seq_v = e.get("seq")
            for chave_v in (e.get("order_id"), e.get("escopo")):
                if chave_v and re.fullmatch(r"IF-\d{8}-\d{3}", str(chave_v)):
                    vereditos_por_ordem.setdefault(str(chave_v), {})[seq_v] = e

    ressalvas_a: list[dict] = []
    ressalvas_b: list[dict] = []
    ressalvas_c: list[dict] = []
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

        # commits com trailer fora do intervalo base..HEAD (git log --all)
        interval_shas: set[tuple[str, str]] = set()
        for desp in despachos.get(oid, []):
            for entry in desp.get("repos") or []:
                if not isinstance(entry, dict):
                    continue
                caminho_r = entry.get("caminho")
                base_r = entry.get("base")
                if not caminho_r or not base_r:
                    continue
                rp = os.path.normcase(str(Path(str(caminho_r))))
                try:
                    cs_int = commits_intervalo(str(caminho_r), str(base_r))
                except Exception:  # noqa: BLE001
                    continue
                for c in cs_int:
                    interval_shas.add((rp, c["sha"]))

        commits_fora: list[tuple[datetime, str, str, str]] = []
        vistos_all: set[tuple[str, str]] = set()
        for desp in despachos.get(oid, []):
            for entry in desp.get("repos") or []:
                if not isinstance(entry, dict):
                    continue
                caminho_r = entry.get("caminho")
                if not caminho_r:
                    continue
                rp = os.path.normcase(str(Path(str(caminho_r))))
                for c in commits_todos(str(caminho_r)):
                    if oid not in fl.trailers_ordem(c["mensagem"]):
                        continue
                    chave_c = (rp, c["sha"])
                    if chave_c in vistos_all:
                        continue
                    vistos_all.add(chave_c)
                    if chave_c in interval_shas:
                        continue
                    assunto_c = (c["mensagem"].splitlines() or [""])[0]
                    commits_fora.append((c["dt"], c["sha"], str(caminho_r), assunto_c))
        commits_fora.sort(key=lambda x: (x[0], x[1], x[2]))
        real_fora = commits_fora[0] if commits_fora else None

        # plano_previo_evento: existe evento brief com ts <= 1o commit (sem exigir literal)
        plano_evento = "nao"
        motivo_evento = "ok"
        evento_antes: tuple[datetime, dict] | None = None
        evento_sem_arquivo = False
        if not briefs.get(oid):
            motivo_evento = "sem_brief"
        elif primeiro is None:
            motivo_evento = "sem_commit"
        else:
            for b in briefs.get(oid, []):
                try:
                    dtb = fl.parse_iso(str(b.get("ts")))
                except Exception:  # noqa: BLE001
                    continue
                if dtb > primeiro[1]["dt"]:
                    continue
                caminho_b = b.get("caminho")
                if caminho_b and Path(str(caminho_b)).is_file():
                    if evento_antes is None or (dtb, b.get("seq") or 0) < (
                        evento_antes[0], evento_antes[1].get("seq") or 0
                    ):
                        evento_antes = (dtb, b)
                else:
                    evento_sem_arquivo = True
            if evento_antes is not None:
                plano_evento = "sim"
                motivo_evento = "ok"
            elif evento_sem_arquivo:
                motivo_evento = "brief_evento_sem_arquivo"
            else:
                motivo_evento = "brief_evento_depois_do_primeiro_commit"

        # ressalva (a): brief antes do commit sem a literal "Ordem: <id>"
        if (
            brief is not None
            and brief_arquivo_existe
            and brief_dt is not None
            and primeiro is not None
            and brief_dt <= primeiro[1]["dt"]
            and not brief_com_order_id
        ):
            verd = None
            verds = vereditos_por_ordem.get(oid, {})
            if verds:
                verd = verds[max(verds, key=lambda s: int(s) if isinstance(s, int) else 0)]
            ressalvas_a.append(
                {
                    "order_id": oid,
                    "brief_seq": brief.get("seq"),
                    "brief_ts": utc_str(brief_dt),
                    "brief_caminho": brief_caminho,
                    "primeiro_commit_sha_curto": primeiro[1]["sha"][:7],
                    "primeiro_commit_ts": utc_str(primeiro[1]["dt"]),
                    "veredito_seq": verd.get("seq") if verd else None,
                    "veredito_gravidade": verd.get("gravidade") if verd else None,
                    "veredito_ts": verd.get("ts") if verd else None,
                    "fonte": (
                        f"fiscal seq {brief.get('seq')} (brief); "
                        f"veredito seq {verd.get('seq') if verd else 'nenhum'} (gravidade "
                        f"{verd.get('gravidade') if verd else 'n/a'}); brief {brief_caminho}"
                    ),
                }
            )

        # ressalva (b): 1o commit real fora do intervalo anterior ao brief_ts
        if real_fora is not None and brief_dt is not None and real_fora[0] < brief_dt:
            outros = [
                c[1][:7]
                for c in commits_fora[1:]
                if c[0] < brief_dt
            ]
            ressalvas_b.append(
                {
                    "order_id": oid,
                    "sha_curto": real_fora[1][:7],
                    "ts_utc": utc_str(real_fora[0]),
                    "repo": real_fora[2],
                    "assunto": real_fora[3],
                    "outros_antes_do_brief_sha_curtos": outros,
                    "fonte": (
                        f"git log --all --format em {real_fora[2]}; brief_ts "
                        f"{utc_str(brief_dt)}"
                    ),
                }
            )

        # ressalva (c): despacho tardio (1o commit real < 1o commit do intervalo)
        if real_fora is not None and primeiro is not None and real_fora[0] < primeiro[1]["dt"]:
            ressalvas_c.append(
                {
                    "order_id": oid,
                    "sha_real_curto": real_fora[1][:7],
                    "ts_real_utc": utc_str(real_fora[0]),
                    "repo_real": real_fora[2],
                    "sha_intervalo_curto": primeiro[1]["sha"][:7],
                    "ts_intervalo_utc": utc_str(primeiro[1]["dt"]),
                    "repo_intervalo": primeiro[0],
                    "fonte": (
                        f"git log --all em {real_fora[2]}; 1o commit do intervalo "
                        f"{primeiro[0]}@{primeiro[1]['sha'][:7]}"
                    ),
                }
            )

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
                "plano_previo_evento": plano_evento,
                "motivo_evento": motivo_evento,
                "brief_evento_seq": evento_antes[1].get("seq") if evento_antes else None,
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
    por_fase_evento = {}
    for fase in ("antes", "depois"):
        rows = [r for r in linhas if r["fase"] == fase]
        por_fase_evento[fase] = {
            "total": len(rows),
            "sim": sum(1 for r in rows if r["plano_previo_evento"] == "sim"),
            "nao": sum(1 for r in rows if r["plano_previo_evento"] == "nao"),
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
            "plano_previo_evento_sim": sum(
                1 for r in linhas if r["plano_previo_evento"] == "sim"
            ),
            "plano_previo_evento_nao": sum(
                1 for r in linhas if r["plano_previo_evento"] == "nao"
            ),
            "por_fase": por_fase,
            "por_fase_evento": por_fase_evento,
            "por_classificacao": por_classificacao,
        },
        "nao": [
            {"order_id": r["order_id"], "motivo": r["motivo"]}
            for r in linhas
            if r["plano_previo"] == "nao"
        ],
        "nao_evento": [
            {"order_id": r["order_id"], "motivo_evento": r["motivo_evento"]}
            for r in linhas
            if r["plano_previo_evento"] == "nao"
        ],
        "ressalvas": {
            "criterios": {
                "brief_anterior_sem_literal": (
                    "ordem com evento brief de menor ts <= 1o commit do intervalo base..HEAD, "
                    "arquivo do brief existente e sem a linha literal 'Ordem: <order_id>' no arquivo"
                ),
                "commits_antes_do_brief_fora_do_intervalo": (
                    "1o commit real da ordem (menor ts UTC entre todos os repos do despacho, "
                    "trailer 'Ordem: <order_id>', fora do intervalo base..HEAD) anterior ao brief_ts; "
                    "fonte: git log --all --format e fiscal_lib.trailers_ordem"
                ),
                "despacho_tardio": (
                    "1o commit real da ordem (qualquer repo do despacho, trailer 'Ordem: <order_id>') "
                    "anterior ao 1o commit do intervalo base..HEAD"
                ),
            },
            "brief_anterior_sem_literal": sorted(
                ressalvas_a, key=lambda x: str(x["order_id"])
            ),
            "commits_antes_do_brief_fora_do_intervalo": sorted(
                ressalvas_b, key=lambda x: str(x["order_id"])
            ),
            "despacho_tardio": sorted(
                ressalvas_c, key=lambda x: str(x["order_id"])
            ),
        },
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
        "O criterio estrito de `plano_previo` (exigir a linha literal `Ordem: <order_id>` "
        "no arquivo do brief) e da Fase B4 (2026-12-24T04:00:00Z) e anacronico para ordens "
        "anteriores a esse corte; por isso `plano_previo_evento` mede so a existencia de evento "
        "`brief` com arquivo antes do 1o commit do intervalo base..HEAD.",
        "Commits de base/setup (base do repositorio, pasta vazia, commit do proprio brief) com "
        "trailer da ordem nao sao execucao do escopo da ordem; ficam fora do intervalo base..HEAD "
        "do despacho e aparecem em `ressalvas`, nao como execucao da ordem.",
    ]


# ---------------------------------------------------------------------------
# Saida
# ---------------------------------------------------------------------------

def coletar_tudo() -> dict:
    eventos = fl.ler_eventos(FISCAL_LOG)
    ordens = coletar_ordens(eventos)
    ressalvas = ordens.pop("ressalvas")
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
        "ordens": ordens,
        "sessoes_hermes": coletar_sessoes_hermes(),
        "sessoes_opencode": coletar_sessoes_opencode(),
        "duplicadas_006": coletar_duplicadas_006(),
        "ressalvas": ressalvas,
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
        f"plano_previo: sim {t['plano_previo_sim']} / nao {t['plano_previo_nao']} | "
        f"plano_previo_evento: sim {t['plano_previo_evento_sim']} / "
        f"nao {t['plano_previo_evento_nao']} "
        f"(antes: sim {t['por_fase_evento']['antes']['sim']}, "
        f"nao {t['por_fase_evento']['antes']['nao']}; "
        f"depois: sim {t['por_fase_evento']['depois']['sim']}, "
        f"nao {t['por_fase_evento']['depois']['nao']})"
    )
    out.append("")
    out.append("Classificacao: " + ", ".join(f"{k}={v}" for k, v in t["por_classificacao"].items()))
    out.append("")
    out.extend(
        _md_table(
            [
                "order_id", "projeto", "fase", "ordem_ts", "brief_ts",
                "brief_arquivo_existe", "brief_com_order_id", "primeiro_commit_ts",
                "primeiro_commit_sha", "plano_previo", "motivo",
                "plano_previo_evento", "motivo_evento", "fonte",
            ],
            [
                [
                    r["order_id"], r["projeto"], r["fase"], r["ordem_ts"], r["brief_ts"],
                    r["brief_arquivo_existe"], r["brief_com_order_id"], r["primeiro_commit_ts"],
                    r["primeiro_commit_sha"], r["plano_previo"], r["motivo"],
                    r["plano_previo_evento"], r["motivo_evento"], r["fonte"],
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
    out.append("Ordens com `plano_previo_evento=nao`:")
    out.append("")
    if ordens["nao_evento"]:
        for item in ordens["nao_evento"]:
            out.append(f"- `{item['order_id']}` — `{item['motivo_evento']}`")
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

    # 5. Ressalvas e criterios
    res = dados["ressalvas"]
    out.append("## 5. Ressalvas e criterios")
    out.append("")
    out.append("Criterios calculados da fonte:")
    out.append("")
    out.append(f"- (a) `brief_anterior_sem_literal`: {res['criterios']['brief_anterior_sem_literal']}")
    out.append(
        "- (b) `commits_antes_do_brief_fora_do_intervalo`: "
        f"{res['criterios']['commits_antes_do_brief_fora_do_intervalo']}"
    )
    out.append(f"- (c) `despacho_tardio`: {res['criterios']['despacho_tardio']}")
    out.append("")

    out.append(
        f"### (a) Brief anterior ao 1o commit sem a literal `Ordem: <id>` "
        f"({len(res['brief_anterior_sem_literal'])})"
    )
    out.append("")
    if res["brief_anterior_sem_literal"]:
        out.extend(
            _md_table(
                [
                    "order_id", "brief_seq", "brief_ts", "primeiro_commit_sha",
                    "primeiro_commit_ts", "veredito_seq", "veredito_gravidade",
                    "veredito_ts", "brief_caminho", "fonte",
                ],
                [
                    [
                        x["order_id"], x["brief_seq"], x["brief_ts"],
                        x["primeiro_commit_sha_curto"], x["primeiro_commit_ts"],
                        x["veredito_seq"], x["veredito_gravidade"], x["veredito_ts"],
                        x["brief_caminho"], x["fonte"],
                    ]
                    for x in res["brief_anterior_sem_literal"]
                ],
            )
        )
    else:
        out.append("- nenhuma")
    out.append("")

    out.append(
        f"### (b) 1o commit real anterior ao brief_ts, fora do intervalo base..HEAD "
        f"({len(res['commits_antes_do_brief_fora_do_intervalo'])})"
    )
    out.append("")
    if res["commits_antes_do_brief_fora_do_intervalo"]:
        out.extend(
            _md_table(
                ["order_id", "sha_curto", "ts_utc", "repo", "assunto", "fonte"],
                [
                    [
                        x["order_id"], x["sha_curto"], x["ts_utc"], x["repo"],
                        x["assunto"], x["fonte"],
                    ]
                    for x in res["commits_antes_do_brief_fora_do_intervalo"]
                ],
            )
        )
        for x in res["commits_antes_do_brief_fora_do_intervalo"]:
            if x.get("outros_antes_do_brief_sha_curtos"):
                out.append("")
                out.append(
                    f"- `{x['order_id']}`: alem do 1o commit real `{x['sha_curto']}`, ha outros "
                    "commits com trailer antes do brief_ts e fora do intervalo: "
                    + ", ".join(f"`{s}`" for s in x["outros_antes_do_brief_sha_curtos"])
                )
    else:
        out.append("- nenhuma")
    out.append("")

    out.append(
        f"### (c) Ordens com despacho tardio: 1o commit real anterior ao 1o commit do intervalo "
        f"({len(res['despacho_tardio'])})"
    )
    out.append("")
    if res["despacho_tardio"]:
        out.extend(
            _md_table(
                [
                    "order_id", "sha_real", "ts_real_utc", "repo_real",
                    "sha_intervalo", "ts_intervalo_utc", "repo_intervalo", "fonte",
                ],
                [
                    [
                        x["order_id"], x["sha_real_curto"], x["ts_real_utc"],
                        x["repo_real"], x["sha_intervalo_curto"], x["ts_intervalo_utc"],
                        x["repo_intervalo"], x["fonte"],
                    ]
                    for x in res["despacho_tardio"]
                ],
            )
        )
    else:
        out.append("- nenhuma")
    out.append("")

    # 6. Nao medido
    out.append("## 6. Nao medido")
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
