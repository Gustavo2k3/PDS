# Relatório de Testes de Software — 5ª Bateria (v5.0)

**Sistema Avaliado:** Ivalid: Um Aplicativo para Combate ao Desperdício de Alimentos  
**Módulos Avaliados:** Aplicativo do Cliente e Aplicativo Ivalid Entrega (Flutter/Dart — Android)  
**Versão Avaliada:** 5.0 (Quinta Bateria de Testes / Homologação Mobile e Registro de Defeitos)  
**Ambiente de Teste:** Emulador Android Pixel 6 Pro (Android API 37.2) e Smartphone Físico Android  
**Data da Execução:** 16 de novembro de 2026  
**Autores do Sistema Avaliado:** Lucas Freitas Fé Silva, David Oliveira, Ricardo Gabriel e Maria Eduarda Viana  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos de Software (ERS-IVALID v1.6), Planilha de Casos de Teste (Entrega Semanal 5) e Instrução do PDS (Instrução.md)  

---

## 1. Caracterização do Sistema e Metodologia

O ecossistema **Ivalid** é uma solução mobile completa voltada ao consumo sustentável e combate ao desperdício de alimentos. É composto pelo aplicativo principal do consumidor e pelo aplicativo especializado **Ivalid Entrega**, dedicado à logística de entregadores parceiros. O ecossistema opera sobre Flutter/Dart integrado a backend em Supabase e PostgreSQL.

### Objetivos da 5ª Bateria de Testes:
1. **Auditoria de Cálculos e Métricas de Impacto no App Cliente:** Verificar a acurácia da Calculadora de Impacto Social/Financeiro em projeções de 6 e 12 meses.
2. **Avaliação Ergonômica e Acessibilidade no App Ivalid Entrega (WCAG 2.1):** Analisar a visibilidade e taxa de contraste do interruptor central de disponibilidade (Online/Offline) na tela inicial do entregador.
3. **Validação de Entrada de Dados no Cadastro de Entregadores:** Verificar a existência de máscaras automáticas e prevenção de erros no preenchimento de campos de data no fluxo de onboarding.
4. **Homologação de Regras de Carrinho e Estados Vazios (*Empty States*):** Validar a restrição de estoque conjunto (compra e doação) e a apresentação amigável de abas sem itens.

---

## 2. Bloco 3: Especificação e Execução dos Testes

| ID Caso | Requisito / Regra | Procedimento de Teste | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT99** | RF-018<br>RN-012 | App Cliente: Acessar `Perfil > Seu impacto > Calculadora de impacto`, selecionar 3 itens/sem, 50% doação e período de 6 meses. | Exibir economia maior que zero proporcional aos 39 itens de consumo próprio (~R$ 3,49/item $\rightarrow$ ~R$ 136,11). | O sistema exibe 78 itens salvos (39 próprios, 39 doados), porém a Economia estimada permanece zerada (`R$ 0,00`). | **Reprovado** | **DF85 / IV5-DEF01** |
| **CT100** | RF-018<br>RN-012 | App Cliente: Na Calculadora de impacto, alterar período para 12 meses (78 itens próprios, 78 doados). | Economia estimada deve ser positiva e dobrar em relação ao período semestral. | Economia estimada continua sendo renderizada como `R$ 0,00`, enquanto CO2 e água são calculados. | **Reprovado** | **DF85 / IV5-DEF01** |
| **CT101** | RNF-004<br>WCAG 1.4.11 | App Ivalid Entrega: Abrir tela Início com entregador offline e localizar controle de disponibilidade. | Interruptor com contraste mínimo de 3:1 e rótulo claro indicando a ação de ficar online. | Controle aparece como contorno cinza muito claro (#E0E0E0 sobre #FFFFFF, contraste 1,4:1) quase invisível. | **Reprovado** | **DF86 / IV5-DEF02** |
| **CT102** | RNF-004<br>Seção 6.2 | App Ivalid Entrega: No cadastro (Passo 1/6), digitar `18082005` no campo `Data de nascimento`. | Aplicar máscara dinâmica `dd/mm/aaaa` durante a digitação aceitando a data válida. | Texto permanece `18082005` sem barras e exibe alerta em vermelho *"Formato inválido"*, bloqueando o avanço. | **Reprovado** | **DF87 / IV5-DEF03** |
| **CT103** | RF-012<br>RN-008 | App Cliente: Carrinho com limite de estoque de 13 unidades, adicionando itens para compra e doação. | O limite de estoque deve consolidar a soma das unidades para consumo e para doação social. | Sistema barra adições excedentes com o aviso *"Limite de estoque atingido (13 un.)"* de forma precisa. | **Aprovado** | — |
| **CT104** | RF-012<br>RN-001 | App Cliente: Carrinho — validação do cálculo total da compra com múltiplos itens e descontos. | Cálculo aritmético exato de subtotais e taxa de entrega sem divergências de centavos. | Valores conferidos perfeitamente: 3 itens a R$ 8,90 = R$ 26,70; +1 = R$ 35,60; total com 12 itens = R$ 115,70. | **Aprovado** | — |
| **CT105** | RNF-004<br>Seção 6.2 | App Cliente: Acessar a aba `Flash` em momento que não há produtos cadastrados com até 10 dias de validade. | Apresentar estado vazio (*empty state*) com ilustração amigável e texto explicativo. | Exibe corretamente a mensagem *"Nenhuma oferta Flash no momento"* sem quebras de layout. | **Aprovado** | — |
| **CT106** | RNF-004<br>Seção 6.2 | App Cliente: Tocar no ícone de sino de Notificações na Home quando não houver avisos recebidos. | Apresentar estado vazio limpo com atalho para configuração de preferências. | Exibe a mensagem *"Nenhuma notificação por enquanto"* e botão funcional para gerenciar preferências. | **Aprovado** | — |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (DF85 / IV5-DEF01)
* **Título:** Calculadora de impacto mostra Economia `R$ 0,00` mesmo com itens de consumo próprio selecionados nos períodos de 6 e 12 meses.
* **Casos de Teste Relacionados:** CT99 e CT100
* **Requisitos Violados:** RF-018 (Impacto e histórico de economia do consumidor), RN-012 (Cálculo de economia estimada) e RNF-004 (Adequação funcional).
* **Ambiente de Ocorrência:** Aplicativo do Cliente (Flutter) — Tela `Perfil` $\rightarrow$ `Seu impacto` $\rightarrow$ `Calculadora de impacto`.
* **Passos para Reprodução:**
  1. Abrir o aplicativo Ivalid Cliente e navegar para a aba **Perfil**.
  2. Tocar no cartão **Seu impacto**.
  3. No modal da Calculadora, selecionar o ritmo de compra de **3 itens por semana** com proporção de **50% para doação**.
  4. Selecionar o período de **6 meses** (39 itens de consumo próprio e 39 itens doados).
  5. Inspecionar a seção "Resultado estimado" e ler o valor do campo **Economia**.
  6. Repetir o teste alterando a chave de período para **12 meses** (78 itens de consumo próprio).
* **Resultado Esperado:** O campo Economia deve apresentar um valor monetário positivo estimado e proporcional aos itens de consumo próprio. Como referência da própria tela, o usuário já economizou R$ 59,38 com 17 itens salvos (~R$ 3,49/item). Logo, para 39 itens a economia estimada deveria ser de aproximadamente **R$ 136,11** (6 meses) e **R$ 272,22** (12 meses).
* **Resultado Obtido:** O aplicativo exibe **`R$ 0,00`** para ambos os períodos de 6 e 12 meses, calculando corretamente o volume de água e CO2 poupados, mas deixando o cálculo financeiro totalmente zerado.
* **Impacto no Sistema:** Descredibiliza a proposta de valor do aplicativo e frustra o consumidor, que não visualiza o benefício financeiro de comprar produtos com desconto.
* **Evidências do Defeito:**
  * `evidencias/DEF01_calculadora_6_meses_economia_zero.png` (Economia R$ 0,00 com 39 itens em 6 meses)
  * `evidencias/DEF01_calculadora_12_meses_economia_zero.png` (Economia R$ 0,00 com 78 itens em 12 meses)
* **Severidade:** **Média** (Inconsistência funcional em funcionalidade promocional/motivacional).
* **Prioridade:** **Média** (Ajuste de fórmula na controller Flutter).
* **Status:** **Aberto**

---

### 🔴 Defeito 02 (DF86 / IV5-DEF02)
* **Título:** Seletor de disponibilidade offline/online do Ivalid Entrega com baixíssimo contraste e quase invisível (violação WCAG 2.1).
* **Caso de Teste Relacionado:** CT101
* **Requisitos Violados:** RNF-004 (Acessibilidade e Usabilidade), WCAG 2.1 Critério 1.4.11 (Contraste de componentes de interface não-textuais $\ge$ 3:1) e Seção 6.2 da ERS.
* **Ambiente de Ocorrência:** Aplicativo Ivalid Entrega (Flutter) — Tela `Início` (Home do entregador parceiro).
* **Passos para Reprodução:**
  1. Abrir o aplicativo **Ivalid Entrega** com uma conta de entregador previamente cadastrada e em estado **offline**.
  2. Observar o cabeçalho e a área central do cartão de disponibilidade na tela inicial.
  3. Localizar o interruptor responsável por conectar o profissional à rede de entregas.
* **Resultado Esperado:** O seletor principal de disponibilidade deve ter destaque visual imediato, com contraste mínimo de 3:1 contra o fundo branco, contorno bem definido e texto explícito de apoio (ex: *"Ficar online"* / *"Disponível para entregas"*), permitindo ao entregador operar o app sob sol forte na rua.
* **Resultado Obtido:** O seletor é renderizado com um contorno cinza extremamente claro (`#E0E0E0` sobre fundo `#FFFFFF`, relação de contraste de apenas **1,4:1**), sem preenchimento ou rótulo textual legível, parecendo um elemento desativado ou imperceptível.
* **Impacto no Sistema:** Barreira severa de acessibilidade e usabilidade para o entregador motociclista/ciclista em trânsito, que pode acreditar que o sistema está travado ou que não é possível iniciar o turno de trabalho.
* **Evidência do Defeito:**
  * `evidencias/DEF02_entrega_seletor_offline_baixo_contraste.png`
* **Severidade:** **Média** (Barreira de acessibilidade e visualização em botão primário).
* **Prioridade:** **Média** (Ajuste de cores primárias e contraste no tema Flutter).
* **Status:** **Aberto**

---

### 🔴 Defeito 03 (DF87 / IV5-DEF03)
* **Título:** Campo "Data de nascimento" no cadastro do Ivalid Entrega carece de máscara dinâmica, aceita 18082005 e rejeita como formato inválido.
* **Caso de Teste Relacionado:** CT102
* **Requisitos Violados:** RNF-004 (Prevenção e tratamento de erros de entrada de dados) e Seção 6.2 da ERS (Formulários amigáveis no onboarding).
* **Ambiente de Ocorrência:** Aplicativo Ivalid Entrega — Fluxo de Cadastro de Entregador (`Passo 1 de 6: Seus dados`).
* **Passos para Reprodução:**
  1. Abrir o aplicativo Ivalid Entrega e clicar em **Cadastrar como entregador**.
  2. No Passo 1 de 6, preencher nome e tocar no campo **Data de nascimento** (`Inserir data`).
  3. Utilizar o teclado numérico para digitar os 8 dígitos de uma data válida: `18082005`.
  4. Tocar fora do campo ou tentar avançar para a próxima etapa.
* **Resultado Esperado:** O campo de formulário deve aplicar máscara dinâmica automática (`dd/mm/aaaa`), inserindo as barras automaticamente conforme a digitação (`18/08/2005`), ou alternativamente fornecer um seletor visual de calendário (*DatePicker*), evitando rejeições por formato.
* **Resultado Obtido:** O campo exibe os números brutos sem formatação (`18082005`) e imediatamente emite uma mensagem de erro em vermelho abaixo do campo: *"Formato inválido"*, bloqueando o avanço e forçando o candidato a adivinhar como inserir barras no teclado numérico mobile.
* **Impacto no Sistema:** Aumento da taxa de atrito e abandono de novos entregadores parceiros durante a fase de cadastro no aplicativo.
* **Evidência do Defeito:**
  * `evidencias/DEF03_entrega_data_nascimento_sem_mascara.png`
* **Severidade:** **Média** (Atrito impeditivo no funil de aquisição de entregadores).
* **Prioridade:** **Média** (Aplicação do pacote `mask_text_input_formatter` no Flutter).
* **Status:** **Aberto**

---

## 4. Quadro Resumo da 5ª Bateria

* **Total de Casos de Teste Executados:** 8 cenários formais mapeados
* **Casos Aprovados:** 4 (50,0%)
* **Casos Reprovados:** 4 (50,0%)
* **Casos Bloqueados:** 0 (0,0%)
* **Total de Defeitos Registrados (Bloco 4):** 3 defeitos formais (DF85, DF86 e DF87)
* **Distribuição de Severidade:** 3 defeitos de severidade Média (0 Alta, 0 Baixa)
* **Recomendações Técnicas:**
  1. Corrigir a lógica de cálculo de economia financeira na Calculadora de Impacto (`SeuImpactoController.dart`);
  2. Aumentar a espessura e contraste do switch de disponibilidade no app Entrega para conformidade com a WCAG 2.1;
  3. Implementar formatação com máscara dinâmica `TextInputFormatter` no campo de data de nascimento.
