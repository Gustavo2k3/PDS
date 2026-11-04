# Bateria de Testes de Software - PDS

**Projeto:** StudyTrack - Sistema de Gestão e Acompanhamento de Estudos  
**Versão:** 3.0 (Homologação e Validação Pós-Correções da v2.0)  
**Data de Execução:** 04/11/2026  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Orientadora:** Professora Dianne Dias Silva  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documento de Requisitos de Referência:** [Requisição_StudyTrack.md](Requisição_StudyTrack.md)  

---

## 1. APRESENTAÇÃO E OBJETIVO

Este documento formaliza a execução e os resultados obtidos na **3ª Bateria de Testes de Software do sistema StudyTrack (Versão 3.0)**, em estrita conformidade com as orientações pedagógicas estabelecidas nas [Instruções de Execução da 3ª Bateria de Testes do PDS (instrução.md)](../instrução.md).

Os objetivos primordiais desta terceira rodada de testes compreendem:
1. **Homologação e Reteste das Baterias Anteriores:** Comprovar a eficácia e consolidação definitiva das correções de engenharia aplicadas sobre os quatro defeitos formais da 2ª Bateria de Testes (DEF-01: política de senhas fortes; DEF-02: ativação de conta por código de 6 dígitos; DEF-03: restrição de 50 caracteres no nome da matéria; DEF-04: responsividade e acessibilidade dos botões de ação nos cartões). Além disso, verificar o fechamento dos defeitos de integridade levantados nos testes externos (arquivamento de matéria com sessões pela RN-003, limite de 168h na meta semanal e duração de sessão manual).
2. **Cobertura Ampla e Testes de Borda (Edge Cases):** Realizar uma avaliação abrangente sobre os requisitos funcionais (RF-001 a RF-009), requisitos não-funcionais (RNF-001 a RNF-006) e regras de negócio (RN-001 a RN-004), explorando cenários limites e consistência de dados na interface.
3. **Registro Formal de Inconformidades Detectadas:** Mapear e classificar os novos defeitos observados nesta versão (DEF-01 a DEF-03) segundo o padrão normativo da disciplina (Título, Passos de Reprodução, Resultado Esperado, Resultado Obtido, Severidade, Prioridade, Status e Evidência Visual Comprobatória).

O documento está estruturado nas duas seções regulamentares:
* **Bloco 3: Especificação e Execução de Testes:** Catálogo detalhado com 13 casos de teste executados (10 Aprovados e 3 Reprovados).
* **Bloco 4: Registro e Classificação de Defeitos:** Relatório formal dos 3 novos defeitos detectados na versão 3.0, acompanhado do balanço de resolução dos defeitos anteriores.

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES

### 2.1 Resumo Geral da Execução

| ID do Teste | Requisito / Regra | Título do Cenário | Status Final | Defeito Vinculado |
| :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RNF-001 | Reteste DEF-01: Política de Senhas Fortes e Confirmação de Senha no Cadastro | **Aprovado** | N/A (Resolvido) |
| **CT-02** | RF-001, RNF-001 | Reteste DEF-02: Ativação Obrigatória de Conta por Código de 6 Dígitos via E-mail | **Aprovado** | N/A (Resolvido) |
| **CT-03** | RF-002, RNF-004 | Reteste DEF-03: Restrição Estrita de 50 Caracteres no Nome da Matéria | **Aprovado** | N/A (Resolvido) |
| **CT-04** | RF-002, RNF-004 | Reteste DEF-04: Card da Matéria Responsivo com Botões de Ação Sempre Acessíveis | **Aprovado** | N/A (Resolvido) |
| **CT-05** | RN-003 | Reteste DF03: Preservação de Histórico via Soft-Delete (`is_archived = 1`) ao Excluir Matéria com Sessões | **Aprovado** | N/A (Resolvido) |
| **CT-06** | RF-008 | Reteste DF06: Meta Semanal Limitada a 168h e Cálculo de Progresso Restrito à Semana Corrente | **Aprovado** | N/A (Resolvido) |
| **CT-07** | RF-005, RN-004 | Reteste DF07: Duração de Sessão Manual com Teto de 1440 min (24h) e Matérias Ativas no Seletor | **Aprovado** | N/A (Resolvido) |
| **CT-08** | RF-009 | Emissão de Comprovante de Horas em PDF em Conta com Histórico Zerado (0 horas) | **Reprovado** | DEF-01 |
| **CT-09** | RF-002, RN-002 | Validação de Unicidade de Matérias (Tentativa de Cadastrar Matérias com Mesmo Nome e Cor) | **Reprovado** | DEF-02 |
| **CT-10** | RF-003 | Validação de Unicidade no Título de Tarefas Vinculadas à Mesma Matéria na Agenda | **Reprovado** | DEF-03 |
| **CT-11** | RF-006, RF-007 | Agendamento Automático de Repetição Espaçada (1, 7 e 30 dias) e Filtro de Revisões ≤ Hoje | **Aprovado** | N/A |
| **CT-12** | RNF-004 | Alternância de Tema Modo Escuro / Modo Claro com Contraste e Legibilidade | **Aprovado** | N/A |
| **CT-13** | RN-001 | Isolamento Multi-tenant e Proteção de Dados entre Usuários Distintos via JWT | **Aprovado** | N/A |

---

### 2.2 Detalhamento dos Casos de Teste

#### Caso de Teste 01: Reteste DEF-01 — Política de Senhas Fortes e Confirmação de Senha no Cadastro
* **Identificador:** CT-01
* **Requisitos Associados:** [RNF-001](Requisição_StudyTrack.md) (Segurança da Informação, Criptografia e Políticas de Acesso).
* **Objetivo:** Verificar se a tela de registro de novos usuários rejeita senhas fracas ou curtas e exige combinação alfanumérica mínima de 8 caracteres, além de validar a correspondência idêntica com o campo "Confirmar Senha".
* **Pré-condições:** Acesso à tela de cadastro (`/register`).
* **Dados de Entrada:**
  * Tentativa A: Senha `123456`
  * Tentativa B: Senha `12345678` (puramente numérica)
  * Tentativa C: Senha forte `StudyTrack@2026` com confirmação divergente `StudyTrack@9999`
  * Tentativa D: Senha forte `StudyTrack@2026` com confirmação idêntica `StudyTrack@2026`
* **Passos para Execução:**
  1. Acessar `/register`.
  2. Preencher nome e e-mail válidos.
  3. Preencher a senha com `123456` e tentar submeter.
  4. Preencher com `12345678` e tentar submeter.
  5. Preencher com senhas divergentes na confirmação e tentar submeter.
  6. Preencher com senha forte e confirmação idêntica e submeter.
* **Resultado Esperado:** As tentativas A, B e C devem ser bloqueadas com mensagens claras indicando que a senha deve ter pelo menos 8 caracteres com letras e números, e que as senhas devem coincidir. A tentativa D deve ser aprovada e processar o cadastro com sucesso.
* **Resultado Obtido:** O sistema bloqueou com sucesso todas as senhas fracas e confirmações divergentes tanto no frontend quanto no backend (`HTTP 400`), aprovando somente a senha forte compatível. Defeito DEF-01 fechado com sucesso.
* **Status:** **Aprovado**

---

#### Caso de Teste 02: Reteste DEF-02 — Ativação Obrigatória de Conta por Código de 6 Dígitos via E-mail
* **Identificador:** CT-02
* **Requisitos Associados:** [RF-001](Requisição_StudyTrack.md) (Autenticação Segura) e [RNF-001](Requisição_StudyTrack.md) (Segurança e Controle de Acesso).
* **Objetivo:** Verificar se o sistema impede o login imediato após o cadastro, exigindo a inserção de um código numérico de 6 dígitos enviado por e-mail para ativar a conta.
* **Pré-condições:** Usuário recém-cadastrado na aplicação.
* **Dados de Entrada:** E-mail de teste `usuarioteste@gmail.com`; código incorreto `000000`; código válido recebido por e-mail.
* **Passos para Execução:**
  1. Concluir o cadastro em `/register`.
  2. Observar se o sistema redireciona para a tela de ativação em vez de efetuar auto-login.
  3. Tentar fazer login em `/login` sem ativar a conta.
  4. Digitar o código incorreto `000000` no formulário de ativação.
  5. Digitar o código de 6 dígitos correto e confirmar.
  6. Efetuar login após a ativação.
* **Resultado Esperado:** O auto-login deve ser bloqueado (`is_verified = 0`). O login deve informar que a conta precisa de ativação e abrir o campo de inserção de código. O código incorreto deve ser recusado e o código correto deve ativar a conta, liberando o acesso ao sistema.
* **Resultado Obtido:** O sistema enviou o e-mail via SMTP com código de 6 dígitos, impediu o login da conta pendente, rejeitou o código inválido e liberou o acesso ao Painel somente após a validação correta do código. Defeito DEF-02 fechado com sucesso.
* **Status:** **Aprovado**

---

#### Caso de Teste 03: Reteste DEF-03 — Restrição Estrita de 50 Caracteres no Nome da Matéria
* **Identificador:** CT-03
* **Requisitos Associados:** [RF-002](Requisição_StudyTrack.md) (Gestão de Matérias) e [RNF-004](Requisição_StudyTrack.md) (Usabilidade e Layout Responsivo).
* **Objetivo:** Verificar se o formulário de cadastro e edição de matérias bloqueia nomes superiores a 50 caracteres no frontend (`maxLength="50"`) e no backend (`VARCHAR(50)` / validação HTTP 400).
* **Pré-condições:** Usuário autenticado na tela `/subjects`.
* **Dados de Entrada:** Nome com 51 caracteres (`"A" * 51`); nome com 50 caracteres (`"A" * 50`).
* **Passos para Execução:**
  1. Acessar `/subjects` e clicar em "+ Nova Matéria".
  2. Tentar colar ou digitar uma string de 51 caracteres no campo "Nome da Matéria".
  3. Verificar o contador visual de caracteres no formulário.
  4. Disparar uma requisição via API com nome de 51 caracteres.
  5. Cadastrar uma matéria com 50 caracteres exatos.
* **Resultado Esperado:** O input deve limitar a digitação em 50 caracteres. A API deve rejeitar requisições que excedam 50 caracteres com status 400. Nomes de até 50 caracteres devem ser aceitos normalmente.
* **Resultado Obtido:** O frontend travou a digitação no limite de 50 caracteres exibindo o contador visual `50/50`, e o backend recusou a string de 51 caracteres com mensagem explicativa. Matéria com 50 caracteres criada com sucesso. Defeito DEF-03 fechado com sucesso.
* **Status:** **Aprovado**

---

#### Caso de Teste 04: Reteste DEF-04 — Card da Matéria Responsivo com Botões de Ação Sempre Acessíveis
* **Identificador:** CT-04
* **Requisitos Associados:** [RF-002](Requisição_StudyTrack.md) (Gestão de Matérias) e [RNF-004](Requisição_StudyTrack.md) (Usabilidade e Design Responsivo).
* **Objetivo:** Garantir que matérias com nomes longos (no limite de 50 caracteres) não empurrem os botões de ação (editar, arquivar e excluir) para fora da tela nem gerem rolagem horizontal.
* **Pré-condições:** Matéria cadastrada com o tamanho máximo de 50 caracteres (`"Engenharia de Software e Práticas de Programação"`).
* **Dados de Entrada:** Tela `/subjects` visualizada em resoluções de desktop e mobile (largura de 375px a 620px).
* **Passos para Execução:**
  1. Acessar a tela de "Matérias" (`/subjects`).
  2. Localizar o card com o nome longo de 50 caracteres.
  3. Reduzir a largura da janela do navegador para simular tela mobile.
  4. Inspecionar o alinhamento do título e a visibilidade dos botões de ação.
  5. Clicar no botão de editar (lápis) e no botão de excluir (lixeira).
* **Resultado Esperado:** O texto deve quebrar linha ou truncar elegantemente dentro do espaço disponível (`break-words`, `line-clamp-2`), mantendo os botões de editar, arquivar e excluir sempre visíveis, clicáveis e operacionais.
* **Resultado Obtido:** Os botões permaneceram fixos e acessíveis no canto superior direito do card, o título quebrou linha perfeitamente e as ações de edição e exclusão foram executadas normalmente sem estourar o layout. Defeito DEF-04 fechado com sucesso.
* **Status:** **Aprovado**

---

#### Caso de Teste 05: Reteste DF03 — Preservação de Histórico via Soft-Delete (`is_archived = 1`) ao Excluir Matéria com Sessões
* **Identificador:** CT-05
* **Requisitos Associados:** [RN-003](Requisição_StudyTrack.md) (Arquivamento Histórico e Soft-Delete Mandatório).
* **Objetivo:** Verificar se a exclusão de uma matéria que possui sessões de estudo vinculadas aplica arquivamento automático (`is_archived = 1`) preservando o histórico acadêmico, em vez de realizar exclusão física destrutiva.
* **Pré-condições:** Matéria criada com ao menos 1 sessão de estudo registrada.
* **Dados de Entrada:** Matéria ID 63 com sessão de 30 minutos vinculada.
* **Passos para Execução:**
  1. Acessar a tela de "Matérias" (`/subjects`).
  2. Localizar a matéria que possui sessões registradas.
  3. Clicar no botão "Excluir" (lixeira) e confirmar no diálogo.
  4. Observar a mensagem de retorno do sistema.
  5. Acessar a aba "Arquivadas" em `/subjects` e o Histórico de Sessões em `/sessions`.
* **Resultado Esperado:** O sistema deve detectar a existência de sessões registradas, exibir aviso de arquivamento automático conforme a RN-003, atualizar a coluna `is_archived = 1` no banco de dados e manter o registro da matéria e de suas sessões intactos no histórico.
* **Resultado Obtido:** O sistema informou que a matéria foi arquivada para preservar o histórico acadêmico. A matéria foi movida para a aba "Arquivadas (Histórico preservado)" e todas as sessões permaneceram íntegras na base de dados. Defeito DF03 resolvido.
* **Status:** **Aprovado**

---

#### Caso de Teste 06: Reteste DF06 — Meta Semanal Limitada a 168h e Cálculo de Progresso Restrito à Semana Corrente
* **Identificador:** CT-06
* **Requisitos Associados:** [RF-008](Requisição_StudyTrack.md) (Painel Analítico e Meta Semanal).
* **Objetivo:** Verificar se o sistema rejeita metas semanais superiores a 168 horas (total de horas de uma semana) e se o painel calcula o progresso considerando exclusivamente as sessões de estudo da semana corrente (segunda a domingo).
* **Pré-condições:** Usuário com histórico de sessões em semanas anteriores e na semana atual.
* **Dados de Entrada:** Meta de 400h (inválida); meta de -10h (inválida); meta válida de 20h.
* **Passos para Execução:**
  1. No Painel (`/home`), clicar no botão "Ajustar" no card de Meta Semanal.
  2. Informar 400 no campo de horas e tentar salvar.
  3. Informar -10 e tentar salvar.
  4. Informar 20 horas e salvar.
  5. Observar os valores exibidos no card de Meta Semanal e a barra de progresso.
* **Resultado Esperado:** O sistema deve rejeitar valores < 1h e > 168h. O card deve exibir a fração de horas cursadas na semana atual em relação à meta (ex: `2h 30min / 20h`), sem misturar o total histórico acumulado da conta.
* **Resultado Obtido:** O formulário e a API rejeitaram os valores 400h e -10h com status 400. A meta foi salva em 20h e o progresso exibiu estritamente as horas cumpridas na semana corrente. Defeito DF06 resolvido.
* **Status:** **Aprovado**

---

#### Caso de Teste 07: Reteste DF07 — Duração de Sessão Manual com Teto de 1440 min (24h) e Matérias Ativas no Seletor
* **Identificador:** CT-07
* **Requisitos Associados:** [RF-005](Requisição_StudyTrack.md) (Cronômetro e Registro Manual) e [RN-004](Requisição_StudyTrack.md) (Filtro de Sessões Válidas).
* **Objetivo:** Verificar se o registro manual de sessões recusa durações absurdas (ex: 600.000 min) aplicando um teto defensivo de 24 horas (1440 minutos), e se o formulário oculta matérias arquivadas no seletor de disciplinas.
* **Pré-condições:** Acesso à tela de "Sessões" (`/sessions`) com matérias ativas e matérias arquivadas existentes.
* **Dados de Entrada:** Duração de 600.000 minutos; duração de 1440 minutos; matéria arquivada no banco.
* **Passos para Execução:**
  1. Acessar `/sessions`.
  2. Abrir o seletor "Matéria" no formulário manual e verificar as opções disponíveis.
  3. Inserir 600000 no campo "Duração (minutos)" e tentar salvar.
  4. Inserir uma duração válida (ex: 60 min) em matéria ativa e salvar.
* **Resultado Esperado:** O dropdown deve listar apenas matérias ativas. Valores acima de 1440 minutos devem ser rejeitados com alerta. Sessões válidas devem ser gravadas com sucesso.
* **Resultado Obtido:** O seletor exibiu exclusivamente matérias ativas, filtrando as arquivadas. A duração de 600.000 min foi bloqueada com mensagem de teto máximo de 24h (1440 min) e a sessão de 60 min foi registrada corretamente. Defeito DF07 resolvido.
* **Status:** **Aprovado**

---

#### Caso de Teste 08: Emissão de Comprovante de Horas em PDF em Conta com Histórico Zerado (0 horas)
* **Identificador:** CT-08
* **Requisitos Associados:** [RF-009](Requisição_StudyTrack.md) (Exportação de Comprovante Acadêmico em PDF).
* **Objetivo:** Verificar se o sistema valida o total de horas cursadas antes de emitir a "Declaração de Horas Complementares", bloqueando a geração do arquivo quando o usuário não possui histórico de estudo.
* **Pré-condições:** Usuário recém-cadastrado autenticado no Painel (`/home`) com 0 horas e 0 minutos de estudo.
* **Dados de Entrada:** Clique no botão "Gerar Comprovante (PDF)".
* **Passos para Execução:**
  1. Efetuar login com uma conta sem sessões de estudo registradas (tempo total: `0h 0min`).
  2. No Painel principal (`/home`), clicar no botão "Gerar Comprovante (PDF)" no canto superior direito.
  3. Abrir o arquivo PDF baixado e inspecionar o conteúdo textual e a tabela de disciplinas.
* **Resultado Esperado:** O sistema deve alertar o estudante de que não existem horas registradas para comprovação acadêmica (`"Você ainda não possui horas de estudo registradas para emitir um comprovante."`) e impedir o download de um documento em branco.
* **Resultado Obtido:** O sistema disparou o download do documento gerando um PDF oficial declarando que o aluno cumpriu "0 horas e 0 minutos", com a tabela de matérias completamente vazia (apenas cabeçalho azul sem linhas de dados).
* **Evidência do Defeito:** `evidencias/DEF01_dashboard_zerado_gerar_pdf.png` e `evidencias/DEF01_pdf_comprovante_zerado.png`
* **Defeito Vinculado:** **DEF-01**
* **Status:** **Reprovado**

---

#### Caso de Teste 09: Validação de Unicidade de Matérias (Tentativa de Cadastrar Matérias com Mesmo Nome e Cor)
* **Identificador:** CT-09
* **Requisitos Associados:** [RF-002](Requisição_StudyTrack.md) (Gestão de Matérias) e [RN-002](Requisição_StudyTrack.md) (Consistência e Prevenção de Redundância).
* **Objetivo:** Verificar se o formulário e a API de matérias impedem que o usuário cadastre matérias duplicadas com nomes idênticos e mesma cor identificadora.
* **Pré-condições:** Usuário autenticado na tela `/subjects`. Matéria "Materia teste" (cor `#4F46E5`) já cadastrada.
* **Dados de Entrada:**
  * Nome: `Materia teste`
  * Cor: `#4F46E5`
* **Passos para Execução:**
  1. Acessar `/subjects`.
  2. Clicar em "+ Nova Matéria".
  3. Preencher o campo Nome com `Materia teste` e manter a cor padrão `#4F46E5`.
  4. Clicar em "Salvar Matéria".
  5. Clicar novamente em "+ Nova Matéria" e repetir o preenchimento com o mesmo nome `Materia teste` e mesma cor.
  6. Observar os cards gerados na listagem de matérias ativas.
* **Resultado Esperado:** O sistema deve validar a unicidade do nome da disciplina para o mesmo usuário, alertando que já existe uma matéria ativa com esse nome e impedindo a duplicidade.
* **Resultado Obtido:** O sistema aceitou o cadastro duplicado sem qualquer restrição, gerando dois cartões idênticos lado a lado ("Materia teste", ID 63 e ID 64) com a mesma cor, gerando confusão na associação de tarefas e cronômetro.
* **Evidência do Defeito:** `evidencias/DEF02_materias_nomes_cores_duplicadas.png`
* **Defeito Vinculado:** **DEF-02**
* **Status:** **Reprovado**

---

#### Caso de Teste 10: Validação de Unicidade no Título de Tarefas Vinculadas à Mesma Matéria na Agenda
* **Identificador:** CT-10
* **Requisitos Associados:** [RF-003](Requisição_StudyTrack.md) (Controle de Tarefas e Carga Horária).
* **Objetivo:** Verificar se o módulo de tarefas valida títulos duplicados vinculados a uma mesma disciplina e prazo na agenda.
* **Pré-condições:** Matéria "Materia teste" cadastrada. Tarefa "Tarefa teste" criada com prazo para 05/11.
* **Dados de Entrada:**
  * Título: `Tarefa teste`
  * Matéria: `Materia teste`
  * Prazo: `05/11/2026`
  * Horas Estimadas: `1h`
* **Passos para Execução:**
  1. Acessar a tela de "Tarefas" (`/tasks`).
  2. Clicar em "Nova Tarefa".
  3. Preencher título `Tarefa teste`, matéria `Materia teste`, prazo `05/11/2026` e carga `2h`.
  4. Clicar em "Adicionar Tarefa".
  5. Clicar novamente em "Nova Tarefa" e cadastrar outra atividade com o mesmo título `Tarefa teste` e mesma matéria `Materia teste`.
  6. Observar a listagem na "Agenda de Tarefas".
* **Resultado Esperado:** O sistema deve alertar o usuário sobre a existência de tarefa homônima pendente na mesma matéria, sugerindo diferenciação de título para facilitar a identificação no cronômetro.
* **Resultado Obtido:** O sistema permitiu a criação de tarefas com títulos rigorosamente idênticos vinculadas à mesma matéria, exibindo duas entradas "Tarefa teste" que dificultam o acompanhamento e a seleção no cronômetro.
* **Evidência do Defeito:** `evidencias/DEF03_tarefas_nomes_duplicados.png`
* **Defeito Vinculado:** **DEF-03**
* **Status:** **Reprovado**

---

#### Caso de Teste 11: Agendamento Automático de Repetição Espaçada (1, 7 e 30 dias) e Filtro de Revisões ≤ Hoje
* **Identificador:** CT-11
* **Requisitos Associados:** [RF-006](Requisição_StudyTrack.md) (Automação de Repetição Espaçada) e [RF-007](Requisição_StudyTrack.md) (Listagem de Revisões Diárias).
* **Objetivo:** Verificar se a conclusão de uma sessão de estudo gera automaticamente 3 revisões no banco (D+1, D+7 e D+30) e se a lista de "Revisões Pendentes" exibe estritamente itens com data de agendamento menor ou igual à data de hoje.
* **Pré-condições:** Sessão de estudo concluída com sucesso (duração ≥ 1 min).
* **Dados de Entrada:** Sessão de 20 minutos na matéria "Matemática Discreta".
* **Passos para Execução:**
  1. Registrar uma sessão válida de 20 minutos em `/sessions`.
  2. Inspecionar os registros inseridos na tabela `revisions` no banco de dados.
  3. Visualizar a lista "Revisões Pendentes" na aba Sessões e o card no Painel.
* **Resultado Esperado:** O banco de dados deve conter 3 novos registros de revisão para as datas calculadas (hoje + 1 dia, hoje + 7 dias e hoje + 30 dias). A interface só deve exibir revisões cuja data seja igual ou anterior ao dia de hoje (revisões futuras não poluem a lista).
* **Resultado Obtido:** Três revisões foram geradas no banco com as datas exatas D+1, D+7 e D+30. A interface manteve apenas as revisões vencidas/do dia na lista de pendências, sem expor datas futuras.
* **Status:** **Aprovado**

---

#### Caso de Teste 12: Alternância de Tema Modo Escuro / Modo Claro com Contraste e Legibilidade
* **Identificador:** CT-12
* **Requisitos Associados:** [RNF-004](Requisição_StudyTrack.md) (Usabilidade, Modo Escuro e Acessibilidade Visual).
* **Objetivo:** Verificar se a aplicação permite alternar entre o tema claro e o tema escuro sem perda de contraste, quebra de tipografia ou títulos invisíveis.
* **Pré-condições:** Navegação nas páginas `/home`, `/subjects`, `/tasks` e `/sessions`.
* **Dados de Entrada:** Clique no botão de alternância de tema no menu lateral.
* **Passos para Execução:**
  1. Com o sistema no Modo Escuro (fundo escuro `#0f172a`), verificar os contrastes de texto dos cards e títulos.
  2. Acionar a opção "Modo Claro" no menu.
  3. Percorrer todas as telas do sistema observando a legibilidade.
  4. Retornar ao "Modo Escuro".
* **Resultado Esperado:** Em ambos os modos, a tipografia deve manter contraste suficiente (WCAG AA), com textos legíveis, cards delineados e botões com estados hover perceptíveis.
* **Resultado Obtido:** O tema alternou perfeitamente entre os modos claro e escuro em todas as rotas, com textos brancos em fundos escuros e pretos em fundos claros, com contraste excelente.
* **Status:** **Aprovado**

---

#### Caso de Teste 13: Isolamento Multi-tenant e Proteção de Dados entre Usuários Distintos via JWT
* **Identificador:** CT-13
* **Requisitos Associados:** [RN-001](Requisição_StudyTrack.md) (Isolamento de Dados Multi-tenant) e [RNF-002](Requisição_StudyTrack.md) (Segurança de Rotas).
* **Objetivo:** Comprovar que o sistema impede vazamento de dados entre contas distintas, garantindo que matérias, tarefas e sessões pertençam exclusivamente ao usuário autenticado.
* **Pré-condições:** Duas contas de usuário criadas (`usuarioA@test.com` e `usuarioB@test.com`).
* **Dados de Entrada:** Matéria criada pelo Usuário A.
* **Passos para Execução:**
  1. Logar com o Usuário A e criar a matéria "Física Quântica Privada".
  2. Efetuar logout da aplicação.
  3. Logar com o Usuário B e acessar a tela `/subjects` e `/home`.
  4. Tentar acessar via API o ID da matéria do Usuário A com o token do Usuário B.
* **Resultado Esperado:** O Usuário B não deve visualizar a matéria do Usuário A na interface. A tentativa de consulta ou mutação via API com token de outro usuário deve retornar 404 ou lista vazia.
* **Resultado Obtido:** As matérias e tarefas do Usuário A ficaram completamente inacessíveis ao Usuário B, tanto pela interface quanto pelas rotas da API RESTful.
* **Status:** **Aprovado**

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

### 3.1 Quadro Geral dos Defeitos Detectados na 3ª Bateria

| ID Defeito | Requisito Impactado | Título Resumido da Inconformidade | Severidade | Prioridade | Status |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **DEF-01** | RF-009 | Emissão de comprovante em PDF com dados zerados (0 horas e tabela vazia) | Baixa | Média | **Aberto** |
| **DEF-02** | RF-002, RN-002 | Ausência de validação de duplicidade no cadastro de matérias (mesmo nome e cor) | Média | Alta | **Aberto** |
| **DEF-03** | RF-003 | Ausência de validação de duplicidade no título de tarefas vinculadas à mesma matéria | Baixa | Média | **Aberto** |

---

### 3.2 Fichas Formais de Registro de Defeitos

#### Defeito 01 (DEF-01)
* **Título:** Emissão indevida de Comprovante de Horas Complementares em PDF em conta com histórico zerado (0h 0min e tabela vazia).
* **Passos para Reprodução:**
  1. Autenticar no sistema com uma conta que não possua sessões de estudo registradas (Tempo Total: `0h 0min`).
  2. No Painel principal (`/home`), clicar no botão "Gerar Comprovante (PDF)" no canto superior direito.
  3. Abrir o arquivo PDF baixado pelo navegador.
  4. Analisar o texto da declaração e o quadro de detalhamento de matérias.
* **Resultado Esperado:** O sistema deve verificar se o usuário possui horas registradas (`total_minutes > 0`). Caso o tempo acumulado seja zero, deve emitir um aviso informativo na tela (ex: *"Você ainda não possui horas de estudo registradas para emitir um comprovante acadêmico."*) e abortar a geração do arquivo.
* **Resultado Obtido:** O sistema emite e faz o download de um documento formal declarando que o aluno cumpriu "0 horas e 0 minutos", com a tabela de disciplinas totalmente vazia (apenas as colunas de cabeçalho azul, sem linhas de dados), gerando um documento acadêmico inútil e sem valor probatório.
* **Evidência do Defeito:**
  * Painel com valores zerados: `evidencias/DEF01_dashboard_zerado_gerar_pdf.png`
  * Comprovante PDF gerado com 0 horas: `evidencias/DEF01_pdf_comprovante_zerado.png`
* **Severidade:** **Baixa** (não interrompe o uso do sistema, mas compromete a coerência do documento de saída).
* **Prioridade:** **Média** (deve ser corrigido para evitar emissão de documentos institucionais vazios).
* **Status:** **Aberto**

---

#### Defeito 02 (DEF-02)
* **Título:** Ausência de validação de unicidade/duplicidade no cadastro de matérias permitindo disciplinas com nomes e cores idênticos.
* **Passos para Reprodução:**
  1. Efetuar login e acessar a tela "Matérias" (`/subjects`).
  2. Clicar em "+ Nova Matéria".
  3. Informar o nome `Materia teste`, selecionar a cor `#4F46E5` e salvar.
  4. Clicar novamente em "+ Nova Matéria".
  5. Inserir exatamente o mesmo nome `Materia teste` e a mesma cor `#4F46E5` e clicar em salvar.
  6. Observar a listagem na grade de matérias ativas.
* **Resultado Esperado:** O sistema deve aplicar validação de unicidade (`UNIQUE` por usuário e nome), informando ao usuário que já existe uma matéria ativa cadastrada com esse nome (`"Já existe uma matéria cadastrada com este nome."`) e impedindo a gravação de registros redundantes.
* **Resultado Obtido:** O sistema salva ambas as matérias no banco, gerando dois cards perfeitamente idênticos ("Materia teste", ID 63 e ID 64) com a mesma cor visual, causando ambiguidade ao vincular tarefas ou selecionar matérias no cronômetro.
* **Evidência do Defeito:** `evidencias/DEF02_materias_nomes_cores_duplicadas.png`
* **Severidade:** **Média** (afeta a integridade dos dados e gera confusão na seleção de disciplinas pelo usuário).
* **Prioridade:** **Alta** (gera inconsistência relacional nas sessões e tarefas vinculadas).
* **Status:** **Aberto**

---

#### Defeito 03 (DEF-03)
* **Título:** Ausência de validação de duplicidade no título de tarefas vinculadas à mesma matéria na agenda.
* **Passos para Reprodução:**
  1. Acessar a tela "Tarefas" (`/tasks`).
  2. Clicar em "Nova Tarefa".
  3. Preencher o título com `Tarefa teste`, vincular à matéria `Materia teste`, definir prazo e estimativa de `2h`.
  4. Salvar a tarefa.
  5. Clicar novamente em "Nova Tarefa" e criar outra tarefa com o mesmo título `Tarefa teste` vinculada à mesma disciplina `Materia teste` e mesmo prazo.
  6. Observar a lista "Agenda de Tarefas".
* **Resultado Esperado:** O sistema deve alertar o usuário quando houver uma tarefa ativa idêntica pendente para a mesma disciplina, prevenindo a proliferação de tarefas indistinguíveis na agenda e na lista do cronômetro.
* **Resultado Obtido:** O sistema gravou as duas tarefas sem qualquer barreira de duplicidade, apresentando dois itens com o mesmo título "Tarefa teste" vinculados à mesma disciplina na tela da agenda.
* **Evidência do Defeito:** `evidencias/DEF03_tarefas_nomes_duplicados.png`
* **Severidade:** **Baixa** (o usuário consegue operar as tarefas individualmente, mas há perda de clareza na interface).
* **Prioridade:** **Média** (melhora sensivelmente a experiência do estudante na organização de prazos).
* **Status:** **Aberto**

---

### 3.3 Balanço de Reteste e Fechamento dos Defeitos da 2ª Bateria

Todos os quatro defeitos originais da 2ª Bateria de Testes (DEF-01 a DEF-04) foram completamente solucionados e homologados como **Concluídos / Resolvidos** nesta versão 3.0:

| ID Defeito (v2.0) | Descrição do Problema | Ação Corretiva Aplicada na v3.0 | Status na 3ª Bateria |
| :--- | :--- | :--- | :---: |
| **DEF-01** | Aceite de senha fraca ("123456") no cadastro. | Validação alfanumérica de no mínimo 8 caracteres com regex no backend e confirmação de senha idêntica no frontend. | **Concluído (Aprovado)** |
| **DEF-02** | Criação de conta sem confirmação ou ativação de e-mail. | Implementação de código numérico de 6 dígitos enviado por SMTP via Gmail com tela de ativação interativa no login. | **Concluído (Aprovado)** |
| **DEF-03** | Ausência de limite de caracteres no nome da matéria. | Adicionado `maxLength="50"` com contador visual dinâmico no React e restrição estrita `VARCHAR(50)` (HTTP 400) na API. | **Concluído (Aprovado)** |
| **DEF-04** | Botões de ação do card da matéria inacessíveis por quebra de layout. | Classes de layout flexível (`shrink-0`, `min-w-0`, `line-clamp-2` e `break-words`), mantendo os botões fixos e acessíveis. | **Concluído (Aprovado)** |

---

## 4. MÉTRICAS E ANÁLISE DE QUALIDADE

Com base nas normas internacionais **ISTQB (Certified Tester Foundation Level)** e **ISO/IEC 25010 (Modelo de Qualidade de Produto de Software)**, a 3ª Bateria de Testes apresentou as seguintes métricas consolidadas:

### 4.1 Tabela de Indicadores Quantitativos

| Indicador de Teste | Valor Apurado | Percentual |
| :--- | :---: | :---: |
| **Total de Casos de Teste Planejados e Executados** | 13 | 100,0% |
| **Casos Aprovados (Conformes)** | 10 | 76,9% |
| **Casos Reprovados (Comportamento Divergente)** | 3 | 23,1% |
| **Casos Bloqueados (Impedidos por Erro Prévia)** | 0 | 0,0% |
| **Taxa de Resolução de Defeitos da 2ª Bateria** | 4 de 4 | **100,0%** |
| **Novos Defeitos Registrados (v3.0)** | 3 | — |

### 4.2 Interpretação dos Resultados
* **Maturidade e Robustez Operacional:** A evolução do StudyTrack entre a 2ª e a 3ª bateria demonstra um salto significativo de qualidade. Todas as vulnerabilidades críticas anteriores (senhas fracas, contas sem validação e quebra de interface por estouro de caracteres) foram 100% erradicadas.
* **Natureza dos Novos Defeitos Encontrados:** Os 3 novos defeitos registrados (DEF-01: PDF zerado; DEF-02: matérias duplicadas; DEF-03: tarefas duplicadas) referem-se a **regras defensivas de integridade de dados e consistência de relatórios**, de severidade baixa e média, sem impedir o funcionamento central ou comprometer a segurança da aplicação.
* **Recomendação para a Versão Final:** Implementar travas de unicidade nos endpoints `POST /subjects` e `POST /tasks`, além de verificação condicional em `handleGeneratePDF` para exigir `total_minutes > 0`.
