# Relatório de Testes de Software — 4ª Bateria (v4.0)
**Sistema Avaliado:** Ovyu — Centralização e Gestão Pessoal de Informações de Saúde  
**Versão Avaliada:** 4.0 (Aplicativo Android Nativo — Jetpack Compose / Room SQLite)  
**Data da Execução:** 09 de novembro de 2026  
**Autor do Sistema Avaliado:** Gabriel Ribeiro Miranda Fagundes  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Orientadora:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  

---

## 1. Caracterização do Sistema e Metodologia

O **Ovyu** é uma aplicação móvel em Android voltada ao paciente, concebida para centralizar prontuários médicos pessoais, agendamentos de consultas, resultados de exames laboratoriais, medicamentos em uso e registros diários de sintomas, com persistência local em SQLite (Room).

### Objetivos da 4ª Bateria:
1. **Auditoria de Prontuário e Histórico Médico:** Avaliar a consistência cronológica e semântica da tela de Histórico Unificado do paciente frente a registros passados e futuros.
2. **Avaliação Semântica e Segurança Clínica de Sintomas:** Testar a integridade da taxonomia de sintomas e a existência de alertas preventivos frente a quadros álgicos graves (dor severa 10/10 com sintomas respiratórios).
3. **Consistência e Sanitização de Entrada em Exames:** Verificar limites temporais e regras de tamanho mínimo em agendamentos de exames.
4. **Confirmação de Retestes Anteriores:** Assegurar a permanência das correções de consultas retroativas.

---

## 2. Bloco 3: Especificação e Execução dos Testes

| ID | Requisito | Cenário / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-014<br>RNF-004 | 1. Acessar tela de Histórico.<br>2. Ler subtítulo (*"do mais recente ao mais antigo"*).<br>3. Avaliar ordenação dos itens. | Listar exclusivamente eventos passados em ordem decrescente, mantendo exames futuros em aba própria. | O topo do Histórico é ocupado por exames futuros de 2031 e 2026, desordenando o prontuário clínico. | **Reprovado** | **DEF-01** |
| **CT-02** | RF-012<br>RNF-003 | 1. Registrar sintoma "dor no ombro".<br>2. Associar a "Desconforto respiratório".<br>3. Atribuir dor máxima 10/10. | Disponibilizar categoria ortopédica/muscular e emitir aviso de emergência médica (SAMU 192) para dor 10/10 com falta de ar. | Sistema aceita categorização incongruente e não emite alerta de emergência médica frente a quadro crítico 10/10. | **Reprovado** | **DEF-02** |
| **CT-03** | RF-008<br>RNF-004 | 1. Agendar exame para o ano 2031.<br>2. Cadastrar exame com nome de apenas uma letra ("q"). | Impor limite temporal razoável (máx 1 ano) e minLength no nome do exame (mín 2 a 3 caracteres). | Sistema permitiu agendamento para daqui a 5 anos (2031) e aceitou nome de exame com apenas 1 caractere ("q"). | **Reprovado** | **DEF-03** |
| **CT-04** | RF-006<br>UC-04 | 1. Acessar Consultas > Nova consulta.<br>2. Tentar selecionar data retroativa no passado. | Bloquear seleção de datas passadas para consultas agendadas. | Sistema bloqueia com sucesso datas retroativas para novos agendamentos de consulta. | **Aprovado** | *Reteste Concluído com Sucesso* |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (DEF-01)
* **Título:** Histórico de saúde desordenado exibindo agendamentos futuros de 2031 no topo de registros clínicos passados.
* **Passos para Reprodução:**
  1. Abrir o aplicativo Ovyu e tocar no ícone de **Histórico** na barra inferior de navegação.
  2. Observar a descrição no cabeçalho: *"Tudo o que você registrou, do mais recente ao mais antigo"*.
  3. Notar os itens listados na aba "Tudo".
* **Resultado Esperado:** O prontuário histórico deve listar eventos clínicos já ocorridos em ordem cronológica decrescente. Compromissos e exames futuros devem pertencer exclusivamente à aba de agendamentos pendentes.
* **Resultado Obtido:** O aplicativo posiciona no topo do Histórico um exame agendado para **26/11/2031** (daqui a 5 anos!) e outro para **12/11/2026**, exibindo-os antes dos sintomas reais registrados na data de hoje (`09/11/2026`).
* **Impacto:** Subverte a lógica médica de prontuário, desorienta o paciente e confunde a linha do tempo do histórico de saúde.
* **Evidência:** `evidencias/DEF01_historico_agendamentos_futuros_2031_desordenados.png`
* **Severidade:** Média | **Prioridade:** Alta | **Status:** Aberto.

---

### 🔴 Defeito 02 (DEF-02)
* **Título:** Incoerência taxonômica no registro de sintomas e ausência de alerta de emergência médica para dor máxima 10/10 com desconforto respiratório.
* **Passos para Reprodução:**
  1. Tocar em **Sintomas > Registrar** na tela inicial.
  2. Informar uma queixa musculoesquelética no título ("dor no ombro").
  3. Selecionar na categoria/sintoma associado a opção "Desconforto respiratório".
  4. Atribuir a intensidade de dor máxima na escala analógica visual (**10/10**).
  5. Salvar o registro e conferir o card gerado.
* **Resultado Esperado:** O aplicativo deve oferecer taxonomia clínica adequada para dores musculoesqueléticas/ortopédicas e, ao identificar um relato de dor extrema (10/10) combinada a desconforto respiratório (potencial emergência cardiorrespiratória), emitir alerta visual orientando a busca imediata de atendimento de emergência (SAMU 192).
* **Resultado Obtido:** O sistema permite a associação incoerente ("dor no ombro" com "Desconforto respiratório") e registra dor severa 10/10 de forma fria e passiva, sem qualquer recomendação ou aviso de risco de vida ao usuário.
* **Impacto:** Risco clínico ao paciente por negligência de protocolos de triagem básica de urgência em aplicativos de saúde (*m-Health*).
* **Evidência:** `evidencias/DEF02_sintoma_incoerente_dor_ombro_desconforto_respiratorio_dor10.png`
* **Severidade:** Média | **Prioridade:** Média | **Status:** Aberto.

---

### 🔴 Defeito 03 (DEF-03)
* **Título:** Ausência de validação de limite temporal e tamanho mínimo permitindo agendamento para 2031 e exame com nome de apenas uma letra ("q").
* **Passos para Reprodução:**
  1. Abrir a seção **Exames** e tocar em **+ Novo exame**.
  2. No campo Nome, preencher com "hemograma 34" e definir a data de agendamento para **26/11/2031** (5 anos no futuro). Salvar.
  3. Abrir novo formulário, definir situação como Realizado e no nome preencher apenas com a letra **"q"**. Salvar.
  4. Observar a listagem de exames.
* **Resultado Esperado:** O sistema deve aplicar regras de validação de sanidade: rejeitar agendamentos com antecedência astronômica desarrazoada (impondo teto de até 1 ano) e exigir tamanho mínimo de nome (`minLength` de pelo menos 2 a 3 caracteres).
* **Resultado Obtido:** O aplicativo salvou sem restrições um agendamento para 2031 e aceitou o nome de exame "q", poluindo a base de dados do paciente com registros sem sentido.
* **Impacto:** Degradação da qualidade dos dados e ausência de sanitização básica de formulários no mobile.
* **Evidência:** `evidencias/DEF03_exame_data_astronomica_2031_nome_uma_letra.png`
* **Severidade:** Média | **Prioridade:** Média | **Status:** Aberto.

---

## 4. Quadro Resumo da 4ª Bateria

* **Total de Casos de Teste Executados:** 4
* **Casos Aprovados:** 1 (25%) — Reteste de consultas retroativas aprovado.
* **Casos Reprovados:** 3 (75%) — DEF-01 (Histórico desordenado), DEF-02 (Incoerência clínica e falta de alerta 10/10) e DEF-03 (Exame em 2031 e nome "q").
* **Casos Bloqueados:** 0 (0%)
