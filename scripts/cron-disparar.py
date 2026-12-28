#!/usr/bin/env python3
"""cron-disparar.py - dispara a proxima ordem aprovada da fila do Industries Flow.

Feito para rodar por cron no_agent (sem IA): nao pensa, so aplica travas e
despacha a proxima ordem pendente aprovada registrada no despachante.

Fluxo (nesta ordem):
  1. dia          domingo -> skip; 24h de segunda a sabado (America/Sao_Paulo)
                  (decisao NMarlon 2026-12-23 21:15: madrugada liberada)
  2. duplicacao   qualquer projeto com em_execucao -> skip (nunca dois disparos)
  3. pausa/rio    projeto pausado nao recebe; escolhe a proxima de outro projeto
                  com perfil no mapa e sem gate (gate pulado pela regra do rio)
  4. claim        claim atomico por order_id em <claims-dir>/<order_id>.json
                  (default: <dir do --log-arquivo>/cron-disparo-claims): claim
                  ativo (agora - ts_epoch < --claim-ttl-min*60 OU pid vivo) ->
                  skip disparo-em-andamento; vencido e pid morto -> retoma
  5. disparo      ponte_api_perfil.py despachar (sessao persistente "Gestor"
                  por perfil via POST /p/<perfil>/v1/runs com session_id e
                  Idempotency-Key: <order_id>); chamada sincrona com timeout;
                  claim criado com pid null antes e atualizado com pid (e
                  run_id/session_id quando a ponte devolve JSON)
  6. registro     uma linha JSONL por execucao (disparo|skip)

Nao ha teto diario de disparos (decisao NMarlon 2026-12-23 21:53: sem teto
por enquanto).

Exit: 0 pulou com motivo (ou dry-run), 2 disparou, 1 erro real.
O launcher do cron (cron_disparo_industries.py) traduz 2 -> 0 porque o Hermes
trata exit != 0 como falha do job; a linha do disparo continua sendo entregue.

Uso:
  python scripts/cron-disparar.py [--dry-run] [--simular-agora ISO]
      [--log-arquivo PATH] [--despachante PATH] [--despachante-log PATH]
      [--claims-dir PATH] [--claim-ttl-min N]
      [--base C:/MarlonScripts] [--json]
      [--comando-disparo CMD] [--ponte PATH] [--timeout-disparo SEG]

Exemplos de teste:
  python scripts/cron-disparar.py --dry-run --simular-agora 2026-12-27T10:00  # domingo -> skip
  python scripts/cron-disparar.py --dry-run --simular-agora 2026-12-23T03:00  # madrugada seg-sab -> segue
  python scripts/cron-disparar.py --dry-run --despachante-log <copia.jsonl>
"""

from __future__ import annotations

import argparse
import ctypes
import datetime as dt
import json
import os
import shlex
import subprocess
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Configuracao
# ---------------------------------------------------------------------------

BASE_PADRAO = Path(r"C:\MarlonScripts")
DESPACHANTE_REL = Path("2.3 - Fiscal") / "scripts" / "despachante.py"
PONTE_REL = Path("2-Gestor") / "scripts" / "ponte_api_perfil.py"

# Mapa projeto -> perfil Hermes que executa a ordem.
# manager-developer-hermes esta APOSENTADO (2026-12-23) e nunca entra aqui.
PERFIS = {
    # PENDENCIA NMarlon: a central GESTOR-IF nao tem perfil proprio; hoje o
    # perfil default faz esse papel. Ate a decisao, IF usa default com nota.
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

class Erro(Exception):
    """Erro real: exit 1, sem traceback."""


def fuso_local() -> dt.tzinfo:
    """America/Sao_Paulo; sem tzdata cai no offset fixo -03:00 (sem DST desde 2019)."""
    try:
        from zoneinfo import ZoneInfo

        return ZoneInfo("America/Sao_Paulo")
    except Exception:  # noqa: BLE001 - tzdata ausente no Windows
        return dt.timezone(dt.timedelta(hours=-3))


TZ = fuso_local()


def hermes_home() -> Path:
    if os.environ.get("HERMES_HOME"):
        return Path(os.environ["HERMES_HOME"])
    if os.environ.get("LOCALAPPDATA"):
        return Path(os.environ["LOCALAPPDATA"]) / "hermes"
    return Path.home() / "AppData" / "Local" / "hermes"


def log_padrao() -> Path:
    return hermes_home() / "cron" / "output" / "estado-disparo.jsonl"


# ---------------------------------------------------------------------------
# Tempo
# ---------------------------------------------------------------------------

def agora_efetiva(simular: str | None) -> dt.datetime:
    if simular:
        try:
            valor = dt.datetime.fromisoformat(simular)
        except ValueError as exc:
            raise Erro(f"--simular-agora invalido: {simular!r} ({exc})") from exc
        if valor.tzinfo is None:
            valor = valor.replace(tzinfo=TZ)
        return valor.astimezone(TZ)
    return dt.datetime.now(TZ)


# ---------------------------------------------------------------------------
# Log do launcher (JSONL proprio)
# ---------------------------------------------------------------------------

def ler_log(caminho: Path) -> list[dict]:
    if not caminho.exists():
        return []
    registros = []
    for linha in caminho.read_text(encoding="utf-8", errors="replace").splitlines():
        linha = linha.strip()
        if not linha:
            continue
        try:
            registros.append(json.loads(linha))
        except json.JSONDecodeError:
            continue  # linha corrompida nao derruba o cron
    return registros


def registrar(caminho: Path, registro: dict) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with caminho.open("a", encoding="utf-8") as arq:
        arq.write(json.dumps(registro, ensure_ascii=False, sort_keys=True) + "\n")


# ---------------------------------------------------------------------------
# Despachante
# ---------------------------------------------------------------------------

def _kwargs_sem_janela() -> dict:
    return {"creationflags": subprocess.CREATE_NO_WINDOW} if os.name == "nt" else {}


def ler_status(despachante: Path, despachante_log: Path | None) -> dict:
    if not despachante.exists():
        raise Erro(f"despachante nao encontrado: {despachante}")
    cmd = [sys.executable, str(despachante)]
    if despachante_log:
        cmd += ["--log", str(despachante_log)]
    cmd += ["status"]
    try:
        cp = subprocess.run(
            cmd, capture_output=True, text=True, encoding="utf-8",
            errors="replace", timeout=120, shell=False,
            **_kwargs_sem_janela(),
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise Erro(f"falha ao rodar o despachante: {exc}") from exc
    if cp.returncode != 0:
        detalhe = (cp.stderr or cp.stdout or "").strip()
        raise Erro(f"despachante status falhou (exit {cp.returncode}): {detalhe}")
    try:
        return json.loads(cp.stdout)
    except json.JSONDecodeError as exc:
        raise Erro(f"despachante status nao devolveu JSON: {exc}") from exc


def ordens_unicas(status: dict) -> list[dict]:
    vistas = set()
    saida = []
    for ordem in status.get("ordens") or []:
        oid = ordem.get("order_id")
        if not oid or oid in vistas:
            continue
        vistas.add(oid)
        saida.append(ordem)
    return saida


def projetos_pausados(status: dict) -> set[str]:
    """Extrai os projetos pausados do status global.

    pausa_motivo tem o formato "PROJ: veredito seq N pausou o projeto (...)".
    Se pausa=True mas o motivo nao for legivel, devolve {"*"} (conservador:
    nao dispara nada) para nunca acordar projeto pausado por engano.
    """
    if not status.get("pausa"):
        return set()
    pausados = set()
    for parte in str(status.get("pausa_motivo") or "").split(" | "):
        projeto = parte.split(":", 1)[0].strip()
        if projeto:
            pausados.add(projeto)
    return pausados or {"*"}


# ---------------------------------------------------------------------------
# Disparo
# ---------------------------------------------------------------------------

def texto_da_ordem(order_id: str, projeto: str) -> str:
    return (
        f"Voce e o gestor do projeto {projeto}. Execute a ordem {order_id} ja "
        "aprovada e registrada no despachante (status em 2.3 - Fiscal). "
        "Fluxo normal; relato curto ao final. Nao repasse a ordem a outro perfil."
    )


def remover_claim(caminho: Path) -> None:
    try:
        caminho.unlink()
    except FileNotFoundError:
        pass
    except OSError as exc:
        raise Erro(f"falha ao remover claim {caminho}: {exc}") from exc


def montar_argv_disparo(args, order_id: str, perfil: str, projeto: str,
                        texto: str) -> list[str]:
    """Monta o argv de disparo: ponte_api_perfil.py despachar (ou override)."""
    if args.comando_disparo:
        base = shlex.split(args.comando_disparo)
    else:
        base = [sys.executable, str(args.ponte)]
    return base + [
        "despachar", "--order", order_id, "--perfil", perfil,
        "--projeto", projeto, "--mensagem", texto, "--json",
    ]


def ultima_linha_nao_vazia(texto: str | None) -> str:
    linhas = [l.strip() for l in (texto or "").splitlines() if l.strip()]
    return linhas[-1] if linhas else ""


def primeira_linha_nao_vazia(texto: str | None) -> str:
    linhas = [l.strip() for l in (texto or "").splitlines() if l.strip()]
    return linhas[0] if linhas else ""


# ---------------------------------------------------------------------------
# Claim atomico por order_id (E-075, ordem IF-20261224-010)
# ---------------------------------------------------------------------------

def pid_vivo(pid) -> bool:
    """True se o pid existe e esta ativo; None/<=0 ou qualquer falha -> False."""
    if pid is None:
        return False
    try:
        pid = int(pid)
    except (TypeError, ValueError):
        return False
    if pid <= 0:
        return False
    try:
        if os.name == "nt":
            from ctypes import wintypes

            PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
            STILL_ACTIVE = 259
            kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
            kernel32.OpenProcess.restype = wintypes.HANDLE
            kernel32.OpenProcess.argtypes = [
                wintypes.DWORD, wintypes.BOOL, wintypes.DWORD,
            ]
            kernel32.GetExitCodeProcess.restype = wintypes.BOOL
            kernel32.GetExitCodeProcess.argtypes = [
                wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD),
            ]
            kernel32.CloseHandle.restype = wintypes.BOOL
            kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
            handle = kernel32.OpenProcess(
                PROCESS_QUERY_LIMITED_INFORMATION, False, pid,
            )
            if not handle:
                return False
            try:
                codigo = wintypes.DWORD()
                if not kernel32.GetExitCodeProcess(handle, ctypes.byref(codigo)):
                    return False
                return codigo.value == STILL_ACTIVE
            finally:
                kernel32.CloseHandle(handle)
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except Exception:  # noqa: BLE001 - qualquer excecao conta como morto
        return False


def ler_claim(caminho: Path) -> dict | None:
    """Le o claim; ausente, corrompido ou ilegivel -> None (tratado como stale)."""
    try:
        dados = json.loads(caminho.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError, ValueError):
        return None
    return dados if isinstance(dados, dict) else None


def claim_ativo(claim: dict | None, agora: dt.datetime, ttl_min: float) -> bool:
    """Ativo = dentro do TTL (agora - ts_epoch < ttl*60) OU pid vivo."""
    if not claim:
        return False
    if pid_vivo(claim.get("pid")):
        return True
    try:
        ts_epoch = float(claim.get("ts_epoch"))
    except (TypeError, ValueError):
        return False
    return (agora.timestamp() - ts_epoch) < ttl_min * 60


def criar_claim(caminho: Path, dados: dict) -> bool:
    """Cria o claim atomicamente (O_CREAT|O_EXCL). False se ja existia."""
    caminho.parent.mkdir(parents=True, exist_ok=True)
    try:
        fd = os.open(caminho, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        return False
    with os.fdopen(fd, "w", encoding="utf-8") as arq:
        arq.write(json.dumps(dados, ensure_ascii=False, sort_keys=True) + "\n")
    return True


def atualizar_claim(caminho: Path, dados: dict) -> None:
    """Atualiza o claim de forma atomica: temporario no mesmo dir + os.replace."""
    tmp = caminho.with_name(f"{caminho.name}.{os.getpid()}.tmp")
    try:
        with tmp.open("w", encoding="utf-8") as arq:
            arq.write(json.dumps(dados, ensure_ascii=False, sort_keys=True) + "\n")
        os.replace(tmp, caminho)
    finally:
        if tmp.exists():
            try:
                tmp.unlink()
            except OSError:
                pass


# ---------------------------------------------------------------------------
# Saida
# ---------------------------------------------------------------------------

def emitir(args, agora: dt.datetime, acao: str, *, motivo=None, order_id=None,
           projeto=None, perfil=None, pid=None, exit_code=None,
           run_id=None, session_id=None,
           codigo: int = 0, dry_run: bool = False) -> int:
    registro = {
        "ts": dt.datetime.now(TZ).isoformat(timespec="seconds"),
        "acao": acao,
        "motivo": motivo,
        "order_id": order_id,
        "projeto": projeto,
        "perfil": perfil,
        "pid": pid,
        "exit": exit_code,
    }
    if run_id is not None:
        registro["run_id"] = run_id
    if session_id is not None:
        registro["session_id"] = session_id
    if args.simular_agora:
        registro["simulado"] = agora.isoformat(timespec="seconds")

    if not dry_run:
        registrar(args.log_arquivo, registro)

    resumo = dict(registro)
    resumo["dry_run"] = dry_run
    if args.json:
        print(json.dumps(resumo, ensure_ascii=False, sort_keys=True))
    elif acao == "skip":
        print(f"skip: {motivo}")
    elif dry_run:
        print(f"dry-run: dispararia {order_id} projeto={projeto} perfil={perfil}")
    else:
        linha = f"disparo: {order_id} projeto={projeto} perfil={perfil} pid={pid}"
        if exit_code is not None:
            linha += f" exit={exit_code}"
        print(linha)
    return codigo


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def executar(args) -> int:
    if args.claim_ttl_min < 0:
        raise Erro("--claim-ttl-min deve ser >= 0")
    agora = agora_efetiva(args.simular_agora)

    # 1. dia: domingo nunca; 24h de segunda a sabado (decisao NMarlon 2026-12-23 21:15)
    if agora.weekday() == 6:
        return emitir(args, agora, "skip", motivo="domingo", dry_run=args.dry_run)

    # 2. duplicacao
    status = ler_status(args.despachante, args.despachante_log)
    em_execucao = status.get("em_execucao") or []
    if em_execucao:
        return emitir(
            args, agora, "skip", motivo=f"ordem-em-andamento {em_execucao[0]}",
            order_id=em_execucao[0], dry_run=args.dry_run,
        )

    # 3. pausa/rio + escolha
    pausados = projetos_pausados(status)
    pendentes = [
        o for o in ordens_unicas(status)
        if o.get("estado") == "pendente" and o.get("fila") == "aprovada"
    ]
    if not pendentes:
        return emitir(args, agora, "skip", motivo="sem-ordem-pendente", dry_run=args.dry_run)

    escolhida = None
    motivo_recusa = None
    for ordem in pendentes:
        order_id = str(ordem.get("order_id") or "")
        gate = str(ordem.get("gate") or "").strip()
        if gate:
            motivo_recusa = motivo_recusa or f"gate {order_id}"
            continue
        projeto = str(ordem.get("projeto") or "IF")
        if projeto in pausados or "*" in pausados:
            motivo_recusa = motivo_recusa or f"pausado {projeto}"
            continue
        if projeto not in PERFIS:
            motivo_recusa = motivo_recusa or f"sem-perfil {projeto}"
            continue
        escolhida = ordem
        break
    if escolhida is None:
        return emitir(args, agora, "skip", motivo=motivo_recusa or "sem-ordem-elegivel",
                      dry_run=args.dry_run)

    order_id = str(escolhida["order_id"])
    projeto = str(escolhida.get("projeto") or "IF")
    perfil = PERFIS[projeto]
    texto = texto_da_ordem(order_id, projeto)

    # 4. claim atomico por order_id
    claims_dir = args.claims_dir
    if claims_dir is None:
        claims_dir = Path(args.log_arquivo).parent / "cron-disparo-claims"
    claim_path = Path(claims_dir) / f"{order_id}.json"

    if claim_path.exists():
        existente = ler_claim(claim_path)
        if claim_ativo(existente, agora, args.claim_ttl_min):
            return emitir(
                args, agora, "skip",
                motivo=f"disparo-em-andamento {order_id} pid={existente.get('pid')}",
                order_id=order_id, projeto=projeto, perfil=perfil,
                dry_run=args.dry_run,
            )

    # 5. disparo
    if args.dry_run:
        return emitir(args, agora, "disparo", order_id=order_id, projeto=projeto,
                      perfil=perfil, dry_run=True)

    claim = {
        "order_id": order_id,
        "projeto": projeto,
        "perfil": perfil,
        "pid": None,
        "ts": agora.isoformat(timespec="seconds"),
        "ts_epoch": agora.timestamp(),
    }
    criado = criar_claim(claim_path, claim)
    if not criado:
        existente = ler_claim(claim_path)
        if claim_ativo(existente, agora, args.claim_ttl_min):
            return emitir(
                args, agora, "skip",
                motivo=f"disparo-em-andamento {order_id} pid={existente.get('pid')}",
                order_id=order_id, projeto=projeto, perfil=perfil,
            )
        # claim vencido e pid morto (ou ilegivel): remove e tenta criar mais uma vez
        try:
            claim_path.unlink()
        except FileNotFoundError:
            pass
        except OSError as exc:
            raise Erro(f"falha ao remover claim vencido {claim_path}: {exc}") from exc
        criado = criar_claim(claim_path, claim)
        if not criado:
            existente = ler_claim(claim_path)
            pid_claim = existente.get("pid") if existente else None
            return emitir(
                args, agora, "skip",
                motivo=f"disparo-em-andamento {order_id} pid={pid_claim}",
                order_id=order_id, projeto=projeto, perfil=perfil,
            )

    argv = montar_argv_disparo(args, order_id, perfil, projeto, texto)
    try:
        proc = subprocess.Popen(
            argv,
            cwd=str(args.base),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
            shell=False,
            **_kwargs_sem_janela(),
        )
    except OSError as exc:
        remover_claim(claim_path)
        raise Erro(f"falha ao iniciar ponte_api_perfil.py despachar: {exc}") from exc

    try:
        stdout, stderr = proc.communicate(timeout=args.timeout_disparo)
    except subprocess.TimeoutExpired as exc:
        proc.kill()
        try:
            proc.communicate(timeout=10)
        except Exception:  # noqa: BLE001 - processo ja morto
            pass
        remover_claim(claim_path)
        raise Erro(
            f"ponte_api_perfil.py despachar excedeu --timeout-disparo "
            f"({args.timeout_disparo}s)"
        ) from exc

    rc = proc.returncode
    if rc == 0:
        run_id = None
        session_id = None
        linha = ultima_linha_nao_vazia(stdout)
        if linha:
            try:
                dados = json.loads(linha)
                if isinstance(dados, dict):
                    run_id = dados.get("run_id")
                    session_id = dados.get("session_id")
            except (json.JSONDecodeError, ValueError):
                pass  # stdout nao-JSON (ex.: --comando-disparo "cmd /c echo")
        claim["pid"] = proc.pid
        if run_id is not None:
            claim["run_id"] = run_id
        if session_id is not None:
            claim["session_id"] = session_id
        try:
            atualizar_claim(claim_path, claim)
        except OSError as exc:
            raise Erro(f"falha ao atualizar claim {claim_path}: {exc}") from exc
        return emitir(
            args, agora, "disparo", order_id=order_id, projeto=projeto,
            perfil=perfil, pid=proc.pid, exit_code=None,
            run_id=run_id, session_id=session_id, codigo=2,
        )

    remover_claim(claim_path)
    if rc == 2:
        detalhe = primeira_linha_nao_vazia(stdout) or \
            primeira_linha_nao_vazia(stderr) or "skip"
        return emitir(
            args, agora, "skip", motivo=f"ponte: {detalhe}",
            order_id=order_id, projeto=projeto, perfil=perfil,
        )

    detalhe = ultima_linha_nao_vazia(stderr) or \
        ultima_linha_nao_vazia(stdout) or "sem saida"
    raise Erro(
        f"ponte_api_perfil.py despachar falhou (exit {rc}): {detalhe}"
    )


def montar_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Dispara a proxima ordem aprovada do Industries Flow (cron no_agent, sem IA).",
    )
    p.add_argument("--dry-run", action="store_true", help="mostra a decisao sem disparar nem gravar log")
    p.add_argument("--simular-agora", dest="simular_agora", metavar="ISO",
                   help="finge a hora local (ex.: 2026-12-27T10:00) para testar domingo")
    p.add_argument("--log-arquivo", dest="log_arquivo", type=Path, default=log_padrao(),
                   help=f"JSONL do launcher (default: {log_padrao()})")
    p.add_argument("--despachante", type=Path, default=BASE_PADRAO / DESPACHANTE_REL,
                   help="caminho do despachante.py")
    p.add_argument("--despachante-log", dest="despachante_log", type=Path, default=None,
                   help="log alternativo do despachante (fixture de teste; repassado como --log)")
    p.add_argument("--claims-dir", dest="claims_dir", type=Path, default=None,
                   help="diretorio dos claims atomicos por order_id (default: "
                        "<dir do --log-arquivo>/cron-disparo-claims)")
    p.add_argument("--claim-ttl-min", dest="claim_ttl_min", type=float, default=60.0,
                   help="minutos em que um claim vale como ativo mesmo com pid morto (default: 60)")
    p.add_argument("--base", type=Path, default=BASE_PADRAO,
                   help="raiz dos workspaces (cwd do disparo)")
    p.add_argument("--json", action="store_true", help="imprime so o JSON do resultado")
    p.add_argument("--comando-disparo", dest="comando_disparo", default=None,
                   help="teste: troca o executavel/base do disparo (ex.: cmd /c echo); "
                        "recebe despachar --order --perfil --projeto --mensagem --json")
    p.add_argument("--ponte", type=Path, default=BASE_PADRAO / PONTE_REL,
                   help=f"caminho do ponte_api_perfil.py (default: {BASE_PADRAO / PONTE_REL})")
    p.add_argument("--timeout-disparo", dest="timeout_disparo", type=float, default=180.0,
                   help="segundos maximos da chamada sincrona da ponte (default: 180)")
    return p


def main(argv: list[str] | None = None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001 - console sem reconfigure
        pass
    args = montar_parser().parse_args(argv)
    try:
        return executar(args)
    except Erro as exc:
        print(f"erro: {exc}", file=sys.stderr)
        return 1
    except Exception as exc:  # noqa: BLE001 - nunca derruba o cron com traceback
        print(f"erro inesperado: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
