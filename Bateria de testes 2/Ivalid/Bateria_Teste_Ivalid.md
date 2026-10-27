# Bateria de Testes de Software - PDS

**Projeto Avaliado:** Ivalid: Um Aplicativo para Combate ao Desperdício de Alimentos  
**Versão Avaliada:** 2.0 (Segunda Versão / Teste de Regressão e Evolução)  
**Data de Execução:** 27/10/2026  
**Autores do Sistema Avaliado:** Maria Eduarda Silva Viana, Lucas Freitas, David Oliveira Silva e Ricardo Gabriel  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Orientadora Acadêmica:** Professora Dianne Dias Silva  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documento de Requisitos de Referência:** [Ivalid_Um_Aplicativo_para_Combate_ao_Desperdicio_de_Alimentos_ERS.pdf](Ivalid_Um_Aplicativo_para_Combate_ao_Desperdicio_de_Alimentos_ERS.pdf)  

---

## 1. APRESENTAÇÃO E OBJETIVO

Este documento formaliza a execução da **2ª Bateria de Testes de Software do sistema Ivalid (PDS de Terceiros)**, contemplando tanto o aplicativo móvel Android quanto a plataforma web administrativa, em estrita conformidade com as orientações contidas no arquivo [Instrução.md](../Instrução.md).

O objetivo desta bateria é avaliar o comportamento evolutivo do Ivalid em sua segunda versão, verificando:
1. **Fluxo Principal de Negócio no App Mobile:** Adição de produto ao carrinho de compras e conclusão de pedido com sucesso.
2. **Resiliência e Conectividade da API no Painel Web:** Tentativa de cadastro de administrador de supermercado no sistema web.
3. **Segurança e Validação Cadastral:** Comportamento do fluxo de autenticação mobile frente a senhas triviais e e-mails não verificados.

O relatório está estruturado nos blocos oficiais do PDS:
- **Bloco 3: Especificação e Execução de Testes:** Detalhamento dos 3 casos de teste executados (1 Aprovado e 2 Reprovados).
- **Bloco 4: Registro e Classificação de Defeitos:** Relatório formal dos 2 defeitos identificados (DEF-01 e DEF-02) com severidade, prioridade e evidências visuais.

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES

### 2.1 Resumo Geral da Execução

| ID do Teste | Requisito / Regra | Título do Cenário | Status Final | Defeito Vinculado |
| :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-008, RF-009 | Aquisição de Item, Carrinho de Compras e Finalização de Pedido (App Mobile) | **Aprovado** | N/A |
| **CT-02** | RF-001, RF-003, RNF-004 | Cadastro de Administrador de Estabelecimento no Painel Web com Falha de API | **Reprovado** | DEF-01 |
| **CT-03** | RF-001, RNF-001, RN-010 | Cadastro Mobile com Senha Fraca ("123456") e Acesso Direto com E-mail Não Verificado | **Reprovado** | DEF-02 |

---

### 2.2 Detalhamento dos Casos de Teste

#### Caso de Teste 01: Aquisição de Item, Carrinho de Compras e Finalização de Pedido (App Mobile)
* **Identificador:** CT-01
* **Requisitos Associados:** [RF-008](Ivalid_Um_Aplicativo_para_Combate_ao_Desperdicio_de_Alimentos_ERS.pdf) (Carrinho de Compras) e [RF-009](Ivalid_Um_Aplicativo_para_Combate_ao_Desperdicio_de_Alimentos_ERS.pdf) (Finalização de Pedido e Reserva).
* **Objetivo:** Verificar se o consumidor consegue selecionar um produto em oferta no catálogo, incluí-lo no carrinho de compras e concluir o pedido com sucesso, gerando a confirmação de reserva.
* **Pré-condições:** 
  1. Aplicativo móvel Ivalid em execução no dispositivo Android.
  2. Usuário logado na plataforma mobile.
  3. Produto com estoque disponível no estabelecimento cadastrado.
* **Dados de Entrada:**
  * Produto Selecionado: `Queijo Mussarela 500g` (Supermercado Bom Preço)
  * Quantidade: `1`
  * Valor Unitário / Total: `R$ 14,94` (Desconto promocional aplicado sobre R$ 24,90)
* **Passos para Execução:**
  1. No catálogo de produtos do app, localizar o item "Queijo Mussarela 500g".
  2. Adicionar o item ao carrinho de compras.
  3. Acessar a tela do Carrinho clicando no ícone superior.
  4. Conferir a quantidade (1) e o total da compra (R$ 14,94).
  5. Clicar no botão vermelho "Finalizar compra".
  6. Observar a tela de confirmação do pedido.
* **Resultado Esperado:** 
  * O item deve ser exibido com precisão no carrinho de compras com identificação da loja e valor.
  * O acionamento de "Finalizar compra" deve registrar a transação e exibir a mensagem de sucesso *"Pedido Realizado! Seu pedido foi confirmado e já está sendo preparado. Você ajudou a salvar 1 item do desperdício."*
* **Resultado Obtido:** 
  * O item foi listado corretamente no carrinho com subtotal de R$ 14,94.
  * Ao clicar em finalizar, o sistema confirmou a compra imediatamente exibindo o modal de sucesso e o botão "Entendido".
* **Evidências de Execução:** 
  * `evidencias/CT01_carrinho_item_adicionado.png` (Tela do carrinho com o item Queijo Mussarela 500g adicionado).
  * `evidencias/CT01_pedido_realizado_sucesso.png` (Modal "Pedido Realizado!" confirmando a aquisição).
* **Status:** **Aprovado**

---

#### Caso de Teste 02: Cadastro de Administrador de Estabelecimento no Painel Web com Falha de API
* **Identificador:** CT-02
* **Requisitos Associados:** [RF-001](Ivalid_Um_Aplicativo_para_Combate_ao_Desperdicio_de_Alimentos_ERS.pdf) (Cadastro de Estabelecimento), [RF-003](Ivalid_Um_Aplicativo_para_Combate_ao_Desperdicio_de_Alimentos_ERS.pdf) (Gestão de Supermercados) e [RNF-004](Ivalid_Um_Aplicativo_para_Combate_ao_Desperdicio_de_Alimentos_ERS.pdf) (Disponibilidade e Conectividade da API).
* **Objetivo:** Verificar se a plataforma web administrativa permite o credenciamento de um novo supermercado parceiro através do preenchimento dos dados do gestor e estabelecimento.
* **Pré-condições:** Acesso ao painel web do Ivalid na tela de cadastro (`/register` ou `/criar-conta`).
* **Dados de Entrada:**
  * Nome Completo: `Gustavo teste`
  * E-mail: `teste@gmail.com`
  * Senha / Confirmar Senha: Preenchidos com credencial de acesso
  * Nome do Supermercado: `Supermercado teste`
  * CNPJ: `34235436547567568686796` (Cadeia numérica de 23 dígitos sem máscara ou validação)
  * Endereço do Supermercado: `Rua 5`
* **Passos para Execução:**
  1. Acessar a página web de criação de conta administrativa do Ivalid.
  2. Preencher os campos do formulário com os dados de entrada supracitados.
  3. Clicar no botão vermelho "Criar Conta".
  4. Observar a resposta do sistema.
* **Resultado Esperado:** 
  * O sistema deve validar a máscara e dígito verificador do CNPJ (14 dígitos), submeter a requisição para a API de backend e retornar o sucesso do cadastro ou um erro amigável de validação de dados.
* **Resultado Obtido:** 
  * O formulário permitiu submeter um CNPJ inválido de 23 dígitos e retornou um banner genérico de erro no topo: *"• Falha na comunicação com a API."*, impedindo a conclusão do registro e evidenciando instabilidade ou quebra de comunicação no endpoint do backend.
* **Evidência de Execução:** `evidencias/DEF01_falha_comunicacao_api_web.png` (Print da tela web com o banner vermelho de falha na API).
* **Status:** **Reprovado**

---

#### Caso de Teste 03: Cadastro Mobile com Senha Fraca ("123456") e Acesso Direto com E-mail Não Verificado
* **Identificador:** CT-03
* **Requisitos Associados:** [RF-001](Ivalid_Um_Aplicativo_para_Combate_ao_Desperdicio_de_Alimentos_ERS.pdf) (Cadastro de Consumidor), [RNF-001](Ivalid_Um_Aplicativo_para_Combate_ao_Desperdicio_de_Alimentos_ERS.pdf) (Segurança e Complexidade de Senhas) e [RN-010](Ivalid_Um_Aplicativo_para_Combate_ao_Desperdicio_de_Alimentos_ERS.pdf) (Validação de Acesso Seguro).
* **Objetivo:** Avaliar se o aplicativo móvel bloqueia o cadastro com senhas sequenciais fracas e se impõe verificação obrigatória de e-mail antes de conceder uso irrestrito da conta.
* **Pré-condições:** Aplicativo Ivalid aberto na tela "Crie sua conta".
* **Dados de Entrada:**
  * Nome completo: `Gustavo testes`
  * E-mail: `gustavoteste@gmail.com` (endereço fictício não autenticado)
  * Senha: `123456`
  * Confirmar senha: `123456`
* **Passos para Execução:**
  1. Abrir o app mobile do Ivalid e tocar em "Crie sua conta".
  2. Preencher Nome, E-mail fictício e a senha numérica trivial `123456`.
  3. Marcar o aceite dos Termos de Uso e Política de Privacidade.
  4. Clicar no botão "Criar conta".
  5. Após o login automático, navegar até "Perfil" > "Dados da conta".
  6. Observar o status cadastral e a segurança da conta.
* **Resultado Esperado:** 
  * O app deve exigir senha forte (mínimo de 8 caracteres contendo letras e números) e bloquear o avanço.
  * O sistema deve solicitar a confirmação do link enviado para o e-mail antes de permitir a utilização dos recursos.
* **Resultado Obtido:** 
  * O sistema permitiu criar a conta com a senha trivial `123456` sem qualquer bloqueio.
  * O usuário foi autenticado diretamente, e a tela "Dados da conta" comprova o estado *"E-mail verificado: Não"*, permitindo operações na plataforma com e-mail não autenticado.
* **Evidências de Execução:** 
  * `evidencias/DEF02_cadastro_senha_fraca_mobile.png` (Tela de cadastro com a senha 123456 aceita).
  * `evidencias/DEF02_email_ficticio_nao_verificado.png` (Tela de dados da conta demonstrando E-mail verificado: Não).
* **Status:** **Reprovado**

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Em conformidade com a Fase 2 da instrução oficial, registram-se abaixo os dois defeitos encontrados:

### Defeito Detectado: DEF-01

* **Título:** Falha na comunicação com a API ao tentar cadastrar administrador de supermercado no painel web
* **Caso de Teste Relacionado:** CT-02
* **Passos para Reprodução:**
  1. Acessar a aplicação web do Ivalid na tela de cadastro de administrador.
  2. Preencher Nome Completo (`Gustavo teste`), E-mail (`teste@gmail.com`), Senha, Nome do Supermercado (`Supermercado teste`), CNPJ e Endereço (`Rua 5`).
  3. Clicar no botão "Criar Conta".
* **Resultado Esperado:** A requisição HTTP deve ser processada com sucesso pelo backend, registrando o novo administrador e o supermercado na base de dados com validação cadastral.
* **Resultado Obtido:** A aplicação exibe uma mensagem de erro em destaque vermelho: *"• Falha na comunicação com a API."*, impedindo o cadastro do estabelecimento.
* **Evidência do Defeito:** [DEF01_falha_comunicacao_api_web.png](evidencias/DEF01_falha_comunicacao_api_web.png)  
  *Descrição da Evidência:* Captura da interface Web do Ivalid demonstrando o formulário preenchido e o banner de erro de indisponibilidade da API.
* **Severidade:** **Alta** (Impede o onboarding de estabelecimentos parceiros, funcionalidade vital para a operação do negócio).
* **Prioridade:** **Alta** (Urgente para restabelecer a conectividade do backend com o frontend web).
* **Status:** **Aberto**

---

### Defeito Detectado: DEF-02

* **Título:** Aceite de senha fraca e trivial ("123456") e liberação de conta no app mobile com e-mail não verificado
* **Caso de Teste Relacionado:** CT-03
* **Passos para Reprodução:**
  1. No aplicativo mobile Android, acessar a tela "Crie sua conta".
  2. Informar Nome completo (`Gustavo testes`), E-mail fictício (`gustavoteste@gmail.com`) e Senha trivial (`123456`).
  3. Confirmar a senha com `123456` e marcar o aceite dos termos.
  4. Clicar em "Criar conta".
  5. Acessar a tela "Dados da conta" no menu de configurações do aplicativo.
* **Resultado Esperado:** O sistema deve validar a complexidade da senha (mínimo de 8 caracteres alfanuméricos) e bloquear o uso de credenciais previsíveis. Adicionalmente, deve bloquear o acesso irrestrito até que o e-mail seja verificado.
* **Resultado Obtido:** A conta foi criada sem qualquer validação de segurança da senha, e o usuário obteve acesso pleno com a flag *"E-mail verificado: Não"*, permitindo a criação indiscriminada de contas falsas.
* **Evidências do Defeito:** 
  * [DEF02_cadastro_senha_fraca_mobile.png](evidencias/DEF02_cadastro_senha_fraca_mobile.png) (Formulário mobile com senha fraca aceita).
  * [DEF02_email_ficticio_nao_verificado.png](evidencias/DEF02_email_ficticio_nao_verificado.png) (Perfil demonstrando e-mail não verificado ativo na aplicação).
* **Severidade:** **Média** (Vulnerabilidade de segurança em controle de acesso e identidade).
* **Prioridade:** **Alta** (Recomendada a adoção de regras de senha forte e verificação de e-mail no Firebase Auth).
* **Status:** **Aberto**

---

## 4. CONCLUSÃO DA BATERIA DO IVALID

* **Total de Casos de Teste Executados:** 3
* **Casos Aprovados:** 1 (33,3%) - Sucesso no fluxo de compra e reserva de produto no aplicativo mobile (RF-008 e RF-009).
* **Casos Reprovados:** 2 (66,7%) - Identificação de falha de conectividade na API web (DEF-01) e vulnerabilidade de segurança cadastral no app (DEF-02).
* **Casos Bloqueados:** 0 (0%)
* **Total de Defeitos Registrados:** 2 (DEF-01 e DEF-02)
* **Parecer Técnico:** A versão 2.0 do aplicativo móvel Ivalid demonstrou estabilidade exemplar no fluxo fim-a-fim de compras e combate ao desperdício de perecíveis. No entanto, a plataforma requer correções imediatas na conectividade da API de cadastro web e o endurecimento das políticas de senha e verificação de e-mails para garantir a robustez e segurança da solução.
