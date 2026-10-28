# Bateria de Testes de Software - PDS

**Projeto Avaliado:** NOMADE RUN – Um Projeto de Gestão e Gamificação de Corridas Urbanas  
**Versão Avaliada:** 2.0 (Segunda Versão / Teste de Regressão e Evolução)  
**Data de Execução:** 27/10/2026  
**Autores do Sistema Avaliado:** Gabryel Gomes Bahmad Camapum e Mateus Augusto De Faria Brito  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Orientadora Acadêmica:** Professora Dianne Dias Silva  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documento de Requisitos de Referência:** [NOMADE RUN - Um Projeto de Gestão e Gamificação de Corridas Urbanas.pdf](NOMADE%20RUN%20-%20Um%20Projeto%20de%20Gest%C3%A3o%20e%20Gamifica%C3%A7%C3%A3o%20de%20Corridas%20Urbanas.pdf)  

---

## 1. APRESENTAÇÃO E OBJETIVO

Este documento formaliza a execução da **2ª Bateria de Testes de Software do sistema NOMADE RUN (PDS de Terceiros)**, realizada no protótipo funcional em execução web local (`http://localhost:8081`), em estrita conformidade com as diretrizes do arquivo [Instrução.md](../Instrução.md).

O escopo desta bateria avaliou:
1. **Geolocalização e Territorialização Gamificada:** Comportamento do mapa georreferenciado interativo, permissão de localização do corredor em tempo real e visualização das zonas urbanas por facção (*Volt Runners*).
2. **Algoritmo Anti-Fraude e Validação de Trajeto:** Validação de regra de descarte compulsório de corridas espúrias com menos de 2 pontos de GPS ou duração insignificante.
3. **Controle de Acesso e Segurança Cadastral:** Comportamento do formulário de registro frente ao uso de e-mails fictícios e senhas de baixa complexidade ("12345678").

O relatório organiza-se nos blocos normativos do PDS:
- **Bloco 3: Especificação e Execução de Testes:** Detalhamento formal dos 4 casos de teste executados (2 Aprovados e 2 Reprovados).
- **Bloco 4: Registro e Classificação de Defeitos:** Relatórios formais dos defeitos identificados (DEF-01 e DEF-02) com severidade, prioridade e evidências visuais.

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES

### 2.1 Resumo Geral da Execução

| ID do Teste | Requisito / Regra | Título do Cenário | Status Final | Defeito Vinculado |
| :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-007, RNF-013 | Rastreamento Georreferenciado e Visualização de Zonas Territoriais no Mapa | **Aprovado** | N/A |
| **CT-02** | RF-005, RN-002 | Validação de Trajeto Mínimo e Descarte de Corrida Curta (< 2 Pontos de GPS) | **Aprovado** | N/A |
| **CT-03** | RF-001, RNF-013 | Cadastro de Corredor com E-mail Fictício sem Confirmação Prévia | **Reprovado** | DEF-01 |
| **CT-04** | RF-001, RNF-012 | Aceite de Senha Numérica Trivial e Sequencial ("12345678") no Cadastro | **Reprovado** | DEF-02 |

---

### 2.2 Detalhamento dos Casos de Teste

#### Caso de Teste 01: Rastreamento Georreferenciado e Visualização de Zonas Territoriais no Mapa
* **Identificador:** CT-01
* **Requisitos Associados:** [RF-007](NOMADE%20RUN%20-%20Um%20Projeto%20de%20Gest%C3%A3o%20e%20Gamifica%C3%A7%C3%A3o%20de%20Corridas%20Urbanas.pdf) (Mapa de Território e Zonas de Facções) e [RNF-013](NOMADE%20RUN%20-%20Um%20Projeto%20de%20Gest%C3%A3o%20e%20Gamifica%C3%A7%C3%A3o%20de%20Corridas%20Urbanas.pdf) (Privacidade e Permissão de Localização).
* **Objetivo:** Verificar se a aplicação obtém a autorização de localização do dispositivo, plota com precisão o marcador de posição do corredor em tempo real e renderiza os polígonos territoriais das facções em Goiânia.
* **Pré-condições:** Usuário com facção escolhida (*Volt Runners*) e permissão de GPS concedida no navegador/dispositivo.
* **Dados de Entrada:** Localização ativa em Goiânia (Setor Sul / Jardim Goiás).
* **Passos para Execução:**
  1. Acessar o aplicativo na aba "Mapa".
  2. Confirmar a concessão de permissão de localização solicitada pelo navegador.
  3. Observar o carregamento da camada cartográfica no tema escuro.
  4. Verificar a plotagem do ponto de localização do usuário (marcador circular).
  5. Inspecionar a delimitação das 58 zonas urbanas coloridas conforme a facção controladora.
* **Resultado Esperado:** O mapa deve ser renderizado de forma fluida, posicionando o pin do corredor em sua coordenada real e exibindo as zonas territoriais das facções com polígonos e contornos nítidos, com a barra inferior de ação "▶ Correr" pronta para uso.
* **Resultado Obtido:** O sistema obteve a localização com sucesso, renderizou o mapa escuro com alta fidelidade visual, exibiu as 58 zonas territoriais mapeadas em Goiânia e disponibilizou o controle "▶ Correr" perfeitamente.
* **Evidência de Execução:** `evidencias/CT01_aprovacao_localizacao_mapa_zonas.png` (Tela do Mapa com as zonas das facções e o ponto de localização do corredor em tempo real).
* **Status:** **Aprovado**

---

#### Caso de Teste 02: Validação de Trajeto Mínimo e Descarte de Corrida Curta (< 2 Pontos de GPS)
* **Identificador:** CT-02
* **Requisitos Associados:** [RF-005](NOMADE%20RUN%20-%20Um%20Projeto%20de%20Gest%C3%A3o%20e%20Gamifica%C3%A7%C3%A3o%20de%20Corridas%20Urbanas.pdf) (Registro de Corridas e Sessões) e [RN-002](NOMADE%20RUN%20-%20Um%20Projeto%20de%20Gest%C3%A3o%20e%20Gamifica%C3%A7%C3%A3o%20de%20Corridas%20Urbanas.pdf) (Critério Mínimo de Pontos de GPS e Validação de Trajeto).
* **Objetivo:** Verificar se o sistema descarta sessões de corrida espúrias, interrompidas de forma prematura ou com tempo insuficiente para gerar trajeto válido de GPS, evitando fraudes na gamificação.
* **Pré-condições:** Usuário na tela de início de corrida.
* **Dados de Entrada:**
  * Modalidade: `Corrida livre`
  * Modo: `Simulação`
  * Tempo de execução: Inferior a 5 segundos (sem deslocamento)
* **Passos para Execução:**
  1. Clicar no botão "▶ Correr".
  2. No modal "Nova corrida", selecionar "Corrida livre" e sinal "Simulação".
  3. Clicar em "▶ Começar".
  4. Interromper/finalizar a sessão imediatamente após o início.
  5. Observar a tela de envio e processamento da corrida pelo servidor.
* **Resultado Esperado:** Em conformidade com as regras anti-fraude, o servidor deve auditar a amostra de GPS e rejeitar percursos sem dados consistentes, alertando o usuário e não computando pontos indevidos.
* **Resultado Obtido:** O sistema processou a submissão e rejeitou a corrida, exibindo na barra inferior o aviso: *"A corrida foi curta demais para ser salva (menos de 2 pontos de GPS)."*, descartando a sessão de forma íntegra.
* **Evidências de Execução:** 
  * `evidencias/CT02_nova_corrida_modal.jpg` (Modal de configuração da nova corrida).
  * `evidencias/CT02_descarte_corrida_curta_gps.png` (Tela do servidor rejeitando a corrida curta por insuficiência de pontos de GPS).
* **Status:** **Aprovado**

---

#### Caso de Teste 03: Cadastro de Corredor com E-mail Fictício sem Confirmação Prévia
* **Identificador:** CT-03
* **Requisitos Associados:** [RF-001](NOMADE%20RUN%20-%20Um%20Projeto%20de%20Gest%C3%A3o%20e%20Gamifica%C3%A7%C3%A3o%20de%20Corridas%20Urbanas.pdf) (Cadastro de Usuário) e [RNF-013](NOMADE%20RUN%20-%20Um%20Projeto%20de%20Gest%C3%A3o%20e%20Gamifica%C3%A7%C3%A3o%20de%20Corridas%20Urbanas.pdf) (Segurança e Validação de Contas).
* **Objetivo:** Avaliar se o fluxo de onboarding impede o uso de e-mails arbitrários/fictícios e exige a comprovação de titularidade antes de conceder acesso ao ambiente do jogo.
* **Pré-condições:** Acesso ao formulário de cadastro em `http://localhost:8081/cadastro`.
* **Dados de Entrada:**
  * E-mail: `teste@gmail.com`
  * Nome de usuário: `gustavo_teste`
  * Data de nascimento: `30/05/2003`
  * Cidade natal: `Goiania`
* **Passos para Execução:**
  1. Acessar a tela "Criar conta".
  2. Preencher os campos com o e-mail não autenticado `teste@gmail.com`.
  3. Marcar os termos de uso e política de privacidade.
  4. Clicar no botão laranja "Criar conta".
  5. Observar o comportamento pós-registro.
* **Resultado Esperado:** O sistema deve colocar a conta em espera e solicitar confirmação por e-mail ou código OTP antes de liberar a escolha de facção e acesso ao mapa.
* **Resultado Obtido:** O sistema aceitou o e-mail fictício e avançou imediatamente para a tela de boas-vindas ("Como você quer ser chamado? gustavo_teste / Escolher meu time"), permitindo criação ilimitada de contas fantasmas.
* **Evidências de Execução:** 
  * `evidencias/DEF01_cadastro_email_ficticio_senha_fraca.png` (Formulário preenchido com teste@gmail.com).
  * `evidencias/DEF01_onboarding_direto_sem_confirmacao.png` (Tela de boas-vindas liberada diretamente sem tela de confirmação).
* **Status:** **Reprovado**

---

#### Caso de Teste 04: Aceite de Senha Numérica Trivial e Sequencial ("12345678") no Cadastro
* **Identificador:** CT-04
* **Requisitos Associados:** [RF-001](NOMADE%20RUN%20-%20Um%20Projeto%20de%20Gest%C3%A3o%20e%20Gamifica%C3%A7%C3%A3o%20de%20Corridas%20Urbanas.pdf) (Cadastro Seguro) e [RNF-012](NOMADE%20RUN%20-%20Um%20Projeto%20de%20Gest%C3%A3o%20e%20Gamifica%C3%A7%C3%A3o%20de%20Corridas%20Urbanas.pdf) (Política de Senhas Fortes e Segurança).
* **Objetivo:** Verificar se o formulário de cadastro bloqueia credenciais fracas, sequenciais ou puramente numéricas.
* **Pré-condições:** Tela de cadastro aberta.
* **Dados de Entrada:** Senha: `12345678`
* **Passos para Execução:**
  1. No formulário de registro, preencher o campo "Senha" com a sequência `12345678`.
  2. Observar o indicador de força e se o botão "Criar conta" permanece habilitado.
  3. Clicar em "Criar conta".
* **Resultado Esperado:** O sistema deve bloquear o envio do formulário, exigindo no mínimo caracteres maiúsculos, minúsculos, numéricos e símbolos, impedindo senhas sequenciais vulneráveis.
* **Resultado Obtido:** O sistema apenas emitiu um aviso passivo *"Fraca. Aceita, mas misture letras maiúsculas, números e símbolos."* e manteve a submissão autorizada, permitindo registrar a conta com a senha trivial `12345678`.
* **Evidência de Execução:** `evidencias/DEF01_cadastro_email_ficticio_senha_fraca.png` (Formulário exibindo o indicador de senha fraca porém aceita).
* **Status:** **Reprovado**

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Conforme as diretrizes oficiais do PDS, registram-se abaixo as duas não-conformidades encontradas:

### Defeito Detectado: DEF-01

* **Título:** Criação e ativação direta de conta de corredor com endereço de e-mail fictício sem verificação prévia
* **Caso de Teste Relacionado:** CT-03
* **Passos para Reprodução:**
  1. Acessar o endereço de cadastro do NOMADE RUN (`http://localhost:8081/cadastro`).
  2. Preencher qualquer e-mail não autenticado (ex: `teste@gmail.com`).
  3. Preencher nome de usuário, senha e data de nascimento.
  4. Marcar os Termos de Uso e Política de Privacidade e clicar em "Criar conta".
  5. Constatar o redirecionamento imediato para o fluxo de onboarding e jogo.
* **Resultado Esperado:** A conta deve exigir verificação via token de confirmação ou e-mail com link de ativação antes de liberar o acesso aos times e mapas.
* **Resultado Obtido:** A aplicação ativa a conta instantaneamente, permitindo o uso de e-mails inexistentes ou de terceiros, com risco de criação massiva de contas para manipulação territorial.
* **Evidência do Defeito:** [DEF01_cadastro_email_ficticio_senha_fraca.png](evidencias/DEF01_cadastro_email_ficticio_senha_fraca.png) e [DEF01_onboarding_direto_sem_confirmacao.png](evidencias/DEF01_onboarding_direto_sem_confirmacao.png)  
  *Descrição da Evidência:* Telas sequenciais comprovando a criação com e-mail não verificado e a entrada direta na seleção de facções.
* **Severidade:** **Média** (Vulnerabilidade de integridade cadastral e risco de contas bot no ecossistema).
* **Prioridade:** **Alta** (Essencial para garantir que corredores reais pontuem para suas facções).
* **Status:** **Aberto**

---

### Defeito Detectado: DEF-02

* **Título:** Aceite permissivo de senha trivial e sequencial ("12345678") no cadastro com status "Fraca. Aceita"
* **Caso de Teste Relacionado:** CT-04
* **Passos para Reprodução:**
  1. No formulário de cadastro, inserir no campo Senha a sequência `12345678`.
  2. Observar a legenda em vermelho abaixo do campo: *"Fraca. Aceita, mas misture letras maiúsculas, números e símbolos."*.
  3. Concluir o cadastro clicando em "Criar conta".
* **Resultado Esperado:** O botão de criação deve permanecer desabilitado enquanto a senha não atingir os requisitos mínimos de complexidade alfanumérica e símbolos (RNF-012).
* **Resultado Obtido:** O sistema trata a fraqueza da senha apenas como advertência opcional e autoriza o envio da credencial vulnerável.
* **Evidência do Defeito:** [DEF01_cadastro_email_ficticio_senha_fraca.png](evidencias/DEF01_cadastro_email_ficticio_senha_fraca.png)  
  *Descrição da Evidência:* Captura da tela de cadastro com a barra vermelha e a mensagem comprovando que o sistema permite o avanço mesmo com senha fraca.
* **Severidade:** **Média** (Vulnerabilidade de segurança em credenciais de acesso de corredores).
* **Prioridade:** **Alta** (Bloqueio estrito de senhas triviais recomendado para mitigar ataques de dicionário).
* **Status:** **Aberto**

---

## 4. CONCLUSÃO DA BATERIA DO NOMADE RUN

* **Total de Casos de Teste Executados:** 4
* **Casos Aprovados:** 2 (50,0%) - Sucesso no rastreamento de localização e renderização de zonas territoriais (CT-01) e eficácia do algoritmo de descarte de corrida curta de GPS (CT-02).
* **Casos Reprovados:** 2 (50,0%) - Liberação de conta com e-mail fictício sem confirmação (DEF-01) e permissividade com senha fraca no cadastro (DEF-02).
* **Casos Bloqueados:** 0 (0%)
* **Total de Defeitos Registrados:** 2 (DEF-01 e DEF-02)
* **Parecer Técnico:** O NOMADE RUN v2.0 demonstrou alta sofisticação técnica e estabilidade nas funções centrais de mapa, geolocalização e descarte anti-fraude de percursos espúrios. A correção das fragilidades no processo de onboarding (validação compulsória de senha forte e verificação de e-mail) consolidará uma solução altamente segura e pronta para escala competitiva.
