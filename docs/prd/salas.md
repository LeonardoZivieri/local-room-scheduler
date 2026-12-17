---
id: PRD-ROOM
type: prd
title: Salas
description: "Cadastro simples das salas de reunião pelo administrador: criar uma sala com nome, descrição e características, editar, desativar, reativar e excluir."
prefix: ROOM
audience: administrador
version: 2.2.0
status: approved
owner: Product
---

# Salas

## Problema

Na planilha não há um lugar que diga quais salas existem: quando uma sala deixa de existir, as reservas dela continuam lá até alguém apagar à mão, e uma sala nova depende de alguém ajustar as tabelas. Também não há onde dizer como é cada sala (quantas pessoas cabem, se tem TV), e quem procura sala precisa perguntar ou ir até lá.

Evidência: relatos do dono do produto em 2026-12-08 e 2026-12-11 sobre o processo atual com a planilha. Não há link: a fonte é o relato do dono do produto. O dono pediu explicitamente que o cadastro de salas seja simples.

## Público e escopo

Quem age e decide é o administrador, no navegador do computador. Este PRD cobre o cadastro de salas:

- criar uma sala com nome, descrição e características (pares de nome e valor, como "Capacidade: 8 pessoas" ou "TV: 55 polegadas");
- editar esses dados;
- desativar uma sala que vai ser desocupada, e reativá-la;
- excluir uma sala desativada que não tem reservas futuras nem em andamento.

Este PRD não envia e-mails.

Efeitos em outros PRDs:

- na grade, o colaborador vê as salas ativas, reserva só nelas e, ao clicar no nome de uma sala, vê a descrição e as características: [Reservas de salas](reservas-de-salas.md) (REQ-BOOK-001 e REQ-BOOK-027, e no celular as visões Por dia e Por sala, REQ-BOOK-028 a 031);
- uma reserva que ficou em sala desativada continua na grade com o aviso "Sala desativada" e pode ser cancelada por quem reservou (REQ-BOOK-025);
- ver as reservas de uma sala desativada e cancelá-las é do administrador, em [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md): desativar a sala não as cancela nem avisa quem reservou;
- todas as salas seguem o horário de funcionamento da empresa, definido em [Calendário de funcionamento](calendario-de-funcionamento.md);
- quem é administrador: [Conta](conta.md).

Termos:

- **Sala ativa:** aceita reservas e aparece na grade para todos.
- **Sala desativada:** não aceita reservas novas; continua no cadastro e pode ser reativada ou excluída.
- **Sala excluída:** saiu do cadastro e da grade e não pode ser recuperada pela tela; as reservas que ela teve continuam guardadas com o nome dela.
- **Reserva por acontecer:** reserva que ainda não terminou, inclusive a que está em andamento.
- **Reserva futura:** reserva que ainda não começou. Às 13:10, uma reserva que começa às 13:30 ou depois, inclusive em outro dia, é futura; uma das 13:00 às 14:00, em andamento, não é.

Reservas canceladas não entram em nenhuma contagem de reservas deste PRD.

Termos de [Reservas de salas](reservas-de-salas.md) usados aqui: **faixa** e **fuso da empresa**. "Agora" é sempre no fuso da empresa.

## Quando acontece

"Na hora" quer dizer que quem abrir ou recarregar a grade ou a lista de salas já vê a mudança.

| Gatilho | O que acontece | Contado a partir de |
|---|---|---|
| O administrador cria uma sala | A sala fica ativa e aceita reservas na hora | Momento em que salva |
| O administrador edita uma sala | Os novos dados aparecem na hora no cadastro, na grade e nas reservas existentes; os próximos e-mails de reserva usam o novo nome | Momento em que salva |
| O administrador desativa uma sala | A sala deixa de aceitar reservas na hora; as reservas dela continuam, com o aviso "Sala desativada" | Momento em que confirma |
| O administrador reativa uma sala | A sala volta a aceitar reservas na hora, e as reservas dela perdem o aviso | Momento em que reativa |
| O administrador exclui uma sala | A sala sai do cadastro e da grade na hora | Momento em que confirma |

Estados da sala que o administrador vê:

```mermaid
stateDiagram-v2
    [*] --> Ativa: criar
    Ativa --> Ativa: editar
    Ativa --> Desativada: desativar (as reservas continuam)
    Desativada --> Desativada: editar
    Desativada --> Ativa: reativar
    Desativada --> Excluida: excluir (sem reservas futuras nem em andamento)
    Excluida --> [*]
```

## Requisitos

| ID | Requisito | Fonte | Verificação |
|---|---|---|---|
| REQ-ROOM-001 | Só o administrador vê e muda o cadastro de salas. O colaborador não tem acesso a essa tela e vê as salas só na grade de reservas. Quem não entrou no sistema é levado à entrada. Quem deixou de ser administrador perde o acesso na primeira ação depois disso (REQ-ACC-009). Uma pessoa desativada perde o acesso (desativação em [Conta](conta.md)); um administrador não é desativado enquanto está na lista de administradores (REQ-ACC-010). | Dono do produto, 2026-12-11 | automated |
| REQ-ROOM-002 | O administrador vê a lista das salas ativas e desativadas, em ordem alfabética do nome, como na grade (REQ-BOOK-001), com o nome, a situação ("Ativa" ou "Desativada") e as opções de cada uma: "Editar" em todas; "Desativar" nas ativas; "Reativar" e "Excluir" nas desativadas (REQ-ROOM-012); e "Ver reservas" em todas, que abre [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md) já filtrada por essa sala, com os outros filtros no padrão. Salas excluídas não aparecem. Sem nenhuma sala, a lista mostra a mensagem "Nenhuma sala cadastrada." e a opção de criar. | Dono do produto, 2026-12-11 | automated |
| REQ-ROOM-003 | O administrador cria uma sala informando o nome e, se quiser, a descrição e as características. A sala nasce ativa e aceita reservas na hora. Antes de salvar, o administrador pode desistir, e nada é gravado; sair do formulário por outro caminho também é desistir. Não há limite de salas. | Dono do produto, 2026-12-08 e 2026-12-11 | automated |
| REQ-ROOM-004 | O nome da sala é obrigatório, com 1 a 30 caracteres, e não pode repetir o de outra sala ativa ou desativada, sem diferenciar maiúsculas nem acentos ("Azul" e "azul" são o mesmo nome). O nome de uma sala excluída pode ser usado de novo. Quando dois administradores salvam o mesmo nome ao mesmo tempo, só um é aceito e o outro recebe ERR-ROOM-002. | Dono do produto, 2026-12-11 | automated |
| REQ-ROOM-005 | A descrição é opcional, com até 500 caracteres, e pode ter várias linhas (REQ-ACCESS-012). | Dono do produto, 2026-12-11 | automated |
| REQ-ROOM-006 | Uma sala tem de 0 a 20 características. Cada uma tem um nome, de 1 a 30 caracteres, e um valor, de 1 a 50 caracteres, ambos texto livre (por exemplo, "Capacidade" e "8 pessoas"). Na mesma sala, duas características não podem ter o mesmo nome, sem diferenciar maiúsculas nem acentos. O administrador adiciona, edita, remove e muda a ordem das características, e elas aparecem na ordem em que ele as deixou. | Dono do produto, 2026-12-11 | automated |
| REQ-ROOM-007 | Em todos os campos (nome da sala, descrição, nome e valor de característica), espaços no começo e no fim são removidos: o texto é gravado e mostrado sem eles, e os caracteres são contados e os nomes comparados depois de removê-los. A contagem dos caracteres, as quebras de linha e os espaços seguidos seguem REQ-ACCESS-012: só a descrição tem várias linhas. | Dono do produto, 2026-12-11 | automated |
| REQ-ROOM-008 | O administrador edita o nome, a descrição e as características de uma sala ativa ou desativada. Os novos dados aparecem na hora no cadastro e na grade, inclusive em todas as reservas da sala, as que já terminaram também, e os e-mails enviados depois usam o novo nome. Editar não envia e-mail e não muda o dia, o horário nem quem reservou. Antes de salvar, o administrador pode desistir, e nada é gravado; sair do formulário por outro caminho também é desistir, sem aviso de alterações não salvas, como ao criar (REQ-ROOM-003). Se dois administradores salvam a mesma sala ao mesmo tempo, vale o último a salvar: o formulário inteiro dele (nome, descrição e características, na ordem dele) fica gravado, e o outro não é avisado. | Dono do produto, 2026-12-11 | automated |
| REQ-ROOM-009 | O administrador desativa uma sala ativa, depois de confirmar. O pedido de confirmação mostra quantas reservas por acontecer a sala tem no momento do pedido. Ao desistir, nada muda. Ao confirmar, a sala deixa de aceitar reservas na hora, e as reservas dela não são canceladas: continuam na grade com o aviso de REQ-BOOK-025, inclusive as que já terminaram. Ninguém recebe e-mail. Se o número de reservas mudar entre o pedido e a confirmação, a sala é desativada mesmo assim. | Dono do produto, 2026-12-11 | automated |
| REQ-ROOM-010 | O administrador reativa uma sala desativada, sem pedido de confirmação. A sala volta a aceitar reservas na hora, e as reservas dela perdem o aviso "Sala desativada". Ninguém recebe e-mail. | Dono do produto, 2026-12-11 | automated |
| REQ-ROOM-011 | Desativar uma sala que já foi desativada, ou reativar uma que já foi reativada, por outro administrador depois que a tela foi aberta, não muda nada e não é erro: a tela mostra a mesma mensagem de sucesso de REQ-ROOM-009 ou REQ-ROOM-010, com o nome atual da sala, e a situação atual. Isso vale para as duas ações. | Dono do produto, 2026-12-11 | automated |
| REQ-ROOM-012 | O administrador exclui uma sala desativada que não tem reservas futuras nem em andamento, depois de confirmar. A opção de excluir só aparece em salas desativadas. Uma reserva que já terminou não impede a exclusão. Com reservas futuras ou em andamento, ao escolher excluir o administrador recebe ERR-ROOM-008, sem pedido de confirmação, e cancela as futuras em [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md) e espera a que está em andamento terminar, para que ninguém perca da grade a reserva da reunião que está acontecendo. | Dono do produto, 2026-12-11 | automated |
| REQ-ROOM-013 | Uma sala excluída sai na hora da lista de salas e da grade de reservas (REQ-BOOK-001), junto com as reservas que já terminaram, e não pode ser reativada nem recuperada pela tela. As reservas que ela teve continuam guardadas com o nome que ela tinha ao ser excluída, para [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md). | Dono do produto, 2026-12-11 | automated |

## Erros

As mensagens de cada erro estão em Mensagens. Em todos os erros, nada é gravado. Nos erros de preenchimento (ERR-ROOM-001 a 006), o formulário continua aberto com o que foi digitado e mostra todos os erros de uma vez, cada um junto do campo, ou da característica, a que se refere. Em ERR-ROOM-011 ao criar ou editar, o formulário também continua aberto com o que foi digitado, para tentar de novo. ERR-ROOM-012 aparece com o botão "Tentar de novo". Em ERR-ROOM-010, a tela mostra só a mensagem e "Voltar à grade", sem a lista (REQ-ACCESS-013). Nos outros, a lista de salas é recarregada e mostra a situação atual. A ordem dos erros segue REQ-ACCESS-013; ao excluir, ela é ERR-ROOM-007, 009 e 008.

| ID | Quando acontece | Causa | Como resolver | Verificação |
|---|---|---|---|---|
| ERR-ROOM-001 | Ao criar ou editar uma sala | Nome vazio (ou só com espaços) ou com mais de 30 caracteres, ou com quebra de linha (pedido feito fora da tela, REQ-ACCESS-012) | Escrever um nome de 1 a 30 caracteres | automated |
| ERR-ROOM-002 | Ao criar ou editar uma sala | Já existe sala ativa ou desativada com esse nome, às vezes criada segundos antes por outro administrador (a repetição do próprio pedido de criar ou editar mostra a mesma mensagem de sucesso, REQ-ACCESS-011) | Escolher outro nome, ou reativar a sala desativada que tem esse nome | automated |
| ERR-ROOM-003 | Ao criar ou editar uma sala | Descrição com mais de 500 caracteres | Encurtar a descrição | automated |
| ERR-ROOM-004 | Ao criar ou editar uma sala | Característica com nome vazio ou com mais de 30 caracteres, ou valor vazio ou com mais de 50 caracteres, ou com quebra de linha (pedido feito fora da tela) | Preencher nome e valor dentro dos limites, ou remover a característica | automated |
| ERR-ROOM-005 | Ao criar ou editar uma sala | Duas características com o mesmo nome | Juntar as duas em uma só, ou mudar o nome de uma delas | automated |
| ERR-ROOM-006 | Ao criar ou editar uma sala | Mais de 20 características (a tela não deixa adicionar a 21ª; acontece com uma requisição feita fora da tela) | Ficar com até 20 características | automated |
| ERR-ROOM-007 | Ao editar, desativar, reativar ou excluir uma sala | A sala foi excluída por outro administrador depois que a tela foi aberta (a repetição do próprio pedido de excluir mostra a mesma mensagem de sucesso, REQ-ACCESS-011) | Nada a fazer; a lista é atualizada | automated |
| ERR-ROOM-008 | Ao escolher ou confirmar a exclusão de uma sala | A sala tem reservas futuras ou em andamento; {n} é contado no momento em que o erro aparece | Cancelar as futuras em [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md), esperar a que está em andamento terminar e excluir de novo | automated |
| ERR-ROOM-009 | Ao excluir uma sala | A sala está ativa (foi reativada por outro administrador depois que a tela foi aberta, ou a requisição foi feita fora da tela) | Desativar a sala antes de excluir | automated |
| ERR-ROOM-010 | Ao abrir a tela ou mandar o pedido sem ser administrador | A pessoa não é administrador (a tela não aparece para o colaborador; acontece com o endereço digitado, uma requisição feita fora da tela ou quem saiu da lista de administradores com a tela aberta) | Pedir a um administrador | automated |
| ERR-ROOM-011 | Ao criar, editar, desativar, reativar ou excluir uma sala | O sistema não conseguiu gravar a mudança | Tentar de novo; se continuar, avisar quem mantém o sistema | automated |
| ERR-ROOM-012 | Ao abrir a tela de salas | O sistema não conseguiu carregar a lista de salas | Tentar de novo; se continuar, avisar quem mantém o sistema | automated |

## Mensagens

{sala} é o nome da sala. Quando {n} é 1, a mensagem usa o singular indicado entre colchetes.

| Quando | Mensagem |
|---|---|
| Lista sem salas (REQ-ROOM-002) | "Nenhuma sala cadastrada." |
| Sala criada (REQ-ROOM-003) | "Sala {sala} criada. Ela já aceita reservas." |
| Sala editada (REQ-ROOM-008) | "Sala {sala} salva." |
| Pedido de confirmação da desativação, com reservas (REQ-ROOM-009) | "{sala} tem {n} reservas por acontecer. Elas não serão canceladas e quem reservou não será avisado: você pode cancelá-las em Gestão de reservas. Desativar mesmo assim?" [singular: "{sala} tem 1 reserva por acontecer. Ela não será cancelada e quem reservou não será avisado: você pode cancelá-la em Gestão de reservas. Desativar mesmo assim?"] |
| Pedido de confirmação da desativação, sem reservas (REQ-ROOM-009) | "Desativar {sala}? Ela deixa de aceitar reservas." |
| Sala desativada (REQ-ROOM-009) | "Sala {sala} desativada. Ela não aceita mais reservas." |
| Sala reativada (REQ-ROOM-010) | "Sala {sala} reativada. Ela já aceita reservas." |
| Pedido de confirmação da exclusão (REQ-ROOM-012) | "Excluir {sala}? Ela sai do cadastro e não pode ser recuperada." |
| Sala excluída (REQ-ROOM-013) | "Sala {sala} excluída." |
| Erro ERR-ROOM-001 | "O nome da sala precisa ter de 1 a 30 caracteres." |
| Erro ERR-ROOM-002 | "Já existe uma sala chamada {nome da sala existente}." Quando ela está desativada, completa: " Ela está desativada: você pode reativá-la." |
| Erro ERR-ROOM-003 | "A descrição pode ter até 500 caracteres." |
| Erro ERR-ROOM-004 | "Cada característica precisa de um nome de 1 a 30 caracteres e um valor de 1 a 50 caracteres." |
| Erro ERR-ROOM-005 | "A característica {nome da característica} aparece mais de uma vez.", com o nome escrito como na primeira vez em que aparece, junto de cada repetição depois da primeira |
| Erro ERR-ROOM-006 | "Uma sala pode ter até 20 características." |
| Erro ERR-ROOM-007 | "Essa sala não existe mais." |
| Erro ERR-ROOM-008 | "{sala} ainda tem {n} reservas que não terminaram. Cancele as futuras em Gestão de reservas e, se houver uma em andamento, espere que termine antes de excluir." [com uma só reserva, futura: "{sala} ainda tem 1 reserva futura. Cancele-a em Gestão de reservas antes de excluir."; com uma só reserva, em andamento: "{sala} tem uma reserva em andamento. Espere que termine antes de excluir."] |
| Erro ERR-ROOM-009 | "Desative a sala antes de excluí-la." |
| Erro ERR-ROOM-010 | "Só administradores podem ver e mudar as salas." |
| Erro ERR-ROOM-011 | "Não foi possível concluir. Tente de novo em instantes." |
| Erro ERR-ROOM-012 | "Não foi possível carregar as salas. Tente de novo em instantes." e o botão "Tentar de novo" |

## Fora de escopo

- Horário de funcionamento próprio de uma sala: todas as salas seguem o horário da empresa, em [Calendário de funcionamento](calendario-de-funcionamento.md).
- E-mail para quem reservou quando a sala é desativada ou reativada: desativar é o planejamento de que a sala vai ser desocupada, e o administrador decide o que fazer com as reservas em [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md).
- Cancelar as reservas de uma sala a partir do cadastro de salas, ou automaticamente ao desativar.
- Recuperar uma sala excluída.
- Importar as salas da planilha: o administrador cria as salas antes de o sistema começar a ser usado.
- Uma lista comum de características para todas as salas, ou campos fixos como capacidade: cada sala tem as suas, em texto livre.
- Procurar ou filtrar salas por característica.
- Foto ou planta da sala.
- Ordem das salas escolhida pelo administrador: a ordem é sempre alfabética.
- Histórico de quem mudou o cadastro de salas.

## Checklist

| Item | Onde |
|---|---|
| Valores e limites | Nome de 1 a 30 caracteres, único entre salas ativas e desativadas (REQ-ROOM-004); descrição até 500 (REQ-ROOM-005); até 20 características, nome de 1 a 30 e valor de 1 a 50 (REQ-ROOM-006); espaços nas pontas removidos (REQ-ROOM-007); sem limite de salas (REQ-ROOM-003) |
| Prazos com o que os conta | Quando acontece: tudo vale na hora em que o administrador salva ou confirma |
| Mensagens | Mensagens |
| Fórmulas | Não se aplica |
| Saída e cancelamento de cada estado visível | Ativa: editar ou desativar (REQ-ROOM-008, 009). Desativada: editar, reativar ou excluir (REQ-ROOM-008, 010, 012). Excluída: sem saída (REQ-ROOM-013). Formulário de criar ou editar: salvar ou desistir (REQ-ROOM-003, 008). Pedido de confirmação de desativar ou excluir: confirmar ou desistir (REQ-ROOM-009, 012) |
| Qualidade que o cliente percebe, com números | Não se aplica além do que vale para todo o sistema: tela de uso raro, de um administrador |
| O que não pode acontecer | Colaborador mudar o cadastro de salas (REQ-ROOM-001, ERR-ROOM-010); duas salas com o mesmo nome (REQ-ROOM-004); reserva cancelada por desativar a sala (REQ-ROOM-009); excluir sala com reservas futuras ou em andamento (REQ-ROOM-012, ERR-ROOM-008); pessoa desativada mexer no cadastro (REQ-ROOM-001); excluir sala ativa (ERR-ROOM-009); reserva passada perder o nome da sala (REQ-ROOM-013) |
