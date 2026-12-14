---
id: PRD-ACCESS
type: prd
title: Acessar o sistema
description: "Como o colaborador chega ao sistema por um único endereço, pela rede da empresa ou pela VPN, no navegador do computador e do celular, sem instalar nada: navegadores e telas suportados, atalho na tela inicial, aviso de certificado, queda de conexão, atualização com a página aberta e uso só com teclado."
prefix: ACCESS
audience: colaborador
version: 0.1.0
status: draft
owner: Product
---

# Acessar o sistema

## Problema

A planilha de reservas é difícil de usar no celular: para saber quem reservou uma sala, a pessoa precisa achar a aba do mês e a tabela da semana numa tela pequena. Quem está fora do escritório, pela VPN, ou no corredor indo para a reunião, quer ver e mexer nas reservas pelo celular sem instalar nada.

Evidência: relato do dono do produto em 2026-12-08 sobre o processo atual com a planilha. Não há link: a fonte é o relato do dono do produto.

## Público e escopo

Quem age é o colaborador. O administrador é um colaborador com permissões a mais ([Conta](conta.md)): tudo o que vale para o colaborador aqui vale para ele, exceto onde este PRD diz o contrário. Este PRD cobre como se chega ao sistema e em que condições ele funciona:

- o endereço, de dentro da rede da empresa ou pela VPN, e o que não abre de fora dela;
- o navegador do computador e do celular, sem instalar aplicativo, e o atalho na tela inicial;
- quais navegadores e larguras de tela funcionam, e o que funciona no celular;
- o aviso de segurança do certificado e a página de ajuda que ensina a reconhecê-lo, a queda de conexão, a repetição de uma ação já feita e a atualização do sistema com uma página aberta;
- uso só com teclado e com zoom.

O que se faz depois de chegar fica nos PRDs de cada capacidade, como [Entrar com e-mail da empresa](entrar-com-e-mail-da-empresa.md), [Conta](conta.md) e [Reservas de salas](reservas-de-salas.md). Como a grade se organiza para caber no celular é de [Reservas de salas](reservas-de-salas.md); este PRD só exige que ela caiba (REQ-ACCESS-003).

**Telas do colaborador:** entrada, tela do código, boas-vindas, grade, detalhes da sala, reservar, alterar e cancelar reserva, "Minha conta" e sair. **Telas só de administrador:** as de [Salas](salas.md), [Pessoas](pessoas.md), [Calendário de funcionamento](calendario-de-funcionamento.md), [Gestão de reservas pelo administrador](gestao-de-reservas-pelo-administrador.md) e [Envios de e-mail que falharam](envios-de-e-mail-que-falharam.md).

## Requisitos

| ID | Requisito | Fonte | Verificação |
|---|---|---|---|
| REQ-ACCESS-001 | O sistema tem um único endereço, definido na instalação, que é o mesmo de dentro da rede da empresa e pela VPN, no computador e no celular. Abrir o endereço leva à grade, ou à tela de entrada para quem não entrou naquele navegador (REQ-LOGIN-001). Nada precisa ser instalado para usar o sistema: nem aplicativo, nem extensão do navegador. | Dono do produto, 2026-12-08; ADR-0003 | automated |
| REQ-ACCESS-002 | O sistema funciona nas duas últimas versões estáveis destes navegadores: no computador, Chrome, Edge e Firefox no Linux, no Windows e no macOS, e Safari no macOS; no celular, Chrome no Android e Safari no iPhone. O Linux é o principal, porque é onde a maior parte das pessoas usa o sistema: toda versão é conferida nele antes de ir ao ar. Windows e macOS também são suportados e um defeito só deles é tratado como qualquer outro, mas a conferência neles pode acontecer depois que a versão foi ao ar. Em outros navegadores o sistema pode funcionar, sem garantia. | Dono do produto, 2026-12-14 (maior parte do uso no Linux) | manual |
| REQ-ACCESS-003 | Toda tela do colaborador é usada por inteiro no celular: entrar, ver a grade e os detalhes da sala, reservar, alterar, cancelar, "Minha conta" e sair. Em telas a partir de 360 pixels de largura, nenhuma tela do colaborador rola para o lado, nem a grade, e nada precisa de zoom para ser lido ou tocado. | Dono do produto, 2026-12-14 | automated |
| REQ-ACCESS-004 | As telas só de administrador funcionam no computador, em telas a partir de 1280 pixels de largura. No celular elas abrem e funcionam, mas podem rolar para o lado ou precisar de zoom. | Dono do produto, 2026-12-14; Calendário de funcionamento (administrador no computador) | automated |
| REQ-ACCESS-005 | Se o navegador mostra um aviso de segurança sobre o certificado do endereço, depois que a pessoa aceita o aviso o sistema funciona como funcionaria sem ele: ela entra, continua conectada (REQ-ACC-012) e usa todas as telas. A página de ajuda fica fora do sistema, na base de conhecimento da empresa, e abre sem entrar e sem passar pelo aviso; o comunicado de lançamento aponta para ela. Ela mostra o endereço exato de REQ-ACCESS-001, como é o aviso, como aceitá-lo em cada navegador de REQ-ACCESS-002 e como reconhecer o certificado verdadeiro (emissor e impressão digital), e diz para aceitar o aviso só quando a barra de endereço mostra exatamente esse endereço e o certificado é o verdadeiro, nunca em outro endereço. Também explica que, de fora da rede, é preciso conectar a VPN (REQ-ACCESS-010). | Dono do produto, 2026-12-14 (aviso aceitável, reconhecer o certificado e o endereço) | manual |
| REQ-ACCESS-006 | Quando uma ação (entrar, reservar, alterar, cancelar, salvar) não recebe resposta do sistema porque a conexão caiu, a pessoa vê ERR-ACCESS-001 na mesma tela, com o que tinha digitado, e pode tentar de novo. A ação pode ter sido feita antes da queda: recarregar a página mostra o estado real. Não há uso sem conexão: abrir o endereço sem conexão mostra o erro do próprio navegador. | Dono do produto, 2026-12-14 | automated |
| REQ-ACCESS-011 | Repetir uma ação que já tinha sido feita, como tentar de novo depois de ERR-ACCESS-001 ou clicar outra vez no mesmo botão, não faz a ação duas vezes nem mostra erro: a pessoa vê a mesma confirmação de sucesso da primeira vez, e nenhum e-mail sai de novo. Quando a capacidade tem uma mensagem própria para isso, como a reserva idêntica já existente, ela está no PRD da capacidade. | Dono do produto, 2026-12-14 | automated |
| REQ-ACCESS-007 | Depois de uma atualização do sistema, uma aba aberta antes dela continua funcionando quando a ação ainda é compatível. Quando não é, a ação não é feita, nada fica gravado pela metade e a pessoa vê ERR-ACCESS-002; ao recarregar, ela vê a nova versão. Uma atualização nunca encerra a sessão: a pessoa continua conectada (REQ-ACC-012). | Dono do produto, 2026-12-14 | automated |
| REQ-ACCESS-008 | Toda tela, do colaborador e do administrador, pode ser usada só com o teclado, com o foco sempre visível e em uma ordem que segue a leitura da tela. No computador, com zoom de 200% no navegador, nenhum conteúdo nem ação some ou fica inalcançável. | Dono do produto, 2026-12-14 | manual |
| REQ-ACCESS-009 | Ao adicionar o sistema à tela inicial do celular ou aos favoritos, o atalho aparece com o nome "Reservas de salas" e um ícone próprio, e abre o endereço de REQ-ACCESS-001 no navegador. A aba do navegador mostra o mesmo nome e o mesmo ícone. | Dono do produto, 2026-12-14 | manual |
| REQ-ACCESS-010 | De fora da rede da empresa e sem VPN, o endereço não abre nenhuma página do sistema, nem a tela de entrada. | ADR-0003; Plataforma (rede interna) | manual |

## Erros

| ID | Quando acontece | Causa | Como resolver | Verificação |
|---|---|---|---|---|
| ERR-ACCESS-001 | Ao fazer qualquer ação | A conexão com o sistema caiu: Wi-Fi ou rede fora do ar, ou VPN desconectada | Conferir a rede ou reconectar a VPN; recarregar a página para ver se a ação foi feita e, se não foi, tentar de novo | automated |
| ERR-ACCESS-002 | Ao fazer uma ação em uma aba aberta antes de uma atualização do sistema | A aba é de uma versão anterior e a ação não é mais compatível | Recarregar a página e refazer a ação | automated |

## Mensagens

| Quando | Mensagem |
|---|---|
| Sem conexão (ERR-ACCESS-001) | "Sem conexão com o sistema. Confira a rede da empresa ou a VPN e tente de novo. Se você já tinha enviado, recarregue a página para ver se foi feito." |
| Aba desatualizada (ERR-ACCESS-002) | "O sistema foi atualizado. Recarregue a página para continuar." |

## Fora de escopo

- Acesso de fora da rede da empresa sem VPN.
- Aplicativo para instalar no celular ou no computador.
- Uso sem conexão.
- Evitar o aviso de segurança do certificado: o dono do produto aceitou o aviso em 2026-12-14 (REQ-ACCESS-005).
- Tempo de resposta: é qualidade do produto todo e fica num PRD de plataforma, ainda não escrito.
- Como a grade se organiza no celular: [Reservas de salas](reservas-de-salas.md).
- Conformidade completa com o nível AA das WCAG, como leitor de tela e contraste: aqui só teclado e zoom (REQ-ACCESS-008).
- Telas só de administrador confortáveis no celular (REQ-ACCESS-004).

## Perguntas em aberto

- Como a grade se organiza no celular para caber em 360 px (REQ-ACCESS-003): a ser definido numa sessão de [Reservas de salas](reservas-de-salas.md), a partir das duas visões propostas pelo dono do produto em 2026-12-14 (por sala, com os dias da sala em cartões e a grade do dia escolhido; e por dia, com cartões agrupados por dia, rolagem contínua e seletor de calendário).
- Alertas menores da revisão de 2026-12-14, ainda sem decisão: tempo até ERR-ACCESS-001, alcance de "ação", o que se perde ao recarregar, troca de tela e sistema fora do ar durante a atualização, exceção de sessão de REQ-ACC-020, larguras abaixo de 360 px e entre 360 e 1280 px, área de toque, Problema incompleto, tempo de resposta já definido em REQ-BOOK-022.

## Checklist

| Item | Onde |
|---|---|
| Valores e limites | Chrome, Edge, Firefox e Safari, duas últimas versões estáveis, com Linux como principal e Windows e macOS também suportados (REQ-ACCESS-002); telas do colaborador a partir de 360 px, do administrador a partir de 1280 px (REQ-ACCESS-003, 004); zoom de 200% (REQ-ACCESS-008) |
| Prazos e a partir de quando contam | Não se aplica: a sessão e seus prazos são de [Conta](conta.md) |
| Saída e cancelamento de cada estado visível | Aviso do certificado: aceitar, ou não usar o sistema naquele navegador (REQ-ACCESS-005). Sem conexão: reconectar, recarregar e tentar de novo (ERR-ACCESS-001). Aba desatualizada: recarregar (ERR-ACCESS-002). Fora da rede: conectar a VPN (REQ-ACCESS-010) |
| Qualidade que o cliente percebe, com números | Navegadores e larguras de tela (REQ-ACCESS-002, 003, 004); teclado e zoom de 200% (REQ-ACCESS-008); sem uso sem conexão (REQ-ACCESS-006). Tempo de resposta: PRD de plataforma, ainda não escrito |
| O que não pode acontecer | De fora da rede sem VPN, nenhuma página do sistema abre (REQ-ACCESS-010); a ajuda ensina a aceitar o aviso só no endereço e com o certificado verdadeiros (REQ-ACCESS-005); repetir uma ação não a faz duas vezes nem reenvia e-mail (REQ-ACCESS-011); uma atualização não deixa nada gravado pela metade nem encerra a sessão (REQ-ACCESS-007) |
