#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Espelha e verifica o pacote de continuidade do MegaMan na central (IF-20261223-013).

- Le a URL assinada de arquivo local FORA do repo; nunca imprime a URL.
- Baixa o zip, confere tamanho + sha256 ANTES de extrair.
- Extrai com zipfile (stdlib) aplicando a politica de nomes do NTFS.
- Confere contagem, bytes, sha256 por arquivo, MANIFESTO.md, leitura UTF-8 e 07-avatar.
- Imprime um resumo JSON (sem conteudo dos arquivos pessoais).

Uso: python scripts/espelhar-pacote-continuidade.py
"""

import hashlib
import json
import os
import re
import shutil
import sys
import urllib.error
import urllib.request
import zipfile

URL_FILE = r"C:\Users\Marlon\AppData\Local\hermes\cache\scratch\muse-pacote-continuidade-url.txt"
ZIP_PATH = r"C:\MarlonScripts\2.1 - Industries Flow\espelho-muse\pacote-continuidade-megaman-2026-12-23.zip"
DEST = r"C:\MarlonScripts\2.1 - Industries Flow\espelho-muse\pacote-continuidade-megaman-2026-12-23"

EXPECTED_ZIP_SIZE = 18_044_431
EXPECTED_ZIP_SHA256 = "b2573eda376b9eecf7d82448ffecd95eb717cea61853f2ee892fd9f62d46847a"
EXPECTED_FILES = 124
EXPECTED_BYTES = 19_026_183

CHUNK = 1024 * 1024
FORBIDDEN = '<>"|?*'
RESERVED = {"CON", "PRN", "AUX", "NUL"} | {f"COM{i}" for i in range(1, 10)} | {f"LPT{i}" for i in range(1, 10)}
HEX64 = re.compile(r"\b([0-9a-fA-F]{64})\b")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(CHUNK), b""):
            h.update(block)
    return h.hexdigest()


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def tree_stats(path):
    files = 0
    total = 0
    for root, _dirs, names in os.walk(path):
        for name in names:
            files += 1
            total += os.path.getsize(os.path.join(root, name))
    return files, total


def read_url():
    with open(URL_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                return line
    raise RuntimeError("arquivo de URL vazio")


def download(url, target):
    """Baixa sem nunca ecoar a URL. Retorna (bytes, sha256)."""
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (espelho-local)"})
    part = target + ".part"
    h = hashlib.sha256()
    size = 0
    try:
        with urllib.request.urlopen(req, timeout=180) as resp, open(part, "wb") as out:
            while True:
                block = resp.read(CHUNK)
                if not block:
                    break
                out.write(block)
                h.update(block)
                size += len(block)
    except urllib.error.HTTPError as exc:
        # Nao usar str(exc): a mensagem do HTTPError carrega a URL assinada.
        try:
            os.remove(part)
        except OSError:
            pass
        return {"error": "http_error", "http_status": exc.code, "bytes": size}
    except Exception as exc:  # noqa: BLE001 - nunca vazar a URL no texto
        try:
            os.remove(part)
        except OSError:
            pass
        return {"error": type(exc).__name__, "bytes": size}
    os.replace(part, target)
    return {"bytes": size, "sha256": h.hexdigest()}


def sanitize_component(comp):
    reasons = []
    new = comp
    if ":" in new:
        new = new.replace(":", "_")
        reasons.append("':' trocado por '_'")
    for ch in FORBIDDEN:
        if ch in new:
            new = new.replace(ch, "_")
            reasons.append(f"'{ch}' trocado por '_'")
    if "\x00" in new:
        new = new.replace("\x00", "_")
        reasons.append("caractere nulo trocado por '_'")
    stripped = new.rstrip(" .")
    if stripped != new:
        reasons.append("ponto/espaco no fim do componente removido")
        new = stripped
    if not new:
        new = "_"
        reasons.append("componente vazio virou '_'")
    base = new.split(".")[0].upper()
    if base in RESERVED:
        new = "_" + new
        reasons.append("nome reservado do Windows prefixado com '_'")
    return new, reasons


def safe_relpath(name, changes):
    name = name.replace("\\", "/")
    if name.startswith("/") or re.match(r"^[A-Za-z]:", name):
        raise ValueError("caminho absoluto no zip: " + name)
    parts = [p for p in name.split("/") if p not in ("", ".")]
    if any(p == ".." for p in parts):
        raise ValueError("caminho com '..' no zip: " + name)
    safe = []
    for part in parts:
        clean, reasons = sanitize_component(part)
        if clean != part:
            changes.append({"original": name, "sanitized": "/".join(safe + [clean]), "motivo": "; ".join(reasons)})
        safe.append(clean)
    return "/".join(safe)


def plan_entries(zf, dest):
    changes = []
    planned = {}
    lowered = {}
    errors = []
    for info in zf.infolist():
        if info.is_dir():
            continue
        rel = safe_relpath(info.filename, changes)
        target = os.path.join(dest, *rel.split("/"))
        if len(target) >= 260:
            errors.append({"entrada": info.filename, "erro": "caminho >= 260 caracteres", "tamanho": len(target)})
            continue
        key = rel.casefold()
        if key in lowered:
            errors.append({"entrada": info.filename, "erro": "colisao de nome (NTFS nao diferencia maiusculas)", "com": lowered[key]})
            continue
        lowered[key] = rel
        planned[info.filename] = rel
    return planned, changes, errors


def write_entries(zf, planned, dest):
    for name, rel in planned.items():
        target = os.path.join(dest, *rel.split("/"))
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with zf.open(name) as src, open(target, "wb") as out:
            shutil.copyfileobj(src, out)


def existing_matches(dest, planned, zip_hashes):
    rel_to_zip = {planned[name]: zip_hashes[name] for name in planned}
    found = {}
    for root, _dirs, names in os.walk(dest):
        for name in names:
            full = os.path.join(root, name)
            rel = os.path.relpath(full, dest).replace("\\", "/")
            found[rel] = full
    if set(found) != set(rel_to_zip):
        return False
    for rel, full in found.items():
        if sha256_file(full) != rel_to_zip[rel]:
            return False
    return True


def parse_manifest(text):
    """Aceita tabela markdown (| arquivo | bytes | sha256 |) e formatos 'hash  arquivo'."""
    entries = []
    for line in text.splitlines():
        m = HEX64.search(line)
        if not m:
            continue
        digest = m.group(1).lower()
        rest = line[: m.start()] + " " + line[m.end():]
        candidates = []
        for part in rest.split("|"):
            part = part.strip().strip("`\"' \t")
            if not part:
                continue
            if re.fullmatch(r"[\d\s.,]+(bytes?|b|kb|mb|gb)?", part, flags=re.I):
                continue
            if re.fullmatch(r"(sha256|md5|hash)", part, flags=re.I):
                continue
            part = re.sub(r"\s+\d+\s*(bytes?|b)?\s*$", "", part, flags=re.I).strip()
            part = re.sub(r"^(sha256|md5|hash)\s*[:=]?\s*", "", part, flags=re.I)
            part = part.strip(" \t-–—*:")
            if part:
                candidates.append(part)
        if not candidates:
            continue
        candidate = max(candidates, key=lambda c: ("/" in c or "\\" in c, len(c)))
        candidate = candidate.replace("\\", "/").lstrip("./")
        if not candidate or HEX64.search(candidate):
            continue
        entries.append((candidate, digest))
    return entries


def resolve_manifest_path(relpath, disk_rels):
    p = relpath.replace("\\", "/").lstrip("./")
    if p in disk_rels:
        return [p]
    hits = [r for r in disk_rels if r == p or r.endswith("/" + p) or p.endswith("/" + r)]
    return sorted(set(hits))


def first_line_utf8(path):
    with open(path, "r", encoding="utf-8", errors="strict") as f:
        line = f.readline()
    return line.rstrip("\r\n")


def main():
    summary = {
        "ordem": "IF-20261223-013",
        "status": "ok",
        "zip": {"path": ZIP_PATH, "expected_size": EXPECTED_ZIP_SIZE, "expected_sha256": EXPECTED_ZIP_SHA256},
        "dest": DEST,
        "pre_existing": None,
        "extraction": {},
        "manifest": {},
        "readable_utf8": [],
        "avatar": {},
        "renames": [],
        "errors": [],
    }

    os.makedirs(os.path.dirname(ZIP_PATH), exist_ok=True)
    if os.path.isfile(ZIP_PATH) and os.path.getsize(ZIP_PATH) == EXPECTED_ZIP_SIZE and sha256_file(ZIP_PATH) == EXPECTED_ZIP_SHA256:
        # O zip ja esta em disco e confere: nao rebaixa. A verificacao abaixo e a mesma.
        dl = {"bytes": EXPECTED_ZIP_SIZE, "sha256": EXPECTED_ZIP_SHA256, "reused": True}
    else:
        try:
            url = read_url()
        except Exception as exc:  # noqa: BLE001
            summary["status"] = "error"
            summary["errors"].append({"etapa": "url", "erro": type(exc).__name__})
            print(json.dumps(summary, ensure_ascii=False, indent=2))
            return 2
        dl = download(url, ZIP_PATH)
    if "error" in dl:
        summary["status"] = "download_failed"
        summary["zip"]["download"] = dl
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 3

    size = os.path.getsize(ZIP_PATH)
    digest = sha256_file(ZIP_PATH)
    summary["zip"].update({"size": size, "sha256": digest, "size_match": size == EXPECTED_ZIP_SIZE, "sha256_match": digest == EXPECTED_ZIP_SHA256})
    if size != EXPECTED_ZIP_SIZE or digest != EXPECTED_ZIP_SHA256:
        summary["status"] = "zip_mismatch"
        summary["zip"]["obtido"] = {"size": size, "sha256": digest}
        summary["zip"]["esperado"] = {"size": EXPECTED_ZIP_SIZE, "sha256": EXPECTED_ZIP_SHA256}
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 4

    dest = DEST
    reused_dest = False
    with zipfile.ZipFile(ZIP_PATH) as zf:
        zip_files = [i for i in zf.infolist() if not i.is_dir()]
        planned, changes, errors = plan_entries(zf, DEST)
        zip_hashes = {}
        for info in zip_files:
            h = hashlib.sha256()
            with zf.open(info) as f:
                for block in iter(lambda: f.read(CHUNK), b""):
                    h.update(block)
            zip_hashes[info.filename] = h.hexdigest()
        if os.path.isdir(DEST):
            files, total = tree_stats(DEST)
            if files or total:
                summary["pre_existing"] = {"path": DEST, "files": files, "bytes": total}
                if existing_matches(DEST, planned, zip_hashes):
                    reused_dest = True
                else:
                    n = 2
                    while os.path.exists(DEST + f"-{n}"):
                        n += 1
                    dest = DEST + f"-{n}"
                    planned, changes, errors = plan_entries(zf, dest)
        if not reused_dest:
            write_entries(zf, planned, dest)

    summary["dest"] = dest
    summary["reused_existing"] = reused_dest
    summary["renames"] = changes
    summary["errors"].extend(errors)

    disk_rels = {}
    disk_files = 0
    disk_bytes = 0
    for root, _dirs, names in os.walk(dest):
        for name in names:
            full = os.path.join(root, name)
            rel = os.path.relpath(full, dest).replace("\\", "/")
            disk_rels[rel] = full
            disk_files += 1
            disk_bytes += os.path.getsize(full)

    expected_rels = {planned[name] for name in planned}
    disk_hashes = {}
    for rel, full in disk_rels.items():
        disk_hashes[rel] = sha256_file(full)
    zip_by_rel = {planned[name]: zip_hashes[name] for name in planned}

    divergences = []
    for rel, h in zip_by_rel.items():
        if rel not in disk_hashes:
            divergences.append({"arquivo": rel, "tipo": "faltando"})
        elif disk_hashes[rel] != h:
            divergences.append({"arquivo": rel, "tipo": "sha256 divergente", "zip": h, "disco": disk_hashes[rel]})
    extras = sorted(set(disk_hashes) - expected_rels)

    summary["extraction"] = {
        "files_in_zip": len(zip_files),
        "files_on_disk": disk_files,
        "bytes_on_disk": disk_bytes,
        "expected_files": EXPECTED_FILES,
        "expected_bytes": EXPECTED_BYTES,
        "count_match": disk_files == EXPECTED_FILES,
        "bytes_match": disk_bytes == EXPECTED_BYTES,
        "divergences": divergences,
        "extras": extras,
    }

    # MANIFESTO.md
    manifest_paths = [p for r, p in disk_rels.items() if os.path.basename(r) == "MANIFESTO.md"]
    manifest_report = {"found": bool(manifest_paths), "entries": 0, "checked": 0, "divergences": [], "unmatched": []}
    if manifest_paths:
        manifest_path = sorted(manifest_paths, key=len)[0]
        manifest_report["path"] = os.path.relpath(manifest_path, dest).replace("\\", "/")
        try:
            with open(manifest_path, "r", encoding="utf-8", errors="replace") as f:
                entries = parse_manifest(f.read())
            manifest_report["entries"] = len(entries)
            for relpath, expected in entries:
                hits = resolve_manifest_path(relpath, disk_rels)
                if len(hits) != 1:
                    manifest_report["unmatched"].append({"arquivo": relpath, "motivo": "ambiguo" if hits else "nao encontrado", "candidatos": hits})
                    continue
                got = disk_hashes[hits[0]]
                manifest_report["checked"] += 1
                if got != expected:
                    manifest_report["divergences"].append({"arquivo": hits[0], "manifesto": expected, "disco": got})
        except Exception as exc:  # noqa: BLE001
            manifest_report["error"] = type(exc).__name__
    summary["manifest"] = manifest_report

    # UTF-8 legivel (so a primeira linha)
    for wanted in ("COMECE-AQUI.md", "EXPERIENCIA-E-APRENDIZADOS.md"):
        hits = [p for r, p in disk_rels.items() if os.path.basename(r) == wanted]
        if not hits:
            summary["readable_utf8"].append({"file": wanted, "found": False})
            continue
        full = sorted(hits, key=len)[0]
        try:
            summary["readable_utf8"].append(
                {"file": wanted, "found": True, "utf8": True, "first_line": first_line_utf8(full)}
            )
        except UnicodeDecodeError:
            summary["readable_utf8"].append({"file": wanted, "found": True, "utf8": False})

    # 07-avatar
    avatar = []
    for rel, full in sorted(disk_rels.items()):
        if "07-avatar" in rel.split("/"):
            size = os.path.getsize(full)
            if size > 0:
                avatar.append({"path": rel, "size": size})
    summary["avatar"] = {"files": avatar, "at_least_one": bool(avatar)}

    ok = (
        not summary["errors"]
        and disk_files == EXPECTED_FILES
        and disk_bytes == EXPECTED_BYTES
        and not divergences
        and not extras
        and not manifest_report["divergences"]
        and not manifest_report["unmatched"]
        and all(item.get("utf8") for item in summary["readable_utf8"])
        and summary["avatar"]["at_least_one"]
    )
    if not ok:
        summary["status"] = "verification_failed"
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
