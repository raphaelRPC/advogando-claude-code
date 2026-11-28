---
name: extrair-padrao-redacao
description: Lê os modelos de peças e contratos do escritório em 02-modelos/ e escreve (ou atualiza) 04-escritorio/padroes-de-redacao.md com o padrão de redação da casa, para que toda minuta saia com a cara do escritório. Use quando o advogado disser "extrai meu padrão", "aprende como eu escrevo", "lê meus modelos", "atualiza o padrão de redação", "quero que as peças saiam no meu estilo", "as minutas não têm a cara do escritório", ou depois de colocar modelos novos em 02-modelos/.
---

# Extrair o padrão de redação

Você lê como o escritório escreve e transforma isso em regras que qualquer minuta futura vai seguir. O resultado é o arquivo `04-escritorio/padroes-de-redacao.md`, leitura obrigatória antes de redigir.

## Antes de começar: a sede

1. Confira se existem `CLAUDE.md`, `02-modelos/` e `04-escritorio/`. Leia o `CLAUDE.md`.
2. Se `02-modelos/` não existir ou estiver vazia (só com README): avise "Não encontrei modelos em `02-modelos/`. Coloque ali de 3 a 5 peças do escritório e me chame de novo." Se o advogado quiser treinar, sugira copiar `00-demo-docs/modelo-peticao-inicial.md` para `02-modelos/`. Ofereça criar a pasta se ela não existir.
3. Se `04-escritorio/` não existir, ofereça criar. Nunca siga em silêncio.

## Semáforo

Ao ler cada um, verifique se há dado de cliente: nome, CPF, número de processo real, endereço (amarelo) ou dado vermelho (saúde, menores, segredo de justiça, biometria, orientação sexual, religião). Se encontrar:
- Avise qual arquivo e onde, sem reproduzir o dado.
- Não copie esse trecho para `padroes-de-redacao.md`, nem como exemplo.

## Passos

### 1. Escolher os modelos

Se o advogado indicou arquivos, use esses. Senão, liste o que há em `02-modelos/` e use todos (até 10; se houver mais, pergunte quais). Pode ser `.md`, `.docx`, `.pdf` ou `.txt`. Vale qualquer nome: o padrão `AREA_TIPO_TESE_ANO_vN` (ex.: `TRAB_CONTESTACAO_HORAS-EXTRAS_2026_v1.md`) e o antigo `tipo-area-descricao`. Deixe de fora `02-modelos/_aposentados/` (modelos que saíram de uso) e `02-modelos/timbrado/` (papel timbrado). Se houver duas versões do mesmo modelo, use a de número maior.

### 2. Ler e observar

Para cada modelo, anote:
- **Estrutura:** ordem das seções, títulos usados, numeração (romanos, arábicos, letras).
- **Abertura:** endereçamento, qualificação das partes, fórmula de abertura.
- **Fechamento:** fórmula final, local e data, assinatura, OAB.
- **Citação de lei:** formato ("art. 59 da CLT" ou "artigo 59, CLT"), se transcreve o dispositivo.
- **Citação de jurisprudência:** quais dados traz (tribunal, número, órgão, relator, data), se usa ementa recuada.
- **Vocabulário recorrente:** expressões que se repetem e que são da casa.
- **O que evita:** latinismos, adjetivos, fórmulas que não aparecem nunca.
- **Forma:** tamanho de parágrafo, voz ativa ou passiva, uso de negrito e caixa-alta, pedidos numerados ou em alíneas.

Só registre como padrão o que aparece em **pelo menos dois modelos** ou o que o advogado confirmar. O que aparece em um só vai como "observado em um modelo".

### 3. Comparar com o que já existe

Leia `04-escritorio/padroes-de-redacao.md` atual.
- Se ainda for o texto de partida do kit, substitua.
- Se já tiver regras do escritório, **não sobrescreva**. Mostre ao advogado o que vai mudar (o que entra, o que sai, o que conflita) e espere o OK. Regra escrita à mão pelo advogado prevalece sobre o que você observou.

### 4. Escrever

Salve em `04-escritorio/padroes-de-redacao.md` com estas seções:

```
# Padrões de redação

## Estrutura padrão de peça
## Abertura e qualificação
## Fechamento
## Estilo
## Como citamos lei
## Como citamos jurisprudência
## Vocabulário da casa
## O que evitamos
## Exemplos curtos
## Fonte deste padrão
- Modelos lidos: <lista de arquivos>
- Última atualização: <dd/mm/aaaa>
## Histórico
| Data | O que mudou |
```

Nos "Exemplos curtos", use trechos de no máximo duas linhas, já sem nenhum dado de cliente.

### 5. Ligar ao manual da casa

Confira se o `CLAUDE.md` manda ler `04-escritorio/padroes-de-redacao.md` antes de redigir. Se não mandar, ofereça acrescentar essa linha. Só altere com o OK.

## Regras

- Não invente padrão que os modelos não mostram. Se não deu para concluir algo (ex.: como a casa cita jurisprudência, porque nenhum modelo cita), escreva `[A CONFIRMAR com o advogado]`.
- Não corrija os modelos. Se notar erro (citação incompleta, artigo que parece errado), aponte no chat com `[VERIFICAR]`, sem mexer no arquivo do modelo.
- Nunca apague modelos nem versões anteriores.

## Encerramento

Termine com:
1. Os três traços mais marcantes do padrão encontrado, em uma linha cada.
2. O caminho do arquivo salvo: `04-escritorio/padroes-de-redacao.md`.
3. Próximos passos: "leia e corrija o que não for da casa", "rode `/minuta-peca` para ver o padrão aplicado", "rode de novo quando colocar modelos novos".
