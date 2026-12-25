#!/usr/bin/env python3
"""Scanner de segredos (stdlib, Python 3.11): arvore e historico git.

Uso:
  python scripts/varrer_segredos.py --tree <dir> [--json]
  python scripts/varrer_segredos.py --git-history <repo> [--json]

Saida: uma linha por achado, mascarada (caminho:linha regra (len=N)), nunca o
valor; linha final FINDINGS=N. Exit 0 sem achados, 2 com achados, 1 erro.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import stat
import subprocess
import sys
from pathlib import Path

MAX_BYTES = 3_000_000
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv"}

GIT_PATH = "C:/Program Files/Git/cmd/git.exe"
GIT = GIT_PATH if os.path.exists(GIT_PATH) else (shutil.which("git") or "git")

NAME_RULES = (
    ("nome:.env", lambda n: n == ".env" or n.startswith(".env.")),
    ("nome:*.pem", lambda n: n.endswith(".pem")),
    ("nome:*.key", lambda n: n.endswith(".key")),
    ("nome:*.p12", lambda n: n.endswith(".p12")),
    ("nome:*.pfx", lambda n: n.endswith(".pfx")),
    ("nome:*.keystore", lambda n: n.endswith(".keystore")),
    ("nome:*.jks", lambda n: n.endswith(".jks")),
    ("nome:id_rsa", lambda n: n == "id_rsa"),
    ("nome:id_ed25519", lambda n: n == "id_ed25519"),
    ("nome:credentials*", lambda n: n.startswith("credentials")),
    (
        "nome:secrets.*",
        lambda n: n
        in {"secrets.json", "secrets.yml", "secrets.yaml", "secrets.txt", "secrets.env"},
    ),
)

CONTENT_RULES = (
    ("conteudo:chave-privada", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
    (
        "conteudo:aws-access-key",
        re.compile(r"(?<![A-Z0-9])AKIA[0-9A-Z]{16}(?![0-9A-Z])"),
    ),
    (
        "conteudo:github-token",
        re.compile(
            r"(?<![A-Za-z0-9_])(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{20,})(?![A-Za-z0-9_])"
        ),
    ),
    (
        "conteudo:slack-token",
        re.compile(r"(?<![A-Za-z0-9-])xox[baprs]-[A-Za-z0-9-]{10,}"),
    ),
    (
        "conteudo:google-api-key",
        re.compile(r"(?<![A-Za-z0-9_-])AIza[0-9A-Za-z_-]{35}(?![A-Za-z0-9_-])"),
    ),
    ("conteudo:sk-token", re.compile(r"(?<![A-Za-z0-9_-])sk-[A-Za-z0-9_-]{20,}")),
    (
        "conteudo:bearer",
        re.compile(r"\bBearer[ \t]+[A-Za-z0-9._~+/=-]{24,}"),
    ),
    (
        "conteudo:url-basic-auth",
        re.compile(r"https?://[^\s/:@]+:[^\s/@]+@[A-Za-z0-9.-]+"),
    ),
)

ASSIGN_RE = re.compile(
    r"(?i)(?<![A-Za-z])(?:client_secret|access_key|api_key|apikey|password|passwd|senha|secret|token)"
    r"\s*[\"']?\s*[:=]\s*[\"']?([^\s\"'`,;#]+)"
)


class ScannerError(Exception):
    """Erro de uso ou de ambiente (exit 1)."""


def name_rules(filename: str) -> list[str]:
    low = os.path.basename(filename).lower()
    return [rule for rule, test in NAME_RULES if test(low)]


def valor_parece_segredo(valor: str) -> bool:
    if len(valor) < 12:
        return False
    if not re.search(r"[A-Za-z]", valor) or not re.search(r"[0-9]", valor):
        return False
    if any(ch in valor for ch in "{} $".replace(" ", "")):
        return False
    low = valor.lower()
    for p in ("your_", "example", "changeme", "os.environ", "getenv", "xxx", "***"):
        if p in low:
            return False
    if low.startswith(("subject:", "from:")):
        return False
    return True


def scan_text(relpath: str, text: str, findings: set[tuple[str, int, str, int]]) -> None:
    for lineno, line in enumerate(text.splitlines(), 1):
        for rule, rx in CONTENT_RULES:
            for m in rx.finditer(line):
                findings.add((relpath, lineno, rule, len(m.group(0))))
        for m in ASSIGN_RE.finditer(line):
            valor = m.group(1)
            if valor_parece_segredo(valor):
                findings.add((relpath, lineno, "conteudo:atribuicao-sensivel", len(valor)))


def scan_tree(root: str) -> tuple[list[tuple[str, int, str, int]], int, int]:
    caminho = Path(root)
    if not caminho.is_dir():
        raise ScannerError(f"diretorio nao encontrado: {root}")
    findings: set[tuple[str, int, str, int]] = set()
    skipped_bin = 0
    skipped_large = 0
    for dirpath, dirnames, filenames in os.walk(caminho):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for filename in sorted(filenames):
            full = os.path.join(dirpath, filename)
            rel = os.path.relpath(full, caminho).replace(os.sep, "/")
            for rule in name_rules(filename):
                findings.add((rel, 0, rule, 0))
            try:
                st = os.stat(full)
                if not stat.S_ISREG(st.st_mode):
                    continue
                if st.st_size > MAX_BYTES:
                    skipped_large += 1
                    continue
                with open(full, "rb") as fh:
                    data = fh.read()
            except OSError:
                continue
            if b"\x00" in data[:4096]:
                skipped_bin += 1
                continue
            scan_text(rel, data.decode("utf-8", "replace"), findings)
    return sorted(findings), skipped_bin, skipped_large


def run_git(repo: str, args: list[str], data: bytes | None = None) -> bytes:
    try:
        proc = subprocess.run(
            [GIT, "-C", repo, *args], input=data, capture_output=True
        )
    except OSError as exc:
        raise ScannerError(f"nao consegui executar git: {exc}") from exc
    if proc.returncode != 0:
        erro = proc.stderr.decode("utf-8", "replace").strip().splitlines()
        detalhe = erro[0][:200] if erro else "sem stderr"
        raise ScannerError(f"git falhou ({proc.returncode}): {detalhe}")
    return proc.stdout


def scan_git_history(repo: str) -> tuple[list[tuple[str, int, str, int]], int, int]:
    if not Path(repo).is_dir():
        raise ScannerError(f"diretorio nao encontrado: {repo}")
    findings: set[tuple[str, int, str, int]] = set()
    skipped_bin = 0
    skipped_large = 0

    revlist = run_git(repo, ["rev-list", "--all", "--objects"])
    entries: list[tuple[str, str]] = []
    seen_sha: set[str] = set()
    for raw in revlist.splitlines():
        line = raw.decode("utf-8", "replace").rstrip("\r")
        sha, sep, path = line.partition(" ")
        if not sep or not path or not re.fullmatch(r"[0-9a-f]{40}", sha):
            continue
        for rule in name_rules(path):
            findings.add((path, 0, rule, 0))
        if sha not in seen_sha:
            seen_sha.add(sha)
            entries.append((sha, path))

    if not entries:
        return [], 0, 0

    batch_check = run_git(
        repo,
        ["cat-file", "--batch-check=%(objectname) %(objecttype) %(objectsize)"],
        data=("\n".join(sha for sha, _ in entries) + "\n").encode(),
    )
    tipos: dict[str, tuple[str, int]] = {}
    for raw in batch_check.splitlines():
        parts = raw.decode("utf-8", "replace").split()
        if len(parts) == 3:
            try:
                tipos[parts[0]] = (parts[1], int(parts[2]))
            except ValueError:
                continue

    selected: list[tuple[str, str, int]] = []
    for sha, path in entries:
        info = tipos.get(sha)
        if not info or info[0] != "blob":
            continue
        tipo, size = info
        if size > MAX_BYTES:
            skipped_large += 1
            continue
        selected.append((sha, path, size))
    if not selected:
        return sorted(findings), skipped_bin, skipped_large

    batch = run_git(
        repo,
        ["cat-file", "--batch"],
        data=("\n".join(sha for sha, _, _ in selected) + "\n").encode(),
    )
    pos = 0
    total = len(batch)
    for sha, path, _size in selected:
        nl = batch.find(b"\n", pos)
        if nl < 0:
            raise ScannerError("resposta inesperada de git cat-file --batch")
        header = batch[pos:nl].decode("utf-8", "replace").split()
        pos = nl + 1
        if len(header) < 3 or header[1] != "blob":
            continue
        try:
            size = int(header[2])
        except ValueError:
            continue
        content = batch[pos : pos + size]
        pos += size
        if pos < total and batch[pos : pos + 1] == b"\n":
            pos += 1
        if b"\x00" in content[:4096]:
            skipped_bin += 1
            continue
        scan_text(path, content.decode("utf-8", "replace"), findings)
    return sorted(findings), skipped_bin, skipped_large


class Parser(argparse.ArgumentParser):
    def error(self, message: str) -> None:
        self.print_usage(sys.stderr)
        print(f"erro: {message}", file=sys.stderr)
        raise SystemExit(1)


def main(argv: list[str] | None = None) -> int:
    parser = Parser(description="Scanner de segredos (saida mascarada).")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--tree", help="varre uma arvore de diretorios")
    group.add_argument("--git-history", help="varre blobs de todos os refs git")
    parser.add_argument("--json", action="store_true", help="saida JSON mascarada")
    args = parser.parse_args(argv)

    try:
        if args.tree is not None:
            findings, skipped_bin, skipped_large = scan_tree(args.tree)
        else:
            findings, skipped_bin, skipped_large = scan_git_history(args.git_history)
    except ScannerError as exc:
        print(f"erro: {exc}", file=sys.stderr)
        return 1

    if args.json:
        payload = {
            "findings": [
                {"path": p, "line": l, "rule": r, "len": n} for p, l, r, n in findings
            ],
            "findings_count": len(findings),
            "skipped_binaries": skipped_bin,
            "skipped_large": skipped_large,
        }
        print(json.dumps(payload))
    else:
        for p, l, r, n in findings:
            print(f"{p}:{l} {r} (len={n})")
        print(f"IGNORADOS=binarios:{skipped_bin} grandes:{skipped_large}")
        print(f"FINDINGS={len(findings)}")
    return 2 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
