# Bateria de Testes de Software - PDS

**Projeto Avaliado:** Ovyu — O futuro das suas informações de saúde em um só lugar  
**Versão Avaliada:** 2.0 (Segunda Versão / Teste de Regressão e Evolução)  
**Ambiente Avaliado:** Aplicativo Móvel Android (Jetpack Compose / Room SQLite / DataStore)  
**Data de Execução:** 29/10/2026  
**Autor do Sistema Avaliado:** Gabriel Ribeiro Miranda Fagundes  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Orientadora Acadêmica:** Professora Dianne Dias Silva  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documento de Requisitos de Referência:** [Ovyu_ERS_Especificacao_de_Requisitos.pdf](Ovyu_ERS_Especificacao_de_Requisitos.pdf)  

---

## 1. APRESENTAÇÃO E OBJETIVO

Este documento formaliza a execução da **2ª Bateria de Testes de Software do sistema Ovyu (PDS de Terceiros)**, executada sobre o aplicativo móvel Android em dispositivo/emulador de teste, em estrita conformidade com as diretrizes normativas do arquivo [Instrução.md](../Instrução.md) e as orientações metodológicas da disciplina de PDS.

O Ovyu é um aplicativo móvel voltado ao paciente para organização e acompanhamento pessoal de saúde, centralizando informações de consultas médicas, tratamentos medicamentosos, exames e sintomas com persistência local estruturada via Room/SQLite.

O escopo desta 2ª bateria de testes avaliou:
1. **Controle de Acesso e Cadastro de Paciente:** Criação de conta local, preenchimento de campos obrigatórios e persistência de credenciais no banco local (`RF-001` e `RN-001`).
2. **Agenda de Consultas e Validação Temporal:** Cadastro de consultas médicas com datas retroativas e comportamento do status de agendamento na listagem (`RF-006` e `RF-010`).
3. **Gestão de Medicamentos e Ciclo de Tratamento:** Cadastro de posologia com período de uso retroativo e validação da classificação automática em tratamentos encerrados (`RN-004`).
4. **Política de Segurança de Senhas e Verificação Cadastral:** Comportamento do fluxo de onboarding frente a senhas sequenciais triviais e e-mails fictícios (`RN-003` e `RNF-004`).

O relatório organiza-se nos blocos normativos do PDS:
- **Bloco 3: Especificação e Execução de Testes:** Detalhamento formal dos 4 casos de teste executados (2 Aprovados e 2 Reprovados).
- **Bloco 4: Registro e Classificação de Defeitos:** Relatórios formais dos 2 defeitos identificados (DEF-01 e DEF-02) com severidade, prioridade e evidências visuais.

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES

### 2.1 Resumo Geral da Execução

| ID do Teste | Requisito / Regra | Título do Cenário | Status Final | Defeito Vinculado |
| :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-001, RF-002, RN-003 | Cadastro Local de Paciente e Liberação de Acesso ao App Móvel | **Aprovado** | N/A |
| **CT-02** | RF-006, RF-010, RNF-004 | Agendamento de Consulta com Data Retroativa e Status Inconsistente ("Agendada" em "Anteriores") | **Reprovado** | DEF-01 |
| **CT-03** | RF-006, RN-004, RNF-003 | Cadastro de Medicamento com Período Concluído e Classificação Automática em "Encerrado" | **Aprovado** | N/A |
| **CT-04** | RF-001, RN-001, RNF-008 | Aceite Permissivo de Senha Sequencial Trivial ("12345678") e E-mail Fictício sem Validação | **Reprovado** | DEF-02 |

---

### 2.2 Detalhamento dos Casos de Teste

#### Caso de Teste 01: Cadastro Local de Paciente e Liberação de Acesso ao App Móvel
* **Identificador:** CT-01
* **Requisitos Associados:** [RF-001](Ovyu_ERS_Especificacao_de_Requisitos.pdf) (Cadastrar paciente), [RF-002](Ovyu_ERS_Especificacao_de_Requisitos.pdf) (Autenticar paciente) e [RN-003](Ovyu_ERS_Especificacao_de_Requisitos.pdf) (Credenciais válidas).
* **Objetivo:** Verificar se a aplicação permite cadastrar um novo paciente no banco local Room informando nome, e-mail, senha e confirmação, com aceite dos termos de uso, liberando o acesso às funcionalidades principais de saúde.
* **Pré-condições:** Aplicativo Ovyu instalado e aberto na tela "Crie sua conta!".
* **Dados de Entrada:**
  * Nome: `Gustavo Teste`
  * E-mail: `gustavoteste@gmail.com`
  * Senha: `••••••••` (12345678)
  * Confirmação de Senha: `••••••••` (12345678)
  * Termos de Uso e Política de Privacidade: `[X] Marcado`
* **Passos para Execução:**
  1. Abrir o aplicativo Ovyu no dispositivo Android.
  2. Na tela de cadastro, preencher o Nome completo do paciente.
  3. Informar o e-mail e preencher senha e confirmação idênticas.
  4. Marcar o checkbox de concordância com os Termos de Uso.
  5. Clicar no botão azul **"Cadastrar"**.
* **Resultado Esperado:** O sistema deve validar os campos obrigatórios, persistir o registro do paciente no Room/SQLite e liberar o acesso às áreas internas do aplicativo (Início, Saúde e Perfil).
* **Resultado Obtido:** O cadastro foi realizado com sucesso, persistindo o paciente localmente e permitindo a navegação imediata para os módulos de consultas e medicamentos.
* **Evidência de Execução:** `evidencias/CT01_cadastro_paciente_email_senha.png` (Tela "Crie sua conta!" preenchida e submetida com sucesso).
* **Status:** **Aprovado**

---

#### Caso de Teste 02: Agendamento de Consulta com Data Retroativa e Status Inconsistente ("Agendada" em "Anteriores")
* **Identificador:** CT-02
* **Requisitos Associados:** [RF-006](Ovyu_ERS_Especificacao_de_Requisitos.pdf) (Gerenciar consultas) e [RF-010](Ovyu_ERS_Especificacao_de_Requisitos.pdf) (Exibir estados e mensagens compreensíveis).
* **Objetivo:** Verificar se o formulário de cadastro de nova consulta bloqueia a seleção de datas retroativas no passado para agendamentos futuros, ou se trata adequadamente o status do compromisso.
* **Pré-condições:** Paciente autenticado no aplicativo Ovyu, acessando a aba "Consultas".
* **Dados de Entrada:**
  * Médico(a) *: `Medico Teste`
  * Especialidade *: `Cardiologia`
  * Data *: `20/10/2026` (Data retroativa em 9 dias em relação à data corrente de 29/10/2026)
  * Horário *: `09:00`
  * Local: `Sala 10`
  * Observações: `teste`
* **Passos para Execução:**
  1. Na tela de Consultas, clicar no botão flutuante **"+ Nova consulta"**.
  2. Preencher os dados do profissional médico e especialidade.
  3. No campo "Data *", selecionar uma data anterior à data atual (`20/10/2026`).
  4. Preencher horário, local e observações.
  5. Clicar em **"Salvar consulta"**.
  6. Inspecionar a listagem principal de consultas.
* **Resultado Esperado:** O sistema deve conter validação impeditiva no seletor de datas bloqueando o agendamento de consultas em datas passadas, OU, caso permita registrar consultas pretéritas a título de histórico, deve gravá-las com status "Realizada" / "Concluída", e nunca como "Agendada".
* **Resultado Obtido:** O sistema aceitou a data retroativa sem qualquer restrição, salvou a consulta sob a seção "Anteriores", porém atribuiu o status incongruente de **"Agendada"** (badge azul), gerando uma contradição lógica grave entre a categoria temporal ("Anteriores") e o status de compromisso futuro ("Agendada").
* **Evidências de Execução:** 
  * `evidencias/CT02_formulario_consulta_data_retroativa.png` (Formulário preenchido com a data retroativa 20/10/2026).
  * `evidencias/DEF01_consulta_retroativa_status_agendada.png` (Listagem com a consulta exibida sob "Anteriores" com badge "Agendada").
* **Status:** **Reprovado**

---

#### Caso de Teste 03: Cadastro de Medicamento com Período Concluído e Classificação Automática em "Encerrado"
* **Identificador:** CT-03
* **Requisitos Associados:** [RF-006](Ovyu_ERS_Especificacao_de_Requisitos.pdf) / [RN-004](Ovyu_ERS_Especificacao_de_Requisitos.pdf) (Propriedade dos registros e histórico de saúde) e [RNF-003](Ovyu_ERS_Especificacao_de_Requisitos.pdf) (Persistência estruturada).
* **Objetivo:** Verificar se o aplicativo permite registrar medicamentos cujo período de uso já foi finalizado no passado, classificando-os coerentemente na listagem como tratamento concluído.
* **Pré-condições:** Usuário autenticado na área de "Medicamentos".
* **Dados de Entrada:**
  * Nome *: `Dipirona`
  * Dosagem *: `500mg`
  * Frequência *: `2 vezes ao dia`
  * Horário: `07:30`
  * Período de uso - Início *: `08/10/2026`
  * Período de uso - Fim *: `15/10/2026` (Data final anterior à data atual)
* **Passos para Execução:**
  1. Acessar a tela "Medicamentos" e clicar em **"+ Novo medicamento"**.
  2. Informar nome do fármaco e dosagem prescrita.
  3. Definir frequência e adicionar o horário programado (`07:30`).
  4. Definir período de início (`08/10/2026`) e fim (`15/10/2026`).
  5. Clicar em salvar medicamento.
* **Resultado Esperado:** O sistema deve processar o intervalo de datas, reconhecer que a data final é anterior à data do sistema e categorizar o medicamento como inativo/encerrado.
* **Resultado Obtido:** O aplicativo cadastrou com sucesso o fármaco e, de forma inteligente e consistente, posicionou o item na seção **"Pausados ou encerrados"**, atribuindo o badge cinza **"Encerrado"** com a chave seletora desligada.
* **Evidências de Execução:** 
  * `evidencias/CT03_formulario_medicamento_periodo_retroativo.png` (Formulário de cadastro com período 08/10 a 15/10).
  * `evidencias/CT03_medicamento_classificado_encerrado.png` (Tela de listagem exibindo o medicamento devidamente classificado como "Encerrado").
* **Status:** **Aprovado**

---

#### Caso de Teste 04: Aceite Permissivo de Senha Sequencial Trivial ("12345678") e E-mail Fictício sem Validação
* **Identificador:** CT-04
* **Requisitos Associados:** [RF-001](Ovyu_ERS_Especificacao_de_Requisitos.pdf) (Cadastrar paciente), [RN-001](Ovyu_ERS_Especificacao_de_Requisitos.pdf) (Unicidade e integridade cadastral) e [RNF-008](Ovyu_ERS_Especificacao_de_Requisitos.pdf) (Tratamento e segurança de dados).
* **Objetivo:** Verificar se o formulário de cadastro de usuário implementa políticas mínimas de complexidade de credenciais para proteção de dados sensíveis de saúde do paciente.
* **Pré-condições:** Tela "Crie sua conta!" aberta.
* **Dados de Entrada:**
  * E-mail: `gustavoteste@gmail.com` (Endereço não verificado)
  * Senha: `12345678` (Sequência numérica fraca e trivial)
* **Passos para Execução:**
  1. Acessar o formulário de cadastro de paciente.
  2. Informar um e-mail sem mecanismo de verificação prévia ou OTP.
  3. Informar no campo de senha a sequência puramente numérica `12345678`.
  4. Confirmar a senha e acionar o botão "Cadastrar".
* **Resultado Esperado:** O sistema deve exigir critérios mínimos de robustez para a senha (letras maiúsculas, minúsculas, números e caracteres especiais) e requerer confirmação cadastral, impedindo senhas óbvias vulneráveis a ataques de dicionário.
* **Resultado Obtido:** O sistema autorizou o registro instantaneamente, sem validação de complexidade de senha ou verificação de e-mail, criando a conta com a credencial fraca `12345678`.
* **Evidência de Execução:** `evidencias/CT01_cadastro_paciente_email_senha.png` (Formulário de cadastro permitindo avanço com senha numérica trivial).
* **Status:** **Reprovado**

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Em estrita conformidade com o padrão metodológico do PDS, formalizam-se as duas não-conformidades identificadas:

### Defeito Detectado: DEF-01

* **Título:** Inconsistência temporal no agendamento de consultas com permissão de data retroativa e status conflitante de "Agendada" em "Anteriores"
* **Caso de Teste Relacionado:** CT-02
* **Passos para Reprodução:**
  1. Abrir o Ovyu e navegar até a aba "Consultas".
  2. Clicar em "+ Nova consulta".
  3. Preencher Médico ("Medico Teste") e Especialidade ("Cardiologia").
  4. No campo Data, selecionar uma data no passado (ex: `20/10/2026`).
  5. Clicar em "Salvar consulta".
  6. Observar a listagem na tela principal de consultas.
* **Resultado Esperado:** O aplicativo deve bloquear a seleção de datas no passado para consultas com finalidade de agendamento (`minDate = sysdate`). Caso o objetivo seja registrar histórico de consulta realizada no passado, o status gerado deve ser automaticamente "Realizada" ou "Concluída", nunca "Agendada".
* **Resultado Obtido:** A consulta é salva e exibida na seção "Anteriores", mas ostenta o status de "Agendada", gerando uma inconsistência de negócio onde um compromisso já expirado é tratado pelo sistema como compromisso futuro.
* **Evidência do Defeito:** [CT02_formulario_consulta_data_retroativa.png](evidencias/CT02_formulario_consulta_data_retroativa.png) e [DEF01_consulta_retroativa_status_agendada.png](evidencias/DEF01_consulta_retroativa_status_agendada.png)  
  *Descrição da Evidência:* Captura do formulário com data 20/10/2026 e tela de listagem mostrando o badge "Agendada" alocado sob o grupo "Anteriores".
* **Severidade:** **Média** (Gera inconsistência semântica e falha de controle na agenda médica do paciente).
* **Prioridade:** **Alta** (Ajustar o datepicker para bloquear datas passadas OU criar status "Realizada" quando data < sysdate).
* **Status:** **Aberto**

---

### Defeito Detectado: DEF-02

* **Título:** Aceite permissivo de senha fraca/sequencial ("12345678") no cadastro de paciente sem política de complexidade
* **Caso de Teste Relacionado:** CT-04
* **Passos para Reprodução:**
  1. Na tela de criação de conta do Ovyu, preencher Nome e E-mail.
  2. No campo Senha e Confirmação de Senha, digitar a sequência numérica `12345678`.
  3. Aceitar os termos e clicar em "Cadastrar".
* **Resultado Esperado:** O formulário de registro deve aplicar validação de regex exigindo complexidade mínima (mínimo de 8 caracteres contendo letras e números) antes de autorizar a persistência da conta de paciente.
* **Resultado Obtido:** A conta é persistida no Room/SQLite com senha puramente sequencial e trivial sem qualquer advertência ou bloqueio de validação.
* **Evidência do Defeito:** [CT01_cadastro_paciente_email_senha.png](evidencias/CT01_cadastro_paciente_email_senha.png)  
  *Descrição da Evidência:* Tela de cadastro validando com sucesso credencial sequencial vulnerável.
* **Severidade:** **Média** (Vulnerabilidade de segurança em dados pessoais de saúde).
* **Prioridade:** **Média** (Implementar regra de validação no ViewModel antes do INSERT no DAO).
* **Status:** **Aberto**

---

## 4. CONCLUSÃO DA BATERIA DO OVYU

* **Total de Casos de Teste Executados:** 4
* **Casos Aprovados:** 2 (50,0%) - Criação e persistência local da conta de paciente (CT-01) e correta classificação automática de medicamentos com vigência finalizada no passado como "Encerrado" (CT-03).
* **Casos Reprovados:** 2 (50,0%) - Permissão de agendamento retroativo com status incongruente de "Agendada" em "Anteriores" (DEF-01) e permissividade com credencial sequencial no cadastro (DEF-02).
* **Casos Bloqueados:** 0 (0%)
* **Total de Defeitos Registrados:** 2 (DEF-01 e DEF-02)
* **Parecer Técnico:** O aplicativo Ovyu v2.0 apresenta excelente arquitetura visual em Jetpack Compose e boa implementação do Room para persistência estruturada de dados de saúde. A lógica de identificação de medicamentos encerrados funcionou perfeitamente. A correção da regra temporal no agendamento de consultas e o endurecimento das regras de senha garantirão a máxima consistência e segurança para a experiência do paciente.
