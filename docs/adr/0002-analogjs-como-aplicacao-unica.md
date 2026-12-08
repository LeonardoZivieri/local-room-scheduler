---
id: ADR-0002
type: adr
title: AnalogJS como aplicação única
description: Por que páginas e API ficam em um único projeto AnalogJS e não em um frontend e um backend separados.
status: accepted
scope: global
date: 2026-12-08
---

# ADR-0002 · AnalogJS como aplicação única

## Contexto

O sistema precisa de telas (grade semanal de reservas, cadastro de salas, entrada) e de uma API que grave no banco. Uma pessoa vai construir e manter tudo, e a implantação é um único servidor interno.

## Premissas

- A mesma pessoa mantém telas e API.
- Não há outro consumidor da API além das próprias telas.

## Requisitos relacionados

Nenhum ainda: os PRDs estão sendo escritos.

## Critérios

- Esforço de manutenção para uma pessoa (uma linguagem, um build, um deploy).
- Implantação em um único contêiner ([ADR-0003](0003-implantacao-em-docker-no-servidor-interno.md)).
- Os cuidados de Erros e Autenticação da [Plataforma](../system/plataforma.md): formato de erro único e cookie de sessão no mesmo domínio das páginas.
- Preferência e experiência de quem vai construir.

## Opções

| Critério | AnalogJS (Angular + rotas de servidor Nitro) | Angular SPA + API separada (por exemplo NestJS) | Next.js |
|---|---|---|---|
| Manutenção | Um projeto, TypeScript, um build | Dois projetos, dois builds, tipos compartilhados à mão | Um projeto, TypeScript |
| Um contêiner | Sim | Dois processos ou um proxy para juntar | Sim |
| Cookie e erros | Mesmo domínio, mesmo código de erro | Exige CORS ou proxy | Mesmo domínio |
| Preferência de quem constrói | Escolhido | Angular conhecido, mais peças | Ecossistema React |
| Maturidade | Mais novo, comunidade menor | Maduro | Maduro |

## Decisão

Um único projeto AnalogJS: páginas em Angular e API em rotas de servidor, servidos pelo mesmo processo Node. Mantém tudo em uma linguagem, um build e um contêiner, com a tecnologia preferida por quem constrói.

## Consequências

- Telas e API sobem e caem juntas; aceitável para o porte do sistema.
- AnalogJS é mais novo que as alternativas: atualizações de versão podem exigir ajustes, e há menos exemplos prontos.
- Se outra aplicação precisar consumir a API, documentar o contrato em `contracts/` antes.

## Conformidade

Apenas exceções, no campo `conformance` do frontmatter. Um serviço que não está listado está em conformidade.
