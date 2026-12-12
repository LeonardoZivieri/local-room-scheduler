---
id: PRD-MAIL
type: prd
title: E-mails do sistema
description: "Como todo e-mail do sistema chega às pessoas e como ele é: remetente, aparência padrão, prazo de entrega, o que acontece quando o envio falha e o que um e-mail nunca pode conter."
prefix: MAIL
audience: colaborador
version: 0.1.3
status: draft
owner: Product
---

# E-mails do sistema

## Problema

Hoje ninguém é avisado de nada: quem escreve o nome na planilha não recebe confirmação, e quem tem o nome apagado ou sobrescrito só descobre quando chega à sala.

Evidência: relato do dono do produto em 2026-12-08 sobre o processo atual com a planilha. Não há link: a fonte é o relato do dono do produto.

## Público e escopo

Quem recebe é o colaborador, na caixa de e-mail da empresa, no computador ou no celular. Este PRD cobre o que vale para todo e-mail do sistema:

- quem aparece como remetente;
- a aparência padrão;
- em quanto tempo o e-mail chega;
- o que acontece quando o envio falha, por exemplo o administrador vê os envios que falharam;
- o que um e-mail nunca pode conter.

Cada PRD que envia e-mails lista quais envia e cita este PRD: [Entrar com e-mail da empresa](entrar-com-e-mail-da-empresa.md), [Reservas de salas](reservas-de-salas.md), [Calendário de funcionamento](calendario-de-funcionamento.md) e [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md).

Quem não recebe e-mail nenhum: a pessoa com conta desativada, inclusive porque o domínio deixou de ser da empresa, exceto os e-mails que a forma de entrar enviar ([Conta](conta.md), REQ-ACC-016 e 020). A Conta não envia e-mails.

Novas tentativas de envio, como a mensagem é montada e os erros do servidor de e-mail são técnicos: ficam no documento de sistema [Plataforma](../system/plataforma.md), seção "E-mail", e não neste PRD.

## Perguntas em aberto

- Qual nome e endereço aparecem como remetente?
- O que o administrador pode fazer com um envio que falhou: só ver, ou também reenviar?
- A pessoa pode deixar de receber algum tipo de e-mail (por exemplo, confirmações)?
