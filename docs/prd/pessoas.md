---
id: PRD-PPL
type: prd
title: Pessoas
description: "Como o administrador vê as pessoas que têm conta, com o último uso e as reservas por acontecer de cada uma, corrige o nome de alguém, e desativa, reativa e exclui a conta de quem deixa a empresa."
prefix: PPL
audience: administrador
version: 1.3.0
status: approved
owner: Product
---

# Pessoas

## Problema

Na planilha, quem sai da empresa continua podendo abrir a planilha e escrever nela, e o nome dela continua nas reservas até alguém apagar à mão. Ninguém sabe quem ainda usa a planilha, nem quantas reservas uma pessoa deixou para trás quando sai. Um nome escrito errado também só é corrigido à mão, célula por célula. Quem volta à empresa precisa recuperar o acesso, e quem saiu de vez não deveria continuar no cadastro para sempre.

Com contas, o sistema sabe quem é cada pessoa ([Conta](conta.md)), mas falta ao administrador um lugar para ver quem tem conta, achar quem saiu da empresa e ainda tem acesso, cortar esse acesso, devolvê-lo a quem volta, limpar o cadastro de quem saiu de vez e corrigir um nome que confunde os colegas.

Evidência: relato do dono do produto em 2026-12-08 sobre o processo atual. Não há link: a fonte é o relato do dono do produto.

## Público e escopo

Quem age e decide é o administrador, no navegador do computador. Este PRD cobre a gestão das contas pelo administrador:

- ver as pessoas que têm conta, com nome, e-mail, papel, situação, último uso e quantas reservas por acontecer cada uma tem, e procurar uma pessoa pelo nome ou pelo e-mail;
- corrigir o nome de uma pessoa;
- desativar a conta de quem deixa a empresa, reativar e excluir.

Este PRD não envia e-mails.

O que é uma conta, o nome, os papéis, a sessão e o que muda para a pessoa desativada ou excluída ficam em [Conta](conta.md). Ninguém promove nem rebaixa administradores por uma tela: o papel vem só da lista de administradores definida na instalação (REQ-ACC-008 e 010).

Efeitos em outros PRDs:

- "Ver reservas" abre [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md) já filtrada pela pessoa; ver e cancelar as reservas dela fica lá;
- a pessoa desativada perde o acesso e as sessões, e as reservas dela continuam na grade sem aviso (REQ-ACC-016 e 017);
- o nome corrigido aparece na hora em todas as reservas da pessoa (REQ-ACC-006);
- desativar ou excluir uma conta tira os envios dela de [Envios de e-mail que falharam](envios-de-e-mail-que-falharam.md) (REQ-MAILFAIL-009).

Termos:

- **Uso**, **lista de administradores**: como definidos em [Conta](conta.md).
- **Reserva por acontecer** e **reserva futura:** como definidas em [Salas](salas.md).
- **Fuso da empresa:** como definido em [Reservas de salas](reservas-de-salas.md).
- **{pessoa}:** nas mensagens, o nome da pessoa seguido do e-mail entre parênteses, como "Maria Souza (maria.souza@empresa.com.br)", para separar pessoas com o mesmo nome. Se o nome está vazio, só o e-mail.

## Já decidido em [Conta](conta.md)

- Administradores não podem ser desativados nem excluídos por nenhuma tela (REQ-ACC-010).
- Só se exclui uma conta desativada e sem reservas futuras, e ninguém desativa nem exclui a própria conta (REQ-ACC-015).
- O administrador corrige o nome de qualquer pessoa, com as regras do nome (REQ-ACC-006).
- Desativar encerra as sessões da pessoa, não cancela as reservas dela e ninguém recebe e-mail (REQ-ACC-016 e 017).
- Quem é reativado volta com o papel que a lista de administradores der (REQ-ACC-018).
- Conta excluída: as reservas mantêm o nome que a pessoa tinha, e o e-mail pode criar conta nova (REQ-ACC-019).

## Quando acontece

Tudo no fuso da empresa.

| Gatilho | O que acontece | Contado a partir de |
|---|---|---|
| O administrador abre Pessoas | A lista mostra as pessoas como estão naquele momento | Momento em que a lista é aberta |
| O administrador corrige um nome | O novo nome aparece na hora na lista e em todas as reservas da pessoa | Momento em que salva |
| O administrador desativa uma conta | A pessoa perde o acesso e as sessões dela terminam (REQ-ACC-016) | Momento em que confirma |
| O administrador reativa uma conta | A pessoa volta a poder entrar (REQ-ACC-018) | Momento em que reativa |
| O administrador exclui uma conta | A conta sai da lista na hora (REQ-ACC-019) | Momento em que confirma |

Os estados da conta estão no diagrama de [Conta](conta.md).

## Requisitos

| ID | Requisito | Fonte | Verificação |
|---|---|---|---|
| REQ-PPL-001 | Só o administrador vê Pessoas e faz as ações dela. O colaborador não tem acesso a essa tela. Quem não entrou é levado à entrada (REQ-ACC-011), e quem deixou de ser administrador perde o acesso na primeira ação depois disso (REQ-ACC-009). | Dono do produto, 2026-12-11 | automated |
| REQ-PPL-002 | O administrador vê a lista de todas as contas ativas e desativadas; contas excluídas não aparecem. A lista é em ordem do nome, a mesma da grade (REQ-BOOK-001: sem diferenciar maiúsculas nem acentos, números em ordem de valor, números e sinais antes das letras), e, com o mesmo nome (sem diferenciar maiúsculas nem acentos), em ordem do e-mail, que é sempre guardado em minúsculas (REQ-ACC-003); pessoas com o nome vazio (REQ-ACC-004) ficam no fim, em ordem do e-mail, com "Sem nome" no lugar do nome. Cada linha mostra o nome, o e-mail, o papel ("Administrador" ou "Colaborador"), a situação ("Ativa", "Desativada" ou, quando o domínio do e-mail não é mais da empresa, "Desativada: domínio fora da empresa"), o último uso (REQ-PPL-004), quantas reservas por acontecer a pessoa tem e a opção "Ver reservas" (REQ-PPL-005). Todas as pessoas aparecem em uma só lista, sem páginas. Os dados são os do momento em que a lista foi aberta: para ver mudanças de outros administradores ou das próprias pessoas, o administrador abre a lista de novo. Depois de cada ação de Pessoas que dá certo, a lista é recarregada e mostra a situação atual, mantendo o texto da busca; se a recarga falha, a mensagem de sucesso continua e a pessoa vê ERR-PPL-007. | Dono do produto, 2026-12-11 | automated |
| REQ-PPL-003 | Uma caixa de busca filtra a lista enquanto o administrador digita: ficam só as pessoas cujo nome ou e-mail contém o texto digitado, sem diferenciar maiúsculas nem acentos e sem os espaços das pontas; espaços seguidos no meio contam como um, e um texto só com espaços vale como busca vazia ("souza" acha "Maria Souza" e "joao.souza@empresa.com.br"). A ordem continua a de REQ-PPL-002. Sem nenhuma pessoa encontrada, a lista mostra "Nenhuma pessoa encontrada.". Apagar o texto mostra todas de novo. A busca olha o nome gravado e o e-mail: o rótulo "Sem nome" não é procurado. | Dono do produto, 2026-12-11 | automated |
| REQ-PPL-004 | O último uso é o dia do uso mais recente da pessoa no sistema, em qualquer navegador, no fuso da empresa, no formato dd/mm/aaaa. Toda conta tem um, porque a conta só nasce quando a pessoa entra. Serve para o administrador achar quem saiu da empresa e ainda está ativo: o sistema não desativa ninguém sozinho. | Dono do produto, 2026-12-11 | automated |
| REQ-PPL-005 | A quantidade de reservas por acontecer conta as reservas feitas pela pessoa que ainda não terminaram e não foram canceladas, inclusive a que está em andamento, em qualquer sala, inclusive desativada ou excluída; sem nenhuma, mostra 0. "Ver reservas" aparece em toda linha, inclusive de pessoas desativadas e com 0 reservas, e abre [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md) já filtrada por essa pessoa. Pessoas não mostra nem cancela as reservas. | Dono do produto, 2026-12-11 | automated |
| REQ-PPL-006 | O administrador corrige o nome de qualquer pessoa ativa ou desativada, inclusive de um administrador e o próprio, com as regras de REQ-ACC-006; um nome fora delas recebe ERR-ACC-004 e o campo continua com o que foi digitado. Antes de salvar, ele pode desistir, e nada é gravado. Ao salvar, a correção fecha com "Nome salvo.", e o novo nome aparece na hora na lista e em todas as reservas da pessoa. A pessoa não é avisada e pode mudar o nome de novo em "Minha conta"; se ainda não confirmou a boas-vindas, ela a vê com o nome corrigido (REQ-ACC-005). Se a pessoa e o administrador, ou dois administradores, salvam ao mesmo tempo, vale o último a salvar. | Dono do produto, 2026-12-11; REQ-ACC-006 | automated |
| REQ-PPL-007 | O administrador desativa a conta ativa de um colaborador, depois de confirmar. A opção não aparece para administradores, o que inclui o próprio administrador (REQ-ACC-010 e 015). O pedido de confirmação mostra quantas reservas por acontecer a pessoa tem no momento do pedido. Ao desistir, nada muda. Ao confirmar, a conta fica desativada na hora, com os efeitos de REQ-ACC-016 e 017: as reservas não são canceladas e ninguém recebe e-mail. Se o número de reservas mudar entre o pedido e a confirmação, a conta é desativada mesmo assim. | Dono do produto, 2026-12-11 (mesmo padrão de REQ-ROOM-009) | automated |
| REQ-PPL-008 | O administrador reativa uma conta desativada, sem pedido de confirmação. A pessoa volta a poder entrar na hora, com os efeitos de REQ-ACC-018. Ninguém recebe e-mail. Uma conta com e-mail de um domínio que não é mais da empresa (REQ-ACC-020) não pode ser reativada enquanto o domínio não voltar, qualquer que tenha sido o motivo da desativação: a opção de reativar não aparece nela, e um pedido feito fora da tela, ou depois que o domínio saiu com a tela aberta, recebe ERR-PPL-008, e nada muda. | Dono do produto, 2026-12-11 (mesmo padrão de REQ-ROOM-010) | automated |
| REQ-PPL-009 | Desativar uma conta que já foi desativada (por outro administrador, ou porque o domínio deixou de ser da empresa, REQ-ACC-020), ou reativar uma que já foi reativada (por outro administrador, ou porque o e-mail entrou na lista de administradores, REQ-ACC-010), depois que a tela foi aberta, ou por um pedido feito fora da tela para uma conta que já está nesse estado, não muda nada e não é erro: a tela mostra a mesma mensagem de sucesso de REQ-PPL-007 ou REQ-PPL-008 e a situação atual. | Dono do produto, 2026-12-11 (mesmo padrão de REQ-ROOM-011) | automated |
| REQ-PPL-010 | O administrador exclui uma conta desativada que não tem reservas futuras, depois de confirmar. A opção de excluir só aparece em contas desativadas. Uma reserva em andamento ou que já terminou não impede a exclusão. Com reservas futuras, ao escolher excluir o administrador recebe ERR-PPL-003, sem pedido de confirmação; se elas aparecem entre o pedido e a confirmação, ele recebe ERR-PPL-003 ao confirmar, e nada muda. Ele as cancela antes em [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md). | Dono do produto, 2026-12-11 (mesmo padrão de REQ-ROOM-012); REQ-ACC-015 | automated |
| REQ-PPL-011 | Uma conta excluída sai na hora da lista e não pode ser reativada nem recuperada pela tela, com os efeitos de REQ-ACC-019. Ninguém recebe e-mail. | Dono do produto, 2026-12-11; REQ-ACC-019 | automated |
| REQ-PPL-012 | Nenhuma ação de Pessoas desativa ou exclui um administrador. Se a pessoa passou a ser administrador depois que a tela foi aberta (o e-mail entrou na lista de administradores), ou se o pedido é feito fora da tela, desativar ou excluir recebe ERR-PPL-005, ao escolher a ação ou ao confirmar, e nada muda. Se a conta também voltou a ser ativa, vale ERR-PPL-005, e não ERR-PPL-004. | Dono do produto, 2026-12-11; REQ-ACC-010 | automated |

## Erros

As mensagens de cada erro estão em Mensagens. Em todos os erros, nada é gravado. Um nome inválido ao corrigir recebe ERR-ACC-004, de [Conta](conta.md). A ordem dos erros segue REQ-ACCESS-013: ao excluir, ERR-PPL-001, 002, 005, 004, 003 e 006; ao desativar, ERR-PPL-001, 002, 005 e 006; ao reativar, ERR-PPL-001, 002, 008 e 006; ao corrigir o nome, ERR-PPL-001, 002, ERR-ACC-004 e ERR-PPL-006; ao abrir "Ver reservas", ERR-PPL-001 e 002.

O que a tela mostra depois de cada erro:

- ERR-PPL-001: só a mensagem e "Voltar à grade", sem a lista (REQ-ACCESS-013);
- ERR-PPL-007: a mensagem e o botão "Tentar de novo", que carrega a lista de novo mantendo o texto da busca;
- ERR-ACC-004 e ERR-PPL-006 ao corrigir o nome: a correção continua aberta com o que foi digitado;
- os outros: a lista é recarregada e mostra a situação atual, mantendo o texto da busca.

| ID | Quando acontece | Causa | Como resolver | Verificação |
|---|---|---|---|---|
| ERR-PPL-001 | Ao abrir a tela ou mandar um pedido sem ser administrador | A pessoa não é administrador (a tela não aparece para o colaborador; acontece com o endereço digitado, uma requisição feita fora da tela ou quem saiu da lista de administradores com a tela aberta). Vale para todo pedido de Pessoas, inclusive corrigir o nome de outra pessoa ou o próprio: quem não é administrador muda só o próprio nome, em "Minha conta" (REQ-ACC-006, 021) | Pedir a um administrador | automated |
| ERR-PPL-002 | Ao corrigir o nome, desativar, reativar, excluir ou abrir "Ver reservas" | A conta foi excluída por outro administrador depois que a tela foi aberta, mesmo que o mesmo e-mail já tenha uma conta nova; ao abrir "Ver reservas", o erro aparece em Pessoas, que não abre a Gestão (a repetição do próprio pedido mostra a mesma mensagem de sucesso, REQ-ACCESS-011) | Nada a fazer; a lista é atualizada | automated |
| ERR-PPL-003 | Ao escolher ou confirmar a exclusão de uma conta | A pessoa tem reservas futuras | Cancelar essas reservas em [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md) e excluir de novo | automated |
| ERR-PPL-004 | Ao escolher ou confirmar a exclusão de uma conta | A conta está ativa (foi reativada por outro administrador depois que a tela foi aberta, ou o pedido foi feito fora da tela); se ela também virou administradora, vale ERR-PPL-005 | Desativar a conta antes de excluir | automated |
| ERR-PPL-005 | Ao escolher ou confirmar desativar ou excluir uma conta | A pessoa é administrador (o e-mail entrou na lista de administradores depois que a tela foi aberta, ou o pedido foi feito fora da tela) | Nada a fazer pela tela: só sai da lista de administradores quem a instalação tirar dela (REQ-ACC-010) | automated |
| ERR-PPL-006 | Ao corrigir o nome, desativar, reativar ou excluir | O sistema não conseguiu gravar a mudança | Tentar de novo; se continuar, avisar quem mantém o sistema | automated |
| ERR-PPL-007 | Ao abrir a tela de pessoas, ou ao recarregar a lista depois de uma ação (a lista anterior sai da tela) | O sistema não conseguiu carregar a lista | Tentar de novo; se continuar, avisar quem mantém o sistema | automated |
| ERR-PPL-008 | Ao reativar uma conta (pedido feito fora da tela, ou domínio que saiu depois que a tela foi aberta) | O domínio do e-mail não é mais da empresa (REQ-ACC-020) | Nada a fazer pela tela: a conta só pode ser reativada se o domínio voltar a ser da empresa, na instalação | automated |

## Mensagens

{pessoa} é definido em Termos. Quando {n} é 1, a mensagem usa o singular indicado entre colchetes.

| Quando | Mensagem |
|---|---|
| Busca sem resultado (REQ-PPL-003) | "Nenhuma pessoa encontrada." |
| Nome corrigido (REQ-PPL-006) | "Nome salvo. Ele já aparece nas reservas de {pessoa}.", com {pessoa} já com o nome novo |
| Pedido de confirmação da desativação, com reservas (REQ-PPL-007) | "{pessoa} tem {n} reservas por acontecer. Elas não serão canceladas e continuam na grade: você pode cancelá-las em Gestão de reservas. Desativar mesmo assim?" [singular: "{pessoa} tem 1 reserva por acontecer. Ela não será cancelada e continua na grade: você pode cancelá-la em Gestão de reservas. Desativar mesmo assim?"] |
| Pedido de confirmação da desativação, sem reservas (REQ-PPL-007) | "Desativar {pessoa}? A pessoa não entra mais no sistema." |
| Conta desativada (REQ-PPL-007) | "Conta de {pessoa} desativada. A pessoa não entra mais no sistema." |
| Conta reativada (REQ-PPL-008) | "Conta de {pessoa} reativada. A pessoa já pode entrar." |
| Pedido de confirmação da exclusão (REQ-PPL-010) | "Excluir a conta de {pessoa}? Ela sai da lista e não pode ser recuperada." |
| Conta excluída (REQ-PPL-011) | "Conta de {pessoa} excluída." |
| Erro ERR-PPL-001 | "Só administradores podem ver e mudar as pessoas." |
| Erro ERR-PPL-002 | "Essa conta não existe mais." |
| Erro ERR-PPL-003 | "{pessoa} ainda tem {n} reservas futuras. Cancele-as em Gestão de reservas antes de excluir." [singular: "{pessoa} ainda tem 1 reserva futura. Cancele-a em Gestão de reservas antes de excluir."] |
| Erro ERR-PPL-004 | "Desative a conta antes de excluí-la." |
| Erro ERR-PPL-005 | "{pessoa} é administrador e não pode ser desativado nem excluído." |
| Erro ERR-PPL-006 | "Não foi possível salvar. Tente de novo em instantes." |
| Erro ERR-PPL-007 | "Não foi possível carregar as pessoas. Tente de novo em instantes." |
| Erro ERR-PPL-008 | "O e-mail de {pessoa} não é mais de um domínio da empresa. A conta não pode ser reativada." |

## Fora de escopo

- Promover ou rebaixar administradores: o papel vem só da lista de administradores definida na instalação (REQ-ACC-008 e 010).
- Criar a conta de alguém, convidar ou importar pessoas da planilha: a conta nasce no primeiro acesso (REQ-ACC-002).
- Mudar o e-mail de uma conta (REQ-ACC-021).
- Ver ou cancelar as reservas de uma pessoa dentro de Pessoas, ou cancelá-las automaticamente ao desativar: ficam em [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md).
- E-mail para a pessoa quando o nome é corrigido ou a conta é desativada, reativada ou excluída.
- Desativação automática por tempo sem uso: o administrador usa o último uso para decidir (REQ-PPL-004).
- Filtrar a lista por papel ou situação, mudar a ordem ou exportar a lista.
- Ver os aparelhos conectados de alguém ou encerrar as sessões sem desativar.
- Recuperar uma conta excluída.
- Histórico de quem corrigiu nomes ou desativou, reativou e excluiu contas. Um administrador pode dar a alguém um nome que imita o de um colega sem deixar registro: risco aceito, porque os administradores são poucos e definidos na instalação.

## Perguntas em aberto

Nenhuma.

## Checklist

| Item | Onde |
|---|---|
| Valores e limites | Todas as contas ativas e desativadas em uma lista sem páginas (REQ-PPL-002); busca por parte do nome ou do e-mail (REQ-PPL-003); último uso em dias (REQ-PPL-004); regras do nome de REQ-ACC-006 (REQ-PPL-006); excluir só conta desativada sem reservas futuras (REQ-PPL-010) |
| Prazos com o que os conta | Quando acontece: tudo vale na hora em que o administrador salva ou confirma; a lista mostra o momento em que foi aberta |
| Mensagens | Mensagens |
| Fórmulas | Não se aplica: a quantidade de reservas é uma contagem (REQ-PPL-005) |
| Saída e cancelamento de cada estado visível | Conta ativa: corrigir o nome ou desativar, se for colaborador (REQ-PPL-006, 007). Conta desativada: corrigir o nome, reativar (se o domínio for da empresa) ou excluir (REQ-PPL-006, 008, 010). Conta excluída: sem saída (REQ-PPL-011). Correção de nome: salvar ou desistir (REQ-PPL-006). Pedido de confirmação de desativar ou excluir: confirmar ou desistir (REQ-PPL-007, 010). Busca sem resultado: mudar ou apagar o texto (REQ-PPL-003) |
| Qualidade que o cliente percebe, com números | Não se aplica além do que vale para todo o sistema: tela de uso raro, de um administrador |
| O que não pode acontecer | Colaborador ver ou mudar as pessoas (REQ-PPL-001, ERR-PPL-001); desativar ou excluir um administrador, inclusive o próprio (REQ-PPL-007, 012, ERR-PPL-005); excluir conta com reservas futuras (REQ-PPL-010, ERR-PPL-003); excluir conta ativa (ERR-PPL-004); reserva cancelada por desativar a conta (REQ-PPL-007); promover alguém por uma tela (Fora de escopo, REQ-ACC-008); devolver o acesso a uma conta de domínio que não é mais da empresa (REQ-PPL-008, ERR-PPL-008) |
