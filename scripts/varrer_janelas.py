#!/usr/bin/env python3
"""Auditor deterministico de fontes de console visivel (regra 26).

Uso:
  python scripts/varrer_janelas.py [--json] [--allow NOME[,NOME...]]

Coleta (PowerShell rodado com CREATE_NO_WINDOW): tarefas agendadas nao-Microsoft
(Get-ScheduledTask), Run/RunOnce de HKCU/HKLM, pastas Startup (usuario/comum) e
o cron/jobs.json do Hermes. Classifica cada entrada como oculto, visivel-capaz,
nao-executado, desativado ou indeterminado.

Saida: tabela `nome | estado | classificacao | motivo` + `visivel_capaz=N`.
Exit: 0 = nenhuma fonte visivel-capaz; 2 = achou fonte visivel-capaz; 1 = erro.
A allowlist so anota o relatorio: nao esconde o achado nem muda o exit.
"""
from __future__ import annotations

import argparse
import json
import ntpath
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

EXECUTAVEIS_CONSOLE = {
    "python.exe",
    "python",
    "py.exe",
    "py",
    "cmd.exe",
    "cmd",
    "powershell.exe",
    "powershell",
    "pwsh.exe",
    "pwsh",
    "bash.exe",
    "bash",
    "sh.exe",
    "sh",
    "cscript.exe",
    "cscript",
    "git.exe",
    "git",
    "node.exe",
    "node",
    "java.exe",
    "java",
    "conhost.exe",
    "wt.exe",
    "wsl.exe",
    "taskkill.exe",
    "robocopy.exe",
    "reg.exe",
    "schtasks.exe",
    "curl.exe",
    "ssh.exe",
}

EXTENSOES_CONSOLE = {".bat", ".cmd", ".sh", ".bash", ".ps1", ".py"}
EXTENSOES_WSCRIPT = {".vbs", ".vbe", ".js", ".jse", ".wsf"}


def _resultado(classificacao: str, motivo: str) -> dict[str, str]:
    return {"classificacao": classificacao, "motivo": motivo}


def _separar_comando(execute: str, arguments: str) -> tuple[str, str, str]:
    """Separa executavel, basename minusculo e argumentos de execute/arguments."""
    texto = str(execute or "").strip()
    args = str(arguments or "").strip()
    if not texto:
        return "", "", args
    texto = os.path.expandvars(texto)
    if texto.startswith('"'):
        fim = texto.find('"', 1)
        if fim > 0:
            exe = texto[1:fim].strip()
            resto = texto[fim + 1 :].strip()
        else:
            exe = texto.strip('"')
            resto = ""
    else:
        m = re.match(
            r"^(.*?\.(?:exe|com|bat|cmd|ps1|vbs|vbe|js|jse|wsf|py|bash|sh))(?=\s|$)",
            texto,
            re.I,
        )
        if m:
            exe = m.group(1).strip()
            resto = texto[m.end() :].strip()
        else:
            partes = texto.split(None, 1)
            exe = partes[0].strip('"')
            resto = partes[1].strip() if len(partes) > 1 else ""
    if resto:
        args = f"{resto} {args}".strip() if args else resto
    return exe, ntpath.basename(exe).lower(), args


def _classificar_hermes(execute: str, arguments: str) -> dict[str, str]:
    texto = str(execute or "").strip()
    if not texto:
        return _resultado("oculto", "job de agente Hermes (sem console direto)")
    exe, base, _args = _separar_comando(texto, arguments)
    ext = ntpath.splitext(base)[1].lower()
    if ext in (".py", ".pyw"):
        return _resultado("oculto", f"script Hermes {ext} no gateway oculto")
    if ext in (".sh", ".bash", ".bat", ".cmd", ".ps1"):
        return _resultado("visivel-capaz", f"script Hermes {ext} (shell/console)")
    return _resultado("indeterminado", f"script Hermes nao classificado: {base or exe}")


def classificar(tarefa: dict[str, Any]) -> dict[str, str]:
    """Classifica uma entrada coletada (dict com origem/nome/estado/execute/arguments)."""
    origem = str(tarefa.get("origem") or "")
    origem_l = origem.lower()
    estado = str(tarefa.get("estado") or "").strip()
    estado_l = estado.lower()
    execute = str(tarefa.get("execute") or "").strip()
    arguments = str(tarefa.get("arguments") or "").strip()

    if estado_l in ("disabled", "desativado"):
        return _resultado("desativado", f"item {estado or 'Disabled'} nao conta")

    if "hermes" in origem_l:
        return _classificar_hermes(execute, arguments)

    if not execute:
        return _resultado("indeterminado", "sem executavel informado")

    exe, base, args = _separar_comando(execute, arguments)
    ext = ntpath.splitext(base)[1].lower()

    if "startup" in origem_l and ext == ".ps1":
        return _resultado(
            "nao-executado", "não executado pelo Windows (Startup ignora .ps1)"
        )

    if ext in (".bat", ".cmd", ".sh", ".bash"):
        return _resultado("visivel-capaz", f"script {ext} (console)")
    if ext == ".ps1":
        return _resultado("visivel-capaz", "script .ps1 direto (console)")
    if ext == ".py":
        return _resultado("visivel-capaz", "script .py direto (associacao console)")
    if ext in EXTENSOES_WSCRIPT:
        return _resultado("oculto", f"script {ext} (wscript, sem console)")
    if ext == ".lnk":
        return _resultado("indeterminado", "atalho .lnk nao resolvido")

    if base in ("pythonw.exe", "pythonw"):
        return _resultado("oculto", "pythonw.exe (sem console)")

    if base in ("wscript.exe", "wscript"):
        if re.search(r"(?:^|\s)//B(?=\s|$)", args, re.I):
            return _resultado("oculto", "wscript //B (lancador oculto)")
        return _resultado(
            "visivel-capaz", "wscript sem //B (pode abrir janela/erro visivel)"
        )

    if base == "mshta.exe" or base == "mshta":
        return _resultado(
            "visivel-capaz", "mshta.exe (host GUI usado como lancador; nao aceito como oculto)"
        )

    if base in ("powershell.exe", "powershell", "pwsh.exe", "pwsh"):
        return _resultado(
            "visivel-capaz",
            "powershell direto (WindowStyle Hidden nao basta; use wscript+rodar_oculto.vbs)",
        )

    if base in EXECUTAVEIS_CONSOLE:
        return _resultado("visivel-capaz", f"{base} de console")

    return _resultado("oculto", f"{base or exe} (executavel GUI sem console)")


PS_COLETA = r"""
$ErrorActionPreference = 'SilentlyContinue'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$out = @()

try {
  Get-ScheduledTask | Where-Object { $_.TaskPath -notlike '\Microsoft\*' } | ForEach-Object {
    $t = $_
    $acts = @($t.Actions)
    if ($acts.Count -eq 0) {
      $out += [pscustomobject]@{
        origem = 'Tarefa Agendada';
        nome = ($t.TaskPath + $t.TaskName);
        estado = [string]$t.State;
        execute = '';
        arguments = ''
      }
    } else {
      foreach ($a in $acts) {
        $out += [pscustomobject]@{
          origem = 'Tarefa Agendada';
          nome = ($t.TaskPath + $t.TaskName);
          estado = [string]$t.State;
          execute = [string]$a.Execute;
          arguments = [string]$a.Arguments
        }
      }
    }
  }
} catch {}

foreach ($hive in @('HKCU','HKLM')) {
  foreach ($sub in @('SOFTWARE\Microsoft\Windows\CurrentVersion\Run','SOFTWARE\Microsoft\Windows\CurrentVersion\RunOnce')) {
    $p = $hive + ':\' + $sub
    if (Test-Path $p) {
      $item = Get-ItemProperty -Path $p
      foreach ($prop in $item.PSObject.Properties) {
        if ($prop.Name -like 'PS*') { continue }
        $out += [pscustomobject]@{
          origem = $hive + '\' + $sub;
          nome = $prop.Name;
          estado = 'Ativo';
          execute = [string]$prop.Value;
          arguments = ''
        }
      }
    }
  }
}

$shell = New-Object -ComObject WScript.Shell
$startups = @(
  @{ origem = 'Startup usuario'; caminho = [Environment]::GetFolderPath('Startup') },
  @{ origem = 'Startup comum'; caminho = [Environment]::GetFolderPath('CommonStartup') }
)
foreach ($s in $startups) {
  if (-not $s.caminho -or -not (Test-Path $s.caminho)) { continue }
  Get-ChildItem -LiteralPath $s.caminho -File -Force | ForEach-Object {
    $f = $_
    if ($f.Name -ieq 'desktop.ini') { return }
    $exe = $f.FullName
    $args_ = ''
    if ($f.Extension -ieq '.lnk') {
      try {
        $sc = $shell.CreateShortcut($f.FullName)
        if ($sc.TargetPath) { $exe = $sc.TargetPath }
        if ($sc.Arguments) { $args_ = $sc.Arguments }
      } catch {}
    }
    $out += [pscustomobject]@{
      origem = $s.origem;
      nome = $f.Name;
      estado = 'Presente';
      execute = $exe;
      arguments = $args_
    }
  }
}

ConvertTo-Json -InputObject @($out) -Depth 4 -Compress
"""


def _kwargs_sem_janela() -> dict[str, Any]:
    if os.name == "nt":
        return {"creationflags": subprocess.CREATE_NO_WINDOW}
    return {}


def coletar_windows() -> list[dict[str, str]]:
    exe = "powershell.exe" if os.name == "nt" else "powershell"
    cp = subprocess.run(
        [exe, "-NoProfile", "-NonInteractive", "-Command", PS_COLETA],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=60,
        shell=False,
        **_kwargs_sem_janela(),
    )
    if cp.returncode != 0:
        detalhe = (cp.stderr or cp.stdout or "").strip()[:400]
        raise RuntimeError(f"powershell falhou (exit {cp.returncode}): {detalhe}")
    texto = (cp.stdout or "").strip()
    if not texto:
        return []
    dados = json.loads(texto)
    if isinstance(dados, dict):
        dados = [dados]
    if not isinstance(dados, list):
        raise RuntimeError("powershell devolveu JSON inesperado")
    entradas: list[dict[str, str]] = []
    for item in dados:
        if not isinstance(item, dict):
            continue
        entradas.append(
            {
                "origem": str(item.get("origem") or ""),
                "nome": str(item.get("nome") or ""),
                "estado": str(item.get("estado") or ""),
                "execute": str(item.get("execute") or ""),
                "arguments": str(item.get("arguments") or ""),
            }
        )
    return entradas


def _hermes_cron_path() -> Path:
    home = os.environ.get("HERMES_HOME")
    if home:
        base = Path(home)
    else:
        local = os.environ.get("LOCALAPPDATA")
        base = (
            Path(local) / "hermes"
            if local
            else Path.home() / "AppData" / "Local" / "hermes"
        )
    return base / "cron" / "jobs.json"


def coletar_hermes() -> list[dict[str, str]]:
    path = _hermes_cron_path()
    if not path.is_file():
        return []
    try:
        dados = json.loads(path.read_text(encoding="utf-8", errors="replace"))
    except (OSError, json.JSONDecodeError):
        return []
    jobs = dados.get("jobs") if isinstance(dados, dict) else dados
    if not isinstance(jobs, list):
        return []
    entradas: list[dict[str, str]] = []
    for job in jobs:
        if not isinstance(job, dict):
            continue
        ativo = bool(job.get("enabled"))
        estado = str(job.get("state") or "")
        if estado.lower() in ("paused", "disabled"):
            ativo = False
        entradas.append(
            {
                "origem": "Hermes cron",
                "nome": str(job.get("name") or job.get("id") or "job"),
                "estado": "Ativo" if ativo else "Disabled",
                "execute": str(job.get("script") or ""),
                "arguments": "",
            }
        )
    return entradas


def coletar_tudo() -> list[dict[str, str]]:
    return coletar_windows() + coletar_hermes()


def _normalizar_allow(allow: list[str] | None) -> set[str]:
    nomes: set[str] = set()
    for item in allow or []:
        for parte in str(item).split(","):
            nome = parte.strip().lower()
            if nome:
                nomes.add(nome)
    return nomes


def _na_allowlist(nome: str, allow: set[str]) -> bool:
    if not allow:
        return False
    n = nome.strip().lower()
    curto = n.lstrip("\\")
    final = n.rsplit("\\", 1)[-1]
    return n in allow or curto in allow or final in allow


def avaliar(
    entradas: list[dict[str, str]], allow: list[str] | None = None
) -> list[dict[str, Any]]:
    permissoes = _normalizar_allow(allow)
    saida: list[dict[str, Any]] = []
    for tarefa in entradas:
        resultado = classificar(tarefa)
        item: dict[str, Any] = {
            "origem": tarefa.get("origem") or "",
            "nome": tarefa.get("nome") or "",
            "estado": tarefa.get("estado") or "",
            "execute": tarefa.get("execute") or "",
            "arguments": tarefa.get("arguments") or "",
            "classificacao": resultado["classificacao"],
            "motivo": resultado["motivo"],
            "na_allowlist": _na_allowlist(str(tarefa.get("nome") or ""), permissoes),
        }
        saida.append(item)
    return saida


def contar_visivel_capaz(avaliadas: list[dict[str, Any]]) -> int:
    return sum(1 for e in avaliadas if e.get("classificacao") == "visivel-capaz")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Auditor de fontes de console visivel (regra 26)."
    )
    parser.add_argument("--json", action="store_true", help="saida JSON")
    parser.add_argument(
        "--allow",
        action="append",
        default=[],
        metavar="NOME[,NOME...]",
        help="allowlist so para relatorio (nao esconde achado nem muda o exit)",
    )
    args = parser.parse_args(argv)

    try:
        entradas = coletar_tudo()
    except Exception as exc:  # noqa: BLE001
        print(f"erro: {exc}", file=sys.stderr)
        return 1

    avaliadas = avaliar(entradas, args.allow)
    total = contar_visivel_capaz(avaliadas)

    if args.json:
        payload = {
            "entradas": avaliadas,
            "visivel_capaz": total,
            "allowlist": [a for a in _normalizar_allow(args.allow)],
        }
        print(json.dumps(payload, ensure_ascii=False))
    else:
        print("nome | estado | classificação | motivo")
        for e in avaliadas:
            print(
                f"{e['nome']} | {e['estado']} | {e['classificacao']} | {e['motivo']}"
            )
        print(f"visivel_capaz={total}")
        permitidos = [e["nome"] for e in avaliadas if e["na_allowlist"]]
        if permitidos:
            print(
                "allowlist (anotado, ainda conta como achado): " + ", ".join(permitidos)
            )
    return 2 if total else 0


if __name__ == "__main__":
    sys.exit(main())
