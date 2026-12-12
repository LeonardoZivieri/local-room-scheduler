---
id: PRD-BKADM
type: prd
title: Gestão de reservas pelo administrador
description: "Como o administrador vê e filtra todas as reservas, inclusive por pessoa, encontra as reservas de salas ou pessoas desativadas e as que ficaram fora do calendário, e as cancela."
prefix: BKADM
audience: administrador
version: 0.1.3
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
- listar as reservas inconsistentes: de uma sala desativada, de uma pessoa desativada ou fora do calendário (feriado ou horário de funcionamento, conforme [Calendário de funcionamento](calendario-de-funcionamento.md));
- cancelar essas reservas.

É separado de [Reservas de salas](reservas-de-salas.md) porque o público é outro. Desativar uma sala fica em [Salas](salas.md); desativar uma pessoa fica em [Pessoas](pessoas.md), e o que muda para ela em [Conta](conta.md). Os e-mails enviados seguem [E-mails do sistema](e-mails-do-sistema.md).

Efeito no colaborador: uma reserva sua pode ser cancelada pelo administrador.

Já decidido em outros PRDs:

- desativar uma sala não cancela as reservas dela nem avisa quem reservou: elas ficam na grade com aviso até o administrador decidir aqui ([Salas](salas.md), REQ-ROOM-009);
- para excluir uma sala, o administrador antes cancela aqui as reservas futuras dela (REQ-ROOM-012); as reservas de uma sala excluída continuam guardadas com o nome dela (REQ-ROOM-013);
- reservas fora do calendário não são canceladas automaticamente (REQ-CAL-010);
- desativar uma pessoa não cancela as reservas dela: elas ficam na grade com o nome dela, sem aviso, até o administrador decidir aqui (REQ-ACC-017);
- uma pessoa desativada não recebe nenhum e-mail do sistema, inclusive sobre as reservas dela (REQ-ACC-016);
- para excluir uma pessoa, o administrador antes cancela aqui as reservas futuras dela (REQ-ACC-015); as reservas de uma pessoa excluída continuam com o nome que ela tinha (REQ-ACC-019).
- [Pessoas](pessoas.md) mostra quantas reservas por acontecer cada pessoa tem e abre esta tela já filtrada pela pessoa, pela opção "Ver reservas", inclusive para pessoas desativadas (REQ-PPL-005); o filtro precisa aceitar a pessoa que vem de lá.

## Perguntas em aberto

- O administrador pode cancelar qualquer reserva, ou só as inconsistentes?
- O colaborador recebe e-mail quando o administrador cancela uma reserva sua?
- O que acontece com as reservas passadas de uma sala ou pessoa desativada ou de uma sala ou pessoa excluída: o administrador as vê como histórico?
