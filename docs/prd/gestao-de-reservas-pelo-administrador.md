---
id: PRD-BKADM
type: prd
title: Gestão de reservas pelo administrador
description: "Como o administrador vê e filtra todas as reservas, inclusive por pessoa, encontra as reservas de salas ou pessoas desativadas e as cancela."
prefix: BKADM
audience: administrador
version: 0.1.0
status: draft
owner: Product
---

# Gestão de reservas pelo administrador

## Problema

Na planilha ninguém tem uma visão de todas as reservas nem das reservas de uma pessoa: é preciso percorrer aba por aba. Reservas de salas que deixaram de existir e de pessoas que saíram da empresa continuam ocupando horários até alguém perceber e apagar à mão.

Evidência: relato do dono do produto em 2026-12-08 sobre o processo atual com a planilha. Não há link: a fonte é o relato do dono do produto.

## Público e escopo

Quem age e decide é o administrador, no navegador do computador. Este PRD cobre a gestão das reservas de todos:

- ver e filtrar todas as reservas, inclusive por pessoa;
- listar as reservas inconsistentes: de uma sala desativada ou de uma pessoa desativada;
- cancelar essas reservas.

É separado de [Reservas de salas](reservas-de-salas.md) porque o público é outro. Desativar uma sala fica em [Salas](salas.md); desativar uma pessoa fica em [Conta](conta.md). Os e-mails enviados seguem [E-mails do sistema](e-mails-do-sistema.md).

Efeito no colaborador: uma reserva sua pode ser cancelada pelo administrador.

## Perguntas em aberto

- O administrador pode cancelar qualquer reserva, ou só as inconsistentes?
- Ao desativar uma sala ou pessoa, as reservas futuras são canceladas na hora, ou ficam na lista de inconsistentes até o administrador decidir?
- O colaborador recebe e-mail quando o administrador cancela uma reserva sua?
- O que acontece com as reservas passadas de uma sala ou pessoa desativada: ficam como histórico?
