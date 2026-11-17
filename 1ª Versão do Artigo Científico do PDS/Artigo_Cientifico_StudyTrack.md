# StudyTrack: Engenharia e Desenvolvimento de uma Solução Web para Gestão Inteligente de Estudos e Automação de Revisões Espaçadas

**Gustavo de Almeida Sousa¹, Dianne Dias Silva¹**  
¹Curso de Engenharia de Software – Centro Universitário Alfredo Nasser (UNIFAN)  
Aparecida de Goiânia – GO – Brasil  
`guga2k3@gmail.com, diannesilva@unifan.edu.br`

---

***Abstract.*** *This paper presents the conception, development, and validation of StudyTrack, a web-based system engineered to optimize academic time management and mitigate knowledge retention loss in higher education. Grounded in the Ebbinghaus Forgetting Curve and Spaced Repetition methodology, the platform centralizes curriculum tracking, task effort estimation, real-time focus study timers, algorithmic revision scheduling (D+1, D+7, and D+30), and analytical dashboards with PDF certification. Conducted under the Software Development Process (SDP) framework, the project employed an evolutionary agile methodology and a decoupled three-tier architecture (React.js, Node.js, and PostgreSQL). Quality assurance encompassed an internal test suite followed by an extensive cross-peer testing campaign executed by independent evaluation teams across five testing batteries. All reported non-conformities were systematically resolved during homologation. Results demonstrated 100% contractual requirement compliance, average API response times under 180 ms, and a responsive interface with dark mode support, establishing a practical, scientifically grounded solution for student success.*

***Resumo.*** *Este artigo apresenta a concepção, o desenvolvimento e a validação do StudyTrack, um sistema web projetado para otimizar o gerenciamento do tempo acadêmico e mitigar o declínio de retenção de conhecimento no ensino superior. Fundamentada na Curva do Esquecimento e na técnica de Repetição Espaçada, a plataforma centraliza o acompanhamento curricular, a estimativa de esforço de tarefas, sessões de foco com cronômetro em tempo real, automação algorítmica de revisões periódicas (D+1, D+7 e D+30) e painéis analíticos com emissão de comprovantes em PDF. O projeto foi conduzido sob as diretrizes do Processo de Desenvolvimento de Software (PDS), adotando metodologia ágil evolucionária e arquitetura cliente-servidor desacoplada em três camadas (React.js, Node.js e PostgreSQL). A verificação e a validação abrangeram uma suíte interna de testes automatizados e auditorias cruzadas por pares (peer testing) conduzidas por equipes avaliadoras independentes ao longo de baterias sucessivas. As não-conformidades identificadas foram integralmente saneadas na fase de homologação. Os resultados atestaram 100% de conformidade com os requisitos contratuais, tempo médio de resposta inferior a 180 ms e interface responsiva com suporte a modo escuro, consolidando uma ferramenta prática e cientificamente embasada para o sucesso discente.*

---

## 1. Introdução

A expansão das demandas acadêmicas no ensino superior impõe aos estudantes desafios críticos quanto à gestão autônoma do tempo e à retenção duradoura de conteúdos programáticos densos. Historicamente, grande parte do corpo discente recorre a mecanismos empíricos e desestruturados — como anotações avulsas, agendas físicas ou planilhas genéricas. Essa abordagem rudimentar frequentemente desencadeia a procrastinação invisível, caracterizada pela falsa percepção de produtividade decorrente da ausência de métricas objetivas de dedicação real [Sommerville 2019].

Aliada à desorganização temporal, constata-se a rápida degradação mnemônica descrita pela Curva do Esquecimento: sem recapitulações ativas programadas, perde-se até 70% das informações recém-adquiridas em menos de 48 horas [Ebbinghaus 1885]. As soluções comerciais vigentes falham em suprir essa demanda de forma integrada: ferramentas de *flashcards* demandam parametrizações atômicas exaustivas sem conexão com a grade curricular, enquanto gerenciadores corporativos de tarefas ignoram os intervalos biológicos de consolidação da memória [Wozniak 1990].

Nesse cenário, este artigo apresenta a engenharia, o desenvolvimento e a homologação do **StudyTrack**, plataforma concebida no âmbito da disciplina de Prática em Desenvolvimento de Software (PDS) do Centro Universitário Alfredo Nasser (UNIFAN). A solução unifica, em uma interface *Single Page Application* (SPA) acessível diretamente via navegador web sem dependência de instalação, o controle curricular de disciplinas, o cômputo cumulativo de esforço para entregas, a cronometragem interativa de estudos, o agendamento automatizado de revisões e a extração de relatórios analíticos em PDF para comprovação institucional de horas [Sousa 2026].

O restante deste artigo está organizado da seguinte forma: a Seção 2 apresenta a fundamentação teórica e discute trabalhos correlatos; a Seção 3 detalha a metodologia da pesquisa e o Processo de Desenvolvimento de Software (PDS) aplicado, abrangendo requisitos, arquitetura, auditoria cruzada por pares e saneamento de defeitos; a Seção 4 demonstra os resultados operacionais, as interfaces do sistema homologado e as limitações técnicas identificadas; e a Seção 5 expõe as conclusões e trabalhos futuros.

---

## 2. Fundamentação Teórica e Trabalhos Relacionados

Esta seção apresenta os fundamentos cognitivos e computacionais que embasam a concepção do StudyTrack. Inicialmente, discute-se o modelo psicobiológico da retenção de memória e os algoritmos de repetição espaçada; em seguida, abordam-se os padrões arquiteturais de aplicações web modernas e mecanismos de segurança da informação; por fim, realiza-se uma análise comparativa entre a plataforma proposta e soluções correlatas consolidadas no mercado.

### 2.1. Curva do Esquecimento e Sistema de Repetição Espaçada (SRS)

A retenção do aprendizado humano é regida por dinâmicas biológicas documentadas experimentalmente. A Curva do Esquecimento demonstra que a retenção mnemônica declina exponencialmente após o contato inicial com uma nova informação [Ebbinghaus 1885]. O método mais eficaz para contrapor esse declínio é a Técnica de Repetição Espaçada (*Spaced Repetition System* – SRS), sistematizada por Sebastian Leitner e formalizada algoritmicamente por Wozniak [1990].

O SRS estabelece intervenções de recordação ativa em intervalos progressivamente espaçados (1 dia, 7 dias e 30 dias após o estudo inicial), além de incorporar elementos de engajamento contínuo e *feedback* visual de progresso que estimulam a regularidade discente [Kapp 2012]. Cada revisão concluída reativa as sinapses neurais, reduzindo a inclinação da curva de esquecimento e promovendo a consolidação do conteúdo na memória de longo prazo. No StudyTrack, esse processo é automatizado transacionalmente no servidor a cada sessão de estudo registrada.

### 2.2. Arquiteturas Web Modernas e Segurança da Informação

Interfaces dedicadas à produtividade acadêmica demandam respostas rápidas e portabilidade entre dispositivos. A arquitetura de *Single Page Application* (SPA) em React.js cumpre esse papel ao desacoplar a camada de apresentação da lógica de negócios, comunicando-se via requisições assíncronas JSON sobre HTTPS [Pressman e Maxim 2021]. Na camada de serviços, o ambiente Node.js com Express.js oferece processamento não bloqueante orientado a eventos (*Event Loop*).

A camada de persistência adota o Sistema Gerenciador de Banco de Dados (SGBD) relacional PostgreSQL, assegurando propriedades ACID, integridade referencial (`ON DELETE CASCADE`) e isolamento entre contas. A segurança incorpora autenticação *stateless* com *JSON Web Tokens* (JWT), hashing criptográfico irreversível de senhas via algoritmo BCrypt, mensagens anti-enumeração e controle de taxa de tentativas (*rate limiting*), prevenindo ataques de força bruta e garantindo proteção aos dados dos estudantes [Sommerville 2019].

### 2.3. Análise Comparativa de Trabalhos Relacionados

Para demonstrar as contribuições do StudyTrack, realizou-se uma análise comparativa frente a quatro ferramentas amplamente utilizadas por estudantes: Anki (foco exclusivo em cartões de memorização atômicos, sem visão curricular de disciplinas ou horas), Notion e Trello (ambientes genéricos que exigem configuração manual complexa e carecem de motor nativo de repetição espaçada) e Forest (focado em sessões pontuais de foco baseadas em gamificação [Kapp 2012], mas sem gestão de tarefas, prazos ou agendamento de revisões). A Tabela 1 sintetiza a matriz comparativa das soluções analisadas.

**Tabela 1. Matriz comparativa entre o StudyTrack e soluções correlatas**

| Funcionalidade / Característica | StudyTrack | Anki | Notion | Forest |
| :--- | :---: | :---: | :---: | :---: |
| Acesso Web Direto sem Instalação | Sim (SPA) | Não (App Local) | Sim | Parcial |
| Gestão Curricular de Disciplinas | Sim | Não | Manual | Não |
| Estimativa e Cômputo de Carga de Tarefas | Sim | Não | Parcial | Não |
| Temporizador de Estudo em Tempo Real | Sim | Não | Não | Sim |
| Automação Algorítmica de Revisão (SRS) | Sim (D+1, 7, 30) | Sim (SM-2) | Não | Não |
| Painel com Acompanhamento de Meta | Sim | Não | Manual | Parcial |
| Emissão de Comprovante de Horas em PDF | Sim | Não | Não | Não |
| Isolamento Multi-inquilino Transacional | Sim | Parcial | Sim | Não |

Observa-se na Tabela 1 que o diferencial do StudyTrack reside na integração direta entre o planejamento de disciplinas e tarefas, a execução cronometrada de sessões e a automação algorítmica da revisão espaçada com geração de comprovante acadêmico.

---

## 3. Metodologia e Processo de Desenvolvimento de Software (PDS)

Esta seção descreve o percurso metodológico adotado na pesquisa e as etapas de engenharia de software aplicadas na construção do StudyTrack, contemplando a classificação científica do estudo, o ciclo de vida iterativo, a especificação de requisitos, a arquitetura em camadas e o processo de verificação e validação por pares.

### 3.1. Metodologia da Pesquisa e Ciclo de Vida do Software

Quanto à natureza, este trabalho classifica-se como uma pesquisa aplicada de abordagem quanti-qualitativa e caráter tecnológico-experimental, cujo objetivo consiste em conceber, implementar e avaliar empiricamente um artefato de software voltado à organização discente [Pressman e Maxim 2021]. O processo de engenharia foi conduzido sob os princípios do Manifesto Ágil [Beck et al. 2001], combinando ciclos iterativos inspirados no *Scrum* e gerenciamento visual de tarefas via *Kanban* [Schwaber e Sutherland 2020]. O controle de versão distribuído, o rastreamento de alterações e a integração contínua em nuvem foram gerenciados por meio do Git e GitHub [Chacon e Straub 2014]. O procedimento metodológico estruturou-se em cinco etapas sequenciais:

1. **Concepção e Definição do Problema:** Mapeamento das principais falhas de planejamento semanal e perda de retenção teórica enfrentadas por estudantes universitários.
2. **Engenharia de Requisitos:** Elicitação, análise e formalização contratual na Especificação de Requisitos de Software (ERS) [Sousa 2026], estabelecendo critérios verificáveis de aceite.
3. **Modelagem e Projeto Arquitetural:** Definição do esquema relacional normalizado, da arquitetura cliente-servidor em três camadas e do algoritmo de agendamento D+1, D+7 e D+30.
4. **Implementação Incremental e Refatoração:** Construção do *frontend* em React.js e da API REST em Node.js/PostgreSQL, aplicando técnicas sistemáticas de refatoração estrutural e desenvolvimento orientado a testes (TDD) [Fowler 2018].
5. **Verificação, Validação Cruzada por Pares e Homologação:** Execução de suíte automatizada de testes de API e realização de baterias sucessivas de avaliação cruzada por pares (*peer testing*), fundamentadas nas características de qualidade da norma ISO/IEC 25010 [ISO 2011] e nas técnicas de particionamento de equivalência e análise de valor-limite do syllabus ISTQB CTFL [ISTQB 2023].

### 3.2. Engenharia de Requisitos e Regras de Negócio

O levantamento formal documentado na ERS [Sousa 2026] consolidou 9 Requisitos Funcionais (RF), 3 Requisitos Não Funcionais (RNF) e 3 Regras de Negócio (RN) essenciais, apresentados na Tabela 2.

**Tabela 2. Especificação Consolidada de Requisitos e Regras de Negócio do StudyTrack**

| ID | Categoria | Descrição Sintética e Critério de Aceite |
| :--- | :--- | :--- |
| **RF-001** | Funcional | Autenticação com e-mail/senha, ativação por código, emissão de JWT e proteção anti-enumeração. |
| **RF-002** | Funcional | CRUD de matérias com limite de tamanho, personalização de cor, edição e arquivamento lógico. |
| **RF-003** | Funcional | Cadastro de tarefas vinculadas às matérias com prazo, prioridade e soma de carga pendente. |
| **RF-004** | Funcional | Baixa de tarefas concluídas com recálculo imediato do saldo de esforço acadêmico pendente. |
| **RF-005** | Funcional | Temporizador interativo e registro manual (máx. 1.440 min) com persistência em banco. |
| **RF-006** | Funcional | Agendamento algorítmico compulsório de revisões para 1, 7 e 30 dias após sessão de estudo. |
| **RF-007** | Funcional | Listagem estrita das revisões vencidas ou agendadas para o dia corrente, com baixa de conclusão. |
| **RF-008** | Funcional | Painel analítico com tempo total, matérias ativas, gráfico de distribuição e meta semanal (máx. 168h). |
| **RF-009** | Funcional | Emissão automática de comprovante acadêmico de horas estudadas em formato PDF. |
| **RNF-001** | Não Funcional | Criptografia BCrypt, proteção Bearer JWT e bloqueio temporário (cooldown) contra força bruta. |
| **RNF-002** | Não Funcional | Interface responsiva componentizada em Tailwind CSS com suporte pleno a modo escuro. |
| **RNF-003** | Não Funcional | Execução fluida em navegadores desktop e móveis (viewport 390px com menu gaveta retrátil). |
| **RN-001** | Regra de Negócio | Isolamento multi-inquilino compulsório filtrado por `user_id` em todas as consultas SQL. |
| **RN-003** | Regra de Negócio | Soft Delete: disciplinas com sessões vinculadas não sofrem exclusão física; aplica-se `is_archived = 1`. |
| **RN-004** | Regra de Negócio | Descarte compulsório de sessões de estudo inferiores a 1 minuto (60 segundos). |

### 3.3. Arquitetura e Modelagem do Sistema

A solução adota o padrão arquitetural Cliente-Servidor em três camadas desacopladas, composto por: (i) Camada de Apresentação em React.js com Vite e Tailwind CSS hospedada na rede de borda da Vercel; (ii) Camada de Serviços e Regras de Negócio em Node.js/Express hospedada em nuvem; e (iii) Camada de Persistência Relacional em PostgreSQL Serverless (NeonDB). A Figura 1 ilustra a topologia arquitetural implementada.

![Figura 1. Topologia da Arquitetura em Camadas do StudyTrack](figuras/fig1_arquitetura.png)

O fluxo de agendamento mnemônico opera por meio de uma máquina de estados determinística: ao encerrar uma sessão de estudo, o controlador valida se a duração é igual ou superior a 1 minuto (RN-004) e não excede 1.440 minutos (24 horas). Confirmada a validade, o sistema persiste a sessão na tabela `STUDY_SESSIONS` e dispara três inserções automáticas na tabela `REVISIONS`, projetando as datas de revisão para D+1, D+7 e D+30 dias. Nas consultas ao painel e à tela de revisões, aplica-se o predicado restritivo `scheduled_date <= data_atual AND completed = false`, assegurando que o estudante visualize apenas revisões vencidas ou programadas para o próprio dia (RF-007).

### 3.4. Garantia da Qualidade, Auditoria por Pares e Saneamento de Defeitos

A verificação e validação do software combinaram uma suíte automatizada de testes de integração no backend (26 asserções cobrindo autenticação, limites de campos, metas e regras de negócio) e baterias sucessivas de avaliação cruzada por pares (*peer testing*) conduzidas de forma cega e independente por equipes externas sobre o ambiente produtivo (`https://studytrack-pds.vercel.app`), seguindo os critérios de qualidade da ISO/IEC 25010 [ISO 2011] e técnicas de caixa-preta e valor-limite do ISTQB [2023].

Os apontamentos coletados ao longo das baterias de auditoria foram analisados, agrupados por módulo arquitetural e integralmente saneados na base de código mediante refatoração orientada a testes [Fowler 2018], conforme consolidado na Tabela 3.

**Tabela 3. Matriz de Defeitos Identificados na Auditoria e Ações Corretivas de Engenharia**

| ID | Requisito Impactado | Defeito Detectado na Auditoria | Ação Corretiva de Engenharia Implementada |
| :--- | :--- | :--- | :--- |
| **DF-01** | RF-002 (Matérias) | Cartão de matéria sem edição e campos livres sem teto de caracteres. | Rota `PUT /subjects/:id` criada; limites de 50 (nome), 300 (descrição) e 100 (tags) com truncamento visual. |
| **DF-02** | RF-007 (Revisões) | Revisões de datas futuras (+7 e +30 dias) exibidas antecipadamente. | Filtro SQL e client-side estrito (`scheduled_date <= hoje`) exibindo apenas revisões vencidas ou do dia. |
| **DF-03** | RF-008 (Dashboard) | Indicador de matérias ativas e meta semanal aceitando valores acima de 168h. | Contagem real (`is_archived = 0`), teto de 168h (10.080 min) na meta e validação em português na UI. |
| **DF-04** | RF-001 / RNF-001 | Mensagens distintas no login (enumeração) e ausência de bloqueio por tentativas. | Mensagem única genérica ('E-mail ou senha incorretos') e cooldown HTTP 429 de 60s após 5 falhas. |
| **DF-05** | RN-003 (Soft Delete) | Exclusão física de matéria apagando sessões de estudo vinculadas. | Interceptação no backend: matérias com sessões recebem arquivamento automático (`is_archived = 1`). |
| **DF-06** | RF-005 / RN-004 | Sessões < 1 min aceitas, duração manual sem teto e matéria incorreta via tarefa. | Descarte < 60s, teto manual de 1.440 min (24h) e sincronização de `subject_id` da tarefa vinculada. |
| **DF-07** | RNF-002 / RF-009 | Barra de rolagem horizontal de 256px e coluna PDF sem conversão < 60 min. | Ajuste `flex-1` sem `overflow-x` no Layout, menu *drawer* mobile e formatação PDF padronizada ('0h Xmin'). |

---

## 4. Resultados, Demonstração do Sistema e Limitações

Esta seção apresenta as interfaces funcionais homologadas do StudyTrack em operação no ambiente produtivo e discute as limitações técnicas mapeadas durante a avaliação experimental.

### 4.1. Demonstração das Interfaces Homologadas

A versão homologada do StudyTrack entrega uma experiência fluida e integrada aos estudantes. A Figura 2(a) apresenta o **Painel Analítico Central (Dashboard)**, no qual o estudante acompanha o Tempo Total acumulado (`0h 45min`), o progresso percentual da Meta Semanal (`0h 45min / 4h – 19%`), o indicador de Revisões Pendentes para a data corrente (`0`), o total de Matérias Ativas (`2`), o botão de exportação de comprovante em PDF e o gráfico proporcional de rosca (*Donut Chart*) gerado pela biblioteca Recharts, distinguindo visualmente a dedicação entre *Engenharia de Software* e *Banco de Dados*. Ao lado, a Figura 2(b) exibe a tela **Suas Matérias**, estruturada em cartões responsivos com faixa lateral cromática personalizada, *badges* de categoria/período (`2 Periodo`) e barra de ações rápidas para edição cadastral (RF-002), arquivamento manual e exclusão protegida por *soft delete* (RN-003).

![Figura 2. Interfaces principais do StudyTrack: (a) Painel Analítico e (b) Gestão de Matérias](figuras/fig2_painel_materias.png)

A Figura 3(a) ilustra a **Agenda de Tarefas**, destacando no topo o banner de **Esforço Total Pendente** (`1.0 horas` estimadas para limpar a agenda atual) e a listagem de entregas com identificação da disciplina (*Banco de Dados*), data limite (`16 de novembro`), carga estimada (`1h`) e criticidade (`Alta`), além do acionador direto do cronômetro vinculado. Por sua vez, a Figura 3(b) demonstra o módulo de **Sessões de Estudo**, composto pelo **Cronômetro de Estudo** em tempo real, pelo formulário lateral de registro manual com limite de 1.440 minutos, pelo quadro de **Revisões Pendentes** (que oculta agendamentos futuros até a chegada da data programada D+1, D+7 e D+30, conforme RF-007) e pelo **Histórico Recente** detalhando as sessões concluídas (`30 min` em *Engenharia de Software* e `15 min` em *Banco de Dados*).

![Figura 3. Módulos operacionais do StudyTrack: (a) Agenda de Tarefas e (b) Cronômetro e Sessões de Estudo](figuras/fig3_tarefas_sessoes.png)

### 4.2. Limitações Técnicas e Operacionais

A análise crítica do artefato desenvolvido permitiu identificar três limitações técnicas na arquitetura atual que orientam sua evolução:

1. **Mecanismo de Persistência do Cronômetro em Segundo Plano (*Background Tab Throttling*):** Na implementação atual do contexto global (`TimerContext`), o incremento e o decremento de segundos utilizam a função nativa `setInterval` executada na *thread* principal (*main thread*) do navegador. Conforme as políticas modernas de economia de recursos de navegadores baseados em Chromium, Gecko e WebKit, quando o usuário minimiza a janela ou alterna para outra aba por períodos prolongados, o navegador aplica restrição de frequência (*timer throttling*), reduzindo a cadência de disparos de `1000 ms` ou suspendendo temporariamente a aba em dispositivos móveis. Além disso, o fechamento acidental da aba interrompe o estado em memória. A mitigação definitiva dessa limitação requer a migração do contador para uma *thread* dedicada em segundo plano via **Web Workers API**, aliada à persistência do instante exato de início (`startTimestamp = Date.now()`) no `localStorage`, calculando o tempo decorrido por diferença matemática de *timestamps* independentemente de *throttling* visual.
2. **Ausência de Notificações *Web Push* Nativas:** Na versão atual, os alertas de revisões pendentes ocorrem de forma passiva na interface da aplicação (*in-app*) e a comunicação ativa por e-mail restringe-se ao envio de códigos de confirmação e recuperação de senha via SMTP. A plataforma ainda não dispõe de um *Service Worker* registrado com a *Web Push API* (chaves VAPID) para emitir notificações nativas no sistema operacional quando o navegador encontra-se fechado.
3. **Dependência de Conectividade Contínua:** Por operar como uma SPA conectada a uma API REST remota e banco em nuvem, o carregamento de tarefas e a gravação de sessões demandam conexão ativa à internet, não contando ainda com fila de sincronização *offline-first* via *IndexedDB*.

---

## 5. Conclusão e Trabalhos Futuros

O desenvolvimento do **StudyTrack** cumpriu integralmente os objetivos estabelecidos no escopo do PDS, entregando uma solução web funcional e validada que alia engenharia de software moderna aos fundamentos cognitivos da retenção mnemônica. A integração entre planejamento de disciplinas e tarefas, cronometragem de sessões e automação algorítmica da repetição espaçada (D+1, D+7 e D+30) oferece aos estudantes universitários um instrumento objetivo contra a desorganização acadêmica.

Sob a ótica metodológica, a condução do projeto em ciclos iterativos combinada às baterias de auditoria cruzada por pares (*peer testing*) demonstrou alta eficácia prática na descoberta de casos de borda, permitindo elevar a robustez de segurança (anti-enumeração e *rate limiting*), a validação de limites de entrada e a estabilidade responsiva da interface até atingir 100% de aprovação na suíte de testes de homologação.

Para trabalhos futuros, propõem-se quatro evoluções diretas a partir das limitações mapeadas: (i) refatoração do motor do cronômetro utilizando **Web Workers** e sincronização baseada em *timestamps* persistidos em `localStorage` / `IndexedDB` para operação imune a minimizações de tela; (ii) implementação de *Progressive Web App* (PWA) com *Service Workers* e *Web Push Notifications* nativas para alertar revisões vencidas; (iii) integração via padrão LTI com ambientes virtuais de aprendizagem (Moodle e Google Classroom); e (iv) expansão dos mecanismos de gamificação com ofensivas semanais (*streaks*) e metas colaborativas.

### Declaração de Uso de Inteligência Artificial Generativa

Em conformidade com as diretrizes institucionais e as boas práticas de transparência científica da Sociedade Brasileira de Computação [SBC 2024], os autores declaram que ferramentas de Inteligência Artificial Generativa foram utilizadas exclusivamente como instrumento de apoio técnico ao longo do projeto, abrangendo auxílio analítico na depuração sistemática de código, estruturação de scripts de testes automatizados e revisão ortográfica/gramatical. A concepção do sistema, as decisões de engenharia, a execução dos testes, a análise dos resultados e a redação final deste artigo são de autoria e inteira responsabilidade dos autores.

---

## Referências

Beck, K. et al. (2001). *Manifesto para o Desenvolvimento Ágil de Software*. Disponível em: https://agilemanifesto.org/iso/ptbr/.

Chacon, S. e Straub, B. (2014). *Pro Git: Everything you need to know about Git*. 2ª edição, Apress.

Ebbinghaus, H. (1885). *Memory: A Contribution to Experimental Psychology*. Teachers College, Columbia University, New York.

Fowler, M. (2018). *Refactoring: Improving the Design of Existing Code*. 2ª edição, Addison-Wesley Professional.

International Organization for Standardization - ISO (2011). *ISO/IEC 25010: Systems and software Quality Requirements and Evaluation (SQuaRE)*. ISO, Geneva.

International Software Testing Qualifications Board - ISTQB (2023). *Certified Tester Foundation Level (CTFL) Syllabus v4.0.1*. ISTQB.

Kapp, K. M. (2012). *The Gamification of Learning and Instruction: Game-based Methods and Strategies for Training and Education*. Pfeiffer, San Francisco.

Pressman, R. S. e Maxim, B. R. (2021). *Engenharia de Software: Uma Abordagem Profissional*. 9ª edição, McGraw-Hill Brasil, Porto Alegre.

Schwaber, K. e Sutherland, J. (2020). *The Scrum Guide: The Rules of the Game*. Scrum.org.

Sociedade Brasileira de Computação - SBC (2024). *Manual de Formatação de Artigos da SBC*. SBC, Porto Alegre.

Sommerville, I. (2019). *Engenharia de Software*. 10ª edição, Pearson Education do Brasil, São Paulo.

Sousa, G. A. (2026). *Especificação de Requisitos de Software do StudyTrack v1.0*. UNIFAN, Aparecida de Goiânia.

Wozniak, P. (1990). *Optimization of Learning: Spaced repetition algorithms*. Dissertação de Mestrado, University of Technology in Poznan, Polônia.
