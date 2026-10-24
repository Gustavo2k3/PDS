# Bateria de Testes de Software - PDS

**Projeto:** StudyTrack - Sistema de Gestão de Acompanhamento de Estudos  
**Versão:** 1.0  
**Data de Execução:** 21/10/2026  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Documento de Requisitos de Referência:** [Requisição_StudyTrack.md](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/StudyTrack/Requisi%C3%A7%C3%A3o_StudyTrack.md)  

---

## 1. APRESENTAÇÃO E OBJETIVO

Este documento formaliza a execução da **1ª Bateria de Testes de Software do StudyTrack**, atendendo rigorosamente às orientações contidas nas [Instruções de Execução (instrução.md)](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/instru%C3%A7%C3%A3o.md).

A bateria está estruturada em dois blocos fundamentais:
- **Bloco 3: Especificação e Execução de Testes:** Casos de teste estruturados cobrindo fluxos críticos de autenticação, gestão acadêmica e temporização/revisão espaçada, com aferição de status (*Aprovado*, *Reprovado* ou *Bloqueado*).
- **Bloco 4: Registro e Classificação de Defeitos:** Registro detalhado dos defeitos identificados durante a execução, incluindo passos de reprodução, esperado vs. obtido, criticidade e evidências.

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES

### 2.1 Resumo Geral da Execução

| ID do Teste | Requisito / Regra | Título do Cenário | Status Final |
| :--- | :--- | :--- | :---: |
| **CT-01** | RF-001, RF-002, RN-001 | Autenticação de Usuário e Criação de Disciplina com Cores Customizadas | **Aprovado** |
| **CT-02** | RF-003, RF-004, RF-008 | Planejamento, Totalização de Carga Horária e Conclusão de Tarefas | **Aprovado** |
| **CT-03** | RF-005, RF-006, RN-004 | Temporizador de Estudo e Validação de Descarte de Sessão Espúria (< 1 min) | **Reprovado** |

---

### 2.2 Detalhamento dos Casos de Teste

#### Caso de Teste 01: Autenticação de Usuário e Criação de Disciplina com Cores Customizadas
* **Identificador:** CT-01
* **Requisitos Associados:** [RF-001](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/StudyTrack/Requisi%C3%A7%C3%A3o_StudyTrack.md#L59) (Autenticação Segura), [RF-002](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/StudyTrack/Requisi%C3%A7%C3%A3o_StudyTrack.md#L62) (Gestão de Matérias) e [RN-001](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/StudyTrack/Requisi%C3%A7%C3%A3o_StudyTrack.md#L102) (Acesso Multi-tenant e Isolamento).
* **Objetivo:** Verificar se o sistema permite autenticação por e-mail/senha, gera token JWT e autoriza a criação de matérias com atribuição de paleta de cores.
* **Pré-condições:** 
  1. Aplicação Frontend e Backend em execução.
  2. Usuário cadastrado no banco de dados.
* **Dados de Entrada:**
  * E-mail: `estudante@studytrack.com`
  * Senha: `SenhaForte123!`
  * Nome da Matéria: `Engenharia de Software II`
  * Descrição: `Disciplina de Testes e Qualidade`
  * Cor: `#4F46E5` (Índigo)
* **Passos para Execução:**
  1. Acessar a tela de login (`/login`).
  2. Preencher os campos de e-mail e senha com as credenciais válidas e clicar em "Entrar".
  3. Validar se o token JWT foi armazenado na sessão e se houve redirecionamento para o Dashboard (`/`).
  4. Clicar no menu lateral "Disciplinas" (`/subjects`).
  5. Clicar no botão "Nova Matéria".
  6. Preencher os campos Nome, Descrição e selecionar a cor personalizada `#4F46E5`.
  7. Clicar no botão "Salvar".
* **Resultado Esperado:** 
  * O login deve ocorrer com sucesso e o usuário deve ter sua sessão estabelecida com isolamento.
  * A nova disciplina deve ser salva com vínculo exclusivo ao ID do usuário (`user_id`).
  * A tela de Disciplinas deve exibir o novo card renderizado com a identificação visual e a cor selecionada.
* **Resultado Obtido:** 
  * Login executado com sucesso e redirecionado para a home.
  * Disciplina "Engenharia de Software II" persistida na base de dados SQLite/PostgreSQL e exibida imediatamente na grade com o badge na cor `#4F46E5`.
* **Evidência de Execução:** `evidencias/CT01_sucesso_disciplina_cor.png` (Captura de tela demonstrando o card da disciplina cadastrada com a cor e tags na tela de matérias).
* **Status:** **Aprovado**

---

#### Caso de Teste 02: Planejamento, Totalização de Carga Horária e Conclusão de Tarefas
* **Identificador:** CT-02
* **Requisitos Associados:** [RF-003](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/StudyTrack/Requisi%C3%A7%C3%A3o_StudyTrack.md#L64) (Controle de Tarefas e Carga), [RF-004](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/StudyTrack/Requisi%C3%A7%C3%A3o_StudyTrack.md#L67) (Conclusão de Tarefas) e [RF-008](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/StudyTrack/Requisi%C3%A7%C3%A3o_StudyTrack.md#L78) (Painel Analítico).
* **Objetivo:** Verificar se a inclusão de tarefas calcula e acumula o esforço estimado em horas e se a conclusão da tarefa remove o esforço pendente e reflete no progresso geral.
* **Pré-condições:** 
  1. Usuário logado na plataforma.
  2. Pelo menos uma disciplina cadastrada previamente (ex: "Engenharia de Software II").
* **Dados de Entrada:**
  * Disciplina: `Engenharia de Software II`
  * Título da Tarefa: `Elaboração da 1ª Bateria de Testes`
  * Prazo de Entrega: Data atual + 3 dias
  * Estimativa de Esforço: `4` horas
* **Passos para Execução:**
  1. No menu lateral, navegar até a seção "Tarefas" (`/tasks`).
  2. Clicar em "Nova Tarefa".
  3. Preencher o título, selecionar a matéria vinculada, indicar a data limite e estipular `4` horas.
  4. Clicar em "Salvar Tarefa".
  5. Checar se o indicador superior "Carga Horária Pendente" incrementou em 4 horas.
  6. Localizar a tarefa recém-criada na lista e clicar na caixa de seleção (checkbox) para marcá-la como concluída.
  7. Verificar a dedução da carga horária pendente e acessar o Dashboard (`/`) para verificar o indicador de conclusão.
* **Resultado Esperado:** 
  * A tarefa deve ser registrada associada à matéria correta.
  * O cômputo da carga horária pendente deve somar as 4 horas estimadas.
  * Ao ser marcada como concluída, a tarefa deve ser tachada/estilizada como finalizada e o cômputo de esforço pendente deve subtrair as 4 horas automaticamente.
* **Resultado Obtido:** 
  * A tarefa foi cadastrada com sucesso e exibida na listagem.
  * O indicador de esforço pendente totalizou as 4 horas adicionadas.
  * Ao clicar no checkbox de conclusão, o status foi alterado para concluído via API e as 4 horas foram devidamente deduzidas da carga pendente.
* **Evidência de Execução:** `evidencias/CT02_sucesso_tarefa_concluida.png` (Captura de tela da listagem de tarefas com o indicador de carga horária atualizado e a tarefa riscada/concluída).
* **Status:** **Aprovado**

---

#### Caso de Teste 03: Temporizador de Estudo e Validação de Descarte de Sessão Espúria (< 1 min)
* **Identificador:** CT-03
* **Requisitos Associados:** [RF-005](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/StudyTrack/Requisi%C3%A7%C3%A3o_StudyTrack.md#L69) (Cronômetro de Sessão), [RF-006](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/StudyTrack/Requisi%C3%A7%C3%A3o_StudyTrack.md#L72) (Automação de Repetição Espaçada) e [RN-004](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/StudyTrack/Requisi%C3%A7%C3%A3o_StudyTrack.md#L110) (Filtro de Dados Úteis no Estudo).
* **Objetivo:** Validar se o cronômetro descarta registros espúrios com duração menor que 1 minuto e impede o agendamento indevido de repetições espaçadas.
* **Pré-condições:** 
  1. Usuário logado.
  2. Disciplina disponível para seleção.
* **Dados de Entrada:**
  * Disciplina: `Algoritmos`
  * Tempo de cronometragem: `10 segundos` (`00:00:10`)
  * Anotações: `Variaveis`
* **Passos para Execução:**
  1. Navegar até o menu "Sessões / Timer" (`/sessions`).
  2. Selecionar a disciplina "Algoritmos".
  3. Digitar a anotação "Variaveis" no campo Notas.
  4. Clicar no botão "Play" para iniciar o cronômetro digital.
  5. Deixar o temporizador correr até atingir 10 segundos (`00:00:10`).
  6. Clicar no botão "Pausar/Finalizar" (Stop) para encerrar o ciclo de estudo.
  7. Observar o campo "Duração (minutos)" preenchido no formulário e clicar em "Salvar Sessão".
* **Resultado Esperado:** 
  * Em conformidade com a Regra de Negócio **RN-004**, "qualquer sessão registrada com duração final inferior a 1 minuto via cronômetro deve ser tratada como espúria e descartada do sistema".
  * O sistema deve alertar o usuário que tempos inferiores a 1 minuto não são contabilizados ou descartar a gravação sem gerar revisões espaçadas no banco.
* **Resultado Obtido:** 
  * Ao clicar em parar após 10 segundos (`00:00:10`), o frontend realizou o cálculo `Math.max(1, Math.ceil(seconds / 60))`, preenchendo automaticamente o campo "Duração (minutos)" com **1** minuto.
  * O botão "Salvar Sessão" permitiu o envio para o backend, registrando 1 minuto de estudo no histórico e agendando automaticamente 3 revisões (para 1, 7 e 30 dias) no banco de dados.
  * Houve violação direta da RN-004.
* **Evidência de Execução:** [DEF01_sessao_espuria_timer.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/StudyTrack/evidencias/DEF01_sessao_espuria_timer.png) (Vinculada formalmente ao defeito DEF-01 no Bloco 4).
  ![Evidência CT-03 / DEF-01](evidencias/DEF01_sessao_espuria_timer.png)
* **Status:** **Reprovado**

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Conforme preconizado na Fase 2 da instrução, para o caso de teste reprovado na Fase 1 (**CT-03**), é aberto formalmente o seguinte registro de defeito:

### Defeito Detectado: DEF-01

* **Título:** Gravação indevida de sessão de estudo espúria (< 1 minuto) e agendamento inadequado de revisões espaçadas
* **Caso de Teste Relacionado:** CT-03
* **Passos para Reprodução:**
  1. Efetuar login no StudyTrack e acessar a rota `/sessions`.
  2. Selecionar a disciplina `"Algoritmos"` na caixa de seleção.
  3. Preencher o campo Notas com `"Variaveis"`.
  4. Iniciar o cronômetro clicando no botão "Play" e aguardar exatamente 10 segundos (`00:00:10`).
  5. Clicar no botão "Parar" (Stop).
  6. Observar que o campo "Duração (minutos)" foi preenchido automaticamente com o valor `1` e o botão "Salvar Sessão" fica disponível para gravação de sessão espúria.
* **Resultado Esperado:** 
  * O sistema deve cumprir a regra **RN-004**: sessões com menos de 60 segundos devem ser descartadas ou bloqueadas com uma mensagem informativa como *"Sessões com menos de 1 minuto são desconsideradas para fins de histórico e revisão."*
* **Resultado Obtido:** 
  * O sistema arredonda qualquer tempo > 0 para pelo menos 1 minuto (`Math.max(1, ...)`), envia a requisição HTTP POST para `/api/study/log` e salva o registro na tabela `study_sessions`, além de inserir 3 registros na tabela `revisões`.
* **Evidência do Defeito:** 
  * Arquivo: [DEF01_sessao_espuria_timer.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/StudyTrack/evidencias/DEF01_sessao_espuria_timer.png)
  * *Descrição da evidência:* Captura de tela da interface `/sessions` comprovando o cronômetro pausado em **10 segundos** (`00:00:10`) e o formulário lateral "Registrar Sessão" preenchendo automaticamente **Duração (minutos) = 1** para a matéria "Algoritmos" (Notas: "Variaveis"), permitindo o acionamento de "Salvar Sessão" e violando o descarte mandatário de estudos espúrios (< 1 minuto).
  * ![Evidência do Defeito DEF-01](evidencias/DEF01_sessao_espuria_timer.png)
* **Severidade:** **Média** (Não causa quebra ou indisponibilidade da aplicação, porém afeta a integridade dos dados estatísticos e sobrecarrega a lista de revisões).
* **Prioridade:** **Média** (A correção requer apenas validação de tempo mínimo no frontend em `Sessions.jsx` e validação defensiva `duration_minutes >= 1` no backend `studyController.js`).
* **Status:** **Aberto**

---

## 4. CONCLUSÃO DA BATERIA DO STUDYTRACK

* **Total de Casos de Teste Executados:** 3
* **Casos Aprovados:** 2 (66,7%)
* **Casos Reprovados:** 1 (33,3%)
* **Casos Bloqueados:** 0 (0%)
* **Total de Defeitos Registrados:** 1 (DEF-01)
* **Parecer Técnico:** A aplicação StudyTrack apresenta excelente conformidade arquitetural e usabilidade nos fluxos principais de autenticação e gestão de atividades acadêmicas. O defeito reportado (DEF-01) é de rápida resolução e demonstra a eficácia do processo de teste orientado a requisitos e regras de negócio.
