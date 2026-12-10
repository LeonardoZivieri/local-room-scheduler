---
type: customer-artifact
title: Como reservar uma sala de reunião
description: Página de ajuda para o colaborador sobre ver a grade da semana, reservar uma sala, alterar e cancelar a própria reserva.
channel: knowledge_base
---

# Como reservar uma sala de reunião

As reservas de salas agora são feitas no sistema de agendamento, no lugar da planilha mensal. Você vê a mesma grade de antes (segunda a sexta, em faixas de meia hora), mas só você e o administrador podem alterar ou cancelar a sua reserva, e você recebe a confirmação por e-mail.

## Ver a grade da semana

Ao entrar, você vê a grade da semana atual: os dias de segunda a sexta, divididos em faixas de meia hora, para cada sala disponível. Cada faixa reservada mostra sempre o nome de quem reservou. Se a reserva tem assunto, ele aparece junto do nome, para você saber, por exemplo, que é uma reunião com cliente. Se não tem, a reserva mostra só o nome.
<!-- candidate REQ: a grade abre na semana atual, de segunda a sexta, em faixas de 30 minutos, para cada sala ativa -->
<!-- candidate REQ: cada faixa reservada mostra, para qualquer colaborador, o nome de quem reservou e, quando houver, o assunto da reunião; sem assunto, mostra só o nome (o nome faz as vezes de assunto) -->
<!-- candidate REQ: sábado e domingo não aparecem na grade -->

As salas funcionam no horário da empresa, hoje das 08:00 às 18:00: a primeira faixa começa às 08:00 e a última vai das 17:30 às 18:00. Uma sala pode ter um horário próprio, diferente do da empresa. Faixas fora do horário da sala não aparecem para reserva.
<!-- candidate REQ: a grade de cada sala mostra só as faixas dentro do horário de funcionamento daquela sala: o horário próprio da sala, quando houver (PRD Salas), ou o horário da empresa (PRD Calendário de funcionamento) -->

Nos feriados cadastrados pelo administrador, o dia aparece na grade com o nome do feriado e não aceita reservas.
<!-- candidate REQ: um dia cadastrado como feriado aparece na grade com o nome do feriado e nenhuma sala aceita reserva nele -->

Use as setas para ir à semana seguinte ou voltar até a semana atual. Você pode ver e reservar até o fim do mês seguinte ao atual: em dezembro, por exemplo, até o fim de janeiro. Semanas que já passaram não aparecem.
<!-- candidate REQ: o colaborador navega entre semanas, da semana atual até a semana que contém o último dia útil do mês seguinte; semanas anteriores à atual não são mostradas -->

Se outra pessoa reservar uma sala enquanto você está com a grade aberta, a reserva dela aparece quando você recarregar a página. Se você tentar reservar o mesmo horário antes disso, o sistema avisa que ele já está ocupado.
<!-- candidate REQ: a grade mostra as reservas do momento em que foi carregada; reservas de outras pessoas aparecem ao recarregar -->

## Reservar uma sala

1. Escolha a sala e o dia.
2. Selecione o horário de início e o de fim. A reserva pode ter qualquer duração em múltiplos de meia hora, dentro do mesmo dia e do horário da sala: de 30 minutos até o dia inteiro.
3. Se quiser, escreva o assunto da reunião, com até 100 caracteres. Todos que olham a grade veem o assunto. Se você deixar em branco, o assunto é o seu nome.
4. Confirme.
<!-- candidate REQ: o colaborador reserva uma sala ativa de um horário de início a um horário de fim, ambos em faixas de 30 minutos, dentro do mesmo dia e do horário de funcionamento da sala, sem duração máxima -->
<!-- candidate REQ: a reserva tem um assunto opcional de até 100 caracteres, visível a todos na grade; em branco, o assunto passa a ser o nome de quem reservou -->
<!-- candidate REQ: só é possível reservar se todas as faixas do horário escolhido estiverem livres -->
<!-- candidate REQ: só é possível reservar datas até o último dia do mês seguinte ao atual -->
<!-- candidate REQ: não há reservas que se repetem: cada reserva é de um único dia -->
<!-- candidate REQ: não há limite de reservas por pessoa -->

A reserva aparece na grade com o seu nome na hora, e você recebe um e-mail de confirmação com sala, dia, horário e assunto.
<!-- candidate REQ: depois de reservar, a reserva aparece na grade com o nome da pessoa e uma confirmação na tela -->
<!-- candidate REQ: a pessoa recebe e-mail de confirmação de reserva com sala, data, início, fim e assunto (formato em E-mails do sistema) -->

Você pode reservar a faixa que está acontecendo agora, desde que ela ainda não tenha terminado. Às 13:15, por exemplo, você pode reservar das 13:00 às 13:30, mas não das 12:30 às 13:00.
<!-- candidate REQ: é possível reservar a partir da faixa em andamento (cujo fim ainda não passou, no horário da empresa); faixas já terminadas não podem ser reservadas -->

## Alterar a sua reserva

Clique na sua reserva na grade e escolha **Alterar**. Você pode mudar o dia, a sala, o horário de início e fim e o assunto. As mesmas regras de uma reserva nova valem para o novo horário: ele precisa estar livre, dentro do horário da sala, até o fim do mês seguinte e não pode ter terminado. Com a reunião em andamento, você pode, por exemplo, estender o fim se as faixas seguintes estiverem livres.
<!-- candidate REQ: quem fez a reserva altera dia, sala, início, fim e assunto, sob as mesmas regras de uma reserva nova; o horário antigo fica livre na hora -->
<!-- candidate REQ: reservas que já terminaram não podem ser alteradas -->

Você recebe um e-mail confirmando a alteração, com a reserva antes e depois da mudança.
<!-- candidate REQ: a pessoa recebe e-mail de confirmação de alteração com sala, data, início, fim e assunto de antes e de depois -->

## Cancelar a sua reserva

Clique na sua reserva na grade e escolha **Cancelar reserva**. Confirme e o horário fica livre para outras pessoas na hora. Você recebe um e-mail confirmando o cancelamento.
<!-- candidate REQ: quem fez a reserva cancela uma reserva que ainda não começou; todo o horário fica livre imediatamente -->
<!-- candidate REQ: a pessoa recebe e-mail de confirmação de cancelamento -->

Se a reunião já começou, cancelar encerra a reserva no fim da faixa atual e libera o resto. Uma reserva das 14:00 às 16:00 cancelada às 14:10, por exemplo, passa a ir das 14:00 às 14:30, e o horário das 14:30 às 16:00 fica livre. Se a reunião já está na última faixa, não há o que liberar e a opção não aparece. Reservas que já terminaram não podem ser canceladas.
<!-- candidate REQ: cancelar uma reserva em andamento muda o fim para o fim da faixa atual e libera as faixas seguintes; na última faixa a opção de cancelar não aparece -->
<!-- candidate REQ: reservas que já terminaram não podem ser canceladas -->

## Quem pode mexer na sua reserva

Só você e o administrador podem alterar ou cancelar a sua reserva. Outras pessoas veem o seu nome e o assunto, mas não têm a opção de alterar nem de cancelar. Se o administrador cancelar uma reserva sua, você recebe um e-mail.
<!-- candidate REQ: o colaborador não consegue alterar nem cancelar a reserva de outra pessoa; as opções não aparecem e a tentativa é recusada -->
<!-- candidate REQ (PRD Gestão de reservas pelo administrador): o administrador altera ou cancela qualquer reserva; a pessoa recebe e-mail quando o administrador cancela -->

## Quando algo não dá certo

| O que você vê | Por que acontece | O que fazer |
|---|---|---|
| "Esse horário já foi reservado por outra pessoa." | Alguém reservou a sala em parte do horário que você escolheu, às vezes segundos antes de você confirmar | A grade é atualizada com a reserva da outra pessoa. Escolha outro horário ou outra sala |
| "Esse horário já terminou." | O horário escolhido acabou antes de você confirmar | Escolha a faixa atual ou uma seguinte |
| "Reservas só podem ser feitas até {último dia do mês seguinte}." | A data está além do mês seguinte ao atual | Volte no começo do próximo mês para reservar essa data |
| "Esse dia é feriado." | O administrador cadastrou o dia como feriado enquanto você reservava | Escolha outro dia |
| "Essa sala não está mais disponível." | O administrador desativou a sala enquanto você reservava | Escolha outra sala |
| "Essa reserva não existe mais." | A reserva que você tentou alterar ou cancelar já foi cancelada (por você em outra aba ou pelo administrador) | Nada a fazer: a grade é atualizada |
| "Não foi possível concluir. Tente de novo em instantes." | O sistema não conseguiu gravar a reserva | Tente de novo. Se continuar, avise o administrador |
| A reserva está na grade, mas o e-mail não chegou | O envio do e-mail falhou ou atrasou | A reserva vale mesmo sem o e-mail. Confira a grade; o administrador vê os envios que falharam |
<!-- candidate ERR: horário (ou parte dele) já reservado, inclusive por reserva simultânea -->
<!-- candidate ERR: horário escolhido já terminou -->
<!-- candidate ERR: data além do mês seguinte -->
<!-- candidate ERR: dia é feriado -->
<!-- candidate ERR: sala desativada entre abrir a grade e confirmar -->
<!-- candidate ERR: alterar ou cancelar reserva que já não existe -->
<!-- candidate ERR: alterar ou cancelar reserva de outra pessoa (requisição manipulada; na tela a opção não aparece) -->
<!-- candidate ERR: horário fora do funcionamento da sala, início depois do fim, horários fora de faixas de 30 minutos ou assunto com mais de 100 caracteres (requisição manipulada; na tela não dá para escolher) -->
