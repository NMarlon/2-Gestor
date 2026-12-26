#!/usr/bin/env python3
"""Backup local diario do Hermes Agent (2-Gestor / IF-20261226-017).

Empacota o que importa de C:\\Users\\Marlon\\AppData\\Local\\hermes num zip
com data UTC, com rotacao e log de uma linha. Envio ao Terabox esta bloqueado
(sem credencial/sessao do NMarlon): --enviar sai com exit 3.

CLI: python scripts/hermes_backup.py [--destino DIR] [--manter N] [--dry-run] [--enviar]
Exit: 0 ok, 1 erro, 3 enviar-bloqueado. Stdlib apenas.
"""
import argparse
import datetime as _dt
import hashlib
import os
import shutil
import sqlite3
import sys
import tempfile
import time
import zipfile

HERMES_HOME = r"C:\Users\Marlon\AppData\Local\hermes"
DESTINO_PADRAO = r"C:\ARCA\Backup\Hermes"
MANTER_PADRAO = 2
PREFIXO = "hermes-backup-"
LOG_NOME = "hermes-backup.log"

# Arquivos do topo do HERMES_HOME que entram no backup.
ARQUIVOS_TOPO = [
    "config.yaml", ".env", "auth.json", "SOUL.md",
    "kanban.db", "projects.db", "response_store.db",
    "runs_idempotency.db", "shared-state.db", "verification_evidence.db",
]
# state.db (grande) e copiado via sqlite3 backup() para temp antes de zipar.
STATE_DB = "state.db"
# Diretorios do topo que entram (desktop/memory so se existirem).
DIRS_TOPO = ["cron", "memories", "memory", "skills", "desktop", "profiles"]

# Excluidos em qualquer nivel (constante registrada em DOCS/BACKUP-HERMES-TERABOX.md).
DIRS_EXCLUIDOS = {
    "cache", "installs", "tools", "node_modules", "__pycache__", ".venv",
    "uv", "logs", "chrome-debug", "backups", ".curator_backups",
    "attachments", "audio_cache", "assets", "images", "image_cache",
    "bootstrap-cache", "pastes", "composer-pastes", "terminal-sessions",
    "locks", "pending", "pending_messages", "plugin-data", "telemetry",
    "runtime", "sessions", "source-checks", ".deleted", ".archive", ".hub",
    ".locks",
}
SUFIXOS_EXCLUIDOS = (".lock", "-wal", "-shm", "-journal")
MSG_TERABOX = (
    "Terabox bloqueado: sem credencial/sessao do NMarlon — ver Decidir "
    "(DOCS/BACKUP-HERMES-TERABOX.md)."
)


def log(msg):
    print(msg, flush=True)


def eh_sqlite(caminho):
    try:
        with open(caminho, "rb") as f:
            return f.read(16) == b"SQLite format 3\x00"
    except OSError:
        return False


def copiar_sqlite(origem, destino):
    """Copia DB consistente com o Hermes rodando.

    Copia os arquivos .db/.db-wal/.db-shm para a pasta temp e abre a copia com
    sqlite para o SQLite aplicar/checkpointar o WAL, deixando um .db unico e
    consistente no zip (nunca -wal/-shm soltos). A API backup() foi testada e
    estourou o orcamento (>110 s por state.db neste disco); a copia bruta leva
    ~6 s e o checkpoint consolida o WAL.
    """
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    tmp_local = destino + ".walcopy"
    os.makedirs(tmp_local, exist_ok=True)
    base = os.path.join(tmp_local, "db.sqlite")
    shutil.copyfile(origem, base)
    for suf in ("-wal", "-shm"):
        extra = origem + suf
        if os.path.isfile(extra):
            try:
                shutil.copyfile(extra, base + suf)
            except OSError:
                pass
    con = sqlite3.connect(base, timeout=30)
    try:
        con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
    finally:
        con.close()
    os.replace(base, destino)
    shutil.rmtree(tmp_local, ignore_errors=True)


def coletar(hermes_home):
    """Devolve lista de (caminho_no_zip, origem_no_disco, eh_sqlite)."""
    itens = []

    def add_arquivo(origem, arcname):
        if origem.endswith(SUFIXOS_EXCLUIDOS):
            return
        base = os.path.basename(origem)
        if base.endswith(SUFIXOS_EXCLUIDOS):
            return
        if os.path.basename(os.path.dirname(origem)) == ".curator_backups":
            return
        sq = origem.lower().endswith((".db", ".sqlite")) and eh_sqlite(origem)
        itens.append((arcname, origem, sq))

    for nome in ARQUIVOS_TOPO:
        p = os.path.join(hermes_home, nome)
        if os.path.isfile(p):
            add_arquivo(p, nome)
    p_state = os.path.join(hermes_home, STATE_DB)
    if os.path.isfile(p_state):
        add_arquivo(p_state, STATE_DB)

    for d in DIRS_TOPO:
        raiz = os.path.join(hermes_home, d)
        if not os.path.isdir(raiz):
            continue
        for atual, dirs, files in os.walk(raiz):
            dirs[:] = sorted(
                x for x in dirs
                if x not in DIRS_EXCLUIDOS
                and not x.startswith(".curator_")
                and not x.startswith("eprof-cdp")
            )
            for f in sorted(files):
                if f.endswith(SUFIXOS_EXCLUIDOS):
                    continue
                if f.startswith(".env.bak-") or f.startswith("config.yaml.bak-"):
                    continue
                origem = os.path.join(atual, f)
                rel = os.path.relpath(origem, hermes_home).replace("\\", "/")
                add_arquivo(origem, rel)
    return itens


def sha256(caminho):
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(1024 * 1024), b""):
            h.update(bloco)
    return h.hexdigest()


def rotacionar(destino, manter):
    zips = []
    for n in os.listdir(destino):
        if n.startswith(PREFIXO) and n.endswith(".zip"):
            p = os.path.join(destino, n)
            if os.path.isfile(p):
                zips.append((os.path.getmtime(p), n, p))
    zips.sort()
    apagados = []
    while len(zips) > manter:
        _, nome, p = zips.pop(0)
        os.remove(p)
        apagados.append(nome)
    return apagados


def gravar_log(destino, ts_iso, arquivo, bytes_, hash_, duracao, exit_code):
    linha = (
        f"{ts_iso} arquivo={arquivo} bytes={bytes_} sha256={hash_} "
        f"duracao_s={duracao:.1f} exit={exit_code}\n"
    )
    with open(os.path.join(destino, LOG_NOME), "a", encoding="utf-8") as f:
        f.write(linha)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Backup local do Hermes Agent")
    ap.add_argument("--destino", default=DESTINO_PADRAO)
    ap.add_argument("--manter", type=int, default=MANTER_PADRAO)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--enviar", action="store_true")
    args = ap.parse_args(argv)

    if args.enviar:
        log(MSG_TERABOX)
        return 3
    if args.manter < 1:
        log("ERRO: --manter deve ser >= 1")
        return 1
    if not os.path.isdir(HERMES_HOME):
        log(f"ERRO: HERMES_HOME nao encontrado: {HERMES_HOME}")
        return 1

    inicio = time.time()
    agora = _dt.datetime.now(_dt.timezone.utc)
    ts_iso = agora.strftime("%Y-%m-%dT%H:%M:%SZ")
    nome_zip = f"{PREFIXO}{agora.strftime('%Y%m%dT%H%M%SZ')}.zip"
    tmp_db = tempfile.mkdtemp(prefix="hermes-bkp-sql-")
    try:
        itens = coletar(HERMES_HOME)
        total_listado = sum(os.path.getsize(o) for _, o, _ in itens)
        if args.dry_run:
            log(f"[dry-run] origem={HERMES_HOME} destino={args.destino} manter={args.manter}")
            resumo = {}
            for arc, orig, sq in itens:
                chave = arc.split("/")[0] if "/" in arc else arc
                cnt, tam = resumo.get(chave, (0, 0))
                resumo[chave] = (cnt + 1, tam + os.path.getsize(orig))
            for chave in sorted(resumo):
                cnt, tam = resumo[chave]
                log(f"[dry-run]   {chave}: {cnt} item(ns), {tam} B")
            log(f"[dry-run] {len(itens)} itens, {total_listado} bytes nao comprimidos; "
                f"zip NAO gravado; log NAO escrito; exit=0")
            return 0

        os.makedirs(args.destino, exist_ok=True)
        destino_zip = os.path.join(args.destino, nome_zip)
        tmp_zip = destino_zip + ".tmp"
        idx_sql = 0
        with zipfile.ZipFile(tmp_zip, "w", zipfile.ZIP_DEFLATED, compresslevel=1) as zf:
            for arc, orig, sq in itens:
                if sq:
                    idx_sql += 1
                    dest = os.path.join(tmp_db, f"db_{idx_sql}.sqlite")
                    copiar_sqlite(orig, dest)
                    try:
                        zf.write(dest, arc)
                    finally:
                        try:
                            os.remove(dest)
                        except OSError:
                            pass
                else:
                    try:
                        zf.write(orig, arc)
                    except FileNotFoundError:
                        log(f"AVISO: origem sumiu durante zip, re-tentando: {arc}")
                        zf.write(orig, arc)
        os.replace(tmp_zip, destino_zip)
        tam = os.path.getsize(destino_zip)
        hash_ = sha256(destino_zip)
        apagados = rotacionar(args.destino, args.manter)
        duracao = time.time() - inicio
        gravar_log(args.destino, ts_iso, nome_zip, tam, hash_, duracao, 0)
        log(f"arquivo={destino_zip}")
        log(f"bytes={tam} sha256={hash_} itens={len(itens)} "
            f"origem_bytes={total_listado} duracao_s={duracao:.1f}")
        log(f"rotacao(manter={args.manter}): apagados={apagados or 'nenhum'}")
        log("exit=0")
        return 0
    except Exception as e:  # noqa: BLE001
        duracao = time.time() - inicio
        try:
            if args.dry_run:
                pass
            elif os.path.isdir(args.destino):
                for _n in os.listdir(args.destino):
                    if _n.endswith(".zip.tmp"):
                        try:
                            os.remove(os.path.join(args.destino, _n))
                        except OSError:
                            pass
                gravar_log(args.destino, ts_iso, nome_zip, 0, "-", duracao, 1)
        except OSError:
            pass
        log(f"ERRO: {type(e).__name__}: {e}")
        return 1
    finally:
        shutil.rmtree(tmp_db, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
