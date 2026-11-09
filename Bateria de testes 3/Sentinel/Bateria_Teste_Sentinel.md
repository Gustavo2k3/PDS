# Bateria de Testes de Software — PDS

**Projeto Avaliado:** Sentinel: ITAM + RMM (Gestão de Ativos de TI e Monitoramento Remoto)  
**Versão Avaliada:** 3.0 (Terceira Bateria / Homologação Web e Registro de Defeitos)  
**Ambiente:** Web Local / Produção (SentinelWeb — React 19 / Vite / Node.js)  
**Data de Execução:** 06 de novembro de 2026  
**Autores do Sistema Avaliado:** Paulo Eduardo Almeida da Silva e João Pedro Azevedo  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Orientadora Acadêmica:** Professora Dianne Dias Silva  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Credenciais de Acesso Utilizadas:** E-mail: `admin@sentinel.com` | Senha: `admin`  
**Documentos de Referência:** Especificação de Requisitos de Software (ERS Sentinel v1.1 - 02/11/2026) e Instrução Normativa PDS Bloco 3 e Bloco 4  

---

## 1. APRESENTAÇÃO E OBJETIVOS

Este documento formaliza a execução e os resultados obtidos na **3ª Bateria de Testes de Software do sistema Sentinel: ITAM + RMM (Versão 3.0)**, em estrito cumprimento às instruções normativas do **Bloco 3 (Especificação e Execução)** e **Bloco 4 (Registro de Defeitos)** da disciplina de Prática em Desenvolvimento de Software (PDS / UNIFAN).

O **Sentinel** é uma plataforma corporativa integrada concebida para unir a gestão de ativos de tecnologia da informação (*ITAM*) ao monitoramento e gerenciamento remoto de máquinas (*RMM*), provendo controle patrimonial de computadores, estoque de componentes e periféricos, governança de licenças de software e telemetria de máquinas Linux via WebSocket.

O escopo desta 3ª bateria compreendeu:
1. **Auditoria de Retestes da Bateria Anterior:** Verificação do saneamento do defeito DEF-01 da 2ª Bateria (bloqueio de saída de estoque com data retroativa).
2. **Homologação da Gestão de Contas e Acessos:** Validação cadastral do formulário de usuários e sanitização de e-mails corporativos (`RF-004`).
3. **Robustez e Responsividade em Fichas de Ativos:** Testes de limites de caracteres e comportamento de layout frente a textos longos nos campos de *"Notas"* de computadores (`RF-010`) e *"Observações"* de entrega de equipamentos (`RF-012`).
4. **Governança de Custódia e Histórico de Posse:** Avaliação da integridade da aba *Posse* na ficha de computadores e consistência das regras da nova ERS v1.1.

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DOS CASOS DE TESTE

A matriz a seguir consolida os **12 casos de teste** planejados e executados nesta 3ª Bateria:

| ID | Cenário de Teste | Requisito | Procedimento de Teste | Resultado Esperado | Resultado Obtido | Status |
| :---: | :--- | :---: | :--- | :--- | :--- | :---: |
| **CT-01** | Bloqueio de Entrega de Estoque com Data Retroativa (Reteste DEF-01) | RF-023 / RN-006 | Realizar entrega de item de estoque informando data anterior ao sysdate. | Bloquear entrega retroativa ou exigir perfil de auditoria com validação temporal. | Sistema bloqueia com sucesso e restringe lançamentos com data anterior à atual. | **APROVADO** |
| **CT-02** | Consistência Cronológica de Licenças de Software | RF-028 / RNF-013 | Cadastrar licença com data de compra posterior à data de vencimento. | Impedir cadastro inconsistente alertando sobre a cronologia de vigência. | Sistema valida intervalo e bloqueia persistência de datas conflitantes. | **APROVADO** |
| **CT-03** | Controle de Saldo de Estoque e Almoxarifado | RF-025 | Tentar entregar quantidade de periféricos/consumíveis superior ao saldo disponível. | Bloquear operação alertando saldo insuficiente em estoque. | Sistema impede entrega excedente preservando o saldo físico do almoxarifado. | **APROVADO** |
| **CT-04** | Validação de E-mail no Cadastro de Usuários | RF-004 / RNF-006 | Cadastrar novo usuário informando e-mail com domínio tipográfico inexistente ("teste@gmailll.com"). | Rejeitar domínios tipográficos e validar formato estrito de e-mail corporativo. | Sistema aceita e cadastra a conta com e-mail inválido sem bloqueio ou confirmação. | **REPROVADO** |
| **CT-05** | Limite de Caracteres no Campo "Notas" do Computador | RF-010 / RF-015 | Inserir sequência contínua de caracteres extensos no campo "Notas" do cadastro de ativo. | Impor maxLength no formulário e aplicar quebra de linha CSS (break-words) na visualização. | Texto extenso não quebra linha e ultrapassa a margem da tela (horizontal overflow) na aba Detalhes. | **REPROVADO** |
| **CT-06** | Limite e Quebra de Linha em Observação de Entrega | RF-012 / RF-015 | Entregar computador AVT-0001 a colaborador inserindo cadeia longa de caracteres nas observações. | Conter o texto dentro dos limites do card de histórico de posse. | Texto quebra o limite do card e vaza para fora da tela na aba Posse. | **REPROVADO** |
| **CT-07** | Autenticação e Controle de Acesso por Cargo (Admin) | RF-001 / RF-006 | Efetuar login com credenciais de Administrador (`admin@sentinel.com`). | Emitir cookie de sessão seguro e liberar acesso irrestrito às rotas administrativas. | Autenticação rápida com perfil de Administrador e permissões completas ativas. | **APROVADO** |
| **CT-08** | Listagem e Busca de Ativos por Etiqueta e Série | RF-011 | Filtrar e buscar computadores por patrimônio ("AVT-0001") e serial number. | Retornar o ativo correspondente de forma reativa e conduzir à ficha completa. | Busca imediata com carregamento instantâneo da ficha do computador. | **APROVADO** |
| **CT-09** | Gestão de Colaboradores e Vinculação de Posse | RF-008 / RF-012 | Cadastrar colaborador ("PESSOA1") e selecioná-lo no fluxo de entrega do ativo. | Vincular colaborador à custódia do equipamento atualizando status para "EM USO". | Ativo vinculado com sucesso exibindo status "EM USO" e colaborador responsável. | **APROVADO** |
| **CT-10** | Fluxo de Baixa e Lixeira de Ativos (ERS v1.1) | RF-016 / RN-003 | Testar acionamento da ação "Dar baixa" em computador disponível. | Exigir motivo e data da baixa, enviando o ativo para a vista de baixados. | Modal de baixa valida dependências e exige devolução prévia caso em uso. | **APROVADO** |
| **CT-11** | Auditoria Compulsória de Movimentações | RNF-009 / RF-014 | Inspecionar histórico do ativo após entrega e alteração cadastral. | Registrar timestamp, operação e autor da modificação no log de auditoria. | Registro gravado com identificador do operador e data/hora do evento. | **APROVADO** |
| **CT-12** | Encerramento de Sessão (Logout) Seguro | RF-002 | Acionar logout na interface do usuário autenticado. | Remover cookie de sessão JWT e redirecionar imediatamente para a tela de Login. | Sessão destruída e rotas privadas inacessíveis após saída. | **APROVADO** |

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Abaixo, formalizam-se os **3 defeitos detectados e comprovados visualmente** na versão 3.0:

```
================================================================================
REGISTRO DE DEFEITO: DEF-01
================================================================================
Título: Aceite de e-mail corporativo com domínio fictício / erro tipográfico (teste@gmailll.com) no cadastro de novos operadores
Caso de Teste Relacionado: CT-04
Requisitos Violados: RF-004 (Gestão de Usuários), RNF-006 (Segurança e Integridade) e RNF-004 (Prevenção de Erros de Usuário)
Severidade Técnica: Média
Prioridade de Correção: Alta
Status: Aberto
Módulo: SentinelWeb / Usuários / Cadastro de Contas

Passos para Reprodução:
1. Acessar o sistema autenticado com perfil Administrador (admin@sentinel.com).
2. No menu lateral, navegar até a seção "Gestão" e clicar em "Usuários".
3. Clicar no botão "+ NOVO USUÁRIO".
4. Preencher o nome do operador ("TESTE"), selecionar o cargo ("Técnico") e, no campo "E-MAIL", inserir um endereço com domínio tipográfico evidente e inexistente: "teste@gmailll.com" (com 3 letras 'l').
5. Confirmar a criação do usuário.
6. Consultar a listagem principal de Usuários.

Resultado Esperado:
O sistema deve validar o formato de e-mail contra expressões regulares estritas e aplicar sanitização de domínios públicos conhecidos (impedindo typosquatting como @gmailll.com), exigindo confirmação de e-mail ou restringindo cadastros a domínios corporativos homologados pela organização.

Resultado Obtido:
A aplicação persistiu a conta normalmente sem qualquer aviso ou bloqueio. O usuário "TESTE" foi criado no sistema com o e-mail "teste@gmailll.com", gerando uma conta zumbi inacessível que jamais receberá comunicados operacionais ou senhas temporárias de redefinição (RF-005), além de expor a infraestrutura corporativa a riscos de segurança e sequestro de credenciais.

Evidência do Defeito:
- Listagem de usuários exibindo conta cadastrada com "teste@gmailll.com": evidencias/DEF01_usuario_email_ficticio_gmailll.png

Ação Corretiva Exigida:
- No frontend: Implementar validação com regex RFC 5322 e biblioteca de detecção de erros comuns de digitação de domínios (ex.: mailcheck.js).
- No backend: Validar existência de formato rigoroso no schema Zod da API e implementar envio compulsório de e-mail de ativação antes da liberação do acesso.
================================================================================
```

```
================================================================================
REGISTRO DE DEFEITO: DEF-02
================================================================================
Título: Ausência de limite de caracteres no campo "Notas" do computador causando transbordamento de tela (overflow) na ficha do ativo
Caso de Teste Relacionado: CT-05
Requisitos Violados: RF-010 (Cadastro de Ativos), RF-015 (Ficha do Ativo) e RNF-004 (Usabilidade, Responsividade e Integridade Visual)
Severidade Técnica: Alta
Prioridade de Correção: Alta
Status: Aberto
Módulo: SentinelWeb / Ativos / Computadores (Aba Detalhes)

Passos para Reprodução:
1. No menu lateral, acessar "Computadores" e clicar em "+ NOVO COMPUTADOR" (ou editar um computador existente, ex.: AVT-0001).
2. No campo "Notas", inserir ou colar uma cadeia contínua e extensa de caracteres sem quebras de linha ("TESTEEEEEEEEEEEE...").
3. Salvar o ativo e abrir a sua ficha cadastral.
4. Permanecer na aba "DETALHES" e inspecionar a seção inferior de "NOTAS".

Resultado Esperado:
O campo de notas deve restringir o volume de entrada (ex.: maxLength="500") e a interface de visualização deve aplicar propriedades CSS de quebra automática de texto (break-words, break-all ou overflow-wrap: anywhere), garantindo que o texto permaneça contido na largura útil do grid.

Resultado Obtido:
O formulário aceitou a entrada sem limite e, na tela de detalhes, a string é renderizada em linha única horizontal contínua. O texto rompe os limites do container do ativo e ultrapassa a margem direita do monitor (overflow horizontal), gerando barra de rolagem indesejada e quebrando a integridade visual da interface de gestão.

Evidência do Defeito:
- Ficha do computador AVT-0001 com texto de notas ultrapassando a tela: evidencias/DEF02_computador_notas_sem_limite_overflow.png

Ação Corretiva Exigida:
- Adicionar o atributo maxLength="500" no campo de notas no modal de criação e edição.
- Aplicar classes Tailwind de contenção no elemento renderizado na ficha de detalhes: `break-words break-all max-w-full overflow-hidden`.
================================================================================
```

```
================================================================================
REGISTRO DE DEFEITO: DEF-03
================================================================================
Título: Observação de entrega de ativo sem limite de caracteres e sem quebra automática de linha, rompendo o card de Histórico de Posse na aba Posse
Caso de Teste Relacionado: CT-06
Requisitos Violados: RF-012 (Entrega de Ativo), RF-015 (Ficha do Ativo — Aba Posse) e RNF-004 (Usabilidade e Integridade Visual)
Severidade Técnica: Média
Prioridade de Correção: Alta
Status: Aberto
Módulo: SentinelWeb / Ativos / Computadores (Aba Posse / Histórico de Custódia)

Passos para Reprodução:
1. Na listagem de Computadores, abrir o ativo "AVT-0001" e clicar na ação "Entregar".
2. Selecionar o colaborador de destino ("PESSOA1").
3. No campo de observação da entrega, inserir uma sequência extensa de caracteres contínuos sem espaços ("yyyyyyyyyyyyyyyyyy...").
4. Confirmar a entrega.
5. Acessar a aba "POSSE" na ficha do ativo AVT-0001 e inspecionar a seção "HISTÓRICO DE POSSE".

Resultado Esperado:
O card azul de histórico de posse deve delimitar o conteúdo das observações de entrega de forma responsiva, aplicando quebra de linha automática e preservando a integridade do layout do card e do badge de status ("ABERTA").

Resultado Obtido:
O texto da observação de entrega não quebra linha e se estende indefinidamente para a direita, rompendo a borda delimitadora do card azul e vazando para fora dos limites da tela, degradando a legibilidade e a estética profissional da ferramenta de auditoria.

Evidência do Defeito:
- Card do Histórico de Posse rompido pela observação com caracteres contínuos: evidencias/DEF03_entrega_observacao_sem_limite_rompe_card_posse.png

Ação Corretiva Exigida:
- Definir limite maxLength="255" no input de observação da entrega de ativos.
- Adicionar no card de histórico de posse a classe CSS `break-words break-all whitespace-pre-wrap` para forçar o empacotamento de textos atípicos dentro da largura interna do card.
================================================================================
```

---

## 4. MÉTRICAS DE QUALIDADE E CONFORMIDADE (ISO/IEC 25010)

| Característica | Avaliação | Parecer Técnico Consolidado |
| :--- | :---: | :--- |
| **Adequação Funcional** | **Boa** | A solução implementou com fidelidade os novos conceitos da ERS v1.1 (separação de usuários e colaboradores, controle de posse e baixa de ativos). A aceitação de e-mails inválidos (DEF-01) deve ser corrigida. |
| **Segurança e Confiabilidade** | **Boa** | A autenticação por cookies seguros com JWT e as travas temporais de estoque (reteste DEF-01) operam com estabilidade. É necessário sanar a validação de domínios corporativos. |
| **Usabilidade e Responsividade** | **Regular** | A presença de dois transbordamentos horizontais por ausência de `break-words` nas abas Detalhes (DEF-02) e Posse (DEF-03) compromete a ergonomia visual do painel. |
| **Eficiência de Desempenho** | **Excelente** | Transições de abas velozes alimentadas por TanStack Query e Vite, com baixa latência nas consultas ao banco de dados SQLite/PostgreSQL. |

---

## 5. CONCLUSÃO E PARECER TÉCNICO

A **3ª Bateria de Testes de Software do sistema Sentinel (Versão 3.0)** comprovou que a evolução arquitetural introduzida na ERS v1.1 conferiu robustez e maturidade à gestão patrimonial de TI (ITAM). 

A homologação final para operação plena demanda a correção de 3 apontamentos:
1. **DEF-01:** Bloqueio de e-mails fictícios com validação de domínios corporativos no cadastro de usuários (`RF-004`).
2. **DEF-02:** Aplicação de restrição de tamanho (`maxLength`) e CSS `break-words` nas notas de computadores (`RF-010`).
3. **DEF-03:** Contenção de layout e quebra de palavras nas observações de entrega de ativos na aba Posse (`RF-012`).

A resolução dessas não-conformidades garantirá um padrão corporativo rigoroso de auditoria, usabilidade e segurança para o ecossistema Sentinel.
