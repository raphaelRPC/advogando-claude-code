# Camadas e nomes

Referência do `/base-conhecimento`. Diz onde cada coisa mora na sede e como se chama.

## As cinco camadas dentro da sede

A base não tem pasta própria: as camadas moram nas pastas da sede.

| Camada | Pergunta | Onde mora na sede |
|---|---|---|
| Identidade | Quem é o escritório? | `CLAUDE.md` (quem somos), `04-escritorio/perfil-escritorio.md`, `04-escritorio/enderecamento.md`, `02-modelos/timbrado/` |
| Estilo | Como o escritório escreve? | `04-escritorio/padroes-de-redacao.md` (o padrão da casa) e as peças de referência em `02-modelos/` |
| Técnica | O que o escritório defende? | `03-base-conhecimento/teses/` (ficha com ataque do adversário e resposta da casa) e `03-base-conhecimento/jurisprudencia/` (data da conferência no nome) |
| Modelos | O que o escritório já produziu? | `02-modelos/`, nome no padrão `AREA_TIPO_TESE_ANO_vN`, e `02-modelos/_aposentados/` |
| Rotina | Como o escritório opera? | `03-base-conhecimento/checklists/`, `04-escritorio/` e `05-comercial/` |
| Caixa de entrada | O que ainda não foi catalogado | `00-caixa-de-entrada/`, com `para-catalogar/` e `duvidas/` |

Quem escreve cada camada:
- Identidade: `/base-conhecimento`, modo 3.
- Estilo: `/extrair-padrao-redacao`.
- Técnica: `/nova-tese` para as teses; julgados entram pela caixa de entrada, depois de conferidos na fonte.
- Modelos: `/base-conhecimento`, modo 4.
- Rotina: o advogado, com as habilidades de cada módulo.

## Caixa de entrada

Tudo que é novo cai primeiro em `00-caixa-de-entrada/para-catalogar/` e é catalogado depois, na rotina de sexta. O que não tem lugar claro vai para `duvidas/` e é revisto no fim do mês.

Peça boa protocolada: uma cópia vai para `para-catalogar/`. O original continua na pasta do cliente.

## Nome de modelo: `AREA_TIPO_TESE_ANO_vN`

- Quatro partes separadas por `_`, mais a versão.
- Dentro de cada parte, palavras separadas por hífen.
- Maiúsculas, sem acento, sem espaço.
- Exemplos: `TRAB_INICIAL_HORAS-EXTRAS_2026_v2.md`, `PREV_RECURSO_TEMPO-ESPECIAL_2025_v1.docx`, `CONS_INICIAL_NEGATIVACAO-INDEVIDA_2026_v3.md`, `TRAB_CONTESTACAO_ACUMULO-FUNCAO_2026_v1.md`.

**Siglas de área sugeridas.** A casa define as suas em `04-escritorio/perfil-escritorio.md`; se não houver, proponha e registre lá com o OK.

| Área | Sigla |
|---|---|
| Trabalhista | TRAB |
| Previdenciário | PREV |
| Consumidor | CONS |
| Cível | CIVEL |
| Família | FAM |
| Tributário | TRIB |
| Empresarial | EMPR |
| Criminal | CRIM |

**Tipos mais comuns:** INICIAL, CONTESTACAO, REPLICA, RECURSO-ORDINARIO, APELACAO, AGRAVO, EMBARGOS, MANIFESTACAO, ALEGACOES-FINAIS, NOTIFICACAO, ACORDO, CONTRATO-HONORARIOS, PARECER, PROCURACAO.

**Padrão antigo.** Modelos com nome `tipo-area-descricao` (ex.: `contestacao-trabalhista-horas-extras.md`) continuam valendo. Proponha o nome novo no mapa ou na catalogação, e renomeie só com o OK.

## Outros nomes

| O quê | Padrão | Exemplo |
|---|---|---|
| Julgado conferido | `TRIBUNAL_tema_AAAA-MM-DD` (data da conferência na fonte) | `TST_horas-extras_2026-11-06.md` |
| Julgado ainda não conferido | `TRIBUNAL_tema`, com `[VERIFICAR]` no topo | `TRT9_acumulo-de-funcao.md` |
| Tese | tema em minúsculas, sem acento | `horas-extras-controle-de-jornada.md` |
| Checklist | `checklist-<tarefa>` | `checklist-antes-de-protocolar.md` |
| Arquivo com data | `AAAA-MM-DD-descricao` | `2026-11-06-mapa-do-acervo.md` |

## As regras de nome

1. Nada de "final", "final2", "versão boa". Use `v1`, `v2`, `v3`.
2. Data no formato ano-mês-dia (`2026-03-14`), para os arquivos se ordenarem sozinhos.
3. O que saiu de uso vai para `_aposentados/`. O `_` no começo joga a pasta para o fim da lista.
4. Sem acento e sem espaço. Hífen no lugar do espaço.
5. Um nome, um significado: todos da equipe nomeiam do mesmo jeito.

Versão nova só quando o conteúdo muda de verdade (tese nova, estrutura diferente). Para correção pequena, o histórico do Drive ou do OneDrive já guarda a anterior.

## Aposentar um modelo

1. Mova o arquivo para `02-modelos/_aposentados/`, com o OK.
2. Acrescente uma linha na tabela do `README.md` de `_aposentados/`: arquivo, data, motivo, substituído por.
3. Nada se apaga: entendimento superado também vai para `_aposentados/`.

## Fonte única e extratos

A sede na nuvem é a fonte da verdade. Projeto do Claude e NotebookLM recebem extratos selecionados, nunca a base inteira nem versões paralelas.

Extrato para um Projeto do Claude de uma área:
- `CLAUDE.md`, `04-escritorio/perfil-escritorio.md` e `04-escritorio/padroes-de-redacao.md`
- 2 ou 3 modelos de referência da área
- as teses da área
- o checklist de documentos da área

Fica de fora: todos os modelos de uma vez, arquivo com dado de cliente, material de outras áreas.

Quando a sede mudar, o extrato é atualizado a partir dela.

## Rotina

- **Comece por uma área.** A que mais gera volume. As outras entram depois, pelo mesmo caminho.
- **Sexta-feira, 20 minutos.** Esvaziar `para-catalogar/` (modo 2). Tese nova que a casa sustentou vira ficha com `/nova-tese`. Decisão favorável relevante vira julgado com a data da conferência. Entendimento superado vai para `_aposentados/` com uma linha de motivo.
- **Revisão trimestral.** Reler o padrão da casa, conferir os julgados com mais de seis meses sem conferência, atualizar os extratos do Projeto do Claude.
- **Um responsável.** Nome registrado em `04-escritorio/perfil-escritorio.md`.
