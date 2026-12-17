---
id: SYS-PLATFORM
type: system-doc
title: Plataforma
description: Como o sistema de agendamento de salas é montado e implantado, e as convenções que toda parte dele segue (dados, horários, erros, autenticação, e-mail, backup).
version: 1.4.3
status: approved
owner: Tech lead
serves: []
---

# Plataforma

Como o sistema é organizado e quais cuidados cada prática compartilhada exige. Por que cada escolha foi feita está nas ADRs citadas aqui. O que ainda não foi construído fica no design de cada mudança.

## Serviços

| Serviço | O que faz | Código | Testes |
|---|---|---|---|
| app | Aplicação única: páginas (Angular) e API (rotas do servidor Nitro) servidas pelo mesmo processo, com o banco SQLite em arquivo | `src/` (ainda não existe) | `*.spec.ts` ao lado do código; ponta a ponta em `e2e/` |

## Contêineres

```mermaid
flowchart LR
    U["Colaborador no navegador (rede da empresa)"] -- "HTTPS" --> P["Proxy reverso com TLS"]
    P -- "HTTP" --> A["Contêiner app (AnalogJS: páginas + API)"]
    A -- "leitura e escrita" --> D[("Arquivo SQLite no volume")]
    A -- "SMTP" --> M["Servidor de e-mail da empresa"]
    B["Rotina de backup"] -- "cópia consistente" --> D
```

## Convenções

| Assunto | Convenção | Decisão |
|---|---|---|
| Aplicação | Um único projeto AnalogJS: páginas em Angular e API em rotas de servidor no mesmo processo | [ADR-0002](../adr/0002-analogjs-como-aplicacao-unica.md) |
| Banco de dados | SQLite em um arquivo no volume do contêiner, modo WAL | [ADR-0001](../adr/0001-sqlite-como-banco-de-dados.md) |
| Implantação | Uma imagem Docker rodando em um servidor da rede da empresa | [ADR-0003](../adr/0003-implantacao-em-docker-no-servidor-interno.md) |
| Erros da API | Problem Details (RFC 9457), com `code` igual ao ID do ERR do PRD | Convenção, sem alternativa disputada |
| Datas e horários | Horário local da empresa com fuso IANA explícito na configuração (`America/Sao_Paulo`) | Convenção, sem alternativa disputada |
| Textos ao usuário | Português do Brasil; as mensagens vêm da seção Mensagens de cada PRD | Convenção |

## Persistência

**O que é:** todo o estado (pessoas, salas, reservas) fica em um único arquivo SQLite dentro de um volume Docker. Só o processo da aplicação abre o arquivo.

**Como é feito:** modo WAL ligado, `busy_timeout` configurado, migrações de esquema versionadas no repositório e aplicadas na subida da aplicação. Regras de integridade (por exemplo, uma sala não pode ter duas reservas no mesmo horário) ficam no banco, como restrições, e não só no código.

| Cuidado | O que pode dar errado | Como tratamos |
|---|---|---|
| Duas reservas ao mesmo tempo | Duas pessoas reservam a mesma sala e horário quase no mesmo instante e as duas recebem "reservado" | A verificação de conflito e a gravação acontecem na mesma transação; uma restrição no banco impede a sobreposição; quem perde recebe o erro do PRD de reservas |
| Escrita bloqueada | SQLite aceita um escritor por vez; com muitas escritas simultâneas uma requisição pode falhar com "database is locked" | Modo WAL e `busy_timeout`; transações curtas. O volume esperado (uma empresa) fica muito abaixo do limite |
| Backup inconsistente | Copiar o arquivo enquanto ele está sendo escrito (ou sem o arquivo `-wal`) gera uma cópia corrompida | Backup sempre por `VACUUM INTO` ou pela API de backup do SQLite, nunca por cópia simples do arquivo em uso |
| Perda do volume | Recriar o contêiner sem o volume, ou perder o disco do servidor, apaga todas as reservas | Volume nomeado ou pasta montada fora do contêiner; backup diário copiado para fora da máquina; restauração testada |
| Migração quebrada | Uma migração falha no meio e deixa o esquema pela metade | Cada migração roda em transação; backup antes de aplicar migrações na subida |

## Datas e horários

**O que é:** a grade de reservas é em horário local (segunda a sexta, de meia em meia hora, como na planilha atual).

**Como é feito:** o fuso da empresa vem da configuração da aplicação (`America/Sao_Paulo`), nunca do relógio ou da variável `TZ` do contêiner. Uma reserva guarda a data local e os horários de início e fim; comparações e "agora" são sempre calculados nesse fuso.

| Cuidado | O que pode dar errado | Como tratamos |
|---|---|---|
| Fuso do contêiner | Imagens Docker costumam rodar em UTC: "hoje" e "agora" saem com 3 horas de diferença e reservas aparecem no dia errado | Fuso explícito na configuração; testes com o relógio em UTC |
| Mudança de horário de verão | Se o país voltar a ter horário de verão, horários guardados em UTC mudariam de posição na grade | Guardar data e horário local, convertendo para instantes só quando preciso (por exemplo, para o e-mail) |

## Erros

**O que é:** toda resposta de erro da API segue Problem Details (RFC 9457).

**Como é feito:** `type`, `title`, `status`, `detail` e um campo `code` com o ID do ERR do PRD (no formato `ERR-<PREFIXO>-NNN`). A tela mostra o texto da seção Mensagens do PRD correspondente a esse `code`.

| Cuidado | O que pode dar errado | Como tratamos |
|---|---|---|
| Erro sem ID | Um erro visível ao usuário sem ERR no PRD não é testado nem documentado | Todo `code` emitido existe em um PRD; o `pdd check` compara |
| Vazamento de detalhes | Mensagens internas (SQL, stack trace) aparecem para o usuário | `detail` só com texto pensado para o usuário; o resto vai para o log |

## Autenticação

**O que é:** cada pessoa entra com o e-mail da empresa; as regras de conta e de entrada ficam nos PRDs de Conta e de entrada com e-mail.

**Como é feito:** depois de entrar, a sessão é um cookie `HttpOnly`, `Secure` e `SameSite=Lax` com um identificador aleatório guardado no banco, para que a sessão possa ser encerrada no servidor. A entrada é por código de 6 dígitos enviado por e-mail ([Entrar com e-mail da empresa](../prd/entrar-com-e-mail-da-empresa.md)): o código é guardado só como hash, ligado ao e-mail e a um identificador do navegador que o pediu (cookie próprio, também `HttpOnly` e `Secure`), com validade, contagem de erros e limite de pedidos por e-mail gravados no banco.

| Cuidado | O que pode dar errado | Como tratamos |
|---|---|---|
| Rede interna sem TLS | Na rede da empresa, sem HTTPS, o cookie de sessão e os códigos de entrada trafegam em texto aberto | Proxy reverso com certificado interno na frente do contêiner; cookie `Secure` |
| E-mails de fora da empresa | Alguém de fora cria conta e reserva salas | Só domínios configurados podem entrar; maiúsculas não diferenciam e "+" é recusado (REQ-ACC-001, 003) |
| Configuração de domínios e administradores da instalação | Uma lista vazia ou um e-mail fora dos domínios deixa o sistema sem administrador | Os domínios e a lista de administradores da instalação vêm da configuração do contêiner e passam a valer quando ele reinicia; o contêiner não sobe com lista vazia ou com e-mail fora dos domínios ou com "+". O papel não é guardado na conta: toda requisição o calcula da lista em vigor, e não há tela nem rota que promova ou rebaixe. A cada início, contas desativadas cujo e-mail está na lista voltam a ser ativas, e contas de domínios que saíram da configuração ficam desativadas, com as sessões apagadas (REQ-ACC-008, 010, 020) |
| Ficar sem administrador | Todos os administradores da lista saem da empresa. Perder o domínio não deixa ninguém sem administrador: o contêiner não sobe com um e-mail da lista fora dos domínios, então o e-mail sai da lista antes do domínio | Quem mantém o sistema coloca um e-mail válido na lista e reinicia o contêiner (REQ-ACC-010, 020) |
| Sessão roubada ou esquecida | Um computador compartilhado fica conectado | Sessão com validade de 30 dias desde o último uso, renovada só por ações da pessoa, e saída que encerra a sessão no servidor (REQ-ACC-012, 014) |
| Código adivinhado ou visto por outra pessoa | Alguém tenta códigos até acertar, ou usa um código visto na tela de outra pessoa | 6 dígitos sorteados com gerador criptográfico; 5 erros invalidam os códigos do navegador, 5 pedidos por hora por e-mail; o código só vale no navegador que o pediu; comparação em tempo constante (REQ-LOGIN-003, 004, 006) |
| Entrada que revela contas | Respostas ou tempos diferentes para e-mail com conta, sem conta ou desativado mostram quem saiu da empresa | Mesmo caminho e mesmo tempo de resposta para todo e-mail da empresa; a situação da conta só é olhada depois do código certo (REQ-ACC-022, REQ-LOGIN-002) |
| Pessoa desativada ainda conectada | Quem saiu da empresa continua usando uma sessão aberta | Desativar apaga no servidor todas as sessões da pessoa; toda requisição confere a situação e o papel atuais da conta, não os do momento da entrada (REQ-ACC-009, 016) |

## E-mail

**O que é:** a aplicação envia e-mails (avisos de reserva e códigos de entrada) pelo servidor SMTP da empresa.

**Como é feito:** envio depois que a gravação no banco foi confirmada, nunca dentro da transação.

| Cuidado | O que pode dar errado | Como tratamos |
|---|---|---|
| SMTP fora do ar | Uma reserva falha porque o e-mail não saiu, ou o e-mail sai e a reserva não foi gravada | A reserva não depende do e-mail; o envio acontece depois da gravação; novas tentativas por até 1 hora depois da ação, e então o envio fica registrado como falho para o administrador (REQ-MAIL-007) |
| E-mail tratado como spam | Avisos não chegam | Remetente e domínio configurados com a equipe de TI da empresa |
| E-mail quebrado em algum programa | O layout se desfaz no celular ou em um programa de e-mail antigo, ou fica ilegível sem formatação (REQ-MAIL-005) | Corpo montado com MJML, que gera HTML compatível com os programas de e-mail, sempre com uma versão em texto simples |
| E-mails fora de ordem | Uma confirmação de reserva chega depois do cancelamento da mesma reserva (REQ-MAIL-008) | Fila por pessoa para os e-mails sobre reservas, em ordem de gravação da ação: um e-mail só sai depois dos mais antigos da mesma pessoa; os e-mails da forma de entrar ficam fora da fila e nunca vão para a lista de falhas, porque podem dar acesso à conta (REQ-MAIL-015) |

## Implantação e backup

**O que é:** uma imagem Docker com a aplicação, executada em um servidor da rede da empresa.

**Como é feito:** a imagem é construída a partir do repositório; o arquivo SQLite fica em um volume; a configuração (endereço do sistema, usado nos links dos e-mails, hoje `https://local-room-scheduler.joinrh.local/`; fuso; domínios permitidos, na ordem em que aparecem nas mensagens; administradores da instalação; SMTP; nome e endereço do remetente dos e-mails) vem de variáveis de ambiente; uma rotina diária gera o backup consistente e o copia para fora do servidor.

| Cuidado | O que pode dar errado | Como tratamos |
|---|---|---|
| Servidor único | Se o servidor cair, ninguém reserva sala | Aceito para o porte do uso; reinício automático do contêiner (`restart: unless-stopped`) e restauração documentada |
| Segredos na imagem | Senha do SMTP fica gravada na imagem ou no repositório | Segredos só em variáveis de ambiente ou arquivo fora do repositório |

## Onde cada requisito é garantido

Os PRDs aprovados estão em `docs/prd/`. Ainda não há código: quando houver, esta seção liga cada PRD ao serviço e aos testes que o garantem. Por enquanto há um só serviço, `app`, que garante todos.

## Contratos

Nenhum contrato ainda. Quando houver (por exemplo, a especificação da API), ficará em `contracts/`.

## Operação

| Métrica | Alerta | Ligado a |
|---|---|---|
| Idade do último backup | Mais de 26 horas | Cuidado "Perda do volume" |

## Conformidade

Veja o campo `conformance` das ADRs que listam o serviço.

## Dívida conhecida

Atalhos aceitos ficam no campo `debt` do frontmatter (item, prazo, ticket).
