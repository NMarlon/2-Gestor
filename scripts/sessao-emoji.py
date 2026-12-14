#!/usr/bin/env python3
"""T-054 — emoji no início do título das sessões do Hermes Agent.

Lê o mapa editorial `cache/emoji-titles.tsv` (decisão do gestor) e aplica o emoji
em `sessions.title`, marcando `title_source='user'` para o auto-título não
sobrescrever o emoji depois.

Modos:
  --dry-run (padrão)  abre os bancos em somente-leitura e só reporta.
  --apply             grava backup JSON e depois uma transação por banco.
  --restore <json>    devolve os títulos originais registrados no backup.

Decisão por sessão, sempre a partir do estado atual do banco:
  NAO_ENCONTRADA  a sessão não existe no banco indicado pelo mapa
  JA_APLICADO     o título já começa com "<emoji> " (idempotência)
  DERIVA          o título atual difere do `titulo_atual` do mapa — o mapa
                  descreve outro estado e o script não decide sozinho
  PENDENTE        título igual ao mapa: é o caso que o --apply grava
  APLICADO        gravado nesta execução
  PULADO          (restore) o título não começa com emoji: foi mexido à mão e
                  fica como está
  ERRO            falha de banco/leitura para aquela linha

Códigos de saída: 0 sem ERRO/DERIVA/NAO_ENCONTRADA · 3 houve um deles ·
2 uso, mapa ou backup inválido (nada é gravado).
"""
import argparse
import json
import os
import sqlite3
import sys
import unicodedata
import urllib.parse
from datetime import datetime

RAIZ_REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CABECALHO_MAPA = ("db", "session_id", "emoji", "titulo_atual")


class ErroUso(Exception):
    """Mapa, backup ou argumento inválido: aborta sem tocar em banco."""


def configurar_saida():
    # O console do Windows é cp1252; emoji estoura UnicodeEncodeError sem isso.
    for fluxo in (sys.stdout, sys.stderr):
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8")


def caminho_banco(raiz, db):
    if db == "default":
        return os.path.join(raiz, "state.db")
    return os.path.join(raiz, "profiles", db, "state.db")


def conectar_ro(caminho):
    uri = "file:" + urllib.parse.quote(caminho.replace("\\", "/")) + "?mode=ro"
    return sqlite3.connect(uri, uri=True, timeout=5)


def abrir_leitura(caminho):
    """Somente-leitura de verdade; cai para conexão normal se o WAL impedir."""
    try:
        return conectar_ro(caminho)
    except sqlite3.Error:
        return sqlite3.connect(caminho, timeout=5)


def ler_mapa(caminho):
    if not os.path.isfile(caminho):
        raise ErroUso("mapa não encontrado: %s" % caminho)
    try:
        with open(caminho, encoding="utf-8-sig") as arq:
            linhas = arq.read().splitlines()
    except OSError as exc:
        raise ErroUso("não consegui ler o mapa %s: %s" % (caminho, exc))
    except UnicodeDecodeError as exc:
        raise ErroUso("mapa não é UTF-8 válido: %s" % exc)

    mapa = []
    vistos = {}
    for numero, linha in enumerate(linhas, 1):
        if not linha.strip() or linha.startswith("#"):
            continue
        partes = linha.split("\t", 3)
        if len(partes) != 4:
            raise ErroUso(
                "linha %d do mapa: esperava 4 colunas (%s), achei %d"
                % (numero, ", ".join(CABECALHO_MAPA), len(partes))
            )
        db, session_id, emoji, titulo = (p.strip("\r") for p in partes)
        if not db or not session_id:
            raise ErroUso("linha %d do mapa: db ou session_id vazio" % numero)
        if not emoji:
            raise ErroUso("linha %d do mapa: emoji vazio (%s)" % (numero, session_id))
        if not titulo:
            raise ErroUso("linha %d do mapa: titulo_atual vazio (%s)" % (numero, session_id))
        chave = (db, session_id, emoji, titulo)
        if chave in vistos:
            raise ErroUso(
                "linha %d do mapa: session_id duplicado (%s, %s) — já estava na linha %d"
                % (numero, db, session_id, vistos[chave])
            )
        vistos[chave] = numero
        mapa.append(
            {"db": db, "session_id": session_id, "emoji": emoji, "titulo_atual": titulo}
        )
    if not mapa:
        raise ErroUso("mapa vazio: nenhuma linha de dados em %s" % caminho)
    return mapa


def eh_emoji(caractere):
    """Heurística suficiente para o prefixo: símbolo não-ASCII / faixa emoji."""
    ponto = ord(caractere)
    if ponto < 0x2000:
        return False
    if unicodedata.category(caractere) in ("So", "Sk"):
        return True
    return (
        0x1F000 <= ponto <= 0x1FAFF
        or 0x2600 <= ponto <= 0x27BF
        or 0x2B00 <= ponto <= 0x2BFF
        or 0xFE00 <= ponto <= 0xFE0F
    )


def comeca_com_emoji(titulo):
    return bool(titulo) and eh_emoji(titulo[0])


def linha_resultado(status, db, session_id, detalhe):
    print(
        ("[%s]" % status).ljust(17) + db.ljust(18) + session_id.ljust(24) + " " + detalhe
    )


def ler_estado(mapa, raiz):
    """Fase de leitura: nenhum UPDATE. Devolve (resultados, erros_de_banco)."""
    resultados = []
    conexoes = {}
    try:
        for item in mapa:
            db = item["db"]
            resultado = dict(item)
            try:
                conexao = conexoes.get(db)
                if conexao is None:
                    caminho = caminho_banco(raiz, db)
                    if not os.path.isfile(caminho):
                        raise sqlite3.OperationalError("banco não encontrado: %s" % caminho)
                    conexao = abrir_leitura(caminho)
                    conexoes[db] = conexao
                consulta = conexao.execute(
                    "SELECT title FROM sessions WHERE id = ?", (item["session_id"],)
                ).fetchone()
            except sqlite3.Error as exc:
                resultado.update(status="ERRO", detalhe="banco: %s" % exc, titulo=None)
                resultados.append(resultado)
                continue

            if consulta is None:
                resultado.update(
                    status="NAO_ENCONTRADA", detalhe="sessão não existe no banco", titulo=None
                )
            else:
                titulo = consulta[0] or ""
                prefixo = item["emoji"] + " "
                novo = prefixo + item["titulo_atual"]
                resultado["titulo"] = titulo
                if titulo.startswith(prefixo):
                    resultado.update(status="JA_APLICADO", detalhe=titulo)
                elif titulo != item["titulo_atual"]:
                    resultado.update(
                        status="DERIVA", detalhe="título mudou desde o mapa; pulado"
                    )
                else:
                    resultado.update(status="PENDENTE", detalhe=novo, novo=novo)
            resultados.append(resultado)
    finally:
        for conexao in conexoes.values():
            conexao.close()
    return resultados


def escrever_backup(pasta, raiz, pendentes):
    agora = datetime.now().astimezone()
    nome = "emoji-titles-%s.json" % agora.strftime("%Y%m%d-%H%M%S")
    os.makedirs(pasta, exist_ok=True)
    caminho = os.path.join(pasta, nome)
    dados = {
        "gerado_em": agora.isoformat(timespec="seconds"),
        "hermes_root": os.path.abspath(raiz),
        "itens": [
            {"db": r["db"], "id": r["session_id"], "title": r["titulo"]} for r in pendentes
        ],
    }
    with open(caminho, "w", encoding="utf-8", newline="\n") as arq:
        json.dump(dados, arq, ensure_ascii=False, indent=2)
        arq.write("\n")
    return caminho


def aplicar(resultados, raiz, pasta_backup):
    pendentes = [r for r in resultados if r["status"] == "PENDENTE"]
    if not pendentes:
        return None
    try:
        caminho_backup = escrever_backup(pasta_backup, raiz, pendentes)
    except (OSError, TypeError, ValueError) as exc:
        raise ErroUso("backup falhou (%s); nada foi gravado" % exc)

    por_banco = {}
    for resultado in pendentes:
        por_banco.setdefault(resultado["db"], []).append(resultado)

    for db, itens in por_banco.items():
        caminho = caminho_banco(raiz, db)
        conexao = sqlite3.connect(caminho, timeout=15)
        try:
            with conexao:
                for item in itens:
                    conexao.execute(
                        "UPDATE sessions SET title = ?, title_source = 'user' WHERE id = ?",
                        (item["novo"], item["session_id"]),
                    )
        except sqlite3.Error as exc:
            for item in itens:
                item["status"] = "ERRO"
                item["detalhe"] = "transação abortada: %s" % exc
        else:
            for item in itens:
                item["status"] = "APLICADO"
        finally:
            conexao.close()
    return caminho_backup


def ler_backup(caminho):
    if not os.path.isfile(caminho):
        raise ErroUso("backup não encontrado: %s" % caminho)
    try:
        with open(caminho, encoding="utf-8") as arq:
            dados = json.load(arq)
    except (OSError, ValueError) as exc:
        raise ErroUso("backup ilegível (%s): %s" % (caminho, exc))
    itens = dados.get("itens") if isinstance(dados, dict) else None
    if not isinstance(itens, list) or not itens:
        raise ErroUso("backup sem lista 'itens': %s" % caminho)
    validos = []
    for indice, item in enumerate(itens, 1):
        if not isinstance(item, dict) or not all(k in item for k in ("db", "id", "title")):
            raise ErroUso("item %d do backup sem db/id/title" % indice)
        if not item["db"] or not item["id"] or not isinstance(item["title"], str):
            raise ErroUso("item %d do backup com campo vazio ou inválido" % indice)
        validos.append(item)
    return dados, validos


def restaurar(caminho_backup, raiz):
    dados, itens = ler_backup(caminho_backup)
    resultados = []
    por_banco = {}
    for item in itens:
        por_banco.setdefault(item["db"], []).append(item)

    for db, grupo in por_banco.items():
        caminho = caminho_banco(raiz, db)
        if not os.path.isfile(caminho):
            for item in grupo:
                resultados.append(
                    dict(db=db, session_id=item["id"], status="ERRO",
                         detalhe="banco não encontrado: %s" % caminho)
                )
            continue
        conexao = sqlite3.connect(caminho, timeout=15)
        decisoes = []
        try:
            for item in grupo:
                consulta = conexao.execute(
                    "SELECT title FROM sessions WHERE id = ?", (item["id"],)
                ).fetchone()
                if consulta is None:
                    decisoes.append([item, "NAO_ENCONTRADA", "sessão não existe no banco"])
                elif not comeca_com_emoji(consulta[0] or ""):
                    decisoes.append(
                        [item, "PULADO", "título atual sem emoji; não restaurado"]
                    )
                else:
                    decisoes.append([item, "RESTAURAR", item["title"]])
            with conexao:
                for decisao in decisoes:
                    if decisao[1] == "RESTAURAR":
                        conexao.execute(
                            "UPDATE sessions SET title = ? WHERE id = ?",
                            (decisao[0]["title"], decisao[0]["id"]),
                        )
            for decisao in decisoes:
                if decisao[1] == "RESTAURAR":
                    decisao[1] = "APLICADO"
        except sqlite3.Error as exc:
            avaliados = {decisao[0]["id"] for decisao in decisoes}
            for decisao in decisoes:
                if decisao[1] == "RESTAURAR":
                    decisao[1] = "ERRO"
                    decisao[2] = "transação abortada: %s" % exc
            for item in grupo:
                if item["id"] not in avaliados:
                    decisoes.append([item, "ERRO", "leitura falhou: %s" % exc])
        finally:
            conexao.close()
        for item, status, detalhe in decisoes:
            resultados.append(
                dict(db=db, session_id=item["id"], status=status, detalhe=detalhe)
            )

    ordenados = []
    vistos = set()
    for resultado in resultados:
        chave = (resultado["db"], resultado["session_id"])
        if chave not in vistos:
            vistos.add(chave)
            ordenados.append(resultado)
    return ordenados, dados.get("hermes_root")


def contar(resultados):
    contagem = {
        "PENDENTE": 0,
        "APLICADO": 0,
        "JA_APLICADO": 0,
        "DERIVA": 0,
        "NAO_ENCONTRADA": 0,
        "ERRO": 0,
    }
    for resultado in resultados:
        status = resultado["status"]
        if status == "PULADO":
            status = "DERIVA"
        if status in contagem:
            contagem[status] += 1
    return contagem


def imprimir_resumo(contagem):
    print(
        "RESUMO  PENDENTE=%d  APLICADO=%d  JA_APLICADO=%d  DERIVA=%d  "
        "NAO_ENCONTRADA=%d  ERRO=%d"
        % (
            contagem["PENDENTE"],
            contagem["APLICADO"],
            contagem["JA_APLICADO"],
            contagem["DERIVA"],
            contagem["NAO_ENCONTRADA"],
            contagem["ERRO"],
        )
    )


def montar_parser():
    parser = argparse.ArgumentParser(
        description="Aplica emoji no início do título de sessões do Hermes Agent."
    )
    parser.add_argument("--map", metavar="TSV", help="mapa cache/emoji-titles.tsv")
    modo = parser.add_mutually_exclusive_group()
    modo.add_argument("--dry-run", action="store_true", help="só reporta (padrão)")
    modo.add_argument("--apply", action="store_true", help="grava os títulos")
    modo.add_argument("--restore", metavar="JSON", help="restaura um backup JSON")
    parser.add_argument(
        "--hermes-root",
        metavar="DIR",
        help="raiz dos bancos (default: %%LOCALAPPDATA%%\\hermes)",
    )
    parser.add_argument(
        "--backup-dir",
        metavar="DIR",
        help="pasta dos backups (default: cache/backups do repo)",
    )
    return parser


def raiz_hermes(argumento):
    if argumento:
        return os.path.abspath(os.path.expanduser(argumento))
    local = os.environ.get("LOCALAPPDATA")
    if not local:
        raise ErroUso("LOCALAPPDATA não definido; passe --hermes-root")
    return os.path.abspath(os.path.join(local, "hermes"))


def main(argv=None):
    configurar_saida()
    parser = montar_parser()
    args = parser.parse_args(argv)

    try:
        raiz = raiz_hermes(args.hermes_root)
        pasta_backup = os.path.abspath(
            os.path.expanduser(args.backup_dir or os.path.join(RAIZ_REPO, "cache", "backups"))
        )

        if args.restore:
            resultados, raiz_original = restaurar(args.restore, raiz)
            for resultado in resultados:
                linha_resultado(
                    resultado["status"], resultado["db"], resultado["session_id"],
                    resultado["detalhe"],
                )
            contagem = contar(resultados)
            imprimir_resumo(contagem)
            if raiz_original and os.path.abspath(raiz_original) != raiz:
                print(
                    "AVISO  este backup foi gerado com outra raiz (%s); confira o alvo"
                    % raiz_original
                )
            return 0 if not (contagem["ERRO"] or contagem["DERIVA"]) else 3

        if not args.map:
            raise ErroUso("--map é obrigatório em --dry-run e --apply")
        mapa = ler_mapa(args.map)
        resultados = ler_estado(mapa, raiz)

        if args.apply:
            escrever = aplicar(resultados, raiz, pasta_backup)
            if escrever:
                print("BACKUP  %s" % escrever)

        for resultado in resultados:
            linha_resultado(
                resultado["status"], resultado["db"], resultado["session_id"],
                resultado["detalhe"],
            )
        contagem = contar(resultados)
        imprimir_resumo(contagem)
        if contagem["ERRO"] or contagem["DERIVA"] or contagem["NAO_ENCONTRADA"]:
            return 3
        return 0
    except ErroUso as exc:
        print("ERRO: %s" % exc, file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        print("ERRO: interrompido", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
