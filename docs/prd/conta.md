---
id: PRD-ACC
type: prd
title: Conta
description: "O que é a conta do colaborador: quem pode ter (só e-mails da empresa), o nome mostrado nas reservas e a boas-vindas do primeiro acesso, os papéis colaborador e administrador, a sessão e a saída, e o que muda para a pessoa quando a conta é desativada ou excluída."
prefix: ACC
audience: colaborador
version: 1.0.0
status: approved
owner: Product
---

# Conta

## Problema

Hoje qualquer pessoa que abre a planilha de reservas pode escrever qualquer nome em qualquer célula. Dá para reservar em nome de outra pessoa, apagar ou sobrescrever o nome de alguém, e não fica registrado quem fez o quê. Quem saiu da empresa continua podendo abrir a planilha, e o nome dela continua nas reservas até alguém perceber e apagar à mão.

Para que cada reserva tenha dono, o sistema precisa saber quem é cada pessoa, mostrar o nome dela de um jeito que os colegas reconheçam, separar quem só reserva de quem cuida das salas e do calendário, e cortar o acesso de quem sai da empresa, deixando ao administrador decidir o que fazer com as reservas que ela deixou.

Evidência: relato do dono do produto em 2026-12-08 sobre o processo atual (uma aba por mês, uma tabela por semana de segunda a sexta em faixas de meia hora, e quem quer reservar escreve o próprio nome nas células do dia e horário). Não há link: a fonte é o relato do dono do produto.

## Público e escopo

Quem age e decide é o colaborador da empresa, no navegador do computador ou do celular. O administrador é um colaborador com permissões a mais: tudo o que vale para o colaborador neste PRD vale também para ele.

Este PRD cobre a conta em si:

- quem pode ter conta (só e-mails de um domínio da empresa) e como a conta passa a existir;
- o nome mostrado nas reservas: a boas-vindas do primeiro acesso, em que a pessoa confere o nome, e como ela o muda depois;
- os papéis colaborador e administrador, o que cada um pode fazer e os administradores definidos na instalação;
- o que a pessoa vê da própria conta;
- a sessão: por quanto tempo a pessoa continua conectada, o que acontece quando a sessão termina e como sair;
- os estados da conta (ativa, desativada, excluída) e o que cada um muda para a pessoa.

Este PRD não envia e-mails.

Fica para outros PRDs:

- como se entra (comprovar o e-mail no primeiro acesso, entrar, recuperar o acesso): cada forma de entrar é um PRD variante, que cita os IDs desta Conta que usa;
- ver as pessoas, corrigir o nome de alguém, promover e rebaixar administradores, desativar, reativar e excluir contas: o administrador, em [Pessoas](pessoas.md);
- como os domínios da empresa e a lista de administradores da instalação são definidos e mudados: [Plataforma](../system/plataforma.md), seção Autenticação;
- ver e cancelar as reservas de uma pessoa desativada: [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md);
- como se chega ao sistema (rede, VPN, computador, celular): [Acessar o sistema](acessar-o-sistema.md);
- como são todos os e-mails do sistema: [E-mails do sistema](e-mails-do-sistema.md).

Efeitos em outros PRDs, que citam esta Conta:

- a grade e as reservas mostram o nome da pessoa e exigem ter entrado (REQ-BOOK-004, 007, 023 e 024 em [Reservas de salas](reservas-de-salas.md));
- as telas de administrador recusam quem não é administrador (REQ-CAL-001 e ERR-CAL-006 em [Calendário de funcionamento](calendario-de-funcionamento.md); REQ-ROOM-001 e ERR-ROOM-010 em [Salas](salas.md)).

Termos:

- **Domínio da empresa:** a parte do e-mail depois do @ (por exemplo, `empresa.com.br`). Pode haver mais de um.
- **Definido na instalação:** valor escolhido quando o sistema é instalado no servidor da empresa. Nenhuma tela do sistema o mostra ou muda.
- **Administrador da instalação:** administrador cujo e-mail está na lista de administradores definida na instalação (REQ-ACC-010).
- **Uso:** abrir uma página do sistema ou fazer uma ação nele, com a sessão aberta. Atualizações que a tela faz sozinha, sem a pessoa agir, não contam.
- **Reserva por acontecer** e **reserva futura:** como definidas em [Salas](salas.md). **Fuso da empresa:** como definido em [Reservas de salas](reservas-de-salas.md).

## Quando acontece

Tudo no fuso da empresa.

| Gatilho | O que acontece | Contado a partir de |
|---|---|---|
| A pessoa entra pela primeira vez | A conta é criada, ativa, com o nome tirado do e-mail e o papel colaborador (administrador, se o e-mail está na lista da instalação); em seguida a pessoa vê a boas-vindas | Momento em que a pessoa comprova que recebe e-mails no endereço |
| A pessoa confirma o nome na boas-vindas | O nome passa a aparecer nas reservas dela e ela pode usar o sistema | Momento em que confirma |
| A pessoa usa o sistema | O prazo da sessão naquele navegador recomeça | Cada uso |
| 30 dias sem uso naquele navegador | A sessão termina; o próximo uso leva à entrada | Último uso |
| A pessoa sai | A sessão daquele navegador termina | Na hora |
| A pessoa muda o nome | O novo nome aparece em todas as reservas dela | Momento em que salva |
| O papel da pessoa muda | As opções de administrador aparecem ou somem, mesmo com uma tela de administrador aberta | Primeira ação da pessoa depois da mudança |
| A lista de administradores da instalação muda | Quem entrou na lista vira administrador (e ativo); quem saiu vira colaborador | Primeira ação ou entrada da pessoa depois que a nova lista passa a valer |
| Um domínio deixa de ser da empresa | As contas desse domínio não entram mais e as sessões delas terminam | Primeira ação ou entrada da pessoa depois que a mudança passa a valer |
| O administrador desativa a conta | Todas as sessões da pessoa terminam; ela não entra mais | Momento em que o administrador confirma |
| O administrador reativa a conta | A pessoa volta a poder entrar | Momento em que o administrador reativa |
| O administrador exclui a conta | A conta deixa de existir | Momento em que o administrador confirma |

Estados da conta que a pessoa percebe:

```mermaid
stateDiagram-v2
    [*] --> Ativa: primeiro acesso com e-mail da empresa
    Ativa --> Ativa: confirmar ou mudar o nome, mudar o papel
    Ativa --> Desativada: administrador desativa (sessões terminam)
    Desativada --> Ativa: administrador reativa (volta como colaborador)
    Desativada --> Ativa: e-mail entra na lista da instalação (volta como administrador)
    Desativada --> Excluida: administrador exclui (sem reservas futuras)
    Excluida --> [*]
```

## Requisitos

| ID | Requisito | Fonte | Verificação |
|---|---|---|---|
| REQ-ACC-001 | Só tem conta quem tem e-mail de um domínio da empresa. Os domínios, um ou mais, são definidos na instalação. Uma tentativa de entrar com e-mail de outro domínio recebe ERR-ACC-001, e nenhuma conta é criada. | Dono do produto, 2026-12-08; Plataforma, Autenticação | automated |
| REQ-ACC-002 | A conta é criada no primeiro acesso, para qualquer e-mail de um domínio da empresa, sem cadastro prévio pelo administrador. Ela só é criada depois que a pessoa comprova que recebe e-mails nesse endereço; como ela comprova está em cada forma de entrar. Se o mesmo e-mail faz o primeiro acesso em dois navegadores ao mesmo tempo, nasce uma só conta. Se o sistema não consegue criar a conta, a pessoa vê ERR-ACC-006 e pode tentar de novo; nenhuma conta fica criada pela metade. | Dono do produto, 2026-12-11 | automated |
| REQ-ACC-003 | Cada e-mail tem no máximo uma conta. Maiúsculas e minúsculas não diferenciam e-mails: "Maria.Souza@empresa.com.br" e "maria.souza@empresa.com.br" são a mesma conta. E-mails com "+" antes do @ não são aceitos e recebem ERR-ACC-001. | Critério de abuso (duas contas para a mesma pessoa, contra REQ-BOOK-007) | automated |
| REQ-ACC-004 | Ao ser criada, a conta recebe como nome a parte do e-mail antes do @, transformada como em Fórmulas: "maria.souza@empresa.com.br" vira "Maria Souza". | Dono do produto, 2026-12-11 | automated |
| REQ-ACC-005 | Logo depois de a conta ser criada, antes de qualquer outra página, a pessoa vê a boas-vindas com o nome de REQ-ACC-004 já preenchido. Ela pode corrigi-lo, com as regras de REQ-ACC-006, e confirma. Até confirmar, a boas-vindas aparece no lugar de qualquer página do sistema, inclusive se ela fechar o navegador e voltar depois; nesse tempo ela não consegue reservar nem abrir outra tela, mas pode sair (REQ-ACC-014). Se o nome de REQ-ACC-004 sai vazio, o campo vem vazio e ela precisa escrever um. Se ela confirma em dois navegadores, vale o último a confirmar. Depois de confirmar, ela vê a página que tentou abrir ou, se não tentou nenhuma, a grade. A boas-vindas não aparece de novo, nem depois de reativar a conta. | Dono do produto, 2026-12-11 | automated |
| REQ-ACC-006 | A pessoa muda o próprio nome em "Minha conta". O nome é obrigatório, em uma linha só, com 1 a 60 caracteres, sem os espaços do começo e do fim, e pode ser igual ao de outra pessoa. O novo nome aparece na hora em todas as reservas dela, inclusive as já feitas; cada e-mail usa o nome que a pessoa tem no momento em que é enviado. Se a pessoa salva em duas abas ao mesmo tempo, vale o último a salvar. O administrador também corrige o nome de qualquer pessoa, com as mesmas regras, em [Pessoas](pessoas.md) (por exemplo, um nome que imita o de um colega); a pessoa pode mudá-lo de novo depois. | Dono do produto, 2026-12-11 | automated |
| REQ-ACC-007 | "Minha conta" pode ser aberta de qualquer tela. Nela, a pessoa vê o próprio nome (que pode mudar), o e-mail (que não pode mudar), o papel ("Colaborador" ou "Administrador") e a opção Sair. | Dono do produto, 2026-12-11 | automated |
| REQ-ACC-008 | Há dois papéis. O colaborador vê a grade, reserva, altera e cancela as próprias reservas ([Reservas de salas](reservas-de-salas.md)). O administrador faz tudo o que o colaborador faz e também cuida do calendário ([Calendário de funcionamento](calendario-de-funcionamento.md)), das salas ([Salas](salas.md)), das reservas de todos ([Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md)) e das pessoas ([Pessoas](pessoas.md)). Toda conta nasce colaborador, exceto a de um administrador da instalação (REQ-ACC-010). | Dono do produto, 2026-12-08 | automated |
| REQ-ACC-009 | As opções e telas de administrador só aparecem para administradores. Quando o papel de uma pessoa muda, a mudança vale a partir da primeira ação dela depois da mudança, mesmo que uma tela de administrador já esteja aberta, sem precisar sair e entrar: um pedido de administrador feito por quem deixou de sê-lo é recusado com o erro da própria tela (por exemplo, ERR-CAL-006 ou ERR-ROOM-010). | Critério de abuso (ex-administrador) | automated |
| REQ-ACC-010 | Na instalação se define uma lista de administradores da instalação, com pelo menos um e-mail de domínio da empresa; nenhuma tela muda essa lista. A conta de um e-mail da lista é sempre ativa e administradora: nasce administradora no primeiro acesso, inclusive depois de uma exclusão, e nenhuma tela a rebaixa, desativa ou exclui. Quando a lista muda, cada conta atingida sente a mudança na primeira ação ou entrada dela depois que a nova lista passa a valer. Um e-mail que entra na lista passa a administrador e, se a conta estava desativada, volta a ser ativa. Um e-mail que sai da lista passa a colaborador: perde as opções e telas de administrador, mesmo que uma delas esteja aberta (REQ-ACC-009), continua ativo e pode ser promovido de novo em [Pessoas](pessoas.md) como qualquer colaborador. | Dono do produto, 2026-12-11 | automated |
| REQ-ACC-011 | Toda tela do sistema exige ter entrado. Quem não entrou, ou cuja sessão terminou, é levado à entrada e, depois de entrar, volta à página que tentou abrir. A grade é um exemplo (REQ-BOOK-023). | Critério de abuso (curioso de fora) | automated |
| REQ-ACC-012 | Depois de entrar, a pessoa continua conectada naquele navegador até passar 30 dias sem uso, no computador e no celular. Cada navegador tem a sua sessão; não há limite de aparelhos conectados ao mesmo tempo. | Dono do produto, 2026-12-11; Plataforma, Autenticação (sessão com validade limitada) | automated |
| REQ-ACC-013 | Uma ação pedida com a sessão terminada (por prazo, por ter saído em outra aba ou por desativação) não grava nada: a pessoa vê ERR-ACC-003 e é levada à entrada. Depois de entrar, volta à página em que estava (na grade, a mesma semana), sem refazer a ação. | Alerta da revisão de Reservas de salas (sessão expirada), 2026-12-10 | automated |
| REQ-ACC-014 | A opção Sair aparece em todas as telas, inclusive na boas-vindas. Sair encerra na hora a sessão daquele navegador, em todas as abas dele, e leva à entrada com a mensagem "Você saiu.". Sessões em outros aparelhos continuam. Depois de sair, voltar pelo navegador não mostra nenhuma página do sistema: leva à entrada, sem mensagem de erro. | Dono do produto, 2026-12-11; Plataforma, Autenticação (saída que encerra a sessão) | automated |
| REQ-ACC-015 | Uma conta está ativa, desativada ou excluída. Só o administrador desativa, reativa e exclui, em [Pessoas](pessoas.md); a única outra forma de reativar é o e-mail entrar na lista da instalação (REQ-ACC-010). Só se exclui uma conta desativada que não tem reservas futuras; reservas em andamento ou já terminadas não impedem. A pessoa não desativa nem exclui a própria conta. | Dono do produto, 2026-12-08 e 2026-12-11 (mesmo padrão de REQ-ROOM-012) | automated |
| REQ-ACC-016 | Quando a conta é desativada, todas as sessões da pessoa terminam na hora, em todos os aparelhos: o próximo uso dela recebe ERR-ACC-003. Ela não entra por nenhuma forma de entrar (ERR-ACC-002), deixa de ser administrador e não recebe mais nenhum e-mail do sistema, inclusive os que seriam sobre as reservas dela. A única exceção são os e-mails da própria entrada, enviados como a qualquer e-mail da empresa, para não revelar a desativação antes da comprovação (REQ-ACC-022). | Critério de abuso (ex-colaborador); REQ-BOOK-024; REQ-CAL-011 | automated |
| REQ-ACC-017 | Desativar a conta não cancela as reservas da pessoa. As reservas por acontecer continuam na grade com o nome dela, sem nenhum aviso, e só o administrador as cancela, em [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md). | Dono do produto, 2026-12-11 (desativar não cancela; não expor a saída da pessoa) | automated |
| REQ-ACC-018 | Quando a conta é reativada, a pessoa volta a poder entrar, com o mesmo nome e as reservas que ainda existirem, como colaborador, mesmo que antes fosse administrador (exceto um administrador da instalação, REQ-ACC-010). | Dono do produto, 2026-12-11 | automated |
| REQ-ACC-019 | Uma conta excluída deixa de existir e não pode ser recuperada. As reservas que ela teve (em andamento ou já terminadas, porque as futuras impedem a exclusão, REQ-ACC-015) continuam com o nome que ela tinha ao ser excluída, onde quer que apareçam. Se o mesmo e-mail entrar de novo, nasce uma conta nova (REQ-ACC-002, 004 e 005), de colaborador (ou de administrador, se o e-mail está na lista da instalação, REQ-ACC-010), sem nenhuma ligação com a antiga nem com as reservas dela. | Dono do produto (mesmo padrão de REQ-ROOM-013) | automated |
| REQ-ACC-020 | Se um domínio deixa de ser da empresa (REQ-ACC-001), as contas com e-mail desse domínio não entram mais (ERR-ACC-001), as sessões delas terminam na primeira ação depois disso (ERR-ACC-003) e elas não recebem mais e-mails do sistema. As reservas delas continuam como as de uma pessoa desativada (REQ-ACC-017). | Plataforma, Autenticação | automated |
| REQ-ACC-021 | Ninguém muda o e-mail de uma conta, nem o administrador. O colaborador não muda o nome, o papel nem a situação de outra pessoa: a tela não oferece; um pedido feito fora da tela para mudar o nome de outra pessoa é recusado com ERR-ACC-005, e os de papel e situação são recusados por [Pessoas](pessoas.md), que só o administrador usa. De outras pessoas, o colaborador vê só o nome, nas reservas. | Critério de abuso (colega curioso) | automated |
| REQ-ACC-022 | Antes de a pessoa comprovar que recebe e-mails no endereço, a entrada não revela se aquele e-mail tem conta, se foi desativado ou se é de administrador. ERR-ACC-002 só aparece depois da comprovação. | Critério de abuso (descobrir quem saiu da empresa) | automated |

## Erros

As mensagens de cada erro estão em Mensagens. Em todos os erros, nada é gravado.

| ID | Quando acontece | Causa | Como resolver | Verificação |
|---|---|---|---|---|
| ERR-ACC-001 | Ao entrar, em qualquer forma de entrar | O e-mail não é de um domínio da empresa, ou tem "+" antes do @, ou o domínio deixou de ser da empresa | Usar o e-mail da empresa, sem "+" | automated |
| ERR-ACC-002 | Ao entrar, depois de comprovar o e-mail | A conta foi desativada | Se voltou à empresa, pedir a um administrador que reative a conta | automated |
| ERR-ACC-003 | Ao abrir uma página ou fazer uma ação | A sessão terminou: 30 dias sem uso, saída em outra aba, conta desativada ou domínio que deixou de ser da empresa | Entrar de novo e refazer a ação | automated |
| ERR-ACC-004 | Ao salvar o nome, na boas-vindas ou em "Minha conta" | Nome vazio (ou só com espaços) ou com mais de 60 caracteres | Escrever um nome de 1 a 60 caracteres | automated |
| ERR-ACC-005 | Ao mudar o nome de outra pessoa | Quem pede não é dono da conta nem administrador (a tela não oferece; acontece com um pedido feito fora da tela) | Mudar só o próprio nome; para corrigir o de outra pessoa, pedir a um administrador | automated |
| ERR-ACC-006 | Ao criar a conta no primeiro acesso, ou ao salvar o nome na boas-vindas ou em "Minha conta" | O sistema não conseguiu gravar | Tentar de novo; se continuar, avisar um administrador | automated |
| ERR-ACC-007 | Ao abrir "Minha conta" | O sistema não conseguiu carregar a conta | Tentar de novo; se continuar, avisar um administrador | automated |

## Mensagens

{domínios} lista os domínios da empresa com @ na frente, separados por vírgula e o último por "ou", como "@empresa.com.br ou @empresa.com".

| Quando | Mensagem |
|---|---|
| Boas-vindas (REQ-ACC-005) | "Boas-vindas! É assim que o seu nome vai aparecer nas reservas. Confira e corrija se precisar." Botão: "Continuar" |
| Saída (REQ-ACC-014) | "Você saiu." |
| Nome salvo em "Minha conta" (REQ-ACC-006) | "Nome salvo. Ele já aparece nas suas reservas." |
| Erro ERR-ACC-001 | "Use o seu e-mail da empresa, terminado em {domínios}, sem \"+\"." |
| Erro ERR-ACC-002 | "Sua conta está desativada. Se você voltou à empresa, peça a um administrador para reativá-la." |
| Erro ERR-ACC-003 | "Sua sessão terminou. Entre de novo para continuar." |
| Erro ERR-ACC-004 | "O nome precisa ter de 1 a 60 caracteres." |
| Erro ERR-ACC-005 | "Você só pode mudar o seu próprio nome." |
| Erro ERR-ACC-006 | "Não foi possível salvar. Tente de novo em instantes." |
| Erro ERR-ACC-007 | "Não foi possível carregar a sua conta. Tente de novo em instantes." |

## Fórmulas

- **Nome inicial (REQ-ACC-004):** pega a parte do e-mail antes do @; troca ".", "_" e "-" por espaço; junta espaços seguidos em um só e tira os das pontas; deixa a primeira letra de cada palavra maiúscula e as outras minúsculas; corta em 60 caracteres e tira de novo os espaços do fim. Se não sobra nenhuma letra ou número (por exemplo, "_@"), o nome inicial fica vazio. Exemplos: "maria.souza@" → "Maria Souza"; "JOAO_PEDRO-lima@" → "Joao Pedro Lima"; "jsilva2@" → "Jsilva2". Acentos não podem ser adivinhados: a pessoa corrige na boas-vindas (REQ-ACC-005) ou em "Minha conta" (REQ-ACC-006).
- **Fim da sessão (REQ-ACC-012):** último uso naquele navegador + 30 dias (30 × 24 horas). Último uso às 10:00 de 2026-12-14 → a sessão termina às 10:00 de 2027-01-13, se não houver outro uso antes.

## Fora de escopo

- Formas de entrar, comprovação do e-mail e recuperação do acesso: cada forma de entrar tem o seu PRD variante.
- Ver as pessoas, corrigir nomes, mudar papéis, desativar, reativar e excluir contas: o administrador, em [Pessoas](pessoas.md).
- Cadastro prévio de pessoas pelo administrador, ou aprovação antes do primeiro uso: a conta nasce no primeiro acesso (REQ-ACC-002).
- Mudar os domínios da empresa ou a lista de administradores da instalação por uma tela: são definidos na instalação ([Plataforma](../system/plataforma.md)).
- Mostrar ao colaborador quem são os administradores: a empresa divulga por fora do sistema.
- Mudar o e-mail de uma conta: quem troca de e-mail entra com o novo como conta nova, e o administrador desativa a antiga.
- Foto, telefone, departamento, cargo ou outros dados de perfil.
- Desativar ou excluir a própria conta.
- Impedir que o e-mail de uma conta excluída crie uma conta nova: a exclusão limpa o cadastro, não bloqueia. Quem sai da empresa perde a caixa de e-mail; se ainda a tiver, o administrador desativa a conta nova.
- Ver os aparelhos conectados ou sair de todos de uma vez.
- Desativação automática por tempo sem uso, ou ligada ao cadastro de funcionários da empresa: o administrador fica sabendo da saída por fora do sistema e desativa a conta. Até lá, quem saiu continua com acesso.
- E-mails da Conta, inclusive ao mudar de papel ou ao ser desativado.
- Aviso na grade de que a reserva é de uma pessoa desativada: revelaria a todos que a pessoa saiu da empresa.
- Lista das próprias reservas em "Minha conta": as reservas são vistas na grade ([Reservas de salas](reservas-de-salas.md)).
- Histórico de mudanças de nome, papel ou situação.

## Checklist

| Item | Onde |
|---|---|
| Valores e limites | Um ou mais domínios da empresa (REQ-ACC-001); uma conta por e-mail, sem "+" (REQ-ACC-003); nome de 1 a 60 caracteres, repetição permitida (REQ-ACC-006); dois papéis (REQ-ACC-008); pelo menos um administrador da instalação (REQ-ACC-010); excluir só conta desativada sem reservas futuras (REQ-ACC-015); sessão de 30 dias sem uso, sem limite de aparelhos (REQ-ACC-012) |
| Prazos com o que os conta | Quando acontece e Fórmulas: a sessão conta do último uso; nome, papel, desativação e saída valem na hora ou no próximo uso, no fuso da empresa |
| Mensagens | Mensagens |
| Fórmulas | Fórmulas: nome inicial e fim da sessão |
| Saída e cancelamento de cada estado visível | Boas-vindas: confirmar o nome, corrigido ou não, ou sair (REQ-ACC-005, 014); fechar o navegador não perde nada, a boas-vindas volta. Conta ativa: mudar o nome, sair (REQ-ACC-006, 014); desativação e mudança de papel são do administrador, em [Pessoas](pessoas.md). Conta desativada: o administrador reativa ou exclui (REQ-ACC-015, 018, 019), ou o e-mail entra na lista da instalação (REQ-ACC-010). Conta excluída: sem saída; o e-mail pode criar conta nova (REQ-ACC-019). Sessão terminada: entrar de novo e voltar à página (REQ-ACC-011, 013). Sem administrador: os administradores da instalação não podem ser rebaixados, desativados nem excluídos por nenhuma tela (REQ-ACC-010); só acontece se o domínio de todos eles deixar de ser da empresa (REQ-ACC-020), e a saída é corrigir a lista na instalação ([Plataforma](../system/plataforma.md)) |
| Qualidade que o cliente percebe, com números | Saída e desativação valem no próximo uso, sem atraso (REQ-ACC-014, 016). Fora isso, não se aplica além do que vale para todo o sistema: "Minha conta" é tela de uso raro |
| O que não pode acontecer | Alguém de fora da empresa ter conta (REQ-ACC-001); criar a conta de um colega (REQ-ACC-002); a mesma pessoa ter duas contas (REQ-ACC-003); reservar antes de conferir o nome (REQ-ACC-005); excluir conta com reservas futuras (REQ-ACC-015); ficar sem administrador (REQ-ACC-010); ex-colaborador continuar entrando ou recebendo e-mails (REQ-ACC-016); ex-administrador agir como administrador (REQ-ACC-009, 016); colaborador mudar nome, papel ou situação de outra pessoa, ou o e-mail de qualquer conta (REQ-ACC-021); descobrir na entrada quem foi desativado (REQ-ACC-022); ver qualquer página sem ter entrado ou depois de sair (REQ-ACC-011, 014); reserva cancelada por desativar a conta (REQ-ACC-017) |
