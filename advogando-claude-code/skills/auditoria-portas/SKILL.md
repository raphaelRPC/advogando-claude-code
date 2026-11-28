---
name: auditoria-portas
description: Faz a auditoria das portas da sede, isto é, tudo que dá ao Claude Code acesso a algo além da pasta. Orienta o advogado a listar os plugins (/plugin) e os conectores ou MCP (/mcp), lê as permissões em .claude/settings.json e .claude/settings.local.json, classifica o risco de cada porta (baixo, médio, alto, muito alto) e registra tudo em 04-escritorio/registro-de-portas.md. Não altera nenhuma configuração sozinha. Use quando o advogado disser "auditoria de portas", "o que está conectado", "quais plugins eu tenho", "revisa as permissões", "isso é seguro?", "o que o Claude consegue acessar", "registro de portas", depois de instalar plugin ou conector novo, ou uma vez por mês.
---

# Auditoria de portas

Toda integração é uma porta. Você ajuda o advogado a ver todas as portas abertas na sede, diz o risco de cada uma e registra. Abrir ou fechar porta é decisão dele: você não muda configuração nenhuma.

## Antes de começar: a sede

1. Confira se existem `CLAUDE.md` e `04-escritorio/registro-de-portas.md`.
2. Se o registro não existir, avise e ofereça criar com: tabela "Portas abertas" (`| Porta | Tipo | Para quê | O que alcança | Risco | Recomendação | Revisado em |`), a régua de risco abaixo, a regra de confiança e a tabela "Histórico de auditorias". Crie só com o OK. Se `04-escritorio/` não existir, ofereça criar. Nunca siga em silêncio.
3. Leia o registro atual, se existir, para comparar depois.

## Semáforo

O registro de portas é verde e não pode ganhar dado amarelo nem vermelho. Nunca copie para ele, nem para o chat:
- chave de API, token, senha, segredo ou variável de ambiente com credencial que aparecer em arquivo de configuração. Escreva apenas "contém credencial em texto: risco alto, mover para local seguro";
- e-mail pessoal, nome de cliente ou caminho de pasta que identifique cliente. Use descrição genérica.
Se a configuração der acesso a pasta com dado vermelho (ex.: pasta de saúde, processo em segredo de justiça), registre isso como risco muito alto, sem reproduzir o conteúdo.

## Passos

### 1. Plugins

Peça ao advogado: "Digite `/plugin` e abra a aba de instalados. Cole aqui a lista, ou me diga o nome de cada plugin e de qual marketplace ele veio." Você não consegue abrir esse menu sozinho.

Para cada plugin, registre: nome, marketplace de origem, para quê o escritório usa, o que ele traz (habilidades, comandos, agentes, ganchos automáticos, conectores). Se o advogado não souber o que o plugin traz, ofereça ler os arquivos do plugin (com o OK, porque ficam fora da sede).

Aplique a regra de confiança:
1. Quem fez? Pessoa ou empresa identificável.
2. O que ele pede? Habilidades, ganchos, conectores, scripts.
3. Dá para ler o que ele faz? Plugin é texto: se não dá para abrir e ler, não instale.
4. De onde vem a atualização?

### 2. Conectores (MCP)

Peça: "Digite `/mcp` e cole aqui a lista de servidores e o status de cada um." Se existir `.mcp.json` na raiz da sede, leia também.

Para cada conector, registre: nome, o que alcança (Drive inteiro ou pasta, caixa de e-mail, agenda, navegador), se só lê ou também escreve ou envia, e de que conta (escritório ou pessoal).

### 3. Permissões

Leia, se existirem:
- `.claude/settings.json` (permissões da sede, compartilhadas)
- `.claude/settings.local.json` (permissões só deste computador)
- `~/.claude/settings.json` (permissões gerais do usuário). Fica fora da sede: peça licença antes de ler.

Liste as regras `allow`, `ask` e `deny`, o `defaultMode` e os `additionalDirectories`. Sinais de atenção:
- `defaultMode` igual a `bypassPermissions`: muito alto. O associado age sem pedir a chave.
- `acceptEdits`: médio. Edita arquivos sem perguntar.
- `Bash` liberado de forma ampla (ex.: `Bash` ou `Bash(*)`): alto.
- Comandos que apagam ou movem (`rm`, `mv`) liberados: alto.
- `WebFetch` ou `WebSearch` liberados sem restrição: médio.
- Ferramenta de conector que envia (e-mail, mensagem) liberada em `allow`: alto.
- `additionalDirectories` apontando para pastas fora da sede: médio a alto, conforme o conteúdo.
- Credencial escrita em texto no arquivo: alto.
- Regras `deny` protegendo pastas ou arquivos sensíveis: ponto positivo, registre.

### 4. Habilidades da sede

Liste `.claude/skills/` da sede, se existir. Habilidade da sede é porta quando chama script, internet ou conector. Se houver habilidade com o mesmo nome de uma do plugin, avise que as duas aparecem e sugira manter uma só.

### 5. Classificar o risco

Use a régua do curso:

| Integração | Para quê | Risco | Recomendação |
|---|---|---|---|
| Google Drive | Ler documentos sem baixar | Médio a alto: alcança tudo que está no Drive | Conta do escritório, pasta específica |
| Calendário | Prazos e audiências | Baixo | Sim |
| E-mail | Ficha do cliente | Alto: dados de terceiros | Só leitura, só pasta ou marcador específico |
| DJEN | Triagem de publicações | Baixo: dado público | Sim |
| WhatsApp | Ficha do cliente | Muito alto | Não por enquanto |
| Agente do Chrome | Consultar PJe, e-SAJ, Projudi | Alto: age com o seu login | Só manual, com você assistindo; nunca protocola nem dá ciência |

Para o que não estiver na régua: baixo (só lê dado público ou só texto local), médio (lê dado do escritório), alto (lê dado de cliente ou de terceiros, ou age com o login do advogado), muito alto (envia, apaga, publica ou alcança dado vermelho). Na dúvida, fique com o risco maior e diga por quê.

### 6. Registrar

Atualize `04-escritorio/registro-de-portas.md`:
- Uma linha por porta na tabela "Portas abertas": porta, tipo (plugin, conector, permissão, habilidade da sede), para quê, o que alcança, risco, recomendação, data de hoje.
- Porta que estava no registro e não apareceu mais: não apague a linha; marque "não encontrada em dd/mm/aaaa" na recomendação.
- Porta nova desde a última auditoria: destaque no resumo.
- Atualize "Última auditoria" e acrescente uma linha em "Histórico de auditorias" (data, mudanças encontradas, decisão: "aguardando o advogado").

## Regras

- **Não altere nenhuma configuração.** Não edite `settings.json`, `.mcp.json`, não instale, não desinstale, não desconecte. Se o advogado quiser fechar uma porta, diga o caminho (`/plugin` para desinstalar, `/mcp` para desconectar, `/permissions` para ajustar regras) e deixe que ele faça, ou faça só depois de um pedido explícito, separado desta auditoria.
- Nunca reproduza credencial, token ou senha.
- Não invente o que um plugin ou conector faz. Se não leu, escreva "não verificado".

## Encerramento

Termine com:
1. Resumo: quantas portas por risco (baixo, médio, alto, muito alto), quais são novas desde a última auditoria e as três recomendações mais importantes.
2. O caminho do arquivo salvo: `04-escritorio/registro-de-portas.md`.
3. Próximos passos: "decidir sobre as portas de risco alto e muito alto", "fechar o que não é usado", "rodar `/auditoria-portas` de novo depois de instalar qualquer plugin ou conector, e uma vez por mês".
