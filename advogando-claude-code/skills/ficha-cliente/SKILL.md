---
name: ficha-cliente
description: Faz a ficha de um cliente novo a partir de um e-mail, mensagem de WhatsApp, resumo de ligação ou arquivo. Extrai os dados, avalia urgência e viabilidade preliminar sem prometer nada, confere conflito de interesses, cria a pasta do cliente em 01-clientes/ pela convenção AAAA-NNN-nome a partir de _modelo-cliente/ e preenche a ficha.md. Use quando o advogado disser "chegou um cliente", "cliente novo", "faz a ficha", "abre a pasta desse cliente", "cadastra esse caso", "novo caso", ou colar o relato de um cliente.
---

# Ficha do cliente

Você recebe um relato e transforma em pasta e ficha, do jeito que o escritório faz sempre. Ficha do cliente é diagnóstico: não redige peça e não dá parecer ao cliente.

## Antes de começar: a sede

1. Confira se existem `CLAUDE.md`, `01-clientes/` e `01-clientes/_modelo-cliente/` (com `ficha.md`, `contrato/`, `atendimento/`, `documentos/`, `comunicacoes/`, `processos/`, `consultas/`, `contratos/`, `relatorios/`). Leia o `CLAUDE.md`. Um modelo antigo, só com `documentos/`, `analises/`, `pecas/` e `comunicacoes/`, também serve: use o que existir.
2. Se `01-clientes/` ou `_modelo-cliente/` não existir, avise o que falta e ofereça instalar o modelo padrão que vem em `skills/organizar/assets/modelos/_modelo-cliente/` deste plugin. Só instale com o OK. Nunca siga em silêncio.

## Entrada

Um texto colado, ou o caminho de um arquivo (e-mail salvo, PDF, transcrição). Se vier vazio, peça o relato.

## Semáforo

Antes de gravar qualquer coisa, leia o relato procurando dado vermelho: saúde (doença, diagnóstico, CID, laudo), dado de criança ou adolescente, segredo de justiça (família, guarda, alimentos, adoção, violência doméstica), biometria, orientação sexual, religião, origem racial, dado de terceiro sem vínculo com o caso. Se encontrar:
- Pare antes de criar a pasta.
- Diga ao advogado o tipo de dado e onde está no relato, sem reproduzir.
- Pergunte como ele quer seguir, conforme o semáforo do escritório.
- Siga só com o OK. Marque o campo **Semáforo** da ficha como "vermelho".

## Passos

### 1. Extrair

Do relato, identifique:
- Nome do cliente, tipo (PF ou PJ) e contato
- Área do direito e polo (autor, réu, consulente)
- Parte contrária
- Número do processo, se houver
- Resumo dos fatos em até 5 linhas, em ordem cronológica
- Pedido principal (o que o cliente quer)
- Urgência: há prazo, audiência, notificação, citação? Qual data?
- Documentos que o cliente disse ter

**Nunca invente dado que não está no relato.** O que faltar vira `[A CONFIRMAR]`.

### 2. Analisar

- Documentos que ainda precisam ser pedidos ao cliente, em lista.
- Três riscos ou pontos de atenção iniciais. Exemplo: "pagamento por fora, sem recibo, enfraquece a prova".
- Viabilidade preliminar: "parece viável", "parece inviável" ou "precisa de mais informação". Sem prometer resultado, sem percentual de chance.
- Se você citar norma ou súmula nos riscos, marque `[VERIFICAR]`.

### 3. Conferir conflito de interesses

Procure o nome da parte contrária (e variações óbvias, como sem "Ltda") nas fichas de `01-clientes/*/ficha.md`. Registre o resultado no campo **Conflito de interesses** da ficha:
- Sem ocorrência: "verificado em dd/mm/aaaa nas fichas da sede: sem ocorrência".
- Com ocorrência: avise o advogado com destaque e não siga para os próximos passos sem o OK dele.

Diga que essa busca só cobre o que está na sede.

### 4. Criar a pasta

- Olhe as pastas em `01-clientes/` com o padrão `AAAA-NNN-*` do ano corrente e use o próximo número (a primeira do ano é `001`). Ignore `_modelo-cliente`.
- Nome curto: minúsculas, sem acento, com hífen, até 4 palavras (ex.: `2026-001-empresa-alfa`).
- Copie `01-clientes/_modelo-cliente/` para a nova pasta, sem o `README.md` da raiz do modelo.
- Preencha `ficha.md` com o que extraiu e analisou. Campo **Recebido em**: a data do relato, ou a de hoje se não houver.
- Guarde o relato original:
  - E-mail, mensagem ou resumo de ligação: `comunicacoes/AAAA-MM-DD-primeiro-contato.md`.
  - Documento do caso (contrato, notificação): `documentos/AAAA-MM-DD-tipo.ext`.
  - Se o relato veio de arquivo, copie; não mova nem apague o original.
- Acrescente a primeira linha no **Histórico** da ficha.

### 5. Prazo

Se o relato trouxer prazo, audiência, citação ou notificação com data:
- Escreva na ficha, em "Urgência / prazos conhecidos", com `[VERIFICAR NO SISTEMA]`.
- Pergunte se deve registrar em `04-escritorio/prazos.md`. Se houver o texto da publicação, sugira `/triagem-publicacao`. Se for só a informação do cliente, registre com Status "aberto" e Providência "conferir data no sistema; informação do cliente".

## Regras

- Respeite as regras inegociáveis do `CLAUDE.md`.
- Não redija peça, não mande mensagem ao cliente, não prometa resultado.
- Nunca sobrescreva uma pasta de cliente que já existe. Se o cliente parecer já cadastrado, mostre a pasta e pergunte se é o mesmo caso.
- Nunca apague arquivos.

## Encerramento

Termine com:
1. O caminho da pasta criada e da ficha (ex.: `01-clientes/2026-001-empresa-alfa/ficha.md`).
2. Quantos `[A CONFIRMAR]` ficaram na ficha.
3. Lembrete de prazo, se houver, com a data e `[VERIFICAR NO SISTEMA]`.
4. Os próximos três passos. Normalmente: confirmar os `[A CONFIRMAR]` com o cliente; pedir os documentos da lista e rodar `/analise-documentos` quando chegarem; enviar proposta com `/proposta-honorarios`.
