#!/usr/bin/env python3
"""cron-disparar.py - dispara a proxima ordem aprovada da fila do Industries Flow.

Feito para rodar por cron no_agent (sem IA): nao pensa, so aplica travas e
despacha a proxima ordem pendente aprovada registrada no despachante.

Fluxo (nesta ordem):
  1. janela/dia   domingo -> skip; 23:00-06:00 (America/Sao_Paulo) -> skip
  2. teto diario  conta disparos do proprio dia no JSONL do launcher
  3. duplicacao   qualquer projeto com em_execucao -> skip (nunca dois disparos)
  4. pausa/rio    projeto pausado nao recebe; escolhe a proxima de outro projeto
  5. disparo      hermes -p <perfil> -z "<ordem curta>" (destacado por padrao)
  6. registro     uma linha JSONL por execucao (disparo|skip)

Exit: 0 pulou com motivo (ou dry-run), 2 disparou, 1 erro real.
O launcher do cron (cron_disparo_industries.py) traduz 2 -> 0 porque o Hermes
trata exit != 0 como falha do job; a linha do disparo continua sendo entregue.

Uso:
  python scripts/cron-disparar.py [--dry-run] [--simular-agora ISO]
      [--log-arquivo PATH] [--despachante PATH] [--despachante-log PATH]
      [--base C:/MarlonScripts] [--max-por-dia N] [--json]
      [--comando-disparo CMD] [--aguardar]

Exemplos de teste:
  python scripts/cron-disparar.py --dry-run --simular-agora 2026-12-27T10:00
  python scripts/cron-disparar.py --dry-run --simular-agora 2026-12-23T03:00
  python scripts/cron-disparar.py --dry-run --despachante-log <copia.jsonl>
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Configuracao
# ---------------------------------------------------------------------------

BASE_PADRAO = Path(r"C:\MarlonScripts")
DESPACHANTE_REL = Path("2.3 - Fiscal") / "scripts" / "despachante.py"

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

JANELA_INICIO = 6  # 06:00 local
JANELA_FIM = 23  # 23:00 local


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


def contar_disparos_do_dia(caminho: Path, dia: dt.date) -> int:
    total = 0
    for ev in ler_log(caminho):
        if ev.get("acao") != "disparo":
            continue
        ts = ev.get("ts")
        try:
            quando = dt.datetime.fromisoformat(str(ts))
        except (TypeError, ValueError):
            continue
        if quando.tzinfo is None:
            quando = quando.replace(tzinfo=TZ)
        if quando.astimezone(TZ).date() == dia:
            total += 1
    return total


# ---------------------------------------------------------------------------
# Despachante
# ---------------------------------------------------------------------------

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


def disparar(argv: list[str], base: Path, aguardar: bool) -> tuple[int, int | None]:
    """Roda o comando. Destacado por padrao: devolve (pid, None)."""
    if shutil.which(argv[0]) is None:
        raise Erro(f"comando de disparo nao encontrado: {argv[0]}")
    kwargs: dict = {
        "cwd": str(base),
        "stdin": subprocess.DEVNULL,
        "stdout": subprocess.DEVNULL,
        "stderr": subprocess.DEVNULL,
        "shell": False,
    }
    if not aguardar:
        if os.name == "nt":
            kwargs["creationflags"] = (
                subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
            )
        else:
            kwargs["start_new_session"] = True
    try:
        proc = subprocess.Popen(argv, **kwargs)
    except OSError as exc:
        raise Erro(f"falha ao iniciar o disparo: {exc}") from exc
    if aguardar:
        try:
            return proc.pid, proc.wait(timeout=3600)
        except subprocess.TimeoutExpired:
            proc.kill()
            return proc.pid, 124
    return proc.pid, None


# ---------------------------------------------------------------------------
# Saida
# ---------------------------------------------------------------------------

def emitir(args, agora: dt.datetime, acao: str, *, motivo=None, order_id=None,
           projeto=None, perfil=None, pid=None, exit_code=None,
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
    agora = agora_efetiva(args.simular_agora)

    # 1. janela/dia
    if agora.weekday() == 6:
        return emitir(args, agora, "skip", motivo="domingo", dry_run=args.dry_run)
    if agora.hour >= JANELA_FIM or agora.hour < JANELA_INICIO:
        return emitir(args, agora, "skip", motivo="fora-da-janela", dry_run=args.dry_run)

    # 2. teto diario
    feitos = contar_disparos_do_dia(args.log_arquivo, agora.date())
    if feitos >= args.max_por_dia:
        return emitir(args, agora, "skip", motivo="teto-diario", dry_run=args.dry_run)

    # 3. duplicacao
    status = ler_status(args.despachante, args.despachante_log)
    em_execucao = status.get("em_execucao") or []
    if em_execucao:
        return emitir(
            args, agora, "skip", motivo=f"ordem-em-andamento {em_execucao[0]}",
            order_id=em_execucao[0], dry_run=args.dry_run,
        )

    # 4. pausa/rio + escolha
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

    # 5. disparo
    if args.dry_run:
        return emitir(args, agora, "disparo", order_id=order_id, projeto=projeto,
                      perfil=perfil, dry_run=True)

    base = shlex.split(args.comando_disparo) if args.comando_disparo else ["hermes"]
    argv = base + ["-p", perfil, "-z", texto]
    pid, exit_code = disparar(argv, args.base, args.aguardar)
    return emitir(args, agora, "disparo", order_id=order_id, projeto=projeto,
                  perfil=perfil, pid=pid, exit_code=exit_code, codigo=2)


def montar_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Dispara a proxima ordem aprovada do Industries Flow (cron no_agent, sem IA).",
    )
    p.add_argument("--dry-run", action="store_true", help="mostra a decisao sem disparar nem gravar log")
    p.add_argument("--simular-agora", dest="simular_agora", metavar="ISO",
                   help="finge a hora local (ex.: 2026-12-27T10:00) para testar janela/domingo")
    p.add_argument("--log-arquivo", dest="log_arquivo", type=Path, default=log_padrao(),
                   help=f"JSONL do launcher (default: {log_padrao()})")
    p.add_argument("--despachante", type=Path, default=BASE_PADRAO / DESPACHANTE_REL,
                   help="caminho do despachante.py")
    p.add_argument("--despachante-log", dest="despachante_log", type=Path, default=None,
                   help="log alternativo do despachante (fixture de teste; repassado como --log)")
    p.add_argument("--base", type=Path, default=BASE_PADRAO,
                   help="raiz dos workspaces (cwd do disparo)")
    p.add_argument("--max-por-dia", dest="max_por_dia", type=int, default=8,
                   help="teto de disparos por dia (default: 8)")
    p.add_argument("--json", action="store_true", help="imprime so o JSON do resultado")
    p.add_argument("--comando-disparo", dest="comando_disparo", default=None,
                   help="teste: troca o executavel do disparo (ex.: echo); recebe os mesmos -p/-z")
    p.add_argument("--aguardar", action="store_true",
                   help="espera o disparo terminar (default: destacado, registra o pid)")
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
