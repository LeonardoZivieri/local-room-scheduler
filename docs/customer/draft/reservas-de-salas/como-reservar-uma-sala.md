---
type: customer-artifact
title: Como reservar uma sala de reunião
description: Página de ajuda para o colaborador sobre ver a grade da semana, as visões do celular, reservar uma sala, alterar e cancelar a própria reserva.
channel: knowledge_base
---

# Como reservar uma sala de reunião

As reservas de salas agora são feitas no sistema de agendamento, no lugar da planilha mensal. Você vê a mesma grade de antes (segunda a sexta, em faixas de meia hora), mas só você pode alterar ou cancelar a sua reserva, e você recebe a confirmação por e-mail.

## Entrar

Não há senha. Digite o seu e-mail da empresa e clique em **Enviar código**: você recebe por e-mail um código de 6 dígitos, que vale por 10 minutos e só no navegador em que você pediu. Digite o código e pronto: você continua conectado nesse navegador por 30 dias depois do último uso. Se o código não chegar, confira a caixa de spam ou peça outro depois de 1 minuto. Na primeira vez, você confere o nome que vai aparecer nas suas reservas.
<!-- pdd: REQ-LOGIN-002 -->
<!-- pdd: REQ-LOGIN-003 -->
<!-- pdd: REQ-LOGIN-006 -->
<!-- pdd: REQ-ACC-005 -->
<!-- pdd: REQ-ACC-012 -->

## Ver a grade da semana

Ao entrar, você vê a grade da semana atual (no sábado e no domingo, a da semana seguinte): os dias de segunda a sexta, divididos em faixas de meia hora, para cada sala disponível. Cada faixa reservada mostra sempre o nome de quem reservou. Se a reserva tem assunto, ele aparece junto do nome, para você saber, por exemplo, que é uma reunião com cliente. Se não tem, a reserva mostra só o nome.
<!-- pdd: REQ-BOOK-001 -->
<!-- pdd: REQ-BOOK-004 -->

Para saber como é uma sala, clique no nome dela na grade: você vê a descrição e as características cadastradas pelo administrador, como quantas pessoas cabem ou se tem TV.
<!-- pdd: REQ-BOOK-027 -->

Só quem entrou no sistema vê a grade.
<!-- pdd: REQ-BOOK-023 -->

Todas as salas funcionam no horário da empresa, hoje das 08:00 às 18:00: a primeira faixa começa às 08:00 e a última vai das 17:30 às 18:00. Faixas fora desse horário não aparecem para reserva.
<!-- pdd: REQ-BOOK-002 -->

Nos feriados cadastrados pelo administrador, o dia aparece na grade com o nome do feriado e não aceita reservas.
<!-- pdd: REQ-BOOK-003 -->

Use as setas para ir à semana seguinte ou voltar até a semana atual. Você pode reservar até o último dia do mês seguinte ao atual: em dezembro, por exemplo, até 31 de janeiro. Na última semana, os dias depois dessa data aparecem com ⊘ e "Ainda não abre", e ainda não aceitam reserva. Semanas que já passaram não aparecem; na semana atual, os dias e horários que já passaram aparecem só para consulta.
<!-- pdd: REQ-BOOK-005 -->

Ao lado do nome de cada sala, em cada dia, um símbolo mostra quanto do dia já está reservado: ○ verde e "Livre" (menos de 60%), ◐ amarelo e "Movimentada" (de 60% a 80%), ● vermelho e "Quase cheia" (mais de 80%). Quando não sobra nenhum horário para reservar naquele dia, aparece ⊘ cinza com o motivo: "Ainda não abre" (depois do último dia em que dá para reservar), "Sala desativada", "Feriado: {nome do feriado}", "Encerrado" (o expediente do dia já acabou) ou "Lotada" (o que resta do dia já está todo reservado).
<!-- pdd: REQ-BOOK-031 -->

Se outra pessoa reservar uma sala enquanto você está com a grade aberta, a reserva dela aparece quando você recarregar a página. Se você tentar reservar o mesmo horário antes disso, o sistema avisa que ele já está ocupado e atualiza a grade.

## No celular

No celular, ou em qualquer tela estreita, a grade da semana não caberia. No lugar dela, você escolhe entre duas visões e pode alternar quando quiser; o sistema lembra a última que você usou.

- **Por dia** (a primeira vez abre nesta, em hoje): os dias seguem um abaixo do outro e, em cada dia, há um cartão para cada sala com o tempo livre, o maior intervalo livre e o símbolo de ocupação (nos cartões aparece só o símbolo). Para pular para uma data, use o calendário.
- **Por sala:** escolha a sala e veja um cartão por dia, com as mesmas informações.

Toque num cartão para abrir o dia daquela sala: as faixas de meia hora, de cima para baixo, com quem reservou cada uma. Dali você reserva, altera e cancela como na grade da semana.
<!-- pdd: REQ-BOOK-028 -->
<!-- pdd: REQ-BOOK-029 -->
<!-- pdd: REQ-BOOK-030 -->

Se a conexão cair bem na hora em que você reserva e você tentar de novo, não se preocupe: se a reserva já tinha sido feita igualzinha, o sistema só avisa "Essa reserva já existia e está confirmada", sem criar outra nem mandar outro e-mail.
<!-- pdd: REQ-BOOK-032 -->

## Reservar uma sala

1. Escolha a sala e o dia.
2. Selecione o horário de início e o de fim. A reserva pode ter qualquer duração em múltiplos de meia hora, dentro do mesmo dia e do horário de funcionamento: de 30 minutos até o dia inteiro.
3. Se quiser, escreva o assunto da reunião, com até 100 caracteres. Todos que olham a grade veem o assunto. Se você deixar em branco, a grade mostra só o seu nome.
4. Confirme.
<!-- pdd: REQ-BOOK-006 -->
<!-- pdd: REQ-BOOK-008 -->
<!-- pdd: REQ-BOOK-009 -->
<!-- pdd: REQ-BOOK-010 -->

A reserva fica sempre no seu nome. Você pode ter reservas no mesmo horário em salas diferentes.
<!-- pdd: REQ-BOOK-007 REQ-BOOK-026 -->

A reserva aparece na grade com o seu nome na hora, e você recebe um e-mail de confirmação com sala, dia, horário e assunto.
<!-- pdd: REQ-BOOK-012 -->
<!-- pdd: REQ-BOOK-018 -->

Você pode reservar a faixa que está acontecendo agora, desde que ela ainda não tenha terminado. Às 13:15, por exemplo, você pode reservar das 13:00 às 13:30, mas não das 12:30 às 13:00.
<!-- pdd: REQ-BOOK-011 -->

## Alterar a sua reserva

Clique na sua reserva na grade e escolha **Alterar**. Antes da reunião começar, você pode mudar o dia, a sala, o horário de início e fim e o assunto. As mesmas regras de uma reserva nova valem para o novo horário: ele precisa estar livre, dentro do horário de funcionamento, até o fim do mês seguinte e não pode ter terminado.

Com a reunião em andamento, você pode mudar só o fim e o assunto: estender o fim, se as faixas seguintes estiverem livres, ou encurtá-lo até o fim da faixa atual.
<!-- pdd: REQ-BOOK-013 -->
<!-- pdd: REQ-BOOK-016 -->

Você recebe um e-mail "Reserva alterada" que diz no assunto o que mudou e traz, em "O que foi mudado:", uma tabela só com o que mudou, com o antes e o depois. Por exemplo:

| Campo | Antes | Depois |
|---|---|---|
| Horário | 08:00 às 09:00 | 15:00 às 16:00 |
<!-- pdd: REQ-BOOK-019 -->

## Cancelar a sua reserva

Clique na sua reserva na grade e escolha **Cancelar reserva**. Confirme e o horário fica livre para outras pessoas na hora. Você recebe um e-mail confirmando o cancelamento. Se a reunião começar enquanto você confirma, o sistema avisa e pede que você confirme de novo, agora para encerrar a reunião no fim da faixa atual.
<!-- pdd: REQ-BOOK-014 -->
<!-- pdd: REQ-BOOK-020 -->

Se a reunião já começou, cancelar encerra a reserva no fim da faixa atual e libera o resto. Uma reserva das 14:00 às 16:00 cancelada às 14:10, por exemplo, passa a ir das 14:00 às 14:30, e o horário das 14:30 às 16:00 fica livre. Se a reunião já está na última faixa, não há o que liberar e a opção não aparece. Você recebe o e-mail "Reserva encerrada" com o horário antes e depois. Reservas que já terminaram não podem ser alteradas nem canceladas.
<!-- pdd: REQ-BOOK-015 -->
<!-- pdd: REQ-BOOK-016 -->

## Quem pode mexer na sua reserva

Só você pode alterar ou cancelar a sua reserva. Outras pessoas veem o seu nome e o assunto, mas não têm a opção de alterar nem de cancelar. O administrador só cancela uma reserva sua quando ela ficou em uma sala desativada ou fora do calendário (veja a seção seguinte); nesse caso você recebe um e-mail com o que aconteceu e, se ele escreveu, o motivo.
<!-- pdd: REQ-BOOK-017 -->
<!-- pdd: REQ-BKADM-006 -->
<!-- pdd: REQ-BKADM-010 -->

## Quando a sala, o dia ou o horário deixam de valer

Se o administrador desativar a sala, cadastrar o dia como feriado ou mudar o horário de funcionamento depois que você reservou, a sua reserva continua na grade, com o aviso "Sala desativada", "Feriado: {nome do feriado}" ou "Fora do horário de funcionamento" (ou mais de um, quando vários valem). Você pode cancelá-la, mas não alterá-la: para mudar, cancele e faça uma reserva nova em outra sala ou horário. O administrador também pode cancelá-la (ou, se a reunião já começou, encerrá-la no fim da faixa atual); você recebe um e-mail quando isso acontece.
<!-- pdd: REQ-BOOK-025 -->
<!-- pdd: REQ-BKADM-007 -->

## Os e-mails que você recebe

Os e-mails saem do sistema em até 1 minuto, sempre do mesmo remetente, e só tratam das suas reservas. Responder a eles não adianta, porque ninguém lê as respostas: em caso de dúvida, procure um administrador. O link "Abrir a grade" leva à semana da reserva, depois que você entra.
<!-- pdd: REQ-MAIL-002 -->
<!-- pdd: REQ-MAIL-003 -->
<!-- pdd: REQ-MAIL-006 -->
<!-- pdd: REQ-MAIL-007 -->

Se não quiser receber as confirmações do que você mesmo faz, desligue cada uma em **Minha conta** > **E-mails**: "Reserva confirmada", "Reserva alterada" e "Reserva cancelada ou encerrada". Os avisos de feriado, de mudança de horário e de cancelamento pelo administrador sempre chegam.
<!-- pdd: REQ-MAIL-010 -->
<!-- pdd: REQ-MAIL-011 -->

## Quando algo não dá certo

| O que você vê | Por que acontece | O que fazer |
|---|---|---|
| "Esse horário já está reservado." | Já existe uma reserva em parte do horário que você escolheu, às vezes feita segundos antes de você confirmar | A grade é atualizada e mostra quem ocupa o horário. Escolha outro horário ou outra sala |
| "Esse horário já terminou." | O horário escolhido acabou antes de você confirmar | Escolha a faixa em andamento ou uma seguinte |
| "Reservas só podem ser feitas até {último dia do mês seguinte}." | A data está além do mês seguinte ao atual (por exemplo, a grade ficou aberta na virada do mês) | Reserve essa data a partir do primeiro dia do mês anterior ao dela: para 15 de março, a partir de 1º de fevereiro |
| "{data} é feriado: {nome do feriado}." | O administrador cadastrou o dia como feriado depois que você abriu a grade | Escolha outro dia. Se a reserva já existia, você pode cancelá-la |
| "Essa sala não está mais disponível." | O administrador desativou ou excluiu a sala depois que você abriu a grade | Escolha outra sala. Se a reserva já existia, você pode cancelá-la |
| "Esse horário está fora do horário de funcionamento." | O horário de funcionamento mudou depois que você abriu a grade | Escolha um horário dentro do funcionamento. Se a reserva já existia, você pode cancelá-la |
| "Você só pode alterar ou cancelar as suas reservas." | A reserva é de outra pessoa | Peça a quem reservou |
| "Essa reserva não está mais na grade: foi cancelada ou a sala foi excluída." | A reserva que você tentou alterar já foi cancelada por você em outra aba, ou a que você tentou alterar ou cancelar foi cancelada pelo administrador ou saiu com a exclusão da sala | Nada a fazer: a grade é atualizada |
| "Essa reserva já terminou." | A reserva terminou depois que você abriu a grade | Nada a fazer |
| "A reunião já está na última faixa: não há horário para liberar." | A reunião entrou na última faixa depois que você abriu a grade | Nada a fazer |
| "A reunião já começou: se cancelar agora, ela termina às {fim da faixa atual}. Confirmar?" | A reunião começou enquanto você confirmava o cancelamento; nada foi cancelado | Confirme de novo para encerrar no fim da faixa atual, ou desista |
| "A reunião já começou: só dá para mudar o fim e o assunto." | A reunião começou enquanto você alterava o dia, a sala ou o início | Mude só o fim ou o assunto |
| "Não foi possível carregar. Tente de novo em instantes." | O sistema não conseguiu carregar as reservas | Tente de novo. Se continuar, avise o administrador |
| "Não foi possível concluir. Tente de novo em instantes." | O sistema não conseguiu gravar a mudança; nada foi alterado | Tente de novo. Se continuar, avise o administrador |
| A reserva está na grade, mas o e-mail não chegou | O envio do e-mail falhou ou atrasou, ou você desligou essa confirmação em Minha conta | A reserva vale mesmo sem o e-mail: você viu a confirmação na tela. Confira a grade e as suas opções em Minha conta > E-mails; o administrador vê os envios que falharam |
<!-- pdd: ERR-BOOK-001 -->
<!-- pdd: ERR-BOOK-002 -->
<!-- pdd: ERR-BOOK-003 -->
<!-- pdd: ERR-BOOK-004 -->
<!-- pdd: ERR-BOOK-005 -->
<!-- pdd: ERR-BOOK-008 ERR-BOOK-009 ERR-BOOK-010 ERR-BOOK-012 -->
<!-- pdd: ERR-BOOK-007 -->
<!-- pdd: ERR-BOOK-006 ERR-BOOK-011 -->
<!-- pdd: ERR-BOOK-013 ERR-BOOK-014 ERR-BOOK-015 REQ-BOOK-021 -->
