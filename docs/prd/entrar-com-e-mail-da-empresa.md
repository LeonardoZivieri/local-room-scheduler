---
id: PRD-LOGIN
type: prd
title: Entrar com e-mail da empresa
description: "Como o colaborador entra, inclusive no primeiro acesso, digitando o e-mail da empresa e um código de 6 dígitos recebido por e-mail: validade e tentativas do código, limite de pedidos, o que acontece depois de entrar e os erros que pode encontrar."
prefix: LOGIN
audience: colaborador
version: 1.3.0
status: approved
owner: Product
---

# Entrar com e-mail da empresa

## Problema

A planilha de reservas não sabe quem está escrevendo: qualquer um abre, escreve qualquer nome e apaga o de outra pessoa. Para que cada reserva tenha dono, o colaborador precisa se identificar, e isso tem de ser simples o bastante para não atrapalhar quem só quer reservar uma sala.

Evidência: relato do dono do produto em 2026-12-08 sobre o processo atual com a planilha; ele pediu que as pessoas entrem com o e-mail da empresa. Não há link: a fonte é o relato do dono do produto.

## Público e escopo

Base: [Conta](conta.md).

Quem age é o colaborador, no navegador do computador ou do celular. Este PRD cobre só o que é próprio de entrar com o e-mail da empresa: a pessoa digita o e-mail, recebe um código de 6 dígitos por e-mail e o digita no mesmo navegador. É assim no primeiro acesso e em toda entrada. Não há senha: recuperar o acesso é entrar de novo com um novo código. Quem pode ter conta, papéis, sessão, saída e desativação ficam na [Conta](conta.md).

Já decidido na [Conta](conta.md), que este PRD cita em vez de repetir:

- a conta nasce no primeiro acesso, sem cadastro prévio, só depois que a pessoa comprova que recebe e-mails no endereço (REQ-ACC-002); aqui, a comprovação é digitar o código certo;
- antes da comprovação, a entrada não revela se o e-mail tem conta, se foi desativado ou se é de administrador (REQ-ACC-022); por isso o e-mail com o código também vai para contas desativadas, a única exceção de REQ-ACC-016;
- os erros de e-mail de fora da empresa e de conta desativada, com as mensagens, são ERR-ACC-001 e ERR-ACC-002; este PRD os mostra nas suas etapas;
- depois de entrar, a pessoa volta à página que tentou abrir (REQ-ACC-011); no primeiro acesso, antes passa pela boas-vindas (REQ-ACC-005);
- a sessão dura 30 dias desde o último uso (REQ-ACC-012), então entrar de novo é raro.

E-mails que este PRD envia, seguindo [E-mails do sistema](e-mails-do-sistema.md): o código para entrar (REQ-LOGIN-009). Ele não é uma confirmação, não pode ser desligado (REQ-MAIL-011) e não passa para nenhuma tela quando o envio desiste (REQ-MAIL-015).

Termos:

- **Código:** 6 dígitos enviados por e-mail para comprovar que a pessoa recebe e-mails no endereço.
- **Pedido de código:** cada vez que a pessoa pede um código, pela tela de e-mail ou por "Enviar outro código".
- **Navegador:** o navegador em um aparelho, como na sessão de [Conta](conta.md) (REQ-ACC-012); abas do mesmo navegador são o mesmo navegador, e uma janela anônima ou o mesmo navegador com os dados apagados contam como outro navegador.
- **Pedido aceito:** pedido de código que enviou um código; pedidos recusados (ERR-LOGIN-001, 004, 005 e ERR-ACC-001) não contam para nenhum prazo nem limite.
- "Agora" e horários são sempre no fuso da empresa, como definido em [Reservas de salas](reservas-de-salas.md).

## Quando acontece

| Gatilho | O que acontece | Contado a partir de |
|---|---|---|
| A pessoa pede um código | O e-mail com o código sai em até 1 minuto (REQ-MAIL-007) | Momento do pedido |
| Passam 10 minutos | O código deixa de valer, e o e-mail dele deixa de ser tentado | Momento do pedido daquele código |
| Passam 60 segundos | "Enviar outro código" fica disponível | Pedido aceito mais recente para aquele e-mail naquele navegador |
| 5 pedidos aceitos para o mesmo e-mail em 1 hora | Novos pedidos são recusados até o mais antigo dos 5 completar 1 hora | Momento de cada pedido aceito |
| A pessoa digita o código certo | Ela entra, ou vê a boas-vindas se o nome ainda não foi confirmado, ou vê ERR-ACC-001 se o domínio saiu da empresa, ou ERR-ACC-002 se a conta está desativada | Na hora |

Telas que a pessoa vê:

```mermaid
stateDiagram-v2
    [*] --> Email: abrir o sistema sem ter entrado
    Email --> Codigo: Enviar código, com e-mail da empresa
    Email --> Email: e-mail inválido ou de fora da empresa
    Codigo --> Codigo: código errado ou que não vale mais, falha ao gravar, ou Enviar outro código
    Codigo --> Email: Usar outro e-mail, ou recarregar quando nenhum código vale mais
    Codigo --> BoasVindas: código certo com nome ainda não confirmado, a sessão começa
    Codigo --> Dentro: código certo
    Codigo --> Email: código certo de conta desativada ou de domínio que saiu da empresa
    BoasVindas --> Dentro: confirmar o nome
    Dentro --> [*]
```

## Requisitos

| ID | Requisito | Fonte | Verificação |
|---|---|---|---|
| REQ-LOGIN-001 | Quem abre o sistema sem ter entrado vê a tela de entrada, com o campo de e-mail e o botão "Enviar código"; quem já entrou naquele navegador e abre a tela de entrada vai à grade (ou à boas-vindas, se ainda não confirmou o nome, REQ-ACC-005). O e-mail é aceito sem os espaços das pontas e sem diferenciar maiúsculas (REQ-ACC-003), e é mostrado assim, em minúsculas. Um texto sem exatamente um "@", sem nada antes ou depois dele, ou com espaço no meio recebe ERR-LOGIN-001; qualquer outro texto passa à checagem de domínio, e um e-mail de fora da empresa ou com "+" recebe ERR-ACC-001. Nos dois casos nenhum código é enviado e a pessoa continua na tela, com o texto que digitou, sem mudanças; o e-mail aparece em minúsculas e sem os espaços das pontas só na tela do código. A tela de entrada também mostra as mensagens de [Conta](conta.md) que levam a ela ("Você saiu.", ERR-ACC-003). | Dono do produto, 2026-12-12; REQ-ACC-001, 003, 013, 014 | automated |
| REQ-LOGIN-002 | Com um e-mail da empresa, o sistema envia o código para esse e-mail e mostra a tela do código, com o e-mail. Se já houve um pedido aceito para o mesmo e-mail naquele navegador há menos de 60 segundos, nenhum código novo é enviado: a pessoa vai à tela do código, com a contagem de REQ-LOGIN-006. Ir à tela do código por esse desvio torna aquele e-mail o do pedido aceito mais recente naquele navegador (REQ-LOGIN-008). Isso vale antes do limite por hora: dentro desses 60 segundos ela nunca recebe ERR-LOGIN-004. A exceção é quando nenhum código daquele e-mail vale mais naquele navegador (REQ-LOGIN-004): então o pedido envia um código novo, mesmo dentro dos 60 segundos, conta para o limite por hora e, se for o sexto da hora, recebe ERR-LOGIN-004. A ordem ao pedir é: ERR-LOGIN-001; ERR-ACC-001; o desvio dos 60 segundos; ERR-LOGIN-004. Clicar duas vezes em "Enviar código" faz um pedido só. A tela, a mensagem, o e-mail enviado e o tempo de resposta (a diferença entre os tempos médios de cada caso fica abaixo de 20 milissegundos, medida em 100 pedidos de cada, num ambiente de teste sem o limite de pedidos) não dependem de o e-mail ter conta ou não, de a conta estar ativa ou desativada, nem de ser de colaborador ou de administrador (REQ-ACC-022). | Dono do produto, 2026-12-12; REQ-ACC-022 | automated |
| REQ-LOGIN-003 | Cada código tem 6 dígitos sorteados, vale enquanto não passaram 10 minutos desde o pedido e só funciona no navegador em que foi pedido, para o e-mail para o qual foi pedido. Todos os códigos pedidos naquele navegador para aquele e-mail que ainda valem são aceitos; o primeiro usado com acerto faz todos os outros códigos daquele e-mail, em qualquer navegador, deixarem de valer. Espaços e hífens digitados no código são ignorados; o que sobra precisa ter 6 dígitos, senão a pessoa vê ERR-LOGIN-006, que não conta como tentativa. No celular, o campo do código abre o teclado numérico e aceita colar; o campo se identifica ao navegador como código de uso único, para o preenchimento automático onde o aparelho oferecer. O teste confere o teclado numérico, o colar e essa identificação, não o preenchimento em cada aparelho. Clicar duas vezes em "Entrar" confere o código uma vez só. Se o sistema não consegue gravar o pedido ou conferir o código, a pessoa vê ERR-LOGIN-005 na mesma tela, com o que digitou. | Dono do produto, 2026-12-12 | automated |
| REQ-LOGIN-004 | Um código de 6 dígitos que não é nenhum dos códigos pedidos naquele navegador para aquele e-mail, inclusive um código de outro navegador ou de outro e-mail, é um erro: recebe ERR-LOGIN-002, com quantas tentativas restam. Os erros contam por e-mail e por navegador, somando todos os códigos daquele e-mail naquele navegador, e só voltam a zero quando nenhum desses códigos vale mais. O quinto erro recebe ERR-LOGIN-003, com o texto do quinto erro: todos os códigos daquele e-mail naquele navegador deixam de valer, e a pessoa precisa enviar outro código, que começa com 5 tentativas. Quando nenhum código daquele e-mail naquele navegador vale mais (passaram os 10 minutos, um deles foi usado ou houve o quinto erro), qualquer código de 6 dígitos digitado, certo ou errado, recebe ERR-LOGIN-003 e não conta como erro; um texto que não tem 6 dígitos recebe antes ERR-LOGIN-006 (REQ-ACCESS-013). | Dono do produto, 2026-12-12 | automated |
| REQ-LOGIN-005 | Um código pedido naquele navegador para aquele e-mail que já foi usado, que passou dos 10 minutos ou que deixou de valer por REQ-LOGIN-003 ou 004 recebe ERR-LOGIN-003 e não conta como erro. A pessoa continua na tela do código, com "Enviar outro código" (REQ-LOGIN-006). A exceção é a repetição do mesmo pedido que já deu certo, da mesma tela (REQ-ACCESS-011), como tentar de novo depois de ERR-ACCESS-001: a pessoa vai à página (ou à boas-vindas), já com a sessão, como na segunda aba de REQ-LOGIN-007. Se a primeira resposta foi ERR-ACC-001 ou ERR-ACC-002, a repetição mostra o mesmo erro. | Dono do produto, 2026-12-12 | automated |
| REQ-LOGIN-006 | Na tela do código, "Enviar outro código" fica disponível 60 segundos depois do pedido aceito mais recente para aquele e-mail naquele navegador, ou antes, assim que nenhum código daquele e-mail vale mais; até lá, a tela mostra quantos segundos faltam. Um pedido para outro e-mail, depois de "Usar outro e-mail", não espera. Cada e-mail aceita até 5 pedidos em 1 hora, somando todos os navegadores; o sexto recebe ERR-LOGIN-004, na tela em que foi feito, com o horário em que poderá pedir de novo (o pedido mais antigo dos 5 mais 1 hora, arredondado para cima ao minuto), e nenhum código é enviado. O limite vale igual para qualquer e-mail da empresa (REQ-ACC-022). Um colega que pede 5 códigos com o e-mail de outra pessoa a impede de pedir códigos por 1 hora: o dono do produto aceitou esse risco em 2026-12-12, porque a sessão dura 30 dias e quem já entrou não é afetado. | Dono do produto, 2026-12-12 | automated |
| REQ-LOGIN-007 | Com o código certo, a comprovação está feita (REQ-ACC-002), e o sistema decide nesta ordem: se o domínio do e-mail deixou de ser da empresa depois do pedido, a pessoa vê ERR-ACC-001 (REQ-ACC-020), não entra e volta à tela de e-mail, com o e-mail preenchido, com conta ou sem; senão, se a conta está desativada, vê ERR-ACC-002, não entra e volta à tela de e-mail, com o e-mail preenchido. Nesses dois casos o código conta como usado, e os outros daquele e-mail deixam de valer (REQ-LOGIN-003); senão, se ainda não há conta, ela é criada (REQ-ACC-002); se a criação falha, a pessoa vê ERR-ACC-006, continua na tela do código, e esse código e os outros daquele e-mail continuam valendo para tentar de novo. Com a conta ativa, a sessão daquele navegador começa (REQ-ACC-012), e a pessoa vê a boas-vindas se ainda não confirmou o nome (REQ-ACC-005); senão, vai à página que tentou abrir, ou à grade se não tentou abrir nenhuma (REQ-ACC-011). Uma segunda aba do mesmo navegador que estava na tela do código, ao fazer qualquer ação ou ser recarregada, vai à página que tentou abrir, ou à grade, já com a sessão (ou à boas-vindas, se a pessoa ainda não confirmou o nome). A página que a pessoa tentou abrir fica guardada naquele navegador até ela entrar, inclusive ao recarregar ou fechar e abrir o navegador. | Dono do produto, 2026-12-12; REQ-ACC-002, 005, 011, 012, 020 | automated |
| REQ-LOGIN-008 | A tela do código tem "Usar outro e-mail", que volta à tela de e-mail com o e-mail anterior preenchido; os códigos já pedidos continuam valendo até o prazo. Se a pessoa está na tela do código e recarrega a página, ou fecha e abre o navegador, vê de novo a tela do código do e-mail do pedido aceito mais recente naquele navegador, enquanto algum código desse e-mail vale; depois, vê a tela de e-mail, preenchida com esse e-mail. Quem está na tela de e-mail continua nela ao recarregar ou ao fechar e abrir o navegador, com o campo preenchido com o e-mail do pedido aceito mais recente naquele navegador, se houver, ou vazio. | Dono do produto, 2026-12-12 | automated |
| REQ-LOGIN-009 | O e-mail do código tem o assunto e o corpo de Mensagens, sem link, iguais para qualquer e-mail da empresa (REQ-ACC-022), e segue [E-mails do sistema](e-mails-do-sistema.md). O código nunca aparece no assunto nem na tela do sistema. | Dono do produto, 2026-12-12 | automated |
| REQ-LOGIN-010 | O e-mail do código só é tentado enquanto o código vale, com no máximo 1 minuto entre uma tentativa e a seguinte; quando o servidor de e-mail volta a aceitar, o e-mail sai em até 1 minuto; se o servidor de e-mail não aceita em 10 minutos, o sistema desiste sem avisar ninguém (REQ-MAIL-015). Um e-mail que chega depois disso traz um código que recebe ERR-LOGIN-003. | Dono do produto, 2026-12-12 | automated |

## Erros

| ID | Quando | Causa | Como resolver | Verificação |
|---|---|---|---|---|
| ERR-LOGIN-001 | Ao enviar o código | O texto digitado não tem exatamente um "@", não tem nada antes ou depois dele, ou tem espaço no meio | Digitar o e-mail completo | automated |
| ERR-LOGIN-002 | Ao digitar o código | O código não confere, e foi o primeiro ao quarto erro | Conferir o código no e-mail mais recente e digitar de novo | automated |
| ERR-LOGIN-003 | Ao digitar o código | O código já foi usado, passou de 10 minutos, ou deixou de valer por outro código usado ou por 5 erros; ou foi o quinto erro; ou nenhum código daquele e-mail vale mais naquele navegador (REQ-LOGIN-004). A repetição de um pedido que já deu certo não recebe este erro (REQ-LOGIN-005) | Enviar outro código | automated |
| ERR-LOGIN-004 | Ao enviar um código | Já foram 5 pedidos aceitos para esse e-mail na última hora | Esperar até o horário mostrado | automated |
| ERR-LOGIN-005 | Ao enviar ou conferir o código | O sistema não conseguiu gravar o pedido ou conferir o código; nada muda e nenhuma tentativa é contada | Tentar de novo em instantes; se continuar, avisar um administrador | automated |
| ERR-LOGIN-006 | Ao digitar o código | O que foi digitado, sem os espaços e os hífens, não tem 6 dígitos (vazio, mais curto, mais longo ou com letras); não conta como tentativa | Digitar os 6 dígitos do e-mail | automated |

## Mensagens

Horários como 14:00, no fuso da empresa.

| Situação | Texto |
|---|---|
| Tela de e-mail (REQ-LOGIN-001) | Título "Entrar". Campo "E-mail da empresa". Botão "Enviar código". |
| Tela do código (REQ-LOGIN-002) | "Enviamos um código de 6 dígitos para {e-mail}. Ele vale por 10 minutos, só neste navegador. Se não chegar, confira a caixa de spam." Campo "Código". Botões "Entrar", "Enviar outro código" (antes de 60 s: "Enviar outro código em {s} s") e "Usar outro e-mail". |
| Outro código enviado (REQ-LOGIN-006; só depois de "Enviar outro código": quem chega pela tela de e-mail, inclusive pelo desvio dos 60 segundos, vê o texto da tela do código) | "Enviamos outro código para {e-mail}." Quando algum código anterior ainda vale, mais: "Os anteriores continuam valendo até o fim dos 10 minutos." |
| Erro ERR-LOGIN-001 | "Digite um e-mail completo, como nome@{primeiro domínio da empresa}.", com o primeiro domínio na ordem definida na instalação |
| Erro ERR-LOGIN-002 | "Código incorreto. Você ainda tem {n} tentativas." [singular: "Código incorreto. Você ainda tem 1 tentativa."] |
| Erro ERR-LOGIN-003 | "Esse código não vale mais. Envie outro código." No quinto erro (REQ-LOGIN-004): "Você errou o código 5 vezes. Envie outro código." |
| Erro ERR-LOGIN-004 | "Você pediu muitos códigos. Tente de novo às {hora}." |
| Erro ERR-LOGIN-005 | "Não foi possível concluir. Tente de novo em instantes." |
| Erro ERR-LOGIN-006 | "Digite os 6 dígitos do código." |

E-mail (o restante do corpo segue o padrão de [E-mails do sistema](e-mails-do-sistema.md)):

| E-mail | Assunto do e-mail | Corpo |
|---|---|---|
| Código para entrar (REQ-LOGIN-009) | "Código para entrar no sistema de reservas" | "Seu código para entrar é: {código}. Ele vale por 10 minutos, só no navegador em que você pediu. Nunca passe este código a ninguém, nem a um administrador. Se você não pediu, ignore este e-mail: ninguém entra sem o código." |

## Fora de escopo

- Senha, e "Esqueci a senha": o dono do produto escolheu, em 2026-12-12, o código por e-mail, sem nada para esquecer.
- Link por e-mail que entra sozinho: entraria no aparelho em que o e-mail foi aberto, e filtros de e-mail que abrem links poderiam gastá-lo.
- Entrar com a conta Google ou Microsoft da empresa: seria outra forma de entrar, com o seu próprio PRD variante.
- Código por SMS ou por aplicativo autenticador.
- Código no assunto do e-mail: o dono do produto preferiu, em 2026-12-12, só no corpo.
- Lembrar o aparelho além da sessão de 30 dias de [Conta](conta.md).
- Aviso à pessoa de que alguém pediu códigos com o e-mail dela além do próprio e-mail do código.
- Esconder o e-mail na tela do código ao reabrir o navegador num computador compartilhado (REQ-LOGIN-008): risco aceito, porque o e-mail é da empresa e o código só vale por 10 minutos naquele navegador.
- Contar os erros de código entre navegadores: uma janela anônima é outro navegador e começa sem erros, mas precisa de códigos próprios, limitados a 5 pedidos por hora por e-mail (REQ-LOGIN-006).
- Impedir que um colega bloqueie os pedidos de código de outra pessoa por 1 hora: risco aceito pelo dono do produto em 2026-12-12 (REQ-LOGIN-006).

## Perguntas em aberto

Nenhuma.

## Checklist

| Item | Onde |
|---|---|
| Valores e limites | Código de 6 dígitos, 10 minutos, um navegador (REQ-LOGIN-003); 5 códigos errados (REQ-LOGIN-004); 60 segundos entre pedidos e 5 pedidos aceitos por hora por e-mail (REQ-LOGIN-006); nova tentativa de envio a cada 1 minuto (REQ-LOGIN-010) |
| Prazos com o que os conta | Quando acontece: 10 minutos desde o pedido de cada código; 60 segundos desde o pedido mais recente para o e-mail no navegador; 1 hora desde cada pedido; e-mail em até 1 minuto desde o pedido (REQ-MAIL-007) |
| Mensagens | Mensagens |
| Fórmulas | Não se aplica |
| Saída e cancelamento de cada estado visível | Tela de e-mail: enviar o código, ou fechar o navegador. Tela do código: digitar o código, enviar outro (também depois de um código que não vale mais), usar outro e-mail ou fechar; fechar e voltar dentro do prazo retoma a tela (REQ-LOGIN-008). Limite de pedidos: esperar o horário mostrado (REQ-LOGIN-006). Conta desativada ou domínio que saiu da empresa: volta à tela de e-mail (REQ-LOGIN-007) |
| Qualidade que o cliente percebe, com números | E-mail do código em até 1 minuto (REQ-MAIL-007); fora isso, não se aplica além do que vale para todo o sistema |
| O que não pode acontecer | Entrar sem receber o código no e-mail (REQ-LOGIN-003, 007); usar em outro aparelho um código visto por outra pessoa (REQ-LOGIN-003); adivinhar o código por tentativas (REQ-LOGIN-004, 006); encher a caixa de um colega de códigos (REQ-LOGIN-006); descobrir na entrada quem tem conta ou foi desativado (REQ-LOGIN-002, 006, 009); o código aparecer na tela ou no assunto (REQ-LOGIN-009); conta desativada entrar (REQ-LOGIN-007) |
