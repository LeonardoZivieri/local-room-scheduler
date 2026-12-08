---
id: PRD-ACC
type: prd
title: Conta
description: "Quem pode ter conta (só e-mails da empresa), o nome mostrado nas reservas, os papéis colaborador e administrador, a sessão, a saída e a desativação de quem deixa a empresa."
prefix: ACC
audience: colaborador
version: 0.1.0
status: draft
owner: Product
---

# Conta

## Problema

Hoje qualquer pessoa que abre a planilha de reservas pode escrever qualquer nome em qualquer célula. Dá para reservar em nome de outra pessoa, apagar ou sobrescrever o nome de alguém, e não fica registrado quem fez o quê. Quem saiu da empresa continua com o nome nas reservas até alguém apagar à mão.

Evidência: relato do dono do produto em 2026-12-08 sobre o processo atual (uma aba por mês, uma tabela por semana de segunda a sexta em faixas de meia hora, e quem quer reservar escreve o próprio nome nas células do dia e horário). Não há link: a fonte é o relato do dono do produto.

## Público e escopo

Quem age e decide é o colaborador da empresa, que precisa de uma conta para que suas reservas fiquem no seu nome e só ele possa mexer nelas. O administrador é um colaborador com permissões a mais.

Este PRD cobre a conta em si:

- quem pode ter conta: só pessoas com e-mail do domínio da empresa;
- o nome que aparece nas reservas;
- os papéis colaborador e administrador;
- a sessão: permanecer conectado e sair;
- a desativação de quem deixa a empresa e o que a pessoa desativada deixa de poder fazer.

Não define como se entra: cada forma de entrar é um PRD variante, hoje [Entrar com e-mail da empresa](entrar-com-e-mail-da-empresa.md). O que acontece com as reservas de uma pessoa desativada fica em [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md). Como se chega ao sistema (rede, computador, celular) fica em [Acessar o sistema](acessar-o-sistema.md).

## Perguntas em aberto

- O nome mostrado nas reservas vem do e-mail, é digitado pela pessoa ou definido pelo administrador? A pessoa pode mudá-lo depois?
- Quem é o primeiro administrador e como outra pessoa passa a ser administrador?
- Por quanto tempo a pessoa continua conectada sem precisar entrar de novo, no computador e no celular?
- Quem desativa a pessoa que saiu da empresa e como fica sabendo da saída? Uma conta desativada pode ser reativada?
