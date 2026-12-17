---
id: PRD-MAILFAIL
type: prd
title: Envios de e-mail que falharam
description: "Como o administrador vê os e-mails sobre reservas que não saíram depois das novas tentativas, sabe quantos são por um número no acesso à tela, e decide reenviar ou ignorar, um a um ou todos; os ignorados ficam em uma aba própria, e tudo some depois de 7 dias."
prefix: MAILFAIL
audience: administrador
version: 1.3.0
status: approved
owner: Product
---

# Envios de e-mail que falharam

## Problema

Quando o servidor de e-mail da empresa fica fora do ar por mais de 1 hora, o sistema desiste de enviar ([E-mails do sistema](e-mails-do-sistema.md), REQ-MAIL-007). A ação vale mesmo assim, mas a pessoa não fica sabendo dela, por exemplo de que o administrador cancelou uma reserva sua, e ninguém percebe que o aviso não chegou.

Evidência: decisões do dono do produto em 2026-12-12, nas sessões de E-mails do sistema e deste PRD. Não há link: a fonte é o relato do dono do produto.

## Público e escopo

Quem age e decide é o administrador, no navegador do computador. Este PRD cobre a tela dos envios que desistiram:

- ver os envios que falharam, e quantos são, sem abrir a tela;
- reenviar um envio, ou todos;
- ignorar um envio, ou todos, e reenviar depois um ignorado;
- quando um envio sai da tela sozinho.

Como o e-mail é, o prazo e as novas tentativas ficam em [E-mails do sistema](e-mails-do-sistema.md). Só chegam a esta tela e-mails sobre reservas: um e-mail para uma conta que já estava desativada ou excluída na tentativa nunca chega (REQ-MAIL-009), e os e-mails da forma de entrar também não (REQ-MAIL-015).

Efeitos em outros PRDs:

- quem não recebeu um aviso recebe o mesmo e-mail mais tarde, se o administrador reenviar; ele pode chegar depois de e-mails mais novos da mesma pessoa, e pode estar desatualizado (REQ-MAILFAIL-006); se o administrador ignorar, nunca recebe, como em qualquer falha de envio (REQ-BOOK-021, REQ-CAL-012, REQ-BKADM-011);
- desativar ou excluir uma conta, em [Pessoas](pessoas.md), tira os envios dela desta tela (REQ-MAILFAIL-009).

Termos:

- **Envio:** um e-mail sobre reservas que o sistema desistiu de enviar (REQ-MAIL-007), com a pessoa, o assunto e o momento da ação que o gerou.
- **Lista:** os envios que esperam uma decisão. **Ignorados:** os envios que um administrador ignorou.
- **{pessoa}:** como definido em [Pessoas](pessoas.md): nome e e-mail entre parênteses.
- Datas e horários como em [Reservas de salas](reservas-de-salas.md), no fuso da empresa.

## Quando acontece

| Gatilho | O que acontece | Contado a partir de |
|---|---|---|
| O sistema desiste de um e-mail sobre reservas | O envio entra na lista | Momento da desistência, 1 hora depois da ação (REQ-MAIL-007) |
| O administrador reenvia | O envio sai da lista ou de Ignorados e o e-mail volta às tentativas, como um e-mail novo | Momento do reenvio |
| O reenvio também desiste | O envio volta à lista | Momento da nova desistência, 1 hora depois do reenvio |
| Passam 7 dias corridos | O envio some da lista ou de Ignorados, sem ser enviado | Momento em que entrou na lista "A decidir" pela última vez; ignorar não recomeça a contagem |
| A conta da pessoa é desativada ou excluída | Os envios dela somem da lista e de Ignorados | Na hora |

Situações de um envio:

```mermaid
stateDiagram-v2
    [*] --> Lista: o sistema desiste do e-mail
    Lista --> Ignorados: ignorar, ou ignorar todos
    Lista --> Tentativas: reenviar, ou reenviar todos
    Ignorados --> Tentativas: reenviar
    Tentativas --> Lista: desiste de novo
    Tentativas --> [*]: o servidor aceita
    Lista --> [*]: 7 dias, ou conta desativada ou excluída
    Ignorados --> [*]: 7 dias, ou conta desativada ou excluída
```

## Requisitos

| ID | Requisito | Fonte | Verificação |
|---|---|---|---|
| REQ-MAILFAIL-001 | Só o administrador vê esta tela e faz as ações dela. O colaborador não tem acesso a ela (ERR-MAILFAIL-001), nem ao número de REQ-MAILFAIL-003. Quem não entrou é levado à entrada (REQ-ACC-011); uma ação pedida com a sessão terminada não grava nada (REQ-ACC-013); quem deixou de ser administrador perde o acesso no próximo uso (REQ-ACC-009). | Dono do produto, 2026-12-12; mesmo padrão de REQ-BKADM-001 | automated |
| REQ-MAILFAIL-002 | A tela tem o texto de Mensagens e duas abas, "A decidir ({n})" (a lista) e "Ignorados ({n})", com quantos envios cada uma tem. Cada linha mostra só: {pessoa}, o assunto do e-mail, a data e hora da ação que o gerou ("{data} às {hora}"), "Some em {data} às {hora}" (REQ-MAILFAIL-009) e os botões da linha: "Reenviar" e "Ignorar" em "A decidir", só "Reenviar" em "Ignorados". O {pessoa} e os nomes de sala no assunto são os do momento em que a tela é carregada. O corpo do e-mail não aparece em lugar nenhum da tela. As linhas vêm em ordem do momento exato da ação, a mais antiga primeiro; com o mesmo momento, na ordem em que entraram na lista. "Reenviar todos" e "Ignorar todos" ficam em "A decidir" e não aparecem quando ela está vazia. Todas as linhas aparecem, sem páginas. Uma aba sem envios mostra "Nenhum envio.". Ao abrir, a tela mostra "A decidir"; depois de uma ação ou de um erro, continua na aba em que estava. A tela mostra os envios como estavam quando foi carregada e é carregada de novo depois de cada ação que dá certo; se essa recarga falha, a mensagem de sucesso continua e a pessoa vê ERR-MAILFAIL-002. Depois de ERR-MAILFAIL-004, continua como estava. | Dono do produto, 2026-12-12 (evitar que o administrador veja o conteúdo de um e-mail) | automated |
| REQ-MAILFAIL-003 | O link para esta tela aparece para o administrador no alto de todas as telas do sistema, junto dos outros links de administrador e de "Minha conta", exceto na boas-vindas (REQ-ACC-005), e mostra quantos envios há na lista "A decidir" (os ignorados não contam), contados de novo a cada página carregada, com o texto de Mensagens. Com zero, ou se a contagem não pôde ser carregada, o link aparece sem número. | Dono do produto, 2026-12-12 | automated |
| REQ-MAILFAIL-004 | Na lista, o administrador reenvia um envio, sem pedido de confirmação. O envio sai da lista na hora e o e-mail volta às tentativas de [E-mails do sistema](e-mails-do-sistema.md), como se a ação tivesse sido gravada no momento do reenvio (REQ-MAIL-007, 008): sai em até 1 minuto, se nenhum e-mail mais antigo da mesma pessoa estiver esperando (REQ-MAIL-008), com novas tentativas por até 1 hora contadas do reenvio. O conteúdo é o de REQ-MAILFAIL-006. Se o sistema desiste de novo, o envio volta à lista, com a data e hora da ação original. O administrador vê "E-mail reenviado. Se não sair, ele volta para a lista." | Dono do produto, 2026-12-12 | automated |
| REQ-MAILFAIL-005 | Em "Ignorados", o administrador reenvia um envio, como em REQ-MAILFAIL-004. Não há "reenviar todos" em Ignorados, nem como devolver um ignorado à lista sem reenviá-lo. | Dono do produto, 2026-12-12 | automated |
| REQ-MAILFAIL-006 | O e-mail reenviado é o mesmo que teria saído na hora da ação: mesmo assunto, mesmo corpo e mesmo destinatário, sem aviso de atraso, mesmo que a reserva tenha mudado, sido cancelada ou terminado depois. Só os nomes da pessoa e da sala mudam: cada tentativa usa os nomes daquele momento (REQ-MAIL-007). Ele sai mesmo que a pessoa tenha desligado aquela confirmação depois da ação (REQ-MAIL-010). Ele pode chegar depois de e-mails mais novos da mesma pessoa, porque conta como gravado no momento do reenvio (REQ-MAIL-008). E-mails da mesma pessoa reenviados juntos, em "Reenviar todos", saem na ordem das ações originais. | Dono do produto, 2026-12-12 | automated |
| REQ-MAILFAIL-007 | Na lista, o administrador ignora um envio, sem pedido de confirmação. O envio passa na hora para "Ignorados", e nada é enviado. | Dono do produto, 2026-12-12 | automated |
| REQ-MAILFAIL-008 | Na lista, "Reenviar todos" e "Ignorar todos" pedem confirmação com o número de envios da lista. Ao desistir, nada muda. O número é o dos envios mostrados na tela carregada. Ao confirmar, cada envio mostrado na tela que está na lista no momento da confirmação é reenviado (REQ-MAILFAIL-004) ou ignorado (REQ-MAILFAIL-007), inclusive um que saiu e voltou à lista nesse meio-tempo; os mostrados que não estão mais na lista (reenviados ou ignorados por outro administrador, ou que sumiram por REQ-MAILFAIL-009) são pulados, e os que entraram na lista sem estar na tela não são incluídos. O administrador vê o resultado, com quantos foram reenviados ou ignorados e quantos foram pulados. Se o sistema não consegue gravar, nada do lote muda (ERR-MAILFAIL-004). | Dono do produto, 2026-12-12 | automated |
| REQ-MAILFAIL-009 | Um envio some da lista e de "Ignorados", sem ser enviado, quando: passam 7 dias corridos (7 × 24 horas) desde que ele entrou na lista "A decidir" pela última vez, esteja ele na lista ou em "Ignorados" (ignorar não recomeça a contagem); ou a conta da pessoa é desativada ou excluída (REQ-ACC-016). "Some em" mostra o momento arredondado para cima ao minuto, e o envio some até 1 minuto depois do momento mostrado. Até sumir, ele aceita as ações normalmente; vale o momento em que o pedido chega ao sistema. Se a conta for reativada, os envios não voltam. | Dono do produto, 2026-12-12 | automated |
| REQ-MAILFAIL-010 | Quando dois administradores agem sobre o mesmo envio ao mesmo tempo, só a primeira ação vale. A outra, e qualquer ação sobre um envio que não está naquela aba no momento em que o pedido chega ao sistema (reenviado, ignorado ou sumido por REQ-MAILFAIL-009), recebe ERR-MAILFAIL-003, e a tela é carregada de novo. A repetição do mesmo pedido pelo mesmo administrador (REQ-ACCESS-011), de um envio ou de "Reenviar todos" e "Ignorar todos", não é uma ação nova: ele vê a mesma mensagem da primeira vez, sem erro, e nada é reenviado de novo. A exceção é um envio que saiu e voltou à lista, e está nela no momento do clique: ele aceita a ação, mesmo que o pedido seja a repetição de um anterior, e é reenviado ou ignorado de novo; numa repetição de "Reenviar todos" ou "Ignorar todos", só esses envios recebem a ação de novo, e o resultado mostra os números desta vez: os que o próprio administrador já tinha tratado no primeiro pedido contam como pulados ({p}). | Dono do produto, 2026-12-12; mesmo padrão de REQ-BKADM-013 | automated |

## Erros

| ID | Quando | Causa | Como resolver | Verificação |
|---|---|---|---|---|
| ERR-MAILFAIL-001 | Ao abrir a tela ou pedir uma ação | A pessoa não é administrador; a tela mostra só a mensagem e "Voltar à grade", sem os envios (REQ-ACCESS-013) | Nada a fazer: a tela é só de administradores | automated |
| ERR-MAILFAIL-002 | Ao abrir a tela, ou ao carregá-la de novo depois de uma ação | O sistema não conseguiu carregar os envios; a tela mostra o título, a mensagem e o botão "Tentar de novo", sem o texto, as abas nem os envios | Tentar de novo; se continuar, avisar quem mantém o sistema | automated |
| ERR-MAILFAIL-003 | Ao reenviar ou ignorar um envio | O envio já saiu daquela aba: outro administrador agiu antes, passaram os 7 dias, ou a conta da pessoa foi desativada ou excluída (a repetição do próprio pedido não recebe este erro, REQ-MAILFAIL-010) | Nada a fazer: a tela mostra a situação atual | automated |
| ERR-MAILFAIL-004 | Ao reenviar ou ignorar, um ou todos | O sistema não conseguiu gravar; nada muda, nem em parte do lote, e a tela continua como estava | Tentar de novo em instantes | automated |

## Mensagens

| Situação | Texto |
|---|---|
| Título da tela | "Envios de e-mail que falharam" |
| Link para a tela (REQ-MAILFAIL-003) | "Envios que falharam ({n})"; sem número: "Envios que falharam" |
| Abas (REQ-MAILFAIL-002) | "A decidir ({n})" e "Ignorados ({n})" |
| Coluna da ação (REQ-MAILFAIL-002) | "{data} às {hora}" |
| Coluna de quando o envio some (REQ-MAILFAIL-002) | "Some em {data} às {hora}" |
| Botões (REQ-MAILFAIL-004, 005, 007, 008) | "Reenviar", "Ignorar", "Reenviar todos", "Ignorar todos" |
| Texto da tela, acima das abas (REQ-MAILFAIL-002) | "Estes e-mails sobre reservas não saíram, mesmo depois de 1 hora de tentativas. Reenvie quando o servidor de e-mail voltar, ou ignore. Cada envio some sozinho 7 dias depois de entrar nesta lista." |
| Aba vazia (REQ-MAILFAIL-002) | "Nenhum envio." |
| Reenviado (REQ-MAILFAIL-004, 005) | "E-mail reenviado. Se não sair, ele volta para a lista." |
| Ignorado (REQ-MAILFAIL-007) | "Envio ignorado. Ele fica em Ignorados até completar 7 dias desde que entrou na lista." |
| Confirmação de reenviar todos (REQ-MAILFAIL-008) | "Reenviar {n} e-mails?" [singular: "Reenviar 1 e-mail?"] |
| Confirmação de ignorar todos (REQ-MAILFAIL-008) | "Ignorar {n} envios? Eles ficam em Ignorados até completar 7 dias desde que entraram na lista." [singular: "Ignorar 1 envio? Ele fica em Ignorados até completar 7 dias desde que entrou na lista."] |
| Resultado de reenviar todos (REQ-MAILFAIL-008) | "Reenviados: {r}. Pulados porque já tinham saído da lista: {p}." |
| Resultado de ignorar todos (REQ-MAILFAIL-008) | "Ignorados: {i}. Pulados porque já tinham saído da lista: {p}." |
| Erro ERR-MAILFAIL-001 | "Só administradores podem ver os envios que falharam." |
| Erro ERR-MAILFAIL-002 | "Não foi possível carregar os envios. Tente de novo em instantes. Se continuar, avise quem mantém o sistema." |
| Erro ERR-MAILFAIL-003 | "Esse envio não está mais aqui. A lista foi atualizada." |
| Erro ERR-MAILFAIL-004 | "Não foi possível concluir. Tente de novo em instantes." |

Nas mensagens de resultado, as partes com número 0 não aparecem.

## Fora de escopo

- Ver o corpo de um e-mail que falhou: o dono do produto decidiu, em 2026-12-12, mostrar só o resumo, para o administrador não ver o conteúdo de e-mails de outras pessoas.
- E-mails da forma de entrar, que podem dar acesso à conta (REQ-MAIL-015).
- Aviso de atraso no e-mail reenviado, ou bloquear o reenvio de um e-mail desatualizado: o dono do produto preferiu, em 2026-12-12, reenviar o e-mail como era.
- Avisar os administradores por e-mail de que há envios falhos: o servidor de e-mail pode estar justamente fora do ar.
- Histórico de quem reenviou ou ignorou cada envio. Um administrador pode ignorar o aviso de um cancelamento feito por outro sem deixar registro: risco aceito, porque o cancelamento em si fica registrado (REQ-BKADM-005).
- Saber se o servidor de e-mail voltou: o administrador reenvia, e um envio que falhar de novo volta à lista.
- Reenvio automático quando o servidor de e-mail volta.

## Perguntas em aberto

Nenhuma.

## Checklist

| Item | Onde |
|---|---|
| Valores e limites | Duas abas, todas as linhas sem páginas (REQ-MAILFAIL-002); 7 dias na tela (REQ-MAILFAIL-009) |
| Prazos com o que os conta | Quando acontece: entra na lista 1 hora depois da ação; reenvio com 1 hora de tentativas desde o reenvio (REQ-MAILFAIL-004); some 7 dias depois de entrar na lista pela última vez (REQ-MAILFAIL-009) |
| Mensagens | Mensagens |
| Fórmulas | Não se aplica |
| Saída e cancelamento de cada estado visível | Na lista: reenviar ou ignorar, um ou todos; ou esperar os 7 dias (REQ-MAILFAIL-004, 007, 008, 009). Em Ignorados: reenviar, ou esperar os 7 dias (REQ-MAILFAIL-005, 009). Pedido de confirmação em lote: confirmar ou desistir (REQ-MAILFAIL-008) |
| Qualidade que o cliente percebe, com números | Não se aplica além do que vale para todo o sistema: tela de uso raro, de um administrador |
| O que não pode acontecer | Colaborador ver a tela ou o número (REQ-MAILFAIL-001); administrador ver o corpo de um e-mail de outra pessoa (REQ-MAILFAIL-002) ou um e-mail de entrada (REQ-MAIL-015); e-mail reenviado para conta desativada ou excluída (REQ-MAILFAIL-009, REQ-MAIL-009); o mesmo envio reenviado duas vezes por dois administradores (REQ-MAILFAIL-010) |
