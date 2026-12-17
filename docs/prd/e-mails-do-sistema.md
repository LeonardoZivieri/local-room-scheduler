---
id: PRD-MAIL
type: prd
title: E-mails do sistema
description: "Como todo e-mail do sistema chega ao colaborador e como ele é: remetente, aparência e rodapé padrão, prazo de entrega e novas tentativas, ordem, quais confirmações a pessoa pode desligar em \"Minha conta\" e o que um e-mail nunca pode conter."
prefix: MAIL
audience: colaborador
version: 1.5.0
status: approved
owner: Product
---

# E-mails do sistema

## Problema

Hoje ninguém é avisado de nada: quem escreve o nome na planilha não recebe confirmação, e quem tem o nome apagado ou sobrescrito só descobre quando chega à sala.

Os e-mails do sistema resolvem isso, mas só ajudam se chegam logo, se a pessoa reconhece de onde vêm, se são legíveis no celular e se não viram ruído: quem reserva muito não quer uma confirmação de cada ação que acabou de ver na tela.

Evidência: relatos do dono do produto em 2026-12-08 sobre o processo atual com a planilha e em 2026-12-12 sobre como os e-mails devem ser. Não há link: a fonte é o relato do dono do produto.

## Público e escopo

Quem recebe é o colaborador, na caixa de e-mail da empresa, no computador ou no celular. Este PRD cobre o que vale para todo e-mail do sistema:

- para quem vai e quem aparece como remetente;
- a aparência e o rodapé padrão;
- em quanto tempo o e-mail sai, as novas tentativas quando o servidor de e-mail da empresa não aceita, e a ordem;
- quais e-mails a pessoa pode desligar, na seção "E-mails" de "Minha conta";
- o que um e-mail nunca pode conter.

Cada PRD que envia e-mails lista quais envia, com assunto e corpo, e cita este PRD: [Entrar com e-mail da empresa](entrar-com-e-mail-da-empresa.md), [Reservas de salas](reservas-de-salas.md), [Calendário de funcionamento](calendario-de-funcionamento.md) e [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md).

Efeitos em outros PRDs:

- "Minha conta" ([Conta](conta.md), REQ-ACC-007) ganha a seção "E-mails" (REQ-MAIL-010);
- os e-mails de REQ-BOOK-018, 019 e 020 deixam de sair para quem desligou cada um (REQ-MAIL-010);
- um e-mail sobre reservas que desiste depois das novas tentativas (REQ-MAIL-007) passa para o administrador em [Envios de e-mail que falharam](envios-de-e-mail-que-falharam.md), que decide se reenvia ou ignora.

Já decidido em outros PRDs:

- a pessoa com conta desativada, inclusive porque o domínio deixou de ser da empresa, não recebe nenhum e-mail, exceto os que a forma de entrar enviar ([Conta](conta.md), REQ-ACC-016 e 020); a Conta não envia e-mails;
- a ação vale mesmo que o e-mail não saia (REQ-BOOK-021, REQ-CAL-012, REQ-BKADM-011);
- o e-mail da conta não muda (REQ-ACC-021); cada e-mail usa o nome da pessoa e o nome da sala do momento em que é enviado (REQ-ACC-006, REQ-ROOM-008), ou seja, de cada tentativa (REQ-MAIL-007);
- só quem reservou recebe e-mail sobre a reserva: nenhum participante da reunião recebe ([Reservas de salas](reservas-de-salas.md), Fora de escopo).

Como a mensagem é montada e os erros do servidor de e-mail são técnicos: ficam no documento de sistema [Plataforma](../system/plataforma.md), seção "E-mail", e não neste PRD.

Termos:

- **E-mail do sistema:** todo e-mail que um dos PRDs acima envia.
- **Ação:** o que gera um e-mail: reservar, alterar, cancelar, salvar uma mudança do calendário, cancelar pelo administrador, pedir para entrar. Conta a partir do momento em que a ação é gravada, que é o mesmo momento em que a pessoa confirma e vê o resultado na tela.
- **Confirmação:** e-mail sobre uma ação que a própria pessoa fez na grade: "Reserva confirmada" (REQ-BOOK-018), "Reserva alterada" (REQ-BOOK-019) e "Reserva cancelada" ou "Reserva encerrada" (REQ-BOOK-020). Os avisos de feriado e de mudança de horário (REQ-CAL-011), o de cancelamento pelo administrador (REQ-BKADM-010) e os da forma de entrar não são confirmações.
- **E-mail sobre reservas:** todo e-mail do sistema, menos os da forma de entrar.
- "Agora" e horários são sempre no fuso da empresa, como definido em [Reservas de salas](reservas-de-salas.md).

## Quando acontece

| Gatilho | O que acontece | Contado a partir de |
|---|---|---|
| Uma ação gera um e-mail | O e-mail sai do sistema para o servidor de e-mail da empresa em até 1 minuto, se o servidor aceita e não há e-mail mais antigo da mesma pessoa esperando (REQ-MAIL-008); a chegada à caixa depende desse servidor | Momento em que a ação é gravada |
| O servidor de e-mail não aceita | O sistema tenta de novo, sozinho, com no máximo 5 minutos entre uma tentativa e a seguinte, até 1 hora depois da ação | Momento em que a ação é gravada |
| O servidor de e-mail volta a aceitar | O e-mail que estava nas novas tentativas sai em até 5 minutos | Momento em que o servidor volta a aceitar |
| Um e-mail esperava atrás de outro mais antigo da mesma pessoa | Sai em até 1 minuto, se o servidor aceita | Momento em que o mais antigo sai ou o sistema desiste dele |
| Passa 1 hora sem o servidor aceitar | O sistema desiste; um e-mail sobre reservas passa para [Envios de e-mail que falharam](envios-de-e-mail-que-falharam.md) | Momento em que a ação é gravada |
| A pessoa desliga ou liga uma confirmação | Vale para as ações feitas depois de salvar | Momento em que salva |

## Requisitos

| ID | Requisito | Fonte | Verificação |
|---|---|---|---|
| REQ-MAIL-001 | Todo e-mail do sistema vai só para a pessoa de quem ele trata, sem cópia para mais ninguém: um e-mail sobre reservas vai para o e-mail da conta dela; um e-mail da forma de entrar vai para o endereço digitado na entrada, como essa forma definir, inclusive no primeiro acesso, quando ainda não há conta. | Dono do produto, 2026-12-12 | automated |
| REQ-MAIL-002 | O remetente de todo e-mail do sistema é o mesmo: o nome e o endereço definidos na instalação. | Dono do produto, 2026-12-12 | automated |
| REQ-MAIL-003 | Respostas a um e-mail do sistema não são lidas por ninguém. Todo e-mail diz isso no rodapé padrão, com onde pedir ajuda (Mensagens). | Dono do produto, 2026-12-12 | automated |
| REQ-MAIL-004 | Todo e-mail do sistema tem o assunto e o corpo definidos no PRD que o envia, seguidos do rodapé padrão (Mensagens). O texto é em português do Brasil. Datas, horários e nomes de sala seguem os formatos de [Reservas de salas](reservas-de-salas.md), no fuso da empresa. O e-mail não tem imagens nem anexos. | Dono do produto, 2026-12-12 | automated |
| REQ-MAIL-005 | Todo e-mail do sistema é legível no computador e no celular: numa tela de 360 pixels de largura, o texto e as tabelas cabem sem rolar para o lado e sem precisar de zoom. Um programa de e-mail que não mostra formatação mostra o mesmo conteúdo em texto simples, com cada linha de uma tabela como um bloco de linhas "{coluna}: {valor}", uma por coluna, e cada link como "{texto do link}: {endereço completo}", por exemplo "Abrir a grade: https://…". Isso é conferido no Thunderbird, o programa de e-mail que a empresa usa, no computador e no celular. | Dono do produto, 2026-12-12 | manual |
| REQ-MAIL-006 | Todo e-mail sobre reservas tem, no rodapé, o link "Abrir a grade", que abre a grade na semana da data da reserva (no e-mail "Reserva alterada", a data de depois; num cancelamento ou encerramento, a data da reserva); com mais de uma reserva, na semana da primeira, em ordem de data e início, e no dia dela. Se essa semana é anterior à semana atual quando a pessoa abre o link, a grade abre na semana atual. Abaixo de 768 pixels, o link abre sempre a visão Por dia, mesmo que a última visão usada seja Por sala, sem mudar a última visão usada (REQ-BOOK-028), posicionada no dia da reserva; se esse dia é anterior a hoje, ela abre na posição de sempre (hoje ou o próximo dia útil); hoje não conta como passado. Se a sala foi excluída depois, o link abre a grade do mesmo jeito, e a reserva não aparece (REQ-BOOK-001). O link exige ter entrado (REQ-ACC-011). | Dono do produto, 2026-12-12 | automated |
| REQ-MAIL-007 | O e-mail sai do sistema para o servidor de e-mail da empresa em até 1 minuto depois da ação, quando não espera um mais antigo da mesma pessoa (REQ-MAIL-008); a chegada à caixa depende desse servidor. Se o servidor não aceita, o sistema tenta de novo, sozinho, com no máximo 5 minutos entre uma tentativa e a seguinte, até 1 hora depois da ação; quando o servidor volta a aceitar dentro desse tempo, o e-mail sai em até 5 minutos. Um e-mail que esperava atrás de outro mais antigo da mesma pessoa sai em até 1 minuto depois que o mais antigo sai ou o sistema desiste dele. Passada 1 hora, o sistema desiste, e um e-mail sobre reservas passa para [Envios de e-mail que falharam](envios-de-e-mail-que-falharam.md). Os prazos de cada e-mail contam da ação que o gerou, inclusive quando ele espera um mais antigo (REQ-MAIL-008); um e-mail reenviado pelo administrador conta como gerado no momento do reenvio (REQ-MAILFAIL-004). Por isso um e-mail que espera atrás de outro mais antigo pode desistir sem nunca ter sido tentado: passada 1 hora da ação que o gerou, ele desiste como os outros e, se for sobre reservas, também passa para Envios de e-mail que falharam. Cada tentativa usa os nomes de pessoa e de sala daquele momento (REQ-ACC-006, REQ-ROOM-008); o resto do conteúdo é o da ação. Ninguém é avisado por e-mail da desistência, e ela não desfaz a ação. | Dono do produto, 2026-12-12; Plataforma, seção E-mail | automated |
| REQ-MAIL-008 | Cada ação gera o seu e-mail, mesmo que outra ação o tenha tornado desatualizado antes de ele sair (por exemplo, reservar e cancelar em seguida) ou que a reserva já tenha terminado quando ele sai. Os e-mails sobre reservas para a mesma pessoa saem na ordem em que as ações foram gravadas, e um e-mail reenviado pelo administrador conta como gravado no momento do reenvio (REQ-MAILFAIL-006): um e-mail não sai antes de outro mais antigo para a mesma pessoa que ainda está nas novas tentativas. | Dono do produto, 2026-12-12 | automated |
| REQ-MAIL-009 | Se, no momento do envio ou de uma nova tentativa, a conta da pessoa está desativada ou foi excluída, o e-mail não sai, não volta a ser tentado e não passa para [Envios de e-mail que falharam](envios-de-e-mail-que-falharam.md) (REQ-ACC-016). A exceção são os e-mails da forma de entrar. | REQ-ACC-016; dono do produto, 2026-12-12 | automated |
| REQ-MAIL-010 | Em "Minha conta", a seção "E-mails" tem três opções, uma por confirmação, ligadas quando a conta nasce: "Reserva confirmada" (REQ-BOOK-018), "Reserva alterada" (REQ-BOOK-019) e "Reserva cancelada ou encerrada" (REQ-BOOK-020). Cada opção é salva assim que a pessoa a muda, com a mensagem "Preferência salva."; "Preferência salva." aparece junto da opção até a próxima mudança ou até sair da tela. Se a mudança não é gravada (ERR-MAIL-001), a opção volta a mostrar o que estava salvo. Em ERR-ACCESS-001 a tela não sabe se a mudança foi gravada: a opção volta ao que mostrava antes da mudança, e recarregar a página mostra o que ficou gravado. Salvar de novo a mesma escolha também mostra "Preferência salva." (REQ-ACCESS-011). Com a opção desligada, as ações feitas depois de salvar não geram aquela confirmação; os e-mails que já estavam para sair saem. Ligar de novo não envia as confirmações que deixaram de sair. Se a pessoa muda a mesma opção em duas abas, vale a última mudança salva; a outra aba mostra a escolha antiga até ser recarregada. Uma ação usa a opção como estava salva no momento em que ela foi gravada. Desativar e reativar a conta mantém as escolhas. Só a própria pessoa muda as próprias opções: nenhum administrador muda as escolhas de outra pessoa, e nenhuma tela de administrador as mostra. | Dono do produto, 2026-12-12 | automated |
| REQ-MAIL-011 | Só as confirmações podem ser desligadas. Os avisos de feriado e de mudança de horário (REQ-CAL-011), o de cancelamento pelo administrador (REQ-BKADM-010), inclusive quando a reserva é do próprio administrador, e os da forma de entrar sempre são enviados. A seção "E-mails" diz isso (Mensagens). | Dono do produto, 2026-12-12 | automated |
| REQ-MAIL-012 | O rodapé de cada confirmação diz qual opção estava ligada quando a ação foi feita e tem o link "Escolher quais e-mails receber", que abre a seção "E-mails" de "Minha conta" e exige ter entrado (REQ-ACC-011). | Dono do produto, 2026-12-12 | automated |
| REQ-MAIL-013 | Nenhum link de e-mail do sistema entra no sistema sem a pessoa ter entrado, nem faz uma ação ao ser aberto (por exemplo, desligar uma confirmação ou cancelar uma reserva): todo link só abre uma página, que exige ter entrado (REQ-ACC-011). A única exceção são os links da forma de entrar, se ela usar link. | Dono do produto, 2026-12-12 | automated |
| REQ-MAIL-014 | Um e-mail do sistema nunca contém dados de outra pessoa: nem nome, nem e-mail, nem reservas. Ele traz só dados da pessoa que o recebe e das reservas dela; o e-mail de cancelamento pelo administrador não diz qual administrador cancelou. A exceção é o motivo de um cancelamento pelo administrador (REQ-BKADM-008): é texto livre do administrador, que vai como ele o escreveu, mesmo que cite outra pessoa; o administrador é avisado disso ao escrever (REQ-BKADM-008). | Dono do produto, 2026-12-12 | automated |
| REQ-MAIL-015 | Os e-mails da forma de entrar saem em até 1 minuto, como em REQ-MAIL-007, mas as novas tentativas só acontecem enquanto o que o e-mail traz ainda vale, e com o intervalo e o prazo depois que o servidor volta que a forma de entrar definir, no lugar dos 5 minutos de REQ-MAIL-007 (em [Entrar com e-mail da empresa](entrar-com-e-mail-da-empresa.md): no máximo 1 minuto entre tentativas, saída em até 1 minuto depois que o servidor volta, e desistência quando o código deixa de valer, aos 10 minutos do pedido, REQ-LOGIN-010); eles não esperam na fila de REQ-MAIL-008 atrás de e-mails sobre reservas e, quando o sistema desiste, não passam para [Envios de e-mail que falharam](envios-de-e-mail-que-falharam.md) nem para nenhuma tela: ninguém além da pessoa vê o conteúdo deles. Se o e-mail não chegar, a pessoa pede de novo na entrada. | Alerta da revisão (administrador entrando como outra pessoa), 2026-12-12; Entrar com e-mail da empresa, 2026-12-12 | automated |

## Erros

| ID | Quando | Causa | Como resolver | Verificação |
|---|---|---|---|---|
| ERR-MAIL-001 | Ao mudar uma opção da seção "E-mails" | O sistema não conseguiu gravar; a opção volta a mostrar o que estava salvo | Tentar de novo; se continuar, avisar um administrador | automated |

Ao abrir "Minha conta" sem conseguir carregar, vale ERR-ACC-007; com a sessão terminada, ERR-ACC-003 ([Conta](conta.md)).

## Mensagens

Formatos como em [Reservas de salas](reservas-de-salas.md).

| Situação | Texto |
|---|---|
| Ordem do fim de todo e-mail (REQ-MAIL-004, 006, 012) | Corpo do PRD que envia; rodapé da confirmação, só nas confirmações; link "Abrir a grade", só nos e-mails sobre reservas; rodapé padrão |
| Rodapé padrão de todo e-mail (REQ-MAIL-003) | "Este e-mail é automático. Não responda: as respostas não são lidas. Em caso de dúvida, procure um administrador do sistema de reservas." |
| Link do rodapé de todo e-mail sobre reservas (REQ-MAIL-006) | "Abrir a grade" |
| Rodapé de cada confirmação (REQ-MAIL-012) | "Você recebeu este e-mail porque a opção \"{nome da opção}\" estava ligada quando você fez esta ação." e o link "Escolher quais e-mails receber" |
| Seção "E-mails" de "Minha conta" (REQ-MAIL-010, 011) | Título "E-mails". Texto: "Escolha quais confirmações das suas próprias ações você quer receber. Os avisos de feriado, de mudança de horário e de cancelamento pelo administrador e os e-mails para entrar sempre são enviados." Opções: "Reserva confirmada", "Reserva alterada", "Reserva cancelada ou encerrada" |
| Opção salva (REQ-MAIL-010) | "Preferência salva." |
| Erro ERR-MAIL-001 | "Não foi possível salvar. Tente de novo em instantes. Se continuar, avise um administrador." |

## Fora de escopo

- A tela de envios que falharam, com reenviar e ignorar: [Envios de e-mail que falharam](envios-de-e-mail-que-falharam.md), um PRD do administrador.
- Logo e cores da empresa no e-mail: o dono do produto escolheu, em 2026-12-12, um e-mail simples e legível.
- Nome de remetente diferente por e-mail ou por quem causou a ação.
- Desligar os avisos do calendário e do administrador, ou todos os e-mails de uma vez.
- Pular e-mails desatualizados, ou juntar vários e-mails em um resumo.
- Lembrete antes da reunião.
- Convite de calendário anexado.
- Outros canais, como notificação no navegador ou mensagem no celular.
- E-mail devolvido depois que o servidor de e-mail da empresa o aceitou (por exemplo, caixa cheia): o sistema não fica sabendo.
- O que a pessoa vê ao responder a um e-mail: depende do servidor de e-mail da empresa; só é garantido que ninguém lê.

## Perguntas em aberto

Nenhuma.

## Checklist

| Item | Onde |
|---|---|
| Valores e limites | Um remetente para todos os e-mails (REQ-MAIL-002); três confirmações que podem ser desligadas (REQ-MAIL-010); 360 pixels de largura (REQ-MAIL-005) |
| Prazos com o que os conta | Até 1 minuto para sair e até 1 hora de novas tentativas, contados do momento em que a ação é gravada (Quando acontece, REQ-MAIL-007); no máximo 5 minutos entre tentativas e saída em até 5 minutos depois que o servidor volta (REQ-MAIL-007); preferência vale para as ações depois de salvar (REQ-MAIL-010) |
| Mensagens | Mensagens; assunto e corpo de cada e-mail no PRD que o envia |
| Fórmulas | Não se aplica |
| Saída e cancelamento de cada estado visível | Opção ligada ou desligada: mudar de novo a qualquer momento (REQ-MAIL-010). E-mail recebido: sem ação pelo e-mail, só links que abrem páginas (REQ-MAIL-013). Envio que desistiu: decisão do administrador em [Envios de e-mail que falharam](envios-de-e-mail-que-falharam.md) |
| Qualidade que o cliente percebe, com números | Sai em até 1 minuto (REQ-MAIL-007); legível numa tela de 360 pixels e em texto simples (REQ-MAIL-005) |
| O que não pode acontecer | E-mail para outra pessoa ou com cópia (REQ-MAIL-001); e-mail com dados de outra pessoa (REQ-MAIL-014); link que entra sem login ou faz uma ação ao ser aberto (REQ-MAIL-013); pessoa desativada ou excluída receber e-mail (REQ-MAIL-009); desligar avisos que não são confirmações (REQ-MAIL-011); e-mails da mesma pessoa fora de ordem (REQ-MAIL-008); ação desfeita por falha no envio (REQ-MAIL-007); administrador ver ou reenviar um e-mail de entrada de outra pessoa (REQ-MAIL-015) |
