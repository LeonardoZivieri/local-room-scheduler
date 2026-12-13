---
id: PRD-BOOK
type: prd
title: Reservas de salas
description: "Grade semanal de segunda a sexta em faixas de meia hora onde o colaborador vê quem reservou cada sala e os detalhes de cada sala, reserva sem conflito de horário, altera e cancela a própria reserva, com confirmação por e-mail."
prefix: BOOK
audience: colaborador
version: 1.2.1
status: approved
owner: Product
---

# Reservas de salas

## Problema

Para reservar uma sala, a pessoa abre a planilha, procura a aba do mês e a tabela da semana (segunda a sexta, em faixas de meia hora) e escreve o próprio nome nas células do dia e horário. Nada impede que outra pessoa sobrescreva ou apague esse nome, ninguém recebe confirmação e não fica registrado quem mudou o quê. No celular a planilha é difícil de usar.

A planilha mostra quem reservou, mas não para quê. Quando a reunião é importante, como uma reunião com cliente, quem procura sala não sabe disso e precisa perguntar a quem reservou.

Evidência: relatos do dono do produto em 2026-12-08 e 2026-12-10 sobre o processo atual com a planilha. Não há link: a fonte é o relato do dono do produto. Rascunhos de discovery: [Como reservar uma sala de reunião](../customer/draft/reservas-de-salas/como-reservar-uma-sala.md) e [entrada do changelog](../customer/draft/reservas-de-salas/changelog.md).

## Público e escopo

Quem age e decide é o colaborador, no navegador do computador ou do celular. Este PRD cobre a reserva de salas:

- a grade semanal, de segunda a sexta em faixas de meia hora, como na planilha;
- ver quem reservou cada sala e horário, e o assunto da reunião quando houver;
- ver a descrição e as características de uma sala;
- reservar uma sala ativa em um horário livre, e o que acontece quando o horário já está ocupado;
- alterar e cancelar a própria reserva, inclusive durante a reunião.

E-mails que este PRD envia, seguindo [E-mails do sistema](e-mails-do-sistema.md): confirmação de reserva, de alteração e de cancelamento. A pessoa pode desligar cada uma em "Minha conta" (REQ-MAIL-010).

Fica para outros PRDs:

- quem é a pessoa, o nome mostrado na reserva, a sessão e a desativação de quem sai da empresa: [Conta](conta.md);
- quais salas existem, com sua descrição e suas características: [Salas](salas.md);
- o horário de funcionamento da empresa e os feriados, definidos pelo administrador: [Calendário de funcionamento](calendario-de-funcionamento.md);
- ver todas as reservas, cancelar as que ficaram em sala desativada, de pessoa desativada ou fora do calendário, o registro de quem cancelou e as reservas canceladas de cada dia, que só o administrador vê na grade: [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md);
- o que funciona no celular: [Acessar o sistema](acessar-o-sistema.md).

Efeitos que outros PRDs decidem: uma reserva do colaborador só pode ser cancelada pelo administrador quando fica em sala desativada ou excluída ou fora do calendário, ou quando a conta do colaborador é desativada (REQ-BKADM-004 e 006); o colaborador ativo recebe um e-mail (REQ-BKADM-010), e o administrador nunca altera a reserva. Uma reserva pode ficar em uma sala desativada, em um dia que passou a ser feriado ou fora do horário de funcionamento depois que ele mudou; o que o colaborador vê nesse caso está em REQ-BOOK-025.

Termos usados aqui:

- **Fuso da empresa:** o relógio usado para "hoje" e "agora" (horário de Brasília).
- **Horário de funcionamento:** o intervalo do dia em que as salas aceitam reservas: o horário da empresa, o mesmo para todas as salas, definido em [Calendário de funcionamento](calendario-de-funcionamento.md).
- **Faixa:** um intervalo de 30 minutos que começa em hora cheia ou meia hora (10:00–10:30, 10:30–11:00).
- **Semana:** de segunda a domingo, mostrada só de segunda a sexta. **Semana atual:** a que contém hoje; no sábado e no domingo, a seguinte.

## Quando acontece

| Gatilho | O que acontece | Contado a partir de |
|---|---|---|
| O colaborador abre a grade | Mostra a semana atual | Data de hoje, no fuso da empresa |
| O colaborador navega pelas semanas | Vai da semana atual até a semana que contém o último dia do mês seguinte | Mês de hoje, no fuso da empresa |
| O colaborador reserva, altera ou cancela | A grade mostra a mudança na hora e o e-mail é enviado no prazo de [E-mails do sistema](e-mails-do-sistema.md) | Momento da confirmação |
| A primeira faixa de uma reserva começa | A reserva fica em andamento: só o fim e o assunto podem ser alterados | Início da reserva, no fuso da empresa |
| A última faixa de uma reserva termina | A reserva não pode mais ser alterada nem cancelada | Fim da reserva, no fuso da empresa |

Estados da reserva que o colaborador vê:

```mermaid
stateDiagram-v2
    [*] --> Futura: reservar
    Futura --> Futura: alterar dia, sala, horário ou assunto
    Futura --> [*]: cancelar (horário inteiro liberado)
    Futura --> EmAndamento: chega o início
    EmAndamento --> EmAndamento: alterar o fim ou o assunto
    EmAndamento --> EmAndamento: cancelar (fim passa ao fim da faixa atual)
    EmAndamento --> Terminada: chega o fim
    Terminada --> [*]
```

## Requisitos

| ID | Requisito | Fonte | Verificação |
|---|---|---|---|
| REQ-BOOK-001 | Ao abrir, a grade mostra a semana atual, de segunda a sexta, dividida em faixas, para cada sala ativa. Sábado e domingo não aparecem. Uma sala desativada só aparece quando tem reservas na semana (REQ-BOOK-025); uma sala excluída em [Salas](salas.md) não aparece, nem com as reservas que teve. Todas as salas que aparecem ficam em ordem alfabética do nome (sem diferenciar maiúsculas nem acentos). Quando nenhuma sala aparece na semana, a grade mostra a mensagem "Nenhuma sala disponível." | Dono do produto, 2026-12-08 e 2026-12-11 | automated |
| REQ-BOOK-002 | Cada sala mostra as faixas dentro do horário de funcionamento. Com o horário da empresa de hoje, 08:00 às 18:00, a primeira faixa é 08:00–08:30 e a última 17:30–18:00. Faixas fora do horário de funcionamento só aparecem quando têm reserva (REQ-BOOK-025). | Dono do produto, 2026-12-08 e 2026-12-10 | automated |
| REQ-BOOK-003 | Um dia cadastrado como feriado aparece na grade com o nome do feriado, e nenhuma sala aceita reserva nesse dia. Reservas feitas antes do cadastro do feriado continuam aparecendo (REQ-BOOK-025). | Dono do produto, 2026-12-10 | automated |
| REQ-BOOK-004 | Cada faixa reservada mostra, para qualquer colaborador, o nome de quem reservou e, quando houver, o assunto da reunião. Sem assunto, mostra só o nome. | Dono do produto, 2026-12-10 | automated |
| REQ-BOOK-005 | O colaborador navega entre as semanas, da semana atual até a semana que contém o último dia do mês seguinte ao atual. Semanas anteriores à atual não são mostradas. Dias e faixas que já passaram aparecem com suas reservas, mas não aceitam reserva. Na última semana, os dias depois do último dia reservável aparecem vazios e não aceitam reserva. | Dono do produto, 2026-12-08 | automated |
| REQ-BOOK-006 | O colaborador reserva uma sala ativa escolhendo o dia, o início e o fim. Início e fim são limites de faixa, no mesmo dia e dentro do horário de funcionamento. A duração vai de 30 minutos até o horário de funcionamento inteiro do dia, sem máximo. | Dono do produto, 2026-12-08 | automated |
| REQ-BOOK-007 | A reserva fica sempre no nome de quem a fez. A tela não oferece como indicar outra pessoa, e uma indicação de outra pessoa feita fora da tela é ignorada: a reserva fica no nome de quem a fez. | Problema (planilha permite escrever qualquer nome) | automated |
| REQ-BOOK-008 | A reserva tem um assunto opcional, de até 100 caracteres (sem contar espaços no começo e no fim, que são removidos), visível a todos na grade. | Dono do produto, 2026-12-10 | automated |
| REQ-BOOK-009 | Uma reserva só é aceita se todas as faixas do horário escolhido estiverem livres naquela sala. Quando duas tentativas de reservar faixas que se sobrepõem chegam ao mesmo tempo, só uma é aceita e a outra recebe ERR-BOOK-001. | Dono do produto, 2026-12-08 | automated |
| REQ-BOOK-010 | Só é possível reservar até o último dia do mês seguinte ao atual (fórmula em Fórmulas). | Dono do produto, 2026-12-08 | automated |
| REQ-BOOK-011 | É possível reservar a partir da faixa em andamento, enquanto ela não terminou. Às 13:15, por exemplo, dá para reservar a partir das 13:00, mas não a partir das 12:30. Faixas que já terminaram não podem ser reservadas. | Dono do produto, 2026-12-10 | automated |
| REQ-BOOK-012 | Depois de confirmar, a reserva aparece na grade com o nome da pessoa e a tela mostra a confirmação. | Rascunho de discovery | automated |
| REQ-BOOK-013 | Quem fez a reserva a altera. Antes do início, pode mudar o dia, a sala, o início, o fim e o assunto, e o novo horário segue as regras de uma reserva nova (REQ-BOOK-006, 009, 010 e 011), sem conflitar com as faixas da própria reserva. Em andamento, pode mudar só o fim e o assunto: o novo fim fica entre o fim da faixa atual e o fim do horário de funcionamento, e as faixas acrescentadas precisam estar livres. Se a alteração for recusada, a reserva continua como estava; se for aceita, as faixas que deixaram de ser usadas ficam livres na hora. | Dono do produto, 2026-12-10 | automated |
| REQ-BOOK-014 | Quem fez a reserva cancela uma reserva que ainda não começou, depois de confirmar o cancelamento. O horário inteiro fica livre na hora. Se a reserva começar entre o pedido e a confirmação, o cancelamento não é feito: a pessoa recebe ERR-BOOK-013 quando ainda há faixas para liberar, ou ERR-BOOK-010 quando a reserva já está na sua última faixa. | Dono do produto, 2026-12-08 | automated |
| REQ-BOOK-015 | Cancelar uma reserva em andamento, depois de confirmar, muda o fim para o fim da faixa atual e libera as faixas seguintes. Uma reserva das 14:00 às 16:00 cancelada às 14:10, por exemplo, passa a ir das 14:00 às 14:30. Se a reserva já está na sua última faixa, a opção de cancelar não aparece. | Dono do produto, 2026-12-10 | automated |
| REQ-BOOK-016 | Reservas que já terminaram não podem ser alteradas nem canceladas, e as opções não aparecem. | Dono do produto, 2026-12-10 | automated |
| REQ-BOOK-017 | O colaborador não altera nem cancela a reserva de outra pessoa. As opções não aparecem nas reservas de outras pessoas, e a tentativa feita fora da tela é recusada com ERR-BOOK-007. | Dono do produto, 2026-12-10 | automated |
| REQ-BOOK-018 | Ao reservar, a pessoa recebe o e-mail "Reserva confirmada", com sala, data, horário e assunto. Sem assunto, o e-mail mostra o nome da pessoa no lugar do assunto. | Dono do produto, 2026-12-08 | automated |
| REQ-BOOK-019 | Ao alterar, a pessoa recebe o e-mail "Reserva alterada". O assunto do e-mail diz quais campos mudaram, e o corpo traz uma tabela só com os campos que mudaram (dia, sala, horário, assunto), com o valor de antes e o de depois. Formato em Mensagens. | Dono do produto, 2026-12-10 | automated |
| REQ-BOOK-020 | Ao cancelar uma reserva que não começou, a pessoa recebe o e-mail "Reserva cancelada", com sala, data, horário e assunto. Ao cancelar uma reserva em andamento, recebe o e-mail "Reserva encerrada", com a tabela de mudança do horário (antes e depois). Formato em Mensagens. | Dono do produto, 2026-12-08 e 2026-12-10 | automated |
| REQ-BOOK-021 | A reserva vale mesmo que o e-mail não saia: a pessoa vê a confirmação normal na tela, e a falha no envio não desfaz a reserva, a alteração nem o cancelamento. | Documento de sistema Plataforma, seção E-mail | automated |
| REQ-BOOK-022 | Na rede da empresa, a grade de uma semana aparece completa em até 2 segundos, e reservar, alterar e cancelar mostram o resultado em até 2 segundos, contados do clique até o resultado na tela, em 95% das vezes em cada mês. | Dono do produto, 2026-12-10 | metric |
| REQ-BOOK-023 | Só quem entrou no sistema vê a grade, os nomes e os assuntos das reservas. Quem não entrou é levado à entrada. | Critério de abuso (curioso de fora) | automated |
| REQ-BOOK-024 | Uma pessoa desativada perde o acesso: não vê a grade, não reserva, não altera e não cancela. Qualquer tentativa a leva à entrada, como em REQ-BOOK-023 (como a desativação acontece está em [Conta](conta.md)). | Critério de abuso (ex-colaborador) | automated |
| REQ-BOOK-025 | Uma reserva que ficou em uma sala desativada, em um dia que passou a ser feriado ou fora do horário de funcionamento depois que ele mudou continua aparecendo para todos na grade, com o aviso "Sala desativada", "Feriado: {nome do feriado}" ou "Fora do horário de funcionamento". Quando mais de um motivo vale, aparecem todos os avisos, nesta ordem: sala, feriado, horário. O aviso vale para a reserva inteira, mesmo quando só parte dela ficou fora do horário. Quem reservou pode cancelá-la (REQ-BOOK-014 e 015), mas não alterá-la: a opção de alterar não aparece, e a tentativa feita fora da tela recebe o erro do primeiro motivo, na mesma ordem: ERR-BOOK-005, 004 ou 006. Faixas livres nessas condições não aceitam reserva. | Dono do produto, 2026-12-10 | automated |
| REQ-BOOK-026 | A mesma pessoa pode ter reservas no mesmo horário em salas diferentes. | Dono do produto, 2026-12-10 | automated |
| REQ-BOOK-027 | Ao clicar no nome de uma sala na grade, o colaborador vê o nome, a descrição e as características da sala, cada uma como "{nome}: {valor}" e na ordem definida em [Salas](salas.md), e volta à grade, na mesma semana, ao fechar. O que não foi preenchido não aparece; sem descrição e sem características, mostra a mensagem "Sem detalhes cadastrados." Vale para toda sala que aparece na grade. | Dono do produto, 2026-12-11 | automated |

## Erros

As mensagens de cada erro estão em Mensagens. Depois de qualquer erro, exceto ERR-BOOK-014, a grade é recarregada e mostra a situação atual.

| ID | Quando acontece | Causa | Como resolver | Verificação |
|---|---|---|---|---|
| ERR-BOOK-001 | Ao reservar ou alterar | Outra reserva ocupa ao menos uma faixa do horário escolhido, às vezes feita segundos antes | Ver na grade quem ocupa o horário; escolher outro horário ou outra sala | automated |
| ERR-BOOK-002 | Ao reservar ou alterar | A primeira faixa escolhida terminou antes da confirmação | Escolher a faixa em andamento ou uma seguinte | automated |
| ERR-BOOK-003 | Ao reservar ou alterar | A data está além do último dia reservável (a grade não deixa escolher; acontece com a grade aberta na virada do mês ou com uma requisição feita fora da tela) | Reservar essa data a partir do primeiro dia do mês seguinte | automated |
| ERR-BOOK-004 | Ao reservar ou alterar | O dia é feriado (cadastrado depois que a grade foi aberta, ou reserva já existente em dia que virou feriado) | Escolher outro dia, ou cancelar a reserva existente | automated |
| ERR-BOOK-005 | Ao reservar ou alterar | A sala foi desativada | Escolher outra sala, ou cancelar a reserva existente | automated |
| ERR-BOOK-006 | Ao reservar ou alterar | O horário escolhido está fora do horário de funcionamento, que pode ter mudado depois que a grade foi aberta | Escolher um horário dentro do funcionamento, ou cancelar a reserva existente | automated |
| ERR-BOOK-007 | Ao alterar ou cancelar | A reserva é de outra pessoa (a tela não oferece a opção; acontece com uma requisição feita fora da tela) | Pedir a quem reservou | automated |
| ERR-BOOK-008 | Ao alterar ou cancelar | A reserva já foi cancelada, em outra aba ou pelo administrador | Nada a fazer | automated |
| ERR-BOOK-009 | Ao alterar ou cancelar | A reserva terminou depois que a grade foi aberta | Nada a fazer | automated |
| ERR-BOOK-010 | Ao cancelar uma reserva em andamento | A reserva entrou na última faixa depois que a grade foi aberta | Nada a fazer | automated |
| ERR-BOOK-011 | Ao reservar ou alterar | Início igual ou depois do fim, horários fora dos limites de faixa, dias diferentes ou assunto com mais de 100 caracteres (a tela não deixa escolher; acontece com uma requisição feita fora da tela) | Refazer pela grade | automated |
| ERR-BOOK-012 | Ao reservar, alterar ou cancelar | O sistema não conseguiu gravar a mudança; nada foi alterado | Tentar de novo; se continuar, avisar o administrador | automated |
| ERR-BOOK-013 | Ao confirmar o cancelamento de uma reserva que ainda não tinha começado | A reserva começou entre o pedido e a confirmação; nada foi cancelado | Confirmar de novo para encerrar a reunião no fim da faixa atual (REQ-BOOK-015), ou desistir | automated |
| ERR-BOOK-014 | Ao abrir a grade ou mudar de semana | O sistema não conseguiu carregar as reservas | Tentar de novo; se continuar, avisar o administrador | automated |
| ERR-BOOK-015 | Ao alterar uma reserva em andamento | A alteração muda o dia, a sala ou o início, o que só é possível antes do início (a reserva começou depois que a alteração foi aberta, ou a requisição foi feita fora da tela) | Mudar só o fim ou o assunto | automated |

## Mensagens

Formatos: {data} como 14/12/2026; {dia da semana} por extenso, como "segunda-feira"; horários como 14:00; {sala} é o nome cadastrado da sala, como "Azul".

| Quando | Mensagem |
|---|---|
| Grade sem salas (REQ-BOOK-001) | "Nenhuma sala disponível." |
| Sala sem descrição nem características (REQ-BOOK-027) | "Sem detalhes cadastrados." |
| Reserva confirmada (REQ-BOOK-012) | "Reserva confirmada: {sala}, {dia da semana}, {data}, das {início} às {fim}." |
| Reserva alterada (REQ-BOOK-013) | "Reserva alterada: {sala}, {dia da semana}, {data}, das {início} às {fim}." |
| Pedido de confirmação do cancelamento (REQ-BOOK-014) | "Cancelar a reserva de {sala} em {data}, das {início} às {fim}?" |
| Pedido de confirmação do cancelamento em andamento (REQ-BOOK-015) | "A reunião termina às {fim da faixa atual} e o horário das {fim da faixa atual} às {fim} fica livre. Confirmar?" |
| Reserva cancelada (REQ-BOOK-014) | "Reserva cancelada. O horário está livre." |
| Reserva em andamento encerrada (REQ-BOOK-015) | "Reserva encerrada às {novo fim}. O resto do horário está livre." |
| Erro ERR-BOOK-001 | "Esse horário já está reservado." |
| Erro ERR-BOOK-002 | "Esse horário já terminou." |
| Erro ERR-BOOK-003 | "Reservas só podem ser feitas até {último dia reservável, no formato de {data}}." |
| Erro ERR-BOOK-004 | "{data} é feriado: {nome do feriado}." |
| Erro ERR-BOOK-005 | "Essa sala não está mais disponível." |
| Erro ERR-BOOK-006 | "Esse horário está fora do horário de funcionamento." |
| Erro ERR-BOOK-007 | "Você só pode alterar ou cancelar as suas reservas." |
| Erro ERR-BOOK-008 | "Essa reserva não existe mais." |
| Erro ERR-BOOK-009 | "Essa reserva já terminou." |
| Erro ERR-BOOK-010 | "A reunião já está na última faixa: não há horário para liberar." |
| Erro ERR-BOOK-011 | "Não foi possível salvar a reserva com esses dados." |
| Erro ERR-BOOK-012 | "Não foi possível concluir. Tente de novo em instantes." |
| Erro ERR-BOOK-013 | "A reunião já começou: se cancelar agora, ela termina às {fim da faixa atual}. Confirmar?" |
| Erro ERR-BOOK-014 | "Não foi possível carregar a grade. Tente de novo em instantes." |
| Erro ERR-BOOK-015 | "A reunião já começou: só dá para mudar o fim e o assunto." |

E-mails (o restante do corpo segue o padrão de [E-mails do sistema](e-mails-do-sistema.md)):

| E-mail | Assunto do e-mail | Corpo |
|---|---|---|
| Reserva confirmada (REQ-BOOK-018) | "Reserva confirmada: {sala}, {data} {início}–{fim}" | Sala, data, horário ("{início} às {fim}") e assunto da reunião, ou o nome da pessoa quando não há assunto |
| Reserva alterada (REQ-BOOK-019) | "Reserva alterada: {campos alterados} ({sala}, {data})", com sala e data de depois da alteração; {campos alterados} lista em minúsculas, na ordem dia, sala, horário, assunto, os campos que mudaram, separados por vírgula e o último por "e", como "dia, horário e assunto" | "O que foi mudado:" e uma tabela Campo, Antes, Depois, com uma linha por campo que mudou, nesta ordem e com estes rótulos: Dia ({data}), Sala ({sala}), Horário ("{início} às {fim}"), Assunto (vazio aparece como "(sem assunto)"). Exemplo: "Horário \| 08:00 às 09:00 \| 15:00 às 16:00" |
| Reserva cancelada (REQ-BOOK-020) | "Reserva cancelada: {sala}, {data} {início}–{fim}" | Sala, data, horário e assunto da reserva cancelada, ou o nome da pessoa quando não há assunto |
| Reserva encerrada (REQ-BOOK-020) | "Reserva encerrada: {sala}, {data}, agora até {novo fim}" | "O que foi mudado:" e a tabela com a linha "Horário \| {início} às {fim} \| {início} às {novo fim}" |

## Fórmulas

Todas no fuso da empresa.

- Último dia reservável = último dia do mês seguinte ao mês de hoje. Em 2026-12-10, é 2027-01-31; em 2026-12-31, também 2027-01-31; em 2027-01-01, é 2027-02-28.
- Uma faixa pode ser reservada quando: fim da faixa (início + 30 min) > agora. Às 13:15, a faixa 13:00–13:30 pode (13:30 > 13:15) e a faixa 12:30–13:00 não pode (13:00 ≤ 13:15).
- Fim da faixa atual = início da faixa que contém agora + 30 min. Às 14:10, é 14:30.
- Novo fim ao cancelar uma reserva em andamento = fim da faixa atual. A opção existe só quando ele é menor que o fim da reserva.

## Fora de escopo

- Importar as reservas da planilha: o dono do produto decidiu que não é necessário.
- Reservas que se repetem toda semana: cada reserva é de um único dia.
- Lembrete antes da reunião.
- Limite de reservas por pessoa: o dono do produto decidiu deixar livre.
- Atualização automática da grade: reservas de outras pessoas aparecem ao recarregar a página ou depois de um erro; um conflito é sempre avisado por ERR-BOOK-001.
- Ver semanas que já passaram.
- Lista de "minhas reservas": as reservas da pessoa são vistas na grade.
- Convite de calendário e aviso aos participantes da reunião: só quem reservou recebe e-mail.
- Regras sobre o conteúdo do assunto, além do tamanho.
- Alterar ou cancelar reservas de outras pessoas, ou ver as canceladas: o colaborador não faz; o administrador vê as canceladas e cancela só as que ficaram em sala desativada, de pessoa desativada ou fora do calendário, em [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md).

## Checklist

| Item | Onde |
|---|---|
| Valores e limites | Faixas de 30 min e horário de funcionamento (Termos, REQ-BOOK-002); duração de 30 min ao dia inteiro (REQ-BOOK-006); assunto até 100 caracteres (REQ-BOOK-008); até o último dia do mês seguinte (REQ-BOOK-010); sem limite de reservas por pessoa (Fora de escopo) |
| Prazos com o que os conta | Quando acontece; Fórmulas; tudo no fuso da empresa |
| Mensagens | Mensagens |
| Fórmulas | Fórmulas |
| Saída e cancelamento de cada estado visível | Futura: alterar ou cancelar (REQ-BOOK-013, 014). Em andamento: alterar o fim ou o assunto, ou cancelar a partir da faixa atual (REQ-BOOK-013, 015). Terminada: sem ação (REQ-BOOK-016). Em sala desativada, feriado ou fora do horário: cancelar (REQ-BOOK-025) |
| Qualidade que o cliente percebe, com números | REQ-BOOK-022 (até 2 s); celular em [Acessar o sistema](acessar-o-sistema.md) |
| O que não pode acontecer | Ver a grade sem ter entrado (REQ-BOOK-023); reservar em nome de outra pessoa (REQ-BOOK-007); duas reservas na mesma faixa da mesma sala (REQ-BOOK-009); alterar ou cancelar a reserva de outra pessoa (REQ-BOOK-017); pessoa desativada mexer em reservas (REQ-BOOK-024); perder a reserva por falha no e-mail (REQ-BOOK-021) |
