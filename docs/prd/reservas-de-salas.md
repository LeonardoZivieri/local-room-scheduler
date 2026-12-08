---
id: PRD-BOOK
type: prd
title: Reservas de salas
description: "Grade semanal de segunda a sexta em faixas de meia hora onde o colaborador vê quem reservou, reserva uma sala sem conflito de horário e cancela a própria reserva."
prefix: BOOK
audience: colaborador
version: 0.1.0
status: draft
owner: Product
---

# Reservas de salas

## Problema

Para reservar uma sala, a pessoa abre a planilha, procura a aba do mês e a tabela da semana (segunda a sexta, em faixas de meia hora) e escreve o próprio nome nas células do dia e horário. Nada impede que outra pessoa sobrescreva ou apague esse nome, ninguém recebe confirmação e não fica registrado quem mudou o quê. No celular a planilha é difícil de usar.

Evidência: relato do dono do produto em 2026-12-08 sobre o processo atual com a planilha. Não há link: a fonte é o relato do dono do produto.

## Público e escopo

Quem age e decide é o colaborador, no navegador do computador ou do celular. Este PRD cobre a reserva de salas:

- a grade semanal, de segunda a sexta em faixas de meia hora, como na planilha;
- ver quem reservou cada sala e horário;
- reservar uma sala ativa em um horário livre, e o que acontece quando o horário já está ocupado;
- cancelar a própria reserva.

E-mails que este PRD envia, seguindo [E-mails do sistema](e-mails-do-sistema.md): confirmação de reserva e confirmação de cancelamento.

Fica para outros PRDs: quem é a pessoa e o nome mostrado na reserva, em [Conta](conta.md); quais salas existem, em [Salas](salas.md); ver todas as reservas e cancelar as de outras pessoas, em [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md); o que funciona no celular, em [Acessar o sistema](acessar-o-sistema.md).

## Fora de escopo

- Importar as reservas da planilha: o dono do produto decidiu que não é necessário.

## Perguntas em aberto

- Qual é o primeiro e o último horário da grade em cada dia?
- Há limites, como duração máxima de uma reserva ou com quanta antecedência se pode reservar?
- Existem reservas que se repetem toda semana, ou cada reserva é avulsa?
- A pessoa pode alterar uma reserva, ou cancela e reserva de novo?
- Há lembrete antes do horário da reunião?
