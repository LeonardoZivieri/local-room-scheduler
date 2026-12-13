---
id: PRD-MAILFAIL
type: prd
title: Envios de e-mail que falharam
description: "Como o administrador vê os e-mails do sistema que não saíram depois das novas tentativas e decide, para cada um ou para todos, reenviar ou ignorar."
prefix: MAILFAIL
audience: administrador
version: 0.1.0
status: draft
owner: Product
---

# Envios de e-mail que falharam

## Problema

Quando o servidor de e-mail da empresa fica fora do ar por mais de 1 hora, o sistema desiste de enviar ([E-mails do sistema](e-mails-do-sistema.md), REQ-MAIL-007). A ação vale mesmo assim, mas a pessoa não fica sabendo dela, por exemplo de que o administrador cancelou uma reserva sua, e ninguém percebe que o aviso não chegou.

Evidência: decisão do dono do produto em 2026-12-12, na sessão de E-mails do sistema. Não há link: a fonte é o relato do dono do produto.

## Público e escopo

Quem age e decide é o administrador, no navegador do computador. Este PRD cobre a tela dos envios que desistiram:

- ver os envios que falharam;
- reenviar um envio;
- ignorar um envio, ou todos de uma vez ("ignorar todos").

Como o e-mail é, o prazo e as novas tentativas ficam em [E-mails do sistema](e-mails-do-sistema.md). Só chegam a esta tela e-mails sobre reservas: um e-mail para uma conta que já estava desativada ou excluída na tentativa nunca chega (REQ-MAIL-009), e os e-mails da forma de entrar também não (REQ-MAIL-015).

## Perguntas em aberto

- O que cada linha mostra: pessoa, qual e-mail, assunto, quando foi a ação, por que falhou?
- Reenviar manda o e-mail como era na hora da ação, ou com os dados de agora? E se a reserva já foi cancelada ou já terminou?
- Reenviar pode falhar de novo: volta para a lista, com novas tentativas, ou falha na hora?
- O que acontece com um envio ignorado: some de vez, ou fica num histórico?
- Por quanto tempo um envio fica na lista sem ninguém decidir?
- Reenviar em lote ("reenviar todos") também?
- Como o administrador fica sabendo que há envios falhos: só abrindo a tela, ou um aviso em algum lugar?
- Um reenvio sai depois de e-mails mais novos da mesma pessoa e quebra a ordem de REQ-MAIL-008: isso é aceito?
- Pode reenviar para uma conta que foi desativada ou excluída depois de o envio chegar à lista?
