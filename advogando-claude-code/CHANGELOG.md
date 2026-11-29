# Changelog · advogando-claude-code

## [1.2.0] · 29/11/2026

### Novo
- `organizar`: a porta de entrada da sede. O advogado arrasta o arquivo (autos, publicação, e-mail, transcrição, documento, contrato) e a habilidade descobre o que é e de quem é, cria as pastas que faltam a partir dos modelos que vêm com ela (`assets/modelos/`), guarda tudo com o nome no padrão e escreve capa, andamento, ficha e folha da consulta. Um OK só para o plano inteiro. O advogado não preenche arquivo.
- `ficha-cliente`: reconhece o modelo de cliente novo (com `processos/` e `consultas/`) e instala o modelo do plugin se a sede não tiver.

Triagem ligada à pasta do processo (Módulo 4).

- `triagem-publicacao`: quando a pasta do cliente tem `processos/<numero>-*/`, a triagem também acrescenta a linha no `andamento.md` do processo e, se o próximo ato mudar, propõe atualizar a `capa.md` com o OK do advogado.

## [1.1.0] · 07/11/2026

Base de conhecimento dentro da sede.

- Habilidade nova: `base-conhecimento`, com cinco modos: mapear o acervo (sem mover nada), catalogar `00-caixa-de-entrada/para-catalogar/`, montar a identidade do escritório (`04-escritorio/perfil-escritorio.md` e `04-escritorio/enderecamento.md`), transformar uma peça em modelo com campos entre colchetes e testar a base. Propõe antes e só move, renomeia ou grava com o OK do advogado. Traz `references/camadas-e-nomes.md` e os modelos de perfil, endereçamento e modelo de peça em `assets/`.
- O plugin passa a ter 13 habilidades.
- `extrair-padrao-redacao`: aceita modelos com nome no padrão `AREA_TIPO_TESE_ANO_vN` e no padrão antigo, e deixa de fora `02-modelos/_aposentados/` e `02-modelos/timbrado/`.
- A sede esperada ganha `00-caixa-de-entrada/` (`para-catalogar/`, `duvidas/`), `02-modelos/timbrado/`, `02-modelos/_aposentados/`, `04-escritorio/perfil-escritorio.md` e `04-escritorio/enderecamento.md`. O kit do escritório-modelo já traz essas pastas.
- README com a coluna de módulo atualizada para a grade de nove módulos (0 a 8).

## [1.0.0] · 02/10/2026

Primeira versão, para a abertura do curso Advogando com o Claude Code.

- 12 habilidades: `semaforo-sigilo`, `extrair-padrao-redacao`, `nova-tese`, `ficha-cliente`, `analise-documentos`, `minuta-peca`, `revisor-senior`, `triagem-publicacao`, `painel-prazos`, `primeiro-contato`, `proposta-honorarios`, `auditoria-portas`.
- Todas assumem a sede padrão do kit do escritório-modelo e oferecem criar o que faltar.
- `triagem-publicacao`: script de contagem em dias úteis (`scripts/prazo.py`), com feriados nacionais de 2026 e 2027, feriados do foro lidos de `04-escritorio/prazos.md` e suspensão de 20/12 a 20/01; consulta opcional ao DJEN pela OAB (`scripts/djen.py`).
- `painel-prazos`: página HTML autocontida, com tema claro e escuro, gerada por `scripts/gerar_painel.py` a partir de `assets/painel-template.html`.
