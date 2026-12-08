---
id: PRD-ROOM
type: prd
title: Salas
description: "Cadastro simples das salas de reunião pelo administrador: criar, editar e desativar salas."
prefix: ROOM
audience: administrador
version: 0.1.0
status: draft
owner: Product
---

# Salas

## Problema

Na planilha não há um lugar que diga quais salas existem: quando uma sala deixa de existir, as reservas dela continuam lá até alguém apagar à mão, e uma sala nova depende de alguém ajustar as tabelas.

Evidência: relato do dono do produto em 2026-12-08 sobre o processo atual com a planilha. Não há link: a fonte é o relato do dono do produto. O dono pediu explicitamente que o cadastro de salas seja simples.

## Público e escopo

Quem age e decide é o administrador, no navegador do computador. Este PRD cobre o cadastro de salas: criar uma sala, editar seus dados e desativá-la quando deixa de existir ou não pode mais ser usada.

Efeitos em outros PRDs:

- o colaborador só vê e reserva salas ativas, conforme [Reservas de salas](reservas-de-salas.md);
- o que acontece com as reservas de uma sala desativada fica em [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md).

## Perguntas em aberto

- Além do nome, a sala tem algum outro dado (capacidade, andar, equipamentos), ou só o nome basta?
- Uma sala desativada pode ser reativada? Uma sala pode ser excluída de vez?
