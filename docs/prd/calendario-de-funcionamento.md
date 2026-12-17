---
id: PRD-CAL
type: prd
title: Calendário de funcionamento
description: "Como o administrador define o horário de funcionamento da empresa (de segunda a sexta) e cadastra os feriados, e o que acontece com as reservas que ficam fora do novo calendário."
prefix: CAL
audience: administrador
version: 2.3.0
status: approved
owner: Product
---

# Calendário de funcionamento

## Problema

Na planilha, o horário da grade e os dias em que não se trabalha estão fixos na própria tabela: mudar o expediente ou marcar um feriado depende de alguém editar as abas à mão, e nada impede que alguém escreva o nome num dia de feriado. O dono do produto quer que o horário de funcionamento e os feriados sejam configurados pelo administrador, "para facilmente ser trocado no futuro".

Mudar o calendário pode atingir reuniões já marcadas. Essa mudança não pode pegar ninguém de surpresa: quem muda precisa saber quantas reuniões atinge, e quem tinha reservado precisa ser avisado.

Evidência: relatos do dono do produto em 2026-12-10, na sessão do PRD [Reservas de salas](reservas-de-salas.md). Não há link: a fonte é o relato do dono do produto.

## Público e escopo

Quem age e decide é o administrador, no navegador do computador. Este PRD cobre o calendário da empresa inteira:

- o horário de funcionamento da empresa, um só para segunda a sexta;
- o cadastro de feriados de dia inteiro, data a data;
- o aviso, antes de salvar, de quantas reservas passam a ficar fora do calendário, e o e-mail para quem reservou.

E-mails que este PRD envia, seguindo [E-mails do sistema](e-mails-do-sistema.md): aviso de reserva afetada por feriado ou por mudança de horário.

Fica para outros PRDs:

- quais salas existem: [Salas](salas.md). Todas seguem o horário da empresa: não há horário próprio por sala;
- o que o colaborador vê na grade: horário de funcionamento (REQ-BOOK-002), feriados (REQ-BOOK-003) e reservas fora do calendário (REQ-BOOK-025), em [Reservas de salas](reservas-de-salas.md);
- ver quais reservas estão fora do calendário e o que fazer com elas: [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md);
- quem é administrador e a desativação de pessoas: [Conta](conta.md);
- os envios de e-mail que falharam: [Envios de e-mail que falharam](envios-de-e-mail-que-falharam.md).

Termos: **faixa**, **fuso da empresa** e **horário de funcionamento** como definidos em [Reservas de salas](reservas-de-salas.md).

- **Reserva fora do calendário:** reserva que cai em um feriado ou, ao menos em parte, fora do horário de funcionamento. Na grade, ela tem o aviso de REQ-BOOK-025, mesmo que já tenha terminado.
- **Reserva afetada por uma mudança:** reserva que ainda não terminou, estava dentro do calendário antes da mudança e fica fora dele depois. Uma reserva que já estava fora do calendário, por feriado ou por horário, não é afetada de novo. Sala desativada não deixa a reserva fora do calendário: uma reserva em sala desativada que cai em um novo feriado ou fora do novo horário é afetada. De uma reserva em andamento, conta só a parte que ainda não passou: às 10:15, uma reserva das 09:00 às 11:00 não é afetada por um novo horário que começa às 10:00. Um feriado é identificado pelo cadastro, não pela data: excluído e cadastrado de novo na mesma data, é outro feriado.

## Quando acontece

Tudo no fuso da empresa.

| Gatilho | O que acontece | Contado a partir de |
|---|---|---|
| O administrador salva um novo horário da empresa | O horário vale na hora, para todas as datas, em todas as salas | Momento em que salva |
| O administrador cadastra um feriado | O dia deixa de aceitar reservas na hora | Momento em que salva |
| O administrador exclui um feriado | O dia volta a aceitar reservas na hora | Momento em que salva |
| Uma mudança afeta reservas | Quem reservou recebe o aviso por e-mail no prazo de [E-mails do sistema](e-mails-do-sistema.md) | Momento em que o administrador salva |

## Requisitos

| ID | Requisito | Fonte | Verificação |
|---|---|---|---|
| REQ-CAL-001 | Só o administrador vê e muda o horário da empresa e os feriados. O colaborador não tem acesso a essa tela e vê os feriados só na grade de reservas. Quem não entrou no sistema é levado à entrada, e quem deixou de ser administrador perde o acesso na primeira ação depois disso (REQ-ACC-009). Uma ação pedida com a sessão terminada segue REQ-ACC-013. | Dono do produto, 2026-12-10 | automated |
| REQ-CAL-002 | O administrador define o horário da empresa: um início e um fim, iguais para segunda a sexta, em limites de faixa (hora cheia ou meia hora) entre 00:00 e 24:00, com o início antes do fim; o fim do dia aparece como 24:00. Enquanto o administrador não define, vale 08:00 às 18:00. | Dono do produto, 2026-12-08 e 2026-12-10 | automated |
| REQ-CAL-003 | Um novo horário da empresa vale na hora, para todas as datas, em todas as salas. Se dois administradores salvam ao mesmo tempo, vale o último a salvar. | Dono do produto, 2026-12-10 e 2026-12-11 | automated |
| REQ-CAL-004 | O administrador cadastra um feriado com data e nome. O nome é obrigatório, em uma linha, com 1 a 50 caracteres, contados como em REQ-ACCESS-012 (espaços no começo e no fim são removidos). Qualquer data do calendário é aceita, inclusive passada ou em fim de semana (uma data que não existe, como 31/02, ou ausente, num pedido feito fora da tela, recebe ERR-CAL-009), mas só pode haver um feriado por data. O feriado vale para o dia inteiro, em todas as salas. | Dono do produto, 2026-12-10 | automated |
| REQ-CAL-005 | Feriados não se repetem: cada data é cadastrada a cada ano. | Dono do produto, 2026-12-10 | automated |
| REQ-CAL-006 | O administrador vê a lista de todos os feriados cadastrados, inclusive os que já passaram, em ordem de data, do mais antigo ao mais recente, com a data, o dia da semana por extenso e o nome, como "25/12/2026, sexta-feira: Natal". Sem nenhum feriado, a lista mostra "Nenhum feriado cadastrado.". | Dono do produto, 2026-12-10 | automated |
| REQ-CAL-007 | O administrador edita o nome de um feriado. O novo nome aparece na hora na lista, e na grade a partir da próxima vez que ela é carregada. Um e-mail de REQ-CAL-011 já gerado mantém o nome do momento do cadastro (REQ-MAIL-007). Editar o nome não mostra o aviso de REQ-CAL-009 nem envia e-mail. A data não pode ser editada: para mudá-la, exclui o feriado e cadastra outro. | Dono do produto, 2026-12-10 | automated |
| REQ-CAL-008 | O administrador exclui um feriado, depois de confirmar; ao desistir, nada muda. O dia volta a aceitar reservas na hora, se ainda puder recebê-las (de segunda a sexta, de hoje até o último dia reservável), e as reservas desse dia perdem o aviso "Feriado", sem e-mail; os avisos de sala e de horário continuam. | Dono do produto, 2026-12-10 | automated |
| REQ-CAL-009 | Antes de salvar um novo horário da empresa ou de cadastrar um feriado, quando a mudança afeta reservas, o administrador vê quantas são, inclusive as de pessoas desativadas ou excluídas, e escolhe confirmar ou desistir. Ao desistir, nada é gravado. Quando nenhuma reserva é afetada, salva direto. Ao confirmar, as reservas afetadas são conferidas de novo, com as reservas e o calendário daquele momento: se não são as mesmas do aviso, mesmo que o número seja igual, o administrador recebe ERR-CAL-005. | Dono do produto, 2026-12-10 | automated |
| REQ-CAL-010 | Reservas fora do calendário não são canceladas: continuam na grade com o aviso de REQ-BOOK-025, e quem reservou pode cancelá-las. Quando ampliar o horário ou excluir um feriado traz a reserva de volta para dentro do calendário, o aviso some, sem e-mail. | Dono do produto, 2026-12-10 | automated |
| REQ-CAL-011 | Ao salvar, quem tem reserva afetada pela mudança recebe um e-mail por reserva, dizendo o motivo (feriado e seu nome, ou novo horário de funcionamento). Reservas que já estavam fora do calendário, que já terminaram ou de pessoas desativadas ou excluídas não geram e-mail. Uma reserva gravada antes de o administrador salvar o feriado ou o novo horário entra na contagem e recebe o e-mail; uma reserva pedida depois de salvar é recusada (ERR-BOOK-004 ou ERR-BOOK-006). Excluir um feriado e cadastrá-lo de novo afeta de novo as reservas que tinham voltado ao calendário, e quem reservou recebe outro e-mail. | Dono do produto, 2026-12-10 | automated |
| REQ-CAL-012 | A mudança do calendário vale mesmo que o e-mail não saia: falha no envio não desfaz a mudança. Se o sistema desiste do envio, ele passa para [Envios de e-mail que falharam](envios-de-e-mail-que-falharam.md) (REQ-MAIL-007). | Documento de sistema Plataforma, seção E-mail | automated |

## Erros

As mensagens de cada erro estão em Mensagens. Em todos os erros, nada é gravado. ERR-CAL-008 aparece com o botão "Tentar de novo". Em ERR-CAL-006, a tela mostra só a mensagem e "Voltar à grade", sem o horário nem os feriados (REQ-ACCESS-013). Nos outros, a tela mostra o horário e a lista de feriados atuais, e o formulário em que o erro apareceu continua com o que o administrador escolheu ou digitou, para corrigir ou confirmar de novo (em ERR-CAL-005, a mudança pedida continua pendente). A ordem dos erros segue REQ-ACCESS-013: ao salvar o horário, ERR-CAL-006, 001, 005 e 007; ao cadastrar um feriado, ERR-CAL-006, os de preenchimento (003 e 009, juntos), 002, 005 e 007; ao editar um feriado, ERR-CAL-006, 004, 003 e 007; ao excluir, ERR-CAL-006, 004 e 007.

| ID | Quando acontece | Causa | Como resolver | Verificação |
|---|---|---|---|---|
| ERR-CAL-001 | Ao salvar o horário da empresa | Início igual ou depois do fim, ou horário ausente, malformado, fora de 00:00 a 24:00 ou fora dos limites de faixa (a tela só oferece hora cheia e meia hora entre 00:00 e 24:00; esses casos acontecem com uma requisição feita fora da tela) | Escolher início antes do fim, em hora cheia ou meia hora | automated |
| ERR-CAL-002 | Ao cadastrar um feriado | Já existe feriado nessa data (a repetição do próprio pedido mostra a mesma mensagem de sucesso, REQ-ACCESS-011) | Editar o nome do feriado existente | automated |
| ERR-CAL-003 | Ao cadastrar ou editar um feriado | Nome vazio (ou só com espaços), com mais de 50 caracteres ou com quebra de linha (pedido feito fora da tela) | Escrever um nome de 1 a 50 caracteres | automated |
| ERR-CAL-004 | Ao editar ou excluir um feriado | O feriado já foi excluído, por exemplo por outro administrador, mesmo que outro tenha sido cadastrado na mesma data (a repetição do próprio pedido mostra a mesma mensagem de sucesso, REQ-ACCESS-011) | Nada a fazer; a lista é atualizada | automated |
| ERR-CAL-005 | Ao confirmar uma mudança que afeta reservas | As reservas afetadas mudaram entre o aviso e a confirmação (outra reserva foi feita ou cancelada, ou outro administrador mudou o calendário) e ainda há reservas afetadas; quando não sobra nenhuma, a mudança é salva direto | Ver o novo número e confirmar de novo, ou desistir | automated |
| ERR-CAL-006 | Ao abrir a tela ou mandar o pedido sem ser administrador | A pessoa não é administrador (a tela não aparece para o colaborador; acontece com o endereço digitado, uma requisição feita fora da tela ou quem saiu da lista de administradores com a tela aberta) | Pedir a um administrador | automated |
| ERR-CAL-007 | Ao salvar o horário, ou ao cadastrar, editar ou excluir um feriado | O sistema não conseguiu gravar a mudança | Tentar de novo | automated |
| ERR-CAL-008 | Ao abrir a tela do calendário | O sistema não conseguiu carregar o horário ou a lista de feriados | Tentar de novo | automated |
| ERR-CAL-009 | Ao cadastrar um feriado | Data ausente ou que não existe, como 31/02 (a tela só oferece datas válidas; acontece com uma requisição feita fora da tela) | Escolher uma data válida | automated |

## Mensagens

Formatos como em [Reservas de salas](reservas-de-salas.md): {data} como 14/12/2026, {dia da semana} por extenso, horários como 14:00. Quando {n} é 1, a mensagem usa o singular indicado entre colchetes.

| Quando | Mensagem |
|---|---|
| Aviso de reservas afetadas pelo horário (REQ-CAL-009) | "{n} reservas ficam fora do novo horário, das {início} às {fim}. Elas não serão canceladas, e quem reservou vai receber um e-mail, exceto pessoas desativadas ou excluídas. Salvar mesmo assim?" [singular: "1 reserva fica fora do novo horário, das {início} às {fim}. Ela não será cancelada, e quem reservou vai receber um e-mail, exceto se estiver desativado ou excluído. Salvar mesmo assim?"] |
| Aviso de reservas afetadas pelo feriado (REQ-CAL-009), com {n} igual ao número de reservas afetadas | "{n} reservas de {data} que ainda não terminaram passam a cair em feriado. Elas não serão canceladas, e quem reservou vai receber um e-mail, exceto pessoas desativadas ou excluídas. Cadastrar o feriado mesmo assim?" [singular: "1 reserva de {data} que ainda não terminou passa a cair em feriado. Ela não será cancelada, e quem reservou vai receber um e-mail, exceto se estiver desativado ou excluído. Cadastrar o feriado mesmo assim?"] |
| Lista sem feriados (REQ-CAL-006) | "Nenhum feriado cadastrado." |
| Horário salvo | "Horário de funcionamento salvo: das {início} às {fim}, de segunda a sexta." |
| Feriado cadastrado | "Feriado cadastrado: {data}, {nome}." |
| Nome do feriado alterado (REQ-CAL-007) | "Feriado de {data} renomeado para {nome}." |
| Pedido de confirmação da exclusão (REQ-CAL-008) | "Excluir o feriado {nome} de {data}?" |
| Feriado excluído | "Feriado de {data} excluído." |
| Erro ERR-CAL-001 | "O início precisa ser antes do fim, em hora cheia ou meia hora." |
| Erro ERR-CAL-002 | "Já existe um feriado em {data}: {nome}." |
| Erro ERR-CAL-003 | "O nome do feriado precisa ter de 1 a 50 caracteres." |
| Erro ERR-CAL-004 | "Esse feriado não existe mais." |
| Erro ERR-CAL-005 | "As reservas afetadas mudaram: agora são {n}. Confirmar de novo?" [singular: "As reservas afetadas mudaram: agora é 1. Confirmar de novo?"] |
| Erro ERR-CAL-006 | "Só administradores podem mudar o calendário." |
| Erro ERR-CAL-007 | "Não foi possível salvar. Tente de novo em instantes." |
| Erro ERR-CAL-008 | "Não foi possível carregar o calendário. Tente de novo em instantes." |
| Erro ERR-CAL-009 | "Escolha uma data válida." |

E-mails (o restante do corpo segue o padrão de [E-mails do sistema](e-mails-do-sistema.md)):

| E-mail | Assunto do e-mail | Corpo |
|---|---|---|
| Reserva em feriado (REQ-CAL-011) | "Sua reserva caiu em um feriado: {sala}, {data}" | "{data} foi cadastrado como feriado ({nome do feriado}). Sua reserva de {sala}, das {início} às {fim}, continua na grade, mas não pode ser alterada. Se não for usá-la, você pode cancelá-la na grade." |
| Reserva fora do horário (REQ-CAL-011) | "Sua reserva ficou fora do horário: {sala}, {data}" | "O horário de funcionamento passou a ser das {início do funcionamento} às {fim do funcionamento}. Sua reserva de {sala}, {data}, das {início} às {fim}, continua na grade, mas não pode ser alterada. Se não for usá-la, você pode cancelá-la na grade." |

## Fora de escopo

- Horário diferente por dia da semana: o mesmo horário vale de segunda a sexta.
- Horário diferente por sala: o dono do produto decidiu, em 2026-12-11, que todas as salas seguem o horário da empresa.
- Feriado de meio período: todo feriado bloqueia o dia inteiro.
- Feriados que se repetem todo ano ou lista automática de feriados nacionais: cada data é cadastrada a cada ano.
- Agendar uma mudança de horário para uma data futura: a mudança vale na hora.
- Cancelar automaticamente as reservas afetadas.
- Editar a data de um feriado: exclui e cadastra de novo.
- E-mail quando uma reserva volta para dentro do calendário, ou quando uma reserva já fora do calendário ganha outro motivo: o dono do produto decidiu que não é necessário.
- Ver quais reservas são afetadas antes de salvar: o administrador vê só quantas; a lista fica em [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md).
- Histórico de quem mudou o calendário.

## Checklist

| Item | Onde |
|---|---|
| Valores e limites | Horário em limites de faixa entre 00:00 e 24:00, início antes do fim, padrão 08:00–18:00 (REQ-CAL-002); nome do feriado de 1 a 50 caracteres e um feriado por data (REQ-CAL-004) |
| Prazos com o que os conta | Quando acontece: tudo vale na hora em que o administrador salva, no fuso da empresa |
| Mensagens | Mensagens |
| Fórmulas | Não se aplica |
| Saída e cancelamento de cada estado visível | Aviso de reservas afetadas: confirmar ou desistir (REQ-CAL-009, ERR-CAL-005). Feriado cadastrado: editar o nome ou excluir (REQ-CAL-007, 008). Reserva fora do calendário: quem reservou cancela, ou ela volta ao normal quando o calendário muda (REQ-CAL-010) |
| Qualidade que o cliente percebe, com números | Não se aplica além do que vale para todo o sistema: tela de uso raro, de um administrador |
| O que não pode acontecer | Colaborador mudar o calendário (REQ-CAL-001, ERR-CAL-006); reserva cancelada por mudança do calendário (REQ-CAL-010); reserva afetada sem aviso a quem reservou (REQ-CAL-011); dois feriados na mesma data (REQ-CAL-004) |
