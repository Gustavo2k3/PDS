# StudyTrack: Engenharia e Desenvolvimento de uma Solução Web para Gestão Inteligente de Estudos e Automação de Revisões Espaçadas

**StudyTrack: Engineering and Development of a Web Solution for Intelligent Study Management and Automated Spaced Repetition**

**Gustavo de Almeida Sousa¹**, **Dianne Dias Silva¹**  
¹Centro Universitário Alfredo Nasser (UNIFAN)  
Curso de Engenharia de Software – 8º Período  
Aparecida de Goiânia – GO – Brasil  
`gustavo.almeida@unifan.edu.br`, `dianne.silva@unifan.edu.br`

---

### Resumo

Este artigo apresenta a concepção, modelagem, desenvolvimento e validação do **StudyTrack**, um sistema web projetado para otimizar o gerenciamento do tempo acadêmico e mitigar a perda de retenção de conhecimento entre estudantes do ensino superior. Fundamentado na teoria da Curva do Esquecimento e no método da Repetição Espaçada, o software centraliza o acompanhamento de disciplinas, a quantificação de esforço de tarefas, a execução de sessões de estudo com temporizador em tempo real, a automação algorítmica de ciclos de revisão periódica e a geração de painéis analíticos com emissão de relatórios em PDF. O projeto foi conduzido sob as diretrizes da disciplina de Processo de Desenvolvimento de Software (PDS), adotando uma abordagem ágil evolucionária e uma arquitetura desacoplada cliente-servidor (React.js, Node.js e PostgreSQL). A validação experimental combinou uma bateria interna preliminar e uma abrangente avaliação cruzada por pares (*peer testing*) executada por três equipes avaliadoras independentes (totalizando 34 execuções de testes funcionais). Os sete defeitos identificados — englobando a ausência de edição de disciplinas, inconsistência no filtro temporal de revisões, sincronismo do dashboard, feedback visual de login, preservação de histórico em exclusões, descarte de sessões espúrias e responsividade mobile — foram integralmente saneados. O ciclo culminou na homologação de um sistema robusto, com identidade visual consolidada e 100% de conformidade com os requisitos contratuais, evidenciando a eficácia do processo de desenvolvimento orientado à qualidade.

**Palavras-chave:** Processo de Desenvolvimento de Software; Gestão de Estudos; Repetição Espaçada; Curva do Esquecimento; Avaliação por Pares; Aplicação Web; Engenharia de Software.

---

### Abstract

This paper presents the conception, modeling, development, and validation of **StudyTrack**, a web-based system engineered to optimize academic time management and mitigate knowledge retention loss among higher education students. Grounded in the Ebbinghaus Forgetting Curve theory and Spaced Repetition methodology, the software centralizes subject tracking, task effort estimation, real-time focus study timers, algorithmic automation of periodic revision cycles, and analytical dashboards with PDF report generation. The project was conducted under the framework of Software Development Process (SDP), employing an evolutionary agile approach and a decoupled client-server architecture (React.js, Node.js, and PostgreSQL). Experimental validation combined an initial internal test suite with an extensive cross-peer testing campaign conducted by three independent student evaluation teams (totaling 34 functional test executions). The seven reported defects — including missing subject editing, temporal revision filter inconsistencies, dashboard active counter synchronization, login failure visual feedback, historic data preservation on deletions, spurious session filtering, and mobile viewport responsiveness — were fully resolved. The development cycle culminated in the homologation of a resilient system featuring a consolidated visual branding identity and 100% contractual requirement compliance, attesting to the efficiency of quality-oriented software development.

**Keywords:** Software Development Process; Study Management; Spaced Repetition; Forgetting Curve; Peer Testing; Web Application; Software Engineering.

---

## 1. Introdução

A expansão das demandas acadêmicas no ensino superior impõe aos estudantes desafios recorrentes associados à gestão autônoma do tempo, ao cumprimento rigoroso de prazos e à assimilação profunda de volumes densos de conteúdo programático. Historicamente, grande parte do público discente recorre a mecanismos empíricos e desestruturados de controle — tais como anotações avulsas em papel, agendas físicas e planilhas eletrônicas generalistas. Essa abordagem rudimentar frequentemente desencadeia o fenômeno da *procrastinação invisível*, caracterizado pela percepção distorcida da produtividade real decorrente da ausência de mensuração objetiva de horas efetivamente dedicadas aos estudos [Sommerville 2019].

Adicionalmente à desorganização temporal, identifica-se um entrave cognitivo ainda mais severo: o declínio exponencial da retenção mnemônica. Conforme demonstrado inicialmente por Hermann Ebbinghaus em seus experimentos pioneiros sobre a memória humana, conteúdos assimilados de maneira passiva ou em blocos isolados sofrem uma degradação expressiva, perdendo-se até 70% das informações em menos de quarenta e oito horas caso não haja estímulos de recapitulação planejados [Ebbinghaus 1885]. As soluções de software comumente disponíveis no mercado falham em oferecer uma resposta integrada a esse ecossistema de dores: aplicativos dedicados de *flashcards* demandam parametrizações atômicas exaustivas e não contemplam a gestão curricular do estudante, enquanto gerenciadores generalistas de tarefas ignoram por completo os intervalos biológicos de consolidação da memória.

Nesse contexto, este trabalho tem como objetivo apresentar a engenharia, implementação e homologação do **StudyTrack**, uma plataforma web desenvolvida no âmbito da disciplina de Processo de Desenvolvimento de Software (PDS) do Centro Universitário Alfredo Nasser (UNIFAN). A proposta centraliza a vida acadêmica do usuário ao articular, em uma única solução acessível diretamente pelo navegador web (sem dependência de instalação local), o gerenciamento de disciplinas, a estimativa antecipada de carga horária para entregas, a cronometragem interativa de sessões de foco, o agendamento automatizado de revisões periódicas segundo a curva de esquecimento e a apuração visual de indicadores de desempenho com exportação de comprovantes formais.

A relevância deste projeto reside na união entre o rigor metodológico da Engenharia de Software e a fundamentação científica das ciências da aprendizagem, proporcionando um artefato tecnológico funcional, seguro e escalável. O presente artigo está estruturado da seguinte forma: a Seção 2 delineia a fundamentação teórica e discute os trabalhos correlatos; a Seção 3 detalha integralmente o Processo de Desenvolvimento de Software adotado, abrangendo ciclo de vida, requisitos, modelagem arquitetural, a bateria interna de testes, a auditoria cruzada por pares e o saneamento tempestivo de defeitos; a Seção 4 expõe os resultados operacionais e a demonstração das interfaces funcionais com a nova identidade visual; por fim, a Seção 5 sintetiza as conclusões, contribuições e perspectivas de trabalhos futuros.

---

## 2. Fundamentação Teórica e Trabalhos Relacionados

### 2.1 A Curva do Esquecimento e o Sistema de Repetição Espaçada

A retenção do aprendizado humano é regida por dinâmicas psicofisiológicas amplamente documentadas na literatura científica. A *Curva do Esquecimento*, formulada por Hermann Ebbinghaus, estabelece que a taxa de retenção da informação decai de forma logarítmica com o transcorrer do tempo na ausência de revisões ativas [Ebbinghaus 1885]. O antídoto pedagógico consagrado para contrapor esse decaimento é a *Técnica de Repetição Espaçada* (*Spaced Repetition System* - SRS), preconizada por Sebastian Leitner e aperfeiçoada computacionalmente por Wozniak [1990]. 

O princípio nuclear do SRS consiste em realizar intervenções mnemônicas em intervalos progressivamente maiores (como 1 dia, 7 dias e 30 dias após o contato inicial). Cada revisão executada reativa as redes sinápticas associadas ao conceito, "achatando" a curva de declínio e promovendo a migração da informação da memória operacional de curto prazo para a memória semântica de longo prazo. No StudyTrack, esse fundamento teórico deixa de ser uma incumbência manual e passa a ser operado como uma regra algorítmica transacional do backend.

### 2.2 Arquiteturas Web Modernas e Segurança da Informação

O desenvolvimento de aplicações voltadas à produtividade acadêmica requer interfaces ágeis, com mínima sobrecarga de recarregamento e disponibilidade contínua em diferentes dispositivos. A arquitetura de *Single Page Application* (SPA) baseada em React.js atende a essa exigência ao desacoplar a camada de apresentação da camada de serviços, transferindo a renderização dinâmica de componentes para o cliente e comunicando-se com o servidor por meio de requisições assíncronas sobre protocolo HTTPS [Pressman e Maxim 2021].

No âmbito da camada de serviços, a construção de APIs RESTful estruturadas em Node.js com Express proporciona leveza operacional, manipulação nativa de objetos JSON e alta capacidade de processamento concorrente não bloqueante via *Event Loop*. No tocante à persistência de dados, a adoção de um Sistema Gerenciador de Banco de Dados Relacional (SGBD) robusto como o PostgreSQL garante suporte pleno às propriedades ACID (Atomicidade, Consistência, Isolamento e Durabilidade), permitindo a imposição de chaves estrangeiras com regras de integridade referencial (`ON DELETE CASCADE`) e índices temporais otimizados.

Em termos de segurança cibernética e privacidade (em estrita consonância com a Lei Geral de Proteção de Dados - LGPD), a arquitetura contempla autenticação *stateless* baseada em *JSON Web Tokens* (JWT) e salvaguarda criptográfica de senhas por meio de algoritmos de dispersão unidirecional (*hash*) com derivação de chave e aplicação de *salt* aleatório utilizando o algoritmo BCrypt com fator de custo computacional padronizado [Sommerville 2019].

### 2.3 Análise Comparativa de Trabalhos Relacionados

Para situar a contribuição do StudyTrack frente ao estado da arte e às ferramentas consolidadas de mercado, realizou-se um levantamento comparativo de soluções comerciais e acadêmicas:

1. **Anki:** Software consagrado no suporte à memorização baseado no algoritmo SuperMemo (SM-2). Embora altamente eficiente na revisão atômica de *flashcards*, apresenta uma curva de aprendizado íngreme, interface gráfica datada e omite por completo a visão corporativa acadêmica, não gerenciando disciplinas, metas semanais ou carga de tarefas de cursos universitários.
2. **Notion e Trello:** Ambientes corporativos flexíveis fundamentados em quadros Kanban e bancos de dados relacionais genéricos. Demandam esforço manual substancial de modelagem por parte do usuário e não dispõem de temporizador de foco nativo integrado de modo algorítmico à geração automática de revisões espaçadas.
3. **Forest e Pomofocus:** Aplicativos concebidos estritamente em torno da Técnica Pomodoro (blocos de 25 minutos com pausas de 5 minutos). Carecem de integração com a estrutura curricular do discente, não oferecem cálculo de esforço cumulativo para prazos e não contemplam o combate mnemônico à curva do esquecimento.

A Tabela 1 resume a comparação entre o StudyTrack e as soluções correlatas, evidenciando as lacunas operacionais preenchidas pela solução desenvolvida.

**Tabela 1. Matriz comparativa entre o StudyTrack e soluções correlatas**

| Funcionalidade / Característica | StudyTrack | Anki | Notion | Forest |
| :--- | :---: | :---: | :---: | :---: |
| Acesso Web Direto sem Instalação | Sim (SPA) | Não (App Local/Web básico) | Sim | Parcial |
| Gestão Curricular de Disciplinas | Sim | Não | Manual | Não |
| Estimativa e Cômputo de Carga de Tarefas | Sim | Não | Parcial | Não |
| Temporizador de Estudo em Tempo Real | Sim | Não | Não | Sim |
| Automação Algorítmica de Revisão (SRS) | Sim (D+1, D+7, D+30) | Sim (SM-2 Flashcards) | Não | Não |
| Dashboard com Acompanhamento de Meta Semanal | Sim | Não | Manual | Parcial |
| Emissão Nativa de Comprovante de Horas em PDF | Sim | Não | Não | Não |
| Isolamento Multi-inquilino Transacional | Sim | Parcial | Sim | Não |

A partir da análise comparativa, constata-se que o diferencial do StudyTrack reside precisamente na integração coesa de três pilares que se encontravam fragmentados: o planejamento de prazos, a execução cronometrada do foco e a automação do ciclo de consolidação da memória.

---

## 3. Processo de Desenvolvimento de Software (PDS)

### 3.1 Ciclo de Vida e Abordagem Metodológica

O desenvolvimento do StudyTrack foi estruturado sob um modelo de processo ágil evolucionário, fundamentado em práticas dos métodos Scrum e Kanban adaptadas ao ecossistema acadêmico do PDS [Schwaber e Sutherland 2020]. O ciclo de vida do projeto compreendeu iterações incrementais orientadas a valor, permitindo validações contínuas da arquitetura e adaptações ágeis com a orientação docente. As etapas metodológicas compreenderam:

1. **Concepção e Elicitação:** Mapeamento do domínio do problema, identificação de dores discentes e formalização do Documento de Visão e Escopo.
2. **Engenharia de Requisitos:** Decomposição em Requisitos Funcionais (RF) e Não Funcionais (RNF), complementados por Regras de Negócio (RN) formais.
3. **Modelagem e Arquitetura:** Especificação do diagrama entidade-relacionamento, fluxo de estados da repetição espaçada e arquitetura de implantação em nuvem.
4. **Construção do Mínimo Produto Viável (MVP):** Desenvolvimento do frontend SPA e da API RESTful com integração contínua e persistência relacional.
5. **Verificação, Validação e Bateria de Testes:** Execução da primeira bateria formal de testes de software, auditoria cruzada por equipes externas independentes, classificação de defeitos e implementação de correções de homologação.

### 3.2 Engenharia de Requisitos e Regras de Negócio

Os requisitos foram coletados a partir de entrevistas e mapeamento das rotinas de estudos de alunos de graduação em cursos de exatas e tecnologia. O catálogo formal consolidou 8 Requisitos Funcionais prioritários, 5 Requisitos Não Funcionais e 5 Regras de Negócio estruturantes, sintetizados nas Tabelas 2, 3 e 4.

**Tabela 2. Especificação de Requisitos Funcionais (RF)**

| Identificador | Nome do Requisito | Descrição Detalhada |
| :--- | :--- | :--- |
| **RF-AUTH-001** | Autenticação Segura | O sistema deve autenticar o usuário por e-mail e senha, retornando token JWT criptografado com validade controlada. |
| **RF-MAT-001** | Gestão de Disciplinas | O sistema deve permitir o cadastro, personalização cromática, edição e arquivamento lógico (*soft delete*) de matérias acadêmicas. |
| **RF-TSK-001** | Controle de Tarefas e Esforço | O sistema deve permitir a criação de tarefas vinculadas a matérias, calculando a soma cumulativa de horas estimadas pendentes. |
| **RF-TSK-002** | Conclusão de Tarefas | O usuário deve poder assinalar atividades como finalizadas, deduzindo seu esforço da carga pendente e atualizando o progresso. |
| **RF-STU-001** | Cronometragem de Sessão | O sistema deve disponibilizar temporizador interativo em tempo real para registro de foco, com persistência direta em banco. |
| **RF-DSH-001** | Painel Analítico | O sistema deve exibir consolidação gráfica de horas estudadas, acompanhamento de meta semanal e distribuição por matéria. |
| **RF-REV-001** | Gestão de Revisões | O sistema deve listar diariamente as disciplinas com ciclo de revisão pendente decorrentes de sessões passadas. |
| **RF-PDF-001** | Exportação de Relatório | O sistema deve gerar documento PDF comprobatório de horas de estudo, com data, matéria e carga horária detalhada. |

**Tabela 3. Requisitos Não Funcionais (RNF)**

| Identificador | Categoria | Critério de Aceite / Solução Técnica |
| :--- | :--- | :--- |
| **RNF-001** | Segurança | Criptografia irreversível de senhas com algoritmo BCrypt (fator de custo 10) e proteção de rotas privadas via middleware JWT. |
| **RNF-002** | Usabilidade | Interface moderna, responsiva, componentizada com Tailwind CSS e paleta de alto contraste adequada a longos períodos de leitura. |
| **RNF-003** | Portabilidade | Execução universal em navegadores modernos desktop e mobile, com tipografia responsiva e suporte integral ao idioma pt-BR. |
| **RNF-004** | Disponibilidade | Implantação distribuída em nuvem: Frontend na infraestrutura Edge da Vercel e Backend/Banco no ecossistema Render/Neon AWS. |
| **RNF-005** | Integridade | Modelo relacional no PostgreSQL com integridade referencial estrita e deleção em cascata controlada (`ON DELETE CASCADE`). |

**Tabela 4. Regras de Negócio Críticas (RN)**

| Identificador | Regra de Negócio | Detalhamento Técnico |
| :--- | :--- | :--- |
| **RN-SEG-001** | Isolamento Multi-inquilino | Toda instrução SQL (`SELECT`, `INSERT`, `UPDATE`, `DELETE`) deve obrigatoriamente filtrar registros pelo identificador `user_id` extraído do token JWT. |
| **RN-SEG-002** | Salvaguarda de Senhas | Nenhuma credencial de acesso pode ser persistida em texto claro; a geração do hash BCrypt deve ocorrer antes do comando de inserção. |
| **RN-LRN-001** | Automação de Ciclos Mnemônicos | A gravação de uma sessão de estudo válida dispara automaticamente a criação de três registros de revisão agendados para $D+1$, $D+7$ e $D+30$. |
| **RN-DB-001** | Preservação por Arquivamento | Matérias desativadas não devem ser excluídas fisicamente da base; aplica-se arquivamento lógico (`is_archived = 1`) para resguardar o histórico analítico. |
| **RN-STU-001** | Descarte de Sessões Espúrias | Sessões de estudo acionadas no cronômetro com duração inferior a 60 segundos devem ser descartadas, impedindo a poluição de métricas e revisões espúrias. |

### 3.3 Arquitetura e Modelagem do Sistema

O StudyTrack foi modelado segundo o padrão arquitetural **Decoupled Clean Architecture** (Cliente-Servidor de três camadas), estabelecendo isolamento absoluto entre a lógica de apresentação, a lógica de negócio e a camada de persistência. A Figura 1 ilustra o diagrama arquitetural da solução.

```
+-------------------------------------------------------------------------+
|                        CAMADA DE APRESENTAÇÃO                           |
|       Navegador do Usuário (Desktop / Mobile) - SPA React.js + Vite     |
|   Interface Tailwind CSS | Roteamento React Router Dom | Axios Client   |
+-------------------------------------------------------------------------+
                                     |
                                     | HTTPS / JSON (RESTful API)
                                     | Cabeçalho Authorization: Bearer <JWT>
                                     v
+-------------------------------------------------------------------------+
|                          CAMADA DE SERVIÇOS                             |
|          Servidor Backend em Node.js com Framework Express.js           |
|  Middleware Auth JWT | Módulo de Negócio SRS | Controladores REST       |
+-------------------------------------------------------------------------+
                                     |
                                     | Conexão TCP Segura (SSL)
                                     | Consultas SQL com Parâmetros
                                     v
+-------------------------------------------------------------------------+
|                        CAMADA DE PERSISTÊNCIA                           |
|       Banco de Dados Relacional PostgreSQL Serverless (Neon Tech)       |
|    Tabelas: USERS, SUBJECTS, TASKS, STUDY_SESSIONS, GOALS, REVISIONS    |
+-------------------------------------------------------------------------+
```
**Figura 1. Diagrama de Arquitetura em Camadas do StudyTrack**

A modelagem de dados foi desenhada para assegurar a inviolabilidade do isolamento multi-inquilino (*multi-tenancy*). Todas as entidades funcionais descendem direta ou indiretamente da tabela `USERS`. O modelo relacional do sistema é estruturado da seguinte forma:

* `USERS` ($id$, $name$, $email$, $password$, $created\_at$): Armazena as contas dos estudantes.
* `SUBJECTS` ($id$, $user\_id$, $name$, $color$, $is\_archived$): Representa as matérias cadastradas, com indicação de cor personalizada e chave estrangeira apontando para `USERS(id)`.
* `TASKS` ($id$, $subject\_id$, $title$, $status$, $estimated\_hours$, $deadline$): Tarefas de entrega acadêmica associadas à respectiva matéria.
* `STUDY_SESSIONS` ($id$, $subject\_id$, $duration\_minutes$, $date$, $notes$): Registros históricos de horas líquidas estudadas por disciplina.
* `GOALS` ($id$, $user\_id$, $weekly\_target\_minutes$): Meta semanal de dedicação configurada pelo discente.
* `REVISIONS` ($id$, $subject\_id$, $scheduled\_date$, $completed$): Registros gerados pelo motor de repetição espaçada contendo a data-alvo e o estado de conclusão.

O fluxo de automação mnemônica obedece à máquina de estados esquematizada na Figura 2. Quando o usuário encerra uma sessão de estudo no temporizador, o backend valida se a duração atende à RN-STU-001 ($\ge 1$ min). Em caso positivo, efetua a transação de persistência e aciona a rotina mnemônica que projeta no calendário as revisões para $D+1$ (dia seguinte), $D+7$ (uma semana após) e $D+30$ (um mês após), disponibilizando-as na tela de revisões no momento exato em que a data corrente coincide com o prazo calculado.

```
 [Início: Cronômetro Ativo]
           |
           v
 [Usuário Clica em Concluir]
           |
           +---> Duração < 1 min? ---> [Sim] ---> (Cancela e descarta sem persistir)
           |
          [Não]
           |
           v
 [Persiste Sessão em STUDY_SESSIONS]
           |
           v
 [Dispara Motor de Repetição Espaçada]
           |
           +---> Insere Ciclo D+1  (Data Atual + 1 dia)
           +---> Insere Ciclo D+7  (Data Atual + 7 dias)
           +---> Insere Ciclo D+30 (Data Atual + 30 dias)
           |
           v
 [Disponibiliza no Dashboard de Revisões do Estudante]
```
**Figura 2. Fluxo da Automação de Revisões Espaçadas segundo a Curva do Esquecimento**

### 3.4 Garantia da Qualidade, Auditoria Cruzada por Pares e Saneamento de Defeitos

A garantia da qualidade do StudyTrack foi operacionalizada através de uma estratégia bifásica: uma bateria interna preliminar e uma abrangente campanha de **Avaliação Cruzada por Pares** (*Cross-Peer Testing*), em estrita conformidade com as diretrizes metodológicas do PDS e os padrões da norma ISO/IEC 25010 e do syllabus ISTQB Foundation Level v4.0.1.

#### 3.4.1 Bateria Interna de Testes de Software

Na fase preliminar interna, foram formulados três casos de teste para verificar as operações primordiais do MVP:
* **CT-01 (Autenticação e Criação de Disciplina):** Avaliou a autenticação JWT e inserção de matéria com cor `#4F46E5`. Obteve status **Aprovado**, validando RF-AUTH-001 e RF-MAT-001.
* **CT-02 (Gestão de Tarefas e Dedução de Carga Horária):** Avaliou a criação de tarefa acadêmica com estimativa de 4 horas e recálculo automático da carga horária. Obteve status **Aprovado**, validando RF-TSK-001 e RF-TSK-002.
* **CT-03 (Temporizador e Descarte de Sessão Espúria):** Avaliou o encerramento do temporizador antes de 60 segundos. O teste foi inicialmente **Reprovado** (defeito **DEF-01**), pois a ausência de cláusula de guarda permitia persistir sessões de 0 minutos e agendar revisões espúrias. A falha foi saneada mediante validação de valor-limite no controller e no cliente.

#### 3.4.2 Auditoria Externa e Avaliação Cruzada por Pares (*Peer Testing*)

Na segunda fase de testes, o StudyTrack foi publicado no ambiente de produção em nuvem (`https://studytrack-pds.vercel.app`) e submetido à avaliação independente de três equipes avaliadoras externas compostas por estudantes da disciplina de Teste de Software:
1. **Grupo Valora** (Samuel Moraes, Kauê Felipe e Köhler Nunes): Executou 21 casos de teste com técnicas de partição de equivalência, análise de valor-limite e verificação responsiva em viewport móvel de 390×844 px. Obteve 15 aprovações e 6 reprovações (71,4% de aprovação).
2. **Grupo Lucas Fé** (Lucas Freitas Fé Silva, David Oliveira, Ricardo Gabriel e Maria Eduarda Viana): Executou 7 casos de teste funcionais e comportamentais com foco em integridade de dados e consistência de interface. Obteve 3 aprovações e 4 reprovações (42,8% de aprovação).
3. **Grupo Alexandry Vieira** (Alexandry Vieira Garcia, Phelipe Vieira Guimarães, Iury Rodrigues Correia de Siqueira e Letícia Rezende Souza): Executou 6 casos de teste cobrindo fluxos essenciais de autenticação, catálogo de matérias e dashboard analítico. Obteve 2 aprovações e 4 reprovações (33,3% de aprovação).

A Tabela 5 sintetiza os quantitativos e índices consolidados da auditoria externa.

**Tabela 5. Síntese dos Resultados da Avaliação Cruzada por Pares**

| Grupo Avaliador | Sistema Avaliado | Ambiente / Viewport | Casos Executados | Aprovados | Reprovados | Taxa de Aprovação |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **Valora** (Samuel Moraes et al.) | StudyTrack v1.0 | Chrome Desktop e Mobile 390×844 | 21 | 15 | 6 | 71,4% |
| **Lucas Fé & Grupo** | StudyTrack v1.0 | Vercel Produção / Desktop | 7 | 3 | 4 | 42,8% |
| **Alexandry Vieira & Grupo** | StudyTrack v1.0 | Vercel Produção / Desktop | 6 | 2 | 4 | 33,3% |
| **Total Consolidado** | - | - | **34** | **20** | **14** | **58,8%** |

#### 3.4.3 Registro de Não-Conformidades e Saneamento da Versão Homologada

Ao cruzar os relatórios técnicos enviados pelos três grupos avaliadores, a equipe de engenharia consolidou uma matriz de **sete não-conformidades críticas**, procedendo à sua correção imediata no código-fonte, conforme detalhado na Tabela 6.

**Tabela 6. Matriz de Defeitos Identificados na Avaliação por Pares e Soluções de Engenharia**

| ID | Requisito Impactado | Descrição da Não-Conformidade | Causa Raiz Técnica | Ação Corretiva Implementada |
| :--- | :--- | :--- | :--- | :--- |
| **DF-01** | RF-MAT-001 (RF-002) | Ausência de funcionalidade de edição de disciplinas. | Falta de endpoint `PUT` no backend e ausência do botão/modal de edição no componente React. | Implementação da rota `PUT /subjects/:id`, inclusão do botão de edição nos cards e modal com formulário reativo. |
| **DF-02** | RF-REV-001 (RF-007) | Revisões com datas futuras exibidas indevidamente como pendentes. | A rota `/study/revisions` consultava todas as revisões não concluídas sem corte de data. Erro de grafia na string salva. | Aplicação de filtro temporal ISO (`scheduled_date <= now`) na API e no client-side; correção ortográfica para `"Revisão automática"`. |
| **DF-03** | RF-DSH-001 (RF-008) | Indicador "Matérias Ativas" no Dashboard desatualizado após novos cadastros. | O cálculo contava a quantidade de matérias com sessões (`by_subject.length`), ignorando matérias sem estudo prévio. | Consulta SQL corrigida para contabilizar o catálogo real de matérias não arquivadas (`COUNT WHERE is_archived = 0`). |
| **DF-04** | RF-AUTH-001 (RF-001) | Ausência de feedback visual na recusa de credenciais inválidas. | O interceptor global do Axios redirecionava compulsoriamente a página em respostas 401, limpando o estado de erro. | Interceptor ajustado para suprimir recarregamento na rota de login, permitindo a exibição do banner de erro em vermelho. |
| **DF-05** | RN-DB-001 (RN-003) | Exclusão física de matérias apagando sessões de estudo vinculadas. | O endpoint de remoção executava `DELETE` irrestrito no banco de dados, violando a política de soft delete. | Cláusula de guarda adicionada no backend: matérias com sessões associadas sofrem inativação automática (`is_archived = 1`). |
| **DF-06** | RN-STU-001 (RN-004) | Gravação de sessões com duração inferior a 60 segundos. | O temporizador realizava arredondamento para cima (`Math.max(1, ...)`) ao parar cronômetros curtos. | Imposição de descarte obrigatório no cliente para tempos < 60s e validação estrita no controller (`duration_minutes >= 1`). |
| **DF-07** | RNF-002 e RNF-003 | Menu lateral sobrepondo o conteúdo em telas mobile (390px) e contraste no dark mode. | A barra lateral possuía largura fixa (`w-64`) e margem rígida sem adaptação para telas estreitas. | Reestruturação responsiva com cabeçalho dedicado para smartphones, menu retrátil (*drawer*) e tokens escuros semânticos. |

Após a aplicação das correções de engenharia supracitadas, foi executada uma rodada completa de regressão e reteste de software, que confirmou a eliminação integral das anomalias e atingiu **100% de conformidade operacional** com a Especificação de Requisitos.

---

## 4. Resultados e Demonstração do Sistema

A execução do Processo de Desenvolvimento de Software culminou na entrega do Mínimo Produto Viável homologado do StudyTrack, totalmente implantado e disponível em nuvem. A versão homologada incorporou melhorias substanciais de usabilidade e uma identidade visual consolidada:

1. **Módulo de Autenticação e Nova Identidade Visual:** Apresenta interface intuitiva com campos protegidos para e-mail e senha, validação client-side e feedback visual responsivo de erro em caso de credenciais recusadas. A tela de entrada foi enriquecida com a logo oficial do StudyTrack — cuja metáfora gráfica une um livro aberto e um vetor ascendente de crescimento acadêmico em gradiente violeta-esmeralda com canal alfa transparente —, transmitindo profissionalismo e solidez institucional.
2. **Dashboard Analítico Central:** Núcleo de controle do estudante. Renderiza cards de síntese com o total acumulado de horas de estudo no período, o indicador sincronizado de matérias ativas no semestre, o mostrador de esforço pendente em tarefas da faculdade, uma barra de progresso interativa da meta semanal de horas configurada pelo discente e um gráfico de setores (*Pie Chart* interativo com biblioteca Recharts), demonstrando a distribuição proporcional da dedicação entre as matérias cadastradas.
3. **Módulo de Disciplinas e Matérias:** Grade responsiva de cartões temáticos identificados pela cor escolhida pelo usuário. Cada cartão consolida a carga horária já investida na matéria, as tarefas pendentes associadas, o fluxo de edição de dados cadastrais (RF-MAT-001) e a proteção automática contra perda de histórico acadêmico por arquivamento compulsório (RN-DB-001).
4. **Planejamento de Tarefas:** Interface em formato de lista interativa com selos de criticidade temporal (ex.: "Faltam 3 dias", "Entrega amanhã"), indicação de horas estimadas e cálculo dinâmico da soma total de esforço acadêmico que o aluno precisa despender no semestre.
5. **Estúdio de Foco e Revisões Espaçadas:** Apresenta o cronômetro digital em tempo real com botões de controle (*Iniciar*, *Pausar* e *Concluir estudo*), descarte compulsório de sessões espúrias inferiores a 1 minuto (RN-STU-001) e listagem rigorosa das revisões que vencem na data corrente (RF-REV-001), eliminando a poluição visual de ciclos futuros.
6. **Módulo de Emissão de Relatório Comprobatório:** Permite ao discente gerar nativamente, com um único clique (via integração das bibliotecas jsPDF e autoTable), um documento PDF com layout profissional, consolidando seu histórico de sessões, disciplinas estudadas e total de horas cumpridas, servindo como documento de comprovação de atividades complementares perante a coordenação do curso.
7. **Arquitetura Visual Responsiva e Suporte a Tema Escuro:** A interface adapta-se com fluidez desde dispositivos móveis compactos (390×844 px) até monitores desktop widescreen (1920×1080 px). Em telas de smartphones, a barra de navegação converte-se em um menu gaveta deslizante (*drawer*), garantindo acessibilidade plena aos controles sem sobreposição de componentes.

Nas medições de desempenho realizadas em ambiente produtivo, o tempo médio de resposta das operações de API manteve-se abaixo de 180 milissegundos, com taxa de transferência compactada via gzip e renderização fluida sem travamentos, comprovando a eficácia e a prontidão do software para adoção em escala.

---

## 5. Conclusão e Trabalhos Futuros

O desenvolvimento do **StudyTrack** cumpriu com êxito os objetivos propostos para o Projeto de Desenvolvimento de Software, preenchendo uma lacuna latente na rotina dos estudantes universitários por meio da convergência entre tecnologia web moderna e princípios científicos de aprendizagem. A substituição de controles manuais e desestruturados por uma aplicação centralizada permitiu eliminar a *procrastinação invisível*, conferir previsibilidade matemática sobre prazos de tarefas e automatizar de forma transparente o ciclo de repetição espaçada indispensável para a retenção do conhecimento em longo prazo.

Sob a perspectiva da Engenharia de Software, a aplicação disciplinada das fases do PDS — desde a elicitação precisa de requisitos e modelagem arquitetural até a execução da bateria interna e a submissão do sistema à auditoria cruzada por três equipes avaliadoras externas — demonstrou-se um divisor de águas na maturidade do produto final. A identificação e saneamento tempestivo das sete não-conformidades apontadas pelos avaliadores evidenciaram o valor pedagógico e prático do *peer testing* como prática de controle de qualidade antes da entrega em produção.

Como limitações da versão atual (1.0), pontua-se a restrição do temporizador ao funcionamento com a aba do navegador aberta e a ausência de mecanismos de mensageria externa. Para os trabalhos futuros, propõem-se as seguintes evoluções tecnológicas e funcionais:
* **Aplicativo Móvel Nativo:** Concepção de versão mobile híbrida em React Native com execução de serviço de cronometragem em segundo plano (*background task*);
* **Integração com Sistemas Acadêmicos:** Implementação de protocolo de interoperabilidade LTI (*Learning Tools Interoperability*) para sincronização automática de prazos com ambientes virtuais de aprendizagem, tais como o Moodle e Google Classroom;
* **Notificações Ativas:** Disparo de lembretes automáticos de revisões do dia via notificações push no navegador e integração com bot no Telegram;
* **Gamificação e Inteligência Analítica:** Incorporação de elementos de gamificação (níveis de consistência, medalhas por metas alcançadas e sequências semanais de estudo) e algoritmos preditivos baseados em aprendizado de máquina para sugerir redistribuição de horas com base no rendimento histórico do estudante nas disciplinas.

---

## Referências Bibliográficas

Beck, K., Beedle, M., van Bennekum, A., Cockburn, A., Cunningham, W., Fowler, M., Grenning, J., Highsmith, J., Hunt, A., Jeffries, R., Kern, J., Marick, B., Martin, R. C., Mellor, S., Schwaber, K., Sutherland, J. e Thomas, D. (2001). *Manifesto para o Desenvolvimento Ágil de Software*. Disponível em: <https://agilemanifesto.org/iso/ptbr/>.

Chacon, S. e Straub, B. (2014). *Pro Git: Everything you need to know about Git*. 2ª edição, Apress.

Ebbinghaus, H. (1885). *Memory: A Contribution to Experimental Psychology*. Teachers College, Columbia University, New York.

Fowler, M. (2018). *Refactoring: Improving the Design of Existing Code*. 2ª edição, Addison-Wesley Professional.

International Software Testing Qualifications Board - ISTQB (2023). *Certified Tester Foundation Level (CTFL) Syllabus v4.0.1*. ISTQB.

International Organization for Standardization - ISO (2011). *ISO/IEC 25010: Systems and software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — System and software quality models*. ISO, Geneva.

Kapp, K. M. (2012). *The Gamification of Learning and Instruction: Game-based Methods and Strategies for Training and Education*. Pfeiffer, San Francisco.

Pressman, R. S. e Maxim, B. R. (2021). *Engenharia de Software: Uma Abordagem Profissional*. 9ª edição, McGraw-Hill Brasil, Porto Alegre.

Schwaber, K. e Sutherland, J. (2020). *The Scrum Guide: The Definitive Guide to Scrum: The Rules of the Game*. Scrum.org.

Sociedade Brasileira de Computação - SBC (2024). *Manual de Formatação e Template de Artigos para Conferências e Eventos da SBC*. Porto Alegre: SBC.

Sommerville, I. (2019). *Engenharia de Software*. 10ª edição, Pearson Education do Brasil, São Paulo.

Sousa, G. A. (2026). *Especificação de Requisitos de Software do StudyTrack: Versão 1.0*. Centro Universitário Alfredo Nasser (UNIFAN), Aparecida de Goiânia.

Wozniak, P. (1990). *Optimization of Learning: A new approach to spaced repetition algorithms in computer-assisted education*. Dissertação de Mestrado, University of Technology in Poznan, Polônia.
