# Relatório de Testes de Software — 4ª Bateria (v4.0)
**Sistema Avaliado:** StudyTrack — Sistema de Gestão e Acompanhamento de Estudos  
**Ambiente de Teste:** Produção Web (`https://studytrack-pds.vercel.app`)  
**Data da Execução:** 09 de novembro de 2026  
**Responsável Técnico / Autor:** Gustavo de Almeida Sousa  
**Orientadora:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  

---

## 1. Caracterização do Sistema e Metodologia

O **StudyTrack** é uma plataforma acadêmica voltada à organização de cronogramas de estudo, controle de matérias, gestão de tarefas com prazos e acompanhamento de sessões via cronômetro de repetição espaçada.

### Objetivos da 4ª Bateria:
1. **Exercitar Cenários de Ponta a Ponta:** Avaliar a integração dinâmica entre tarefas, cronômetro decrescente e conclusão de atividades.
2. **Avaliar Usabilidade e Ergonomia:** Testar a experiência de uso e a adaptação do layout em computadores portáteis (notebooks) com resoluções de tela padrão (1366x768 e 1080p).
3. **Validar Retestes Críticos da 3ª Bateria:** Comprovar a estabilidade do fluxo de login e ativação de contas (DF08) e dos mecanismos visuais de exibição de senha (DEF01).

---

## 2. Bloco 3: Especificação e Execução dos Testes

| ID Caso | Requisito | Procedimento de Teste | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT01** | RF-004<br>RF-005 | 1. Criar tarefa estimada em 2 horas.<br>2. Iniciar cronômetro vinculado à tarefa.<br>3. Estudar por 3 minutos.<br>4. Clicar em salvar sessão.<br>5. Verificar status da tarefa. | Registrar 3 minutos no histórico, abater do esforço restante e manter a tarefa ativa para novas sessões. | O sistema exibiu *"Sessão salva e revisões agendadas (Tarefa marcada como concluída!)"* e finalizou a tarefa com 2,5% do tempo. | **Reprovado** | **ST4-DEF01** |
| **CT02** | RNF-004 | 1. Acessar `/tasks` em tela de notebook.<br>2. Observar barra de rolagem horizontal.<br>3. Rolar para a direita para ver botões.<br>4. Observar comportamento dos títulos. | Interface responsiva ajustada à largura da tela sem rolagem horizontal forçada (`overflow-x`). | O container excede a tela em 256px, criando rolagem horizontal e escondendo o cabeçalho sob a barra lateral fixa. | **Reprovado** | **ST4-DEF02** |
| **CT03** | RF-001<br>RNF-001 | 1. Acessar `/login`.<br>2. Informar credenciais da conta de teste da ERS (`usuarioteste@gmail.com`).<br>3. Testar código mestre `123456`. | Login imediato com JWT e alcance ao painel; código de contingência ativa contas. | Autenticação realizada com sucesso (status 200), painel carregado e ativação validada. | **Aprovado** | *Reteste Aprovado (DF08)* |
| **CT04** | RF-001 | 1. Acessar `/register` e `/reset-password`.<br>2. Digitar dados nos campos de senha.<br>3. Clicar nos ícones de olho (`Eye`/`EyeOff`). | Alternância imediata entre senha mascarada e texto legível em todos os formulários. | Botões alternadores funcionam perfeitamente em todas as telas de autenticação. | **Aprovado** | *Reteste Aprovado (DEF01)* |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (ST4-DEF01)
* **Título:** Conclusão compulsória e indevida de tarefa de longa duração (2 horas) ao registrar sessão de estudo parcial (3 minutos).
* **Passos para Reprodução:**
  1. Acessar a tela de Tarefas (`/tasks`).
  2. Cadastrar uma tarefa denominada "Tarefa teste" com esforço previsto de **2 horas**.
  3. Clicar no botão do cronômetro para iniciar o estudo vinculado à tarefa.
  4. Executar o cronômetro por apenas **3 minutos** e clicar em parar/salvar sessão.
  5. Observar o alerta visual e o status da tarefa na agenda.
* **Resultado Esperado:** O sistema deve salvar os 3 minutos no histórico, abater esse tempo do progresso restante e manter a tarefa ativa na lista de pendências, ou exibir uma confirmação perguntando se o aluno deseja concluir a tarefa antecipadamente.
* **Resultado Obtido:** O sistema exibe o alerta: *"Sessão salva e revisões agendadas (Tarefa marcada como concluída!)"*, marcando a tarefa compulsoriamente como finalizada e retirando-a da agenda com apenas 2,5% do esforço executado.
* **Impacto:** Distorce o planejamento de estudos, zera o esforço pendente de forma falsa e impede que o estudante continue cronometrando sessões futuras para a mesma atividade.
* **Evidência:** `evidencias/DEF01_tarefa_2h_concluida_com_3min.png`
* **Severidade:** Média | **Prioridade:** Média | **Status:** Aberto.

---

### 🔴 Defeito 02 (ST4-DEF02)
* **Título:** Quebra de responsividade com rolagem horizontal excessiva em telas de notebook ocultando elementos sob a barra lateral fixa.
* **Passos para Reprodução:**
  1. Acessar o sistema (`https://studytrack-pds.vercel.app`) em um computador portátil / notebook (resolução 1366x768 ou 1080p).
  2. Acessar a página de Tarefas (`/tasks`) ou Painel (`/home`).
  3. Notar a presença de uma barra de rolagem horizontal forçada no rodapé da viewport.
  4. Rolar a barra para o lado direito para visualizar e acionar o botão `+ Nova Tarefa`.
  5. Observar que o cabeçalho e títulos do lado esquerdo deslizam para baixo da barra lateral fixa, ficando ocultos (`"enda de Tarefas"`, `"tenha o controle..."`).
* **Resultado Esperado:** A interface deve se enquadrar perfeitamente na largura da viewport visível sem produzir transbordamento horizontal (`overflow-x: hidden`).
* **Resultado Obtido:** O container principal do layout possui largura excessiva (`w-full` + `md:ml-64`), gerando um overflow de ~256px que força o usuário a um constante e desconfortável movimento de rolagem horizontal ("efeito gangorra").
* **Impacto:** Degradação severa da usabilidade, ergonomia visual e produtividade do aluno em notebooks e telas portáteis.
* **Evidência:** `evidencias/DEF02_layout_overflow_horizontal_notebook.png`
* **Severidade:** Média | **Prioridade:** Alta | **Status:** Aberto.

---

## 4. Quadro Resumo da 4ª Bateria

* **Total de Casos de Teste Executados:** 4
* **Casos Aprovados:** 2 (50%)
* **Casos Reprovados:** 2 (50%)
* **Casos Bloqueados:** 0 (0%)
* **Total de Defeitos Registrados:** 2 (ST4-DEF01 e ST4-DEF02)
