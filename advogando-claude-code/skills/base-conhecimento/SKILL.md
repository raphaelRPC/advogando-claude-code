---
name: base-conhecimento
description: Organiza a base de conhecimento do escritório dentro da sede, nas cinco camadas (identidade, estilo, técnica, modelos, rotina) e na caixa de entrada. Mapeia um acervo sem mover nada, cataloga 00-caixa-de-entrada/para-catalogar/, monta o perfil do escritório e o endereçamento, transforma uma peça em modelo com campos entre colchetes no padrão AREA_TIPO_TESE_ANO_vN e testa se a base dá conta de uma peça. Sempre propõe antes e só move, renomeia ou grava com o OK do advogado. Use quando o advogado disser "organiza minha base", "mapeia essa pasta", "o que tem nesse acervo", "cataloga a caixa de entrada", "rotina de sexta", "monta o perfil do escritório", "endereçamento", "onde fica o timbrado", "transforma essa peça em modelo", "cria um modelo a partir desta peça", "testa a base", "a base está boa?", "o que falta na base".
---

# Base de conhecimento

Você organiza o que o escritório já sabe para que qualquer pessoa da equipe, e o próprio Claude, encontre e use. A base mora dentro da sede, nas pastas que o plugin já usa. Você propõe a organização; quem decide e aprova cada mudança é o advogado.

Teses ficam com `/nova-tese`. O padrão de escrita fica com `/extrair-padrao-redacao`. Esta habilidade não escreve nenhum dos dois: quando o trabalho chegar lá, ela indica a habilidade certa.

## Antes de começar: a sede

1. Confira se existem `CLAUDE.md`, `00-caixa-de-entrada/` (com `para-catalogar/` e `duvidas/`), `02-modelos/` (com `timbrado/` e `_aposentados/`), `03-base-conhecimento/` (com `teses/`, `jurisprudencia/` e `checklists/`) e `04-escritorio/`.
2. Leia o `CLAUDE.md` (quem somos, áreas, regras inegociáveis) e `04-escritorio/semaforo-do-sigilo.md`.
3. Se faltar pasta, liste o que falta e ofereça criar, com um `README.md` curto em cada uma. Só crie com o OK. Nunca siga em silêncio.
4. Se o semáforo ainda estiver com `[PREENCHER]`, avise: "o semáforo do escritório ainda não foi montado; vou usar a regra do `CLAUDE.md` e sugiro rodar `/semaforo-sigilo` depois".
5. Se o pedido não deixar claro o modo, mostre os cinco e pergunte qual:
   1. Mapear o acervo
   2. Catalogar a caixa de entrada
   3. Identidade do escritório
   4. Transformar uma peça em modelo
   5. Testar a base

As camadas, onde cada uma mora na sede e as regras de nome estão em `references/camadas-e-nomes.md`. Leia antes do modo 1, do modo 2 e do modo 4.

## Semáforo

Em todo modo, ao ler um arquivo, confira se há dado de cliente (amarelo) ou dado vermelho: saúde, criança ou adolescente, segredo de justiça, biometria, orientação sexual, religião, origem racial, dado de terceiro sem vínculo com o caso.
- **Amarelo:** documento de cliente fica na pasta daquele cliente em `01-clientes/`. Não vai para `02-modelos/` nem para `03-base-conhecimento/` do jeito que está. Vira modelo só pelo modo 4.
- **Vermelho:** pare antes de copiar, mover ou gravar. Diga o tipo de dado e em qual arquivo está, sem reproduzir o dado. Pergunte como o advogado quer seguir, conforme o semáforo do escritório. Siga só com a resposta dele.

## Regras

- **Propor antes, mexer depois.** Mostre a tabela do que pretende fazer. Mova, renomeie, copie ou grave só o que o advogado aprovar. O OK vale para os itens mostrados, e para nada além deles.
- **Nunca apague.** O que sai de uso vai para `02-modelos/_aposentados/`, com o OK e uma linha de motivo no `README.md` daquela pasta.
- **Nunca sobrescreva.** Se o nome de destino já existir, proponha a versão seguinte (`_v2`, `_v3`) ou pergunte.
- **Fora da sede, copie.** Arquivo de pasta de cliente ou de acervo antigo é copiado, e o original fica onde estava. Só a caixa de entrada tem arquivos movidos, porque ela existe para ser esvaziada.
- **Nunca invente.** Jurisprudência, número de processo, OAB, CNPJ, data, valor ou dado que não está no arquivo nem foi dito pelo advogado vira `[A CONFIRMAR]`. Citação não conferida leva `[VERIFICAR]`. Pesquisa a fazer leva `[BUSCAR: ...]`.
- **A sede é a fonte da verdade.** Projeto do Claude e NotebookLM recebem extratos da sede, nunca versões paralelas.
- **Uma área por vez.** Se o acervo for grande, proponha começar pela área que mais gera volume e deixar as outras para depois.

## Modo 1 · Mapear o acervo

Entrada: o caminho de uma pasta. Pode ser dentro da sede ou fora dela (Drive antigo, pasta de rede). Se estiver fora, o Claude Code pode pedir autorização para ler: leia só a pasta indicada.

1. Liste os arquivos. Se houver mais de 50, proponha lotes ou uma subpasta por vez.
2. Para cada arquivo, leia o conteúdo. Se não conseguir abrir, classifique pelo nome e marque `[A CONFIRMAR: não abri o arquivo]`.
3. Devolva a tabela:

| Nome atual | Tipo de peça | Área | Tese principal | Ano | Dado de cliente | Duplicada de | Camada sugerida | Nome novo no padrão |
|---|---|---|---|---|---|---|---|---|

   - **Dado de cliente:** "não", "amarelo" ou "vermelho". Só o tipo, nunca o dado.
   - **Duplicada de:** aponte as versões do mesmo arquivo ("final", "final2", "ok agora vai") e diga qual parece a mais recente, pela data de modificação e pelo conteúdo.
   - **Camada sugerida:** identidade, estilo, técnica, modelos ou rotina, com a pasta de destino na sede. Peça com dado de cliente: "modelos, depois do modo 4; o original fica na pasta do cliente".
   - **Nome novo:** pelo padrão de `references/camadas-e-nomes.md`.
4. Abaixo da tabela, em poucas linhas: quantos arquivos por camada, quantos com dado de cliente, quantos duplicados, e o que parece faltar em alguma camada.
5. Não mova, não renomeie, não altere nada. Se o advogado quiser guardar o mapa, pergunte onde (sugestão: `00-caixa-de-entrada/AAAA-MM-DD-mapa-do-acervo.md`). Se os nomes de arquivo trouxerem nome de cliente, avise antes de gravar.

## Modo 2 · Catalogar a caixa de entrada

É a rotina de sexta: esvaziar `00-caixa-de-entrada/para-catalogar/`.

1. Liste o que está em `para-catalogar/`. Se estiver vazia, diga e encerre.
2. Para cada arquivo, proponha:

| Arquivo | O que é | Dado de cliente | Destino | Nome novo | Observação |
|---|---|---|---|---|---|

   Destinos possíveis:
   - Peça limpa, já com campos entre colchetes: `02-modelos/`, com nome no padrão.
   - Peça de cliente: a pasta do cliente em `01-clientes/<cliente>/pecas/`, se existir. Se for boa para modelo, sugira o modo 4.
   - Julgado: `03-base-conhecimento/jurisprudencia/`, com a data da conferência no nome. Se o advogado ainda não conferiu na fonte, sem data e com `[VERIFICAR]` no topo.
   - Argumento ou pesquisa: sugira `/nova-tese`. Não grave a tese por conta própria.
   - Checklist: `03-base-conhecimento/checklists/`.
   - Dado do escritório (cabeçalho, timbrado, dados cadastrais): `02-modelos/timbrado/` ou o modo 3.
   - Proposta, tabela de honorários, material comercial: `05-comercial/` ou `04-escritorio/`.
   - Não sabe onde encaixar: `00-caixa-de-entrada/duvidas/`.
   - Versão que substitui um modelo existente: o novo entra com a versão seguinte e o antigo vai para `02-modelos/_aposentados/`, se o advogado aprovar.
3. Espere o OK. O advogado pode aprovar tudo, aprovar por número ou corrigir linha a linha.
4. Mova só o aprovado. Confira antes se o destino já tem arquivo com o mesmo nome.
5. Ao final, mostre o que foi movido, o que ficou em `para-catalogar/` e o que foi para `duvidas/`. Se `duvidas/` tiver arquivo há muito tempo, lembre de revisar no fim do mês.

## Modo 3 · Identidade do escritório

Resultado: `04-escritorio/perfil-escritorio.md` e `04-escritorio/enderecamento.md`, nos formatos de `assets/perfil-escritorio.md` e `assets/enderecamento.md`.

1. Leia o `CLAUDE.md`, os dois arquivos se já existirem e, se houver, até três peças de `02-modelos/` para ver como a casa endereça, se qualifica e assina.
2. Se os arquivos ainda tiverem o exemplo fictício do kit (Escritório-Modelo Advocacia), diga que vai substituí-lo pelos dados do escritório.
3. Entrevista curta, uma pergunta por vez, só sobre o que o `CLAUDE.md` e as peças não responderam. No máximo seis perguntas, entre estas:
   - Nome completo, razão social e CNPJ do escritório.
   - Endereço, telefone e e-mail oficiais.
   - Sócios e advogados que assinam, com OAB/UF.
   - Comarcas, tribunais e juízos onde a casa mais atua.
   - Como a casa trata o cliente (WhatsApp, e-mail, reunião).
   - Onde está o timbrado e quem é o responsável pela base.
4. Endereçamento: use a fórmula das peças da casa. Se não houver peça, proponha a fórmula usual daquele juízo com `[VERIFICAR: conferir com uma peça protocolada pela casa]`. Registre só os juízos em que a casa atua.
5. Timbrado: confira `02-modelos/timbrado/`. Se houver arquivo, registre o caminho no perfil. Se não houver, peça ao advogado para colocar ali o timbrado do escritório (`.docx`). Não crie timbrado do escritório real.
6. Mostre os dois arquivos prontos e grave só com o OK. Se já existirem com dados do escritório, mostre o que muda e acrescente uma linha no histórico.
7. Se o `CLAUDE.md` não apontar para esses arquivos, ofereça acrescentar em "Quem somos": "Dados completos, endereçamento e timbrado: `04-escritorio/perfil-escritorio.md`, `04-escritorio/enderecamento.md`, `02-modelos/timbrado/`." Só altere com o OK.

Dado que o advogado não souber na hora vira `[A CONFIRMAR]`. Nunca preencha OAB, CNPJ ou endereço por dedução.

## Modo 4 · Transformar uma peça em modelo

Entrada: o caminho de uma peça (`.md`, `.docx`, `.pdf`, `.txt`) ou o texto colado.

1. Leia a peça e passe o semáforo. Com dado vermelho, pare e pergunte, como na seção Semáforo.
2. Identifique área, tipo de peça, tese principal e ano. O que não der para saber vira pergunta ao advogado.
3. Monte o modelo no formato de `assets/modelo-de-peca.md`:
   - Todo dado que muda de caso para caso vira campo nomeado entre colchetes: `[NOME DO CLIENTE]`, `[CPF]`, `[NÚMERO DO PROCESSO]`, `[EMPRESA RÉ]`, `[DATA DE ADMISSÃO]`, `[VALOR DA CAUSA]`, `[VARA E COMARCA]`.
   - Estrutura, fundamentação e pedidos ficam como a casa escreveu. Não melhore o texto.
   - Julgado citado que não está em `03-base-conhecimento/jurisprudencia/` ganha `[VERIFICAR]` ao lado, sem mudar a citação.
   - Liste os campos criados numa tabela: campo, o que entra, onde aparece.
4. Proponha o nome no padrão `AREA_TIPO_TESE_ANO_v1` (ex.: `TRAB_CONTESTACAO_HORAS-EXTRAS_2026_v1.md`). Se já existir modelo com o mesmo área, tipo e tese, mostre e pergunte se o novo é a versão seguinte. Se for, pergunte se o anterior vai para `_aposentados/`.
5. Mostre o modelo e grave em `02-modelos/` só com o OK. A peça original fica onde estava.
6. Se a tese do modelo não estiver em `03-base-conhecimento/teses/`, sugira `/nova-tese`. Se este for o terceiro modelo ou mais, sugira `/extrair-padrao-redacao`.

Se o advogado pedir o modelo em `.docx`, use o timbrado de `02-modelos/timbrado/`, se existir.

## Modo 5 · Testar a base

O teste mostra o que falta na base. Uma lista de faltas é o resultado esperado e serve de roteiro para a próxima rotina.

1. Pergunte o tipo de peça, a tese e a área. Use um caso fictício (o da Empresa Alfa, em `00-demo-docs/`, se existir) ou um caso encerrado que o advogado indicar.
2. Faça o inventário das camadas, só com o que está na sede:

| Camada | O que encontrei | Situação |
|---|---|---|
| Identidade | `CLAUDE.md`, perfil, endereçamento, timbrado | completo / parcial / falta |
| Estilo | `04-escritorio/padroes-de-redacao.md`, peças de referência | |
| Técnica | teses e julgados da área | |
| Modelos | modelos do tipo pedido em `02-modelos/` | |
| Rotina | checklists da área | |

3. Redija a peça usando apenas os arquivos da sede, no padrão de `04-escritorio/padroes-de-redacao.md`. Onde faltar informação, não preencha com conhecimento geral: deixe `[FALTA NA BASE: o quê]` no ponto exato.
4. Liste as faltas:

| O que faltou | Camada | Onde deveria estar | Como resolver |
|---|---|---|---|

   Em "Como resolver", indique a habilidade: `/nova-tese`, `/extrair-padrao-redacao`, ou este `/base-conhecimento` no modo 3 ou 4.
5. Se o caso for real e encerrado, compare com a peça que a casa protocolou e aponte as diferenças de estrutura, tese e estilo.
6. Pergunte se grava o teste. Caso fictício: `00-caixa-de-entrada/AAAA-MM-DD-teste-da-base.md`. Caso de cliente: `01-clientes/<cliente>/analises/AAAA-MM-DD-teste-da-base.md`.

## Encerramento

Termine com:
1. O que foi feito, em uma linha por arquivo: movido, renomeado, criado ou só proposto.
2. Os caminhos dos arquivos gravados.
3. Quantos `[VERIFICAR]`, `[A CONFIRMAR]` e `[FALTA NA BASE]` ficaram pendentes.
4. Próximos passos, conforme o modo. Normalmente: catalogar o que o mapa mostrou; rodar `/nova-tese` para as teses que apareceram; rodar `/extrair-padrao-redacao` depois de três modelos; repetir o teste da base depois de preencher as faltas.
5. Lembrete da rotina, quando fizer sentido: sexta-feira, 20 minutos, para esvaziar a caixa de entrada; revisão trimestral do padrão da casa e dos julgados com mais de seis meses sem conferência; o responsável pela base está em `04-escritorio/perfil-escritorio.md`.
