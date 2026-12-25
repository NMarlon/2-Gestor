#!/usr/bin/env python3
"""Certificacao de eficiencia do fluxo (Fase C, IF-20261224-004).

Instrumento da semana de medicao e certificacao final com evidencia.
Deterministico, stdlib, sem IA e sem rede: somente leitura do JSONL do Fiscal,
do stats.jsonl, do log do sync do painel e do opencode.db (URI mode=ro).
Nao pausa, nao despacha, nao audita e nao escreve em fonte nenhuma.

Subcomandos:
  abrir-semana  [--now ISO] [--dias N] [--json]
  amostrar      [--now ISO] [--json]
  relatorio     [--now ISO] [--json] [--saida PATH] [--desde ISO --ate ISO]
  status        [--now ISO] [--json]

Exit:
  abrir-semana  0 ok (idempotente) / 1 erro
  amostrar      0 normal (amostrou, no-op ou finalizou) / 1 erro inesperado
  relatorio     0 ok / 2 sem semana aberta ou janela invalida / 1 erro
  status        0 sempre
"""
from __future__ import annotations

import argparse
import datetime as _dt
import json
import math
import os
import re
import sqlite3
import statistics
import sys
import urllib.parse
from typing import Any

PADRAO_LOG_FISCAL = r"C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl"
PADRAO_STATS = r"C:\MarlonScripts\5-Painel-Hermes\dados\stats.jsonl"
PADRAO_SYNC_LOG = r"C:\MarlonScripts\Site TechFinder Servicos\logs\sincronizar-if.log"
PADRAO_OPENCODE_DB = r"C:\Users\Marlon\.local\share\opencode\opencode.db"
PADRAO_ESTADO_DIR = r"C:\MarlonScripts\2-Gestor\logs\certificacao-eficiencia"
PADRAO_DOCS_DIR = r"C:\MarlonScripts"

META_MORTO_S = 300
META_INATIVIDADE_S = 900
META_PAINEL_S = 1800
PASSO_AMOSTRA_S = 300
COBERTURA_MIN_PCT = 80
TETO_VIGENTE_PATH = os.environ.get("IF_TETO_VIGENTE_JSON") or r"C:\MarlonScripts\2.3 - Fiscal\estado\teto-vigente.json"

# Horario local = UTC-3 fixo (America/Sao_Paulo sem DST desde 2019).
TZ_LOCAL = _dt.timezone(_dt.timedelta(hours=-3))

DOCS_EXISTEM = [
    r"2.1 - Industries Flow\README.md",
    r"2.1 - Industries Flow\MAPA.md",
    r"2.1 - Industries Flow\REGRAS.md",
    r"2.1 - Industries Flow\RESUMO-1-PAGINA.md",
    r"2.1 - Industries Flow\DOCS\CERTIFICACAO-EFICIENCIA.md",
    r"2-Gestor\AGENTS.md",
    r"2-Gestor\DOCS\07-GESTORES.md",
    r"2-Gestor\DOCS\08-GERENTE\REGRAS.md",
    r"2.3 - Fiscal\DOCS\REGRAS.md",
    r"2.3 - Fiscal\DOCS\CHECAGENS-F1-F14.md",
    r"2.3 - Fiscal\DOCS\FASE-0.md",
]


# ---------------------------------------------------------------------------
# tempo / utilidades
# ---------------------------------------------------------------------------


def agora_utc() -> _dt.datetime:
    return _dt.datetime.now(_dt.timezone.utc)


def iso_utc(d: _dt.datetime) -> str:
    return d.astimezone(_dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def parse_iso(valor: Any) -> _dt.datetime | None:
    if valor is None:
        return None
    s = str(valor).strip()
    if not s:
        return None
    texto = s[:-1] + "+00:00" if s.endswith(("Z", "z")) else s
    try:
        d = _dt.datetime.fromisoformat(texto)
    except ValueError:
        return None
    if d.tzinfo is None:
        d = d.replace(tzinfo=_dt.timezone.utc)
    return d.astimezone(_dt.timezone.utc)


def local_dt(d: _dt.datetime) -> _dt.datetime:
    return d.astimezone(TZ_LOCAL)


def teto_mensal_pct(now: _dt.datetime) -> float:
    """Teto mensal vigente (%): le 2.3 - Fiscal/estado/teto-vigente.json; fallback 90."""
    try:
        with open(TETO_VIGENTE_PATH, "r", encoding="utf-8") as fh:
            cfg = json.load(fh)
        if not isinstance(cfg, dict):
            return 90.0
        pct = cfg.get("teto_pct")
        ate = parse_iso(cfg.get("ate"))
        if isinstance(pct, bool) or not isinstance(pct, (int, float)):
            return 90.0
        pct_f = float(pct)
        if not math.isfinite(pct_f) or pct_f <= 0 or ate is None:
            return 90.0
        if now.tzinfo is None:
            now = now.replace(tzinfo=_dt.timezone.utc)
        now = now.astimezone(_dt.timezone.utc)
        return pct_f if now <= ate else 90.0
    except Exception:  # noqa: BLE001
        return 90.0


def dia_local_domingo(d: _dt.datetime) -> bool:
    return local_dt(d).weekday() == 6


def atravessa_domingo(d1: _dt.datetime, d2: _dt.datetime) -> bool:
    a = local_dt(d1).date()
    b = local_dt(d2).date()
    if b < a:
        return False
    cur = a
    while cur <= b:
        if cur.weekday() == 6:
            return True
        cur += _dt.timedelta(days=1)
    return False


def norm_dir(valor: Any) -> str:
    return str(valor or "").replace("\\", "/").rstrip("/").casefold()


def resultado_txt(ok: Any) -> str:
    if ok is True:
        return "OK"
    if ok is False:
        return "FALHOU"
    return "SEM DADOS"


def fmt_num(valor: Any, sufixo: str = "") -> str:
    if valor is None:
        return "—"
    if isinstance(valor, bool):
        return "sim" if valor else "nao"
    if isinstance(valor, float):
        if valor.is_integer():
            return f"{int(valor)}{sufixo}"
        return f"{round(valor, 4)}{sufixo}"
    return f"{valor}{sufixo}"


# ---------------------------------------------------------------------------
# estado local (--estado-dir)
# ---------------------------------------------------------------------------


def caminho_semana(estado_dir: str) -> str:
    return os.path.join(estado_dir, "semana.json")


def caminho_amostras(estado_dir: str) -> str:
    return os.path.join(estado_dir, "amostras.jsonl")


def caminho_avisos_jsonl(estado_dir: str) -> str:
    return os.path.join(estado_dir, "avisos.jsonl")


def normalizar_semana(obj: Any) -> dict[str, Any] | None:
    if not isinstance(obj, dict):
        return None
    inicio = parse_iso(obj.get("inicio"))
    fim = parse_iso(obj.get("fim"))
    if inicio is None or fim is None or fim <= inicio:
        return None
    try:
        dias = int(obj.get("dias"))
    except (TypeError, ValueError):
        return None
    if dias < 1:
        return None
    fin_raw = obj.get("finalizado_em")
    fin = None
    if fin_raw is not None:
        fin = parse_iso(fin_raw)
        if fin is None:
            return None
    aberta = parse_iso(obj.get("aberta_em")) or inicio
    return {
        "schema": 1,
        "inicio": iso_utc(inicio),
        "fim": iso_utc(fim),
        "dias": dias,
        "aberta_em": iso_utc(aberta),
        "finalizado_em": iso_utc(fin) if fin is not None else None,
    }


def carregar_semana(estado_dir: str) -> dict[str, Any] | None:
    path = caminho_semana(estado_dir)
    if not os.path.isfile(path):
        return None
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            obj = json.load(fh)
    except Exception:  # noqa: BLE001 - corrompido = sem semana
        return None
    return normalizar_semana(obj)


def gravar_semana(estado_dir: str, semana: dict[str, Any]) -> None:
    os.makedirs(estado_dir, exist_ok=True)
    path = caminho_semana(estado_dir)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(semana, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    os.replace(tmp, path)


def carregar_amostras(estado_dir: str) -> list[dict[str, Any]]:
    path = caminho_amostras(estado_dir)
    if not os.path.isfile(path):
        return []
    amostras: list[dict[str, Any]] = []
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            for linha in fh:
                s = linha.strip()
                if not s:
                    continue
                try:
                    obj = json.loads(s)
                except ValueError:
                    continue
                if not isinstance(obj, dict):
                    continue
                if parse_iso(obj.get("ts")) is None:
                    continue
                amostras.append(obj)
    except OSError:
        return []
    return amostras


def anexar_amostra(estado_dir: str, amostra: dict[str, Any]) -> None:
    os.makedirs(estado_dir, exist_ok=True)
    path = caminho_amostras(estado_dir)
    with open(path, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(amostra, ensure_ascii=False, separators=(",", ":")) + "\n")


def carregar_avisos(estado_dir: str) -> list[dict[str, Any]]:
    path = caminho_avisos_jsonl(estado_dir)
    if not os.path.isfile(path):
        return []
    saida: list[dict[str, Any]] = []
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            for linha in fh:
                s = linha.strip()
                if not s:
                    continue
                try:
                    obj = json.loads(s)
                except ValueError:
                    continue
                if isinstance(obj, dict):
                    saida.append(obj)
    except OSError:
        return []
    return saida


def procurar_aviso_existente(estado_dir: str, order_id: str) -> str | None:
    for reg in reversed(carregar_avisos(estado_dir)):
        if str(reg.get("order_id") or "") == order_id:
            arq = reg.get("arquivo")
            if arq:
                return str(arq)
            return ""
    pasta = os.path.join(estado_dir, "avisos")
    if os.path.isdir(pasta):
        prefixo = f"aviso-{order_id}-"
        try:
            nomes = sorted(
                n for n in os.listdir(pasta)
                if n.startswith(prefixo) and n.endswith(".md")
            )
        except OSError:
            nomes = []
        if nomes:
            return os.path.join(pasta, nomes[-1])
    return None


def montar_aviso(
    *,
    order_id: str,
    projeto: Any,
    ts_despacho: str,
    ultima_atividade_ts: str | None,
    inativo_s: int,
    now_iso: str,
) -> str:
    linhas = [
        f"# Aviso de ordem parada — {order_id}",
        "",
        f"- **order_id:** {order_id}",
        f"- **projeto:** {projeto if projeto is not None else '-'}",
        f"- **ts_despacho:** {ts_despacho}",
        f"- **ultima_atividade_ts:** {ultima_atividade_ts if ultima_atividade_ts else 'sem atividade observavel'}",
        f"- **inativo_s:** {inativo_s}",
        f"- **meta:** ordem parada sem aviso > {META_INATIVIDADE_S} s",
        f"- **detectado_em:** {now_iso}",
        (
            "- **evidencia:** sem atividade observavel no JSONL do Fiscal nem em "
            f"sessoes OpenCode dos repos do despacho por {inativo_s} s "
            f"(ultima atividade: {ultima_atividade_ts if ultima_atividade_ts else 'nenhuma'})."
        ),
        "",
        "## Pedido de decisao ao MegaMan",
        "",
        (
            f"Decidir se ha intervencao manual/retomada da ordem {order_id}. "
            "Este aviso nao pausa o projeto, nao despacha e nao altera o JSONL do Fiscal."
        ),
        "",
    ]
    return "\n".join(linhas)


def emitir_aviso(
    estado_dir: str,
    *,
    order_id: str,
    projeto: Any,
    ts_despacho: str,
    ultima_atividade_ts: str | None,
    inativo_s: int,
    now_dt: _dt.datetime,
    now_iso: str,
) -> str:
    pasta = os.path.join(estado_dir, "avisos")
    os.makedirs(pasta, exist_ok=True)
    stamp = now_dt.astimezone(_dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    caminho = os.path.join(pasta, f"aviso-{order_id}-{stamp}.md")
    texto = montar_aviso(
        order_id=order_id,
        projeto=projeto,
        ts_despacho=ts_despacho,
        ultima_atividade_ts=ultima_atividade_ts,
        inativo_s=inativo_s,
        now_iso=now_iso,
    )
    with open(caminho, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(texto)
    registro = {
        "ts": now_iso,
        "order_id": order_id,
        "projeto": projeto,
        "inativo_s": inativo_s,
        "arquivo": caminho,
    }
    with open(caminho_avisos_jsonl(estado_dir), "a", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(registro, ensure_ascii=False) + "\n")
    return caminho


# ---------------------------------------------------------------------------
# leitura de fontes (somente leitura)
# ---------------------------------------------------------------------------


def ler_eventos(path: str) -> list[dict[str, Any]]:
    if not os.path.isfile(path):
        return []
    eventos: list[dict[str, Any]] = []
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            for linha in fh:
                s = linha.strip()
                if not s:
                    continue
                try:
                    obj = json.loads(s)
                except ValueError:
                    continue
                if isinstance(obj, dict):
                    eventos.append(obj)
    except OSError:
        return []
    return eventos


def ler_stats(path: str) -> list[dict[str, Any]]:
    if not os.path.isfile(path):
        return []
    saida: list[dict[str, Any]] = []
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            for linha in fh:
                s = linha.strip()
                if not s:
                    continue
                try:
                    obj = json.loads(s)
                except ValueError:
                    continue
                if not isinstance(obj, dict):
                    continue
                coletado_dt = parse_iso(obj.get("coletado_em"))
                if coletado_dt is None:
                    continue
                cota = obj.get("cota_oficial")
                if not isinstance(cota, dict) or cota.get("status") != "disponivel":
                    continue
                monthly = cota.get("monthly")
                if not isinstance(monthly, dict):
                    continue
                pct = monthly.get("percent")
                if isinstance(pct, bool) or not isinstance(pct, (int, float)):
                    continue
                resets_raw = monthly.get("resets_at")
                saida.append({
                    "coletado_em_dt": coletado_dt,
                    "coletado_em_raw": obj.get("coletado_em"),
                    "percent": pct,
                    "resets_at_dt": parse_iso(resets_raw),
                    "resets_at_raw": resets_raw if resets_raw is not None else None,
                })
    except OSError:
        return []
    return saida


def ler_sync_oks(path: str) -> list[_dt.datetime]:
    oks: list[_dt.datetime] = []
    caminhos = [path]
    rotado = path + ".1"
    if os.path.isfile(rotado):
        caminhos.append(rotado)
    for caminho in caminhos:
        if not os.path.isfile(caminho):
            continue
        try:
            with open(caminho, "r", encoding="utf-8", errors="replace") as fh:
                for linha in fh:
                    partes = linha.strip().split()
                    if len(partes) < 2:
                        continue
                    dt = parse_iso(partes[0])
                    if dt is None:
                        continue
                    if partes[1] != "ok":
                        continue
                    oks.append(dt)
        except OSError:
            continue
    return oks


def ler_sessoes_opencode(db_path: str) -> list[tuple[str, int, int]]:
    if not os.path.isfile(db_path):
        return []
    caminho = os.path.abspath(db_path).replace("\\", "/")
    uri = "file:" + urllib.parse.quote(caminho, safe="/:") + "?mode=ro"
    con = None
    try:
        con = sqlite3.connect(uri, uri=True, timeout=2.0)
        cur = con.execute("SELECT directory, time_created, time_updated FROM session_v2")
        saida: list[tuple[str, int, int]] = []
        for directory, tc, tu in cur.fetchall():
            try:
                saida.append((str(directory or ""), int(tc), int(tu)))
            except (TypeError, ValueError):
                continue
        return saida
    except Exception:  # noqa: BLE001 - db ausente/corrompido/mocado = sem sessoes
        return []
    finally:
        if con is not None:
            try:
                con.close()
            except Exception:  # noqa: BLE001
                pass


# ---------------------------------------------------------------------------
# coleta de amostra (amostrar)
# ---------------------------------------------------------------------------


def coletar_amostra(
    args: argparse.Namespace,
    now_dt: _dt.datetime,
    now_iso: str,
) -> dict[str, Any]:
    em_fluxo = not dia_local_domingo(now_dt)

    # painel: ultimo ok do log do sync com ts <= now
    oks = [d for d in ler_sync_oks(args.sync_log) if d <= now_dt]
    ok_dt = max(oks) if oks else None
    ok_ts = iso_utc(ok_dt) if ok_dt is not None else None
    idade_s = int(round((now_dt - ok_dt).total_seconds())) if ok_dt is not None else None
    velho = (idade_s > META_PAINEL_S) if (em_fluxo and idade_s is not None) else None
    painel = {
        "ok_ts": ok_ts,
        "idade_s": idade_s,
        "em_fluxo": em_fluxo,
        "velho": velho,
    }

    # cota: ultima linha valida do stats com coletado_em <= now
    stats = [s for s in ler_stats(args.stats) if s["coletado_em_dt"] <= now_dt]
    if stats:
        ultima = max(stats, key=lambda x: x["coletado_em_dt"])
        cota = {
            "percent": ultima["percent"],
            "coletado_em": ultima["coletado_em_raw"],
            "resets_at": ultima["resets_at_raw"],
        }
    else:
        cota = {"percent": None, "coletado_em": None, "resets_at": None}

    eventos = ler_eventos(args.log_fiscal)
    sessoes = ler_sessoes_opencode(args.opencode_db)

    despachos: dict[str, list[tuple[_dt.datetime, dict[str, Any]]]] = {}
    fechamentos: dict[str, list[_dt.datetime]] = {}
    eventos_ordem: dict[str, list[_dt.datetime]] = {}
    projeto_ordem: dict[str, Any] = {}

    for ev in eventos:
        dt = parse_iso(ev.get("ts"))
        if dt is None:
            continue
        tipo = ev.get("tipo")
        oid = str(ev.get("order_id") or "")
        if tipo == "ordem" and oid:
            projeto_ordem.setdefault(oid, ev.get("projeto"))
        if not oid:
            continue
        if dt <= now_dt:
            eventos_ordem.setdefault(oid, []).append(dt)
        if tipo == "despacho" and dt <= now_dt:
            despachos.setdefault(oid, []).append((dt, ev))
        elif tipo == "fechamento" and dt <= now_dt:
            fechamentos.setdefault(oid, []).append(dt)

    ordens_saida: list[dict[str, Any]] = []
    for oid in sorted(despachos.keys()):
        lista_desp = despachos[oid]
        if not lista_desp:
            continue
        if fechamentos.get(oid):
            continue
        ts_despacho_dt, desp_ev = max(lista_desp, key=lambda x: x[0])
        ts_despacho_iso = iso_utc(ts_despacho_dt)
        projeto = desp_ev.get("projeto") or projeto_ordem.get(oid)

        candidatos: list[_dt.datetime] = []
        if eventos_ordem.get(oid):
            candidatos.append(max(eventos_ordem[oid]))

        repos_norm: set[str] = set()
        for entry in desp_ev.get("repos") or []:
            if isinstance(entry, dict):
                caminho = entry.get("caminho") or entry.get("path") or entry.get("repo")
                if caminho:
                    repos_norm.add(norm_dir(caminho))
            elif isinstance(entry, str) and entry:
                repos_norm.add(norm_dir(entry))
        if repos_norm and sessoes:
            despacho_ms = int(round(ts_despacho_dt.timestamp() * 1000))
            melhores: list[int] = []
            for directory, tc, tu in sessoes:
                if norm_dir(directory) not in repos_norm:
                    continue
                if tc < despacho_ms:
                    continue
                melhores.append(tu)
            if melhores:
                max_tu = max(melhores)
                candidatos.append(
                    _dt.datetime.fromtimestamp(max_tu / 1000.0, tz=_dt.timezone.utc)
                )

        ultima_dt = max(candidatos) if candidatos else None
        ultima_iso = iso_utc(ultima_dt) if ultima_dt is not None else None
        inativo_s = (
            int(round((now_dt - ultima_dt).total_seconds()))
            if ultima_dt is not None
            else None
        )
        parada = (inativo_s > META_INATIVIDADE_S) if inativo_s is not None else None

        aviso = False
        aviso_arquivo = None
        if parada is True:
            existente = procurar_aviso_existente(args.estado_dir, oid)
            if existente is not None and existente != "":
                aviso = True
                aviso_arquivo = existente
            elif existente == "":
                aviso = True
                aviso_arquivo = None
            else:
                aviso_arquivo = emitir_aviso(
                    args.estado_dir,
                    order_id=oid,
                    projeto=projeto,
                    ts_despacho=ts_despacho_iso,
                    ultima_atividade_ts=ultima_iso,
                    inativo_s=inativo_s,
                    now_dt=now_dt,
                    now_iso=now_iso,
                )
                aviso = True

        ordens_saida.append({
            "order_id": oid,
            "projeto": projeto,
            "ts_despacho": ts_despacho_iso,
            "ultima_atividade_ts": ultima_iso,
            "inativo_s": inativo_s,
            "parada": parada,
            "aviso": aviso,
            "aviso_arquivo": aviso_arquivo,
        })

    return {
        "ts": now_iso,
        "painel": painel,
        "cota": cota,
        "ordens": ordens_saida,
    }


# ---------------------------------------------------------------------------
# relatorio: metas e certificacao (C2)
# ---------------------------------------------------------------------------


def calcular_tempo_morto(
    eventos: list[dict[str, Any]],
    inicio: _dt.datetime,
    medido_ate: _dt.datetime,
) -> dict[str, Any]:
    ordens: dict[str, dict[str, Any]] = {}
    for ev in eventos:
        tipo = ev.get("tipo")
        oid = str(ev.get("order_id") or "")
        if not oid:
            continue
        dt = parse_iso(ev.get("ts"))
        if dt is None:
            continue
        info = ordens.setdefault(oid, {
            "order_id": oid,
            "projeto": None,
            "ts_registro": None,
            "ts_despacho": None,
            "ts_fechamento": None,
        })
        if ev.get("projeto") is not None and info["projeto"] is None:
            info["projeto"] = ev.get("projeto")
        if tipo == "ordem":
            if info["ts_registro"] is None or dt < info["ts_registro"]:
                info["ts_registro"] = dt
        elif tipo == "despacho":
            if info["ts_despacho"] is None or dt > info["ts_despacho"]:
                info["ts_despacho"] = dt
            if ev.get("projeto") is not None:
                info["projeto"] = ev.get("projeto")
        elif tipo == "fechamento":
            if info["ts_fechamento"] is None or dt > info["ts_fechamento"]:
                info["ts_fechamento"] = dt

    por_projeto: dict[str, list[dict[str, Any]]] = {}
    for info in ordens.values():
        if info["ts_despacho"] is None:
            continue
        chave = str(info["projeto"] or "")
        por_projeto.setdefault(chave, []).append(info)

    medidos: list[dict[str, Any]] = []
    excluidos: list[dict[str, Any]] = []
    espera: list[dict[str, Any]] = []
    min_dt = _dt.datetime.min.replace(tzinfo=_dt.timezone.utc)

    for chave in sorted(por_projeto.keys()):
        lista = sorted(
            por_projeto[chave],
            key=lambda x: (x["ts_despacho"], x["ts_registro"] or min_dt, x["order_id"]),
        )
        for i in range(len(lista) - 1):
            ant = lista[i]
            prox = lista[i + 1]
            if ant["ts_fechamento"] is None:
                continue
            if not (inicio <= prox["ts_despacho"] <= medido_ate):
                continue
            gap_s = int(round(
                (prox["ts_despacho"] - ant["ts_fechamento"]).total_seconds()
            ))
            base = {
                "anterior": ant["order_id"],
                "proxima": prox["order_id"],
                "fechamento_anterior": iso_utc(ant["ts_fechamento"]),
                "despacho_proxima": iso_utc(prox["ts_despacho"]),
                "gap_s": gap_s,
            }
            elegivel = (
                prox["ts_registro"] is not None
                and prox["ts_registro"] <= ant["ts_fechamento"]
            )
            atravessa = atravessa_domingo(
                ant["ts_fechamento"], prox["ts_despacho"]
            )
            if not elegivel:
                base["motivo"] = "espera_nova_ordem"
                espera.append(base)
            elif atravessa:
                base["motivo"] = "excluido_domingo"
                excluidos.append(base)
            else:
                base["viola"] = gap_s >= META_MORTO_S
                medidos.append(base)

    gaps = [p["gap_s"] for p in medidos]
    n = len(medidos)
    violacoes = sum(1 for p in medidos if p["viola"])
    mediana_s = round(float(statistics.median(gaps)), 1) if gaps else None
    media_s = round(float(statistics.mean(gaps)), 1) if gaps else None
    max_s = max(gaps) if gaps else None
    if n == 0:
        ok = None
        motivo = "sem pares medidos na janela"
    else:
        ok = violacoes == 0
        motivo = None
    return {
        "ok": ok,
        "motivo": motivo,
        "n": n,
        "violacoes": violacoes,
        "mediana_s": mediana_s,
        "media_s": media_s,
        "max_s": max_s,
        "pares": medidos,
        "excluidos_domingo": excluidos,
        "espera_nova_ordem": espera,
    }


def bloco_cobertura(
    amostras_janela: list[dict[str, Any]],
    inicio: _dt.datetime,
    medido_ate: _dt.datetime,
) -> dict[str, Any]:
    n = len(amostras_janela)
    esperado = int((medido_ate - inicio).total_seconds() // PASSO_AMOSTRA_S) + 1
    cobertura_pct = round(100 * n / esperado) if esperado > 0 else 0
    cobertura_ok = cobertura_pct >= COBERTURA_MIN_PCT
    ts_lista = sorted(
        parse_iso(s["ts"]) for s in amostras_janela if parse_iso(s.get("ts")) is not None
    )
    return {
        "n": n,
        "esperado": esperado,
        "cobertura_pct": cobertura_pct,
        "primeira_ts": iso_utc(ts_lista[0]) if ts_lista else None,
        "ultima_ts": iso_utc(ts_lista[-1]) if ts_lista else None,
        "cobertura_ok": cobertura_ok,
    }


def calcular_ordem_parada(
    amostras_janela: list[dict[str, Any]],
    cobertura_ok: bool,
) -> dict[str, Any]:
    paradas: dict[str, dict[str, Any]] = {}
    violacoes_sem_aviso = 0
    for s in amostras_janela:
        for o in s.get("ordens") or []:
            if not isinstance(o, dict):
                continue
            if o.get("parada") is not True:
                continue
            oid = str(o.get("order_id") or "")
            if not oid:
                continue
            rec = paradas.setdefault(oid, {
                "order_id": oid,
                "projeto": o.get("projeto"),
                "max_inativo_s": None,
                "amostras_paradas": 0,
                "avisos_emitidos": 0,
                "_arquivos": set(),
                "_avisos_sem_arq": False,
            })
            if rec["projeto"] is None and o.get("projeto") is not None:
                rec["projeto"] = o.get("projeto")
            rec["amostras_paradas"] += 1
            inat = o.get("inativo_s")
            if isinstance(inat, (int, float)) and not isinstance(inat, bool):
                if rec["max_inativo_s"] is None or inat > rec["max_inativo_s"]:
                    rec["max_inativo_s"] = inat
            if o.get("aviso") is True:
                arq = o.get("aviso_arquivo")
                if arq:
                    rec["_arquivos"].add(str(arq))
                else:
                    rec["_avisos_sem_arq"] = True
            else:
                violacoes_sem_aviso += 1

    ordens_saida: list[dict[str, Any]] = []
    for oid in sorted(paradas.keys()):
        rec = paradas[oid]
        emitidos = len(rec["_arquivos"])
        if emitidos == 0 and rec["_avisos_sem_arq"]:
            emitidos = 1
        ordens_saida.append({
            "order_id": rec["order_id"],
            "projeto": rec["projeto"],
            "max_inativo_s": rec["max_inativo_s"],
            "amostras_paradas": rec["amostras_paradas"],
            "avisos_emitidos": emitidos,
        })

    if not amostras_janela:
        ok = None
        motivo = "sem amostras na janela"
    elif not cobertura_ok:
        ok = None
        motivo = "cobertura de amostras < 80%"
    else:
        ok = violacoes_sem_aviso == 0
        motivo = None
    return {
        "ok": ok,
        "motivo": motivo,
        "violacoes_sem_aviso": violacoes_sem_aviso,
        "ordens_paradas": ordens_saida,
    }


def calcular_custo(
    stats_entries: list[dict[str, Any]],
    eventos: list[dict[str, Any]],
    inicio: _dt.datetime,
    medido_ate: _dt.datetime,
) -> dict[str, Any]:
    ordens_fechadas: set[str] = set()
    for ev in eventos:
        if ev.get("tipo") != "fechamento":
            continue
        dt = parse_iso(ev.get("ts"))
        if dt is None or not (inicio <= dt <= medido_ate):
            continue
        oid = str(ev.get("order_id") or "")
        if oid:
            ordens_fechadas.add(oid)
    ordens_concluidas = len(ordens_fechadas)
    dias_janela_raw = (medido_ate - inicio).total_seconds() / 86400.0
    dias_janela = round(dias_janela_raw, 4)

    validos = [
        s for s in stats_entries
        if s.get("resets_at_dt") is not None
        and inicio <= s["coletado_em_dt"] <= medido_ate
    ]
    base_vazio = {
        "ok": None,
        "motivo": "sem amostras de cota na janela",
        "pp_inicio": None,
        "pp_fim": None,
        "consumo_pp": None,
        "dias_janela": dias_janela,
        "dias_restantes_inicio": None,
        "media_permitida_pp_dia": None,
        "orcamento_pp": None,
        "ordens_concluidas": ordens_concluidas,
        "custo_medio_pp_por_ordem": None,
        "teto_medio_pp_por_ordem": None,
        "resets_at": None,
    }
    if not validos:
        return base_vazio

    validos_ord = sorted(validos, key=lambda x: x["coletado_em_dt"])
    primeiro = validos_ord[0]
    ultimo = validos_ord[-1]
    resets_distintos = {s["resets_at_dt"] for s in validos_ord}
    resets_dt = primeiro["resets_at_dt"]
    resets_mudou = len(resets_distintos) > 1

    pp_inicio = primeiro["percent"]
    pp_fim = ultimo["percent"]
    consumo_raw = pp_fim - pp_inicio
    segundos_restantes = (resets_dt - inicio).total_seconds() / 86400.0
    dias_restantes_inicio = max(1, int(math.ceil(segundos_restantes)))
    media_raw = (teto_mensal_pct(medido_ate) - pp_inicio) / dias_restantes_inicio
    orcamento_raw = dias_janela_raw * media_raw
    custo_medio = consumo_raw / ordens_concluidas if ordens_concluidas > 0 else None
    teto_medio = orcamento_raw / ordens_concluidas if ordens_concluidas > 0 else None

    if resets_mudou:
        ok = None
        motivo = "resets_at mudou na janela"
    else:
        ok = consumo_raw <= orcamento_raw
        motivo = None

    return {
        "ok": ok,
        "motivo": motivo,
        "pp_inicio": pp_inicio,
        "pp_fim": pp_fim,
        "consumo_pp": round(consumo_raw, 4),
        "dias_janela": dias_janela,
        "dias_restantes_inicio": dias_restantes_inicio,
        "media_permitida_pp_dia": round(media_raw, 4),
        "orcamento_pp": round(orcamento_raw, 4),
        "ordens_concluidas": ordens_concluidas,
        "custo_medio_pp_por_ordem": round(custo_medio, 4) if custo_medio is not None else None,
        "teto_medio_pp_por_ordem": round(teto_medio, 4) if teto_medio is not None else None,
        "resets_at": iso_utc(resets_dt),
    }


def calcular_painel(
    amostras_janela: list[dict[str, Any]],
    cobertura_ok: bool,
) -> dict[str, Any]:
    em_fluxo = [
        s for s in amostras_janela
        if isinstance(s.get("painel"), dict)
        and s["painel"].get("em_fluxo") is True
    ]
    violacoes = sum(1 for s in em_fluxo if s["painel"].get("velho") is True)
    idades = []
    for s in em_fluxo:
        idade = s["painel"].get("idade_s")
        if isinstance(idade, (int, float)) and not isinstance(idade, bool):
            idades.append(idade)
    idade_max_s = max(idades) if idades else None

    if not amostras_janela:
        ok = None
        motivo = "sem amostras na janela"
    elif not cobertura_ok:
        ok = None
        motivo = "cobertura de amostras < 80%"
    elif not em_fluxo:
        ok = None
        motivo = "sem amostras em fluxo de trabalho"
    elif not idades:
        ok = None
        motivo = "sem ok do painel no log"
    else:
        ok = violacoes == 0
        motivo = None
    return {
        "ok": ok,
        "motivo": motivo,
        "violacoes": violacoes,
        "idade_max_s": idade_max_s,
        "amostras_em_fluxo": len(em_fluxo),
    }


def calcular_fiscal_sem_achado(
    eventos: list[dict[str, Any]],
    inicio: _dt.datetime,
    medido_ate: _dt.datetime,
) -> dict[str, Any]:
    fechadas: list[str] = []
    vistos: set[str] = set()
    for ev in eventos:
        if ev.get("tipo") != "fechamento":
            continue
        dt = parse_iso(ev.get("ts"))
        if dt is None or not (inicio <= dt <= medido_ate):
            continue
        oid = str(ev.get("order_id") or "")
        if oid and oid not in vistos:
            vistos.add(oid)
            fechadas.append(oid)

    sem_achado = leve = grave = sem_veredito = 0
    detalhes: list[dict[str, Any]] = []
    for oid in sorted(fechadas):
        candidatos: list[tuple[int, dict[str, Any]]] = []
        for idx, ev in enumerate(eventos):
            if ev.get("tipo") != "veredito":
                continue
            if str(ev.get("escopo") or "") != oid:
                continue
            try:
                seq = int(ev.get("seq"))
            except (TypeError, ValueError):
                seq = idx
            candidatos.append((seq, ev))
        if not candidatos:
            sem_veredito += 1
            detalhes.append({"order_id": oid, "gravidade": None, "seq": None})
            continue
        seq, ev = max(candidatos, key=lambda x: x[0])
        grav = ev.get("gravidade")
        if grav == "sem_achado":
            sem_achado += 1
        elif grav == "leve":
            leve += 1
        elif grav == "grave":
            grave += 1
        else:
            sem_veredito += 1
        detalhes.append({
            "order_id": oid,
            "gravidade": grav if grav is not None else None,
            "seq": ev.get("seq") if ev.get("seq") is not None else seq,
        })

    total = len(fechadas)
    ok = total > 0 and leve == 0 and grave == 0 and sem_veredito == 0
    motivo = None
    if total == 0:
        motivo = "sem ordens fechadas na janela"
    return {
        "ok": ok,
        "motivo": motivo,
        "total": total,
        "sem_achado": sem_achado,
        "leve": leve,
        "grave": grave,
        "sem_veredito": sem_veredito,
        "detalhes": detalhes,
    }


def _ler_texto(path: str) -> str | None:
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            return fh.read()
    except OSError:
        return None


def calcular_docs_sem_contradicao(docs_dir: str) -> dict[str, Any]:
    checagens: list[dict[str, Any]] = []

    # (a) regras 18..24
    caminho_regras = os.path.join(docs_dir, "2.1 - Industries Flow", "REGRAS.md")
    texto_regras = _ler_texto(caminho_regras)
    if texto_regras is None:
        checagens.append({
            "id": "regras_18_24",
            "ok": False,
            "evidencia": "arquivo ausente: 2.1 - Industries Flow\\REGRAS.md",
        })
    else:
        faltando = [
            n for n in range(18, 25)
            if re.search(rf"(?m)^{n}\.\s", texto_regras) is None
        ]
        checagens.append({
            "id": "regras_18_24",
            "ok": not faltando,
            "evidencia": (
                "marcadores 18–24 presentes"
                if not faltando
                else "faltam: " + ", ".join(str(n) for n in faltando)
            ),
        })

    # (b) fases B1..B5 no resumo
    caminho_resumo = os.path.join(docs_dir, "2.1 - Industries Flow", "RESUMO-1-PAGINA.md")
    texto_resumo = _ler_texto(caminho_resumo)
    if texto_resumo is None:
        checagens.append({
            "id": "resumo_fases",
            "ok": False,
            "evidencia": "arquivo ausente: 2.1 - Industries Flow\\RESUMO-1-PAGINA.md",
        })
    else:
        low = texto_resumo.casefold()
        faltando = [
            f"Fase B{i}" for i in range(1, 6)
            if f"fase b{i}" not in low
        ]
        checagens.append({
            "id": "resumo_fases",
            "ok": not faltando,
            "evidencia": (
                "Fase B1–B5 presentes"
                if not faltando
                else "faltam: " + ", ".join(faltando)
            ),
        })

    # (c) trailer e relato v1 no AGENTS.md
    caminho_agents = os.path.join(docs_dir, "2-Gestor", "AGENTS.md")
    texto_agents = _ler_texto(caminho_agents)
    if texto_agents is None:
        checagens.append({
            "id": "agente_trailer",
            "ok": False,
            "evidencia": "arquivo ausente: 2-Gestor\\AGENTS.md",
        })
    else:
        tem_ordem = "Ordem: <order_id>" in texto_agents
        tem_relato = "relato curto fixo v1" in texto_agents.casefold()
        faltando = []
        if not tem_ordem:
            faltando.append("Ordem: <order_id>")
        if not tem_relato:
            faltando.append("relato curto fixo v1")
        checagens.append({
            "id": "agente_trailer",
            "ok": tem_ordem and tem_relato,
            "evidencia": (
                "trailer e relato curto fixo v1 presentes"
                if not faltando
                else "faltam: " + ", ".join(faltando)
            ),
        })

    # (d) os 11 docs existem
    faltando_docs = [
        rel for rel in DOCS_EXISTEM
        if not os.path.isfile(os.path.join(docs_dir, rel))
    ]
    checagens.append({
        "id": "docs_existem",
        "ok": not faltando_docs,
        "evidencia": (
            f"{len(DOCS_EXISTEM)}/{len(DOCS_EXISTEM)} presentes"
            if not faltando_docs
            else "faltam: " + "; ".join(faltando_docs)
        ),
    })

    return {
        "ok": all(c["ok"] for c in checagens),
        "checagens": checagens,
    }


def montar_nao_medido(rel: dict[str, Any]) -> list[str]:
    itens: list[str] = []
    for nome in ("tempo_morto", "ordem_parada", "custo", "painel"):
        meta = rel["metas"][nome]
        if meta.get("ok") is None:
            itens.append(f"{nome}: {meta.get('motivo') or 'sem dados'}")
    custo = rel["metas"]["custo"]
    if custo.get("ok") is not None and custo.get("custo_medio_pp_por_ordem") is None:
        itens.append("custo_medio_pp_por_ordem: sem ordens concluidas na janela")
    c2 = rel["c2"]
    if c2["relatorio_no_diario"].get("ok") is None:
        itens.append("relatorio_no_diario: " + str(c2["relatorio_no_diario"].get("nota") or ""))
    itens.append(
        "custo: percentual da cota oficial (global), nao por ordem; sem R$/creditos/tokens por ordem"
    )
    itens.append("painel: medido pelo log local de envio (ok), nao le o servidor")
    itens.append(
        "ordem_parada: usa so atividade observavel (JSONL do Fiscal + sessoes OpenCode "
        "nos repos do despacho) com amostragem de 5 min; domingo local fica fora"
    )
    itens.append(
        "docs_sem_contradicao: checagem de marcadores objetivos, nao revisao editorial"
    )
    return itens


def calcular_veredito(estado: str, metas: dict[str, Any], c2: dict[str, Any]) -> str:
    if estado != "final":
        return "PARCIAL"
    condicoes = [
        metas["tempo_morto"].get("ok"),
        metas["ordem_parada"].get("ok"),
        metas["custo"].get("ok"),
        metas["painel"].get("ok"),
        c2["fiscal_sem_achado"].get("ok"),
        c2["docs_sem_contradicao"].get("ok"),
    ]
    if any(v is False for v in condicoes):
        return "REPROVADO"
    if all(v is True for v in condicoes):
        return "APROVADO"
    return "INCONCLUSIVO"


def construir_relatorio(
    args: argparse.Namespace,
    *,
    inicio: _dt.datetime,
    fim: _dt.datetime,
    medido_ate: _dt.datetime,
    estado: str,
    gerado_em: _dt.datetime,
) -> dict[str, Any]:
    eventos = ler_eventos(args.log_fiscal)
    todas_amostras = carregar_amostras(args.estado_dir)
    amostras_janela: list[dict[str, Any]] = []
    for s in todas_amostras:
        dt = parse_iso(s.get("ts"))
        if dt is not None and inicio <= dt <= medido_ate:
            amostras_janela.append(s)

    amostras_block = bloco_cobertura(amostras_janela, inicio, medido_ate)
    cobertura_ok = bool(amostras_block["cobertura_ok"])

    metas = {
        "tempo_morto": calcular_tempo_morto(eventos, inicio, medido_ate),
        "ordem_parada": calcular_ordem_parada(amostras_janela, cobertura_ok),
        "custo": calcular_custo(ler_stats(args.stats), eventos, inicio, medido_ate),
        "painel": calcular_painel(amostras_janela, cobertura_ok),
    }
    c2 = {
        "fiscal_sem_achado": calcular_fiscal_sem_achado(eventos, inicio, medido_ate),
        "docs_sem_contradicao": calcular_docs_sem_contradicao(args.docs_dir),
        "relatorio_no_diario": {
            "ok": None,
            "nota": "publicacao no diario e do lado MegaMan/Muse; usar o bloco pronto deste relatorio",
        },
    }
    veredito = calcular_veredito(estado, metas, c2)
    rel: dict[str, Any] = {
        "schema": 1,
        "gerado_em": iso_utc(gerado_em),
        "janela": {
            "inicio": iso_utc(inicio),
            "fim": iso_utc(fim),
            "medido_ate": iso_utc(medido_ate),
            "estado": estado,
            "dias": round((medido_ate - inicio).total_seconds() / 86400.0, 4),
        },
        "amostras": amostras_block,
        "metas": metas,
        "c2": c2,
        "veredito": veredito,
        "nao_medido": [],
    }
    rel["nao_medido"] = montar_nao_medido(rel)
    return rel


def _resumo_meta_diario(nome: str, meta: dict[str, Any]) -> str:
    if meta.get("ok") is None:
        return f"{nome}: sem dados ({meta.get('motivo') or 'sem dados'})"
    if nome == "tempo_morto":
        return (
            f"tempo morto: {meta['n']} pares medidos, {meta['violacoes']} violacoes, "
            f"mediana {fmt_num(meta['mediana_s'], 's')}, max {fmt_num(meta['max_s'], 's')}"
        )
    if nome == "ordem_parada":
        return (
            f"ordem parada: {meta['violacoes_sem_aviso']} violacoes sem aviso, "
            f"{len(meta['ordens_paradas'])} ordens paradas"
        )
    if nome == "custo":
        return (
            f"custo: consumo {fmt_num(meta['consumo_pp'], ' pp')} / orcamento "
            f"{fmt_num(meta['orcamento_pp'], ' pp')}, custo medio "
            f"{fmt_num(meta['custo_medio_pp_por_ordem'], ' pp/ordem')}, "
            f"{meta['ordens_concluidas']} ordens concluidas"
        )
    if nome == "painel":
        return (
            f"painel: {meta['violacoes']} violacoes, idade max "
            f"{fmt_num(meta['idade_max_s'], 's')}, {meta['amostras_em_fluxo']} amostras em fluxo"
        )
    return f"{nome}: {resultado_txt(meta.get('ok'))}"


def render_markdown(rel: dict[str, Any]) -> str:
    janela = rel["janela"]
    amostras = rel["amostras"]
    metas = rel["metas"]
    c2 = rel["c2"]
    linhas: list[str] = []
    linhas.append(
        f"# Relatório de eficiência — {janela['estado']} — "
        f"{janela['inicio']} → {janela['medido_ate']}"
    )
    linhas.append("")
    linhas.append(f"- **Gerado em:** {rel['gerado_em']}")
    linhas.append(
        f"- **Janela:** {janela['inicio']} → {janela['fim']} "
        f"(medido até {janela['medido_ate']}; {fmt_num(janela['dias'])} dias)"
    )
    linhas.append(f"- **Estado:** {janela['estado']}")
    linhas.append(f"- **Veredito:** {rel['veredito']}")
    linhas.append(
        f"- **Amostras:** {amostras['n']}/{amostras['esperado']} "
        f"({fmt_num(amostras['cobertura_pct'])}% — cobertura "
        f"{'OK' if amostras['cobertura_ok'] else 'ABAIXO de 80%'})"
    )
    linhas.append(
        f"- **Primeira/última amostra:** {amostras['primeira_ts'] or '—'} / "
        f"{amostras['ultima_ts'] or '—'}"
    )
    linhas.append("")
    linhas.append("## Metas")
    linhas.append("")

    tm = metas["tempo_morto"]
    linhas.append(f"### Tempo morto entre ordens (meta: < {META_MORTO_S} s)")
    linhas.append("")
    linhas.append(f"- **Resultado:** {resultado_txt(tm['ok'])}")
    if tm.get("motivo"):
        linhas.append(f"- **Motivo:** {tm['motivo']}")
    linhas.append(
        f"- **Pares medidos:** {tm['n']} · **Violações:** {tm['violacoes']} · "
        f"**Mediana:** {fmt_num(tm['mediana_s'], ' s')} · "
        f"**Média:** {fmt_num(tm['media_s'], ' s')} · "
        f"**Máximo:** {fmt_num(tm['max_s'], ' s')}"
    )
    if tm["pares"]:
        linhas.append("")
        linhas.append("| anterior | próxima | fechamento anterior | despacho próxima | gap (s) | viola |")
        linhas.append("|---|---|---|---|---|---|")
        for p in tm["pares"]:
            linhas.append(
                f"| {p['anterior']} | {p['proxima']} | {p['fechamento_anterior']} | "
                f"{p['despacho_proxima']} | {p['gap_s']} | {'sim' if p['viola'] else 'não'} |"
            )
    linhas.append(
        f"- **Excluídos por domingo:** {len(tm['excluidos_domingo'])} · "
        f"**Espera por nova ordem:** {len(tm['espera_nova_ordem'])}"
    )
    linhas.append("")

    op = metas["ordem_parada"]
    linhas.append(f"### Ordem parada sem aviso (meta: 0 violações > {META_INATIVIDADE_S} s, cobertura ≥ 80%)")
    linhas.append("")
    linhas.append(f"- **Resultado:** {resultado_txt(op['ok'])}")
    if op.get("motivo"):
        linhas.append(f"- **Motivo:** {op['motivo']}")
    linhas.append(f"- **Violações sem aviso:** {op['violacoes_sem_aviso']}")
    if op["ordens_paradas"]:
        linhas.append("")
        linhas.append("| order_id | projeto | max inativo (s) | amostras paradas | avisos emitidos |")
        linhas.append("|---|---|---|---|---|")
        for o in op["ordens_paradas"]:
            linhas.append(
                f"| {o['order_id']} | {o['projeto'] or '—'} | "
                f"{fmt_num(o['max_inativo_s'])} | {o['amostras_paradas']} | "
                f"{o['avisos_emitidos']} |"
            )
    linhas.append("")

    cu = metas["custo"]
    pct_teto = teto_mensal_pct(parse_iso(rel.get("gerado_em")) or agora_utc())
    linhas.append(
        f"### Custo médio por ordem dentro do teto "
        f"(meta: consumo ≤ orçamento; teto mensal {pct_teto} pp)"
    )
    linhas.append("")
    linhas.append(f"- **Resultado:** {resultado_txt(cu['ok'])}")
    if cu.get("motivo"):
        linhas.append(f"- **Motivo:** {cu['motivo']}")
    linhas.append(
        f"- **Cota:** início {fmt_num(cu['pp_inicio'], ' pp')} → fim "
        f"{fmt_num(cu['pp_fim'], ' pp')} · consumo {fmt_num(cu['consumo_pp'], ' pp')}"
    )
    linhas.append(
        f"- **Orçamento:** {fmt_num(cu['orcamento_pp'], ' pp')} em "
        f"{fmt_num(cu['dias_janela'])} dias · "
        f"{fmt_num(cu['dias_restantes_inicio'])} dias restantes no início · "
        f"média permitida {fmt_num(cu['media_permitida_pp_dia'], ' pp/dia')}"
    )
    linhas.append(
        f"- **Ordens concluídas:** {cu['ordens_concluidas']} · "
        f"**Custo médio:** {fmt_num(cu['custo_medio_pp_por_ordem'], ' pp/ordem')} · "
        f"**Teto médio:** {fmt_num(cu['teto_medio_pp_por_ordem'], ' pp/ordem')}"
    )
    linhas.append("")

    pa = metas["painel"]
    linhas.append(f"### Painel fresco em horário de fluxo (meta: 0 violações > {META_PAINEL_S} s, cobertura ≥ 80%)")
    linhas.append("")
    linhas.append(f"- **Resultado:** {resultado_txt(pa['ok'])}")
    if pa.get("motivo"):
        linhas.append(f"- **Motivo:** {pa['motivo']}")
    linhas.append(
        f"- **Violações:** {pa['violacoes']} · **Idade máxima:** "
        f"{fmt_num(pa['idade_max_s'], ' s')} · "
        f"**Amostras em fluxo:** {pa['amostras_em_fluxo']}"
    )
    linhas.append("")

    linhas.append("## Certificação (C2)")
    linhas.append("")
    fs = c2["fiscal_sem_achado"]
    linhas.append(f"### Fiscal sem_achado nas ordens fechadas")
    linhas.append("")
    linhas.append(f"- **Resultado:** {resultado_txt(fs['ok'])}")
    if fs.get("motivo"):
        linhas.append(f"- **Motivo:** {fs['motivo']}")
    linhas.append(
        f"- **Total:** {fs['total']} · sem_achado={fs['sem_achado']} "
        f"leve={fs['leve']} grave={fs['grave']} sem_veredito={fs['sem_veredito']}"
    )
    if fs["detalhes"]:
        linhas.append("")
        linhas.append("| order_id | gravidade | seq |")
        linhas.append("|---|---|---|")
        for d in fs["detalhes"]:
            linhas.append(
                f"| {d['order_id']} | {d['gravidade'] or 'sem_veredito'} | "
                f"{d['seq'] if d['seq'] is not None else '—'} |"
            )
    linhas.append("")

    dc = c2["docs_sem_contradicao"]
    linhas.append("### Docs sem contradição")
    linhas.append("")
    linhas.append(f"- **Resultado:** {resultado_txt(dc['ok'])}")
    for ch in dc["checagens"]:
        linhas.append(
            f"- `{ch['id']}`: {'OK' if ch['ok'] else 'FALHOU'} — {ch['evidencia']}"
        )
    linhas.append("")

    rd = c2["relatorio_no_diario"]
    linhas.append("### Relatório no diário")
    linhas.append("")
    linhas.append(f"- **Resultado:** {resultado_txt(rd['ok'])} — {rd['nota']}")
    linhas.append("")

    linhas.append("## Bloco para o diário")
    linhas.append("")
    bloco = (
        f"Eficiência Industries Flow — {janela['estado']} "
        f"({janela['inicio']} → {janela['medido_ate']}): veredito {rel['veredito']}. "
        f"{_resumo_meta_diario('tempo_morto', tm)}; "
        f"{_resumo_meta_diario('ordem_parada', op)}; "
        f"{_resumo_meta_diario('custo', cu)}; "
        f"{_resumo_meta_diario('painel', pa)}; "
        f"fiscal_sem_achado: {resultado_txt(fs['ok'])}; "
        f"docs_sem_contradicao: {resultado_txt(dc['ok'])}."
    )
    linhas.append(bloco)
    linhas.append("")

    linhas.append("## Não medido")
    linhas.append("")
    if rel["nao_medido"]:
        for item in rel["nao_medido"]:
            linhas.append(f"- {item}")
    else:
        linhas.append("- nada")
    linhas.append("")
    return "\n".join(linhas)


def escrever_saida(path: str, texto: str) -> None:
    pasta = os.path.dirname(os.path.abspath(path))
    if pasta:
        os.makedirs(pasta, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(texto)


# ---------------------------------------------------------------------------
# subcomandos
# ---------------------------------------------------------------------------


def resolver_now(args: argparse.Namespace) -> _dt.datetime | None:
    if getattr(args, "now", None):
        dt = parse_iso(args.now)
        if dt is None:
            print(f"erro: --now invalido: {args.now!r}", file=sys.stderr)
            return None
        return dt
    return agora_utc()


def cmd_abrir_semana(args: argparse.Namespace) -> int:
    try:
        dias = int(args.dias)
    except (TypeError, ValueError):
        print("erro: --dias deve ser inteiro >= 1", file=sys.stderr)
        return 2
    if dias < 1:
        print("erro: --dias deve ser inteiro >= 1", file=sys.stderr)
        return 2
    existente = carregar_semana(args.estado_dir)
    if existente is not None:
        semana = existente
    else:
        now_dt = resolver_now(args)
        if now_dt is None:
            return 1
        inicio = now_dt
        fim = inicio + _dt.timedelta(days=dias)
        semana = {
            "schema": 1,
            "inicio": iso_utc(inicio),
            "fim": iso_utc(fim),
            "dias": dias,
            "aberta_em": iso_utc(now_dt),
            "finalizado_em": None,
        }
        gravar_semana(args.estado_dir, semana)
    if args.json:
        print(json.dumps(semana, ensure_ascii=False))
    else:
        print(
            f"semana: inicio={semana['inicio']} fim={semana['fim']} "
            f"dias={semana['dias']} finalizado_em={semana['finalizado_em'] or '-'}"
        )
    return 0


def cmd_amostrar(args: argparse.Namespace) -> int:
    now_dt = resolver_now(args)
    if now_dt is None:
        return 1
    now_iso = iso_utc(now_dt)

    semana = carregar_semana(args.estado_dir)
    if semana is None:
        result = {"amostrado": False, "motivo": "sem semana aberta"}
        if args.json:
            print(json.dumps(result, ensure_ascii=False))
        else:
            print("amostrar: sem semana aberta")
        return 0
    if semana.get("finalizado_em"):
        result = {"amostrado": False, "motivo": "semana finalizada"}
        if args.json:
            print(json.dumps(result, ensure_ascii=False))
        else:
            print("amostrar: semana finalizada")
        return 0

    inicio = parse_iso(semana["inicio"])
    fim = parse_iso(semana["fim"])
    if now_dt < inicio:
        result = {"amostrado": False, "motivo": "antes do inicio"}
        if args.json:
            print(json.dumps(result, ensure_ascii=False))
        else:
            print("amostrar: antes do inicio")
        return 0

    if now_dt >= fim:
        rel = construir_relatorio(
            args,
            inicio=inicio,
            fim=fim,
            medido_ate=fim,
            estado="final",
            gerado_em=now_dt,
        )
        stamp = fim.astimezone(_dt.timezone.utc).strftime("%Y%m%d")
        md_path = os.path.join(args.estado_dir, f"relatorio-final-{stamp}.md")
        json_path = os.path.join(args.estado_dir, f"relatorio-final-{stamp}.json")
        md = render_markdown(rel)
        escrever_saida(md_path, md)
        escrever_saida(json_path, json.dumps(rel, ensure_ascii=False, indent=2) + "\n")
        semana["finalizado_em"] = now_iso
        gravar_semana(args.estado_dir, semana)
        if args.json:
            result = {
                "amostrado": False,
                "finalizado": True,
                "motivo": "semana finalizada",
                "relatorio_md": md_path,
                "relatorio_json": json_path,
            }
            print(json.dumps(result, ensure_ascii=False))
        else:
            print(md_path)
        return 0

    amostra = coletar_amostra(args, now_dt, now_iso)
    anexar_amostra(args.estado_dir, amostra)
    if args.json:
        print(json.dumps(amostra, ensure_ascii=False))
    else:
        painel = amostra["painel"]
        print(
            f"amostra {amostra['ts']} ordens={len(amostra['ordens'])} "
            f"painel_idade_s={painel['idade_s']} cota={amostra['cota']['percent']}"
        )
    return 0


def cmd_relatorio(args: argparse.Namespace) -> int:
    now_dt = resolver_now(args)
    if now_dt is None:
        return 1

    desde = args.desde
    ate = args.ate
    if (desde and not ate) or (ate and not desde):
        print("erro: --desde e --ate devem ser usados juntos", file=sys.stderr)
        return 2

    if desde and ate:
        inicio = parse_iso(desde)
        fim = parse_iso(ate)
        if inicio is None or fim is None:
            print("erro: --desde/--ate invalidos", file=sys.stderr)
            return 2
        if fim < inicio:
            print("erro: --ate anterior a --desde", file=sys.stderr)
            return 2
        medido_ate = fim
        estado = "avulsa"
    else:
        semana = carregar_semana(args.estado_dir)
        if semana is None:
            print("sem semana aberta", file=sys.stderr)
            return 2
        inicio = parse_iso(semana["inicio"])
        fim = parse_iso(semana["fim"])
        medido_ate = min(now_dt, fim)
        estado = "final" if (now_dt >= fim or semana.get("finalizado_em")) else "em_curso"

    rel = construir_relatorio(
        args,
        inicio=inicio,
        fim=fim,
        medido_ate=medido_ate,
        estado=estado,
        gerado_em=now_dt,
    )
    if args.json:
        saida = json.dumps(rel, ensure_ascii=False, indent=2)
    else:
        saida = render_markdown(rel)
    if args.saida:
        escrever_saida(args.saida, saida + ("\n" if not saida.endswith("\n") else ""))
    print(saida)
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    semana = carregar_semana(args.estado_dir)
    amostras = carregar_amostras(args.estado_dir)
    ultima_ts = None
    if amostras:
        dts = [
            parse_iso(s.get("ts")) for s in amostras
            if parse_iso(s.get("ts")) is not None
        ]
        if dts:
            ultima_ts = iso_utc(max(dts))

    ultimo_veredito = None
    relatorio_final = None
    if os.path.isdir(args.estado_dir):
        try:
            nomes = sorted(
                n for n in os.listdir(args.estado_dir)
                if n.startswith("relatorio-final-") and n.endswith(".json")
            )
        except OSError:
            nomes = []
        for nome in reversed(nomes):
            caminho = os.path.join(args.estado_dir, nome)
            try:
                with open(caminho, "r", encoding="utf-8", errors="replace") as fh:
                    obj = json.load(fh)
            except Exception:  # noqa: BLE001
                continue
            if isinstance(obj, dict):
                ultimo_veredito = obj.get("veredito")
                relatorio_final = caminho
                break

    obj = {
        "semana": (
            {
                "inicio": semana["inicio"],
                "fim": semana["fim"],
                "finalizado_em": semana["finalizado_em"],
            }
            if semana is not None
            else None
        ),
        "amostras": len(amostras),
        "ultima_ts": ultima_ts,
        "ultimo_veredito": ultimo_veredito,
        "relatorio_final": relatorio_final,
    }
    if args.json:
        print(json.dumps(obj, ensure_ascii=False))
    else:
        if semana is None:
            print("semana: sem semana aberta")
        else:
            print(
                f"semana: inicio={semana['inicio']} fim={semana['fim']} "
                f"finalizado_em={semana['finalizado_em'] or '-'}"
            )
        print(f"amostras: {len(amostras)} ultima_ts={ultima_ts or '-'}")
        print(f"ultimo_veredito: {ultimo_veredito or '-'}")
    return 0


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def adicionar_comuns(parser: argparse.ArgumentParser) -> None:
    d = argparse.SUPPRESS
    parser.add_argument("--log-fiscal", dest="log_fiscal", default=d)
    parser.add_argument("--stats", default=d)
    parser.add_argument("--sync-log", dest="sync_log", default=d)
    parser.add_argument("--opencode-db", dest="opencode_db", default=d)
    parser.add_argument("--estado-dir", dest="estado_dir", default=d)
    parser.add_argument("--docs-dir", dest="docs_dir", default=d)
    parser.add_argument("--now", default=d)
    parser.add_argument("--json", action="store_true", default=d)
    parser.add_argument("--dias", type=int, default=d)
    parser.add_argument("--saida", default=d)
    parser.add_argument("--desde", default=d)
    parser.add_argument("--ate", default=d)


def montar_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="certificacao_eficiencia.py",
        description="Certificacao de eficiencia do fluxo (Fase C, IF-20261224-004).",
    )
    adicionar_comuns(parser)
    sub = parser.add_subparsers(dest="comando", required=True)

    p_abrir = sub.add_parser("abrir-semana", help="abre a semana de medicao (idempotente)")
    adicionar_comuns(p_abrir)
    p_abrir.set_defaults(func=cmd_abrir_semana)

    p_amostrar = sub.add_parser("amostrar", help="coleta 1 amostra ou finaliza a semana")
    adicionar_comuns(p_amostrar)
    p_amostrar.set_defaults(func=cmd_amostrar)

    p_rel = sub.add_parser("relatorio", help="gera o relatorio de eficiencia (metas + C2)")
    adicionar_comuns(p_rel)
    p_rel.set_defaults(func=cmd_relatorio)

    p_status = sub.add_parser("status", help="estado da semana, amostras e ultimo veredito")
    adicionar_comuns(p_status)
    p_status.set_defaults(func=cmd_status)

    return parser


def aplicar_defaults(args: argparse.Namespace) -> None:
    def pega(nome: str, valor: Any) -> Any:
        if not hasattr(args, nome):
            setattr(args, nome, valor)
        return getattr(args, nome)

    pega("log_fiscal", PADRAO_LOG_FISCAL)
    pega("stats", PADRAO_STATS)
    pega("sync_log", PADRAO_SYNC_LOG)
    pega("opencode_db", PADRAO_OPENCODE_DB)
    pega("estado_dir", PADRAO_ESTADO_DIR)
    pega("docs_dir", PADRAO_DOCS_DIR)
    pega("now", None)
    pega("json", False)
    pega("dias", 7)
    pega("saida", None)
    pega("desde", None)
    pega("ate", None)


def _garantir_streams() -> None:
    # pythonw.exe nao tem console: stdout/stderr podem ser None.
    if sys.stdout is None:
        sys.stdout = open(os.devnull, "w", encoding="utf-8")
    if sys.stderr is None:
        sys.stderr = open(os.devnull, "w", encoding="utf-8")
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001
        pass


def main(argv: list[str] | None = None) -> int:
    _garantir_streams()
    try:
        args = montar_parser().parse_args(argv)
        aplicar_defaults(args)
        return int(args.func(args) or 0)
    except SystemExit:
        raise
    except Exception as exc:  # noqa: BLE001 - nunca traceback
        try:
            print(f"erro: {type(exc).__name__}: {exc}", file=sys.stderr)
        except Exception:  # noqa: BLE001
            pass
        return 1


if __name__ == "__main__":
    sys.exit(main())
