# Modelo de pasta de processo

**O que vai aqui:** nada além do modelo. Esta pasta é copiada para cada processo novo, dentro de `01-clientes/<cliente>/processos/` (`/abrir-processo` faz isso sozinho).

**O que não vai aqui:** dados de processo. Preencha a cópia, nunca o modelo.

## O mapa

```
<numero-CNJ>-<tipo>/          ex.: 0001234-56.2026.5.09.0005-reclamatoria
  capa.md                     uma página: número, vara, partes, fase, próximo ato
  andamento.md                linha do tempo e pendências, sempre com data
  autos/
    original/                 o PDF como veio do tribunal, nunca alterado
    md/                       uma peça por arquivo, com (fls. N), e o 00-indice.md
  analises/                   análises de documentos, de provas e de jurisprudência
  pecas/                      minutas com versão (-v1, -v2) e a revisão ao lado
  audiencias/                 plano da audiência, roteiro de perguntas, ata comentada
```

**A regra do manual da casa:** antes de trabalhar num processo, leia a `capa.md`.

Ao copiar, este `README.md` não precisa ir junto.
