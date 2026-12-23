#!/usr/bin/env python3
"""Launcher do cron (sem IA) que dispara a proxima ordem aprovada do Industries Flow.

Roda o script do workspace 2-Gestor e decide o que o cron ve:

  exit 0 (pulou)      -> silencioso; a evidencia fica no JSONL do launcher
  exit 2 (disparou)   -> entrega a linha do disparo, mas sai 0: o Hermes trata
                         exit != 0 como falha do job, e disparar nao e falha
  exit 1 (erro real)  -> entrega a saida e sai 1 para o cron alertar

Registrado no perfil default:
  hermes cron create "*/15 * * * *" \
    --name "Industries Flow: dispara a proxima ordem aprovada (sem IA)" \
    --no-agent --script cron_disparo_industries.py --deliver local

Este arquivo e a copia versionada; a copia em execucao fica em
<HERMES_HOME>/scripts/cron_disparo_industries.py (perfil default:
C:/Users/Marlon/AppData/Local/hermes/scripts/).
"""
import subprocess
import sys

ALVO = r"C:\MarlonScripts\2-Gestor\scripts\cron-disparar.py"


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001 - console sem reconfigure
        pass
    cp = subprocess.run(
        [sys.executable, ALVO],
        shell=False, capture_output=True, text=True,
        encoding="utf-8", errors="replace",
    )
    if cp.returncode == 2:  # disparou
        sys.stdout.write(cp.stdout)
        return 0
    if cp.returncode == 1:  # erro real
        sys.stdout.write(cp.stdout)
        sys.stderr.write(cp.stderr)
        return 1
    if cp.returncode != 0:  # inesperado: trata como erro, sem derrubar o cron
        sys.stdout.write(cp.stdout)
        sys.stderr.write(cp.stderr or f"exit inesperado: {cp.returncode}\n")
        return 1
    return 0  # pulou com motivo: silencioso


if __name__ == "__main__":
    sys.exit(main())
