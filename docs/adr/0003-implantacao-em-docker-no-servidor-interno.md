---
id: ADR-0003
type: adr
title: Implantação em Docker no servidor interno
description: Por que o sistema roda como um contêiner Docker em um servidor da rede da empresa e não em uma nuvem gerenciada.
status: accepted
scope: global
date: 2026-12-08
---

# ADR-0003 · Implantação em Docker no servidor interno

## Contexto

O sistema é usado só pelas pessoas da empresa, que hoje reservam salas em uma planilha. É preciso decidir onde a aplicação roda.

## Premissas

- Quem usa o sistema está na rede da empresa (ou na VPN).
- Existe um servidor interno onde é possível rodar Docker e guardar um volume.

## Requisitos relacionados

Nenhum ainda: os PRDs estão sendo escritos.

## Critérios

- Os cuidados de Implantação e backup e de Autenticação da [Plataforma](../system/plataforma.md): servidor único, segredos fora da imagem, rede interna sem TLS.
- Arquivo SQLite em disco persistente ([ADR-0001](0001-sqlite-como-banco-de-dados.md)).
- Dados da empresa dentro da empresa; custo.

## Opções

| Critério | Docker em servidor interno | Nuvem gerenciada (Render, Fly.io, Vercel + banco gerenciado) |
|---|---|---|
| Disco persistente para SQLite | O volume do servidor | Depende do provedor; plataformas serverless não têm |
| Acesso | Só rede interna ou VPN | De qualquer lugar; exige proteger a entrada na internet |
| Dados | Ficam na empresa | Em terceiros |
| Custo | Servidor já existente | Mensalidade |
| Disponibilidade | Depende do servidor da empresa | Gerenciada pelo provedor |
| Operação | Atualizar o contêiner, backup, certificado interno | Menos operação |

## Decisão

Uma imagem Docker executada em um servidor da rede da empresa, com o arquivo SQLite em um volume. Mantém os dados na empresa, combina com o SQLite e não expõe o sistema à internet.

## Consequências

- Sem acesso de fora da rede, a menos que a pessoa use a VPN.
- Disponibilidade e backup são responsabilidade de quem mantém o servidor (ver Implantação e backup na Plataforma).
- É preciso um proxy reverso com certificado interno para ter HTTPS.
- A imagem também roda em uma nuvem com disco persistente, caso a decisão mude.

## Conformidade

Apenas exceções, no campo `conformance` do frontmatter. Um serviço que não está listado está em conformidade.
