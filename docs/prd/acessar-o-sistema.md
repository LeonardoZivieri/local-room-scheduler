---
id: PRD-ACCESS
type: prd
title: Acessar o sistema
description: "Como o colaborador chega ao sistema pela rede da empresa ou pela VPN, no navegador do computador e do celular, sem instalar aplicativo."
prefix: ACCESS
audience: colaborador
version: 0.1.0
status: draft
owner: Product
---

# Acessar o sistema

## Problema

A planilha de reservas é difícil de usar no celular: para saber quem reservou uma sala, a pessoa precisa achar a aba do mês e a tabela da semana numa tela pequena.

Evidência: relato do dono do produto em 2026-12-08 sobre o processo atual com a planilha. Não há link: a fonte é o relato do dono do produto.

## Público e escopo

Quem age é o colaborador. Este PRD cobre como se chega ao sistema:

- de dentro da rede da empresa ou pela VPN;
- pelo navegador do computador e do celular, sem instalar aplicativo;
- no celular, pelo menos ver as reservas tem de funcionar.

O que se faz depois de chegar fica nos PRDs de cada capacidade, como [Reservas de salas](reservas-de-salas.md) e [Conta](conta.md).

## Fora de escopo

- Acesso fora da rede da empresa sem VPN.
- Aplicativo para instalar no celular ou no computador.

## Perguntas em aberto

- No celular, o colaborador também reserva e cancela, ou só vê as reservas?
- Quais navegadores e aparelhos precisam funcionar?
