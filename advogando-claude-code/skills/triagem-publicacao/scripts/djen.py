#!/usr/bin/env python3
"""Consulta a API pública de comunicações do DJEN (Comunica API do PJe) e imprime as publicações.

Uso:
  python3 djen.py --oab 12345 --uf PR                       # período: hoje
  python3 djen.py --oab 12345 --uf PR --inicio 2026-09-01 --fim 2026-09-08
  python3 djen.py --processo 0001234-56.2026.5.09.0005 --inicio 2026-09-01 --fim 2026-09-30
  python3 djen.py --oab 12345 --uf PR --dias 4                # últimos 4 dias corridos
  python3 djen.py ... --json                                 # saída bruta em JSON

A API é pública e não exige chave nem login. Só consulta: não dá ciência, não altera nada.
Campos confirmados em consulta real:
numeroprocessocommascara, numero_processo, siglaTribunal, nomeOrgao, tipoComunicacao,
tipoDocumento, nomeClasse, data_disponibilizacao, texto, link, destinatarios, destinatarioadvogados.
Os nomes dos parâmetros de filtro são sensíveis a maiúsculas: numeroOab e ufOab. Se a grafia mudar,
a API ignora o filtro em silêncio e devolve o diário inteiro. Por isso a trava de 500 resultados.
"""
import argparse
import json
import sys
import urllib.parse
import urllib.request
from datetime import date, timedelta

BASE = "https://comunicaapi.pje.jus.br/api/v1/comunicacao"
LIMITE_SANIDADE = 500


def campo(item, *nomes, default=""):
    for n in nomes:
        if n in item and item[n] not in (None, ""):
            return item[n]
    return default


def consultar(params):
    todos, pagina = [], 1
    while True:
        q = dict(params, pagina=pagina, itensPorPagina=100)
        url = BASE + "?" + urllib.parse.urlencode(q)
        req = urllib.request.Request(url, headers={"User-Agent": "advogando-claude-code/1.0", "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = json.loads(r.read().decode("utf-8"))
        itens = data.get("items") or data.get("itens") or []
        todos.extend(itens)
        if len(todos) > LIMITE_SANIDADE:
            sys.exit(f"Parei: mais de {LIMITE_SANIDADE} publicações. O filtro provavelmente não foi aplicado. "
                     "Confira OAB, UF e período antes de tentar de novo.")
        total = data.get("count") or data.get("total") or len(todos)
        if len(itens) < 100 or len(todos) >= total:
            break
        pagina += 1
    return todos


def para_markdown(itens, params):
    linhas = [f"# Publicações DJEN · {params['dataDisponibilizacaoInicio']} a {params['dataDisponibilizacaoFim']}", "",
              f"Total: {len(itens)}", ""]
    for i, it in enumerate(itens, 1):
        partes = it.get("destinatarios") or []
        partes_txt = "; ".join(f"{p.get('nome', '')} ({p.get('polo', '')})" for p in partes if isinstance(p, dict))
        advs = it.get("destinatarioadvogados") or []
        advs_txt = "; ".join(
            f"{(a.get('advogado') or {}).get('nome', '')} OAB {(a.get('advogado') or {}).get('numero_oab', '')}/"
            f"{(a.get('advogado') or {}).get('uf_oab', '')}" for a in advs if isinstance(a, dict))
        texto = campo(it, "texto")
        linhas += [
            f"## {i}. {campo(it, 'numeroprocessocommascara', 'numero_processo', 'numeroProcesso') or '[sem número]'} · {campo(it, 'siglaTribunal', 'sigla_tribunal')}",
            "",
            f"- **Órgão:** {campo(it, 'nomeOrgao', 'nome_orgao')}",
            f"- **Tipo:** {campo(it, 'tipoComunicacao', 'tipo_comunicacao')} · {campo(it, 'tipoDocumento')}",
            f"- **Classe:** {campo(it, 'nomeClasse', 'nome_classe')}",
            f"- **Disponibilização:** {campo(it, 'data_disponibilizacao', 'datadisponibilizacao', 'dataDisponibilizacao')}",
            f"- **Partes:** {partes_txt}",
            f"- **Advogados:** {advs_txt}",
            f"- **Link:** {campo(it, 'link')}",
            "", "**Texto:**", "", texto.strip() if isinstance(texto, str) else str(texto), "", "---", ""]
    return "\n".join(linhas)


def main():
    ap = argparse.ArgumentParser(description="Consulta pública ao DJEN. Só leitura.")
    ap.add_argument("--oab", help="número da OAB, só dígitos")
    ap.add_argument("--uf", help="UF da OAB, ex. PR")
    ap.add_argument("--processo", help="número do processo (formato CNJ)")
    ap.add_argument("--tribunal", help="sigla do tribunal, ex. TJPR, TRT9")
    ap.add_argument("--inicio", help="AAAA-MM-DD (padrão: hoje)")
    ap.add_argument("--fim", help="AAAA-MM-DD (padrão: igual ao início)")
    ap.add_argument("--dias", type=int, help="últimos N dias corridos, incluindo hoje")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    if not a.processo and not (a.oab and a.uf):
        sys.exit("Informe --oab e --uf, ou --processo.")
    hoje = date.today()
    if a.dias:
        inicio, fim = (hoje - timedelta(days=a.dias - 1)).isoformat(), hoje.isoformat()
    else:
        inicio = a.inicio or hoje.isoformat()
        fim = a.fim or inicio
    params = {"dataDisponibilizacaoInicio": inicio, "dataDisponibilizacaoFim": fim}
    if a.oab and a.uf:
        params["numeroOab"] = "".join(ch for ch in a.oab if ch.isdigit())
        params["ufOab"] = a.uf.upper()
    if a.processo:
        params["numeroProcesso"] = a.processo
    if a.tribunal:
        params["siglaTribunal"] = a.tribunal.upper()

    try:
        itens = consultar(params)
    except Exception as e:  # rede fora, 429, mudança na API
        sys.exit(f"Não consegui consultar o DJEN: {e}. Se for erro 429, espere um minuto e tente de novo.")
    if a.json:
        print(json.dumps({"params": params, "items": itens}, ensure_ascii=False, indent=2))
    else:
        print(para_markdown(itens, params))


if __name__ == "__main__":
    main()
