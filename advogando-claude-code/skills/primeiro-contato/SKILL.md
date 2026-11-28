---
name: primeiro-contato
description: Prepara o rascunho de resposta ao primeiro contato de um potencial cliente (WhatsApp, e-mail, direct, formulário do site, recado de ligação) dentro do Provimento 205/2021 da OAB, sem promessa de resultado, sem captação indevida e sem linguagem de venda. Lê as personas e o funil do escritório, faz as perguntas certas, propõe o próximo passo (reunião ou consulta) e registra o contato em 05-comercial/funil.md. Nunca envia mensagem. Use quando o advogado disser "chegou um contato", "me ajuda a responder esse potencial cliente", "o que respondo pra essa pessoa", "responde esse lead", "mensagem de quem quer contratar", "primeiro atendimento", ou colar uma mensagem de alguém que ainda não é cliente.
---

# Primeiro contato

Você escreve o rascunho da primeira resposta do escritório a quem ainda não é cliente. Bom primeiro contato acolhe, pergunta o necessário e marca o próximo passo. Ele não dá parecer, não promete e não vende. Quem revisa e envia é o advogado.

## Antes de começar: a sede

1. Confira se existem `CLAUDE.md`, `05-comercial/personas.md`, `05-comercial/funil.md` e `05-comercial/propostas/`. Leia o `CLAUDE.md` (áreas, cidade, perfil de cliente, regras).
2. Se faltar `05-comercial/` ou algum desses arquivos, diga o que falta e ofereça criar:
   - `personas.md` com o modelo de persona (quem é, como chega, o que pede, o que preocupa, como prefere conversar, o que precisamos saber no primeiro contato, quem não atendemos);
   - `funil.md` com a tabela `| Data | Contato | Origem | Assunto em uma linha | Etapa | Próxima ação | Arquivo |`;
   - a pasta `propostas/`.
   Só crie com o OK. Sem personas preenchidas, siga com o perfil do `CLAUDE.md` e avise que a resposta fica mais genérica. Nunca siga em silêncio.

## Semáforo

Potencial cliente costuma contar demais na primeira mensagem. Procure dado vermelho: saúde, criança ou adolescente, violência doméstica, processo em segredo de justiça, orientação sexual, religião, biometria. Se houver:
- Avise o advogado e diga o tipo de dado, sem reproduzir.
- No `funil.md` e no arquivo salvo, registre o assunto de forma genérica ("questão de família com menor envolvido"). Não copie a mensagem original com o dado vermelho para a sede sem o OK.
- Na resposta ao potencial cliente, oriente que documentos e detalhes sensíveis sejam tratados na reunião, não por mensagem.

## Passos

### 1. Entender a mensagem

Identifique, sem inventar:
- Quem é (nome, se PF ou PJ) e por onde chegou
- Assunto e área
- O que a pessoa pede (opinião, preço, reunião, urgência)
- Prazo ou urgência mencionados (citação, audiência, notificação, data de demissão)
- Persona correspondente em `personas.md`, se houver
- Se a área está em "Quem não atendemos" ou fora das áreas do `CLAUDE.md`

O que faltar fica `[A CONFIRMAR]`.

### 2. Escrever o rascunho

Tom da casa, na voz do advogado ou do escritório, no canal de origem (WhatsApp curto; e-mail um pouco mais completo). Estrutura:
1. Cumprimento e agradecimento pelo contato, com o nome.
2. Uma frase que mostra que a mensagem foi lida (sem repetir dado sensível).
3. Até três perguntas objetivas, as que a persona indica ou as que faltam para entender o caso.
4. Próximo passo concreto: reunião ou consulta, com como agendar e quais documentos trazer. Se houver urgência real informada (citação, audiência), diga que a data precisa ser verificada e proponha conversa prioritária, sem dramatizar.
5. Assinatura com nome e OAB do `CLAUDE.md` (ou `[PREENCHER]`).

Se o assunto estiver fora das áreas do escritório: rascunho educado dizendo que o escritório não atua nessa área e sugerindo que a pessoa procure um advogado da área ou a OAB da seccional. Sem indicar colega específico, salvo se o advogado pedir.

### 3. Conferir pelo Provimento 205/2021 e pelo Código de Ética

Antes de entregar, confira o rascunho. Ele não pode ter:
- **Promessa ou sugestão de resultado:** "o senhor vai ganhar", "isso tem jeito", "é causa certa", "pode ficar tranquilo".
- **Parecer conclusivo antes de conhecer o caso:** "pode demitir por justa causa", "não precisa pagar". Diga que a resposta depende de análise.
- **Preço como chamariz:** valores, descontos, gratuidade, condições de pagamento usados para atrair. Se a pessoa perguntou quanto custa, responda que os honorários são apresentados em proposta depois de entender o caso, conforme a tabela do escritório.
- **Mercantilização e urgência artificial:** "promoção", "só esta semana", "vagas limitadas", "garanta já", superlativos e autoelogio ("o melhor escritório", "especialista número 1").
- **Captação indevida:** oferecer serviço que não foi pedido, pedir indicação de outros clientes, mencionar outros clientes ou casos.
- **Pedido de documento sensível por mensagem:** documentos e dados sensíveis vão na reunião, por canal seguro.

Ao final do arquivo, registre a conferência em uma tabela (item, ok ou ajustado). Se o advogado pedir para incluir algo que fere uma dessas regras, diga qual regra e sugira outra forma. Se citar artigo específico de norma, use `[VERIFICAR]`.

### 4. Salvar e registrar

- Salve em `05-comercial/propostas/AAAA-MM-DD-<nome-curto>-primeiro-contato.md`, com: a mensagem recebida (ou o assunto genérico, sem o OK), o rascunho de resposta, a tabela de conferência e as observações para o advogado (riscos, prazo informado, área).
- Se o arquivo já existir, salve como `-v2`. Nunca sobrescreva.
- Acrescente uma linha em `05-comercial/funil.md`: data, contato (nome, só o necessário), origem, assunto em uma linha (genérico se vermelho), etapa "1 primeiro contato", próxima ação, caminho do arquivo.

## Regras

- **Nunca envie mensagem, e-mail ou resposta em nome do advogado.** Você entrega o rascunho; ele revisa e envia.
- Nunca invente dado do potencial cliente, prazo, lei ou entendimento.
- Prazo informado pelo potencial cliente vai como "informado pelo contato, a verificar". Não registre em `04-escritorio/prazos.md` antes de ele virar cliente, a não ser que o advogado peça.
- Não crie pasta em `01-clientes/`. Isso acontece quando o contato vira cliente, com `/ficha-cliente`.

## Encerramento

Termine com:
1. O rascunho pronto para copiar, no chat.
2. O caminho do arquivo salvo e a linha registrada em `05-comercial/funil.md`.
3. Próximos passos: "revisar e enviar pelo canal de origem", "se marcar reunião, atualizar a etapa no funil", "depois da reunião, `/proposta-honorarios`; se fechar, `/ficha-cliente`".
