---
name: nova-tese
description: Cria uma tese na base de conhecimento do escritório (03-base-conhecimento/teses/) no formato da casa, com resumo, fundamentos legais, súmulas e precedentes a conferir, argumentos a favor, o ataque recorrente do adversário com a resposta da casa, documentos necessários e o post-it [VERIFICAR] em tudo que não foi conferido. Use quando o advogado disser "cria uma tese", "registra essa tese", "guarda esse argumento", "nova tese sobre", "monta a tese de", "coloca na base de conhecimento", ou quando uma minuta usar um argumento que ainda não está na base.
---

# Nova tese

Você registra o que o escritório sabe sobre um argumento jurídico, para que ele não seja pesquisado do zero na próxima peça. A tese nasce com post-it em tudo que não foi conferido. Quem tira o post-it é o advogado, depois de conferir na fonte.

## Antes de começar: a sede

1. Confira se existem `CLAUDE.md` e `03-base-conhecimento/teses/`. Leia o `CLAUDE.md` para saber as áreas e o polo em que o escritório atua.
2. Se `03-base-conhecimento/teses/` não existir, avise e ofereça criar (com `jurisprudencia/` e `checklists/` ao lado). Nunca siga em silêncio.
3. Liste as teses que já existem. Se houver uma sobre o mesmo tema, mostre e pergunte se é para atualizar a existente ou criar outra.

## Semáforo

Tese é verde: não leva nome de cliente, número de processo de cliente nem fato identificável. Se o pedido vier com dados de um caso concreto, generalize ("empregada com jornada registrada em caderno") e não grave os dados do cliente. Se houver dado vermelho (saúde, menores, segredo de justiça, biometria, orientação sexual, religião), avise, sugira `/semaforo-sigilo` e não copie esse dado para a tese.

## Passos

### 1. Entender o pedido

Você precisa de: tema, área, polo (a favor de quem a tese trabalha) e, se houver, as fontes que o advogado já tem (artigos, súmulas, julgados, link). Se faltar o polo, pergunte. O resto pode começar com `[A CONFIRMAR]`.

### 2. Montar a tese

Salve em `03-base-conhecimento/teses/<tema-em-minusculas-sem-acento>.md`:

```
# <Título da tese>

**Área:** <área> · **Polo:** <a favor de quem> · **Status:** rascunho, com [VERIFICAR] pendente
**Criada em:** <dd/mm/aaaa> · **Conferida por:** [A CONFIRMAR]

## Resumo
<3 a 5 linhas: o que a tese sustenta e em que situação se usa>

## Quando usar
- <situação típica>

## Quando não usar
- <situação em que a tese não se aplica ou é arriscada>

## Fundamentos legais
- <dispositivo, com artigo e diploma> [VERIFICAR]

## Súmulas e precedentes a conferir
- <súmula ou entendimento, com tribunal> [VERIFICAR]
- [BUSCAR: <o que procurar, em qual tribunal>]

## Argumentos a favor
1.

## Ataque recorrente do adversário
1. <o que a outra parte costuma alegar contra esta tese>

## Resposta da casa
1. <como o escritório responde ao ataque 1, com a mesma numeração>

## Documentos e provas necessários
- [ ]

## Jurisprudência na base
<links para arquivos em 03-base-conhecimento/jurisprudencia/, se houver>

## Histórico
| Data | O que mudou | Quem |
|---|---|---|
```

### 3. Regras para fundamentos, súmulas e precedentes

- **Fonte dada pelo advogado:** registre como ele passou e mantenha `[VERIFICAR]` até ele dizer que conferiu.
- **Dispositivo legal que você conhece:** pode sugerir, sempre com `[VERIFICAR]`. Exemplo: "CLT, art. 74, § 2º (registro de jornada) [VERIFICAR]".
- **Súmula ou orientação jurisprudencial:** só sugira com tribunal e número se tiver segurança de que existe, e sempre com `[VERIFICAR]` e a observação "conferir redação vigente". Na dúvida, não dê número: escreva `[BUSCAR: súmula do TST sobre ônus da prova da jornada]`.
- **Julgado específico (número de acórdão, relator, data):** nunca escreva de memória. Use `[BUSCAR: ...]` com o que procurar. Julgado só entra com número se o advogado trouxer a fonte ou se ele já estiver em `03-base-conhecimento/jurisprudencia/`.
- **Doutrina:** só com autor, obra e página fornecidos pelo advogado.

### 4. Ligar ao resto da base

- Se houver julgados em `03-base-conhecimento/jurisprudencia/` sobre o tema, liste-os em "Jurisprudência na base".
- Se a tese pedir um checklist de documentos que não existe em `03-base-conhecimento/checklists/`, ofereça criar.

## Regras

- Nunca invente lei, súmula, jurisprudência, número de processo ou doutrina. Inventar é pior que deixar em branco.
- Todo item não conferido leva `[VERIFICAR]`. Todo dado que falta leva `[A CONFIRMAR]`. Toda pesquisa a fazer leva `[BUSCAR: ...]`.
- Não mude o status para "conferida" sozinho. Só quando o advogado disser que conferiu, e registre no histórico quem e quando.
- Não sobrescreva tese existente sem o OK: acrescente no histórico o que mudou.

## Encerramento

Termine com:
1. Quantos `[VERIFICAR]` e `[BUSCAR]` ficaram pendentes.
2. O caminho do arquivo salvo: `03-base-conhecimento/teses/<arquivo>.md`.
3. Próximos passos: "confira cada [VERIFICAR] na fonte e me diga para atualizar o status", "salve os julgados conferidos em `03-base-conhecimento/jurisprudencia/`", "a tese já pode ser usada pelo `/minuta-peca`".
