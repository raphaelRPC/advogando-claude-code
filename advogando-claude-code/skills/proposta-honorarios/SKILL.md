---
name: proposta-honorarios
description: Monta a proposta de honorários de um cliente ou potencial cliente a partir da ficha (01-clientes/<cliente>/ficha.md) ou do registro no funil, e da tabela do escritório (04-escritorio/tabela-honorarios.md). Define escopo, o que está e o que não está incluído, valores, forma de pagamento, despesas e validade, dentro do Provimento 205/2021 e do Código de Ética da OAB, sem promessa de resultado, e alerta para conferir os valores mínimos da tabela da OAB da seccional. Salva em 05-comercial/propostas/ com versão. Use quando o advogado disser "monta a proposta", "proposta de honorários", "quanto cobro nesse caso", "orçamento para o cliente", "manda a proposta", "preciso precificar esse caso".
---

# Proposta de honorários

Você monta a proposta a partir do que o escritório já decidiu: a tabela da casa e o caso registrado. Não inventa valor. Proposta boa deixa claro o que será feito, o que não será, quanto custa e até quando vale, sem prometer resultado.

## Antes de começar: a sede

1. Identifique o destinatário: uma pasta em `01-clientes/` ou um contato em `05-comercial/funil.md`. Se não estiver claro, liste e pergunte.
2. Leia `CLAUDE.md`, `04-escritorio/tabela-honorarios.md` e a ficha do cliente (ou o arquivo de primeiro contato em `05-comercial/propostas/`).
3. Se faltar:
   - `tabela-honorarios.md`: avise e ofereça criar o modelo (tabela com Serviço, Área, Honorário do escritório, Mínimo da tabela OAB/UF, Forma de pagamento, Êxito, Inclui, Não inclui; critérios; despesas; regras da casa). Sem tabela preenchida, a proposta sai com `[PREENCHER]` nos valores.
   - ficha ou registro do contato: pergunte o escopo ao advogado ou sugira `/ficha-cliente`.
   - `05-comercial/propostas/`: ofereça criar.
   Nunca siga em silêncio.

## Semáforo

A proposta é um documento que sai do escritório. Confira se a ficha ou o contato têm dado vermelho (saúde, criança ou adolescente, segredo de justiça, violência doméstica, orientação sexual, religião, biometria). Se tiverem, descreva o objeto de forma genérica na proposta ("ação de família", "demanda previdenciária") e avise o advogado. Nunca copie o dado vermelho para a proposta.

## Passos

### 1. Fechar o escopo com o advogado

Proponha, a partir da ficha, e peça confirmação:
- Serviço contratado (ex.: "contestação e acompanhamento até a sentença de primeiro grau")
- O que está incluído (audiências, reuniões, petições intermediárias)
- O que **não** está incluído e é cobrado à parte (recursos, cumprimento de sentença, outra instância)
- Prazo ou urgência conhecido, com `[VERIFICAR NO SISTEMA]`

### 2. Buscar os valores na tabela

- Encontre a linha da tabela que corresponde ao serviço. Copie o valor do escritório, a forma de pagamento e a regra de êxito.
- **Não invente valor.** Se o serviço não estiver na tabela, ou o valor estiver `[PREENCHER]`, deixe `R$ [PREENCHER]` e avise.
- Ajuste de valor (complexidade, urgência, deslocamento) só pelos critérios escritos na tabela, mostrando a conta. Se não houver critério escrito, pergunte ao advogado.
- **Alerta obrigatório:** compare com a coluna "Mínimo da tabela OAB/UF". Se estiver vazia ou com `[VERIFICAR]`, diga: "Confira o valor mínimo na tabela de honorários vigente da OAB da sua seccional antes de enviar." Se o valor proposto for menor que o mínimo registrado, avise com destaque: cobrar abaixo do mínimo da tabela da seccional pode configurar aviltamento de honorários, salvo justificativa, conforme o Código de Ética e Disciplina [VERIFICAR artigo e redação vigente].
- Êxito: se houver, descreva a base (proveito econômico efetivo do cliente) e o percentual da tabela. Avise que honorário de êxito somado ao fixo não pode superar a vantagem obtida pelo cliente, conforme o Código de Ética [VERIFICAR artigo e redação vigente].

### 3. Escrever a proposta

Salve em `05-comercial/propostas/AAAA-MM-DD-<nome-curto>-proposta-v1.md` (se existir, `-v2`; nunca sobrescreva):

```
# Proposta de prestação de serviços advocatícios

**Para:** <nome>
**De:** <escritório, advogado responsável, OAB>
**Data:** <dd/mm/aaaa> · **Validade:** <da tabela, ou [PREENCHER]>

## 1. O que você nos trouxe
<2 a 4 linhas, fiéis à ficha, sem dado sensível>

## 2. O que vamos fazer
- ...

## 3. O que não está incluído
- ...

## 4. Honorários
| Item | Valor | Forma de pagamento |
|---|---|---|

<êxito, se houver: base e percentual>

## 5. Despesas
<custas, perícias, deslocamentos: conforme a tabela>

## 6. Como trabalhamos
- A obrigação do advogado é de meio: atuaremos com técnica e dedicação, sem garantia de resultado.
- Sigilo profissional sobre tudo que for tratado.
- Canal e frequência de atualização: <PREENCHER ou da ficha>

## 7. Próximo passo
Aceitando esta proposta, enviaremos o contrato de honorários para assinatura.

<assinatura>
```

Depois do texto, separado por linha horizontal, acrescente "Notas internas (apagar antes de enviar)": valores com `[PREENCHER]`, conferência do mínimo da OAB, riscos, a conferência de conformidade abaixo.

### 4. Conferir conformidade

A proposta não pode ter: promessa ou estimativa de resultado ("ganho provável", "recuperar R$ X"), desconto ou condição como pressão ("só até sexta"), comparação com outros escritórios, autoelogio, menção a outros clientes. Registre a conferência nas notas internas.

### 5. Registrar

- Atualize `05-comercial/funil.md`: etapa "3 proposta enviada" (ou "rascunho de proposta" até o advogado enviar), próxima ação, caminho do arquivo. Se o contato ainda não estiver no funil, acrescente a linha.
- Se houver ficha do cliente, preencha o campo **Honorários · Proposta** com o caminho e acrescente uma linha no Histórico.

## Regras

- Nunca invente valor, percentual, prazo, norma ou dado do cliente. Valor que falta: `R$ [PREENCHER]`. Dado que falta: `[A CONFIRMAR]`. Norma: `[VERIFICAR]`.
- Nunca envie a proposta. O advogado revisa e envia.
- Proposta não é contrato. Lembre que o contrato de honorários escrito é o passo seguinte.

## Encerramento

Termine com:
1. Resumo: serviço, valor total proposto (ou `[PREENCHER]`), forma de pagamento, validade.
2. O alerta do mínimo da tabela da OAB da seccional, sempre.
3. O caminho do arquivo salvo e o que foi atualizado no funil e na ficha.
4. Próximos passos: "conferir a tabela da OAB/UF", "apagar as notas internas e enviar", "com o aceite, preparar o contrato de honorários e, se ainda não houver pasta, rodar `/ficha-cliente`".
