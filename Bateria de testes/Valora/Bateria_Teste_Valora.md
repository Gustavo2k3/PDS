# Bateria de Testes de Software - PDS

**Projeto Avaliado:** Valora: Sua Ferramenta de Apoio a Investimentos  
**Versão:** 1.0  
**Data de Execução:** 22/10/2026  
**Autores do Sistema Avaliado:** Kauê Felipe Neto Cardoso, Samuel Moraes e Köhler Nunes  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Documento de Requisitos de Referência:** [ERS - VALORA_ FERRAMENTA DE APOIO A INVESTIMENTOS.pdf](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Valora/ERS%20-%20VALORA_%20FERRAMENTA%20DE%20APOIO%20A%20INVESTIMENTOS.pdf)  

---

## 1. APRESENTAÇÃO E OBJETIVO

Este documento formaliza a execução da **1ª Bateria de Testes de Software do sistema Valora (PDS de Terceiros)**, realizada na aplicação web oficial publicada em nuvem (`https://investvalora.vercel.app`), em conformidade com as diretrizes do arquivo [instrução.md](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/instru%C3%A7%C3%A3o.md).

A avaliação contemplou os fluxos de acesso, gerenciamento de carteiras de ativos e averiguação das políticas de segurança de credenciais, com a especificação e execução organizadas no Bloco 3 e o registro formal de defeito catalogado no Bloco 4.

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES

### 2.1 Resumo Geral da Execução

| ID do Teste | Requisito / Regra | Título do Cenário | Status Final |
| :--- | :--- | :--- | :---: |
| **CT-01** | RF-001, RF-002 | Cadastro, Confirmação e Autenticação com Acesso ao Dashboard | **Aprovado** |
| **CT-02** | RF-020, RN-010 | Criação e Gerenciamento de Múltiplas Carteiras de Investimentos | **Aprovado** |
| **CT-03** | RF-001, RNF-003 | Política de Complexidade de Senhas em Plataforma Financeira | **Reprovado** |

---

### 2.2 Detalhamento dos Casos de Teste

#### Caso de Teste 01: Cadastro, Confirmação e Autenticação com Acesso ao Dashboard

**Identificador:** CT-01  
**Requisitos Associados:** [RF-001](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Valora/ERS%20-%20VALORA_%20FERRAMENTA%20DE%20APOIO%20A%20INVESTIMENTOS.pdf) (Cadastro de usuário) e [RF-002](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Valora/ERS%20-%20VALORA_%20FERRAMENTA%20DE%20APOIO%20A%20INVESTIMENTOS.pdf) (Autenticação por e-mail e senha)  
**Objetivo:** Verificar se a plataforma Valora permite o cadastro de novo investidor, envia e-mail de ativação via Supabase Auth e, após a confirmação, autentica o usuário e carrega o painel central da carteira.  

**Pré-condições:**  
1. Aplicação web Valora ativa no endereço de deploy `https://investvalora.vercel.app`.  
2. Banco de dados Supabase e serviço de envio de e-mails operacionais.  
3. Acesso à caixa postal do e-mail informado para validação do link de confirmação.  

**Dados de Entrada:**  
- Nome completo: `Gustavo Sousa`  
- E-mail: `yutobravo@gmail.com`  
- Senha: `••••••••`  

**Passos para Execução:**  
1. Acessar a página de login da plataforma em `https://investvalora.vercel.app/login`.  
2. Clicar no link "Criar conta" para acessar `/cadastro`.  
3. Preencher os campos Nome completo, E-mail e Senha e clicar no botão "Criando conta...".  
4. Observar o modal "Confirme seu email" orientando a verificação da caixa de entrada.  
5. Acessar o e-mail, clicar no link de confirmação emitido pelo Supabase.  
6. Retornar à tela de login, inserir e-mail e senha e clicar em "Entrar".  

**Resultado Esperado:**  
- O usuário deve ser autenticado com sucesso e redirecionado para a tela inicial (`/inicio`).  
- O painel deve renderizar a saudação nominal ("Olá, Gustavo"), o status da carteira ativa ("Minha Carteira"), os cards de consolidação patrimonial (Patrimônio total, Lucro total, Proventos, Rentabilidade) e o badge de identificação do usuário ("GS - Gustavo Sousa (Investidor)").  

**Resultado Obtido:**  
- O fluxo de cadastro, envio de confirmação e login ocorreu com perfeição. O painel analítico carregou instantaneamente com todos os módulos operacionais e personalização para o investidor autenticado.  

**Evidências de Execução:**  
- Modal de confirmação de e-mail: [evidencias/CT01_modal_confirmacao_email.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Valora/evidencias/CT01_modal_confirmacao_email.png)  
  ![Confirmação Supabase](evidencias/CT01_modal_confirmacao_email.png)  
- Painel analítico logado com sucesso: [evidencias/CT01_dashboard_logado.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Valora/evidencias/CT01_dashboard_logado.png)  
  ![Dashboard Valora](evidencias/CT01_dashboard_logado.png)  

**Status:** Aprovado  

---

#### Caso de Teste 02: Criação e Gerenciamento de Múltiplas Carteiras de Investimentos

**Identificador:** CT-02  
**Requisitos Associados:** [RF-020](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Valora/ERS%20-%20VALORA_%20FERRAMENTA%20DE%20APOIO%20A%20INVESTIMENTOS.pdf) (Cadastro e gerenciamento de posições/carteira) e [RN-010](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Valora/ERS%20-%20VALORA_%20FERRAMENTA%20DE%20APOIO%20A%20INVESTIMENTOS.pdf) (Associação da carteira ao usuário)  
**Objetivo:** Verificar se a plataforma permite a criação de carteiras adicionais para segregação de estratégias de investimentos e se a alternância de carteira ativa é refletida no cabeçalho do sistema.  

**Pré-condições:**  
1. Usuário logado na plataforma Valora.  
2. Existência de pelo menos uma carteira padrão ("Minha Carteira").  

**Dados de Entrada:**  
- Nome da nova carteira: `carteira teste`  

**Passos para Execução:**  
1. No menu lateral de navegação, clicar na opção **"Carteiras"**.  
2. Clicar no botão **"+ Nova carteira"**.  
3. Inserir o nome `"carteira teste"` e salvar.  
4. Na tela de listagem de carteiras, localizar o card recém-criado e clicar no botão de seleção.  
5. Observar o seletor rápido no canto superior esquerdo do cabeçalho.  

**Resultado Esperado:**  
- A nova carteira deve ser persistida no Supabase vinculada ao `user_id` do investidor.  
- A grade de carteiras deve exibir tanto a "Minha Carteira" (principal) quanto a "carteira teste", identificando esta última como "Selecionada".  
- O seletor global do topo deve atualizar imediatamente indicando a "carteira teste" como escopo ativo de visualização.  

**Resultado Obtido:**  
- A carteira "carteira teste" foi criada com sucesso, recebeu o badge visual de "Selecionada" e o dropdown superior sincronizou o contexto da aplicação para a nova carteira.  

**Evidências de Execução:**  
- Tela de gerenciamento de carteiras: [evidencias/CT02_gestao_carteiras.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Valora/evidencias/CT02_gestao_carteiras.png)  
  ![Gestão de Carteiras](evidencias/CT02_gestao_carteiras.png)  

**Status:** Aprovado  

---

#### Caso de Teste 03: Política de Complexidade de Senhas em Plataforma Financeira

**Identificador:** CT-03  
**Requisitos Associados:** [RF-001](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Valora/ERS%20-%20VALORA_%20FERRAMENTA%20DE%20APOIO%20A%20INVESTIMENTOS.pdf) (Cadastro de usuário) e [RNF-003](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Valora/ERS%20-%20VALORA_%20FERRAMENTA%20DE%20APOIO%20A%20INVESTIMENTOS.pdf) (Segurança de credenciais e criptografia)  
**Objetivo:** Avaliar a robustez do mecanismo de autenticação contra o uso de senhas fracas, verificando se o sistema impede o cadastramento e login com combinações puramente numéricas e triviais.  

**Pré-condições:**  
1. Acesso à tela de autenticação do Valora.  

**Dados de Entrada:**  
- E-mail: `yutobravo@gmail.com`  
- Senha: `12345678` (Sequência numérica fraca, sem letras, sem símbolos)  

**Passos para Execução:**  
1. No formulário de cadastro, inserir o e-mail do usuário e preencher o campo Senha com a sequência numérica trivial `"12345678"`.  
2. Submeter o cadastro e confirmar o link de ativação.  
3. Acessar a tela de login (`/login`), inserir o e-mail `yutobravo@gmail.com` e a senha `"12345678"`.  
4. Clicar no botão "Exibir senha" (ícone de olho) para atestar visualmente os caracteres e clicar em "Entrar".  

**Resultado Esperado:**  
- Sendo o Valora uma plataforma direcionada à gestão de patrimônio financeiro e investimentos, a política de segurança (**RNF-003**) deveria exigir regras de complexidade alfanumérica (letras maiúsculas, minúsculas e caracteres especiais), rejeitando senhas previsíveis como "12345678" para resguardar a conta de ataques de dicionário e força bruta.  

**Resultado Obtido:**  
- A aplicação validou unicamente a restrição de tamanho mínimo (`length >= 8`) e aceitou a senha sequencial `"12345678"` sem exigir qualquer complexidade, permitindo a autenticação normal e concedendo acesso integral à visualização de patrimônio e ativos.  

**Evidências de Execução:**  
- Tela de login com a senha numérica fraca aceita: [evidencias/CT01_login_senha_fraca.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Valora/evidencias/CT01_login_senha_fraca.png)  
  ![Senha Fraca Valora](evidencias/CT01_login_senha_fraca.png)  

**Status:** Reprovado  

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Conforme preconizado na Fase 2 da instrução oficial, abre-se formalmente o seguinte registro de defeito:

### Defeito Detectado: DEF-01

**Título:** Ausência de política de complexidade de senhas permitindo credenciais numéricas triviais em plataforma financeira  
**Caso de Teste Relacionado:** CT-03  

**Passos para Reprodução:**  
1. Acessar a página de cadastro do Valora (`https://investvalora.vercel.app/cadastro`).  
2. Preencher os campos cadastrais informando a senha trivial `"12345678"`.  
3. Confirmar a conta e acessar a tela de login.  
4. Inserir o e-mail cadastrado e digitar a senha `"12345678"`.  
5. Clicar no botão "Entrar".  
6. Observar a autenticação concedida sem nenhuma exigência de robustez.  

**Resultado Esperado:**  
- O sistema deve validar os critérios mínimos de complexidade de segurança (conforme o requisito **RNF-003**), exigindo ao menos uma letra maiúscula, uma minúscula e um caractere especial/número, impedindo o uso de sequências óbvias como `12345678`.  

**Resultado Obtido:**  
- O sistema aceitou a credencial puramente numérica e realizou a autenticação com sucesso, expondo a conta do investidor a riscos de invasão por ataques automatizados de força bruta.  

**Evidência do Defeito:**  
- Arquivo: [DEF01_senha_fraca_valora.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Valora/evidencias/CT01_login_senha_fraca.png)  
- *Descrição da evidência:* Captura de tela do formulário de autenticação comprovando a senha numérica trivial `12345678` preenchida com o ícone de visibilidade ativo e o botão "Entrar" liberado.  
![Evidência DEF-01](evidencias/CT01_login_senha_fraca.png)  

**Severidade:** Média (Permite o uso de credenciais fracas em um sistema de controle de finanças e investimentos, embora não comprometa a estabilidade do servidor).  
**Prioridade:** Média (A correção é de baixo esforço, podendo ser implementada com uma regra de schema Zod com regex de complexidade no `signupSchema`).  
**Status:** Aberto  

---

## 4. CONCLUSÃO DA BATERIA DO VALORA

- **Total de Casos de Teste Executados:** 3  
- **Casos Aprovados:** 2 (66,7%)  
- **Casos Reprovados:** 1 (33,3%)  
- **Casos Bloqueados:** 0 (0%)  
- **Total de Defeitos Registrados:** 1 (DEF-01)  
- **Parecer Técnico:** O sistema Valora possui excelente acabamento visual em tema escuro, boa responsividade e integração funcional com os serviços de banco e autenticação do Supabase, incluindo o fluxo correto de envio de confirmação de e-mail. A criação e o chaveamento de carteiras de investimento (CT-02) operaram conforme o esperado. O defeito reportado (DEF-01) indica uma oportunidade pontual de aprimoramento na política de validação de senhas, atendendo plenamente aos critérios de rigor metodológico estabelecidos para a disciplina de Processo de Desenvolvimento de Software.
