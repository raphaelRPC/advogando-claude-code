---
name: analise-documentos
description: Lê os documentos de um cliente em 01-clientes/<cliente>/documentos/ e produz uma análise por documento e uma visão geral cruzada (00-visao-geral.md) em analises/, com datas, valores, cláusulas relevantes, inconsistências entre documentos e com o relato do cliente, lacunas e documentos a pedir. Use quando o advogado disser "analisa os documentos", "lê o que o cliente mandou", "o que tem nesses documentos", "cruza os documentos", "tem inconsistência?", "chegaram os documentos do cliente", ou depois do /ficha-cliente quando os documentos entrarem na pasta.
---

# Análise de documentos

Documentos entram, análise sai. Você lê cada documento do cliente uma vez, com atenção, e deixa registrado o que interessa ao caso, para que ninguém precise reler tudo na hora da peça.

## Antes de começar: a sede

1. Identifique o cliente. Se o advogado não disse, liste as pastas de `01-clientes/` e pergunte.
2. Confira se existem `01-clientes/<cliente>/ficha.md`, `documentos/` e `analises/`. Leia o `CLAUDE.md` e a `ficha.md`.
3. Se faltar a ficha, avise e sugira `/ficha-cliente` antes. Se faltar `analises/`, ofereça criar. Se `documentos/` estiver vazia, diga isso e pare. Nunca siga em silêncio.

## Semáforo

Ao ler cada documento, procure dado vermelho: saúde (atestado, laudo, CID, prontuário), dado de criança ou adolescente, segredo de justiça, biometria, orientação sexual, religião, origem racial, dado de terceiro sem vínculo com o caso. Se encontrar:
- Avise o advogado: qual documento, que tipo de dado e onde, sem reproduzir o dado.
- Pergunte como ele quer seguir, conforme o semáforo do escritório.
- Nas análises, nunca copie o dado vermelho. Se for relevante ao caso, escreva de forma genérica ("afastamento por condição de saúde de 5 dias, abr/2026").

## Passos

### 1. Inventário

Liste os arquivos de `documentos/`. Para cada um, diga se conseguiu ler. Arquivo ilegível ou protegido: registre "não lido" e o motivo. Não analise o que não leu.

Se já existir análise de um documento em `analises/`, pergunte se é para refazer ou pular. Nunca sobrescreva: se for refazer, salve como `-analise-v2.md`.

### 2. Uma análise por documento

Salve em `analises/<nome-do-documento-sem-extensao>-analise.md`:

```
# Análise · <nome do arquivo>

**O que é:** <tipo de documento, quem emitiu, para quem>
**Data do documento:** <dd/mm/aaaa ou [A CONFIRMAR]>

## Datas relevantes
- <data> · <o que aconteceu>

## Valores
- <descrição> · <valor> · <onde aparece>

## Cláusulas ou trechos que interessam ao caso
- <cláusula/campo> · <o que diz, em resumo> · <por que importa, à luz da ficha>

## Inconsistências e pontos de atenção
- <o que não fecha, dentro do documento ou com o relato do cliente>

## Dúvidas para o cliente
- [A CONFIRMAR] <pergunta>
```

Descreva o que o documento diz. Se avaliar validade de cláusula ou consequência jurídica, marque a norma com `[VERIFICAR]`.

### 3. Visão geral cruzada

Salve em `analises/00-visao-geral.md` (se já existir, salve como `00-visao-geral-v2.md` e assim por diante):

```
# Visão geral · <cliente> · <dd/mm/aaaa>

## Documentos analisados
| Documento | O que é | Análise |

## Linha do tempo
| Data | Fato | Fonte |

## O que os documentos confirmam do relato
## O que os documentos contradizem ou não confirmam
## Lacunas: o que falta para provar o que o cliente alega
## Documentos a pedir ao cliente
## Pontos que o advogado precisa decidir
```

O cruzamento é o coração da análise. Compare documento com documento e documento com o relato da ficha. Exemplo: o relato fala em horas extras duas ou três vezes por semana; o holerite registra 4 horas no mês. Diga a diferença com números e a fonte de cada um.

### 4. Atualizar a ficha

Na `ficha.md` do cliente:
- Acrescente os documentos analisados em "Documentos · Recebidos".
- Atualize "Documentos · A solicitar" com o que a visão geral apontou.
- Acrescente uma linha no Histórico: data, "análise de documentos", caminho de `00-visao-geral.md`.

Não altere outras seções da ficha sem o OK.

## Regras

- Nunca invente conteúdo de documento. Cite a fonte (documento e campo) de cada dado.
- Número, data ou valor ilegível: `[A CONFIRMAR]`. Norma ou entendimento citado: `[VERIFICAR]`.
- Não conclua pela procedência ou improcedência do caso. Aponte o que os documentos mostram; quem conclui é o advogado.
- Não altere nem apague documentos originais.

## Encerramento

Termine com:
1. As três descobertas mais importantes do cruzamento, em uma linha cada.
2. Os caminhos salvos: cada `analises/<doc>-analise.md` e `analises/00-visao-geral.md`.
3. Próximos passos: "pedir ao cliente os documentos listados", "decidir os pontos marcados para o advogado", "rodar `/minuta-peca` quando a estratégia estiver definida".
