# Plugin Advogando com o Claude Code

Catorze habilidades para o escritório de advocacia trabalhar dentro da sede. Cada uma é um procedimento padrão: você escreve uma vez, e ela segue o mesmo roteiro em cada uso. Quem confere o resultado é você. O plugin acompanha o curso Advogando com o Claude Code, de Raphael Cardoso, e funciona sobre a estrutura do kit do escritório-modelo.

## As habilidades

| Habilidade | O que faz | Quando usar | Módulo |
|---|---|---|---|
| `/semaforo-sigilo` | Classifica documento, texto ou pasta em verde, amarelo ou vermelho e sugere a anonimização. Também monta o semáforo do escritório | Antes de colocar qualquer documento real na sede | 2 |
| `/base-conhecimento` | Mapeia o acervo, cataloga a caixa de entrada, monta o perfil e o endereçamento do escritório, transforma peça em modelo e testa a base. Propõe, e só move com o seu OK | Ao organizar a base, toda sexta para esvaziar a caixa de entrada, e quando uma peça merece virar modelo | 2 |
| `/extrair-padrao-redacao` | Lê os modelos de `02-modelos/` e escreve `04-escritorio/padroes-de-redacao.md` | Quando colocar modelos novos, ou se as minutas não tiverem a cara da casa | 2 |
| `/nova-tese` | Cria uma tese em `03-base-conhecimento/teses/` com fundamentos e post-it `[VERIFICAR]` | Quando um argumento merece ficar guardado | 2 |
| `/organizar` | A porta de entrada: você arrasta o arquivo (autos, publicação, e-mail, transcrição, documento) e ela guarda no lugar certo, cria as pastas e escreve capa, andamento e ficha | Chegou qualquer coisa | 4 |
| `/ficha-cliente` | Transforma e-mail, mensagem ou resumo de ligação em ficha e cria a pasta do cliente | Chegou um cliente novo | 3 |
| `/analise-documentos` | Lê os documentos do cliente, faz uma análise por documento e a visão geral cruzada | Os documentos chegaram | 4 |
| `/minuta-peca` | Redige a minuta no padrão da casa, com `[VERIFICAR]` em toda citação | Hora de redigir | 4 |
| `/revisor-senior` | Revisa a minuta como advogado sênior. Aponta, não corrige | Antes de qualquer peça sair | 4 |
| `/triagem-publicacao` | Extrai os dados da intimação, estima a data-limite, classifica a urgência e registra em `prazos.md`. Também busca no DJEN pela OAB | Saiu publicação | 5 |
| `/painel-prazos` | Gera o painel HTML de uma página a partir de `prazos.md` | Depois de cada triagem, ou para ver a semana | 5 |
| `/primeiro-contato` | Prepara o rascunho de resposta ao potencial cliente, dentro do Provimento 205 | Chegou mensagem de quem ainda não é cliente | 6 |
| `/proposta-honorarios` | Monta a proposta a partir da ficha e da tabela do escritório | Depois da reunião com o potencial cliente | 6 |
| `/auditoria-portas` | Lista plugins, conectores e permissões, com o risco de cada porta | Depois de instalar algo novo, e uma vez por mês | 7 |

## Como chamar

Três jeitos, todos funcionam:
- Digite `/` e o começo do nome (ex.: `/ficha-cliente`). O menu mostra a habilidade. O nome completo é `/advogando-claude-code:ficha-cliente`.
- Peça em português: "faz a ficha deste e-mail", "tria essa publicação", "gera o painel de prazos". O Claude reconhece pelo pedido.
- Passe o arquivo junto: `/triagem-publicacao leia 00-demo-docs/publicacao-djen-ficticia.md`.

## O que todas as habilidades fazem igual

- **Conferem a sede.** Se a pasta ou o arquivo esperado não existir, avisam e oferecem criar.
- **Não inventam.** Lei, súmula, jurisprudência, número de processo, prazo ou valor que não estão na sede viram `[VERIFICAR]` (dúvida), `[A CONFIRMAR]` (dado que falta) ou `[BUSCAR: ...]` (pesquisa a fazer).
- **Checam o semáforo.** Se encontrarem dado vermelho (saúde, menores, segredo de justiça, biometria, orientação sexual, religião), param, avisam onde está sem reproduzir o dado e sugerem `/semaforo-sigilo`.
- **Não apagam nem sobrescrevem.** Minutas e propostas ganham `-v2`, `-v3`.
- **Não enviam nada.** Mensagem, e-mail, proposta e protocolo são sempre do advogado.
- **Terminam dizendo onde salvaram** e quais são os próximos passos.

## A sede que elas esperam

```
CLAUDE.md                     manual da casa
00-caixa-de-entrada/          para-catalogar/, duvidas/
00-demo-docs/                 documentos fictícios de treino
01-clientes/_modelo-cliente/  ficha.md, documentos/, analises/, pecas/, comunicacoes/
02-modelos/                   timbrado/, _aposentados/
03-base-conhecimento/         teses/, jurisprudencia/, checklists/
04-escritorio/                perfil-escritorio.md, enderecamento.md, padroes-de-redacao.md,
                              prazos.md, semaforo-do-sigilo.md, processos-internos.md,
                              registro-de-portas.md, tabela-honorarios.md
05-comercial/                 personas.md, funil.md, propostas/
```

A base de conhecimento mora nessas pastas, em cinco camadas: identidade, estilo, técnica, modelos e rotina. O mapa de cada camada está em `skills/base-conhecimento/references/camadas-e-nomes.md`.

O kit do escritório-modelo traz essa estrutura pronta. Abra o Claude Code na pasta do kit (ou na sua sede, com a mesma estrutura) antes de chamar as habilidades.

## Prazos: o que este plugin não substitui

`/triagem-publicacao` e `/painel-prazos` estimam datas em dias úteis com os feriados nacionais (2026 e 2027) e os feriados do foro que você cadastrar em `04-escritorio/prazos.md`. É apoio. O controle oficial continua sendo o sistema do tribunal e o do escritório. Toda data sai com `[VERIFICAR NO SISTEMA]`.

Os scripts em Python (`triagem-publicacao/scripts/prazo.py`, `triagem-publicacao/scripts/djen.py` e `painel-prazos/scripts/gerar_painel.py`) fazem a conta sempre pela mesma regra. Sem Python, as habilidades fazem a conta à mão e mostram cada passo.

Curso independente, criado por Raphael Cardoso. Claude e Claude Code são marcas da Anthropic. Este plugin não é oficial nem tem patrocínio ou vínculo com a Anthropic.
