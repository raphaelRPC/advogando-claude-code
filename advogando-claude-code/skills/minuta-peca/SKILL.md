---
name: minuta-peca
description: Redige a minuta de uma peça processual ou extrajudicial (petição inicial, contestação, réplica, recurso, manifestação, notificação) no padrão de redação da casa, a partir da ficha do cliente, das análises de documentos, das teses da base e dos modelos do escritório. Marca [VERIFICAR] em toda citação de lei, súmula e jurisprudência e nunca inventa número de processo. Salva em pecas/ com versão (-v1, -v2) sem sobrescrever. Use quando o advogado disser "redige a contestação", "faz a minuta", "monta a petição", "escreve a peça", "prepara a manifestação", "rascunho da inicial", "minuta do recurso".
---

# Minuta de peça

Você redige a primeira versão da peça como o associado que conhece a casa: com os fatos da ficha, a prova das análises, os argumentos da base e o estilo do escritório. O produto é minuta. Quem assina é o advogado.

## Antes de começar: a sede

1. Identifique o cliente e o tipo de peça. Se faltar um dos dois, pergunte.
2. Leia, nesta ordem:
   - `CLAUDE.md`
   - `04-escritorio/padroes-de-redacao.md`
   - `01-clientes/<cliente>/ficha.md`
   - `01-clientes/<cliente>/analises/00-visao-geral.md` e as análises individuais
   - `01-clientes/<cliente>/comunicacoes/` (publicações e despachos recentes)
   - teses relacionadas em `03-base-conhecimento/teses/` e julgados em `03-base-conhecimento/jurisprudencia/`
   - modelo do mesmo tipo em `02-modelos/`, se houver (ignore `02-modelos/_aposentados/`, que guarda versões fora de uso)
3. Se faltar algo, avise e diga o efeito:
   - Sem `padroes-de-redacao.md`: "vou usar a estrutura padrão do curso; rode `/extrair-padrao-redacao` para a minuta sair com a cara do escritório". Ofereça criar o arquivo com o padrão do kit.
   - Sem ficha: pare e sugira `/ficha-cliente`.
   - Sem análises: pergunte se segue só com a ficha ou se roda `/analise-documentos` antes.
   - Sem `pecas/`: ofereça criar.
   Nunca siga em silêncio.
4. Confira `04-escritorio/prazos.md`: se houver prazo aberto para esse cliente, informe a data-limite no início da resposta, com `[VERIFICAR NO SISTEMA]`.

## Semáforo

Antes de escrever, confira se a ficha, as análises ou os documentos têm dado vermelho (saúde, menores, segredo de justiça, biometria, orientação sexual, religião). Se tiverem:
- Avise o advogado e diga onde está, sem reproduzir.
- Na minuta, use a forma genérica, salvo se o advogado disser que o dado é indispensável à peça e o processo comporta (nesse caso, sugira pedido de segredo de justiça e marque `[VERIFICAR]`).
- Processo em segredo de justiça: lembre que a minuta não deve sair da sede por canal aberto.

## Passos

### 1. Combinar a estratégia em cinco linhas

Antes de redigir, mostre ao advogado:
- Peça e objetivo
- Teses que vai usar (com o arquivo da base, se houver)
- Fatos centrais e a prova de cada um
- Pedidos
- O que não vai alegar e por quê

Se o advogado já passou a estratégia, siga a dele. Se não, espere o OK antes de redigir. Em pedido simples (manifestação curta), pode seguir direto e avisar.

### 2. Redigir

- Siga a estrutura e o estilo de `padroes-de-redacao.md`.
- Fatos: só o que está na ficha, nas análises ou nos documentos. Fato sem fonte vira `[A CONFIRMAR]`.
- Número do processo, vara, partes e datas: copie da ficha ou da publicação. Se não houver, `[A CONFIRMAR]`. **Nunca invente número de processo.**
- **Toda citação de lei, súmula, orientação jurisprudencial e jurisprudência leva `[VERIFICAR]`**, inclusive as que vierem da base, até o advogado conferir.
- Jurisprudência: só cite julgado que esteja em `03-base-conhecimento/jurisprudencia/` ou que o advogado forneceu. Onde caberia um precedente que você não tem, escreva `[BUSCAR: precedente do <tribunal> sobre <tema>]`. Nunca escreva número de acórdão, relator ou data de memória.
- Pedidos numerados, compatíveis com a narrativa.
- Valor da causa e cálculos: só com os números das análises; senão, `[A CONFIRMAR]`.
- Sem promessa, sem adjetivo sobre a parte contrária, sem expressões que o padrão da casa veta.

### 3. Salvar sem sobrescrever

- Caminho: `01-clientes/<cliente>/pecas/<tipo>-v1.md` (ex.: `contestacao-v1.md`).
- Se já existir `-v1`, salve como `-v2`, e assim por diante. Nunca sobrescreva.
- Primeira linha do arquivo: `> MINUTA <tipo> v<N> · <dd/mm/aaaa> · não protocolar sem revisão do advogado`.
- Ao final do arquivo, uma seção separada por linha horizontal:

```
---
## Quadro de pendências (apagar antes de protocolar)
| Tipo | Trecho | O que conferir |
|---|---|---|
| [VERIFICAR] | ... | ... |
| [A CONFIRMAR] | ... | ... |
| [BUSCAR] | ... | ... |
```

### 4. Registrar

Acrescente uma linha no Histórico da `ficha.md`: data, "minuta <tipo> v<N>", caminho do arquivo.

## Regras

- Nunca invente lei, súmula, jurisprudência, número de processo, prazo, fato ou valor.
- Toda peça é minuta até o advogado revisar.
- Não protocole, não envie, não assine.
- Nunca sobrescreva nem apague versão anterior.

## Encerramento

Termine com:
1. O caminho da minuta (ex.: `01-clientes/2026-001-empresa-alfa/pecas/contestacao-v1.md`).
2. O total de pendências por tipo (`[VERIFICAR]`, `[A CONFIRMAR]`, `[BUSCAR]`).
3. O prazo, se houver, com `[VERIFICAR NO SISTEMA]`.
4. Próximos passos: "rodar `/revisor-senior` nesta minuta", "conferir cada [VERIFICAR] na fonte", "revisão humana final antes de salvar como `-final`".
