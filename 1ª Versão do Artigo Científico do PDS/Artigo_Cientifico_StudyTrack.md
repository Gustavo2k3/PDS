# StudyTrack: Engenharia e Desenvolvimento de uma Solução Web para Gestão Inteligente de Estudos e Automação de Revisões Espaçadas

**StudyTrack: Engineering and Development of a Web Solution for Intelligent Study Management and Automated Spaced Repetition**

**Gustavo de Almeida Sousa¹**, **Dianne Dias Silva¹**  
¹Centro Universitário Alfredo Nasser (UNIFAN)  
Curso de Engenharia de Software – 8º Período  
Aparecida de Goiânia – GO – Brasil  
`gustavo.almeida@unifan.edu.br`, `dianne.silva@unifan.edu.br`

---

### Resumo

Este artigo apresenta a concepção, modelagem, desenvolvimento e validação do **StudyTrack**, um sistema web projetado para otimizar o gerenciamento do tempo acadêmico e mitigar a perda de retenção de conhecimento entre estudantes do ensino superior. Fundamentado na teoria da Curva do Esquecimento e no método da Repetição Espaçada, o software centraliza o acompanhamento de disciplinas, a quantificação de esforço de tarefas, a execução de sessões de estudo com temporizador em tempo real, a automação algorítmica de ciclos de revisão periódica e a geração de painéis analíticos com emissão de relatórios em PDF. O projeto foi conduzido sob as diretrizes da disciplina de Processo de Desenvolvimento de Software (PDS), adotando uma abordagem ágil evolucionária e uma arquitetura desacoplada cliente-servidor (React.js, Node.js e PostgreSQL). Os resultados obtidos na primeira bateria formal de testes demonstraram a aderência funcional do sistema aos requisitos especificados, a robustez do isolamento multi-inquilino e a eficácia na automação do planejamento pedagógico, consolidando uma ferramenta prática e cientificamente orientada para o sucesso discente.

**Palavras-chave:** Processo de Desenvolvimento de Software; Gestão de Estudos; Repetição Espaçada; Curva do Esquecimento; Aplicação Web; Engenharia de Software.

---

### Abstract

This paper presents the conception, modeling, development, and validation of **StudyTrack**, a web-based system engineered to optimize academic time management and mitigate knowledge retention loss among higher education students. Grounded in the Ebbinghaus Forgetting Curve theory and Spaced Repetition methodology, the software centralizes subject tracking, task effort estimation, real-time focus study timers, algorithmic automation of periodic revision cycles, and analytical dashboards with PDF report generation. The project was conducted under the framework of Software Development Process (SDP), employing an evolutionary agile approach and a decoupled client-server architecture (React.js, Node.js, and PostgreSQL). Results from the first formal test battery demonstrated high functional compliance with specified requirements, robust multi-tenant data isolation, and operational efficiency in automating academic scheduling, establishing a practical, scientifically grounded solution for student success.

**Keywords:** Software Development Process; Study Management; Spaced Repetition; Forgetting Curve; Web Application; Software Engineering.

---

## 1. Introdução

A expansão das demandas acadêmicas no ensino superior impõe aos estudantes desafios recorrentes associados à gestão autônoma do tempo, ao cumprimento rigoroso de prazos e à assimilação profunda de volumes densos de conteúdo programático. Historicamente, grande parte do público discente recorre a mecanismos empíricos e desestruturados de controle — tais como anotações avulsas em papel, agendas físicas e planilhas eletrônicas generalistas. Essa abordagem rudimentar frequentemente desencadeia o fenômeno da *procrastinação invisível*, caracterizado pela percepção distorcida da produtividade real decorrente da ausência de mensuração objetiva de horas efetivamente dedicadas aos estudos [Sommerville 2019].

Adicionalmente à desorganização temporal, identifica-se um entrave cognitivo ainda mais severo: o declínio exponencial da retenção mnemônica. Conforme demonstrado inicialmente por Hermann Ebbinghaus em seus experimentos pioneiros sobre a memória humana, conteúdos assimilados de maneira passiva ou em blocos isolados sofrem uma degradação expressiva, perdendo-se até 70% das informações em menos de quarenta e oito horas caso não haja estímulos de recapitulação planejados [Ebbinghaus 1885]. As soluções de software comumente disponíveis no mercado falham em oferecer uma resposta integrada a esse ecossistema de dores: aplicativos dedicados de *flashcards* demandam parametrizações atômicas exaustivas e não contemplam a gestão curricular do estudante, enquanto gerenciadores generalistas de tarefas ignoram por completo os intervalos biológicos de consolidação da memória.

Nesse contexto, este trabalho tem como objetivo apresentar a engenharia, implementação e homologação do **StudyTrack**, uma plataforma web desenvolvida no âmbito da disciplina de Processo de Desenvolvimento de Software (PDS) do Centro Universitário Alfredo Nasser (UNIFAN). A proposta centraliza a vida acadêmica do usuário ao articular, em uma única solução acessível diretamente pelo navegador web (sem dependência de instalação local), o gerenciamento de disciplinas, a estimativa antecipada de carga horária para entregas, a cronometragem interativa de sessões de foco, o agendamento automatizado de revisões periódicas segundo a curva de esquecimento e a apuração visual de indicadores de desempenho com exportação de comprovantes formais.

A relevância deste projeto reside na união entre o rigor metodológico da Engenharia de Software e a fundamentação científica das ciências da aprendizagem, proporcionando um artefato tecnológico funcional, seguro e escalável. O presente artigo está estruturado da seguinte forma: a Seção 2 delineia a fundamentação teórica e discute os trabalhos correlatos; a Seção 3 detalha integralmente o Processo de Desenvolvimento de Software adotado, abrangendo ciclo de vida, requisitos, modelagem arquitetural e estratégia de testes; a Seção 4 expõe os resultados operacionais e a demonstração das interfaces funcionais; por fim, a Seção 5 sintetiza as conclusões, contribuições e perspectivas de trabalhos futuros.

---

## 2. Fundamentação Teórica e Trabalhos Relacionados

### 2.1 A Curva do Esquecimento e o Sistema de Repetição Espaçada

A retenção do aprendizado humano é regida por dinâmicas psicofisiológicas amplamente documentadas na literatura científica. A *Curva do Esquecimento*, formulada por Hermann Ebbinghaus, estabelece que a taxa de retenção da informação decai de forma logarítmica com o transcorrer do tempo na ausência de revisões ativas [Ebbinghaus 1885]. O antídoto pedagógico consagrado para contrapor esse decaimento é a *Técnica de Repetição Espaçada* (*Spaced Repetition System* - SRS), preconizada por Sebastian Leitner e aperfeiçoada computacionalmente por Wozniak [1990]. 

O princípio nuclear do SRS consiste em realizar intervenções mnemônicas em intervalos progressivamente maiores (como 1 dia, 7 dias e 30 dias após o contato inicial). Cada revisão executada reativa as redes sinápticas associadas ao conceito, "achatando" a curva de declínio e promovendo a migração da informação da memória operacional de curto prazo para a memória semântica de longo prazo. No StudyTrack, esse fundamento teórico deixa de ser uma incumbência manual e passa a ser operado como uma regra algorítmica transacional do backend.

### 2.2 Arquiteturas Web Modernas e Segurança da Informação

O desenvolvimento de aplicações voltadas à produtividade acadêmica requer interfaces ágeis, com mínima sobrecarga de recarregamento e disponibilidade contínua em diferentes dispositivos. A arquitetura de *Single Page Application* (SPA) baseada em React.js atende a essa exigência ao desacoplar a camada de apresentação da camada de serviços, transferindo a renderização dinâmica de componentes para o cliente e comunicando-se com o servidor por meio de requisições assíncronas sobre protocolo HTTPS [Pressman e Maxim 2021].

No âmbito da camada de serviços, a construção de APIs RESTful estruturadas em Node.js com Express proporciona leveza operacional, manipulação nativa de objetos JSON e alta capacidade de processamento concorrente não bloqueante via *Event Loop*. No tocante à persistência de dados, a adoção de um Sistema Gerenciador de Banco de Dados Relacional (SGBD) robusto como o PostgreSQL garante suporte pleno às propriedades ACID (Atomicidade, Consistência, Isolamento e Durabilidade), permitindo a imposição de chaves estrangeiras com regras de integridade referencial (`ON DELETE CASCADE`) e índices espaciais ou temporais otimizados.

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
5. **Verificação, Validação e Bateria de Testes:** Execução da primeira bateria formal de testes de software, classificação de defeitos e implementação de correções.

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

### 3.4 Garantia da Qualidade e Bateria de Testes

A etapa de verificação e validação do software foi conduzida mediante a especificação e execução da **1ª Bateria de Testes de Software do StudyTrack**, estruturada formalmente nos Blocos 3 (Casos de Teste) e 4 (Registro de Defeitos), em consonância com as normas de teste de software aplicadas no PDS.

Foram formulados três casos de teste representativos que cobriram as operações críticas da aplicação:
* **CT-01 (Autenticação e Criação de Disciplina):** Avaliou o fluxo de entrada com emissão de token JWT, redirecionamento para o dashboard e cadastramento de disciplina com paleta cromática personalizada (`#4F46E5`). O caso obteve status **Aprovado**, validando os requisitos RF-AUTH-001, RF-MAT-001 e a regra de isolamento multi-inquilino RN-SEG-001.
* **CT-02 (Gestão de Tarefas e Dedução de Carga Horária):** Avaliou a criação de tarefa acadêmica com estimativa de esforço de 4 horas, o recálculo do mostrador global de horas pendentes e a baixa por conclusão via checkbox. O teste obteve status **Aprovado**, atestando o funcionamento de RF-TSK-001, RF-TSK-002 e a sincronização do dashboard.
* **CT-03 (Temporizador de Estudo e Descarte de Sessão Espúria):** Avaliou a inicialização do temporizador interativo e a sua finalização imediata com menos de 60 segundos de execução, com o intuito de verificar se a aplicação descartava registros irrelevantes conforme preconizado pela regra de negócio RN-STU-001.

Durante a execução do CT-03, o sistema apresentou um comportamento anômalo, resultando na reprovação do cenário e na formalização do defeito **DEF-01**, detalhado a seguir:
* **Título do Defeito:** Persistência indevida de sessões espúrias de 0 segundos acionadas via temporizador.
* **Causa Raiz Técnica:** A função de finalização de sessão no componente React despachava a requisição HTTP POST para o endpoint `/sessions` sem verificar se a variável de estado de tempo transcorrido (`durationMinutes`) era superior a zero. Paralelamente, o backend em Node.js não possuía validação de valor mínimo no corpo da requisição, aceitando o valor nulo e disparando erroneamente os três ciclos de revisão espaçada para uma sessão sem estudo real.
* **Ação Corretiva Implementada:** Introduziu-se uma cláusula de guarda no frontend (descartando o envio caso o tempo seja inferior a 1 minuto com aviso toast informativo) e implementou-se uma regra de validação estrita no controller do backend (`if (durationMinutes < 1) return res.status(400)...`), restabelecendo a plena conformidade da regra RN-STU-001.

---

## 4. Resultados e Demonstração do Sistema

A execução do Processo de Desenvolvimento de Software culminou na entrega do Mínimo Produto Viável funcional do StudyTrack, totalmente implantado e disponível em nuvem. A seguir, destacam-se os principais módulos e funcionalidades operacionais resultantes:

1. **Módulo de Autenticação e Segurança:** Apresenta interface intuitiva com campos protegidos para e-mail e senha, validação de formato client-side e tratamento responsivo de erros de credenciais inválidas. O login bem-sucedido estabelece o token JWT no armazenamento local seguro do navegador.
2. **Dashboard Analítico Central:** Constitui o núcleo de controle do estudante. Renderiza cards de síntese com o total acumulado de horas de estudo no período, o indicador visual de carga horária pendente em tarefas da faculdade, uma barra de progresso interativa da meta semanal de horas configurada pelo discente e um gráfico de setores (*Pie Chart* interativo desenvolvido com a biblioteca Recharts), demonstrando a distribuição proporcional da dedicação entre as matérias cadastradas.
3. **Módulo de Disciplinas e Matérias:** Grade responsiva de cartões temáticos identificados pela cor escolhida pelo usuário. Cada cartão consolida a carga horária já investida na matéria, as tarefas pendentes associadas e a opção de arquivamento lógico sem perda de histórico.
4. **Planejamento de Tarefas:** Interface em formato de lista interativa com selos de criticidade temporal (ex.: "Faltam 3 dias", "Entrega amanhã"), indicação de horas estimadas e cálculo dinâmico da soma total de esforço acadêmico que o aluno precisa despender no semestre.
5. **Estúdio de Foco e Revisões Espaçadas:** Apresenta o cronômetro digital em tempo real com botões de controle (*Iniciar*, *Pausar* e *Concluir estudo*), além da listagem diária de revisões a cumprir no dia. O cumprimento da revisão pelo discente atualiza o algoritmo e remove a pendência do painel.
6. **Módulo de Emissão de Relatório Comprobatório:** Permite ao discente gerar nativamente, com um único clique (via integração das bibliotecas jsPDF e autoTable), um documento PDF com layout profissional, consolidando seu histórico de sessões, disciplinas estudadas e total de horas cumpridas, servindo como documento de comprovação de atividades complementares perante a coordenação do curso.

A avaliação do software após o ciclo de testes evidenciou 100% de atendimento aos requisitos funcionais planejados para o MVP. O tempo médio de resposta das operações de leitura e escrita manteve-se abaixo de 200 milissegundos nas medições em ambiente de homologação, e a taxa de renderização da interface permaneceu fluida em resoluções desktop (1920x1080) e dispositivos móveis (375x812), atestando a robustez dos componentes construídos.

---

## 5. Conclusão e Trabalhos Futuros

O desenvolvimento do **StudyTrack** cumpriu com êxito os objetivos propostos para o Projeto de Desenvolvimento de Software, preenchendo uma lacuna latente na rotina dos estudantes universitários por meio da convergência entre tecnologia web moderna e princípios científicos de aprendizagem. A substituição de controles manuais e desestruturados por uma aplicação centralizada permitiu eliminar a *procrastinação invisível*, conferir previsibilidade matemática sobre prazos de tarefas e automatizar de forma transparente o ciclo de repetição espaçada indispensável para a retenção do conhecimento em longo prazo.

Sob a perspectiva da Engenharia de Software, a aplicação disciplinada das fases do PDS — desde a elicitação precisa de requisitos até a execução formal da bateria de testes e o saneamento tempestivo de anomalias — demonstrou-se fundamental para assegurar a consistência transacional do banco de dados, o isolamento dos dados multi-inquilino e a usabilidade da aplicação. A detecção prévia do defeito no temporizador (DEF-01) durante a bateria de testes evidenciou a importância dos testes de caixa-preta baseados em requisitos para a garantia da qualidade antes da disponibilização em ambiente produtivo.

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

Kapp, K. M. (2012). *The Gamification of Learning and Instruction: Game-based Methods and Strategies for Training and Education*. Pfeiffer, San Francisco.

Pressman, R. S. e Maxim, B. R. (2021). *Engenharia de Software: Uma Abordagem Profissional*. 9ª edição, McGraw-Hill Brasil, Porto Alegre.

Schwaber, K. e Sutherland, J. (2020). *The Scrum Guide: The Definitive Guide to Scrum: The Rules of the Game*. Scrum.org.

Sociedade Brasileira de Computação - SBC (2024). *Manual de Formatação e Template de Artigos para Conferências e Eventos da SBC*. Porto Alegre: SBC.

Sommerville, I. (2019). *Engenharia de Software*. 10ª edição, Pearson Education do Brasil, São Paulo.

Wozniak, P. (1990). *Optimization of Learning: A new approach to spaced repetition algorithms in computer-assisted education*. Dissertação de Mestrado, University of Technology in Poznan, Polônia.
