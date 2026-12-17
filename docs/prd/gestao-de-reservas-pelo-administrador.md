---
id: PRD-BKADM
type: prd
title: Gestão de reservas pelo administrador
description: "Como o administrador vê e filtra todas as reservas, inclusive passadas e canceladas, e por pessoa, encontra as que ficaram em sala ou de pessoa desativada ou fora do calendário e as cancela, uma a uma ou em lote, com e-mail para quem reservou e registro de quem cancelou."
prefix: BKADM
audience: administrador
version: 1.3.0
status: approved
owner: Product
---

# Gestão de reservas pelo administrador

## Problema

Na planilha ninguém tem uma visão de todas as reservas nem das reservas de uma pessoa: é preciso percorrer aba por aba. Reservas de salas que deixaram de existir e de pessoas que saíram da empresa continuam ocupando horários até alguém perceber e apagar à mão. Quando um nome some da planilha, não fica registrado quem o apagou nem por quê.

No sistema, desativar uma sala ou uma pessoa e mudar o calendário não cancelam reservas ([Salas](salas.md), [Conta](conta.md), [Calendário de funcionamento](calendario-de-funcionamento.md)): falta ao administrador um lugar para achar essas reservas, liberar os horários que elas prendem e ver o que foi cancelado, por quem e por quê.

Evidência: relatos do dono do produto em 2026-12-08 sobre o processo atual com a planilha e em 2026-12-12 sobre o que o administrador precisa. Não há link: a fonte é o relato do dono do produto. Rascunho de discovery: [Como reservar uma sala de reunião](../customer/draft/reservas-de-salas/como-reservar-uma-sala.md).

## Público e escopo

Quem age e decide é o administrador, no navegador do computador; no celular, as telas de administrador funcionam com as regras de REQ-ACCESS-004, e as canceladas na grade seguem REQ-BKADM-012. Este PRD cobre a gestão das reservas de todos:

- ver todas as reservas, passadas e por acontecer, e filtrar por período, sala, pessoa, só as inconsistentes e as canceladas;
- cancelar as reservas inconsistentes (de sala desativada, de pessoa desativada ou excluída, ou fora do calendário), uma a uma ou várias de uma vez;
- o registro de cada cancelamento: quem cancelou, quando e por quê;
- ver na grade de reservas as reservas canceladas de cada dia.

E-mails que este PRD envia, seguindo [E-mails do sistema](e-mails-do-sistema.md): aviso a quem reservou de que o administrador cancelou ou encerrou reservas suas.

Efeitos em outros PRDs:

- o colaborador ativo tem uma reserva sua cancelada ou encerrada pelo administrador só quando ela tem um aviso de sala ou de calendário (REQ-BKADM-004 e 006), e recebe um e-mail (REQ-BKADM-010); na grade, a reserva cancelada some e a encerrada fica com o novo fim, como quando ele mesmo cancela (REQ-BKADM-007);
- na grade de [Reservas de salas](reservas-de-salas.md), só administradores veem as reservas canceladas de cada dia (REQ-BKADM-012); para o colaborador a grade não muda;
- [Pessoas](pessoas.md) abre esta tela já filtrada pela pessoa (REQ-PPL-005), e [Salas](salas.md), já filtrada pela sala (REQ-ROOM-002); [Salas](salas.md) e [Pessoas](pessoas.md) mandam o administrador cancelar aqui as reservas futuras antes de excluir uma sala ou uma conta (REQ-ROOM-012, REQ-PPL-010).

Termos:

- **Faixa**, **fuso da empresa** e **horário de funcionamento:** como definidos em [Reservas de salas](reservas-de-salas.md). **Reserva por acontecer** e **reserva futura:** como definidas em [Salas](salas.md). **Reserva fora do calendário:** como definida em [Calendário de funcionamento](calendario-de-funcionamento.md). "Agora" e "hoje" são sempre no fuso da empresa.
- **Aviso:** motivo pelo qual uma reserva não está como deveria, listado em REQ-BKADM-004.
- **Reserva inconsistente:** reserva por acontecer, não cancelada, com ao menos um aviso.
- **Reserva cancelável pelo administrador:** reserva inconsistente que ainda libera horário: futura, ou em andamento e fora da sua última faixa.
- **Encerrar:** cancelar uma reserva em andamento; o fim passa ao fim da faixa atual (REQ-BOOK-015). Uma reserva encerrada não é uma reserva cancelada: continua na lista e na grade, com o novo fim, e a situação dela segue o horário ("Em andamento" ou "Terminada").
- **{pessoa}:** como definido em [Pessoas](pessoas.md): nome e e-mail entre parênteses. De uma pessoa excluída, só o nome que ela tinha.

Já decidido em outros PRDs:

- desativar uma sala não cancela as reservas dela nem avisa quem reservou: elas ficam na grade com aviso até o administrador decidir aqui ([Salas](salas.md), REQ-ROOM-009);
- para excluir uma sala, o administrador antes cancela aqui as reservas futuras dela e espera a que está em andamento terminar (REQ-ROOM-012); as reservas de uma sala excluída continuam guardadas com o nome dela (REQ-ROOM-013);
- reservas fora do calendário não são canceladas automaticamente (REQ-CAL-010);
- desativar uma pessoa não cancela as reservas dela: elas ficam na grade com o nome dela, sem aviso, até o administrador decidir aqui (REQ-ACC-017);
- uma pessoa desativada não recebe nenhum e-mail do sistema, inclusive sobre as reservas dela (REQ-ACC-016);
- para excluir uma pessoa, o administrador antes cancela aqui as reservas futuras dela (REQ-ACC-015); as reservas de uma pessoa excluída continuam com o nome que ela tinha (REQ-ACC-019);
- [Pessoas](pessoas.md) mostra quantas reservas por acontecer cada pessoa tem e abre esta tela já filtrada pela pessoa, pela opção "Ver reservas", inclusive para pessoas desativadas (REQ-PPL-005).

## Quando acontece

Tudo no fuso da empresa.

| Gatilho | O que acontece | Contado a partir de |
|---|---|---|
| O administrador abre a tela ou muda um filtro | A lista mostra as reservas como estão naquele momento | Momento em que a lista é carregada |
| O administrador confirma um cancelamento, de uma reserva ou em lote | Cada reserva é cancelada ou encerrada conforme a situação dela naquele momento, e os horários ficam livres na hora | Momento em que confirma |
| Um cancelamento do administrador atinge reservas de uma pessoa ativa | Ela recebe um e-mail no prazo de [E-mails do sistema](e-mails-do-sistema.md) | Momento em que o administrador confirma |
| Alguém cancela ou encerra uma reserva, aqui ou na grade | O cancelamento fica registrado, com quem, quando e o motivo | Momento do cancelamento |

Situações da reserva que o administrador vê, com as ações dele:

```mermaid
stateDiagram-v2
    [*] --> Futura: reservar
    Futura --> Cancelada: quem reservou cancela, ou administrador cancela se inconsistente
    Futura --> EmAndamento: chega o início
    EmAndamento --> EmAndamento: quem reservou encerra, ou administrador encerra se inconsistente
    EmAndamento --> Terminada: chega o fim
    Cancelada --> [*]
    Terminada --> [*]
```

## Requisitos

| ID | Requisito | Fonte | Verificação |
|---|---|---|---|
| REQ-BKADM-001 | Só o administrador vê Gestão de reservas, faz as ações dela e vê as canceladas na grade (REQ-BKADM-012). O colaborador não tem acesso a essa tela. Quem não entrou é levado à entrada (REQ-ACC-011); uma ação pedida com a sessão terminada não grava nada (REQ-ACC-013); e quem deixou de ser administrador perde o acesso na primeira ação depois disso (REQ-ACC-009). | Dono do produto, 2026-12-12 | automated |
| REQ-BKADM-002 | O administrador vê a lista das reservas que passam pelos filtros (REQ-BKADM-003), em ordem de data e início e, no mesmo horário, do nome da sala, na ordem de nomes da grade (REQ-BOOK-001), e por fim pela ordem em que as reservas foram feitas. Cada linha mostra a data ({dia da semana}, {data}), o horário ("{início} às {fim}"), a sala, a pessoa que reservou ({pessoa}), o assunto ("(sem assunto)" quando vazio), a situação ("Futura", "Em andamento", "Terminada" ou "Cancelada"), os avisos (REQ-BKADM-004) e, quando houver, o registro de cancelamento (REQ-BKADM-005). A sala e a pessoa aparecem com o nome atual; uma sala excluída aparece como "{nome} (excluída em {data da exclusão})", com o nome que tinha ao ser excluída, para não ser confundida com uma sala nova de mesmo nome; uma pessoa excluída, com o nome que tinha. A lista mostra no máximo 500 reservas, as primeiras na ordem: com mais, mostra a mensagem de excesso, com o total. Sem nenhuma, mostra "Nenhuma reserva encontrada.". Os dados são os do momento em que a lista foi carregada; depois de cada cancelamento confirmado, de uma reserva ou em lote, mesmo que todas tenham sido puladas, a lista é recarregada com os mesmos filtros. | Dono do produto, 2026-12-12 | automated |
| REQ-BKADM-003 | A lista tem estes filtros, que se combinam (a reserva precisa passar por todos): período, pela data da reserva (também para as canceladas), com data inicial e final, as duas inclusivas e opcionais, qualquer data, inclusive passada (sem data inicial, desde a reserva mais antiga; sem data final, até a mais distante; padrão: de hoje, sem data final); sala, uma só, ativa, desativada ou excluída: as ativas e desativadas na ordem de nomes da grade (REQ-BOOK-001), depois as excluídas, como "{nome} (excluída em {data da exclusão})", da exclusão mais recente para a mais antiga; duas excluídas com o mesmo nome na mesma data mostram também a hora: "{nome} (excluída em {data da exclusão} às {hora})" (padrão: todas); pessoa, uma conta ativa ou desativada, procurada pelo nome ou pelo e-mail como em REQ-PPL-003, com "Nenhuma pessoa encontrada." quando nenhuma corresponde, e a escolhida aparece no filtro como {pessoa} (padrão: todas); "Só inconsistentes" (padrão: desligado); "Mostrar canceladas" (padrão: desligado, e as canceladas não aparecem; ligado, as canceladas aparecem junto com as outras reservas). Reservas encerradas aparecem sempre, com qualquer valor de "Mostrar canceladas". Como uma reserva cancelada nunca é inconsistente, com "Só inconsistentes" ligado as canceladas não aparecem. Mudar um filtro recarrega a lista. Aberta por "Ver reservas" em [Pessoas](pessoas.md), a tela vem com a pessoa escolhida e os outros filtros no padrão; nela aparecem também as reservas de hoje que já terminaram, que Pessoas não conta (REQ-PPL-005). Aberta por "Ver reservas" em [Salas](salas.md), vem com a sala escolhida e os outros filtros no padrão (REQ-ROOM-002). Uma pessoa excluída não pode ser escolhida no filtro: as reservas dela aparecem sem filtro de pessoa, com o nome que ela tinha; se a pessoa escolhida é excluída com a tela aberta, a próxima carga da lista tira a pessoa do filtro e mostra as reservas sem filtro de pessoa. | Dono do produto, 2026-12-12 | automated |
| REQ-BKADM-004 | Uma reserva por acontecer e não cancelada mostra cada aviso que vale para ela, nesta ordem: "Sala desativada", "Pessoa desativada", "Pessoa excluída", "Feriado: {nome do feriado}" e "Fora do horário de funcionamento" (os dois últimos quando ela está fora do calendário, como em REQ-BOOK-025). Reservas terminadas e canceladas não mostram avisos nesta tela, nem quando o calendário muda depois que terminaram (na grade, REQ-BOOK-025 continua valendo). "Só inconsistentes" deixa na lista só as reservas com ao menos um aviso. Os avisos de pessoa só aparecem nesta tela: na grade, a reserva de uma pessoa desativada ou excluída continua sem aviso para todos, inclusive para administradores (REQ-ACC-017). | Dono do produto, 2026-12-12 | automated |
| REQ-BKADM-005 | Todo cancelamento fica registrado, feito por quem reservou na grade (REQ-BOOK-014 e 015, inclusive o encerramento por alteração de REQ-BOOK-013) ou por um administrador aqui. Uma reserva cancelada mostra a situação "Cancelada" e "Cancelada por {nome} em {data} às {hora}."; uma reserva encerrada mostra o novo fim no horário e "Encerrada às {novo fim} por {nome} em {data} às {hora}. Fim original: {fim}.", em que {fim} é o fim que a reserva tinha logo antes deste encerramento, inclusive o de uma extensão. Quando o administrador escreveu um motivo, aparece também "Motivo: {motivo}". {nome} é o nome atual de quem cancelou, ou o que tinha ao ser excluído; ele nunca está vazio, porque quem não confirmou o nome não tem reservas (REQ-ACC-005). Quando quem reservou estende depois uma reserva encerrada (REQ-BOOK-013), o registro desse encerramento deixa de aparecer, porque a reserva não está mais encerrada; um novo encerramento mostra um registro novo. Fora isso, nenhuma tela muda nem apaga o registro, e uma reserva cancelada não pode ser restaurada. Alterações de dia, sala, horário ou assunto não são registradas. | Dono do produto, 2026-12-12 | automated |
| REQ-BKADM-006 | O administrador só cancela reservas canceláveis pelo administrador (Termos), de qualquer pessoa, inclusive as próprias. A opção de cancelar e a marcação para o lote só aparecem nessas reservas. Uma reserva sem aviso continua só de quem reservou: o administrador não a cancela nem a altera. | Dono do produto, 2026-12-12 | automated |
| REQ-BKADM-007 | O administrador cancela uma reserva depois de confirmar, e pode escrever um motivo (REQ-BKADM-008). O pedido de confirmação diz o que vai acontecer. Ao desistir, nada muda. Ao confirmar, vale a situação da reserva naquele momento: uma reserva que não começou é cancelada e o horário inteiro fica livre; uma em andamento é encerrada, e as faixas seguintes ficam livres. Se a reserva começou entre o pedido e a confirmação, ela é encerrada sem novo pedido, diferente do que acontece com quem reservou (REQ-BOOK-014), porque o administrador só libera horário de reservas com aviso; a mensagem de resultado diz o novo fim. Quem abrir ou recarregar a grade já vê a mudança. | Dono do produto, 2026-12-12; REQ-BOOK-014 e 015 | automated |
| REQ-BKADM-008 | O motivo é opcional, em uma linha só, com até 200 caracteres, contados como em REQ-ACCESS-012, sem os espaços do começo e do fim, que são removidos; um motivo só com espaços conta como sem motivo. Junto do campo, sempre visível, o administrador vê o aviso de que o motivo vai no e-mail para quem reservou e fica visível para os administradores. | Dono do produto, 2026-12-12 | automated |
| REQ-BKADM-009 | O administrador marca reservas canceláveis na lista, uma a uma ou com "Marcar todas", que só aparece quando a lista tem ao menos uma reserva cancelável e marca as canceláveis entre as reservas mostradas na lista (no máximo 500, REQ-BKADM-002), e não as que ficaram de fora, e cancela as marcadas de uma vez, com "Cancelar marcadas", que fica desativado sem nenhuma marcada. Com todas as canceláveis mostradas marcadas, "Marcar todas" vira "Desmarcar todas". Num pedido feito fora da tela, uma reserva repetida conta uma vez, e uma que não existe é pulada. O pedido de confirmação diz quantas reservas e de quantas pessoas, e aceita um motivo, o mesmo para todas. Ao desistir, nada muda e as marcações continuam. Ao confirmar, cada reserva segue REQ-BKADM-007 com a situação dela naquele momento; as que deixaram de ser canceláveis (já canceladas, terminadas, na última faixa ou sem aviso) são puladas sem erro, e a mensagem de resultado diz quantas foram canceladas, encerradas e puladas. Mudar um filtro ou recarregar a lista desfaz as marcações. | Dono do produto, 2026-12-12 | automated |
| REQ-BKADM-010 | Depois de cada cancelamento do administrador, de uma reserva ou em lote, cada pessoa ativa que teve reservas canceladas ou encerradas recebe um único e-mail com todas as dela daquela vez, o que aconteceu com cada uma e o motivo, se houver; formato em Mensagens. Vale também quando a reserva é do próprio administrador. Pessoa desativada ou excluída não recebe (REQ-ACC-016). O e-mail de cancelamento de REQ-BOOK-020 não é enviado nesses casos. Este e-mail não é uma confirmação: sai mesmo que a pessoa tenha desligado "Reserva cancelada ou encerrada" (REQ-MAIL-011). | Dono do produto, 2026-12-12 | automated |
| REQ-BKADM-011 | O cancelamento vale mesmo que o e-mail não saia: o administrador vê o resultado normal na tela, e a falha no envio não desfaz nada. Se o sistema desiste do envio, ele passa para [Envios de e-mail que falharam](envios-de-e-mail-que-falharam.md) (REQ-MAIL-007). | Documento de sistema Plataforma, seção E-mail | automated |
| REQ-BKADM-012 | Na grade de [Reservas de salas](reservas-de-salas.md), o administrador vê em cada dia que tem reservas canceladas a opção "Canceladas ({n})", com o número do momento em que a grade foi carregada (na visão Por dia, do momento em que aquele dia foi carregado). A lista que ela abre mostra as canceladas do momento em que é aberta, que podem ser mais ou menos que {n}. Ela mostra as reservas daquele dia canceladas por inteiro, por quem reservou ou por um administrador, de todas as salas que não foram excluídas (REQ-ROOM-013), em ordem de início e, no mesmo horário, do nome da sala (REQ-BOOK-001) e da ordem em que as reservas foram feitas. Cada uma mostra a sala, o horário, o nome de quem reservou, o assunto ("(sem assunto)" quando vazio) e o registro de REQ-BKADM-005, com o motivo. Reservas encerradas não entram: continuam na grade com o novo fim. Fechar volta à grade na mesma semana. Sem reservas canceladas no dia, a opção não aparece. O colaborador não vê a opção. Abaixo de 768 pixels, a opção aparece no cabeçalho de cada dia da visão Por dia (REQ-BOOK-029), e não na visão Por sala nem no dia da sala. | Dono do produto, 2026-12-12 | automated |
| REQ-BKADM-013 | Quando dois cancelamentos da mesma reserva chegam ao mesmo tempo (dois administradores, ou um administrador e quem reservou), só um vale, e quem perde vê o erro da própria tela. Se a reserva não tinha começado, ela fica cancelada: o administrador que perde recebe ERR-BKADM-005, e quem reservou, na grade, ERR-BOOK-008. Se a reserva estava em andamento, ela fica encerrada e já está na última faixa: o administrador que perde recebe ERR-BKADM-006, e quem reservou, ERR-BOOK-010. No lote, a reserva é pulada. O registro e o e-mail mostram só o cancelamento que valeu. A repetição do mesmo pedido pelo mesmo administrador (REQ-ACCESS-011), de uma reserva ou do lote, não é um segundo cancelamento: ele vê a mesma mensagem de resultado da primeira vez, sem erro, e nenhum e-mail sai de novo. | Dono do produto, 2026-12-12 | automated |

## Erros

As mensagens de cada erro estão em Mensagens. Em todos os erros, nada é cancelado nem gravado. Quando mais de um erro vale para o mesmo cancelamento, vale o primeiro nesta ordem, que segue REQ-ACCESS-013: ERR-BKADM-001 (não é administrador), ERR-BKADM-007 (motivo longo), ERR-BKADM-005 (já cancelada), ERR-BKADM-006 (sem horário para liberar), ERR-BKADM-004 (sem aviso) e ERR-BKADM-008 (falha ao gravar); ERR-BKADM-009 (reserva que não existe) vem logo depois de ERR-BKADM-001. Uma reserva cancelada continua existindo, com o registro: ERR-BKADM-005 é um erro da ação, e não de item que não existe mais.

O que a tela mostra depois de cada erro:

- ERR-BKADM-001: só a mensagem e "Voltar à grade", sem a lista (REQ-ACCESS-013); na grade, ao abrir as canceladas, a mensagem aparece sobre a grade, que continua como estava;
- ERR-BKADM-002: a mensagem e o botão "Tentar de novo";
- ERR-BKADM-003: a mensagem; a lista continua como estava, até o período ser corrigido;
- ERR-BKADM-007 e ERR-BKADM-008: o pedido de confirmação continua aberto, com o motivo digitado;
- os outros: a lista é recarregada com os mesmos filtros e mostra a situação atual.

| ID | Quando acontece | Causa | Como resolver | Verificação |
|---|---|---|---|---|
| ERR-BKADM-001 | Ao abrir a tela, abrir as canceladas na grade ou mandar um pedido sem ser administrador | A pessoa não é administrador (a tela não aparece para o colaborador; acontece com o endereço digitado, uma requisição feita fora da tela ou quem saiu da lista de administradores com a tela aberta) | Pedir a um administrador | automated |
| ERR-BKADM-002 | Ao abrir a tela, mudar um filtro, abrir as canceladas na grade ou recarregar a lista depois de um cancelamento (a mensagem de resultado do cancelamento continua) | O sistema não conseguiu carregar as reservas | Tentar de novo; se continuar, avisar quem mantém o sistema | automated |
| ERR-BKADM-003 | Ao mudar o período | A data inicial é depois da final | Escolher uma data inicial igual ou anterior à final | automated |
| ERR-BKADM-004 | Ao confirmar o cancelamento de uma reserva | A reserva não tem mais aviso (a sala ou a pessoa foi reativada, ou o calendário mudou, depois que a lista foi carregada), ou o pedido foi feito fora da tela para uma reserva sem aviso | Nada a fazer: só quem reservou pode cancelá-la | automated |
| ERR-BKADM-005 | Ao confirmar o cancelamento de uma reserva | A reserva já foi cancelada, por quem reservou ou por outro administrador, às vezes segundos antes (REQ-BKADM-013); a repetição do próprio pedido não recebe este erro (REQ-BKADM-013) | Nada a fazer; a lista é atualizada | automated |
| ERR-BKADM-006 | Ao confirmar o cancelamento de uma reserva | A reserva terminou ou entrou na última faixa depois que a lista foi carregada, ou foi encerrada por quem reservou ou por outro administrador (REQ-BKADM-013): não há horário para liberar; a repetição do próprio pedido não recebe este erro (REQ-BKADM-013) | Nada a fazer | automated |
| ERR-BKADM-007 | Ao confirmar um cancelamento | O motivo tem mais de 200 caracteres ou quebra de linha (a tela não deixa digitar; acontece com uma requisição feita fora da tela) | Encurtar o motivo | automated |
| ERR-BKADM-008 | Ao confirmar um cancelamento, de uma reserva ou em lote | O sistema não conseguiu gravar; nenhuma reserva foi cancelada | Tentar de novo; se continuar, avisar quem mantém o sistema | automated |
| ERR-BKADM-009 | Ao confirmar o cancelamento de uma reserva | A reserva não existe, ou é de uma sala excluída (acontece com um pedido feito fora da tela) | Nada a fazer; a lista é atualizada | automated |

## Mensagens

Formatos como em [Reservas de salas](reservas-de-salas.md): {data} como 14/12/2026, {dia da semana} por extenso, horários como 14:00, {sala} é o nome da sala. {pessoa} está em Termos. Quando um número é 1, a mensagem usa o singular indicado entre colchetes; nas mensagens de resultado, as partes com número 0 não aparecem.

| Quando | Mensagem |
|---|---|
| Lista vazia (REQ-BKADM-002) | "Nenhuma reserva encontrada." |
| Lista com mais de 500 reservas (REQ-BKADM-002) | "Mostrando as 500 primeiras de {n} reservas. Use os filtros para ver as outras." |
| Registro de cancelamento (REQ-BKADM-005) | "Cancelada por {nome} em {data} às {hora}." |
| Registro de encerramento (REQ-BKADM-005) | "Encerrada às {novo fim} por {nome} em {data} às {hora}. Fim original: {fim}." |
| Motivo no registro (REQ-BKADM-005) | "Motivo: {motivo}" |
| Aviso junto ao campo do motivo (REQ-BKADM-008) | "Opcional. O motivo vai no e-mail para quem reservou e fica visível para os administradores." |
| Pedido de confirmação, reserva que não começou (REQ-BKADM-007) | "Cancelar a reserva de {pessoa} em {sala}, {data}, das {início} às {fim}? O horário fica livre." |
| Pedido de confirmação, reserva em andamento (REQ-BKADM-007) | "A reunião de {pessoa} em {sala} termina às {fim da faixa atual} e o horário das {fim da faixa atual} às {fim} fica livre. Confirmar?" |
| Reserva cancelada (REQ-BKADM-007) | "Reserva cancelada. O horário está livre." |
| Reserva encerrada (REQ-BKADM-007) | "Reserva encerrada às {novo fim}. O resto do horário está livre." |
| Pedido de confirmação do lote (REQ-BKADM-009) | "Cancelar {n} reservas de {p} pessoas? As que não começaram são canceladas e as que estão em andamento terminam no fim da faixa atual." [singular: "1 reserva", "1 pessoa"] |
| Resultado do lote (REQ-BKADM-009) | "Canceladas: {c}. Encerradas: {e}. Puladas porque mudaram depois que a lista foi carregada: {s}." Quando todas foram puladas: "Nenhuma reserva foi cancelada: todas mudaram depois que a lista foi carregada." |
| Botões da lista (REQ-BKADM-007, 009) | "Cancelar" em cada reserva cancelável; "Marcar todas" ou "Desmarcar todas"; "Cancelar marcadas" |
| Opção na grade (REQ-BKADM-012) | "Canceladas ({n})" |
| Título da lista de canceladas (REQ-BKADM-012) | "Reservas canceladas de {dia da semana}, {data}" |
| Erro ERR-BKADM-001 | "Só administradores podem ver e cancelar as reservas de todos." |
| Erro ERR-BKADM-002 | "Não foi possível carregar as reservas. Tente de novo em instantes." |
| Erro ERR-BKADM-003 | "A data inicial precisa ser igual ou anterior à final." |
| Erro ERR-BKADM-004 | "Essa reserva não tem mais aviso: só quem reservou pode cancelá-la." |
| Erro ERR-BKADM-005 | "Essa reserva já foi cancelada." |
| Erro ERR-BKADM-006 | "Essa reserva já terminou ou está na última faixa: não há horário para liberar." |
| Erro ERR-BKADM-007 | "O motivo pode ter até 200 caracteres." |
| Erro ERR-BKADM-008 | "Não foi possível cancelar. Tente de novo em instantes." |
| Erro ERR-BKADM-009 | "Essa reserva não existe." |

E-mail (o restante do corpo segue o padrão de [E-mails do sistema](e-mails-do-sistema.md)):

| E-mail | Assunto do e-mail | Corpo |
|---|---|---|
| Reservas canceladas pelo administrador (REQ-BKADM-010) | Com uma reserva cancelada: "Reserva cancelada pelo administrador: {sala}, {data}". Com uma reserva encerrada: "Reserva encerrada pelo administrador: {sala}, {data}". Com mais: "{n} reservas suas foram canceladas pelo administrador"; quando todas foram encerradas, "encerradas" no lugar de "canceladas"; quando há das duas, "canceladas ou encerradas" | "Um administrador cancelou reservas suas:" [singular: "Um administrador cancelou uma reserva sua:"]; quando todas foram encerradas, "encerrou" no lugar de "cancelou"; quando há das duas, "cancelou ou encerrou". Depois, sempre, uma tabela Sala, Data, Horário ("{início} às {fim}", o horário antes do cancelamento), Assunto (vazio aparece como "(sem assunto)") e O que aconteceu ("Cancelada" ou "Encerrada às {novo fim}"), uma linha por reserva, em ordem de data e início. Quando houver motivo: "Motivo: {motivo}". No fim: "Se ainda precisar de uma sala, reserve outra na grade." |

## Fora de escopo

- Cancelar uma reserva sem aviso, de pessoa ativa, em sala ativa e dentro do calendário: o dono do produto decidiu, em 2026-12-12, que o administrador só cuida das reservas inconsistentes; a reserva é de quem a fez.
- Alterar o dia, a sala, o horário ou o assunto de uma reserva de outra pessoa.
- Reservar em nome de outra pessoa (REQ-BOOK-007).
- Restaurar uma reserva cancelada, ou mudar e apagar o registro de cancelamentos (o de um encerramento só deixa de aparecer quando a reserva é estendida, REQ-BKADM-005).
- Registro de alterações de reservas: só os cancelamentos são registrados.
- Impedir que um administrador desative uma sala ou mude o calendário só para cancelar uma reserva: ele já tem esse poder, e o registro mostra quem cancelou (REQ-BKADM-005).
- Cancelar pela grade: o administrador cancela só nesta tela; na grade, as reservas de outras pessoas continuam sem opções (REQ-BOOK-017).
- Mostrar ao colaborador as reservas canceladas ou o motivo de um cancelamento de outra pessoa.
- Filtrar por uma pessoa excluída, ou por parte do assunto.
- Exportar a lista.
- Ver no celular as canceladas de dias que já passaram: a visão Por dia começa em hoje; o administrador as vê na grade semanal a partir de 768 pixels ou aqui, com "Mostrar canceladas".
- Cancelamento automático de reservas inconsistentes.
- Aviso aos participantes da reunião: só quem reservou recebe e-mail.

## Perguntas em aberto

Nenhuma.

## Checklist

| Item | Onde |
|---|---|
| Valores e limites | Até 500 reservas na lista (REQ-BKADM-002); período com qualquer data, inclusive passada (REQ-BKADM-003); motivo de até 200 caracteres (REQ-BKADM-008); só reservas canceláveis pelo administrador (Termos, REQ-BKADM-006) |
| Prazos com o que os conta | Quando acontece: a lista mostra o momento em que foi carregada; o cancelamento vale na hora em que o administrador confirma, no fuso da empresa; o e-mail segue o prazo de [E-mails do sistema](e-mails-do-sistema.md) |
| Mensagens | Mensagens |
| Fórmulas | Não se aplica: o novo fim de uma reserva encerrada segue as Fórmulas de [Reservas de salas](reservas-de-salas.md) |
| Saída e cancelamento de cada estado visível | Reserva cancelável: cancelar, sozinha ou no lote (REQ-BKADM-007, 009). Reserva sem aviso, terminada ou na última faixa: sem ação (REQ-BKADM-006). Reserva cancelada: sem saída, só o registro (REQ-BKADM-005). Pedido de confirmação: confirmar ou desistir (REQ-BKADM-007, 009). Marcações: desmarcar, ou mudar um filtro (REQ-BKADM-009). Lista vazia: mudar os filtros (REQ-BKADM-002, 003). Canceladas na grade: fechar (REQ-BKADM-012) |
| Qualidade que o cliente percebe, com números | Até 500 reservas por vez na lista (REQ-BKADM-002). Fora isso, não se aplica além do que vale para todo o sistema: tela de uso raro, de um administrador |
| O que não pode acontecer | Colaborador ver esta tela ou as canceladas (REQ-BKADM-001, 012, ERR-BKADM-001); administrador cancelar ou alterar uma reserva sem aviso (REQ-BKADM-006, ERR-BKADM-004); cancelamento sem registro, ou registro mudado ou apagado, salvo o de um encerramento desfeito por extensão (REQ-BKADM-005); pessoa desativada receber e-mail (REQ-BKADM-010); aviso de pessoa desativada aparecer para o colaborador (REQ-BKADM-004); dois cancelamentos da mesma reserva (REQ-BKADM-013); cancelamento desfeito por falha no e-mail (REQ-BKADM-011) |
