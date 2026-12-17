---
id: PRD-ACCESS
type: prd
title: Acessar o sistema
description: "Como o colaborador chega ao sistema por um único endereço, pela rede da empresa ou pela VPN, no navegador do computador e do celular, sem instalar nada: navegadores e telas suportados, atalho na tela inicial, aviso de certificado, queda de conexão, atualização com a página aberta e uso só com teclado."
prefix: ACCESS
audience: colaborador
version: 1.1.0
status: approved
owner: Product
---

# Acessar o sistema

## Problema

A planilha de reservas é difícil de usar no celular: para saber quem reservou uma sala, a pessoa precisa achar a aba do mês e a tabela da semana numa tela pequena. Quem está fora do escritório, pela VPN, ou no corredor indo para a reunião, quer ver e mexer nas reservas pelo celular sem instalar nada. Hoje, quem trabalha de casa pela VPN e quem está longe do computador depende de alguém no escritório para saber se uma sala está livre, e a conexão pela VPN ou pelo Wi-Fi do corredor cai no meio do uso sem que a pessoa saiba se o que fez ficou gravado.

Evidência: relato do dono do produto em 2026-12-08 sobre o processo atual com a planilha. Não há link: a fonte é o relato do dono do produto.

## Público e escopo

Quem age é o colaborador. O administrador é um colaborador com permissões a mais ([Conta](conta.md)): tudo o que vale para o colaborador aqui vale para ele, exceto onde este PRD diz o contrário. Este PRD cobre como se chega ao sistema e em que condições ele funciona:

- o endereço, de dentro da rede da empresa ou pela VPN, e o que não abre de fora dela;
- o navegador do computador e do celular, sem instalar aplicativo, e o atalho na tela inicial;
- quais navegadores e larguras de tela funcionam, e o que funciona no celular;
- o aviso de segurança do certificado e a página de ajuda que ensina a reconhecê-lo, a queda de conexão, a repetição de uma ação já feita e a atualização do sistema com uma página aberta e enquanto ele reinicia;
- uso só com teclado e com zoom.

Larguras em pixels são as da página no navegador (pixels CSS), não os pixels físicos do aparelho.

O que se faz depois de chegar fica nos PRDs de cada capacidade, como [Entrar com e-mail da empresa](entrar-com-e-mail-da-empresa.md), [Conta](conta.md) e [Reservas de salas](reservas-de-salas.md). Como a grade se organiza para caber no celular é de [Reservas de salas](reservas-de-salas.md) (REQ-BOOK-028 a 031); este PRD só exige que ela caiba (REQ-ACCESS-003).

**Telas do colaborador:** entrada, tela do código, boas-vindas, grade, detalhes da sala, reservar, alterar e cancelar reserva, "Minha conta" e sair. **Telas só de administrador:** as de [Salas](salas.md), [Pessoas](pessoas.md), [Calendário de funcionamento](calendario-de-funcionamento.md), [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md) e [Envios de e-mail que falharam](envios-de-e-mail-que-falharam.md).

## Requisitos

| ID | Requisito | Fonte | Verificação |
|---|---|---|---|
| REQ-ACCESS-001 | O sistema tem um único endereço, definido na instalação, que é o mesmo de dentro da rede da empresa e pela VPN, no computador e no celular. Abrir o endereço leva à grade, ou à tela de entrada para quem não entrou naquele navegador (REQ-LOGIN-001); na primeira entrada da pessoa, à tela de boas-vindas antes da grade (REQ-ACC-005). Nada precisa ser instalado para usar o sistema: nem aplicativo, nem extensão do navegador. | Dono do produto, 2026-12-08; ADR-0003 | automated |
| REQ-ACCESS-002 | O sistema funciona nas duas últimas versões estáveis destes navegadores: no computador, Chrome, Edge e Firefox no Linux, no Windows e no macOS, e Safari no macOS; no celular, Chrome no Android e Safari no iPhone. Funcionar quer dizer percorrer, em cada um deles, as telas de REQ-ACCESS-003 (e, no computador, as de administrador de REQ-ACCESS-004) sem nenhuma falha. Um defeito em qualquer um deles é tratado como defeito do sistema. Em outros navegadores o sistema pode funcionar, sem garantia. | Dono do produto, 2026-12-14 (maior parte do uso no Linux) | manual |
| REQ-ACCESS-003 | Toda tela do colaborador é usada por inteiro no celular: entrar, ver a grade e os detalhes da sala, reservar, alterar, cancelar, "Minha conta" e sair. Em telas a partir de 360 pixels de largura, com o celular em pé ou deitado, nenhuma tela do colaborador rola para o lado, e nada precisa de zoom para ser lido ou tocado: o texto tem pelo menos 16 pixels. A única exceção é a área da grade semanal (a partir de 768 pixels), que pode rolar para o lado dentro dela quando as salas não cabem, com os nomes das salas e dos dias sempre visíveis; a página em volta não rola (REQ-BOOK-001). Abaixo de 768 pixels, todo botão, link e campo tem área de toque de pelo menos 44 × 44 pixels. Abaixo de 360 pixels, o sistema pode funcionar, sem garantia. | Dono do produto, 2026-12-14 | automated |
| REQ-ACCESS-004 | As telas só de administrador funcionam no computador, em telas a partir de 1280 pixels de largura: sem rolar para o lado e sem precisar de zoom. Abaixo de 1280 pixels, no celular ou numa janela estreita do computador, elas abrem e funcionam, mas podem rolar para o lado ou precisar de zoom. | Dono do produto, 2026-12-14; Calendário de funcionamento (administrador no computador) | automated |
| REQ-ACCESS-005 | Se o navegador mostra um aviso de segurança sobre o certificado do endereço, depois que a pessoa aceita o aviso o sistema funciona como funcionaria sem ele: ela entra, continua conectada (REQ-ACC-012) e usa todas as telas. A página de ajuda fica fora do sistema, na base de conhecimento da empresa, e abre sem entrar e sem passar pelo aviso; o comunicado de lançamento aponta para ela e traz também o endereço exato e a orientação de conectar a VPN de fora da rede, para quem não alcança a base de conhecimento. Ela mostra o endereço exato de REQ-ACCESS-001, como é o aviso, como aceitá-lo em cada navegador de REQ-ACCESS-002 e como reconhecer o certificado verdadeiro (emissor e impressão digital), e diz para aceitar o aviso só quando a barra de endereço mostra exatamente esse endereço e o certificado é o verdadeiro, nunca em outro endereço. Também explica que, de fora da rede, é preciso conectar a VPN (REQ-ACCESS-010). | Dono do produto, 2026-12-14 (aviso aceitável, reconhecer o certificado e o endereço) | manual |
| REQ-ACCESS-006 | Ação, aqui e em REQ-ACCESS-007 e 011, é tudo o que a pessoa pede ao sistema, do colaborador ou do administrador: entrar, reservar, alterar, cancelar, salvar e também abrir outra tela ou mudar de semana. Quando a conexão caiu, a pessoa vê ERR-ACCESS-001 na mesma tela, com o que tinha digitado, assim que o pedido falha ou depois de 15 segundos sem resposta, o que vier primeiro, e pode tentar de novo. Sem conexão, ERR-ACCESS-001 vem no lugar de qualquer outro erro da tela, de carregar ou de gravar, como ERR-BOOK-014 ou ERR-CAL-007. A ação pode ter sido feita antes da queda: recarregar a página mostra o estado real. Se a resposta chega depois de ERR-ACCESS-001 aparecer, a tela continua com o erro. Não há uso sem conexão: abrir o endereço sem conexão mostra o erro do próprio navegador. | Dono do produto, 2026-12-14 | automated |
| REQ-ACCESS-011 | Repetir uma ação não faz a ação duas vezes. Enquanto uma ação está em andamento, o botão ou link que a pediu fica desativado e não aceita outro clique, até chegar a resposta ou ERR-ACCESS-001; mesmo assim, um pedido repetido que chegue ao sistema é tratado como abaixo. Repetição é o mesmo pedido enviado de novo da mesma tela, sem recarregar a página: um clique duplo que chegou ao sistema, ou tentar de novo depois de ERR-ACCESS-001. Na repetição de uma ação que já tinha sido feita, a pessoa vê a mesma resposta de sucesso da primeira vez, sem erro, e nenhum e-mail sai de novo. Isso vale para toda ação, do colaborador e do administrador: cancelar ou encerrar reservas na gestão, um a um ou em lote; reenviar ou ignorar envios que falharam, um a um ou todos; criar, editar, desativar, reativar ou excluir uma sala, uma pessoa ou um feriado; salvar um valor; e entrar com o código, em que repetir um código que já deu certo leva à página, já com a sessão (REQ-LOGIN-007); e sair, em que a repetição leva à entrada com "Você saiu." (REQ-ACC-014), e não a ERR-ACC-003. Salvar um valor igual ao que já está gravado, como em "Minha conta", nos dados de uma sala ou no horário de funcionamento, mostra a confirmação de sucesso mesmo depois de recarregar. Reservar, alterar e cancelar reservas seguem REQ-BOOK-032, que também trata como repetição a mesma reserva pedida de novo depois de recarregar. Pedir o código não é repetido: um clique duplo envia um código só, e pedir de novo depois segue REQ-LOGIN-002 e 006. Os erros de ação já feita, como ERR-ROOM-002, ERR-ROOM-007, ERR-CAL-002, ERR-BKADM-005, ERR-MAILFAIL-003 e ERR-LOGIN-003, ficam para quando outra pessoa agiu antes ou para um pedido novo, feito de outra aba ou depois de recarregar a página. Recarregar a página mostra o que ficou gravado (REQ-ACCESS-006). | Dono do produto, 2026-12-14 e 2026-12-17 (botão não dispara duas vezes) | automated |
| REQ-ACCESS-007 | Depois de uma atualização do sistema, numa aba aberta antes dela, abrir outra tela ou mudar de semana já carrega a nova versão, sem erro; ERR-ACCESS-002 vale só para gravar algo. Uma ação feita numa tela que mudou na atualização (mudaram os campos ou as regras da ação; uma mudança só visual não conta) não é feita, nada fica gravado pela metade e a pessoa vê ERR-ACCESS-002; ao recarregar, ela vê a nova versão, e o que tinha digitado naquela tela se perde. Numa tela que não mudou, a ação funciona normalmente. Se a sessão também venceu, vale primeiro o erro de sessão de [Conta](conta.md) (ERR-ACC-003). Enquanto o sistema reinicia para a atualização, toda ação recebe ERR-ACCESS-003, antes dos 15 segundos de ERR-ACCESS-001, e nada é gravado; abrir o endereço nesse tempo mostra a mesma mensagem. Uma atualização não encerra a sessão: a pessoa continua conectada (REQ-ACC-012), salvo quando a conta foi desativada (REQ-ACC-016), inclusive porque o domínio deixou de ser da empresa (REQ-ACC-020). | Dono do produto, 2026-12-14 | automated |
| REQ-ACCESS-008 | Toda tela, do colaborador e do administrador, pode ser usada só com o teclado, com o foco sempre visível e em uma ordem que segue a leitura da tela: de cima para baixo e, na mesma linha, da esquerda para a direita. No computador, numa janela de 1280 pixels com zoom de 200% no navegador, nenhum conteúdo nem ação some ou fica inalcançável; as telas de administrador podem rolar para o lado (REQ-ACCESS-004). | Dono do produto, 2026-12-14 | manual |
| REQ-ACCESS-009 | Ao adicionar o sistema à tela inicial do celular ou aos favoritos, o atalho aparece com o nome "Reservas de salas" e um ícone próprio do sistema (o desenho é do design de interface), e abre o endereço de REQ-ACCESS-001 no navegador. A aba do navegador mostra o mesmo nome e o mesmo ícone. | Dono do produto, 2026-12-14 | manual |
| REQ-ACCESS-010 | De fora da rede da empresa e sem VPN, o endereço não abre nenhuma página do sistema, nem a tela de entrada, nem pelo link "Abrir a grade" dos e-mails (REQ-MAIL-006). | ADR-0003; Plataforma (rede interna) | manual |

## Erros

| ID | Quando acontece | Causa | Como resolver | Verificação |
|---|---|---|---|---|
| ERR-ACCESS-001 | Ao fazer qualquer ação (REQ-ACCESS-006), assim que o pedido falha ou depois de 15 segundos sem resposta | A conexão com o sistema caiu: Wi-Fi ou rede fora do ar, ou VPN desconectada | Conferir a rede ou reconectar a VPN; recarregar a página para ver se a ação foi feita e, se não foi, tentar de novo | automated |
| ERR-ACCESS-002 | Ao gravar algo em uma aba aberta antes de uma atualização do sistema (REQ-ACCESS-007) | A tela da aba mudou na atualização | Recarregar a página e refazer a ação; o que tinha sido digitado precisa ser digitado de novo | automated |
| ERR-ACCESS-003 | Ao fazer qualquer ação enquanto o sistema reinicia para uma atualização | O sistema está fora do ar por alguns minutos para ser atualizado; nada foi gravado | Esperar alguns minutos e tentar de novo | automated |

## Mensagens

| Quando | Mensagem |
|---|---|
| Sem conexão (ERR-ACCESS-001) | "Sem conexão com o sistema. Confira a rede da empresa ou a VPN e tente de novo. Se você já tinha enviado, recarregue a página para ver se foi feito." |
| Aba desatualizada (ERR-ACCESS-002) | "O sistema foi atualizado. Recarregue a página para continuar. O que você digitou nesta tela precisará ser digitado de novo." |
| Sistema em atualização (ERR-ACCESS-003) | "O sistema está sendo atualizado. Tente de novo em alguns minutos." |

## Fora de escopo

- Acesso de fora da rede da empresa sem VPN.
- Aplicativo para instalar no celular ou no computador.
- Uso sem conexão.
- Evitar o aviso de segurança do certificado: o dono do produto aceitou o aviso em 2026-12-14 (REQ-ACCESS-005).
- Tempo de resposta: na rede da empresa está em [Reservas de salas](reservas-de-salas.md) (REQ-BOOK-022); pela VPN fica num PRD de plataforma, ainda não escrito.
- Conferência em cada navegador antes de cada versão ir ao ar: é processo de entrega. A nota do dono do produto, de 2026-12-14, é conferir sempre no Linux, onde está a maior parte do uso, antes de ir ao ar, e no Windows e no macOS quando possível.
- Conformidade completa com o nível AA das WCAG, como leitor de tela e contraste: aqui só teclado e zoom (REQ-ACCESS-008), que ficam neste PRD até existir um PRD de plataforma.
- Telas só de administrador confortáveis no celular (REQ-ACCESS-004).

## Checklist

| Item | Onde |
|---|---|
| Valores e limites | Chrome, Edge, Firefox e Safari, duas últimas versões estáveis, no Linux, no Windows e no macOS (REQ-ACCESS-002); telas do colaborador a partir de 360 px, em pé ou deitado, texto de pelo menos 16 px, área de toque de 44 × 44 px abaixo de 768 px, telas do administrador a partir de 1280 px (REQ-ACCESS-003, 004); zoom de 200% (REQ-ACCESS-008); 15 s sem resposta para ERR-ACCESS-001 (REQ-ACCESS-006) |
| Prazos e a partir de quando contam | 15 s contados do pedido da ação (REQ-ACCESS-006). A sessão e seus prazos são de [Conta](conta.md); a conferência antes de ir ao ar é processo de entrega (Fora de escopo) |
| Saída e cancelamento de cada estado visível | Aviso do certificado: aceitar, ou não usar o sistema naquele navegador (REQ-ACCESS-005). Sem conexão: reconectar, recarregar e tentar de novo (ERR-ACCESS-001). Aba desatualizada: recarregar (ERR-ACCESS-002). Sistema em atualização: esperar e tentar de novo (ERR-ACCESS-003). Fora da rede: conectar a VPN (REQ-ACCESS-010) |
| Qualidade que o cliente percebe, com números | Navegadores e larguras de tela (REQ-ACCESS-002, 003, 004); teclado e zoom de 200% (REQ-ACCESS-008); sem uso sem conexão (REQ-ACCESS-006). Tempo de resposta na rede da empresa em REQ-BOOK-022; pela VPN, PRD de plataforma, ainda não escrito |
| O que não pode acontecer | De fora da rede sem VPN, nenhuma página do sistema abre (REQ-ACCESS-010); a ajuda ensina a aceitar o aviso só no endereço e com o certificado verdadeiros (REQ-ACCESS-005); um botão não dispara a mesma ação duas vezes seguidas, e repetir uma ação não a faz duas vezes nem mostra erro ou reenvia e-mail (REQ-ACCESS-011); uma atualização não deixa nada gravado pela metade nem encerra a sessão, salvo a de conta desativada (REQ-ACCESS-007, REQ-ACC-016) |
