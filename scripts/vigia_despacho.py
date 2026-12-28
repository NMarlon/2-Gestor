#!/usr/bin/env python3
"""vigia_despacho.py - vigia deterministico (5 min, sem IA) do despacho IF.

Fecha o tempo morto entre ordens: quando nao ha pendente despachavel registrada
no despachante, promove no maximo 1 item promovivel da fila aprovada local
(`fila-pendente.json`) via `despachante.py registrar-ordem` com o marcador
`[fila:<id>]` na descricao (idempotente), chama o mesmo `cron-disparar.py`
(claim atomico por order_id intacto) e grava o estado de ociosidade para o
painel (`estado/ociosidade.json`).

Travas:
- motor ativo (`--motor-flag`, default `motor/estado/ativado.flag`): nao
  promove (`skip: promocao-motor-ativo`); a ponte do motor promove sozinha;
- lock de processo em <dir do log-vigia>/vigia-despacho.lock (O_CREAT|O_EXCL,
  TTL 120 s; lock fresco -> `skip: lock`, exit 0);
- domingo local (America/Sao_Paulo): nao promove nem chama o cron; grava estado
  com domingo=true e alerta=false;
- nunca escreve em `fila-pendente.json` nem no JSONL do Fiscal; o vinculo
  item->ordem fica no marcador `[fila:<id>]` do evento `ordem`;
- automatico e sem IA: nao chama Hermes/OpenCode diretamente (so o
  cron-disparar.py, que em producao usa ponte_api_perfil.py despachar na
  sessao persistente Gestor).

Uso:
  python scripts/vigia_despacho.py executar [--fila PATH] [--despachante PATH]
      [--fiscal-log PATH] [--estado PATH] [--log-vigia PATH] [--limite-min 20]
      [--now ISO] [--dry-run] [--cron-script PATH] [--estado-disparo PATH]
      [--claims-dir PATH] [--comando-disparo CMD] [--json]

Exit: 0 operacao normal (inclusive alerta ou skip); 1 erro real.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import time
from pathlib import Path

BASE = Path(r"C:\MarlonScripts")
DEFAULT_FILA = Path(r"C:\MarlonScripts\2.1 - Industries Flow\fila-pendente.json")
DEFAULT_DESPACHANTE = Path(r"C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py")
DEFAULT_FISCAL_LOG = Path(r"C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl")
DEFAULT_ESTADO = Path(r"C:\MarlonScripts\2.3 - Fiscal\estado\ociosidade.json")
DEFAULT_LOG_VIGIA = Path(r"C:\MarlonScripts\2-Gestor\logs\vigia-despacho.jsonl")
DEFAULT_CRON = Path(r"C:\MarlonScripts\2-Gestor\scripts\cron-disparar.py")
DEFAULT_MOTOR_FLAG = Path(
    r"C:\MarlonScripts\2.1 - Industries Flow\motor\estado\ativado.flag"
)
LOCK_TTL_S = 120
SAIDA_MAX = 300


class Erro(Exception):
    """Erro real: exit 1, sem traceback."""


def fuso_local() -> dt.tzinfo:
    """America/Sao_Paulo; sem tzdata cai no offset fixo -03:00."""
    try:
        from zoneinfo import ZoneInfo

        return ZoneInfo("America/Sao_Paulo")
    except Exception:  # noqa: BLE001 - tzdata ausente no Windows
        return dt.timezone(dt.timedelta(hours=-3))


TZ = fuso_local()


# ---------------------------------------------------------------------------
# Tempo / I/O
# ---------------------------------------------------------------------------

def agora_efetiva(valor: str | None) -> dt.datetime:
    if not valor:
        return dt.datetime.now(TZ)
    texto = valor.strip()
    if texto.endswith(("Z", "z")):
        texto = texto[:-1] + "+00:00"
    try:
        momento = dt.datetime.fromisoformat(texto)
    except ValueError as exc:
        raise Erro(f"--now invalido: {valor!r} ({exc})") from exc
    if momento.tzinfo is None:
        momento = momento.replace(tzinfo=TZ)
    return momento.astimezone(TZ)


def iso_utc_z(momento: dt.datetime) -> str:
    return momento.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _kwargs_sem_janela() -> dict:
    return {"creationflags": subprocess.CREATE_NO_WINDOW} if os.name == "nt" else {}


def rodar(cmd: list[str], timeout: int = 180) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            shell=False,
            **_kwargs_sem_janela(),
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise Erro(f"falha ao rodar {cmd[0]}: {exc}") from exc


def ler_jsonl(caminho: Path) -> list[dict]:
    if not caminho.is_file():
        return []
    registros: list[dict] = []
    try:
        texto = caminho.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    for linha in texto.splitlines():
        linha = linha.strip()
        if not linha:
            continue
        try:
            objeto = json.loads(linha)
        except json.JSONDecodeError:
            continue
        if isinstance(objeto, dict):
            registros.append(objeto)
    return registros


def registrar_log_vigia(caminho: Path, registro: dict) -> None:
    try:
        caminho.parent.mkdir(parents=True, exist_ok=True)
        with caminho.open("a", encoding="utf-8") as arquivo:
            arquivo.write(json.dumps(registro, ensure_ascii=False, sort_keys=True) + "\n")
    except OSError as exc:
        raise Erro(f"falha ao registrar log-vigia {caminho}: {exc}") from exc


def gravar_estado(caminho: Path, estado: dict) -> None:
    """Escrita atomica: temporario no mesmo dir + os.replace."""
    try:
        caminho.parent.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise Erro(f"falha ao criar diretorio do estado {caminho}: {exc}") from exc
    tmp = caminho.with_name(f"{caminho.name}.{os.getpid()}.tmp")
    try:
        with tmp.open("w", encoding="utf-8") as arquivo:
            json.dump(estado, arquivo, ensure_ascii=False, indent=2, sort_keys=True)
            arquivo.write("\n")
        os.replace(tmp, caminho)
    except OSError as exc:
        raise Erro(f"falha ao gravar estado {caminho}: {exc}") from exc
    finally:
        if tmp.exists():
            try:
                tmp.unlink()
            except OSError:
                pass


# ---------------------------------------------------------------------------
# Lock de processo
# ---------------------------------------------------------------------------

def adquirir_lock(caminho: Path, agora: dt.datetime) -> bool:
    try:
        caminho.parent.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise Erro(f"falha ao criar diretorio do lock {caminho}: {exc}") from exc
    conteudo = (
        json.dumps(
            {"pid": os.getpid(), "ts": agora.isoformat(timespec="seconds")},
            ensure_ascii=False,
            sort_keys=True,
        )
        + "\n"
    )
    for _ in range(2):
        try:
            fd = os.open(caminho, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            try:
                idade = time.time() - caminho.stat().st_mtime
            except FileNotFoundError:
                continue
            except OSError:
                return False
            if idade < LOCK_TTL_S:
                return False
            try:
                caminho.unlink()
            except FileNotFoundError:
                pass
            except OSError:
                return False
            continue
        except OSError as exc:
            raise Erro(f"falha ao criar lock {caminho}: {exc}") from exc
        with os.fdopen(fd, "w", encoding="utf-8") as arquivo:
            arquivo.write(conteudo)
        return True
    return False


def liberar_lock(caminho: Path) -> None:
    try:
        dados = json.loads(caminho.read_text(encoding="utf-8"))
        if isinstance(dados, dict) and dados.get("pid") != os.getpid():
            return
    except (OSError, json.JSONDecodeError, ValueError):
        pass
    try:
        caminho.unlink()
    except FileNotFoundError:
        pass
    except OSError:
        pass


# ---------------------------------------------------------------------------
# Despachante / cron
# ---------------------------------------------------------------------------

def cmd_despachante(args, *sub: str) -> list[str]:
    cmd = [sys.executable, str(args.despachante)]
    if args.fiscal_log:
        cmd += ["--log", str(args.fiscal_log)]
    cmd += list(sub)
    return cmd


def ler_status(args) -> dict:
    if not Path(args.despachante).is_file():
        raise Erro(f"despachante nao encontrado: {args.despachante}")
    cp = rodar(cmd_despachante(args, "status"))
    if cp.returncode != 0:
        detalhe = (cp.stderr or cp.stdout or "").strip()[:SAIDA_MAX]
        raise Erro(f"despachante status falhou (exit {cp.returncode}): {detalhe}")
    try:
        status = json.loads(cp.stdout)
    except json.JSONDecodeError as exc:
        raise Erro(f"despachante status nao devolveu JSON: {exc}") from exc
    if not isinstance(status, dict):
        raise Erro("despachante status nao devolveu objeto JSON")
    return status


def pendentes_despachaveis(status: dict) -> list[dict]:
    saida = []
    for ordem in status.get("ordens") or []:
        if not isinstance(ordem, dict):
            continue
        if ordem.get("estado") != "pendente":
            continue
        if ordem.get("fila") != "aprovada":
            continue
        gate = ordem.get("gate")
        if gate is not None and str(gate).strip():
            continue
        saida.append(ordem)
    return saida


def ler_fila(caminho: Path) -> list[dict]:
    if not caminho.is_file():
        return []
    try:
        dados = json.loads(caminho.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        raise Erro(f"falha ao ler fila {caminho}: {exc}") from exc
    if isinstance(dados, dict):
        itens = dados.get("itens")
        if isinstance(itens, list):
            return [item for item in itens if isinstance(item, dict)]
    return []


def item_promovivel(item: dict) -> bool:
    if not isinstance(item, dict):
        return False
    if str(item.get("gate") or "").strip():
        return False
    if str(item.get("order_id") or "").strip():
        return False
    if not str(item.get("id") or "").strip():
        return False
    if not str(item.get("projeto") or "").strip():
        return False
    if not str(item.get("aprovacao") or "").strip():
        return False
    if not str(item.get("descricao") or item.get("titulo") or "").strip():
        return False
    return True


def contar_fila(itens: list[dict]) -> dict:
    total = 0
    com_ordem = 0
    sem_ordem = 0
    com_gate = 0
    sem_campos = 0
    promoviveis = 0
    for item in itens:
        total += 1
        if str(item.get("order_id") or "").strip():
            com_ordem += 1
            continue
        sem_ordem += 1
        if str(item.get("gate") or "").strip():
            com_gate += 1
        elif item_promovivel(item):
            promoviveis += 1
        else:
            sem_campos += 1
    return {
        "fila_itens": total,
        "fila_sem_ordem": sem_ordem,
        "fila_com_gate": com_gate,
        "fila_sem_campos": sem_campos,
        "fila_promoviveis": promoviveis,
    }


def texto_marcador(item: dict) -> str:
    return str(item.get("descricao") or item.get("titulo") or "").strip()


def ja_promovido(eventos: list[dict], marcador: str) -> bool:
    for evento in eventos:
        if evento.get("tipo") != "ordem":
            continue
        descricao = evento.get("descricao")
        if isinstance(descricao, str) and marcador in descricao:
            return True
    return False


def promover(args, agora: dt.datetime, resultado: dict) -> bool:
    """Tenta promover 1 item; devolve True se houve erro de registro."""
    status = ler_status(args)
    if pendentes_despachaveis(status):
        return False

    itens = ler_fila(Path(args.fila))
    candidato = next((item for item in itens if item_promovivel(item)), None)
    if candidato is None:
        return False

    item_id = str(candidato["id"]).strip()
    marcador = f"[fila:{item_id}]"
    descricao = texto_marcador(candidato)
    fiscal_log = Path(args.fiscal_log) if args.fiscal_log else DEFAULT_FISCAL_LOG
    eventos = ler_jsonl(fiscal_log)
    if ja_promovido(eventos, marcador):
        return False

    if args.dry_run:
        print(f"dry-run: promoveria {marcador} {descricao}")
        return False

    projeto = str(candidato["projeto"]).strip()
    aprovacao = str(candidato["aprovacao"]).strip()
    cmd = cmd_despachante(
        args,
        "registrar-ordem",
        "--projeto", projeto,
        "--origem", "DEV via MegaMan (fila automatica)",
        "--decisao", aprovacao,
        "--descricao", f"{marcador} {descricao}",
        "--ator", "megaman",
    )
    try:
        cp = rodar(cmd)
    except Erro as exc:
        registrar_log_vigia(
            Path(args.log_vigia),
            {
                "ts": agora.isoformat(timespec="seconds"),
                "evento": "promocao_erro",
                "item": item_id,
                "exit": None,
                "saida": str(exc)[:SAIDA_MAX],
            },
        )
        return True

    linhas = [linha.strip() for linha in (cp.stdout or "").splitlines() if linha.strip()]
    novo_order_id = linhas[-1] if linhas else ""
    if cp.returncode != 0 or not novo_order_id:
        saida = (cp.stderr or cp.stdout or "").strip().splitlines()
        registrar_log_vigia(
            Path(args.log_vigia),
            {
                "ts": agora.isoformat(timespec="seconds"),
                "evento": "promocao_erro",
                "item": item_id,
                "exit": cp.returncode,
                "saida": (saida[0] if saida else "")[:SAIDA_MAX],
            },
        )
        return True

    resultado["promovido"] = item_id
    resultado["promovido_order_id"] = novo_order_id
    return False


def chamar_cron(args, resultado: dict) -> bool:
    """Roda o cron-disparar.py com os overrides; devolve True se erro real."""
    if args.dry_run:
        print("dry-run: nao chamaria cron-disparar.py")
        return False
    cmd = [sys.executable, str(args.cron_script), "--despachante", str(args.despachante)]
    if args.fiscal_log:
        cmd += ["--despachante-log", str(args.fiscal_log)]
    if args.estado_disparo:
        cmd += ["--log-arquivo", str(args.estado_disparo)]
    if args.claims_dir:
        cmd += ["--claims-dir", str(args.claims_dir)]
    if args.comando_disparo:
        cmd += ["--comando-disparo", args.comando_disparo]
    if args.now:
        cmd += ["--simular-agora", args.now]
    cp = rodar(cmd)
    linhas = [linha.strip() for linha in (cp.stdout or "").splitlines() if linha.strip()]
    saida = (linhas[0] if linhas else "")[:SAIDA_MAX]
    resultado["despacho_exit"] = cp.returncode
    resultado["despacho_saida"] = saida
    registrar_log_vigia(
        Path(args.log_vigia),
        {
            "ts": resultado["ts"],
            "evento": "despacho",
            "exit": cp.returncode,
            "saida": saida,
        },
    )
    return cp.returncode not in (0, 2)


def gerar_estado_ociosidade(args, agora: dt.datetime, domingo: bool) -> dict:
    limite = f"{args.limite_min:g}"
    cmd = cmd_despachante(
        args,
        "ociosidade",
        "--json",
        "--limite-min",
        limite,
    )
    if args.now:
        cmd += ["--now", args.now]
    cp = rodar(cmd)
    if cp.returncode not in (0, 4):
        detalhe = (cp.stderr or cp.stdout or "").strip().splitlines()
        raise Erro(
            f"despachante ociosidade falhou (exit {cp.returncode}): "
            f"{(detalhe[0] if detalhe else '')[:SAIDA_MAX]}"
        )
    try:
        dados = json.loads(cp.stdout)
    except json.JSONDecodeError as exc:
        raise Erro(f"despachante ociosidade nao devolveu JSON: {exc}") from exc
    if not isinstance(dados, dict):
        raise Erro("despachante ociosidade nao devolveu objeto JSON")

    alerta = bool(dados.get("alerta")) and not domingo
    ocioso = bool(dados.get("ocioso")) and not domingo
    pendentes = dados.get("pendentes")
    if not isinstance(pendentes, list):
        pendentes = []
    em_execucao = dados.get("em_execucao")
    if not isinstance(em_execucao, list):
        em_execucao = []
    try:
        minutos = float(dados.get("minutos_ocioso") or 0.0)
    except (TypeError, ValueError):
        minutos = 0.0
    limite_min = dados.get("limite_min", args.limite_min)
    if isinstance(limite_min, float) and limite_min.is_integer():
        limite_min = int(limite_min)

    return {
        "schema": 1,
        "atualizado_em": iso_utc_z(agora),
        "limite_min": limite_min,
        "ocioso": ocioso,
        "alerta": alerta,
        "minutos_ocioso": minutos,
        "pendentes": pendentes,
        "proxima": dados.get("proxima"),
        "em_execucao": em_execucao,
        "pausa": bool(dados.get("pausa")),
        "pausa_motivo": dados.get("pausa_motivo"),
        "domingo": domingo,
        "fonte": "vigia_despacho.py",
    }


# ---------------------------------------------------------------------------
# Execucao
# ---------------------------------------------------------------------------

def executar(args) -> int:
    agora = agora_efetiva(args.now)
    domingo = agora.weekday() == 6
    lock_path = Path(args.log_vigia).parent / "vigia-despacho.lock"

    if not adquirir_lock(lock_path, agora):
        print("skip: lock")
        return 0
    try:
        return _executar_com_lock(args, agora, domingo)
    finally:
        liberar_lock(lock_path)


def _executar_com_lock(args, agora: dt.datetime, domingo: bool) -> int:
    resultado: dict = {
        "ts": agora.isoformat(timespec="seconds"),
        "evento": "domingo" if domingo else "tick",
        "domingo": domingo,
        "promovido": None,
        "promovido_order_id": None,
        "despacho_exit": None,
        "despacho_saida": "",
        "alerta": False,
        "minutos_ocioso": 0.0,
        "pendentes": 0,
    }
    erro = False

    if domingo:
        estado = gerar_estado_ociosidade(args, agora, domingo=True)
        if not args.dry_run:
            gravar_estado(Path(args.estado), estado)
            registrar_log_vigia(
                Path(args.log_vigia),
                {
                    **resultado,
                    "alerta": estado["alerta"],
                    "minutos_ocioso": estado["minutos_ocioso"],
                    "pendentes": len(estado["pendentes"]),
                },
            )
        resultado["alerta"] = estado["alerta"]
        resultado["minutos_ocioso"] = estado["minutos_ocioso"]
        resultado["pendentes"] = len(estado["pendentes"])
        return finalizar(args, resultado)

    if Path(args.motor_flag).exists():
        resultado["skip_promocao"] = "promocao-motor-ativo"
        if not args.json:
            print("skip: promocao-motor-ativo")
    else:
        erro = promover(args, agora, resultado) or erro
    erro = chamar_cron(args, resultado) or erro
    contadores = {
        "fila_itens": 0,
        "fila_sem_ordem": 0,
        "fila_com_gate": 0,
        "fila_sem_campos": 0,
        "fila_promoviveis": 0,
    }
    try:
        contadores = contar_fila(ler_fila(Path(args.fila)))
    except Erro as exc:
        if not args.dry_run:
            registrar_log_vigia(
                Path(args.log_vigia),
                {
                    "ts": resultado["ts"],
                    "evento": "aviso",
                    "fila": str(args.fila),
                    "mensagem": str(exc)[:SAIDA_MAX],
                },
            )
    resultado.update(contadores)
    resultado["sem_candidato"] = bool(
        contadores["fila_sem_ordem"] > 0
        and contadores["fila_promoviveis"] == 0
        and resultado["promovido"] is None
    )
    estado = gerar_estado_ociosidade(args, agora, domingo=False)
    estado.update(contadores)
    estado["sem_candidato"] = resultado["sem_candidato"]
    if not args.dry_run:
        gravar_estado(Path(args.estado), estado)
        resultado["alerta"] = estado["alerta"]
        resultado["minutos_ocioso"] = estado["minutos_ocioso"]
        resultado["pendentes"] = len(estado["pendentes"])
        registrar_log_vigia(Path(args.log_vigia), resultado)
    else:
        resultado["alerta"] = estado["alerta"]
        resultado["minutos_ocioso"] = estado["minutos_ocioso"]
        resultado["pendentes"] = len(estado["pendentes"])
        print(
            f"dry-run: ociosidade alerta={str(estado['alerta']).lower()} "
            f"minutos_ocioso={estado['minutos_ocioso']} "
            f"pendentes={len(estado['pendentes'])} "
            f"fila_itens={contadores['fila_itens']} "
            f"fila_sem_ordem={contadores['fila_sem_ordem']} "
            f"fila_com_gate={contadores['fila_com_gate']} "
            f"fila_sem_campos={contadores['fila_sem_campos']} "
            f"fila_promoviveis={contadores['fila_promoviveis']} "
            f"sem_candidato={str(resultado['sem_candidato']).lower()}"
        )
    finalizar(args, resultado)
    return 1 if erro else 0


def finalizar(args, resultado: dict) -> int:
    if args.json:
        print(json.dumps(resultado, ensure_ascii=False, sort_keys=True))
    elif resultado["evento"] == "domingo":
        print(
            f"domingo: promovido=nao despacho=nao alerta=false "
            f"pendentes={resultado['pendentes']}"
        )
    elif not args.dry_run:
        print(
            f"vigia: promovido={resultado['promovido'] or 'nenhum'} "
            f"despacho_exit={resultado['despacho_exit']} "
            f"alerta={str(resultado['alerta']).lower()} "
            f"minutos_ocioso={resultado['minutos_ocioso']} "
            f"pendentes={resultado['pendentes']} "
            f"fila_sem_ordem={resultado.get('fila_sem_ordem', 0)} "
            f"fila_com_gate={resultado.get('fila_com_gate', 0)} "
            f"fila_sem_campos={resultado.get('fila_sem_campos', 0)} "
            f"fila_promoviveis={resultado.get('fila_promoviveis', 0)} "
            f"sem_candidato={str(bool(resultado.get('sem_candidato'))).lower()}"
        )
    return 0


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def montar_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="vigia_despacho.py",
        description="Vigia de despacho e ociosidade do Industries Flow (sem IA).",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("executar", help="um tick do vigia (promove, dispara, mede)")
    p.add_argument("--fila", type=Path, default=DEFAULT_FILA,
                   help=f"fila aprovada local (default: {DEFAULT_FILA})")
    p.add_argument("--despachante", type=Path, default=DEFAULT_DESPACHANTE,
                   help=f"despachante.py (default: {DEFAULT_DESPACHANTE})")
    p.add_argument("--fiscal-log", dest="fiscal_log", type=Path, default=None,
                   help="log JSONL do Fiscal (default: log padrao do despachante)")
    p.add_argument("--estado", type=Path, default=DEFAULT_ESTADO,
                   help=f"estado de ociosidade (default: {DEFAULT_ESTADO})")
    p.add_argument("--log-vigia", dest="log_vigia", type=Path, default=DEFAULT_LOG_VIGIA,
                   help=f"JSONL do vigia (default: {DEFAULT_LOG_VIGIA})")
    p.add_argument("--limite-min", dest="limite_min", type=float, default=20.0,
                   help="minutos sem atividade para alertar (default: 20)")
    p.add_argument("--now", default=None,
                   help="instante ISO simulado (vai para despachante e cron)")
    p.add_argument("--dry-run", dest="dry_run", action="store_true",
                   help="mostra o que faria sem gravar estado/log nem registrar ordem")
    p.add_argument("--cron-script", dest="cron_script", type=Path, default=DEFAULT_CRON,
                   help=f"cron-disparar.py (default: {DEFAULT_CRON})")
    p.add_argument("--estado-disparo", dest="estado_disparo", type=Path, default=None,
                   help="repassado como --log-arquivo ao cron-disparar.py")
    p.add_argument("--claims-dir", dest="claims_dir", type=Path, default=None,
                   help="repassado como --claims-dir ao cron-disparar.py")
    p.add_argument("--comando-disparo", dest="comando_disparo", default=None,
                   help="repassado como --comando-disparo ao cron-disparar.py (teste)")
    p.add_argument("--motor-flag", dest="motor_flag", type=Path,
                   default=DEFAULT_MOTOR_FLAG,
                   help=("se este arquivo existe, nao promove (motor ativo); "
                         f"default: {DEFAULT_MOTOR_FLAG}"))
    p.add_argument("--json", action="store_true", help="imprime o resumo do tick em JSON")
    p.set_defaults(func=executar)
    return parser


def main(argv: list[str] | None = None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001 - console sem reconfigure
        pass
    args = montar_parser().parse_args(argv)
    try:
        return int(args.func(args))
    except Erro as exc:
        print(f"erro: {exc}", file=sys.stderr)
        return 1
    except Exception as exc:  # noqa: BLE001 - sem traceback
        print(f"erro inesperado: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
