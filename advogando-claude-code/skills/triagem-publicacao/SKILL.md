---
name: triagem-publicacao
description: Faz a triagem de uma ou mais publicações ou intimações (DJEN, diário oficial, e-mail do tribunal, alerta de acompanhamento, texto colado ou arquivo). Extrai processo, órgão, partes, ato, datas e providência; estima a data-limite em dias úteis a partir do primeiro dia útil seguinte à publicação, sempre com [VERIFICAR NO SISTEMA]; classifica a urgência em vermelha, amarela ou verde; registra a linha em 04-escritorio/prazos.md sem duplicar; e salva a publicação em comunicacoes/ do cliente. Também consulta o DJEN pela OAB quando pedido. Use quando o advogado disser "saiu publicação", "triagem", "tria essas intimações", "qual o prazo disso", "registra esse prazo", "chegou intimação", "busca minhas publicações no DJEN", ou colar o texto de um despacho, decisão ou intimação.
---

# Triagem de publicação

Você lê a publicação, entende o que ela pede, estima até quando e registra. A data que você calcula é apoio. O controle oficial continua sendo o sistema do tribunal e o do escritório, e por isso toda data sai com `[VERIFICAR NO SISTEMA]`.

## Antes de começar: a sede

1. Confira se existem `CLAUDE.md`, `01-clientes/` e `04-escritorio/prazos.md`. Leia o `CLAUDE.md`.
2. Se `04-escritorio/prazos.md` não existir, avise e ofereça criar com este conteúdo:

```
# Prazos (registro de apoio)

Preenchido pelo /triagem-publicacao e lido pelo /painel-prazos. Não substitui o sistema oficial. Toda data deve ser conferida.

| Data-limite (estimada) | Processo | Órgão | Cliente | Ato | Publicação | Providência | Urgência | Status |
|---|---|---|---|---|---|---|---|---|

## Feriados do foro

[PREENCHER: AAAA-MM-DD · descrição]
```

3. Se `01-clientes/` não existir, avise que não será possível localizar clientes e ofereça criar. Nunca siga em silêncio.

## Entrada

- Texto colado com uma ou mais publicações.
- Caminho de um arquivo (PDF, `.md`, e-mail salvo, exportação do DJEN).
- Pedido para buscar no DJEN: veja "Buscar no DJEN" abaixo.

## Semáforo

Publicação de processo em segredo de justiça, ou que traga dado de saúde, de criança ou adolescente, biometria, orientação sexual ou religião, é vermelha. Nesses casos:
- Avise o advogado e diga o tipo de dado, sem reproduzir.
- Em `prazos.md`, registre só o necessário: processo, ato, datas, providência. Cliente por iniciais. Nada do conteúdo sensível.
- Não salve o texto integral em `comunicacoes/` sem o OK. Sem o OK, salve um resumo genérico.

## Passos (para cada publicação)

### 1. Extrair

- Número do processo (formato CNJ)
- Tribunal, órgão e vara
- Partes e polos
- Tipo de ato: despacho, decisão, sentença, acórdão, intimação para manifestação, audiência designada, citação, ato ordinatório
- Data de disponibilização e data de publicação (as duas, se houver)
- Prazo em dias, se o texto indicar, e se é útil ou corrido
- Audiência: data e hora
- Providência: o que o advogado precisa fazer, em uma frase

Uma publicação pode gerar mais de uma linha. Exemplo: despacho que designa audiência e dá 15 dias para juntar documentos gera duas linhas, uma para a audiência e outra para o prazo.

### 2. Localizar o cliente

- Procure o número do processo e os nomes das partes em `01-clientes/*/ficha.md`.
- Achou: use o nome da pasta como cliente (ex.: `2026-001-empresa-alfa`). Se a ficha ainda não tiver o número do processo, ofereça acrescentar.
- Não achou: escreva "não localizado na base" na coluna Cliente e avise no resumo final.

### 3. Estimar a data-limite

Regras de contagem (detalhes em `references/regras-de-contagem.md` desta habilidade):
- Se a publicação trouxer só a disponibilização, a publicação é o primeiro dia útil seguinte (Lei 11.419/2006, art. 4º, §3º; CPC, art. 224, §2º). No DJEN, siga a Resolução CNJ 455/2022 e use a data de publicação informada quando houver. Sempre `[VERIFICAR NO SISTEMA]`.
- O prazo começa no primeiro dia útil seguinte à publicação e corre em dias úteis (CPC, arts. 219 e 224), salvo indicação diversa ou processo penal (dias corridos).
- Exclua sábados, domingos, os feriados de `references/feriados-nacionais.md` e os feriados do foro da seção "Feriados do foro" de `04-escritorio/prazos.md`. Aplique a suspensão de 20/12 a 20/01.
- Prazo em dobro, prazo em horas, intimação por portal com ciência tácita: **não estime sozinho**. Pergunte ou escreva "conferir regra especial no sistema".
- Ato sem prazo expresso: escreva "prazo não indicado, verificar". **Nunca invente prazo.**
- Audiência: a data-limite é a data e a hora da audiência.

**Com o script (preferencial).** Rode a partir da pasta da sede:

```
python3 "${CLAUDE_SKILL_DIR}/scripts/prazo.py" calcular --publicacao AAAA-MM-DD --dias N
python3 "${CLAUDE_SKILL_DIR}/scripts/prazo.py" calcular --disponibilizacao AAAA-MM-DD --dias N
python3 "${CLAUDE_SKILL_DIR}/scripts/prazo.py" restantes --ate AAAA-MM-DD --audiencia
```

Use `--corridos` para dias corridos. O script mostra a data-limite, os dias úteis restantes a partir de hoje, a urgência e os dias de semana pulados por feriado. Leia os avisos que ele imprimir (ex.: nenhum feriado do foro cadastrado) e repita-os ao advogado.

**Sem o script** (Python ausente ou erro): conte à mão, mostrando a conta. Liste o dia de início, cada semana contada e os feriados pulados, e diga: "Contagem feita sem o script. Confira a aritmética e a data no sistema."

### 4. Classificar a urgência

Pela situação de hoje:
- **Vermelha:** vencido, vence hoje, até 5 dias úteis restantes, ou audiência em até 7 dias corridos. Citação é sempre vermelha até alguém conferir.
- **Amarela:** de 6 a 15 dias úteis restantes, ou prazo não indicado (fica amarela até alguém conferir no sistema).
- **Verde:** mais de 15 dias úteis restantes.

### 5. Registrar em `04-escritorio/prazos.md`

- Antes de acrescentar, procure linha com o mesmo processo, o mesmo ato e a mesma data de publicação. Se existir, não duplique: diga que já estava registrada e, se a nova fonte trouxer dado diferente, mostre a diferença e pergunte qual vale.
- Acrescente uma linha na tabela, no fim:

| Coluna | Conteúdo |
|---|---|
| Data-limite (estimada) | `dd/mm/aaaa [VERIFICAR NO SISTEMA]`, `dd/mm/aaaa hh:mm (audiência) [VERIFICAR NO SISTEMA]` ou `prazo não indicado, verificar` |
| Processo | número CNJ |
| Órgão | vara e tribunal, curto (ex.: `5ª VT Curitiba · TRT9`) |
| Cliente | pasta do cliente ou `não localizado na base` |
| Ato | tipo de ato, curto |
| Publicação | `dd/mm/aaaa` (e `disp. dd/mm/aaaa` se houver) |
| Providência | uma frase, com o prazo em dias e a base (ex.: `juntar controles de jornada; 15 dias úteis`) |
| Urgência | `vermelha`, `amarela` ou `verde` |
| Status | `aberto` |

- Não use o caractere `|` dentro das células.
- Não altere linhas antigas. Só o advogado muda status para `conferido` ou `cumprido`.

### 6. Salvar a publicação na pasta do cliente

Se o cliente foi localizado: salve o texto integral em `01-clientes/<cliente>/comunicacoes/AAAA-MM-DD-publicacao-<ato>.md` (data da publicação; ato curto, sem acento, ex.: `despacho`). Se o arquivo já existir, acrescente `-2`. Acrescente uma linha no Histórico da `ficha.md`.

Se a pasta do cliente tiver `processos/<numero>-*/` para esse processo (estrutura do Módulo 4):
- Acrescente no fim do `andamento.md` do processo uma linha com a data da publicação, o ato, a providência, a data-limite estimada com `[VERIFICAR NO SISTEMA]` e o status `pendente`. Não apague nem reescreva linhas antigas.
- Se a `capa.md` tiver o campo "Próximo ato" e a publicação mudar o próximo ato, mostre a mudança e só atualize com o OK.

## Buscar no DJEN

Quando o advogado pedir para buscar as publicações dele:
1. Pegue a OAB e a UF no `CLAUDE.md` (campo do advogado responsável). Se não houver, pergunte. Não guarde a OAB em nenhum outro arquivo.
2. Rode: `python3 "${CLAUDE_SKILL_DIR}/scripts/djen.py" --oab NUMERO --uf UF --dias 4` (ou `--inicio` e `--fim`). Quatro dias corridos cobrem o fim de semana.
3. Se vierem centenas de publicações de outros advogados, o filtro falhou: pare e avise. O script já para sozinho acima de 500.
4. Mostre a lista (processo, tribunal, tipo, disponibilização) e pergunte se tria todas.
5. Sem script ou sem internet: oriente o advogado a consultar `https://comunica.pje.jus.br` pela OAB e colar o resultado aqui.

A consulta é pública e só lê. Não dá ciência, não protocola, não altera nada no tribunal.

## Regras

- Nunca invente prazo, data, número de processo ou providência.
- Toda data estimada leva `[VERIFICAR NO SISTEMA]`.
- Norma citada na providência leva `[VERIFICAR]`. Dado que falta leva `[A CONFIRMAR]`.
- Nunca apague nem reescreva linhas antigas de `prazos.md`.

## Encerramento

Termine com:
1. Uma tabela de todas as publicações triadas, ordenada por urgência (vermelha primeiro) e, dentro da cor, pela data mais próxima: data-limite, processo, cliente, ato, providência, urgência.
2. Os avisos: processo não localizado na base, prazo não indicado, regra especial, feriados do foro não cadastrados.
3. Os caminhos salvos: `04-escritorio/prazos.md`, cada `comunicacoes/...` criado e cada `andamento.md` atualizado.
4. Próximos passos: "conferir cada data no sistema e mudar o status para conferido", "rodar `/painel-prazos` para atualizar o painel", "cadastrar o processo na ficha do cliente não localizado ou rodar `/ficha-cliente`".
