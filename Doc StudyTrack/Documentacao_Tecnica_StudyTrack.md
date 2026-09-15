# CENTRO UNIVERSITÁRIO ALFREDO NASSER
## INSTITUTO DE CIÊNCIAS EXATAS
## ENGENHARIA DE SOFTWARE

**Disciplina:** Processo de Desenvolvimento de Software (PDS)  
**Orientadora:** Professora Dianne Dias Silva  
**Acadêmico(s):** Gustavo (Estudo de Caso / StudyTrack)  

---

# DOCUMENTAÇÃO TÉCNICA DO SISTEMA STUDYTRACK
### Gerenciador Pessoal de Estudos: Arquitetura, Requisitos e Regras de Negócio

---

## Sumário
1. [Introdução](#1-introdução)
   1.1 [Objetivos do Documento](#11-objetivos-do-documento)
   1.2 [Escopo do Sistema](#12-escopo-do-sistema)
2. [Desenvolvimento](#2-desenvolvimento)
   2.1 [Solução Proposta](#21-solução-proposta)
   2.2 [Arquitetura do Sistema](#22-arquitetura-do-sistema)
   2.3 [Pilha Tecnológica (Stack)](#23-pilha-tecnológica-stack)
   2.4 [Detalhamento dos Componentes](#24-detalhamento-dos-componentes)
   2.5 [Modelo de Dados (Esquema Relacional)](#25-modelo-de-dados-esquema-relacional)
   2.6 [Ciclos de Vida no Sistema](#26-ciclos-de-vida-no-sistema)
   2.7 [Regras de Negócio (RN)](#27-regras-de-negócio-rn)
   2.8 [Segurança da Informação](#28-segurança-da-informação)
   2.9 [Mecanismo de Revisões Espaçadas e Produtividade](#29-mecanismo-de-revisões-espaçadas-e-produtividade)
   2.10 [Atendimento aos Requisitos Funcionais (RF) e Não Funcionais (RNF)](#210-atendimento-aos-requisitos-funcionais-rf-e-não-funcionais-rnf)
   2.11 [Instruções de Implantação e Execução](#211-instruções-de-implantação-e-execução)
3. [Conclusão](#3-conclusão)

---

## 1. Introdução

O gerenciamento do tempo e a retenção de conteúdo são dois dos maiores desafios enfrentados por estudantes no ensino superior e na preparação para exames de grande porte. A procrastinação, a falta de visibilidade do esforço necessário para cumprir prazos acadêmicos e o esquecimento natural de matérias estudadas passivamente comprometem severamente a curva de aprendizado. O **StudyTrack** surge como uma resposta tecnológica robusta e focada para mitigar esse problema.

O nome do sistema reflete sua proposta central: **Study** (Estudo) e **Track** (Rastrear/Acompanhar). Trata-se de uma metáfora direta à necessidade de medir, auditar e otimizar o tempo de aprendizado diário. Como estabelecido pelas boas práticas de gestão escolar e produtividade pessoal, a medição quantitativa das horas aplicadas a cada disciplina é o primeiro passo para a melhoria qualitativa do desempenho acadêmico.

O StudyTrack consolida-se como uma plataforma web integrada de uso individual (multi-inquilinato lógico por isolamento de registros), onde o usuário centraliza o controle de sua rotina de estudos, gerencia suas disciplinas, planeja tarefas com estimativa de esforço matemático, executa cronômetros focados e automatiza revisões baseadas no conceito científico de repetição espaçada.

### 1.1 Objetivos do Documento

Este documento técnico tem por finalidade descrever a especificação dos requisitos, a arquitetura de software, o modelo de banco de dados e as regras de negócio implementadas na plataforma **StudyTrack**. Seus objetivos específicos incluem:
1. Apresentar de forma detalhada o projeto de arquitetura cliente-servidor implementado para a aplicação.
2. Documentar a pilha tecnológica (stack) de frontend e backend, justificando a escolha das ferramentas.
3. Descrever o modelo de banco de dados relacional que atende às entidades de negócio.
4. Mapear os Requisitos Funcionais (RF) e as Regras de Negócio (RN) que regem o comportamento interno do sistema.
5. Servir como roteiro de auditoria de código e manual técnico para evolução futura do software.

### 1.2 Escopo do Sistema

O escopo do MVP (Minimum Viable Product) do **StudyTrack** abrange as seguintes divisões funcionais:
* **Módulo de Identidade**: Cadastro, login seguro e controle de sessões via tokens autenticados (JWT).
* **Módulo de Disciplinas (Matérias)**: Cadastro, edição, personalização por cores, rotulagem por semestres e arquivamento lógico de matérias.
* **Módulo de Planejamento (Tarefas)**: Agenda de tarefas com prioridades, datas de vencimento, estimativas de esforço e cálculo dinâmico de esforço pendente.
* **Módulo de Foco e Execução**: Cronômetro de estudos em tempo real com cronometragem ativa no cliente e formulário de log manual de sessões passadas.
* **Módulo de Memorização (Revisões)**: Agendamento automático e gestão de revisões espaçadas (ciclos de 1, 7 e 30 dias) geradas por triggers de sessão.
* **Módulo Analítico**: Dashboard de progresso integrado contendo estatísticas acumuladas, progresso semanal em relação a metas configuráveis e gráficos interativos de distribuição de tempo por matéria.
* **Módulo de Exportação**: Emissão de relatórios oficiais de progresso e comprovação de horas de estudo em formato PDF profissional.

---

## 2. Desenvolvimento

### 2.1 Solução Proposta

A solução desenvolvida para o **StudyTrack** consiste em uma aplicação web moderna que adota uma arquitetura integrada cliente-servidor (decoupled clean architecture). O sistema separa a camada de interface do usuário, executada integralmente no navegador do cliente (frontend React Single Page Application), da camada de processamento de dados e regras corporativas (backend Express RESTful API), promovendo um desacoplamento saudável.

Essa separação clara de responsabilidades garante os seguintes benefícios arquiteturais:
1. **Manutenibilidade**: A interface gráfica pode sofrer refatorações estéticas completas sem impactar os contratos de endpoints e as validações de dados do servidor.
2. **Desempenho**: O processamento de renderização da interface é descentralizado para o navegador do cliente, liberando recursos do servidor para focar no tráfego de dados e queries de banco de dados.
3. **Escalabilidade**: Caso o volume de acessos cresça, a API de backend e o banco de dados podem ser migrados e escalados horizontalmente de forma isolada, enquanto o frontend é servido via redes de distribuição de conteúdo (CDNs).

```
+-------------------------------------------------------+
|                    Navegador Cliente                  |
|  +-------------------------------------------------+  |
|  |           Interface SPA React / Vite            |  |
|  +------------------------+------------------------+  |
+---------------------------|---------------------------+
                            |
                     Requisições HTTPS (Axios + JWT)
                            |
+---------------------------v---------------------------+
|                     Servidor Backend                  |
|  +-------------------------------------------------+  |
|  |                 API Node.js / Express           |  |
|  +------------------------+------------------------+  |
|                           |                           |
|                    Query / Transações                 |
|                           |                           |
|  +------------------------v------------------------+  |
|  |          Banco de Dados Relacional PostgreSQL   |  |
|  +-------------------------------------------------+  |
+-------------------------------------------------------+
```

### 2.2 Arquitetura do Sistema

A comunicação da aplicação baseia-se no protocolo de rede seguro **HTTP/HTTPS** utilizando o padrão **REST (Representational State Transfer)**. O frontend interage com o backend por meio de requisições assíncronas assinaladas por rotas semânticas protegidas por tokens de acesso criptografados.

#### Mecanismo de Autenticação Stateless (JWT)
O controle de acesso e proteção de recursos foi estruturado de forma stateless utilizando o padrão **JSON Web Token (JWT)**:
1. **Login**: O cliente envia e-mail e senha. O servidor autentica as credenciais contra a senha cifrada armazenada no banco e emite um token JWT criptografado com uma chave secreta do servidor. O token carrega em seu payload os dados de identidade básicos (`id` e `email`) do usuário.
2. **Requisições Protegidas**: O frontend armazena o token na memória de sessão e o anexa automaticamente no cabeçalho HTTP `Authorization` (`Bearer <token>`) em cada requisição destinada a rotas protegidas da API.
3. **Validação**: O middleware de autenticação no backend intercepta a requisição, valida a assinatura do token, extrai a identidade do usuário e a anexa ao objeto `req.user`, permitindo que os controladores filtrem registros pertencentes estritamente àquele usuário (multi-inquilinato seguro).

### 2.3 Pilha Tecnológica (Stack)

As tabelas a seguir detalham a pilha de software implementada em todas as camadas da aplicação, acompanhadas da finalidade técnica de cada escolha.

#### 2.3.1 Frontend (SPA)

| Tecnologia | Versão Mínima | Finalidade |
| :--- | :--- | :--- |
| **Vite** | 7.x | Ferramenta de build rápida e servidor de desenvolvimento otimizado para React. |
| **React** | 19.x | Biblioteca base para componentização de interface reativa orientada a estados. |
| **React Router Dom** | 7.x | Gerenciamento de rotas do lado do cliente (SPA) para navegação sem recarga de página. |
| **Tailwind CSS** | 4.x | Framework de estilização baseado em classes utilitárias para layouts modernos e responsivos. |
| **Recharts** | 3.x | Biblioteca de renderização de gráficos interativos com base em elementos SVG. |
| **Lucide React** | 0.x | Pacote de ícones vetoriais modernos e responsivos. |
| **Axios** | 1.x | Cliente HTTP baseado em Promises para chamadas à API com suporte a interceptadores. |
| **jsPDF** | 4.x | Biblioteca para geração de documentos PDF no lado do cliente a partir dos dados do Dashboard. |
| **date-fns** | 4.x | Biblioteca auxiliar para manipulação, comparação e formatação de datas. |

#### 2.3.2 Backend (API REST)

| Tecnologia | Versão Mínima | Finalidade |
| :--- | :--- | :--- |
| **Node.js** | 24.x | Ambiente de execução Javascript assíncrono e orientado a eventos no lado do servidor. |
| **Express** | 5.x | Microframework web para roteamento, controle de middlewares e tratamento de requisições HTTP. |
| **pg (node-postgres)**| 8.x | Driver nativo de conexão e execução de queries SQL no PostgreSQL com suporte a pools. |
| **bcryptjs** | 3.x | Criptografia matemática hash de mão única para proteção de senhas corporativas. |
| **jsonwebtoken** | 9.x | Emissão, decodificação e validação de tokens JWT para o fluxo de autenticação. |
| **dotenv** | 17.x | Gerenciamento de variáveis de ambiente sensíveis (segurança de chaves e conexão de banco). |
| **cors** | 2.x | Middleware para habilitar e restringir o compartilhamento de recursos entre origens distintas. |

#### 2.3.3 Infraestrutura e Armazenamento

| Componente | Finalidade |
| :--- | :--- |
| **PostgreSQL** | Banco de dados relacional principal que garante consistência ACID e alta confiabilidade para o ambiente de produção. |
| **SQLite3** | Banco de dados relacional embarcado e local, utilizado como alternativa leve em ambiente de desenvolvimento (com compatibilidade e mapeamento mantidos em código). |
| **Vercel** | Provedor de infraestrutura serverless adotado para hospedagem e entrega contínua do frontend SPA. |
| **Render / Railway** | Plataforma de nuvem (PaaS) utilizada para hospedagem da imagem Node.js do backend e provisionamento do banco PostgreSQL. |

### 2.4 Detalhamento dos Componentes

#### 2.4.1 Frontend (Interface)
A interface foi projetada sob uma filosofia estética premium, fazendo uso extensivo de cores coordenadas (Tailwind slate-900 e slate-800 como fundos estruturais, indigo-600 e violet-600 como cores de destaque e botões interativos).
A SPA organiza-se em rotas protegidas que dependem do estado de autenticação:
* `/login` e `/register`: Formulários limpos com validação em tempo real para entrada e novos usuários.
* `/` (Home/Dashboard): Contém os indicadores numéricos rápidos, o gráfico circular de progresso Recharts e o botão de exportação.
* `/materias`: Grid dinâmico para gerenciamento de matérias do usuário logado.
* `/tarefas`: Quadro de controle com barras de carga de esforço pendente em horas e ações de priorização.
* `/sessoes`: Painel contendo o cronômetro visual em roxo, formulário de log manual, histórico e check-in de revisões espaçadas.

A comunicação HTTP centralizada ocorre através do arquivo `frontend/src/api/api.js`, onde um cliente Axios pré-configurado injeta o token JWT em todas as requisições utilizando interceptadores HTTP.

#### 2.4.2 Backend (Lógica de Negócio)
O backend organiza-se no padrão arquitetural MVC (Model-View-Controller) simplificado:
* `backend/server.js`: Ponto de entrada que inicializa a aplicação Express, configura middlewares de segurança gerais (CORS, JSON Parser) e mapeia as rotas de nível superior.
* `backend/db/db.js`: Inicializador do banco de dados que gerencia a conexão do Pool do PostgreSQL, aplica camadas de abstração SQL compatíveis com SQLite em desenvolvimento e executa os scripts DDL de criação inicial das tabelas.
* `backend/routes/`: Arquivos contendo a definição das rotas do sistema, vinculando caminhos URI a controladores específicos e injetando o middleware de validação de autenticação (`authMiddleware.js`) onde necessário.
* `backend/controllers/`: Controladores responsáveis por extrair parâmetros das requisições, validar dados de entrada, interagir com o banco de dados via SQL e formatar respostas JSON coerentes.

### 2.5 Modelo de Dados (Esquema Relacional)

A modelagem de dados foi desenhada de forma relacional pura com integridade referencial forte (chaves estrangeiras associadas à restrição `ON DELETE CASCADE` para evitar registros órfãos quando uma conta de usuário ou matéria for excluída). O banco de dados PostgreSQL utiliza os tipos ideais para cada atributo, descritos no diagrama lógico a seguir:

#### Diagrama Lógico de Banco de Dados

```
  +------------------+         +------------------+
  |      USERS       |         |     SUBJECTS     |
  +------------------+         +------------------+
  | PK  id           |<--------| user_id       FK |
  |     name         |         | PK  id           |
  |     email UNIQUE |         |     name         |
  |     password     |         |     description  |
  |     reset_token  |         |     color        |
  |     reset_expires|         |     is_archived  |
  +------------------+         |     tags         |
          |                    +------------------+
          |                             |
          |                             |
          |   +-------------------------+
          |   |
          v   v
  +------------------+
  |      TASKS       |
  +------------------+
  | PK  id           |
  |     user_id   FK |
  |     subject_id FK|
  |     title        |
  |     description  |
  |     due_date     |
  |     status       |
  |     estimated_h  |
  |     priority     |
  +------------------+

  +-------------------+       +-------------------+       +-------------------+
  |  STUDY_SESSIONS   |       |       GOALS       |       |     REVISIONS     |
  +-------------------+       +-------------------+       +-------------------+
  | PK  id            |       | PK  id            |       | PK  id            |
  |     user_id    FK |       |     user_id    FK |       |     user_id    FK |
  |     subject_id FK |       |     weekly_min  |       |     subject_id FK |
  |     duration_m    |       |     week_start  |       |     topic         |
  |     date          |       +-------------------+       |     sched_date    |
  |     notes         |                                   |     completed     |
  +-------------------+                                   +-------------------+
```

#### DDL de Criação de Tabelas (PostgreSQL)

```sql
-- Tabela de Usuários
CREATE TABLE IF NOT EXISTS users (
  id SERIAL PRIMARY KEY,
  name TEXT NOT NULL,
  email TEXT UNIQUE NOT NULL,
  password TEXT NOT NULL,
  reset_token TEXT,
  reset_expires BIGINT
);

-- Tabela de Matérias
CREATE TABLE IF NOT EXISTS subjects (
  id SERIAL PRIMARY KEY,
  user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
  name TEXT NOT NULL,
  description TEXT,
  color TEXT DEFAULT '#4F46E5',
  is_archived INTEGER DEFAULT 0,
  tags TEXT
);

-- Tabela de Tarefas
CREATE TABLE IF NOT EXISTS tasks (
  id SERIAL PRIMARY KEY,
  user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
  subject_id INTEGER REFERENCES subjects(id) ON DELETE CASCADE,
  title TEXT NOT NULL,
  description TEXT,
  due_date TEXT,
  status TEXT DEFAULT 'pending',
  estimated_hours REAL,
  priority TEXT DEFAULT 'Medium'
);

-- Tabela de Sessões de Estudo
CREATE TABLE IF NOT EXISTS study_sessions (
  id SERIAL PRIMARY KEY,
  user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
  subject_id INTEGER REFERENCES subjects(id) ON DELETE CASCADE,
  duration_minutes INTEGER NOT NULL,
  date TEXT NOT NULL,
  notes TEXT
);

-- Tabela de Metas
CREATE TABLE IF NOT EXISTS goals (
  id SERIAL PRIMARY KEY,
  user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
  weekly_target_minutes INTEGER NOT NULL,
  week_start_date TEXT NOT NULL
);

-- Tabela de Revisões
CREATE TABLE IF NOT EXISTS revisions (
  id SERIAL PRIMARY KEY,
  user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
  subject_id INTEGER REFERENCES subjects(id) ON DELETE CASCADE,
  topic TEXT NOT NULL,
  scheduled_date TEXT NOT NULL,
  completed BOOLEAN DEFAULT false
);
```

### 2.6 Ciclos de Vida no Sistema

Os ciclos de vida determinam como os estados dos dados se comportam e quais fluxos de trabalho são acionados à medida que o usuário interage com o StudyTrack.

#### 2.6.1 Ciclo de Vida de uma Tarefa (Task)
O ciclo de vida de uma tarefa gerencia o planejamento e a conclusão de entregas acadêmicas:

```mermaid
stateDiagram-v2
    [*] --> Pendente : Usuário cria tarefa (status = 'pending')
    Pendente --> EmEstudo : Clique em "Play" (carrega temporizador)
    EmEstudo --> Pendente : Pausa/Interrupção do temporizador
    EmEstudo --> Concluída : Finalização da sessão ou checkbox marcado
    Pendente --> Concluída : Checkbox marcado (status = 'completed')
    Concluída --> Pendente : Desmarcar checkbox (reabre tarefa)
    Concluída --> [*] : Exclusão física do registro
```

#### 2.6.2 Ciclo de Vida de uma Revisão Espaçada (Revision)
O agendamento e cumprimento das revisões no StudyTrack obedece a um fluxo automatizado que combate a curva do esquecimento do estudante:

```mermaid
flowchart TD
    A[Sessão de Estudos Finalizada] --> B[Sessão Registrada no Banco]
    B --> C[Disparo Automático de Triggers no Backend]
    C --> D[Criar Revisão R1: Data Atual + 1 Dia]
    C --> E[Criar Revisão R2: Data Atual + 7 Dias]
    C --> F[Criar Revisão R3: Data Atual + 30 Dias]
    D & E & F --> G{Prazo Atingido?}
    G -- Sim --> H[Aparece como Pendente na Aba de Sessões]
    G -- Não --> I[Aguardando no Banco de Dados]
    H --> J[Usuário Realiza Estudo Rápido e Clica em Feito]
    J --> K[Atualiza completed = true]
    K --> L[Removido da Listagem de Pendências]
```

### 2.7 Regras de Negócio (RN)

As Regras de Negócio traduzem restrições de comportamento fundamentais do StudyTrack que devem ser garantidas de forma independente da interface gráfica.

| ID | Regra de Negócio | Situação | Mecanismo no Sistema |
| :--- | :--- | :--- | :--- |
| **RN1** | **Criptografia Inviolável de Senha** | **Atendido** | Toda senha deve passar por processamento de hash `bcryptjs` no servidor antes de ser gravada no banco de dados. Nunca deve ser armazenada em texto puro. |
| **RN2** | **Identidade Única do Estudante** | **Atendido** | Não são permitidos registros repetidos com o mesmo endereço de e-mail na base de dados (`users.email UNIQUE`). |
| **RN3** | **Multi-inquilinato e Isolamento de Registros** | **Atendido** | Toda query SQL (`SELECT`, `INSERT`, `UPDATE`, `DELETE`) para matérias, tarefas, metas, revisões e sessões de estudo deve obrigatoriamente conter a cláusula `WHERE user_id = ?` com base no ID verificado no token JWT, garantindo isolamento total entre contas. |
| **RN4** | **Cálculo Dinâmico de Carga de Trabalho** | **Atendido** | O sistema deve computar dinamicamente a soma do tempo estimado (`estimated_hours`) das tarefas de status `'pending'` vinculadas ao usuário logado e exibir esse cálculo em tempo real na aba de tarefas. |
| **RN5** | **Agendamento de Revisão Espaçada Automático** | **Atendido** | A gravação bem-sucedida de uma sessão de estudos na tabela `study_sessions` deve disparar automaticamente o agendamento de três registros na tabela `revisions` correspondentes a 1 dia, 7 dias e 30 dias no futuro. |
| **RN6** | **Prevenção de Incompatibilidade de Tipos em Gráficos** | **Atendido** | O backend deve assegurar que a soma de minutos (`SUM(duration_minutes)`) enviada à API seja convertida de String para Tipo Numérico no frontend antes de ser consumida pela biblioteca `Recharts`, sob pena de falha crítica na renderização do gráfico circular do painel. |
| **RN7** | **Arquivamento e Preservação Histórica de Matérias** | **Atendido** | Uma disciplina inativa pode ser marcada como arquivada (`is_archived = 1`). Isso a remove do painel de criação e das abas de seleção ativas do frontend, porém preserva de forma intacta todos os registros históricos de sessões de estudo do passado vinculados a ela. |

### 2.8 Segurança da Informação

A proteção de integridade dos dados acadêmicos e do acesso aos painéis é mantida com base em um conjunto robusto de práticas recomendadas:
1. **Hash de Senha Simétrico Criptográfico**: É utilizado o algoritmo de hash `BCrypt` com fator de trabalho (salt rounds) igual a 10. Trata-se de um algoritmo lento por design, ideal para inviabilizar ataques de força bruta ou tabelas Rainbow caso ocorra um vazamento da base de dados.
2. **CORS Restrito**: Habilitado no backend apenas para origens de desenvolvimento confiáveis e para a URL de produção do frontend (Vercel), mitigando ataques de Cross-Origin.
3. **Middleware de Sanitização e Validação**: O backend valida a existência de campos obrigatórios (`subject_id`, `duration_minutes`) em nível de controlador antes de disparar transações de banco de dados, evitando injeções ou corrupção na base de dados.

### 2.9 Mecanismo de Revisões Espaçadas e Produtividade

O StudyTrack incorpora uma abordagem de aprendizagem ativa cientificamente comprovada: a **Repetição Espaçada** (atendendo à curva de esquecimento de Hermann Ebbinghaus).
O cérebro humano começa a esquecer um conceito quase imediatamente após aprendê-lo. Se o conceito for revisado em intervalos regulares que se expandem progressivamente, a taxa de retenção aumenta exponencialmente.

#### Implementação Prática no Backend
Toda vez que o usuário finaliza e registra uma sessão de estudos no cronômetro ou de forma manual (ex: estudou "Fisiologia Celular" por 60 minutos):
1. O backend insere o registro na tabela `study_sessions`.
2. Em cadeia, o backend dispara o registro automático de 3 revisões futuras com base na data de hoje:
   * **Revisão R1 (+1 dia)**: Garante a primeira fixação 24 horas após o primeiro contato.
   * **Revisão R2 (+7 dias)**: Consolida a memória de curto prazo ao final de uma semana.
   * **Revisão R3 (+30 dias)**: Transfere a informação da memória de curto prazo para a memória de longo prazo ao final de um mês.
3. Essas revisões aparecem de forma centralizada e limpa na aba `/sessoes` apenas na data programada (ou após ela se estiverem atrasadas). O usuário conclui a revisão com um simples clique em "Feito".

---

### 2.10 Atendimento aos Requisitos Funcionais (RF) e Não Funcionais (RNF)

O atendimento das metas de especificação do StudyTrack é detalhado no mapeamento sistemático a seguir:

#### 2.10.1 Requisitos Funcionais (RF)

| ID | Requisito Funcional | Mecanismo e Componente Técnico de Atendimento |
| :--- | :--- | :--- |
| **RF01** | **Cadastro de Usuário** | Implementado via rota POST `/api/users/register`. O `userController` realiza as validações de campos e faz a inserção segura no banco. |
| **RF02** | **Autenticação (Login)** | Implementado via rota POST `/api/users/login`. Compara a senha informada com a cadastrada usando `bcryptjs.compare()` e gera o token JWT assinado. |
| **RF03** | **Gerenciamento de Matérias** | Atendido pelas rotas do `subjectController` (`/api/subjects`): criação, listagem de ativas e arquivamento lógico de disciplinas. |
| **RF04** | **Criação de Metas de Estudos** | Habilitado pelo `studyController` via rotas `/api/goals` (`setGoal` e `getGoal`) para controle da meta semanal em minutos. |
| **RF05** | **Registro de Sessão (Manual)**| Disponibilizado via rota POST `/api/studies/session`. Recebe matéria, duração e anotações, inserindo na tabela `study_sessions`. |
| **RF06** | **Cronômetro Ativo** | Desenvolvido no frontend (`Sessoes.jsx`) utilizando hooks de estado do React (`useState`, `useEffect`) para exibição dinâmica e gatilho de gravação rápida. |
| **RF07** | **Agenda de Tarefas** | Implementado no `taskController` com rotas completas de CRUD (`/api/tasks`). Gerencia títulos, prioridades, esforço e prazos. |
| **RF08** | **Associação de Tarefa à Matéria**| Integrado na criação da tarefa. O banco de dados valida via chave estrangeira a integridade entre as tabelas `tasks` e `subjects`. |
| **RF09** | **Painel Analítico de Estudos** | Implementado pelo endpoint GET `/api/studies/dashboard-stats`. O controlador executa um fluxo de queries para consolidar tempo total, progresso semanal, contagem de revisões e distribuição de tempo. |
| **RF10** | **Gráfico de Pizza interativo** | Renderizado no componente frontend `Home.jsx` via biblioteca `Recharts`, extraindo a distribuição proporcional de tempo do payload do dashboard. |
| **RF11** | **Controle de Revisões** | Gerenciado no `studyController` por meio de rotas `/api/studies/revisions`. Permite listar pendências e marcar itens como concluídos. |
| **RF12** | **Exportação de Relatório (PDF)**| Processado diretamente no frontend através do botão "Gerar Comprovante (PDF)". O script usa `jspdf` para construir e salvar localmente o relatório oficial. |

#### 2.10.2 Requisitos Não Funcionais (RNF)

| ID | Requisito Não Funcional | Estratégia de Atendimento |
| :--- | :--- | :--- |
| **RNF01** | **Segurança** | Criptografia de senhas por hash BCrypt e controle stateless via autenticação por token JWT. |
| **RNF02** | **Usabilidade** | Interface desenvolvida em Tailwind CSS com foco em ergonomia visual de alto nível, suporte a temas e adaptabilidade em dispositivos móveis (Design Responsivo). |
| **RNF03** | **Portabilidade** | Aplicação web desenvolvida no padrão Single Page Application (SPA), perfeitamente funcional em qualquer navegador moderno (Chrome, Safari, Firefox, Edge). |
| **RNF04** | **Disponibilidade** | Hospedagem serverless na nuvem (Vercel e Render) que garante redundância automática e uptime operacional contínuo próximo a 99,9%. |
| **RNF05** | **Consistência** | Garantida no banco de dados PostgreSQL por meio de regras rígidas de restrições relacionais e integridade referencial com cascata. |

---

### 2.11 Instruções de Implantação e Execução

Para rodar e auditar localmente a plataforma StudyTrack, siga os passos descritos a seguir:

#### 1. Pré-requisitos
* **Node.js** (versão 20.x ou superior instalada).
* **PostgreSQL** ou acesso à internet para se conectar à base em nuvem (ou fallback SQLite configurado no arquivo `.env` do backend).

#### 2. Configuração do Backend
1. Acesse o diretório `/backend`.
2. Crie ou configure o arquivo `.env` contendo as seguintes chaves essenciais:
   ```env
   PORT=5000
   DATABASE_URL=postgres://seu_usuario:sua_senha@host:porta/seu_banco
   JWT_SECRET=sua_chave_secreta_e_segura_para_gerar_tokens_jwt
   ```
3. Instale as dependências locais:
   ```bash
   npm install
   ```
4. Inicie o servidor em modo de execução padrão:
   ```bash
   npm start
   ```
   *(O backend iniciará na porta configurada, por padrão a porta `5000`)*.

#### 3. Configuração do Frontend
1. Acesse o diretório `/frontend`.
2. Instale as dependências:
   ```bash
   npm install
   ```
3. Inicie o servidor de desenvolvimento rápido (Vite):
   ```bash
   npm run dev
   ```
4. Abra o navegador no endereço exibido no terminal (geralmente `http://localhost:5173`).

---

## 3. Conclusão

O **StudyTrack** consolida-se como um exemplo prático de aplicação das melhores disciplinas de Engenharia de Software no desenvolvimento de soluções voltadas à produtividade acadêmica. A escolha arquitetural em desacoplar o frontend SPA (React/Vite) do backend de serviços (Node.js/Express) resultou em uma aplicação limpa, manutenível e de alto desempenho, preparada para evoluções funcionais.

Do ponto de vista técnico e acadêmico, o software atende integralmente a todas as exigências do processo de desenvolvimento:
* **Persistência Sólida**: Mapeamento estruturado de tabelas com integridade referencial ACID.
* **Segurança e Privacidade**: Controle rígido de rotas e dados de usuários via hash BCrypt e tokens autenticados JWT.
* **Agregação Científica**: Integração de algoritmos de repetição espaçada gerados por eventos no banco de dados.
* **Design Centrado no Usuário**: Painéis minimalistas, modernos, responsivos e dotados de gráficos analíticos e exportação em formato oficial.

Como evoluções futuras sugeridas para iterações de desenvolvimento posteriores, destacam-se a implementação de um fluxo de recuperação de senhas via e-mail corporativo utilizando serviços SMTP, a possibilidade de compartilhamento de cronogramas de estudo em equipe e a criação de relatórios analíticos avançados de desempenho comparativo semestral. O StudyTrack demonstra, em sua essência, que a união de rigor técnico, ciência do aprendizado e boas escolhas de design gera ferramentas de software de altíssimo impacto no cotidiano acadêmico.
