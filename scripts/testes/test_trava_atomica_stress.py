#!/usr/bin/env python3
"""Teste de estresse isolado da trava atomica por order_id do cron-disparar.py.

Executa em tempfile.TemporaryDirectory(); nunca despacha ordem real, nunca abre
sessao Hermes e nunca chama hermes/opencode (o disparo usa --comando-disparo
"cmd /c echo"). Exit 0 se todos os passos passarem; 1 se falhar.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT_DIR = HERE.parent
CRON = SCRIPT_DIR / "cron-disparar.py"
DESPACHANTE = Path(r"C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py")
FISCAL_LOG_REAL = Path(r"C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl")
REPO_GESTOR = Path(r"C:\MarlonScripts\2-Gestor")
REPO_FISCAL = Path(r"C:\MarlonScripts\2.3 - Fiscal")
HERMES_HOME = Path(os.environ.get("LOCALAPPDATA") or (Path.home() / "AppData" / "Local")) / "hermes"
REAL_ESTADO = HERMES_HOME / "cron" / "output" / "estado-disparo.jsonl"
REAL_CLAIMS = HERMES_HOME / "cron" / "output" / "cron-disparo-claims"


class FalhaTeste(AssertionError):
    pass


def exigir(condicao: bool, mensagem: str) -> None:
    if not condicao:
        raise FalhaTeste(mensagem)


def env_isolado() -> dict:
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"
    return env


def sha256_arquivo(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def snapshot_arquivo(path: Path) -> dict:
    if not path.is_file():
        return {"existe": False}
    try:
        linhas = sum(1 for _ in path.open("rb"))
    except OSError:
        linhas = None
    return {
        "existe": True,
        "sha256": sha256_arquivo(path),
        "bytes": path.stat().st_size,
        "linhas": linhas,
    }


def snapshot_dir(path: Path) -> dict:
    if not path.is_dir():
        return {"existe": False, "itens": []}
    itens = []
    for p in sorted(path.iterdir(), key=lambda x: x.name):
        if p.is_file():
            itens.append(
                {
                    "nome": p.name,
                    "sha256": sha256_arquivo(p),
                    "bytes": p.stat().st_size,
                }
            )
        else:
            itens.append({"nome": p.name, "dir": True})
    return {"existe": True, "itens": itens}


def snapshot_arvore(
    root: Path, excluir_dirs: set[str], excluir_arquivos: set[str] | None = None
) -> dict[str, int]:
    out: dict[str, int] = {}
    if not root.is_dir():
        return out
    ignorar = excluir_arquivos or set()
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in excluir_dirs)
        for nome in sorted(filenames):
            p = Path(dirpath) / nome
            rel = str(p.relative_to(root)).replace("\\", "/")
            if rel in ignorar:
                continue
            try:
                out[rel] = p.stat().st_size
            except OSError:
                out[rel] = -1
    return out


def snapshot_isolamento() -> dict:
    return {
        "fiscal_log": snapshot_arquivo(FISCAL_LOG_REAL),
        "estado_disparo_real": snapshot_arquivo(REAL_ESTADO),
        "claims_real": snapshot_dir(REAL_CLAIMS),
        "arvores": {
            # O proprio stdout deste teste pode estar redirecionado para o arquivo
            # versionado em DOCS/auditoria-historico-regras-2026-12-25/; ele nao e
            # fonte real e cresce durante a execucao.
            "2-Gestor": snapshot_arvore(
                REPO_GESTOR,
                {".git", "cache"},
                {"DOCS/auditoria-historico-regras-2026-12-25/trava-atomica-stress.txt"},
            ),
            "2.3 - Fiscal": snapshot_arvore(REPO_FISCAL, {".git", "estado"}),
            "hermes/cron/output": snapshot_arvore(HERMES_HOME / "cron" / "output", set()),
        },
    }


def registrar_ordem(log_path: Path, order_id: str) -> None:
    cmd = [
        sys.executable,
        str(DESPACHANTE),
        "--log", str(log_path),
        "registrar-ordem",
        "--order-id", order_id,
        "--projeto", "IF",
        "--origem", "teste",
        "--decisao", "teste",
        "--descricao", "teste",
        "--ator", "megaman",
    ]
    cp = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env_isolado(),
        shell=False,
    )
    exigir(
        cp.returncode == 0,
        f"registrar-ordem {order_id} falhou (exit {cp.returncode}): "
        f"stdout={cp.stdout!r} stderr={cp.stderr!r}",
    )
    print(f"  registrar-ordem {order_id}: exit {cp.returncode} stdout={cp.stdout.strip()!r}")


def cmd_cron(despachante_log: Path, log_arquivo: Path, claims_dir: Path) -> list[str]:
    return [
        sys.executable,
        str(CRON),
        "--simular-agora", "2026-12-24T12:00",
        "--despachante", str(DESPACHANTE),
        "--despachante-log", str(despachante_log),
        "--log-arquivo", str(log_arquivo),
        "--claims-dir", str(claims_dir),
        "--comando-disparo", "cmd /c echo",
    ]


def rodar_um(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env_isolado(),
        shell=False,
        timeout=180,
    )


def lancar_concorrentes(cmd: list[str], n: int) -> list[dict]:
    procs = []
    for _ in range(n):
        procs.append(
            subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                encoding="utf-8",
                errors="replace",
                env=env_isolado(),
                shell=False,
            )
        )
    resultados = []
    for p in procs:
        out, err = p.communicate(timeout=180)
        resultados.append(
            {"rc": p.returncode, "stdout": out.strip(), "stderr": err.strip()}
        )
    return resultados


def ler_jsonl(path: Path) -> list[dict]:
    if not path.is_file():
        return []
    linhas = []
    for linha in path.read_text(encoding="utf-8", errors="replace").splitlines():
        linha = linha.strip()
        if not linha:
            continue
        try:
            linhas.append(json.loads(linha))
        except json.JSONDecodeError:
            # Append concorrente no Windows pode intercalar/corromper linha.
            continue
    return linhas


def validar_claim(claim_path: Path, order_id: str, pid_esperado: int | None = None) -> dict:
    exigir(claim_path.is_file(), f"claim ausente: {claim_path}")
    claim = json.loads(claim_path.read_text(encoding="utf-8"))
    for campo in ("order_id", "projeto", "perfil", "pid", "ts", "ts_epoch"):
        exigir(campo in claim, f"claim {claim_path.name} sem campo {campo}: {claim}")
    exigir(claim["order_id"] == order_id, f"claim order_id={claim['order_id']!r} esperado {order_id!r}")
    exigir(claim["projeto"] == "IF", f"claim projeto={claim['projeto']!r}")
    exigir(claim["perfil"] == "default", f"claim perfil={claim['perfil']!r}")
    exigir(
        isinstance(claim["pid"], int) and not isinstance(claim["pid"], bool),
        f"claim pid nao e inteiro: {claim['pid']!r}",
    )
    if pid_esperado is not None:
        exigir(claim["pid"] == pid_esperado, f"claim pid={claim['pid']} esperado {pid_esperado}")
    exigir(bool(claim["ts"]), "claim ts vazio")
    exigir(
        isinstance(claim["ts_epoch"], (int, float)) and not isinstance(claim["ts_epoch"], bool),
        f"claim ts_epoch invalido: {claim['ts_epoch']!r}",
    )
    return claim


def executar() -> int:
    print("[0/4] Snapshot de isolamento antes do teste")
    antes = snapshot_isolamento()
    print(
        "  fiscal_log sha256="
        + str(antes["fiscal_log"].get("sha256"))
        + " | estado-disparo real sha256="
        + str(antes["estado_disparo_real"].get("sha256"))
        + " | claims real itens="
        + str(len(antes["claims_real"].get("itens", [])))
    )

    with tempfile.TemporaryDirectory(prefix="trava-atomica-stress-") as tmp_raw:
        tmp = Path(tmp_raw)
        fiscal_901 = tmp / "fiscal.jsonl"
        estado_log = tmp / "estado-disparo.jsonl"
        claims_dir = tmp / "claims"

        print("[1/4] Fixture IF-20261224-901")
        registrar_ordem(fiscal_901, "IF-20261224-901")

        print("[2/4] CASO A: 8 processos concorrentes para IF-20261224-901")
        cmd_a = cmd_cron(fiscal_901, estado_log, claims_dir)
        resultados = lancar_concorrentes(cmd_a, 8)
        for idx, r in enumerate(resultados, start=1):
            print(f"  proc {idx}: exit={r['rc']} stdout={r['stdout']!r}")
            if r["stderr"]:
                print(f"    stderr={r['stderr']!r}")

        outros = [r for r in resultados if r["rc"] not in (0, 2)]
        exigir(not outros, f"processos com exit inesperado: {outros}")
        disparos = [r for r in resultados if r["rc"] == 2]
        skips = [r for r in resultados if r["rc"] == 0]
        exigir(len(disparos) == 1, f"esperado 1 exit 2, veio {len(disparos)}: {resultados}")
        exigir(len(skips) == 7, f"esperado 7 exit 0, veio {len(skips)}: {resultados}")

        m = re.fullmatch(
            r"disparo: IF-20261224-901 projeto=IF perfil=default pid=(\d+)",
            disparos[0]["stdout"],
        )
        exigir(m is not None, f"stdout do disparo fora do padrao: {disparos[0]['stdout']!r}")
        pid_winner = int(m.group(1))

        skip_pid_none = 0
        for r in skips:
            ms = re.fullmatch(
                r"skip: disparo-em-andamento IF-20261224-901 pid=(None|\d+)",
                r["stdout"],
            )
            exigir(ms is not None, f"stdout de skip fora do padrao: {r['stdout']!r}")
            if ms.group(1) == "None":
                # Janela real entre criar_claim(pid=None) e atualizar_claim(os.replace):
                # o perdedor le o claim ativo pelo TTL antes do pid do vencedor ser gravado.
                skip_pid_none += 1
            else:
                exigir(
                    int(ms.group(1)) == pid_winner,
                    f"skip pid={ms.group(1)} difere do pid do disparo {pid_winner}",
                )
        if skip_pid_none:
            print(
                f"  observacao: {skip_pid_none} de 7 skips leram o claim antes do "
                f"os.replace do pid e imprimiram pid=None; claim final tem pid={pid_winner}; "
                "1 disparo apenas (trava atomica preservada)"
            )

        arquivos_claims = sorted(p.name for p in claims_dir.iterdir() if p.is_file())
        exigir(
            arquivos_claims == ["IF-20261224-901.json"],
            f"claims inesperados: {arquivos_claims}",
        )
        claim_901 = validar_claim(claims_dir / "IF-20261224-901.json", "IF-20261224-901", pid_winner)

        linhas = ler_jsonl(estado_log)
        disp_log = [l for l in linhas if l.get("acao") == "disparo"]
        skip_log = [l for l in linhas if l.get("acao") == "skip"]
        # O append concorrente do JSONL do launcher no Windows nao e atomico entre
        # processos: linha pode se perder ou intercalar. A prova da trava aqui nao e
        # o log do launcher, e sim o claim atomico + exit/stdout (1 disparo exit 2,
        # 7 recusados exit 0 com skip: disparo-em-andamento).
        exigir(len(disp_log) == 1, f"esperado 1 acao=disparo, veio {len(disp_log)}")
        exigir(len(skip_log) >= 6, f"esperado ao menos 6 acao=skip, veio {len(skip_log)}")
        n_skip_concorrente = len(skip_log)

        cp_seq = rodar_um(cmd_a)
        exigir(cp_seq.returncode == 0, f"execucao sequencial exit={cp_seq.returncode}: {cp_seq.stdout!r} {cp_seq.stderr!r}")
        esperado_seq = f"skip: disparo-em-andamento IF-20261224-901 pid={pid_winner}"
        exigir(
            cp_seq.stdout.strip() == esperado_seq,
            f"sequencial stdout={cp_seq.stdout.strip()!r} esperado {esperado_seq!r}",
        )
        linhas_seq = ler_jsonl(estado_log)
        disp_seq = sum(1 for l in linhas_seq if l.get("acao") == "disparo")
        skip_seq = sum(1 for l in linhas_seq if l.get("acao") == "skip")
        exigir(disp_seq == 1, f"total de disparos mudou apos execucao sequencial: {disp_seq}")
        exigir(
            skip_seq >= n_skip_concorrente + 1,
            f"skip nao aumentou apos sequencial: antes={n_skip_concorrente} depois={skip_seq}",
        )
        n_skip_total = skip_seq
        print(
            f"  CASO A: OK (1 disparo exit 2 pid={pid_winner}; 7 recusados exit 0 "
            f"disparo-em-andamento; 1 claim; JSONL 1 disparo + {n_skip_total} skip "
            f"(perda possivel em append concorrente); sequencial skip)"
        )

        print("[3/4] CASO B: segunda fixture IF-20261224-902 no mesmo claims-dir")
        fiscal_902 = tmp / "fiscal-902.jsonl"
        registrar_ordem(fiscal_902, "IF-20261224-902")
        claim_901_antes = (claims_dir / "IF-20261224-901.json").read_bytes()
        cmd_b = cmd_cron(fiscal_902, estado_log, claims_dir)
        cp_b = rodar_um(cmd_b)
        print(f"  proc B: exit={cp_b.returncode} stdout={cp_b.stdout.strip()!r}")
        if cp_b.stderr.strip():
            print(f"    stderr={cp_b.stderr.strip()!r}")
        exigir(cp_b.returncode == 2, f"CASO B exit={cp_b.returncode} esperado 2: {cp_b.stdout!r} {cp_b.stderr!r}")
        mb = re.fullmatch(
            r"disparo: IF-20261224-902 projeto=IF perfil=default pid=(\d+)",
            cp_b.stdout.strip(),
        )
        exigir(mb is not None, f"CASO B stdout fora do padrao: {cp_b.stdout.strip()!r}")
        pid_b = int(mb.group(1))
        claim_902_path = claims_dir / "IF-20261224-902.json"
        validar_claim(claim_902_path, "IF-20261224-902", pid_b)
        exigir(
            (claims_dir / "IF-20261224-901.json").read_bytes() == claim_901_antes,
            "claim 901 foi alterado no CASO B",
        )
        arquivos_b = sorted(p.name for p in claims_dir.iterdir() if p.is_file())
        exigir(
            arquivos_b == ["IF-20261224-901.json", "IF-20261224-902.json"],
            f"claims apos CASO B inesperados: {arquivos_b}",
        )
        print(
            f"  CASO B: OK (IF-20261224-902 aceito exit 2 pid={pid_b}; "
            f"claim IF-20261224-902.json criado; claim 901 intacto)"
        )

        print("[4/4] ISOLAMENTO: conferindo fontes reais antes = depois")
        depois = snapshot_isolamento()
        if antes != depois:
            detalhes = []
            for chave in ("fiscal_log", "estado_disparo_real", "claims_real"):
                if antes[chave] != depois[chave]:
                    detalhes.append(f"{chave}: antes={antes[chave]} depois={depois[chave]}")
            for nome in antes["arvores"]:
                a = antes["arvores"][nome]
                d = depois["arvores"][nome]
                if a != d:
                    add = sorted(set(d) - set(a))
                    rem = sorted(set(a) - set(d))
                    mod = sorted(k for k in set(a) & set(d) if a[k] != d[k])
                    detalhes.append(
                        f"arvore {nome}: novos={add[:10]} removidos={rem[:10]} alterados={mod[:10]}"
                    )
            raise FalhaTeste("isolamento violado: " + " | ".join(detalhes))

        print(
            f"  fiscal_log sha256={depois['fiscal_log'].get('sha256')} "
            f"(inalterado; linhas={depois['fiscal_log'].get('linhas')})"
        )
        print(
            f"  estado-disparo real sha256={depois['estado_disparo_real'].get('sha256')} "
            f"(inalterado; linhas={depois['estado_disparo_real'].get('linhas')})"
        )
        print(
            f"  claims real: {len(depois['claims_real'].get('itens', []))} itens "
            f"(inalterado: {[i['nome'] for i in depois['claims_real'].get('itens', [])]})"
        )
        print(
            "  arvores reais 2-Gestor / 2.3 - Fiscal / hermes/cron/output: "
            "0 arquivos novos, 0 removidos, 0 alterados"
        )
        print("  ISOLAMENTO: OK")

        print("")
        print("RESUMO")
        print(
            f"CASO A: OK (1 disparo exit 2 pid={pid_winner}; 7 recusados exit 0 "
            f"com disparo-em-andamento; 1 claim; JSONL 1 disparo + {n_skip_total} skip "
            f"(perda possivel em append concorrente); sequencial skip)"
        )
        print(
            f"CASO B: OK (IF-20261224-902 aceito exit 2 pid={pid_b}; "
            f"claim IF-20261224-902.json criado; claim 901 intacto)"
        )
        print(
            f"ISOLAMENTO: OK (fiscal sha256={depois['fiscal_log'].get('sha256')}; "
            f"estado-disparo real sha256={depois['estado_disparo_real'].get('sha256')}; "
            f"claims real={len(depois['claims_real'].get('itens', []))} itens; "
            f"0 arquivos novos fora do tmp)"
        )
    return 0


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001
        pass
    try:
        return executar()
    except FalhaTeste as exc:
        print(f"FALHA: {exc}")
        return 1
    except Exception as exc:  # noqa: BLE001
        print(f"FALHA INESPERADA: {type(exc).__name__}: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
