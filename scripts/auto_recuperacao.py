#!/usr/bin/env python3
"""Auto-recuperacao de bloqueios conhecidos (Fase B5, IF-20261224-003).

Deterministico, sem IA, sem rede externa: so probe local do gateway
(GET <base-url>/health) e subprocessos dos scripts oficiais.
Nao escreve no JSONL do Fiscal nem no registro da ponte.

Bloqueios conhecidos:
  sessao_parada  ordem aberta com run travado (ponte_api_perfil.py status --json)
  hermes_fora    GET /health falha e ha trabalho na fila (despachante status)
  agents_soul    sinal em <saida-dir>/sinais/agents_soul-<order>.json (sinalizar)
                 de ordem aberta

Subcomandos:
  detectar   [--json] [--now ISO] [--order IF-...]
  sinalizar  --tipo agents_soul --order IF-... [--perfil <perfil>] [--detalhe "<texto>"]
  executar   [--dry-run] [--json] [--now ISO] [--order IF-...] [--limite-min 20]

Exit:
  detectar   0 sempre (nunca grava)
  sinalizar  0 ok / 1 erro
  executar   0 nada a fazer / 2 agiu (ou agiria, no --dry-run) / 1 erro real
"""
from __future__ import annotations

import argparse
import datetime as _dt
import json
import os
import re
import shlex
import shutil
import sqlite3
import subprocess
import sys
import urllib.error
import urllib.request
from typing import Any

PERFIS = {
    "IF": "default",
    "P-03": "jessica-p03",
    "P-04": "techfinder-p04",
    "P-05": "painel-p05",
    "P-06": "ctm-p06",
    "P-07": "pdf-tts",
    "P-11": "matematico",
    "P-12": "filefuse",
    "P-13": "researcher",
    "P-16": "macrohard-p16",
    "P-17": "plusplus-p17",
}

PADRAO_LOG_FISCAL = r"C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl"
PADRAO_DESPACHANTE = r"C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py"
PADRAO_REGISTRO_PONTE = r"C:\MarlonScripts\2-Gestor\logs\ponte-registro.jsonl"
PADRAO_PONTE_SCRIPT = r"C:\MarlonScripts\2-Gestor\scripts\ponte_api_perfil.py"
PADRAO_CRON_SCRIPT = r"C:\MarlonScripts\2-Gestor\scripts\cron-disparar.py"
PADRAO_BASE_URL = "http://127.0.0.1:8642"
PADRAO_SAIDA_DIR = r"C:\MarlonScripts\2-Gestor\logs\auto-recuperacao"
PADRAO_JOURNAL = r"C:\MarlonScripts\2-Gestor\logs\auto-recuperacao.jsonl"
PADRAO_ESTADO = r"C:\MarlonScripts\2-Gestor\logs\auto-recuperacao-estado.json"

TETO_RETOMADAS_PADRAO = 2
COOLDOWN_MIN_PADRAO = 15.0
COOLDOWN_SESSAO_MIN = 60.0
LIMITE_MIN_PADRAO = 20.0
LIMITE_PRESO_MIN_PADRAO = 10.0
TIMEOUT_PADRAO = 5.0


class Erro(Exception):
    """Erro real: exit 1, sem traceback."""


# ---------------------------------------------------------------------------
# utilidades de tempo/texto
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


def sanitizar(texto: Any, limite: int = 300) -> str:
    s = str(texto or "")
    s = s.replace("\r", " ").replace("\n", " ")
    s = " ".join(s.split())
    return s[:limite]


def limite_txt(valor: float) -> str:
    if float(valor).is_integer():
        return str(int(valor))
    return str(valor)


def caminho_padrao_hermes_home() -> str:
    env = os.environ.get("HERMES_HOME")
    if env:
        return env
    local = os.environ.get("LOCALAPPDATA")
    if local:
        return os.path.join(local, "hermes")
    return os.path.join(os.path.expanduser("~"), "AppData", "Local", "hermes")


def split_comando(valor: str) -> list[str]:
    partes = shlex.split(valor, posix=False)
    saida: list[str] = []
    for p in partes:
        if len(p) >= 2 and p[0] == p[-1] and p[0] in ('"', "'"):
            p = p[1:-1]
        saida.append(p)
    return saida


def e_domingo_local(d: _dt.datetime) -> bool:
    try:
        from zoneinfo import ZoneInfo

        tz = ZoneInfo("America/Sao_Paulo")
    except Exception:  # noqa: BLE001 - Windows sem tzdata
        tz = _dt.timezone(_dt.timedelta(hours=-3))
    return d.astimezone(tz).weekday() == 6


def processo_vivo(pid: int | None) -> bool:
    if not pid or int(pid) <= 0:
        return False
    pid = int(pid)
    if os.name == "nt":
        try:
            import ctypes

            k32 = ctypes.windll.kernel32
            k32.OpenProcess.restype = ctypes.c_void_p
            k32.OpenProcess.argtypes = [ctypes.c_uint32, ctypes.c_int, ctypes.c_uint32]
            k32.GetExitCodeProcess.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_uint32)]
            k32.CloseHandle.argtypes = [ctypes.c_void_p]
            handle = k32.OpenProcess(0x1000, 0, pid)  # PROCESS_QUERY_LIMITED_INFORMATION
            if not handle:
                return False
            try:
                code = ctypes.c_uint32(0)
                if not k32.GetExitCodeProcess(handle, ctypes.byref(code)):
                    return False
                return int(code.value) == 259  # STILL_ACTIVE
            finally:
                k32.CloseHandle(handle)
        except Exception:  # noqa: BLE001
            return False
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except OSError:
        return False
    return True


def _pid_do_holder(holder: Any) -> int | None:
    m = re.search(r"pid=(\d+)", str(holder or ""))
    if not m:
        return None
    try:
        return int(m.group(1))
    except ValueError:
        return None


def ler_estado_hermes(hermes_home: str, now_dt: _dt.datetime) -> dict[str, Any]:
    """Leitura somente-leitura do state.db do Hermes (leases/sessions/admissions)."""
    base: dict[str, Any] = {
        "disponivel": False,
        "leases": [],
        "sessions": {},
        "unknown_admissions": [],
    }
    path = os.path.join(hermes_home, "state.db")
    if not os.path.isfile(path):
        return base
    now_ts = now_dt.timestamp()
    try:
        uri = "file:" + str(path).replace("\\", "/") + "?mode=ro"
        con = sqlite3.connect(uri, uri=True, timeout=5.0)
        con.row_factory = sqlite3.Row
        try:
            leases = [
                dict(r)
                for r in con.execute(
                    "SELECT conversation_id, holder, acquired_at, expires_at "
                    "FROM session_turn_leases WHERE expires_at > ?",
                    (now_ts,),
                ).fetchall()
            ]
            sessions: dict[str, dict[str, Any]] = {}
            for r in con.execute(
                "SELECT id, title, message_count, api_call_count, last_activity_at, "
                "archived, ended_at FROM sessions"
            ).fetchall():
                d = dict(r)
                sid = str(d.get("id"))
                sessions[sid] = d
            for sid in {str(x.get("conversation_id")) for x in leases}:
                row = con.execute(
                    "SELECT MAX(timestamp) AS ts FROM messages WHERE session_id = ?",
                    (sid,),
                ).fetchone()
                if sid in sessions and row is not None:
                    sessions[sid]["ultima_mensagem_em"] = row["ts"]
            unknown = [
                dict(r)
                for r in con.execute(
                    "SELECT seq, admission_id, target_session_id, owner_epoch, outcome "
                    "FROM session_admissions WHERE status = 'unknown' ORDER BY seq"
                ).fetchall()
            ]
        finally:
            con.close()
    except (sqlite3.Error, OSError):
        return base
    base.update(
        {
            "disponivel": True,
            "leases": leases,
            "sessions": sessions,
            "unknown_admissions": unknown,
        }
    )
    return base


# ---------------------------------------------------------------------------
# estado / journal
# ---------------------------------------------------------------------------


def carregar_estado(path: str) -> dict[str, Any]:
    base: dict[str, Any] = {"schema": 1, "ordens": {}, "bloqueios": {}}
    try:
        if not os.path.isfile(path):
            return base
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            obj = json.load(fh)
    except Exception:  # noqa: BLE001 - corrompido = vazio
        return base
    if not isinstance(obj, dict):
        return base
    if not isinstance(obj.get("ordens"), dict):
        obj["ordens"] = {}
    if not isinstance(obj.get("bloqueios"), dict):
        obj["bloqueios"] = {}
    obj.setdefault("schema", 1)
    return obj


def salvar_estado(path: str, estado: dict[str, Any], now_iso: str) -> None:
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    estado["schema"] = 1
    estado["atualizado_em"] = now_iso
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(estado, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    os.replace(tmp, path)


def anexar_journal(path: str, registros: list[dict[str, Any]]) -> None:
    if not registros:
        return
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "a", encoding="utf-8", newline="\n") as fh:
        for reg in registros:
            fh.write(json.dumps(reg, ensure_ascii=False) + "\n")


def entrada_journal(
    now_iso: str,
    *,
    tipo: str,
    order_id: str | None,
    projeto: str | None,
    acao: str,
    resultado: str,
    exit_code: int | None,
    arquivo: str | None,
    detalhe: str,
) -> dict[str, Any]:
    return {
        "ts": now_iso,
        "evento": "recuperacao",
        "tipo": tipo,
        "order_id": order_id,
        "projeto": projeto,
        "acao": acao,
        "resultado": resultado,
        "exit": exit_code,
        "arquivo": arquivo,
        "detalhe": detalhe,
    }


# ---------------------------------------------------------------------------
# leitura de fontes (somente leitura)
# ---------------------------------------------------------------------------


def _kwargs_sem_janela() -> dict[str, Any]:
    if os.name == "nt":
        return {"creationflags": subprocess.CREATE_NO_WINDOW}
    return {}


def rodar_cmd(argv: list[str], timeout: float = 120.0) -> tuple[int | None, str, str, str | None]:
    try:
        cp = subprocess.run(
            argv,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            shell=False,
            **_kwargs_sem_janela(),
        )
        return cp.returncode, cp.stdout or "", cp.stderr or "", None
    except (OSError, subprocess.TimeoutExpired) as exc:
        return None, "", "", f"{type(exc).__name__}: {exc}"


def ler_status_despachante(despachante: str) -> dict[str, Any]:
    code, out, err, exc = rodar_cmd([sys.executable, despachante, "status"])
    if exc or code != 0:
        return {}
    try:
        dados = json.loads(out)
    except ValueError:
        return {}
    return dados if isinstance(dados, dict) else {}


def ler_status_ponte(args: argparse.Namespace) -> list[dict[str, Any]]:
    argv = [
        sys.executable,
        args.ponte_script,
        "--base-url", args.base_url,
        "--registro", args.registro_ponte,
        "--hermes-home", args.hermes_home,
        "--limite-min", limite_txt(args.limite_min),
        "--timeout", limite_txt(args.timeout),
        "status",
        "--json",
    ]
    code, out, err, exc = rodar_cmd(argv)
    if exc or code != 0:
        return []
    try:
        dados = json.loads(out)
    except ValueError:
        return []
    if not isinstance(dados, list):
        return []
    return [x for x in dados if isinstance(x, dict)]


def probe_health(base_url: str, timeout: float) -> tuple[bool, str]:
    url = base_url.rstrip("/") + "/health"
    req = urllib.request.Request(url, headers={"Accept": "application/json"}, method="GET")
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        with opener.open(req, timeout=timeout) as resp:
            status = resp.status
            try:
                resp.read()
            except Exception:  # noqa: BLE001
                pass
    except urllib.error.HTTPError as exc:
        return False, f"HTTP {exc.code} em GET {url}"
    except urllib.error.URLError as exc:
        return False, f"falha de rede em GET {url}: {sanitizar(getattr(exc, 'reason', exc), 160)}"
    except (TimeoutError, OSError) as exc:
        return False, f"falha/timeout em GET {url}: {sanitizar(f'{type(exc).__name__}: {exc}', 160)}"
    if status != 200:
        return False, f"HTTP {status} em GET {url}"
    return True, ""


def ler_eventos_log(path: str) -> list[dict[str, Any]]:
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
                    ev = json.loads(s)
                except ValueError:
                    continue
                if isinstance(ev, dict):
                    eventos.append(ev)
    except OSError:
        return []
    return eventos


def info_registro_ponte(path: str, order_id: str) -> dict[str, Any]:
    if not os.path.isfile(path):
        return {}
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            linhas = fh.readlines()
    except OSError:
        return {}
    ultimo: dict[str, Any] = {}
    for linha in linhas:
        s = linha.strip()
        if not s:
            continue
        try:
            ev = json.loads(s)
        except ValueError:
            continue
        if not isinstance(ev, dict):
            continue
        if str(ev.get("order_id") or "") != order_id:
            continue
        if ev.get("evento") in ("despacho", "contingencia"):
            ultimo = ev
    return ultimo


# ---------------------------------------------------------------------------
# deteccao
# ---------------------------------------------------------------------------


def ordem_aberta(status: dict[str, Any], order_id: str) -> tuple[bool, dict[str, Any] | None]:
    for o in status.get("ordens") or []:
        if isinstance(o, dict) and str(o.get("order_id") or "") == order_id:
            aberta = bool(o.get("despachada")) and not bool(o.get("fechada"))
            return aberta, o
    return False, None


def ler_sinais_agents_soul(args: argparse.Namespace) -> list[dict[str, Any]]:
    pasta = os.path.join(args.saida_dir, "sinais")
    if not os.path.isdir(pasta):
        return []
    sinais: list[dict[str, Any]] = []
    try:
        nomes = sorted(os.listdir(pasta))
    except OSError:
        return []
    for nome in nomes:
        if not nome.startswith("agents_soul-") or not nome.endswith(".json"):
            continue
        caminho = os.path.join(pasta, nome)
        try:
            with open(caminho, "r", encoding="utf-8", errors="replace") as fh:
                dados = json.load(fh)
        except Exception:  # noqa: BLE001
            continue
        if not isinstance(dados, dict):
            continue
        order_id = str(dados.get("order_id") or nome[len("agents_soul-"):-len(".json")])
        if not order_id:
            continue
        sinais.append({
            "order_id": order_id,
            "perfil": dados.get("perfil") or None,
            "detalhe": str(dados.get("detalhe") or ""),
            "ts": str(dados.get("ts") or ""),
            "caminho": caminho,
        })
    return sinais


def _mapear_ordem_sessao(
    ponte_items: list[dict[str, Any]], session_id: str, status: dict[str, Any]
) -> tuple[str | None, str | None]:
    for item in ponte_items:
        if isinstance(item, dict) and str(item.get("session_id") or "") == session_id:
            oid = str(item.get("order_id") or "") or None
            projeto = item.get("projeto")
            if oid and not projeto:
                _, ordem = ordem_aberta(status, oid)
                projeto = (ordem or {}).get("projeto")
            return oid, projeto
    return None, None


def atualizar_snapshot_sessoes(
    estado: dict[str, Any], hermes_state: dict[str, Any], now_iso: str
) -> bool:
    """Atualiza snapshot de contadores por session_id; devolve True se mudou."""
    if not hermes_state.get("disponivel"):
        return False
    sessoes_st = estado.get("sessoes")
    if not isinstance(sessoes_st, dict):
        sessoes_st = {}
        estado["sessoes"] = sessoes_st
    sessoes = hermes_state.get("sessions") or {}
    lease_sids = {str(x.get("conversation_id")) for x in hermes_state.get("leases") or []}
    mudou = False
    for sid, sess in sessoes.items():
        if sid not in lease_sids and str(sess.get("title") or "") != "Gestor":
            continue
        if bool(sess.get("archived")) or sess.get("ended_at") is not None:
            continue
        novo = {
            "message_count": sess.get("message_count"),
            "api_call_count": sess.get("api_call_count"),
            "ultima_mensagem_em": sess.get("ultima_mensagem_em"),
            "visto_em": now_iso,
        }
        antigo = sessoes_st.get(sid)
        if not isinstance(antigo, dict) or any(
            antigo.get(k) != novo[k]
            for k in ("message_count", "api_call_count", "ultima_mensagem_em")
        ):
            mudou = True
        if not isinstance(antigo, dict):
            sessoes_st[sid] = novo
        else:
            antigo.update(
                {
                    "message_count": novo["message_count"],
                    "api_call_count": novo["api_call_count"],
                    "ultima_mensagem_em": novo["ultima_mensagem_em"],
                    "visto_em": now_iso,
                }
            )
    return mudou


def detectar_bloqueios(
    args: argparse.Namespace,
    *,
    status: dict[str, Any],
    ponte_items: list[dict[str, Any]],
    health_ok: bool,
    health_erro: str,
    hermes_state: dict[str, Any] | None = None,
    sess_snapshot: dict[str, Any] | None = None,
    now_dt: _dt.datetime | None = None,
) -> list[dict[str, Any]]:
    bloqueios: list[dict[str, Any]] = []
    filtro = (args.order or "").strip()
    if now_dt is None:
        now_dt = agora_utc()
    now_ts = now_dt.timestamp()
    hstate = hermes_state if isinstance(hermes_state, dict) else {}
    snapshot = sess_snapshot if isinstance(sess_snapshot, dict) else {}
    sessoes_h = hstate.get("sessions") if isinstance(hstate.get("sessions"), dict) else {}
    leases = hstate.get("leases") if isinstance(hstate.get("leases"), list) else []
    live_sids: set[str] = set()

    # 1) sessao_parada
    for item in ponte_items:
        if not item.get("travada"):
            continue
        oid = str(item.get("order_id") or "")
        if not oid:
            continue
        aberta, ordem = ordem_aberta(status, oid)
        if not aberta:
            continue
        if filtro and oid != filtro:
            continue
        projeto = (ordem or {}).get("projeto") or item.get("projeto")
        ev = (
            f"status={item.get('status')} inatividade_s={item.get('inatividade_s')} "
            f"perfil={item.get('perfil')} run_id={item.get('run_id')} "
            f"limite_min={limite_txt(args.limite_min)}"
        )
        bloqueios.append({
            "tipo": "sessao_parada",
            "order_id": oid,
            "projeto": projeto,
            "evidencia": ev,
            "_perfil": item.get("perfil"),
            "_run_id": item.get("run_id"),
            "_status_item": item,
        })

    # 2) hermes_fora
    em_execucao = status.get("em_execucao") or []
    proxima = status.get("proxima_aprovada")
    tem_trabalho = bool(em_execucao) or bool(proxima)
    if (not health_ok) and tem_trabalho:
        if not filtro:
            bloqueios.append({
                "tipo": "hermes_fora",
                "order_id": None,
                "projeto": None,
                "evidencia": health_erro or "GET /health falhou",
                "_erro": health_erro,
            })

    # 3) agents_soul
    vistos: set[str] = set()
    for sinal in ler_sinais_agents_soul(args):
        oid = sinal["order_id"]
        if oid in vistos:
            continue
        aberta, ordem = ordem_aberta(status, oid)
        if not aberta:
            continue
        if filtro and oid != filtro:
            continue
        vistos.add(oid)
        projeto = (ordem or {}).get("projeto")
        detalhe = sinal["detalhe"] or "sinal agents_soul"
        ev = detalhe
        if sinal.get("ts"):
            ev += f" (ts={sinal['ts']})"
        bloqueios.append({
            "tipo": "agents_soul",
            "order_id": oid,
            "projeto": projeto,
            "evidencia": ev,
            "_perfil": sinal.get("perfil"),
            "_detalhe": detalhe,
            "_ts": sinal.get("ts"),
        })

    # 4) sessao_presa: lease vivo (pid vivo) + contadores estaticos + mensagem velha
    limite_preso = float(getattr(args, "limite_preso_min", LIMITE_PRESO_MIN_PADRAO))
    for lease in leases:
        try:
            if float(lease.get("expires_at") or 0) <= now_ts:
                continue
        except (TypeError, ValueError):
            continue
        sid = str(lease.get("conversation_id") or "")
        holder = str(lease.get("holder") or "")
        if not sid:
            continue
        pid = _pid_do_holder(holder)
        if not processo_vivo(pid):
            continue
        live_sids.add(sid)
        sess = sessoes_h.get(sid)
        if not isinstance(sess, dict):
            continue
        if bool(sess.get("archived")) or sess.get("ended_at") is not None:
            continue
        prev = snapshot.get(sid)
        if not isinstance(prev, dict):
            continue
        if (
            prev.get("message_count") != sess.get("message_count")
            or prev.get("api_call_count") != sess.get("api_call_count")
        ):
            continue
        ult_msg = sess.get("ultima_mensagem_em")
        if ult_msg is None:
            continue
        try:
            idade_min = (now_ts - float(ult_msg)) / 60.0
        except (TypeError, ValueError):
            continue
        if idade_min <= limite_preso:
            continue
        oid, projeto = _mapear_ordem_sessao(ponte_items, sid, status)
        if filtro and oid != filtro:
            continue
        ev = (
            f"session_id={sid} holder={sanitizar(holder, 180)} "
            f"ultima_mensagem_ha_min={idade_min:.1f} "
            f"message_count={sess.get('message_count')} "
            f"api_call_count={sess.get('api_call_count')} "
            f"lease_expires_at={iso_utc(_dt.datetime.fromtimestamp(float(lease.get('expires_at')), _dt.timezone.utc))}"
        )
        bloqueios.append({
            "tipo": "sessao_presa",
            "order_id": oid,
            "projeto": projeto,
            "evidencia": ev,
            "_session_id": sid,
            "_holder": holder,
        })

    # 5) unknown_execution: admission status='unknown' em sessao relevante
    for adm in hstate.get("unknown_admissions") or []:
        sid = str(adm.get("target_session_id") or "")
        if not sid:
            continue
        sess = sessoes_h.get(sid)
        if not isinstance(sess, dict):
            continue
        if bool(sess.get("archived")) or sess.get("ended_at") is not None:
            continue
        relevante = (str(sess.get("title") or "") == "Gestor") or (sid in live_sids)
        if not relevante:
            continue
        oid, projeto = _mapear_ordem_sessao(ponte_items, sid, status)
        if filtro and oid != filtro:
            continue
        ev = (
            f"seq={adm.get('seq')} admission_id={adm.get('admission_id')} "
            f"target_session_id={sid} owner_epoch={adm.get('owner_epoch')}"
        )
        bloqueios.append({
            "tipo": "unknown_execution",
            "order_id": oid,
            "projeto": projeto,
            "evidencia": ev,
            "_session_id": sid,
        })
    return bloqueios


def bloqueio_publico(b: dict[str, Any]) -> dict[str, Any]:
    return {
        "tipo": b.get("tipo"),
        "order_id": b.get("order_id"),
        "projeto": b.get("projeto"),
        "evidencia": b.get("evidencia"),
    }


def coletar_contexto(args: argparse.Namespace) -> dict[str, Any]:
    status = ler_status_despachante(args.despachante_script)
    ponte_items = ler_status_ponte(args)
    health_ok, health_erro = probe_health(args.base_url, args.timeout)
    return {
        "status": status,
        "ponte_items": ponte_items,
        "health_ok": health_ok,
        "health_erro": health_erro,
        "eventos_fiscais": None,
        "registro_cache": {},
    }


# ---------------------------------------------------------------------------
# inventario e notas
# ---------------------------------------------------------------------------


def eventos_da_ordem(eventos: list[dict[str, Any]], order_id: str) -> list[dict[str, Any]]:
    return [ev for ev in eventos if str(ev.get("order_id") or "") == order_id]


def repos_do_despacho(eventos: list[dict[str, Any]], order_id: str) -> list[str]:
    despachos = [
        ev for ev in eventos
        if str(ev.get("order_id") or "") == order_id and ev.get("tipo") == "despacho"
    ]
    if not despachos:
        return []
    desp = despachos[-1]
    saida: list[str] = []
    for entry in desp.get("repos") or []:
        if isinstance(entry, dict):
            caminho = entry.get("caminho") or entry.get("path") or entry.get("repo")
            base = entry.get("base")
            if caminho:
                txt = str(caminho)
                if base:
                    txt += f" (base {base})"
                saida.append(txt)
        elif isinstance(entry, str) and entry:
            saida.append(entry)
    return saida


def _celula(valor: Any) -> str:
    s = sanitizar(valor, 120).replace("|", "/")
    return s if s else "-"


def montar_nota_retomada(
    args: argparse.Namespace,
    bloco: dict[str, Any],
    ctx: dict[str, Any],
    n: int,
    now_iso: str,
) -> str:
    tipo = str(bloco.get("tipo") or "")
    order_id = str(bloco.get("order_id") or "")
    projeto = bloco.get("projeto") or "-"
    status = ctx.get("status") or {}
    if ctx.get("eventos_fiscais") is None:
        ctx["eventos_fiscais"] = ler_eventos_log(args.log_fiscal)
    eventos = eventos_da_ordem(ctx["eventos_fiscais"], order_id)

    ordem_status: dict[str, Any] = {}
    for o in status.get("ordens") or []:
        if isinstance(o, dict) and str(o.get("order_id") or "") == order_id:
            ordem_status = o
            break
    em_exec = order_id in (status.get("em_execucao") or []) or ordem_status.get("estado") == "em_execucao"

    item_ponte: dict[str, Any] = {}
    for item in ctx.get("ponte_items") or []:
        if str(item.get("order_id") or "") == order_id:
            item_ponte = item
            break

    if order_id not in ctx["registro_cache"]:
        ctx["registro_cache"][order_id] = info_registro_ponte(args.registro_ponte, order_id)
    reg = ctx["registro_cache"][order_id]

    perfil = bloco.get("_perfil") or item_ponte.get("perfil") or reg.get("perfil") or ""
    if not perfil and projeto in PERFIS:
        perfil = PERFIS[projeto]
    run_id = item_ponte.get("run_id") or reg.get("run_id") or ""
    session_id = item_ponte.get("session_id") or reg.get("session_id") or ""

    linhas = [
        f"# Nota de retomada · {order_id} · #{n}",
        "",
        f"- **order_id:** {order_id}",
        f"- **projeto:** {projeto}",
        f"- **perfil:** {perfil or 'nao identificado'}",
        f"- **tipo do bloqueio:** {tipo}",
        f"- **gerado em:** {now_iso}",
        f"- **run_id:** {run_id or 'nao registrado'}",
        f"- **session_id:** {session_id or 'nao registrado'}",
        (
            f"- **estado no despachante:** estado={ordem_status.get('estado') or 'desconhecido'} "
            f"em_execucao={'sim' if em_exec else 'nao'} "
            f"despachada={'sim' if ordem_status.get('despachada') else 'nao'} "
            f"fechada={'sim' if ordem_status.get('fechada') else 'nao'}"
        ),
    ]

    repos = repos_do_despacho(ctx["eventos_fiscais"], order_id)
    if repos:
        linhas.append("- **repos/bases:**")
        for r in repos:
            linhas.append(f"  - `{r}`")
    else:
        linhas.append("- **repos/bases:** nao declarados no evento despacho do log")

    linhas.extend([
        "",
        "## Ultimos 10 eventos da ordem no log do Fiscal",
        "",
        "| seq | tipo | resultado | ts |",
        "|---|---|---|---|",
    ])
    ultimos = eventos[-10:]
    for ev in ultimos:
        linhas.append(
            f"| {ev.get('seq', '-')} | {_celula(ev.get('tipo'))} | "
            f"{_celula(ev.get('resultado'))} | {_celula(ev.get('ts'))} |"
        )
    if not ultimos:
        linhas.append("| - | - | sem eventos da ordem | - |")

    presentes = {}
    for tipo_ev in ("brief", "relato", "fechamento"):
        encontrados = [ev for ev in eventos if ev.get("tipo") == tipo_ev]
        if encontrados:
            ult = encontrados[-1]
            presentes[tipo_ev] = f"presente (seq {ult.get('seq', '-')}, ts {ult.get('ts', '-')})"
        else:
            presentes[tipo_ev] = "ausente"

    linhas.extend([
        "",
        "## O que ja existe",
        "",
        f"- brief: {presentes['brief']}",
        f"- relato: {presentes['relato']}",
        f"- fechamento: {presentes['fechamento']}",
        "",
        "## Instrucao desta retomada",
        "",
    ])
    if tipo == "sessao_parada":
        linhas.extend([
            "- não reenvie a ordem; continue do inventário.",
            "- O run anterior e parado pela ponte; esta sessao nova assume a mesma ordem no mesmo perfil.",
            "- Leia o inventario, retome do ultimo evento e feche com relato curto.",
        ])
    elif tipo == "agents_soul":
        linhas.extend([
            "- Solução conhecida (regras 14/15): edição de AGENTS.md/SOUL.md de perfil é só via OpenCode delegado pelo gestor: brief com o texto literal, arquivo no caminho do perfil fora de repo git, brief commitado no 2-Gestor com trailer `Ordem: " + order_id + "`.",
            "- Não use a ferramenta do Hermes nesses arquivos (não use a ferramenta do Hermes para editar AGENTS.md/SOUL.md).",
            "- não reenvie a ordem; continue do inventário.",
        ])
    else:
        linhas.append("- não reenvie a ordem; continue do inventário.")

    linhas.extend(["", f"Ordem: {order_id}", ""])
    return "\n".join(linhas)


def montar_escalacao(
    bloco: dict[str, Any],
    acoes: list[dict[str, Any]],
    *,
    now_iso: str,
    escalacao_path: str,
    escalacao_existia: bool = False,
) -> str:
    tipo = str(bloco.get("tipo") or "")
    order_id = bloco.get("order_id")
    projeto = bloco.get("projeto")
    alvo = order_id or "global"
    linhas = [
        f"# Escalação ao MegaMan · {tipo} · {alvo}",
        "",
        f"- **order_id:** {order_id if order_id else 'global (null)'}",
        f"- **projeto:** {projeto if projeto else '-'}",
        f"- **tipo do bloqueio:** {tipo}",
        f"- **alvo:** {alvo}",
        f"- **gerado em:** {now_iso}",
        f"- **evidencia medida:** {sanitizar(bloco.get('evidencia'), 500)}",
        "",
        "## O que o playbook fez (acoes e exit codes)",
        "",
        f"- escalacao gravada em `{escalacao_path}`" + (" (arquivo ja existia)" if escalacao_existia else ""),
    ]
    if not acoes:
        linhas.append("- nenhuma acao adicional (cooldown/teto)")
    for a in acoes:
        ex = a.get("exit")
        ex_txt = "-" if ex is None else str(ex)
        linhas.append(
            f"- acao={a.get('acao')} resultado={a.get('resultado')} exit={ex_txt} "
            f"arquivo={a.get('arquivo') or '-'} detalhe={sanitizar(a.get('detalhe'), 500) or '-'}"
        )
    linhas.extend([
        "",
        "## O que se pede ao MegaMan (decisao)",
        "",
    ])
    if tipo == "hermes_fora":
        linhas.append(
            "- O gateway local do Hermes nao respondeu em GET /health e ha fila com trabalho. "
            "Decidir se reinicia/verifica o gateway ou confirma a indisponibilidade; o playbook "
            "tentou o caminho alternativo pelo cron local e nao pausou o projeto."
        )
    elif tipo == "sessao_parada":
        linhas.append(
            "- A ordem tem run aberto travado na ponte e a retomada automatica foi tentada ou "
            "esta no teto. Decidir se ha intervencao manual; o playbook nao reenvia a ordem."
        )
    elif tipo == "sessao_presa":
        linhas.append(
            "- A sessao tem lease vivo (renovado) mas os contadores nao mudam e a ultima "
            "mensagem e antiga. O playbook nao mata processo nem reenvia ordem. Decidir a "
            "intervencao manual na sessao."
        )
    elif tipo == "unknown_execution":
        linhas.extend(
            [
                "- Ha admission com status='unknown' (409 unknown_execution) bloqueando novos "
                "runs da sessao. O playbook nao mata sessao, nao escreve no state.db e nao "
                "reenvia ordem.",
                "- A saida `/discard` na sessao e decisao do MegaMan — nao fazer sozinho.",
            ]
        )
    elif tipo == "agents_soul":
        linhas.append(
            "- A ordem bateu no bloqueio conhecido de AGENTS.md/SOUL.md. Decidir a delegacao "
            "da edicao pelo caminho permitido (OpenCode via brief) ou workaround."
        )
    else:
        linhas.append(
            "- Bloqueio conhecido reportado pelo vigia; decidir a intervencao manual. "
            "O playbook nao mata sessao nem reenvia ordem."
        )
    if tipo == "agents_soul":
        linhas.extend([
            "",
            "## Solucao conhecida (regras 14/15)",
            "",
            "- Edicao de AGENTS.md/SOUL.md de perfil so via OpenCode delegado pelo gestor: "
            "brief com o texto literal, arquivo no caminho do perfil fora de repo git, brief "
            "commitado no 2-Gestor com trailer `Ordem: <order_id>`.",
            "- Nunca editar esses arquivos pela ferramenta do Hermes Agent.",
        ])
    texto_acoes = " ".join(str(a.get("detalhe") or "") for a in acoes)
    if "teto de retomadas atingido — decisão do MegaMan" in texto_acoes:
        linhas.extend(["", "- **teto de retomadas atingido — decisão do MegaMan**"])
    if any(a.get("exit") == 2 for a in acoes) and tipo != "hermes_fora":
        linhas.extend([
            "",
            "- Atencao: a ponte recusou/skipou a retomada (exit 2 — teto de contingencias ou "
            "recusa); o playbook nao insiste.",
        ])
    linhas.append("")
    return "\n".join(linhas)


# ---------------------------------------------------------------------------
# acoes do playbook
# ---------------------------------------------------------------------------


def em_cooldown(bstate: Any, now_dt: _dt.datetime, cooldown_min: float) -> bool:
    if not isinstance(bstate, dict):
        return False
    if cooldown_min is None or float(cooldown_min) <= 0:
        return False
    dt = parse_iso(bstate.get("ultima_acao"))
    if dt is None:
        return False
    delta = (now_dt - dt).total_seconds()
    return 0 <= delta < float(cooldown_min) * 60.0


def spawn_destacado(argv: list[str]) -> tuple[int | None, str | None]:
    argv = list(argv)
    if argv and not os.path.exists(argv[0]):
        achado = shutil.which(argv[0])
        if achado:
            argv[0] = achado
    kwargs: dict[str, Any] = {
        "stdin": subprocess.DEVNULL,
        "stdout": subprocess.DEVNULL,
        "stderr": subprocess.DEVNULL,
        "shell": False,
    }
    if os.name == "nt":
        kwargs["creationflags"] = subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
    else:
        kwargs["start_new_session"] = True
    try:
        proc = subprocess.Popen(argv, **kwargs)
        return proc.pid, None
    except OSError as exc:
        return None, f"{type(exc).__name__}: {exc}"


def _linha_saida(stdout: str, stderr: str, limite: int = 400) -> str:
    for texto in (stdout, stderr):
        for linha in (texto or "").splitlines():
            s = sanitizar(linha, limite)
            if s:
                return s
    return ""


def _acoes_rio(args: argparse.Namespace, tipo: str, *, dry_run: bool) -> dict[str, Any]:
    if dry_run:
        if tipo == "hermes_fora":
            return {
                "acao": "rio", "resultado": "dry-run", "exit": None, "arquivo": None,
                "detalhe": f"executaria {args.cron_script} (regra do rio por CLI local)",
            }
        return {
            "acao": "rio", "resultado": "dry-run", "exit": None, "arquivo": None,
            "detalhe": f"executaria despachante ociosidade --json --limite-min 0",
        }

    if tipo == "hermes_fora":
        code, out, err, exc = rodar_cmd([sys.executable, args.cron_script])
        if exc:
            return {
                "acao": "rio", "resultado": "erro-cron", "exit": code, "arquivo": None,
                "detalhe": sanitizar(exc, 400),
            }
        linha = _linha_saida(out, err)
        return {
            "acao": "rio",
            "resultado": f"cron-exit-{code}",
            "exit": code,
            "arquivo": None,
            "detalhe": linha or f"cron saiu {code}",
        }

    code, out, err, exc = rodar_cmd(
        [sys.executable, args.despachante_script, "ociosidade", "--json", "--limite-min", "0"]
    )
    if exc:
        return {
            "acao": "rio", "resultado": "erro-ociosidade", "exit": code, "arquivo": None,
            "detalhe": sanitizar(exc, 400),
        }
    resumo = ""
    try:
        dados = json.loads(out)
        if isinstance(dados, dict):
            prox = dados.get("proxima")
            if isinstance(prox, dict):
                prox_txt = f"{prox.get('order_id')} ({prox.get('projeto')})"
            else:
                prox_txt = "null"
            exec_txt = ",".join(str(x) for x in (dados.get("em_execucao") or [])) or "[]"
            resumo = (
                f"proxima={prox_txt} em_execucao={exec_txt} "
                f"pausa={bool(dados.get('pausa'))}"
            )
    except ValueError:
        resumo = ""
    if not resumo:
        resumo = _linha_saida(out, err) or f"ociosidade saiu {code}"
    return {
        "acao": "rio",
        "resultado": "ociosidade",
        "exit": code,
        "arquivo": None,
        "detalhe": resumo,
    }


def _salvar_estado_ordem(estado: dict[str, Any], order_id: str, n: int, now_iso: str) -> None:
    ordens = estado.setdefault("ordens", {})
    if not isinstance(ordens, dict):
        ordens = {}
        estado["ordens"] = ordens
    ordens[order_id] = {"retomadas": n, "ultima_retomada": now_iso}


def processar_retomada(
    args: argparse.Namespace,
    bloco: dict[str, Any],
    ctx: dict[str, Any],
    estado: dict[str, Any],
    *,
    now_iso: str,
    dry_run: bool,
) -> dict[str, Any]:
    tipo = str(bloco.get("tipo") or "")
    order_id = str(bloco.get("order_id") or "")
    projeto = bloco.get("projeto")
    ordens = estado.setdefault("ordens", {})
    if not isinstance(ordens, dict):
        ordens = {}
        estado["ordens"] = ordens
    st_ordem = ordens.get(order_id) if isinstance(ordens.get(order_id), dict) else {}
    try:
        retomadas = int(st_ordem.get("retomadas", 0))
    except (TypeError, ValueError):
        retomadas = 0
    n = retomadas + 1
    if retomadas >= int(args.max_retomadas):
        return {
            "acao": "skip",
            "resultado": "teto-retomadas",
            "exit": None,
            "arquivo": None,
            "detalhe": "teto de retomadas atingido — decisão do MegaMan",
        }

    nota_path = os.path.join(args.saida_dir, f"retomada-{order_id}-{n}.md")
    nota_txt = montar_nota_retomada(args, bloco, ctx, n, now_iso)
    if dry_run:
        metodo = "contingencia" if tipo == "sessao_parada" else "verificar-run-ponte"
        if tipo == "agents_soul":
            tem_run = any(str(i.get("order_id") or "") == order_id for i in ctx.get("ponte_items") or [])
            metodo = "contingencia" if tem_run else "hermes-cli"
        return {
            "acao": "retomada",
            "resultado": "dry-run",
            "exit": None,
            "arquivo": nota_path,
            "detalhe": f"escreveria a nota e retomaria via {metodo}",
        }

    os.makedirs(os.path.dirname(os.path.abspath(nota_path)), exist_ok=True)
    with open(nota_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(nota_txt)

    tem_run_ponte = any(
        str(i.get("order_id") or "") == order_id for i in ctx.get("ponte_items") or []
    )
    usar_contingencia = (tipo == "sessao_parada") or (tipo == "agents_soul" and tem_run_ponte)

    if usar_contingencia:
        if tipo == "sessao_parada":
            motivo = (
                "auto-recuperacao: sessao parada (inatividade >= "
                f"{limite_txt(args.limite_min)} min)"
            )
        else:
            motivo = "auto-recuperacao: agents_soul (bloqueio AGENTS/SOUL)"
        argv = [
            sys.executable,
            args.ponte_script,
            "--base-url", args.base_url,
            "--registro", args.registro_ponte,
            "--hermes-home", args.hermes_home,
            "--limite-min", limite_txt(args.limite_min),
            "--timeout", limite_txt(args.timeout),
            "contingencia",
            "--order", order_id,
            "--arquivo", nota_path,
            "--motivo", motivo,
            "--limite-min", limite_txt(args.limite_min),
            "--json",
        ]
        code, out, err, exc = rodar_cmd(argv)
        if exc:
            code = 1
            detalhe = sanitizar(exc, 400)
        else:
            detalhe = _linha_saida(out, err) or f"contingencia saiu {code}"
        if code == 0:
            resultado = "ok"
        elif code == 2:
            resultado = "skip-teto"
            if "teto" not in detalhe.lower():
                detalhe = "teto/recusa da ponte: " + detalhe
        else:
            resultado = "erro"
        # Toda tentativa conta para o teto (nao insiste em loop infinito).
        _salvar_estado_ordem(estado, order_id, n, now_iso)
        return {
            "acao": "retomada",
            "resultado": resultado,
            "exit": code,
            "arquivo": nota_path,
            "detalhe": detalhe,
        }

    # agents_soul sem run aberto na ponte: sessao nova por CLI local, destacada
    perfil = bloco.get("_perfil") or (PERFIS.get(str(projeto or "")))
    if not perfil:
        return {
            "acao": "retomada",
            "resultado": "erro-sem-perfil",
            "exit": None,
            "arquivo": nota_path,
            "detalhe": f"perfil nao identificado para projeto={projeto!r}",
        }
    argv = split_comando(args.hermes_cmd) + ["-p", perfil, "-z", nota_txt]
    pid, exc = spawn_destacado(argv)
    if exc:
        return {
            "acao": "retomada",
            "resultado": "erro-spawn",
            "exit": 1,
            "arquivo": nota_path,
            "detalhe": sanitizar(exc, 400),
        }
    _salvar_estado_ordem(estado, order_id, n, now_iso)
    return {
        "acao": "retomada",
        "resultado": "ok",
        "exit": 0,
        "arquivo": nota_path,
        "detalhe": f"pid={pid} perfil={perfil} hermes -p {perfil} -z <nota>",
    }


def processar_bloqueio(
    args: argparse.Namespace,
    bloco: dict[str, Any],
    ctx: dict[str, Any],
    estado: dict[str, Any],
    *,
    now_dt: _dt.datetime,
    now_iso: str,
    dry_run: bool,
) -> tuple[list[dict[str, Any]], bool]:
    tipo = str(bloco.get("tipo") or "")
    order_id = bloco.get("order_id")
    projeto = bloco.get("projeto")
    alvo = str(order_id) if order_id else "global"
    tipos_sessao = ("sessao_presa", "unknown_execution")
    session_id = str(bloco.get("_session_id") or "")
    if tipo in tipos_sessao and session_id:
        chave = f"{tipo}|{session_id}"
        alvo_arquivo = session_id
    else:
        chave = f"{tipo}|{alvo}"
        alvo_arquivo = alvo
    cooldown_min = float(args.cooldown_min)
    if tipo in tipos_sessao:
        cooldown_min = max(cooldown_min, COOLDOWN_SESSAO_MIN)

    bloqueios_st = estado.setdefault("bloqueios", {})
    if not isinstance(bloqueios_st, dict):
        bloqueios_st = {}
        estado["bloqueios"] = bloqueios_st
    bstate = bloqueios_st.get(chave)
    if em_cooldown(bstate, now_dt, cooldown_min):
        detalhe = f"cooldown ativo ({limite_txt(cooldown_min)} min) para {chave}"
        rec = entrada_journal(
            now_iso,
            tipo=tipo,
            order_id=order_id,
            projeto=projeto,
            acao="skip",
            resultado="cooldown",
            exit_code=None,
            arquivo=(bstate or {}).get("escalacao"),
            detalhe=detalhe,
        )
        return [rec], False

    sub_acoes: list[dict[str, Any]] = []

    if tipo in tipos_sessao:
        # Vigia de sessao: so escala ao MegaMan; nao mata, nao reenvia, nao roda o rio.
        pass
    else:
        # b) regra do rio
        sub_acoes.append(_acoes_rio(args, tipo, dry_run=dry_run))

        # c) retomada em sessao nova com inventario
        if tipo in ("sessao_parada", "agents_soul") and order_id:
            sub_acoes.append(
                processar_retomada(
                    args, bloco, ctx, estado, now_iso=now_iso, dry_run=dry_run
                )
            )

    stamp = now_dt.astimezone(_dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    escalacao_path = os.path.join(args.saida_dir, f"escalacao-{tipo}-{alvo_arquivo}-{stamp}.md")

    if not dry_run:
        os.makedirs(os.path.dirname(os.path.abspath(escalacao_path)), exist_ok=True)
        existia = os.path.exists(escalacao_path)
        texto = montar_escalacao(
            bloco,
            sub_acoes,
            now_iso=now_iso,
            escalacao_path=escalacao_path,
            escalacao_existia=existia,
        )
        with open(escalacao_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(texto)
        resumo = "+".join(
            [f"{a.get('acao')}:{a.get('resultado')}" for a in sub_acoes]
        ) or "escalacao"
        bloqueios_st[chave] = {
            "ultima_acao": now_iso,
            "escalacao": escalacao_path,
            "resultado": resumo,
        }
    else:
        escalacao_path_val = escalacao_path
        escalacao_path = escalacao_path_val

    saida_acoes: list[dict[str, Any]] = []
    saida_acoes.append(
        entrada_journal(
            now_iso,
            tipo=tipo,
            order_id=order_id,
            projeto=projeto,
            acao="escalacao",
            resultado="dry-run" if dry_run else "escrita",
            exit_code=None,
            arquivo=escalacao_path,
            detalhe="escalacao ao MegaMan",
        )
    )
    for a in sub_acoes:
        saida_acoes.append(
            entrada_journal(
                now_iso,
                tipo=tipo,
                order_id=order_id,
                projeto=projeto,
                acao=str(a.get("acao")),
                resultado=str(a.get("resultado")),
                exit_code=a.get("exit"),
                arquivo=a.get("arquivo"),
                detalhe=str(a.get("detalhe") or ""),
            )
        )
    return saida_acoes, True


# ---------------------------------------------------------------------------
# subcomandos
# ---------------------------------------------------------------------------


def cmd_detectar(args: argparse.Namespace) -> int:
    if args.now:
        now_dt = parse_iso(args.now)
        if now_dt is None:
            print(f"erro: --now invalido: {args.now!r}", file=sys.stderr)
            return 1
    else:
        now_dt = agora_utc()
    estado = carregar_estado(args.estado)
    hstate = ler_estado_hermes(args.hermes_home, now_dt)
    ctx = coletar_contexto(args)
    bloqueios = detectar_bloqueios(
        args,
        status=ctx["status"],
        ponte_items=ctx["ponte_items"],
        health_ok=ctx["health_ok"],
        health_erro=ctx["health_erro"],
        hermes_state=hstate,
        sess_snapshot=estado.get("sessoes"),
        now_dt=now_dt,
    )
    publicos = [bloqueio_publico(b) for b in bloqueios]
    if args.json:
        print(json.dumps({"bloqueios": publicos}, ensure_ascii=False))
    else:
        if not publicos:
            print("sem bloqueios")
        else:
            for b in publicos:
                print(
                    f"tipo={b['tipo']} order_id={b['order_id']} "
                    f"projeto={b['projeto']} evidencia={b['evidencia']}"
                )
    return 0


def cmd_sinalizar(args: argparse.Namespace) -> int:
    tipo = (args.tipo or "").strip()
    order_id = (args.order or "").strip()
    if tipo != "agents_soul":
        print("erro: --tipo deve ser agents_soul", file=sys.stderr)
        return 1
    if not order_id:
        print("erro: --order obrigatorio", file=sys.stderr)
        return 1
    if args.now:
        now_dt = parse_iso(args.now)
        if now_dt is None:
            print(f"erro: --now invalido: {args.now!r}", file=sys.stderr)
            return 1
    else:
        now_dt = agora_utc()
    now_iso = iso_utc(now_dt)
    pasta = os.path.join(args.saida_dir, "sinais")
    os.makedirs(pasta, exist_ok=True)
    caminho = os.path.join(pasta, f"agents_soul-{order_id}.json")
    sinal = {
        "tipo": "agents_soul",
        "order_id": order_id,
        "perfil": args.perfil if getattr(args, "perfil", None) else None,
        "detalhe": args.detalhe or "",
        "ts": now_iso,
    }
    with open(caminho, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(sinal, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    print(f"sinal ok {caminho}")
    return 0


def cmd_executar(args: argparse.Namespace) -> int:
    if args.now:
        now_dt = parse_iso(args.now)
        if now_dt is None:
            print(f"erro: --now invalido: {args.now!r}", file=sys.stderr)
            return 1
    else:
        now_dt = agora_utc()
    now_iso = iso_utc(now_dt)

    # Regra 6: domingo local nada roda.
    if e_domingo_local(now_dt):
        return 0

    ctx = coletar_contexto(args)
    estado = carregar_estado(args.estado)
    hstate = ler_estado_hermes(args.hermes_home, now_dt)
    bloqueios = detectar_bloqueios(
        args,
        status=ctx["status"],
        ponte_items=ctx["ponte_items"],
        health_ok=ctx["health_ok"],
        health_erro=ctx["health_erro"],
        hermes_state=hstate,
        sess_snapshot=estado.get("sessoes"),
        now_dt=now_dt,
    )
    mudou_snap = False
    if not args.dry_run:
        mudou_snap = atualizar_snapshot_sessoes(estado, hstate, now_iso)
    if not bloqueios:
        if not args.dry_run and mudou_snap:
            salvar_estado(args.estado, estado, now_iso)
        return 0

    todas_acoes: list[dict[str, Any]] = []
    agiu = False
    modificou_estado = False

    for bloco in bloqueios:
        acoes, agiu_bloco = processar_bloqueio(
            args,
            bloco,
            ctx,
            estado,
            now_dt=now_dt,
            now_iso=now_iso,
            dry_run=args.dry_run,
        )
        todas_acoes.extend(acoes)
        if agiu_bloco:
            agiu = True
            modificou_estado = True

    if not args.dry_run:
        if modificou_estado or mudou_snap:
            salvar_estado(args.estado, estado, now_iso)
        anexar_journal(args.journal, todas_acoes)

    if args.json:
        print(
            json.dumps(
                {
                    "dry_run": bool(args.dry_run),
                    "bloqueios": [bloqueio_publico(b) for b in bloqueios],
                    "acoes": todas_acoes,
                },
                ensure_ascii=False,
            )
        )
    else:
        prefixo = "dry-run: " if args.dry_run else ""
        for a in todas_acoes:
            print(
                f"{prefixo}{a.get('tipo')} {a.get('order_id') or 'global'} "
                f"{a.get('acao')} {a.get('resultado')} exit={a.get('exit')}"
            )
    return 2 if agiu else 0


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def adicionar_comuns(parser: argparse.ArgumentParser) -> None:
    d = argparse.SUPPRESS
    parser.add_argument("--log-fiscal", dest="log_fiscal", default=d)
    parser.add_argument("--despachante-script", dest="despachante_script", default=d)
    parser.add_argument("--registro-ponte", dest="registro_ponte", default=d)
    parser.add_argument("--ponte-script", dest="ponte_script", default=d)
    parser.add_argument("--cron-script", dest="cron_script", default=d)
    parser.add_argument("--base-url", dest="base_url", default=d)
    parser.add_argument("--hermes-home", dest="hermes_home", default=d)
    parser.add_argument("--hermes-cmd", dest="hermes_cmd", default=d)
    parser.add_argument("--saida-dir", dest="saida_dir", default=d)
    parser.add_argument("--journal", dest="journal", default=d)
    parser.add_argument("--estado", dest="estado", default=d)
    parser.add_argument("--cooldown-min", dest="cooldown_min", type=float, default=d)
    parser.add_argument("--max-retomadas", dest="max_retomadas", type=int, default=d)
    parser.add_argument("--timeout", dest="timeout", type=float, default=d)
    parser.add_argument("--limite-min", dest="limite_min", type=float, default=d)
    parser.add_argument("--limite-preso-min", dest="limite_preso_min", type=float, default=d)
    parser.add_argument("--now", default=d)
    parser.add_argument("--json", action="store_true", default=d)
    parser.add_argument("--order", default=d)


def montar_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="auto_recuperacao.py",
        description="Auto-recuperacao de bloqueios conhecidos (Fase B5).",
    )
    adicionar_comuns(parser)
    sub = parser.add_subparsers(dest="comando", required=True)

    p_det = sub.add_parser("detectar", help="detecta bloqueios conhecidos (somente leitura)")
    adicionar_comuns(p_det)
    p_det.set_defaults(func=cmd_detectar)

    p_sin = sub.add_parser("sinalizar", help="grava sinal agents_soul de uma ordem")
    adicionar_comuns(p_sin)
    p_sin.add_argument("--tipo", required=True)
    p_sin.add_argument("--perfil")
    p_sin.add_argument("--detalhe", default="")
    p_sin.set_defaults(func=cmd_sinalizar)

    p_exec = sub.add_parser("executar", help="executa o playbook dos bloqueios detectados")
    adicionar_comuns(p_exec)
    p_exec.add_argument("--dry-run", action="store_true", default=argparse.SUPPRESS)
    p_exec.set_defaults(func=cmd_executar)

    return parser


def aplicar_defaults(args: argparse.Namespace) -> None:
    def pega(nome: str, valor: Any) -> Any:
        if not hasattr(args, nome):
            setattr(args, nome, valor)
        return getattr(args, nome)

    pega("log_fiscal", PADRAO_LOG_FISCAL)
    pega("despachante_script", PADRAO_DESPACHANTE)
    pega("registro_ponte", PADRAO_REGISTRO_PONTE)
    pega("ponte_script", PADRAO_PONTE_SCRIPT)
    pega("cron_script", PADRAO_CRON_SCRIPT)
    pega("base_url", PADRAO_BASE_URL)
    pega("hermes_home", caminho_padrao_hermes_home())
    pega("hermes_cmd", "hermes")
    pega("saida_dir", PADRAO_SAIDA_DIR)
    pega("journal", PADRAO_JOURNAL)
    pega("estado", PADRAO_ESTADO)
    pega("cooldown_min", COOLDOWN_MIN_PADRAO)
    pega("max_retomadas", TETO_RETOMADAS_PADRAO)
    pega("timeout", TIMEOUT_PADRAO)
    pega("limite_min", LIMITE_MIN_PADRAO)
    pega("limite_preso_min", LIMITE_PRESO_MIN_PADRAO)
    pega("now", None)
    pega("json", False)
    pega("order", None)
    pega("dry_run", False)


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
