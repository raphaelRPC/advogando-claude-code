#!/usr/bin/env python3
"""Estimativa de data-limite de prazo processual em dias úteis. Apoio, nunca contagem oficial.

Uso (rodar a partir da sede do escritório):
  python3 prazo.py calcular --publicacao 2026-09-08 --dias 15
  python3 prazo.py calcular --disponibilizacao 2026-09-04 --dias 15
  python3 prazo.py calcular --publicacao 2026-09-08 --dias 5 --corridos
  python3 prazo.py restantes --ate 2026-09-29
  python3 prazo.py restantes --ate 2026-10-06 --audiencia

Regras aplicadas (conferir sempre no sistema do tribunal):
  - Disponibilização no diário eletrônico: considera-se publicada no primeiro dia útil
    seguinte (Lei 11.419/2006, art. 4º, §3º; CPC, art. 224, §2º; DJEN: Resolução CNJ 455/2022).
  - O prazo começa no primeiro dia útil seguinte à publicação (CPC, art. 224, §3º).
  - Dias úteis: exclui sábados, domingos, feriados nacionais do plugin e feriados do foro
    listados na seção "## Feriados do foro" de 04-escritorio/prazos.md (CPC, art. 219).
  - Suspensão de 20/12 a 20/01 (CPC, art. 220; CLT, art. 775-A). Desligue com --sem-suspensao.
  - --corridos: conta dias corridos e, se o último dia não for útil, prorroga para o próximo útil.
  - Urgência: vermelha (vencido ou até 5 dias úteis restantes; audiência em até 7 dias corridos),
    amarela (6 a 15 dias úteis), verde (mais de 15).
Toda saída leva [VERIFICAR NO SISTEMA].
"""
import argparse
import json
import re
import sys
from datetime import date, timedelta
from pathlib import Path

PASTA_SKILL = Path(__file__).resolve().parent.parent
FERIADOS_PLUGIN = PASTA_SKILL / "references" / "feriados-nacionais.md"
DATA_ISO = re.compile(r"(\d{4})-(\d{2})-(\d{2})")


def ler_datas(texto):
    datas = set()
    for m in DATA_ISO.finditer(texto):
        try:
            datas.add(date(int(m[1]), int(m[2]), int(m[3])))
        except ValueError:
            pass
    return datas


def feriados_do_foro(sede):
    arq = Path(sede) / "04-escritorio" / "prazos.md"
    if not arq.exists():
        return set(), False
    dentro, linhas = False, []
    for linha in arq.read_text(encoding="utf-8").splitlines():
        if linha.startswith("## "):
            dentro = "feriados do foro" in linha.lower()
            continue
        if dentro:
            linhas.append(linha)
    return ler_datas("\n".join(linhas)), True


def carregar_feriados(sede):
    nac = ler_datas(FERIADOS_PLUGIN.read_text(encoding="utf-8")) if FERIADOS_PLUGIN.exists() else set()
    foro, achou_prazos = feriados_do_foro(sede)
    return nac | foro, len(nac), len(foro), achou_prazos


def suspenso(d):
    return (d.month == 12 and d.day >= 20) or (d.month == 1 and d.day <= 20)


def eh_util(d, feriados, com_suspensao):
    if d.weekday() >= 5 or d in feriados:
        return False
    if com_suspensao and suspenso(d):
        return False
    return True


def proximo_util(d, feriados, com_suspensao):
    d = d + timedelta(days=1)
    while not eh_util(d, feriados, com_suspensao):
        d += timedelta(days=1)
    return d


def iso(s):
    try:
        return date.fromisoformat(s)
    except ValueError:
        sys.exit(f"Data inválida: {s}. Use AAAA-MM-DD.")


def br(d):
    return d.strftime("%d/%m/%Y")


def restantes(ate, hoje, feriados, com_suspensao, audiencia=False):
    if ate < hoje:
        return {"dias_uteis_restantes": None, "dias_corridos_restantes": (ate - hoje).days,
                "situacao": "vencido", "urgencia": "vermelha"}
    uteis, d = 0, hoje
    while d < ate:
        d += timedelta(days=1)
        if eh_util(d, feriados, com_suspensao):
            uteis += 1
    corridos = (ate - hoje).days
    if audiencia and corridos <= 7:
        urg = "vermelha"
    elif uteis <= 5:
        urg = "vermelha"
    elif uteis <= 15:
        urg = "amarela"
    else:
        urg = "verde"
    situacao = "vence hoje" if ate == hoje else "em curso"
    return {"dias_uteis_restantes": uteis, "dias_corridos_restantes": corridos,
            "situacao": situacao, "urgencia": urg}


def calcular(a, feriados, com_suspensao):
    if a.disponibilizacao:
        disp = iso(a.disponibilizacao)
        pub = proximo_util(disp, feriados, com_suspensao)
    else:
        disp = None
        pub = iso(a.publicacao)
    inicio = proximo_util(pub, feriados, com_suspensao)
    pulados = []
    if a.corridos:
        fim, contados = inicio, 1
        while contados < a.dias:
            fim += timedelta(days=1)
            if com_suspensao and suspenso(fim):
                pulados.append(fim)
                continue
            contados += 1
        while not eh_util(fim, feriados, com_suspensao):
            pulados.append(fim)
            fim += timedelta(days=1)
    else:
        fim, contados = inicio, 1
        while contados < a.dias:
            fim += timedelta(days=1)
            if eh_util(fim, feriados, com_suspensao):
                contados += 1
            elif fim.weekday() < 5:
                pulados.append(fim)
    return disp, pub, inicio, fim, pulados


def main():
    ap = argparse.ArgumentParser(description="Estimativa de prazo. Apoio: conferir no sistema.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("calcular")
    g = c.add_mutually_exclusive_group(required=True)
    g.add_argument("--publicacao", help="data da publicação, AAAA-MM-DD")
    g.add_argument("--disponibilizacao", help="data da disponibilização no diário eletrônico, AAAA-MM-DD")
    c.add_argument("--dias", type=int, required=True)
    c.add_argument("--corridos", action="store_true")
    r = sub.add_parser("restantes")
    r.add_argument("--ate", required=True, help="data-limite ou data da audiência, AAAA-MM-DD")
    r.add_argument("--audiencia", action="store_true")
    for p in (c, r):
        p.add_argument("--sede", default=".", help="pasta da sede (padrão: pasta atual)")
        p.add_argument("--hoje", help="AAAA-MM-DD (padrão: data do computador)")
        p.add_argument("--sem-suspensao", action="store_true", help="não aplica a suspensão de 20/12 a 20/01")
        p.add_argument("--json", action="store_true")
    a = ap.parse_args()

    feriados, n_nac, n_foro, achou_prazos = carregar_feriados(a.sede)
    com_susp = not a.sem_suspensao
    hoje = iso(a.hoje) if a.hoje else date.today()
    avisos = []
    if n_nac == 0:
        avisos.append("Lista de feriados nacionais do plugin não encontrada: só sábados e domingos foram excluídos.")
    if not achou_prazos:
        avisos.append("04-escritorio/prazos.md não encontrado na sede: feriados do foro não considerados.")
    elif n_foro == 0:
        avisos.append("Nenhum feriado do foro cadastrado em 04-escritorio/prazos.md: confira feriados estaduais e municipais.")

    if a.cmd == "calcular":
        disp, pub, inicio, fim, pulados = calcular(a, feriados, com_susp)
        rest = restantes(fim, hoje, feriados, com_susp)
        saida = {
            "disponibilizacao": disp.isoformat() if disp else None,
            "publicacao": pub.isoformat(), "inicio": inicio.isoformat(), "data_limite": fim.isoformat(),
            "dias": a.dias, "contagem": "corridos" if a.corridos else "uteis",
            "dias_nao_uteis_no_periodo": [d.isoformat() for d in pulados],
            "hoje": hoje.isoformat(), **rest, "avisos": avisos, "marca": "[VERIFICAR NO SISTEMA]",
        }
        if a.json:
            print(json.dumps(saida, ensure_ascii=False, indent=2))
            return
        if disp:
            print(f"Disponibilização: {br(disp)} · publicação considerada: {br(pub)} (primeiro dia útil seguinte)")
        else:
            print(f"Publicação: {br(pub)}")
        print(f"Início da contagem: {br(inicio)} · {a.dias} dias {'corridos' if a.corridos else 'úteis'}")
        print(f"Data-limite estimada: {br(fim)} [VERIFICAR NO SISTEMA]")
        if pulados:
            print("Dias de semana não contados (feriado ou suspensão): " + ", ".join(br(d) for d in pulados))
    else:
        ate = iso(a.ate)
        rest = restantes(ate, hoje, feriados, com_susp, a.audiencia)
        saida = {"ate": ate.isoformat(), "hoje": hoje.isoformat(), **rest, "avisos": avisos,
                 "marca": "[VERIFICAR NO SISTEMA]"}
        if a.json:
            print(json.dumps(saida, ensure_ascii=False, indent=2))
            return
        print(f"Data: {br(ate)}{' (audiência)' if a.audiencia else ''} [VERIFICAR NO SISTEMA]")
    if rest["situacao"] == "vencido":
        print(f"Hoje: {br(hoje)} · VENCIDO · urgência: vermelha")
    else:
        print(f"Hoje: {br(hoje)} · dias úteis restantes: {rest['dias_uteis_restantes']} · "
              f"dias corridos: {rest['dias_corridos_restantes']} · {rest['situacao']} · urgência: {rest['urgencia']}")
    for av in avisos:
        print("Aviso: " + av)


if __name__ == "__main__":
    main()
