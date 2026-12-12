---
id: PRD-LOGIN
type: prd
title: Entrar com e-mail da empresa
description: "Como o colaborador faz o primeiro acesso, entra e recupera o acesso usando o e-mail da empresa, e os erros que pode encontrar."
prefix: LOGIN
audience: colaborador
version: 0.1.1
status: draft
owner: Product
---

# Entrar com e-mail da empresa

## Problema

A planilha de reservas não sabe quem está escrevendo: qualquer um abre, escreve qualquer nome e apaga o de outra pessoa. Para que cada reserva tenha dono, o colaborador precisa se identificar, e isso tem de ser simples o bastante para não atrapalhar quem só quer reservar uma sala.

Evidência: relato do dono do produto em 2026-12-08 sobre o processo atual com a planilha; ele pediu que as pessoas entrem com o e-mail da empresa. Não há link: a fonte é o relato do dono do produto.

## Público e escopo

Base: [Conta](conta.md).

Quem age é o colaborador, no navegador do computador ou do celular. Este PRD cobre só o que é próprio de entrar com o e-mail da empresa: o primeiro acesso, entrar e recuperar o acesso. Quem pode ter conta, papéis, sessão, saída e desativação ficam na [Conta](conta.md).

Já decidido na [Conta](conta.md), que este PRD cita em vez de repetir:

- a conta nasce no primeiro acesso, sem cadastro prévio, só depois que a pessoa comprova que recebe e-mails no endereço (REQ-ACC-002); o mecanismo escolhido aqui precisa fazer essa comprovação;
- antes da comprovação, a entrada não revela se o e-mail tem conta ou foi desativado (REQ-ACC-022); por isso os e-mails da entrada também vão para contas desativadas, a única exceção de REQ-ACC-016;
- os erros de e-mail de fora da empresa e de conta desativada, com as mensagens, são ERR-ACC-001 e ERR-ACC-002; este PRD os mostra nas suas etapas;
- depois de entrar, a pessoa volta à página que tentou abrir (REQ-ACC-011); no primeiro acesso, antes passa pela boas-vindas (REQ-ACC-005);
- a sessão dura 30 dias desde o último uso (REQ-ACC-012), então entrar de novo é raro.

E-mails que este PRD envia, seguindo [E-mails do sistema](e-mails-do-sistema.md): os que o mecanismo escolhido exigir (por exemplo, o link para entrar ou o e-mail para recuperar o acesso). A lista final sai junto com a escolha do mecanismo.

## Perguntas em aberto

- Qual é o mecanismo de entrada: link enviado por e-mail (sem senha) ou senha? Com senha, como se recupera o acesso?
- Se for link por e-mail: por quanto tempo o link vale e quantas vezes pode ser usado?
