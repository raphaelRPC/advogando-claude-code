#!/usr/bin/env python3
"""Gera 04-escritorio/painel-prazos.html a partir de 04-escritorio/prazos.md.

Uso (a partir da sede do escritório):
  python3 gerar_painel.py                 # sede = pasta atual
  python3 gerar_painel.py --sede "/caminho/da/sede"

Lê a primeira tabela de prazos.md cujo cabeçalho contém "Data-limite", preenche o modelo
assets/painel-template.html e grava uma página autocontida (sem internet, sem dependências).
Os dias restantes e a urgência são recalculados no navegador, na data em que o painel é aberto.
"""
import argparse
import html
import json
import re
import sys
import unicodedata
from datetime import datetime
from pathlib import Path

PASTA_SKILL = Path(__file__).resolve().parent.parent
MODELO = PASTA_SKILL / "assets" / "painel-template.html"
FERIADOS_PLUGIN = PASTA_SKILL.parent / "triagem-publicacao" / "references" / "feriados-nacionais.md"
DATA_ISO = re.compile(r"\d{4}-\d{2}-\d{2}")


def norm(s):
    s = unicodedata.normalize("NFD", s or "")
    return "".join(c for c in s if unicodedata.category(c) != "Mn").lower().strip()


def chave(cab):
    c = norm(cab)
    if "limite" in c or c.startswith("data-limite") or c.startswith("prazo"):
        return "prazo"
    for k, alvos in (("processo", ["processo"]), ("orgao", ["orgao", "tribunal", "vara"]),
                     ("cliente", ["cliente", "parte"]), ("ato", ["ato"]),
                     ("publicacao", ["publicacao", "disponibilizacao"]), ("providencia", ["providencia"]),
                     ("urgencia", ["urgencia"]), ("status", ["status", "situacao"])):
        if any(c.startswith(a) for a in alvos):
            return k
    return None


def celulas(linha):
    linha = linha.strip()
    if linha.startswith("|"):
        linha = linha[1:]
    if linha.endswith("|"):
        linha = linha[:-1]
    return [c.strip() for c in linha.split("|")]


def ler_prazos(arq):
    linhas = arq.read_text(encoding="utf-8").splitlines()
    for i, l in enumerate(linhas):
        if l.strip().startswith("|") and "limite" in norm(l):
            chaves = [chave(c) for c in celulas(l)]
            dados = []
            for l2 in linhas[i + 1:]:
                if not l2.strip().startswith("|"):
                    break
                cs = celulas(l2)
                if all(re.fullmatch(r":?-{2,}:?", c) for c in cs if c):
                    continue
                item = {k: "" for k in ("prazo", "processo", "orgao", "cliente", "ato", "publicacao",
                                        "providencia", "urgencia", "status")}
                for k, v in zip(chaves, cs):
                    if k:
                        item[k] = v
                if any(item.values()):
                    dados.append(item)
            return dados, True
    return [], False


def feriados(sede):
    nacionais, foro = set(), set()
    if FERIADOS_PLUGIN.exists():
        nacionais = set(DATA_ISO.findall(FERIADOS_PLUGIN.read_text(encoding="utf-8")))
    arq = Path(sede) / "04-escritorio" / "prazos.md"
    dentro = False
    for linha in arq.read_text(encoding="utf-8").splitlines():
        if linha.startswith("## "):
            dentro = "feriados do foro" in norm(linha)
        elif dentro:
            foro |= set(DATA_ISO.findall(linha))
    return sorted(nacionais | foro), len(nacionais), len(foro)


def nome_escritorio(sede):
    arq = Path(sede) / "CLAUDE.md"
    if arq.exists():
        for linha in arq.read_text(encoding="utf-8").splitlines():
            if linha.startswith("# "):
                nome = linha[2:].strip()
                return "" if "PREENCHER" in nome.upper() else nome
    return ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sede", default=".")
    a = ap.parse_args()
    sede = Path(a.sede).resolve()
    prazos = sede / "04-escritorio" / "prazos.md"
    if not prazos.exists():
        sys.exit(f"Não encontrei {prazos}. Rode na pasta da sede ou crie 04-escritorio/prazos.md.")
    if not MODELO.exists():
        sys.exit(f"Modelo do painel não encontrado em {MODELO}.")
    dados, achou = ler_prazos(prazos)
    if not achou:
        sys.exit("Não encontrei a tabela de prazos (cabeçalho com 'Data-limite') em 04-escritorio/prazos.md.")
    lista_feriados, n_nac, n_foro = feriados(sede)
    seguro = lambda obj: json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")
    pagina = (MODELO.read_text(encoding="utf-8")
              .replace("__DADOS_JSON__", seguro(dados))
              .replace("__FERIADOS_JSON__", seguro(lista_feriados))
              .replace("__ESCRITORIO__", html.escape(nome_escritorio(sede)))
              .replace("__GERADO_EM__", datetime.now().strftime("%d/%m/%Y às %H:%M")))
    saida = sede / "04-escritorio" / "painel-prazos.html"
    saida.write_text(pagina, encoding="utf-8")
    abertos = sum(1 for d in dados if not re.search(r"cumprid|encerrad|arquivad", norm(d["status"])))
    print(f"Painel gerado: {saida}")
    print(f"Linhas lidas: {len(dados)} · em aberto: {abertos} · cumpridas: {len(dados) - abertos}")
    if n_nac == 0:
        print("Aviso: lista de feriados nacionais do plugin não encontrada; só fins de semana serão pulados.")
    if n_foro == 0:
        print("Aviso: nenhum feriado do foro cadastrado em 04-escritorio/prazos.md; confira feriados estaduais e municipais.")


if __name__ == "__main__":
    main()
