# Plugin do curso Advogando com o Claude Code · como instalar

Esta pasta é um marketplace: um catálogo que o Claude Code sabe ler. Dentro dele está o plugin `advogando-claude-code`, com as 13 habilidades do curso. Você instala uma vez e as habilidades ficam disponíveis em qualquer sede que você abrir.

Pense assim: o marketplace é a estante, o plugin é a pasta de procedimentos padrão que você pega da estante e coloca no escritório.

## Antes de começar

- Claude Code instalado e funcionando (Módulo 0).
- O kit do escritório-modelo copiado para o seu computador. As habilidades trabalham sobre a estrutura de pastas do kit.

## Escolha como instalar

São dois caminhos, e você escolhe um. As habilidades são as mesmas.

| | Caminho 1: GitHub | Caminho 2: zip |
|---|---|---|
| De onde vem | Repositório do curso no GitHub | Arquivo baixado da área de alunos |
| Atualização | Automática, depois que você liga uma vez | Manual: você baixa a nova versão |
| Indicado para | Quem quer receber as atualizações sem pensar nisso | Quem prefere instalar pelo app, sem digitar comando, ou não consegue acessar o GitHub na rede do escritório |

**Quer atualização automática? Use o caminho 1, GitHub.**

Abra o Claude Code (no app desktop, aba Code; no terminal, digite `claude`) e siga um dos caminhos.

## Caminho 1: GitHub

**1. Pelo app do Claude, sem comando (recomendado)**

1. No app do Claude, no modo de conversa (o balão, no alto à esquerda), clique em **Plugins**, na barra da esquerda.
2. Clique em **Adicionar** e depois em **Adicionar marketplace**.
3. Escolha **Adicionar de um repositório**.
4. No campo URL, cole `https://github.com/raphaelRPC/advogando-claude-code` e clique em **Sincronizar**.
5. No plugin **Advogando claude code**, clique em **Adicionar a este computador**.

O repositório é público: não precisa de conta no GitHub. A mesma tela abre pelo navegador, em claude.ai/plugins.

**Ou pelo comando, no Claude Code**

Na caixa de pedidos do Claude Code, digite:
```
/plugin install advogando-claude-code --marketplace raphaelRPC/advogando-claude-code
```
Se a sua versão do Claude Code não aceitar o comando acima, use os dois comandos separados:
```
/plugin marketplace add raphaelRPC/advogando-claude-code
/plugin install advogando-claude-code@advogando-claude-code
```

**2. Ligar a atualização automática, uma vez só (pelo comando)**

Em marketplace de terceiros, ela vem desligada, e este é um deles.

1. Digite `/plugin` e vá até a aba **Marketplaces**.
2. Selecione `advogando-claude-code`.
3. Selecione **Enable auto-update**.

**3. Recarregar**

Digite `/reload-plugins`. Se não funcionar, feche e abra o Claude Code.

## Caminho 2: zip

**1. Baixar o zip, sem descompactar**

Baixe `advogando-claude-code-plugin-[versão].zip` na área de alunos (Módulo 0, aula "Instalando o plugin do curso e o kit"). Deixe o arquivo como veio: o app lê o zip fechado.

**2. Fazer o upload no app do Claude**

No app do Claude, clique em **Plugins**, na barra da esquerda. Depois clique em **Adicionar**, no canto de cima, e em **Fazer upload de plugin**. Selecione o zip e clique em **Fazer upload**. O app avisa para só subir plugins em que você confia: este é o do curso.

**3. Recarregar**

Abra uma sessão nova no Claude Code (aba Code). Se a habilidade não aparecer, feche e abra o app.

## Como saber que deu certo

Abra o Claude Code na pasta do kit e digite `/ficha-cliente`. O menu deve mostrar `ficha-cliente`. Depois peça:

```
/ficha-cliente leia 00-demo-docs/email-cliente-ficticio.md
```

Se ele criar `01-clientes/2026-001-empresa-alfa/` com a ficha preenchida, o plugin está funcionando.

## Atualizar

As atualizações valem durante o seu prazo de acesso.

**Caminho 1, GitHub.** Com a atualização automática ligada, ao abrir uma sessão, o Claude Code confere o marketplace e atualiza a cópia do plugin. A sessão aberta continua com a versão que já carregou: quando aparecer o aviso `Plugin updated`, digite `/reload-plugins`.

Para atualizar na hora, abra `/plugin`, aba **Installed**, selecione o plugin e use **Update now**. Ou, no terminal:
```
claude plugin update advogando-claude-code@advogando-claude-code
```
O comando `claude plugin marketplace update` só renova a lista do marketplace e deixa o plugin instalado na versão em que está.

**Caminho 2, zip.** A atualização é baixar o zip da versão nova na área de alunos e fazer o upload de novo, como na instalação. As suas pastas e arquivos da sede não mudam.

**Verifique a versão.** No terminal, fora do Claude Code:
```
claude plugin list
```
A lista mostra `Version`, `Scope` e `Status`. A versão mais recente está no `CHANGELOG.md` do plugin, em github.com/raphaelRPC/advogando-claude-code.

**Mudar de caminho.** Quem começou pelo zip e quer atualização automática remove o marketplace atual com `/plugin marketplace remove advogando-claude-code` e repete o caminho 1.

## Desinstalar

```
/plugin uninstall advogando-claude-code@advogando-claude-code
```
Desinstalar remove as habilidades. Seus arquivos na sede (clientes, prazos, modelos) continuam onde estão.

## Se travar

| O que aparece | O que fazer |
|---|---|
| "Plugin failed validation" no upload (zip) | Suba o zip `advogando-claude-code-plugin-[versão].zip` como veio da área de alunos, sem descompactar. O zip do kit (`kit-escritorio-modelo.zip`) não é plugin: ele é descompactado em Documentos |
| Erro ao adicionar o marketplace (GitHub) | Confira o endereço `raphaelRPC/advogando-claude-code`, sem espaço no fim. Se a rede do escritório bloquear o GitHub, use o zip |
| A versão não muda (zip) | Confira se subiu o zip novo. Depois, feche e abra o app |
| O plugin instalou, mas `/ficha-cliente` não aparece | Feche e abra o Claude Code. Confira em `/plugin` se ele está ativado |
| A habilidade diz que falta uma pasta | O Claude Code não foi aberto na sede. Abra na pasta do kit, ou aceite a oferta de criar a pasta |

## O que tem aqui

```
.claude-plugin/marketplace.json       a estante
advogando-claude-code/                o plugin
  .claude-plugin/plugin.json
  README.md                           o que cada habilidade faz
  CHANGELOG.md
  skills/                             as 13 habilidades
```

Curso independente, criado por Raphael Cardoso. Claude e Claude Code são marcas da Anthropic. Este curso não é oficial nem tem patrocínio ou vínculo com a Anthropic.
