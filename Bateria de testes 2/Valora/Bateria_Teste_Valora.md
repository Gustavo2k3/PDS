# Bateria de Testes de Software - PDS

**Projeto Avaliado:** Valora: Sua Ferramenta de Apoio a Investimentos  
**Versão Avaliada:** 2.0 (Segunda Versão / Teste de Regressão e Evolução)  
**Data de Execução:** 27/10/2026  
**Autores do Sistema Avaliado:** Kauê Felipe Neto Cardoso, Samuel Moraes e Köhler Nunes  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Orientadora Acadêmica:** Professora Dianne Dias Silva  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documento de Requisitos de Referência:** [ERS - VALORA_ FERRAMENTA DE APOIO A INVESTIMENTOS.pdf](ERS%20-%20VALORA_%20FERRAMENTA%20DE%20APOIO%20A%20INVESTIMENTOS.pdf)  

---

## 1. APRESENTAÇÃO E OBJETIVO

Este documento formaliza a execução da **2ª Bateria de Testes de Software do sistema Valora (PDS de Terceiros)**, executada na aplicação web oficial publicada em nuvem (`https://investvalora.vercel.app`), em estrita conformidade com as orientações do arquivo [Instrução.md](../Instrução.md).

O escopo desta bateria avaliou:
1. **Consolidação Financeira e Matemática de Desempenho:** Aferição da capacidade do sistema em calcular e refletir com fidelidade a desvalorização patrimonial de mercado e rentabilidade negativa dos investimentos.
2. **Segurança e Validação de Credenciais:** Reteste das regras de complexidade de senha no módulo de perfil, comprovando a obrigatoriedade de no mínimo 8 caracteres.
3. **Módulo de Monitoramento e Alertas:** Execução do fluxo de cadastro de novo alerta de preço para notificação de oscilações de cotação.

O relatório organiza-se nos blocos normativos do PDS:
- **Bloco 3: Especificação e Execução de Testes:** Detalhamento formal dos 3 casos de teste executados (2 Aprovados e 1 Reprovado).
- **Bloco 4: Registro e Classificação de Defeitos:** Relatório formal da não-conformidade identificada (DEF-01) com análise de impacto, passos para reprodução e evidência visual comprobatória.

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES

### 2.1 Resumo Geral da Execução

| ID do Teste | Requisito / Regra | Título do Cenário | Status Final | Defeito Vinculado |
| :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-005, RF-006 | Cômputo Matemático de Rentabilidade e Consolidação Patrimonial com Desvalorização | **Aprovado** | N/A |
| **CT-02** | RF-003, RNF-001 | Validação de Política de Senhas Fortes (Mínimo de 8 Caracteres) na Alteração de Senha | **Aprovado** | N/A |
| **CT-03** | RF-012, RNF-004 | Criação e Persistência de Alertas de Preço de Ativos no Módulo de Monitoramento | **Reprovado** | DEF-01 |

---

### 2.2 Detalhamento dos Casos de Teste

#### Caso de Teste 01: Cômputo Matemático de Rentabilidade e Consolidação Patrimonial com Desvalorização
* **Identificador:** CT-01
* **Requisitos Associados:** [RF-005](ERS%20-%20VALORA_%20FERRAMENTA%20DE%20APOIO%20A%20INVESTIMENTOS.pdf) (Painel de Desempenho e Rentabilidade) e [RF-006](ERS%20-%20VALORA_%20FERRAMENTA%20DE%20APOIO%20A%20INVESTIMENTOS.pdf) (Cálculo de Lucro/Prejuízo Total e Rentabilidade Percentual).
* **Objetivo:** Verificar se a plataforma Valora processa corretamente o impacto da desvalorização dos ativos sobre o patrimônio total investido, calculando o ganho de capital negativo e a rentabilidade proporcional com exatidão matemática.
* **Pré-condições:** 
  1. Usuário investidor logado na plataforma (`https://investvalora.vercel.app`).
  2. Carteira ativa selecionada ("carteira teste") com aportes e lançamentos previamente registrados.
* **Dados de Entrada:**
  * Carteira: `carteira teste`
  * Valor Investido: `R$ 130,00`
  * Cotação de Fechamento / Valor Atual: `R$ 105,76`
* **Passos para Execução:**
  1. Acessar o sistema Valora e navegar até a tela "Início" (`/inicio`).
  2. Selecionar a "carteira teste" no seletor superior de carteiras.
  3. Inspecionar o card "Patrimônio total" e o valor investido.
  4. Inspecionar o card "Lucro total" e o ganho de capital.
  5. Inspecionar o card "Rentabilidade" e o gráfico de "Evolução do patrimônio".
* **Resultado Esperado:** 
  * O sistema deve realizar a dedução correta: $	ext{Lucro Total} = 	ext{Patrimônio Total} - 	ext{Valor Investido} = 105,76 - 130,00 = -R\$\ 24,24$.
  * A rentabilidade deve refletir o percentual exato: $(-24,24 / 130,00) 	imes 100 = -18,65\%$.
  * O gráfico analítico de barras deve renderizar a posição patrimonial em R$ 105,76 com clareza.
* **Resultado Obtido:** 
  * Todos os indicadores matemáticos foram calculados e apresentados com exatidão absoluta: Patrimônio Total de R$ 105,76, Lucro Total de -R$ 24,24 e Rentabilidade negativa de -18,65%.
  * O gráfico de evolução refletiu a barra patrimonial proporcionalmente no período de 1 ano.
* **Evidência de Execução:** `evidencias/CT01_consolidacao_patrimonio_desvalorizacao.png` (Captura do Dashboard comprovando o cálculo de desvalorização e os indicadores consolidados).
* **Status:** **Aprovado**

---

#### Caso de Teste 02: Validação de Política de Senhas Fortes (Mínimo de 8 Caracteres) na Alteração de Senha
* **Identificador:** CT-02
* **Requisitos Associados:** [RF-003](ERS%20-%20VALORA_%20FERRAMENTA%20DE%20APOIO%20A%20INVESTIMENTOS.pdf) (Gestão de Perfil / Alteração de Senha) e [RNF-001](ERS%20-%20VALORA_%20FERRAMENTA%20DE%20APOIO%20A%20INVESTIMENTOS.pdf) (Segurança e Complexidade de Credenciais).
* **Objetivo:** Verificar se a funcionalidade de troca de senha no perfil do usuário exige o comprimento mínimo de 8 caracteres e bloqueia tentativas com senhas curtas.
* **Pré-condições:** Usuário autenticado na plataforma Valora.
* **Dados de Entrada:**
  * Nova senha: Senha curta com menos de 8 caracteres (ex: 7 caracteres)
  * Confirmar nova senha: Senha idêntica à digitada acima
* **Passos para Execução:**
  1. No menu lateral ou avatar do usuário, acessar a página "Perfil e conta".
  2. Rolar até a seção "Mudar minha senha".
  3. No campo "Nova senha", inserir uma senha com menos de 8 caracteres.
  4. Repetir a mesma senha no campo "Confirmar nova senha".
  5. Clicar no botão roxo "Salvar nova senha".
  6. Observar o comportamento e as mensagens de validação da interface.
* **Resultado Esperado:** 
  * O sistema deve barrar a submissão e exibir uma mensagem de erro explícita indicando a exigência de no mínimo 8 caracteres (faixa de 8 a 256 caracteres com complexidade).
* **Resultado Obtido:** 
  * O sistema bloqueou a gravação da senha curta e exibiu em destaque vermelho abaixo do botão a mensagem: *"Senha deve ter no mínimo 8 caracteres"*, garantindo a integridade e segurança da conta do investidor.
* **Evidência de Execução:** `evidencias/CT02_validacao_senha_minimo_8_caracteres.png` (Captura da tela de Perfil exibindo o aviso de validação de tamanho mínimo).
* **Status:** **Aprovado**

---

#### Caso de Teste 03: Criação e Persistência de Alertas de Preço de Ativos no Módulo de Monitoramento
* **Identificador:** CT-03
* **Requisitos Associados:** [RF-012](ERS%20-%20VALORA_%20FERRAMENTA%20DE%20APOIO%20A%20INVESTIMENTOS.pdf) (Alertas e Monitoramento de Preço de Ativos) e [RNF-004](ERS%20-%20VALORA_%20FERRAMENTA%20DE%20APOIO%20A%20INVESTIMENTOS.pdf) (Disponibilidade e Resiliência da Solução).
* **Objetivo:** Verificar se o investidor consegue cadastrar um alerta de preço-alvo para monitorar quando um ativo atingir determinado patamar de cotação.
* **Pré-condições:** Usuário logado navegando no módulo de "Alertas".
* **Dados de Entrada:**
  * Ativo: Identificador do ticker a monitorar
  * Condição: `Abaixo de`
  * Preço-alvo (R$): `10`
* **Passos para Execução:**
  1. No painel inicial ou menu, navegar até a seção "Alertas".
  2. Clicar no botão para criar novo alerta (+ ou "Ver todos os alertas").
  3. No modal lateral "Novo alerta de preço", preencher o campo Ativo.
  4. Selecionar a condição "Abaixo de".
  5. Estipular o preço-alvo de `R$ 10,00`.
  6. Clicar no botão "Criar alerta".
  7. Observar o processamento da requisição.
* **Resultado Esperado:** 
  * O alerta deve ser gravado com sucesso no banco de dados Supabase e listado na grade de "Alertas recentes" da carteira.
* **Resultado Obtido:** 
  * A requisição falhou, e o sistema exibiu uma mensagem de erro em vermelho acima do botão: *"Não foi possível criar o alerta. Tente novamente."*, impossibilitando a criação do alerta e a ativação do serviço de monitoramento.
* **Evidência de Execução:** `evidencias/DEF01_falha_criacao_alerta_preco.png` (Captura do modal com a mensagem de erro ao submeter o alerta).
* **Status:** **Reprovado**

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Em conformidade com a Fase 2 da instrução oficial, registra-se a não-conformidade detectada durante a execução da 2ª bateria:

### Defeito Detectado: DEF-01

* **Título:** Falha na criação e persistência de alertas de preço de ativos no módulo de monitoramento
* **Caso de Teste Relacionado:** CT-03
* **Passos para Reprodução:**
  1. Acessar a aplicação Valora (`https://investvalora.vercel.app`) com usuário autenticado.
  2. Navegar até a página ou painel de "Alertas".
  3. No modal "Novo alerta de preço", inserir o código/ticket do ativo.
  4. Selecionar a condição (ex: "Abaixo de").
  5. Digitar o valor de preço-alvo (ex: `10`).
  6. Clicar no botão roxo "Criar alerta".
* **Resultado Esperado:** O alerta deve ser inserido na tabela de alertas da carteira do usuário e ativado para monitoramento contínuo das cotações de mercado.
* **Resultado Obtido:** A aplicação rejeita ou não consegue processar a requisição, exibindo o aviso em vermelho *"Não foi possível criar o alerta. Tente novamente."*, mantendo a listagem vazia ("Nenhum alerta encontrado").
* **Evidência do Defeito:** [DEF01_falha_criacao_alerta_preco.png](evidencias/DEF01_falha_criacao_alerta_preco.png)  
  *Descrição da Evidência:* Captura de tela da interface do Valora mostrando o modal lateral "Novo alerta de preço" preenchido com a mensagem de erro de criação em vermelho.
* **Severidade:** **Média** (Funcionalidade de alerta comprometida, mas as demais áreas de carteiras e dashboard permanecem operacionais).
* **Prioridade:** **Alta** (Recurso relevante para investidores acompanharem momentos oportunos de entrada e saída de ativos).
* **Status:** **Aberto**

---

## 4. CONCLUSÃO DA BATERIA DO VALORA

* **Total de Casos de Teste Executados:** 3
* **Casos Aprovados:** 2 (66,7%) - Consolidação patrimonial e cálculo de desvalorização financeira com precisão (CT-01) e validação de política de senha forte de no mínimo 8 caracteres no perfil (CT-02).
* **Casos Reprovados:** 1 (33,3%) - Falha na criação de alertas de preço no modal de monitoramento (DEF-01).
* **Casos Bloqueados:** 0 (0%)
* **Total de Defeitos Registrados:** 1 (DEF-01)
* **Parecer Técnico:** A versão 2.0 do Valora consolidou avanços expressivos na exatidão dos cálculos de rentabilidade patrimonial negativa e na robustez da política de segurança de credenciais. A resolução do defeito de persistência de alertas (DEF-01) complementará a suíte de ferramentas de apoio ao investidor.
