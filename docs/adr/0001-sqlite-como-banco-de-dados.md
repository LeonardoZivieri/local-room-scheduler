---
id: ADR-0001
type: adr
title: SQLite como banco de dados
description: Por que os dados ficam em um arquivo SQLite e não em um servidor PostgreSQL.
status: accepted
scope: global
date: 2026-12-08
---

# ADR-0001 · SQLite como banco de dados

## Contexto

O sistema substitui uma planilha usada por uma única empresa para reservar salas. O volume é pequeno (algumas salas, dezenas de pessoas, reservas de meia em meia hora em dias úteis), roda em um único servidor da rede interna e é mantido por uma pessoa. Fazer e restaurar backup precisa ser simples.

## Premissas

- Uma única instância da aplicação acessa o banco.
- O uso fica na escala de uma empresa: poucas escritas por segundo no pico.
- O servidor tem disco local persistente para o volume Docker.

Se alguma deixar de valer (por exemplo, várias instâncias atrás de um balanceador), esta decisão deve ser revista.

## Requisitos relacionados

Nenhum ainda: os PRDs estão sendo escritos.

## Critérios

Os cuidados da seção Persistência da [Plataforma](../system/plataforma.md): duas reservas ao mesmo tempo, escrita bloqueada, backup inconsistente, perda do volume, migração quebrada. Além deles: esforço de operação para uma pessoa só.

## Opções

| Critério | SQLite em arquivo | PostgreSQL em contêiner |
|---|---|---|
| Duas reservas ao mesmo tempo | Escritas serializadas; restrição no banco e transação resolvem | Restrições de exclusão e transações; resolve |
| Escrita bloqueada | Um escritor por vez; com WAL e `busy_timeout` é suficiente para o volume esperado | Muitos escritores concorrentes |
| Backup inconsistente | Um comando (`VACUUM INTO`) gera um arquivo único e consistente | `pg_dump`; também simples, mas exige o servidor rodando |
| Perda do volume | Um arquivo para guardar e copiar | Diretório de dados do Postgres ou dumps |
| Esforço de operação | Nenhum processo extra; vem junto com a aplicação | Mais um contêiner para atualizar, monitorar e configurar senha |
| Crescer para várias instâncias | Não serve | Serve |

## Decisão

SQLite em um arquivo no volume do contêiner, em modo WAL. O porte do uso não precisa de um servidor de banco, e backup e restauração se resumem a um arquivo, que foi o motivo principal da escolha.

## Consequências

- A aplicação roda em uma única instância; escalar horizontalmente exige trocar de banco.
- Backup precisa ser feito por `VACUUM INTO` ou pela API de backup, nunca copiando o arquivo em uso.
- Regras de conflito de horário ficam em restrições e transações do SQLite, que tem menos recursos que o Postgres (sem restrição de exclusão por intervalo): a verificação de sobreposição é feita dentro da transação de escrita.
- Revisar se surgirem várias instâncias, acesso de fora da rede com muito mais usuários, ou relatórios pesados.

## Conformidade

Apenas exceções, no campo `conformance` do frontmatter. Um serviço que não está listado está em conformidade.
