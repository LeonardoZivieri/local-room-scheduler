---
id: PRD-PPL
type: prd
title: Pessoas
description: "Como o administrador vê as pessoas que têm conta, promove e rebaixa administradores, e desativa, reativa e exclui a conta de quem deixa a empresa."
prefix: PPL
audience: administrador
version: 0.1.0
status: draft
owner: Product
---

# Pessoas

## Problema

Na planilha, quem sai da empresa continua podendo abrir a planilha e escrever nela, e o nome dela continua nas reservas até alguém apagar à mão. Também não há como dizer quem pode cuidar das salas e do calendário.

Evidência: relato do dono do produto em 2026-12-08 sobre o processo atual. Não há link: a fonte é o relato do dono do produto.

## Público e escopo

Quem age e decide é o administrador, no navegador do computador. Este PRD cobre a gestão das contas pelo administrador:

- ver as pessoas que têm conta, com nome, e-mail, papel e situação;
- corrigir o nome de uma pessoa;
- promover um colaborador a administrador e rebaixar um administrador;
- desativar a conta de quem deixa a empresa, reativar e excluir.

O que é uma conta, o nome, os papéis, os administradores da instalação, a sessão e o que muda para a pessoa desativada ficam em [Conta](conta.md). As reservas de uma pessoa desativada ficam em [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md).

## Já decidido em outros PRDs

- Os administradores da instalação não podem ser rebaixados, desativados nem excluídos por nenhuma tela (REQ-ACC-010).
- Excluir só uma conta desativada e sem reservas futuras (REQ-ACC-015).
- O administrador corrige o nome de qualquer pessoa, com as regras do nome (REQ-ACC-006).
- Desativar encerra as sessões da pessoa, não cancela as reservas dela e ninguém recebe e-mail (REQ-ACC-016 e 017).
- Quem é reativado volta como colaborador (REQ-ACC-018).
- Conta excluída: as reservas mantêm o nome que a pessoa tinha, e o e-mail pode criar conta nova (REQ-ACC-019).

## Perguntas em aberto

- Qualquer administrador promove e rebaixa, inclusive a si mesmo? Com confirmação?
- O administrador pode desativar a si mesmo?
- O aviso de desativar mostra quantas reservas por acontecer a pessoa tem, como em Salas (REQ-ROOM-009)?
- Como a lista mostra os administradores da instalação e as pessoas com o mesmo nome?
