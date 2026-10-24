==============================================================================
ESPECIFICAÇÃO DE REQUISITOS DE SOFTWARE (ERS)
Projeto: StudyTrack - Sistema de Gestão Pessoal de Estudos
Versão: 1.0 | Data: 09/10/2026
Autores: Gustavo de Almeida Sousa
==============================================================================

## 1. INTRODUÇÃO

### 1.1 Finalidade e Objetivo do Documento
Este documento de Especificação de Requisitos de Software (ERS) tem por finalidade detalhar de maneira clara e inequívoca todos os requisitos funcionais, não funcionais e regras de negócio do sistema **StudyTrack**. O documento serve como contrato de escopo técnico, alicerce arquitetural e base principal para que as atividades de Teste de Software sejam elaboradas e executadas.

### 1.2 Escopo do Sistema (O que o sistema faz e o que NÃO faz)
* **O que o sistema faz:** Permite cadastro de estudantes, gerenciamento de disciplinas (matérias), planejamento de tarefas acadêmicas com estimativas de horas, execução de cronômetros de estudo, registro manual de horas, visualização de gráficos de desempenho (dashboard), emissão de comprovantes de horas em PDF, e geração automática de uma trilha de repetição espaçada (revisões automáticas).
* **O que NÃO faz:** O sistema não é uma rede social, não integra automaticamente dados com plataformas de universidades (ex: Moodle/Blackboard), não hospeda arquivos didáticos pesados (como PDFs de livros) e não envia mensagens externas ou via WhatsApp.

### 1.3 Definições, Acrônimos e Abreviaturas
* **SPA:** Single Page Application.
* **JWT:** JSON Web Token (Padrão de token para autenticação segura).
* **MVP:** Minimum Viable Product (Produto Mínimo Viável).
* **BCrypt:** Algoritmo de criptografia de senhas.

### 1.4 Visão Geral do Documento
O documento está organizado apresentando a visão de negócio (Descrição Geral), seguida da especificação técnica detalhada (Requisitos Funcionais e Não Funcionais), restrições de negócio (Regras de Negócio) e uma seção para controle de revisões e interfaces.

---

## 2. DESCRIÇÃO GERAL

### 2.1 Perspectiva do Produto
O StudyTrack é uma aplicação web cliente-servidor, que adota arquitetura desacoplada (Frontend React.js consumindo uma API RESTful em Node.js), projetada para rodar em nuvem, garantindo disponibilidade sem instalação local.

### 2.2 Funções do Produto (Resumo de Alto Nível)
1. Gestão de identidade e segurança do usuário.
2. Controle de atividades, prazos e priorização de carga horária.
3. Quantificação de tempo de estudo via cronômetro digital e registro histórico.
4. Aplicação automática de método científico (repetição espaçada em 1, 7 e 30 dias).
5. Visualização e extração analítica do desempenho (Dashboard e PDF).

### 2.3 Perfil dos Usuários
Estudantes de ensino superior, vestibulandos ou concurseiros que precisam de uma ferramenta rigorosa e mensurável para gerenciar prazos acadêmicos intensos e elevar a capacidade de memorização.

### 2.4 Restrições Gerais
* O software requer acesso contínuo à internet para sincronização dos dados com a API na nuvem.
* Deve ser acessível unicamente por navegadores web modernos (Chrome, Firefox, Safari, Edge).

### 2.5 Suposições e Dependências
Supõe-se que o banco de dados relacional (PostgreSQL) esteja disponível sem interrupções.

---

## 3. REQUISITOS FUNCIONAIS (RF)

| ID | Nome do Requisito | Descrição Detalhada | Prioridade |
| :--- | :--- | :--- | :--- |
| **RF-001** | Autenticação Segura | O sistema deve permitir login via e-mail/senha validando contra credenciais encriptadas e retornar um token JWT para isolamento de sessão. | Alta |
| **RF-002** | Gestão de Matérias | O usuário deve ser capaz de criar disciplinas definindo nome e cor, além de editar e arquivar disciplinas antigas. | Alta |
| **RF-003** | Controle de Tarefas e Carga | O sistema deve permitir a criação de tarefas vinculadas a uma matéria, com prazos e soma total da carga horária pendente em horas. | Alta |
| **RF-004** | Conclusão de Tarefas | O sistema deve permitir marcar atividades como concluídas, removendo-as do cômputo de esforço. | Média |
| **RF-005** | Cronômetro de Sessão | O sistema deve disponibilizar um temporizador interativo, com registro automático dos minutos estudados diretamente na tabela de estudos. | Alta |
| **RF-006** | Automação de Repetição Espaçada | Ao finalizar uma sessão, o sistema deve registrar automaticamente revisões para 1 dia, 7 dias e 30 dias no futuro. | Alta |
| **RF-007** | Listagem de Revisões Diárias | O sistema deve apresentar apenas as revisões cuja data seja menor ou igual à data atual, permitindo marcá-las como "Feito". | Alta |
| **RF-008** | Painel Analítico (Dashboard) | O sistema deve agregar o tempo total, progresso percentual da meta semanal e gerar um gráfico proporcional em formato pizza. | Média |
| **RF-009** | Exportação de PDF | O sistema deve gerar um comprovante acadêmico formatado em PDF contendo o extrato de horas dedicadas por matéria. | Baixa |

---

## 4. REQUISITOS NÃO FUNCIONAIS (RNF)

| ID | Categoria | Descrição do Requisito / Critério Aceite |
| :--- | :--- | :--- |
| **RNF-001** | Segurança | Todas as senhas cadastradas devem ser irreversivelmente criptografadas usando o algoritmo BCrypt com salt de no mínimo 10 rounds. |
| **RNF-002** | Segurança | A aplicação não deve possuir vulnerabilidades de acesso indevido (Rotas protegidas com validação de assinatura Bearer Token). |
| **RNF-003** | Desempenho | O tempo de resposta para operações de consulta CRUD na API não deve exceder 2 segundos em conexões estáveis. |
| **RNF-004** | Usabilidade | A interface deve possuir design responsivo (adaptável a telas mobile e web), empregando o framework Tailwind CSS e suportar Modo Escuro. |
| **RNF-005** | Disponibilidade | A aplicação (backend e frontend) deve ser conteinerizada e hospedada em provedores serverless, mantendo infraestrutura de alta disponibilidade. |
| **RNF-006** | Consistência | O banco de dados PostgreSQL deve manter restrições de chaves estrangeiras com ação em cascata (`ON DELETE CASCADE`) para garantir a integridade da base. |

---

## 5. REGRAS DE NEGÓCIO (RN)

| ID | Regra | Detalhamento |
| :--- | :--- | :--- |
| **RN-001** | Acesso Multi-tenant e Isolamento | Filtro de restrição SQL OBRIGATÓRIO por ID do usuário extraído do Token JWT em todas as requisições, impedindo que um usuário acesse registros de terceiros. |
| **RN-002** | Prevenção de Contas Duplicadas | A coluna E-mail na tabela de Usuários deve ser estritamente `UNIQUE`. |
| **RN-003** | Arquivamento Histórico (Soft Delete) | Matérias não devem ser excluídas de forma física se possuírem registros em sessões. O sistema aplicará um bloqueio visual de inativação (`is_archived = 1`). |
| **RN-004** | Filtro de Dados Úteis no Estudo | Qualquer sessão registrada com duração final inferior a 1 minuto via cronômetro deve ser tratada como espúria e descartada do sistema. |

---

## 6. CASOS DE USO E INTERFACES

### 6.1 Casos de Uso (Resumo Funcional)
* **UC01 - Estudar com Foco:** Usuário seleciona matéria -> Dá Play no Cronômetro -> Pausa/Conclui -> Sistema grava Sessão -> Sistema agenda revisões.
* **UC02 - Organizar Demanda:** Usuário cadastra tarefa -> Insere horas estimadas -> Sistema atualiza peso pendente no quadro de tarefas.

### 6.2 Requisitos de Interface com o Usuário (Telas)
As telas da SPA em React consistem em:
1. **Painel / Dashboard:** Tela central analítica, barra de progresso de meta semanal animada.
2. **Matérias:** Grade de cartões de identificação visual por cores.
3. **Tarefas:** Visão em lista (*to-do list*) com indicador consolidado de horas.
4. **Sessões e Revisões:** Player principal de cronometragem.

### 6.3 Interfaces de Hardware e Software (APIs)
* **Comunicação Frontend-Backend:** Utilização de requisições assíncronas JSON RESTful (pacote `axios` com Injeção de Interceptadores JWT).
* **Bibliotecas Externas Relevantes:**
  * `recharts`: Renderização de gráficos vetoriais complexos no navegador.
  * `jspdf` / `jspdf-autotable`: Exportação do DOM virtual para PDF nativo.

---

## 7. APROVAÇÃO E CONTROLE DE REVISÕES

| Versão | Data | Autor | Descrição das Alterações |
| :--- | :--- | :--- | :--- |
| 1.0 | 09/10/2026 | Gustavo de Almeida Sousa | Versão inicial do documento contendo a ERS consolidada e documentação dos requisitos para a disciplina de Teste de Software. |
