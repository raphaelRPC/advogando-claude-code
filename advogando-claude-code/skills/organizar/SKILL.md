---
name: organizar
description: A porta de entrada da sede. O advogado solta um ou mais arquivos (autos em PDF, publicação, e-mail ou mensagem de cliente, transcrição de reunião, documento do cliente, contrato para revisar) e esta habilidade descobre o que é cada um, de qual cliente e de qual processo ou consulta, cria as pastas que faltam a partir dos modelos do escritório, guarda cada arquivo no lugar certo com o nome no padrão e escreve sozinha a capa, o andamento, a folha da consulta e a linha do prazo. Mostra o plano inteiro numa tabela e só executa com um OK. O advogado nunca preenche arquivo. Use quando o advogado disser "organiza", "organiza isso", "/organizar", "chegou isso", "guarda isso no lugar certo", "baixei os autos", "chegou uma publicação", "o cliente mandou", "chegou um e-mail", "põe isso na pasta do cliente", ou arrastar arquivos para a conversa sem dizer o que fazer.
---

# Organizar

O advogado faz três coisas: solta o arquivo, diz o que quer em uma frase (ou nada) e aprova. Você faz o resto, no padrão do escritório. Nunca peça ao advogado para abrir, criar ou preencher um arquivo. Quando precisar de uma decisão dele, pergunte na conversa e escreva você a resposta no arquivo.

## Antes de começar: a sede e os modelos

1. Confira se a pasta aberta é a sede: `CLAUDE.md` na raiz e `01-clientes/`. Leia o `CLAUDE.md`. Se não for a sede, diga em uma linha qual pasta abrir e pare.
2. Confira se existem `01-clientes/_modelo-cliente/`, `_modelo-processo/` e `_modelo-consulta/`. O que faltar, instale a partir de `assets/modelos/` desta habilidade. Mostre numa linha quais modelos vai instalar e instale junto com o plano do passo 4, no mesmo OK. Se o escritório já tiver um modelo próprio, use o dele e não substitua.
3. Se já existir um `_modelo-cliente/` antigo, sem `processos/` e `consultas/`, avise em uma linha e proponha acrescentar as gavetas que faltam, sem apagar nada.

## Entrada

- Arquivos arrastados para a conversa (caminhos de qualquer lugar do computador, inclusive Downloads).
- Ou arquivos soltos na raiz de `00-caixa-de-entrada/` (fora de `para-catalogar/` e `duvidas/`, que são da base de conhecimento).
- Uma frase opcional do advogado ("é do processo da Alfa", "cliente novo"). Se vier só o arquivo, descubra sozinho.

Se não houver arquivo nenhum, diga: "Arraste para cá o que chegou, ou solte em `00-caixa-de-entrada/`, e me chame de novo."

## Semáforo

Antes de copiar qualquer coisa, procure dado vermelho conforme `04-escritorio/semaforo-do-sigilo.md` (saúde, criança ou adolescente, segredo de justiça, biometria, orientação sexual, religião, origem racial, dado de terceiro sem vínculo com o caso). Se encontrar, diga o tipo e onde está, sem reproduzir, e pergunte como seguir. Siga só com o OK.

## Passo 1 · O que é cada arquivo

Leia o começo de cada arquivo (PDF grande: as primeiras páginas) e classifique:

| Tipo | Como reconhecer |
|---|---|
| Autos | PDF com várias peças, número CNJ, folhas numeradas |
| Publicação ou intimação | Diário, DJEN, "intime-se", "prazo de", data de disponibilização |
| Peça ou decisão avulsa | Uma peça só, de um processo |
| E-mail ou mensagem de cliente com caso novo | Relato de um problema, pedido de ajuda |
| E-mail ou mensagem com pergunta (consulta) | "Posso...?", "qual o risco de...?", sem processo |
| Transcrição ou resumo de reunião | Falas, "reunião", data, participantes |
| Documento do cliente | Contrato, holerite, recibo, notificação, documento pessoal |
| Contrato para revisar ou redigir | Minuta enviada para análise |
| Peça ou modelo do escritório | Peça boa para virar modelo: vai para a base, pelo `/base-conhecimento` |

Se não souber o que é, pergunte em uma linha, com a sua melhor hipótese.

## Passo 2 · De quem é

- Número CNJ no arquivo: procure `01-clientes/*/processos/<número>-*/`.
- Nomes de partes, empresa ou remetente: procure nas `ficha.md` de `01-clientes/`.
- Achou um só: use. Achou mais de um: pergunte qual, em uma linha. Não achou: é cliente novo, processo novo ou consulta nova.
- A frase do advogado vale mais que a sua dedução.

## Passo 3 · O que você vai fazer com cada um

| Tipo | Destino | O que você faz junto |
|---|---|---|
| Autos | `processos/<número-CNJ>-<tipo>/autos/original/` | Se o processo não tem pasta, cria a partir de `_modelo-processo/`. Converte para `autos/md/` (uma peça por arquivo, `AAAA-MM-DD-tipo.md`, com `(fls. N)` e `[ILEGÍVEL · fls. N]`), escreve `00-indice.md`, a `capa.md` e o `andamento.md`. Se o Dr. Cláudio estiver instalado, siga o `abrir-processo` dele |
| Publicação | `comunicacoes/AAAA-MM-DD-publicacao-<assunto>.md` | Siga o `/triagem-publicacao`: linha em `04-escritorio/prazos.md` e linha no `andamento.md` do processo. Atualiza o próximo ato da capa |
| Peça, decisão ou ata avulsa | `processos/<processo>/autos/md/AAAA-MM-DD-tipo.md` (e o PDF em `autos/original/`) | Linha no `andamento.md`. Atualiza a capa se mudar a fase ou o próximo ato. Se abrir prazo (razões finais, manifestação, recurso), propõe a linha em `04-escritorio/prazos.md` com `[VERIFICAR NO SISTEMA]` |
| Caso novo | Pasta nova `01-clientes/AAAA-NNN-nome/`, a partir de `_modelo-cliente/` | Siga o `/ficha-cliente`: ficha preenchida, conflito conferido, relato em `comunicacoes/` |
| Consulta | `consultas/AAAA-MM-DD-tema/`, a partir de `_modelo-consulta/` | E-mail em `documentos/`. Escreve a `consulta.md` com o que o e-mail responde e faz ao advogado, na conversa, as perguntas que faltam. Se o Dr. Cláudio estiver instalado, siga o `abrir-consulta` dele |
| Transcrição de reunião | `atendimento/AAAA-MM-DD-reuniao-<nome>.md` | Linha no histórico da ficha. Oferece a narrativa dos fatos como próximo passo |
| Transcrição de ensaio de sustentação oral | `processos/<processo>/pecas/sustentacao-oral-<recurso>-ensaio-N-transcricao.md` | Oferece a análise do ensaio pela `sustentacao-oral` do Dr. Cláudio |
| Documento do cliente | `documentos/AAAA-MM-DD-tipo-descricao.ext` | Linha no histórico da ficha. Se for de um processo e servir de prova, oferece a análise como próximo passo |
| Contrato | `contratos/AAAA-MM-tema/original.ext` | Oferece a revisão como próximo passo |

Nomes: minúsculas, sem acento, com hífen. A data do nome é a do documento; sem data no documento, a de hoje.

## Passo 4 · Mostrar o plano e pedir um OK só

Mostre uma tabela:

| Arquivo | O que é | De quem | Vai para | O que eu faço junto |
|---|---|---|---|---|

Embaixo: os modelos que vai instalar, se houver, e as pastas novas que vai criar. Termine com "Posso fazer?". Um OK vale para a tabela inteira. Se o advogado corrigir uma linha, refaça só essa linha e mostre de novo.

## Passo 5 · Fazer

- Copie, nunca mova nem apague o original. O arquivo em Downloads ou na caixa de entrada continua onde estava; ao final, ofereça apagar as cópias da caixa de entrada.
- Nunca sobrescreva. Se já existir um arquivo com o mesmo nome, acrescente `-2`.
- Nunca altere o que está em `autos/original/`.
- Capa, andamento, ficha e folha da consulta: você escreve. O que não está nos arquivos vira `[A CONFIRMAR]`. Lei, súmula e precedente levam `[VERIFICAR]`. Data de prazo leva `[VERIFICAR NO SISTEMA]`.
- Antes de escrever a capa, leia a que já existe e mude só o que o arquivo novo mudou.

## Passo 6 · Fechar em poucas linhas

1. O que foi feito, numa lista curta: arquivo › onde ficou.
2. O que mudou na capa (fase, próximo ato) e no `prazos.md`, se mudou.
3. O que ficou `[A CONFIRMAR]`, em forma de pergunta, no máximo três. Pergunte uma de cada vez se o advogado quiser responder agora, e escreva você a resposta no arquivo.
4. Um próximo passo sugerido, em uma linha. Exemplo: "Quer que eu analise os documentos que o cliente mandou?"

## Regras

- Respeite as regras inegociáveis do `CLAUDE.md`.
- O advogado não preenche arquivo. Se faltar informação, pergunte na conversa.
- No máximo três perguntas antes do plano. O resto vira `[A CONFIRMAR]`.
- Não redija peça nem mande mensagem ao cliente. Organizar é guardar no lugar e manter capa, andamento e ficha em dia.
- Ao terminar, diga em que arquivos gravou.
