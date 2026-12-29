#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Teto de ciclos Gestor<->OpenCode (IF-20261229-001).

Deterministico (stdlib, sem IA): conta cada execucao do oc-brief.ps1 para uma
ordem (uma ida e volta Gestor->OpenCode) e, na chamada seguinte ao limite
(default 3), bloqueia (exit 3), grava um resumo em logs/ciclos/ e registra
`aguardando_decisao` no ledger pelo despachante (libera a vaga e escala ao
NMarlon).

Chave unica de liga/desliga: config/teto-ciclos.json {"ativo": true|false}.
Trocar true->false desliga na hora, sem reiniciar nada; com false nada e
contado, bloqueado ou gravado.

Uso:
  python scripts/ciclos.py contar --order IF-... --brief arquivo [--log-oc arq]
  python scripts/ciclos.py status --order IF-...
  python scripts/ciclos.py zerar  --order IF-... [--motivo "..."]

Exit codes de `contar`: 0 = ciclo contado (ou teto desligado/desligado por
config); 3 = teto esgotado/bloqueado (fail-closed).
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

BASE_GESTOR = Path(r"C:\MarlonScripts\2-Gestor")
CONFIG_PADRAO = BASE_GESTOR / "config" / "teto-ciclos.json"
ESTADO_DIR_PADRAO = BASE_GESTOR / "logs" / "ciclos"
DESPACHANTE_PADRAO = Path(r"C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py")
LEDGER_PADRAO = Path(r"C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl")
LIMITE_PADRAO = 3
MOTIVO_ESCALACAO = (
    "Teto de ciclos Gestor<->OpenCode: {limite} idas e voltas sem teste passar "
    "(IF-20261229-001)"
)
REF_ESCALACAO = (
    "2-Gestor/logs/ciclos/resumo-{order}.md; "
    "DOCS/18-TETO-CICLOS-GESTOR-OPENCODE.md"
)


def agora_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def ler_config(caminho: Path) -> bool:
    """Le a chave unica ativo. Ausente/ilegivel => ligado (default true)."""
    try:
        dados = json.loads(Path(caminho).read_text(encoding="utf-8"))
    except Exception:
        return True
    if not isinstance(dados, dict):
        return True
    valor = dados.get("ativo", True)
    if isinstance(valor, bool):
        return valor
    if isinstance(valor, str):
        return valor.strip().lower() not in ("false", "0", "nao", "não", "off")
    return True


def ler_estado(estado_dir: Path) -> dict:
    caminho = Path(estado_dir) / "estado.json"
    try:
        dados = json.loads(caminho.read_text(encoding="utf-8"))
        if isinstance(dados, dict) and isinstance(dados.get("ordens"), dict):
            return dados
    except Exception:
        pass
    return {"ordens": {}}


def gravar_estado(estado_dir: Path, estado: dict) -> None:
    estado_dir = Path(estado_dir)
    estado_dir.mkdir(parents=True, exist_ok=True)
    destino = estado_dir / "estado.json"
    tmp = estado_dir / (".estado.json.tmp.%d" % os.getpid())
    tmp.write_text(
        json.dumps(estado, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    os.replace(str(tmp), str(destino))


def anexar_jsonl(caminho: Path, obj: dict) -> None:
    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with open(caminho, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(obj, ensure_ascii=False) + "\n")
        fh.flush()


def entrada_da_ordem(estado: dict, order_id: str) -> dict:
    ordens = estado.setdefault("ordens", {})
    entrada = ordens.get(order_id)
    if not isinstance(entrada, dict):
        entrada = {}
        ordens[order_id] = entrada
    if not isinstance(entrada.get("ciclos"), list):
        entrada["ciclos"] = []
    if "escalado_em" not in entrada:
        entrada["escalado_em"] = None
    return entrada


def montar_resumo(order_id: str, limite: int, ciclos: list, ts: str) -> str:
    linhas = [
        "# Teto de ciclos esgotado — %s" % order_id,
        "",
        "- Ordem: %s" % order_id,
        "- Limite: %d idas e voltas" % limite,
        "- Escalado em: %s" % ts,
        "- Motivo: teto de ciclos Gestor<->OpenCode: %d idas e voltas sem teste "
        "passar (IF-20261229-001)" % limite,
        "",
        "## Ciclos contados",
        "",
    ]
    for i, ciclo in enumerate(ciclos, 1):
        linhas.append(
            "%d. %s — brief: `%s` — log: `%s`"
            % (
                i,
                ciclo.get("ts", ""),
                ciclo.get("brief", ""),
                ciclo.get("log_oc", ""),
            )
        )
    linhas += [
        "",
        "## O que o NMarlon decide",
        "",
        "- **Continuar:** autorizar mais ciclos (o gestor registra a decisao no "
        "ledger e zera a contagem com `python scripts\\ciclos.py zerar --order %s "
        "--motivo \"...\"`)." % order_id,
        "- **Zerar contagem:** `python C:\\MarlonScripts\\2-Gestor\\scripts\\"
        "ciclos.py zerar --order %s --motivo \"...\"` — a ordem volta a ter %d "
        "ciclos." % (order_id, limite),
        "- **Encerrar:** fechar a ordem no fluxo normal.",
        "",
        "Escalação registrada no ledger como `aguardando_decisao` (libera a vaga) "
        "e encaminhada ao NMarlon.",
        "",
    ]
    return "\n".join(linhas)


def cmd_contar(args: argparse.Namespace) -> int:
    ativo = ler_config(Path(args.config))
    if not ativo:
        print("teto-ciclos DESLIGADO (ativo=false)")
        return 0

    limite = args.limite if args.limite and args.limite > 0 else LIMITE_PADRAO
    estado_dir = Path(args.estado_dir)
    estado = ler_estado(estado_dir)
    ordem = args.order
    entrada = entrada_da_ordem(estado, ordem)
    ciclos = entrada["ciclos"]

    if entrada.get("escalado_em"):
        print(
            "teto de ciclos esgotado (%d idas e voltas sem teste passar)" % limite
        )
        return 3

    if len(ciclos) < limite:
        ts = agora_utc()
        ciclo = {"ts": ts, "brief": args.brief, "log_oc": args.log_oc or ""}
        ciclos.append(ciclo)
        gravar_estado(estado_dir, estado)
        anexar_jsonl(
            estado_dir / "ciclos.jsonl",
            {
                "tipo": "ciclo",
                "order_id": ordem,
                "ts": ts,
                "brief": args.brief,
                "log_oc": args.log_oc or "",
                "ciclos": len(ciclos),
                "limite": limite,
            },
        )
        print("ciclos: %d/%d" % (len(ciclos), limite))
        return 0

    # Teto esgotado: nao conta como ciclo, grava resumo, escala no ledger.
    ts = agora_utc()
    resumo_path = estado_dir / ("resumo-%s.md" % ordem)
    estado_dir.mkdir(parents=True, exist_ok=True)
    resumo_path.write_text(
        montar_resumo(ordem, limite, list(ciclos), ts), encoding="utf-8"
    )

    motivo = MOTIVO_ESCALACAO.format(limite=limite)
    ref = REF_ESCALACAO.format(order=ordem)
    cmd = [
        sys.executable,
        str(args.despachante),
        "aguardando-decisao",
        "--order",
        ordem,
        "--motivo",
        motivo,
        "--ref",
        ref,
        "--ator",
        "gestor",
    ]
    if args.ledger:
        cmd += ["--log", args.ledger]

    flags = 0
    if os.name == "nt":
        flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    ok = False
    erro = None
    try:
        cp = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            creationflags=flags,
        )
        ok = cp.returncode == 0
        if not ok:
            erro = "exit=%d stdout=%s stderr=%s" % (
                cp.returncode,
                (cp.stdout or "").strip(),
                (cp.stderr or "").strip(),
            )
    except Exception as exc:  # noqa: BLE001
        erro = "%s: %s" % (type(exc).__name__, exc)

    # Fail-closed: mantem o bloqueio mesmo se o despachante falhar.
    entrada["escalado_em"] = ts
    gravar_estado(estado_dir, estado)
    if ok:
        anexar_jsonl(
            estado_dir / "ciclos.jsonl",
            {
                "tipo": "escalacao",
                "order_id": ordem,
                "ts": ts,
                "limite": limite,
                "resumo": str(resumo_path),
                "ledger_ok": True,
            },
        )
    else:
        anexar_jsonl(
            estado_dir / "ciclos.jsonl",
            {
                "tipo": "erro_escalacao",
                "order_id": ordem,
                "ts": ts,
                "limite": limite,
                "resumo": str(resumo_path),
                "ledger_ok": False,
                "erro": erro,
            },
        )

    print("teto de ciclos esgotado (%d idas e voltas sem teste passar)" % limite)
    if not ok:
        print("erro ao registrar aguardando_decisao: %s" % erro, file=sys.stderr)
    return 3


def cmd_status(args: argparse.Namespace) -> int:
    ativo = ler_config(Path(args.config))
    limite = args.limite if args.limite and args.limite > 0 else LIMITE_PADRAO
    estado = ler_estado(Path(args.estado_dir))
    entrada = estado.get("ordens", {}).get(args.order) or {}
    ciclos = entrada.get("ciclos") if isinstance(entrada, dict) else []
    if not isinstance(ciclos, list):
        ciclos = []
    escalado_em = entrada.get("escalado_em") if isinstance(entrada, dict) else None
    saida = {
        "order_id": args.order,
        "ativo": ativo,
        "limite": limite,
        "ciclos": len(ciclos),
        "restantes": max(0, limite - len(ciclos)),
        "escalado_em": escalado_em,
    }
    print(json.dumps(saida, ensure_ascii=False))
    return 0


def cmd_zerar(args: argparse.Namespace) -> int:
    estado_dir = Path(args.estado_dir)
    estado = ler_estado(estado_dir)
    ts = agora_utc()
    estado.setdefault("ordens", {})[args.order] = {
        "ciclos": [],
        "escalado_em": None,
    }
    gravar_estado(estado_dir, estado)
    anexar_jsonl(
        estado_dir / "ciclos.jsonl",
        {
            "tipo": "zerar",
            "order_id": args.order,
            "ts": ts,
            "motivo": args.motivo or "",
        },
    )
    print("ciclos zerados: %s" % args.order)
    return 0


def montar_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ciclos.py",
        description="Teto de ciclos Gestor<->OpenCode (IF-20261229-001)",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("contar", help="conta um ciclo do oc-brief para a ordem")
    p.add_argument("--order", required=True)
    p.add_argument("--brief", required=True)
    p.add_argument("--log-oc", dest="log_oc", default="")
    p.add_argument("--limite", type=int, default=LIMITE_PADRAO)
    p.add_argument("--config", default=str(CONFIG_PADRAO))
    p.add_argument("--estado-dir", dest="estado_dir", default=str(ESTADO_DIR_PADRAO))
    p.add_argument("--ledger", default=None)
    p.add_argument("--despachante", default=str(DESPACHANTE_PADRAO))
    p.set_defaults(func=cmd_contar)

    p = sub.add_parser("status", help="imprime o estado da ordem em JSON")
    p.add_argument("--order", required=True)
    p.add_argument("--limite", type=int, default=LIMITE_PADRAO)
    p.add_argument("--config", default=str(CONFIG_PADRAO))
    p.add_argument("--estado-dir", dest="estado_dir", default=str(ESTADO_DIR_PADRAO))
    p.set_defaults(func=cmd_status)

    p = sub.add_parser("zerar", help="zera a contagem da ordem")
    p.add_argument("--order", required=True)
    p.add_argument("--motivo", default="")
    p.add_argument("--estado-dir", dest="estado_dir", default=str(ESTADO_DIR_PADRAO))
    p.set_defaults(func=cmd_zerar)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = montar_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    sys.exit(main())
