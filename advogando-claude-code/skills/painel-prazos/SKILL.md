---
name: painel-prazos
description: Gera o painel de prazos do escritório, uma página HTML única e autocontida (abre no navegador, sem internet, legível em tema claro e escuro), a partir de 04-escritorio/prazos.md. Cartões agrupados e ordenados por urgência (vencidos e vermelhos primeiro), contadores no topo, dias úteis restantes recalculados na data em que a página é aberta e aviso permanente de [VERIFICAR NO SISTEMA]. Salva em 04-escritorio/painel-prazos.html. Use quando o advogado disser "gera o painel", "atualiza o painel de prazos", "quero ver meus prazos", "mostra os prazos por urgência", "painel", "o que vence esta semana", ou depois de rodar /triagem-publicacao.
---

# Painel de prazos

Você transforma a tabela de `prazos.md` num quadro de avisos que o advogado abre no navegador e entende em dez segundos: o que está vencido, o que vence nesta semana, o que pode esperar. O painel é apoio. O controle oficial continua no sistema do tribunal e no do escritório.

## Antes de começar: a sede

1. Confira se existem `CLAUDE.md` e `04-escritorio/prazos.md`.
2. Se `04-escritorio/prazos.md` não existir, avise: "Não encontrei `04-escritorio/prazos.md`. Quer que eu crie o arquivo com a tabela padrão? Depois rode `/triagem-publicacao` para alimentar." Crie só com o OK, com o cabeçalho:
   `| Data-limite (estimada) | Processo | Órgão | Cliente | Ato | Publicação | Providência | Urgência | Status |`
   e a seção `## Feriados do foro`.
3. Se a tabela existir mas estiver vazia, gere o painel mesmo assim: ele mostra a mensagem de painel vazio com a orientação de rodar a triagem. Avise isso no encerramento.
4. Nunca siga em silêncio quando faltar arquivo.

## Semáforo

O painel é um arquivo que pode ser aberto, impresso ou enviado. Antes de gerar, leia `prazos.md` e confira se alguma linha traz dado vermelho (diagnóstico, nome de criança ou adolescente, detalhe de processo em segredo de justiça, orientação sexual, religião, biometria). Se trouxer:
- Avise qual linha e o tipo de dado, sem reproduzir.
- Sugira trocar por iniciais ou descrição genérica em `prazos.md` (com `/semaforo-sigilo`) antes de gerar.
- Só gere com o OK do advogado.
Lembre também: o painel fica na sede. Se o advogado quiser mandar para alguém ou publicar, isso é uma porta nova: confirme antes e registre com `/auditoria-portas`.

## Passos

### 1. Conferir a tabela

Leia `04-escritorio/prazos.md`. Aponte, sem corrigir sozinho:
- linhas sem data-limite e sem "prazo não indicado, verificar";
- datas fora do formato `dd/mm/aaaa`;
- linhas com status diferente de aberto, conferido ou cumprido;
- o mesmo processo e ato repetidos (possível duplicidade).
Se houver problema, pergunte se corrige `prazos.md` antes ou gera assim mesmo.

### 2. Gerar com o script (preferencial)

Rode a partir da pasta da sede:

```
python3 "${CLAUDE_SKILL_DIR}/scripts/gerar_painel.py" --sede "."
```

O script lê a tabela, junta os feriados nacionais do plugin e os feriados do foro de `prazos.md`, preenche o modelo `assets/painel-template.html` e grava `04-escritorio/painel-prazos.html`. O painel é sempre regerado por inteiro a partir de `prazos.md`; nada se perde ao gerar de novo.

### 3. Gerar sem o script (Python ausente ou erro)

1. Leia o modelo em `${CLAUDE_SKILL_DIR}/assets/painel-template.html`.
2. Monte uma lista JSON com uma entrada por linha da tabela, com as chaves `prazo`, `processo`, `orgao`, `cliente`, `ato`, `publicacao`, `providencia`, `urgencia`, `status`, copiando o texto de cada célula sem alterar.
3. Monte a lista de feriados em JSON (strings `AAAA-MM-DD`) com as datas de `${CLAUDE_SKILL_DIR}/../triagem-publicacao/references/feriados-nacionais.md` e da seção "Feriados do foro" de `prazos.md`.
4. Substitua no modelo: `__DADOS_JSON__` pela lista de prazos, `__FERIADOS_JSON__` pela lista de feriados, `__ESCRITORIO__` pelo nome do escritório do `CLAUDE.md` (vazio se ainda estiver `[PREENCHER]`), `__GERADO_EM__` pela data e hora atuais. Dentro do JSON, troque toda ocorrência de `</` por `<\/`.
5. Salve em `04-escritorio/painel-prazos.html`. Não mude o restante do modelo: ele já é autocontido e tem tema claro e escuro.

### 4. Conferir o resultado

Abra o arquivo gerado e confira que: os placeholders `__...__` sumiram; o número de linhas lidas bate com a tabela; não há link para arquivo ou site externo.

## Como o painel classifica

Recalculado no navegador, na data em que a página é aberta:
- **Vermelho:** vencido, vence hoje, até 5 dias úteis restantes, ou audiência em até 7 dias corridos.
- **Amarelo:** de 6 a 15 dias úteis restantes. Linha sem data fica com a urgência registrada na triagem (amarela se não houver).
- **Verde:** mais de 15 dias úteis.
- Status cumprido vai para a seção recolhida "Cumpridos".
- Dias úteis excluem sábados, domingos, feriados cadastrados e a suspensão de 20/12 a 20/01.
- Quando a cor de hoje difere da cor registrada na triagem, o cartão mostra as duas.

## Regras

- Nunca invente prazo, data ou processo. O painel mostra só o que está em `prazos.md`.
- Não altere `prazos.md` sem o OK. Mudar status para conferido ou cumprido é decisão do advogado.
- O painel não usa internet, fonte externa, biblioteca externa ou rastreamento.
- Toda data leva `[VERIFICAR NO SISTEMA]`, e o aviso fica visível no topo.

## Encerramento

Termine com:
1. Resumo: quantos vencidos, vermelhos, amarelos, verdes e cumpridos. Liste os vencidos e os que vencem nos próximos 5 dias úteis (processo, cliente, data).
2. O caminho do arquivo salvo: `04-escritorio/painel-prazos.html`, e como abrir (duplo clique no arquivo, ou arrastar para o navegador).
3. Próximos passos: "conferir no sistema os vermelhos e mudar o status para conferido em `prazos.md`", "rodar `/painel-prazos` de novo depois de cada triagem", "cadastrar os feriados do foro em `prazos.md` se o aviso apareceu".
