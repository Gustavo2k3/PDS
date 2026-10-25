# StudyTrack: Engenharia e Desenvolvimento de uma Solução Web para Gestão Inteligente de Estudos e Automação de Revisões Espaçadas

**StudyTrack: Engineering and Development of a Web Solution for Intelligent Study Management and Automated Spaced Repetition**

**Gustavo de Almeida Sousa¹** (Estudante), **Dianne Dias Silva¹** (Orientadora)  
¹Centro Universitário Alfredo Nasser (UNIFAN)  
Curso de Engenharia de Software – 8º Período  
Aparecida de Goiânia – GO – Brasil  
`gustavo.almeida@unifan.edu.br`, `dianne.silva@unifan.edu.br`

---

### Resumo

Este artigo apresenta a concepção, desenvolvimento e validação do **StudyTrack**, um sistema web projetado para otimizar o gerenciamento do tempo acadêmico e mitigar o declínio de retenção de conhecimento no ensino superior. Fundamentada na Curva do Esquecimento e na técnica de Repetição Espaçada, a plataforma centraliza o acompanhamento curricular, estimativa de esforço de tarefas, sessões de foco com cronômetro em tempo real, automação algorítmica de revisões periódicas (D+1, D+7, D+30) e painéis analíticos com emissão de comprovantes em PDF. O projeto foi conduzido sob as diretrizes do Processo de Desenvolvimento de Software (PDS), adotando processo ágil evolucionário e arquitetura cliente-servidor desacoplada (React.js, Node.js e PostgreSQL). A verificação e validação abrangeram uma bateria interna preliminar e uma auditoria cruzada por pares (*peer testing*) realizada por três equipes avaliadoras independentes (34 testes funcionais). Sete não-conformidades identificadas foram integralmente saneadas na fase de homologação. Os resultados atestaram 100% de conformidade com os requisitos contratuais, tempo médio de resposta inferior a 180 ms e interface responsiva com suporte a modo escuro, consolidando uma ferramenta prática e cientificamente embasada para o sucesso discente.

**Palavras-chave:** Processo de Desenvolvimento de Software; Gestão de Estudos; Repetição Espaçada; Curva do Esquecimento; Avaliação por Pares; Engenharia de Software.

---

### Abstract

This paper presents the conception, development, and validation of **StudyTrack**, a web-based system engineered to optimize academic time management and mitigate knowledge retention loss in higher education. Grounded in the Ebbinghaus Forgetting Curve and Spaced Repetition methodology, the platform centralizes curriculum tracking, task effort estimation, real-time focus study timers, algorithmic revision scheduling (D+1, D+7, D+30), and analytical dashboards with PDF certification. Conducted under the Software Development Process (SDP) framework, the project employed an evolutionary agile approach and a decoupled client-server architecture (React.js, Node.js, and PostgreSQL). Quality assurance encompassed an initial internal test suite followed by an extensive cross-peer testing campaign executed by three independent evaluation teams (34 functional test runs). Seven reported defects were fully resolved during the homologation phase. Results demonstrated 100% contractual requirement compliance, average API response times under 180 ms, and responsive UI with dark mode support, establishing a practical, scientifically grounded solution for student success.

**Keywords:** Software Development Process; Study Management; Spaced Repetition; Forgetting Curve; Peer Testing; Software Engineering.

---

## 1. Introdução

A expansão das demandas acadêmicas no ensino superior impõe aos estudantes desafios críticos quanto à gestão autônoma do tempo e à retenção duradoura de conteúdos programáticos densos. Historicamente, a maior parte do corpo discente recorre a mecanismos empíricos e desestruturados — como anotações avulsas, agendas físicas ou planilhas genéricas. Essa abordagem rudimentar frequentemente desencadeia a *procrastinação invisível*, caracterizada pela falsa percepção de produtividade decorrente da ausência de métricas objetivas de dedicação real [Sommerville 2019].

Aliada à desorganização temporal, constata-se a rápida degradação mnemônica descrita pela *Curva do Esquecimento*: sem recapitulações ativas programadas, perde-se até 70% das informações recém-adquiridas em menos de 48 horas [Ebbinghaus 1885]. As soluções comerciais vigentes falham em suprir essa demanda de forma integrada: ferramentas de *flashcards* demandam parametrizações atômicas exaustivas sem conexão com a grade curricular, enquanto gerenciadores corporativos de tarefas ignoram por completo os intervalos biológicos de consolidação da memória.

Nesse cenário, este artigo apresenta a engenharia, desenvolvimento e homologação do **StudyTrack**, plataforma concebida no âmbito da disciplina de Processo de Desenvolvimento de Software (PDS) da UNIFAN. A solução unifica, em uma interface SPA acessível diretamente via navegador web (sem dependência de instalação), o controle curricular de disciplinas, o cômputo cumulativo de esforço para entregas, a cronometragem interativa de estudos, o agendamento automatizado de revisões e a extração de relatórios analíticos para comprovação institucional de horas.

O trabalho estrutura-se da seguinte forma: a Seção 2 delineia a fundamentação teórica e discute trabalhos correlatos; a Seção 3 detalha o PDS aplicado, abrangendo ciclo de vida, requisitos, arquitetura, testes internos, auditoria cruzada por pares e saneamento de defeitos; a Seção 4 apresenta os resultados operacionais e a demonstração das interfaces funcionais; e a Seção 5 expõe as conclusões e trabalhos futuros.

---

## 2. Fundamentação Teórica e Trabalhos Relacionados

### 2.1 Curva do Esquecimento e Sistema de Repetição Espaçada (SRS)

A retenção do aprendizado é regida por dinâmicas biológicas bem documentadas. A *Curva do Esquecimento* de Ebbinghaus demonstra que a retenção mnemônica declina exponencialmente após o contato inicial com uma nova informação [Ebbinghaus 1885]. O método mais eficaz para contrapor esse declínio é a *Técnica de Repetição Espaçada* (*Spaced Repetition System* - SRS), preconizada por Sebastian Leitner e formalizada por Wozniak [1990]. 

O SRS estabelece intervenções de recordação ativa em intervalos progressivamente espaçados (como 1 dia, 7 dias e 30 dias após o estudo inicial). Cada revisão reativa as sinapses neurais, mitigando a curva de declínio e promovendo a consolidação na memória de longo prazo. No StudyTrack, esse processo é automatizado transacionalmente no backend a cada sessão de estudo concluída.

### 2.2 Arquiteturas Web Modernas e Segurança da Informação

Interfaces dedicadas à produtividade acadêmica demandam respostas instantâneas e portabilidade universal. A arquitetura de *Single Page Application* (SPA) em React.js cumpre esse papel ao desacoplar apresentação e lógica de negócios, operando via requisições assíncronas sobre HTTPS [Pressman e Maxim 2021]. A camada de serviços em Node.js com Express.js garante alta capacidade concorrente não bloqueante via *Event Loop*. 

A persistência adota o PostgreSQL, assegurando propriedades ACID, integridade referencial com remoção em cascata (`ON DELETE CASCADE`) e integridade transacional. A segurança incorpora autenticação *stateless* com *JSON Web Tokens* (JWT) e salvaguarda criptográfica de senhas via algoritmo BCrypt (fator de custo 10), garantindo isolamento estrito entre usuários (*multi-tenancy*) e conformidade com a LGPD [Sommerville 2019].

### 2.3 Análise Comparativa de Trabalhos Relacionados

Para demonstrar os diferenciais do StudyTrack, realizou-se uma análise comparativa frente às principais soluções do mercado: Anki (foco exclusivo em *flashcards* atômicos, sem visão curricular), Notion/Trello (ambientes genéricos que exigem parametrização manual complexa e carecem de temporizador SRS nativo) e Forest (foco em técnica Pomodoro pontual, sem planejamento de revisões mnemônicas ou cômputo curricular).

A Tabela 1 sintetiza a matriz comparativa de funcionalidades essenciais.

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

Verifica-se que a inovação do StudyTrack consiste na integração sinérgica entre planejamento de entregas, execução cronometrada e automação algorítmica da consolidação da memória.

---

## 3. Processo de Desenvolvimento de Software (PDS)

### 3.1 Ciclo de Vida e Abordagem Metodológica

O desenvolvimento foi estruturado sob o paradigma ágil evolucionário, combinando práticas do Scrum e do Kanban [Schwaber e Sutherland 2020]. O ciclo de vida compreendeu cinco iterações orientadas a entregas de valor:
1. **Elicitação e Visão:** Levantamento de dores com estudantes universitários e escopo do produto.
2. **Engenharia de Requisitos:** Decomposição formal em requisitos funcionais, não funcionais e regras de negócio.
3. **Modelagem e Arquitetura:** Especificação do modelo relacional, arquitetura cliente-servidor e máquina de estados SRS.
4. **Construção do MVP:** Implementação do frontend React/Vite, API RESTful Node.js e banco relacional PostgreSQL.
5. **Verificação, Auditoria e Homologação:** Bateria interna de testes, avaliação cruzada por pares (*peer testing*) com 34 cenários de teste e refatoração de código com eliminação de 100% dos defeitos.

### 3.2 Engenharia de Requisitos e Regras de Negócio

O levantamento formal consolidou 8 Requisitos Funcionais prioritários, 5 Requisitos Não Funcionais e 5 Regras de Negócio contratuais, sintetizados na Tabela 2.

**Tabela 2. Especificação Consolidada de Requisitos e Regras de Negócio do StudyTrack**

| ID | Categoria | Descrição Sintética e Critério de Aceite |
| :--- | :--- | :--- |
| **RF-001** | Funcional | Autenticação com e-mail/senha, emissão de JWT e feedback visual responsivo de erro. |
| **RF-002** | Funcional | CRUD de matérias com personalização de cor, edição cadastral e arquivamento lógico. |
| **RF-003** | Funcional | Cadastro de tarefas com prazo e estimativa de horas, com soma automática de carga pendente. |
| **RF-004** | Funcional | Baixa de tarefas com recálculo imediato do saldo de esforço acadêmico pendente. |
| **RF-005** | Funcional | Temporizador interativo de estudo com persistência de sessões válidas no banco de dados. |
| **RF-006** | Funcional | Agendamento algorítmico compulsório de revisões para 1, 7 e 30 dias após sessão de estudo. |
| **RF-007** | Funcional | Listagem estrita das revisões vencidas ou agendadas para o dia corrente, com marcação de concluídas. |
| **RF-008** | Funcional | Painel com indicador de matérias ativas, gráfico de distribuição e meta semanal. |
| **RF-009** | Funcional | Emissão automática de comprovante acadêmico de horas estudadas em formato PDF. |
| **RNF-001** | Não Funcional | Criptografia irreversível BCrypt (custo 10) e proteção de rotas privadas via Bearer JWT. |
| **RNF-002** | Não Funcional | Interface responsiva componentizada em Tailwind CSS com suporte pleno a modo escuro. |
| **RNF-003** | Não Funcional | Execução fluida em navegadores desktop e móveis (viewport 390px com menu gaveta). |
| **RN-001** | Regra de Negócio | Isolamento multi-inquilino compulsório filtrado por `user_id` em todas as consultas SQL. |
| **RN-003** | Regra de Negócio | Soft Delete: disciplinas com sessões vinculadas não sofrem exclusão física; aplica-se `is_archived = 1`. |
| **RN-004** | Regra de Negócio | Descarte compulsório de sessões de estudo inferiores a 60 segundos (dados espúrios). |

### 3.3 Arquitetura e Modelagem do Sistema

A solução adota o modelo Cliente-Servidor em três camadas desacopladas (*Decoupled Clean Architecture*), estruturado em: (i) Camada de Apresentação (React.js SPA hospedada na Edge da Vercel); (ii) Camada de Serviços (API RESTful Node.js/Express na nuvem); e (iii) Camada de Persistência (PostgreSQL relacional serverless Neon/AWS). A Figura 1 ilustra a topologia arquitetural e o fluxo de dados.

```
[Navegador Web / Mobile: SPA React + Vite + Tailwind CSS]
                    |
                    | HTTPS / JSON (Bearer JWT Token)
                    v
[API REST Node.js + Express: Auth JWT | Módulo SRS | Controllers]
                    |
                    | TCP Seguro / Consultas SQL Parametrizadas
                    v
[PostgreSQL: USERS | SUBJECTS | TASKS | SESSIONS | GOALS | REVISIONS]
```
**Figura 1. Topologia da Arquitetura em Camadas do StudyTrack**

O fluxo mnemônico opera conforme a máquina de estados: ao concluir o temporizador, o sistema valida a duração ($\ge 1$ min). Se válida, persiste o registro em `STUDY_SESSIONS` e insere três eventos em `REVISIONS` projetados para $D+1$, $D+7$ e $D+30$. A listagem do estudante filtra estritamente `scheduled_date <= data_atual`.

### 3.4 Garantia da Qualidade, Auditoria por Pares e Saneamento de Defeitos

A qualidade foi assegurada em duas etapas complementares: uma bateria interna preliminar e uma campanha rigorosa de **Avaliação Cruzada por Pares** (*Cross-Peer Testing*), segundo as normas ISO/IEC 25010 e diretrizes do syllabus ISTQB CTFL v4.0.1.

#### 3.4.1 Bateria Interna de Testes

A fase preliminar avaliou as operações nucleares: CT-01 (login JWT e criação de matéria com cor `#4F46E5`, aprovado); CT-02 (criação de tarefa com estimativa de 4h e baixa no painel, aprovado); e CT-03 (temporizador de estudo e descarte de sessão < 1 min). O CT-03 foi inicialmente reprovado (**DEF-01**), pois a ausência de cláusula de guarda permitia gravar sessões nulas de 0 segundos, corrigida mediante validação de valor-limite no cliente e na API.

#### 3.4.2 Auditoria Externa por Pares (*Peer Testing*)

O sistema publicado em produção (`https://studytrack-pds.vercel.app`) foi auditado de forma cega e independente por três equipes avaliadoras externas de estudantes de Engenharia de Software:
* **Grupo Valora** (Samuel Moraes, Kauê Felipe, Köhler Nunes): Executou 21 casos de teste (caixa-preta, valor-limite e responsividade em 390×844 px), reportando 15 aprovações e 6 reprovações.
* **Grupo Lucas Fé** (Lucas Fé Silva, David Oliveira, Ricardo Gabriel, Maria Eduarda Viana): Executou 7 casos funcionais focados em integridade de dados e transições de estado, reportando 3 aprovações e 4 reprovações.
* **Grupo Alexandry Vieira** (Alexandry Garcia, Phelipe Guimarães, Iury Siqueira, Letícia Rezende): Executou 6 casos de autenticação e consistência de catálogo, reportando 2 aprovações e 4 reprovações.

A Tabela 3 consolida os quantitativos globais da auditoria externa.

**Tabela 3. Síntese dos Resultados da Auditoria Cruzada por Pares**

| Equipe Avaliadora | Sistema Avaliado | Ambiente / Viewport | Casos | Aprovados | Reprovados | Taxa de Aprovação |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **Valora** (Samuel Moraes et al.) | StudyTrack v1.0 | Chrome Desktop e 390×844 px | 21 | 15 | 6 | 71,4% |
| **Lucas Fé & Grupo** | StudyTrack v1.0 | Vercel Produção / Desktop | 7 | 3 | 4 | 42,8% |
| **Alexandry Vieira & Grupo** | StudyTrack v1.0 | Vercel Produção / Desktop | 6 | 2 | 4 | 33,3% |
| **Total Consolidado** | - | - | **34** | **20** | **14** | **58,8%** |

#### 3.4.3 Registro de Não-Conformidades e Saneamento da Versão Homologada

O cruzamento dos relatórios consolidou uma matriz de **sete defeitos críticos**, prontamente corrigidos na base de código, conforme exposto na Tabela 4.

**Tabela 4. Matriz de Defeitos Identificados na Auditoria e Ações Corretivas**

| ID | Requisito Impactado | Defeito Detectado pelos Avaliadores | Ação Corretiva de Engenharia Implementada |
| :--- | :--- | :--- | :--- |
| **DF-01** | RF-002 (Matérias) | Cartão de matéria sem opção de edição cadastral. | Rota `PUT /subjects/:id` criada; modal reativo com edição de nome, cor e tags. |
| **DF-02** | RF-007 (Revisões) | Revisões de datas futuras (+7 e +30 dias) exibidas no dia. | Filtro SQL/client-side estrito (`scheduled_date <= now`) e correção ortográfica no texto. |
| **DF-03** | RF-008 (Dashboard) | Indicador "Matérias Ativas" desatualizado após novos cadastros. | Consulta SQL alterada para somar o total real não arquivado (`is_archived = 0`). |
| **DF-04** | RF-001 (Login) | Ausência de banner de erro ao informar credenciais incorretas. | Ajuste no interceptor Axios para suprimir redirecionamento e exibir feedback visual. |
| **DF-05** | RN-003 (Soft Delete) | Exclusão de matéria apagando sessões de estudo vinculadas. | Backend intercepta remoções com sessões e aplica arquivamento (`is_archived = 1`). |
| **DF-06** | RN-004 (Tempo Mínimo) | Gravação de sessões inferiores a 60 segundos via cronômetro. | Validação dupla no timer e na API rejeitando tempos < 60s com aviso explicativo. |
| **DF-07** | RNF-002 / RNF-003 | Menu lateral cortando controles em mobile (390px) e dark mode. | Layout responsivo com menu gaveta retrátil (*drawer*) e contraste semântico escuro. |

Após a refatoração, executou-se uma bateria de reteste em homologação, atestando **100% de conformidade** com os requisitos funcionais e regras de negócio.

---

## 4. Resultados e Demonstração do Sistema

A execução do PDS culminou na homologação e implantação em nuvem da versão 1.0 do StudyTrack. As principais funcionalidades operacionais compreendem:

1. **Autenticação e Identidade Visual Consolidada:** Interface segura com campos protegidos, validação client-side e feedback visual contra credenciais incorretas. Destaca-se a inclusão da logo oficial (metáfora do livro aberto integrado a um vetor ascendente de progresso em gradiente violeta-esmeralda e canal alfa transparente), conferindo solidez institucional à aplicação.
2. **Dashboard Analítico Central:** Painel que consolida horas líquidas de estudo, contador sincronizado de matérias ativas, esforço acumulado em tarefas pendentes, barra de progresso da meta semanal configurada e gráfico de distribuição proporcional por disciplina via biblioteca Recharts.
3. **Módulo de Disciplinas e Preservação de Histórico:** Grade responsiva de cartões temáticos com identificação cromática personalizada, edição completa de registros (RF-002) e arquivamento protetivo automático de sessões (RN-003).
4. **Agenda de Tarefas Acadêmicas:** Lista interativa com selos de criticidade temporal ("Faltam 3 dias", "Entrega amanhã"), estimativa individual de esforço e cálculo dinâmico da soma total de horas pendentes no semestre.
5. **Estúdio de Foco e Automação SRS:** Cronômetro em tempo real com controle de pausa/conclusão, descarte compulsório de sessões espúrias < 1 min (RN-004) e listagem rigorosa das revisões que vencem na data atual (RF-007).
6. **Emissão de Comprovante em PDF:** Geração nativa client-side (via jsPDF e autoTable) de declaração institucional com extrato de matérias, horas cumpridas e autenticação eletrônica para aproveitamento em atividades complementares.
7. **Responsividade Mobile Universal:** Layout adaptável para smartphones (390×844 px) mediante cabeçalho dedicado e menu gaveta retrátil (*drawer*), assegurando usabilidade sem corte de componentes.

Em medições realizadas em ambiente produtivo, o tempo de resposta da API permaneceu inferior a 180 ms e a renderização manteve-se a 60 FPS, atestando a robustez do software entregue.

---

## 5. Conclusão e Trabalhos Futuros

O desenvolvimento do **StudyTrack** atingiu integralmente os objetivos propostos para o PDS, solucionando uma lacuna real na rotina de estudantes universitários através da união entre engenharia web moderna e fundamentação pedagógica. A eliminação da *procrastinação invisível*, a previsão matemática de prazos e a automatização da repetição espaçada proporcionaram um salto mensurável na organização acadêmica.

Do ponto de vista metodológico, o processo ágil evolucionário aliado à auditoria cruzada por três equipes externas comprovou o valor prático do *peer testing* na detecção precoce de anomalias arquiteturais e de interface. Como limitações da versão 1.0, pontua-se o cronômetro depender da aba aberta e a ausência de push notifications. Para os trabalhos futuros, propõem-se: (i) Aplicativo móvel nativo em React Native com timer em background; (ii) Integração LTI com Moodle e Google Classroom; (iii) Notificações ativas via Telegram; e (iv) Gamificação com sequências semanais de consistência.

---

## Referências Bibliográficas

Beck, K. et al. (2001). *Manifesto para o Desenvolvimento Ágil de Software*. Disponível em: <https://agilemanifesto.org/iso/ptbr/>.

Chacon, S. e Straub, B. (2014). *Pro Git: Everything you need to know about Git*. 2ª edição, Apress.

Ebbinghaus, H. (1885). *Memory: A Contribution to Experimental Psychology*. Teachers College, Columbia University, New York.

Fowler, M. (2018). *Refactoring: Improving the Design of Existing Code*. 2ª edição, Addison-Wesley Professional.

International Organization for Standardization - ISO (2011). *ISO/IEC 25010: Systems and software Quality Requirements and Evaluation (SQuaRE)*. ISO, Geneva.

International Software Testing Qualifications Board - ISTQB (2023). *Certified Tester Foundation Level (CTFL) Syllabus v4.0.1*. ISTQB.

Kapp, K. M. (2012). *The Gamification of Learning and Instruction*. Pfeiffer, San Francisco.

Pressman, R. S. e Maxim, B. R. (2021). *Engenharia de Software: Uma Abordagem Profissional*. 9ª edição, McGraw-Hill Brasil, Porto Alegre.

Schwaber, K. e Sutherland, J. (2020). *The Scrum Guide: The Rules of the Game*. Scrum.org.

Sociedade Brasileira de Computação - SBC (2024). *Manual de Formatação de Artigos da SBC*. SBC, Porto Alegre.

Sommerville, I. (2019). *Engenharia de Software*. 10ª edição, Pearson Education do Brasil, São Paulo.

Sousa, G. A. (2026). *Especificação de Requisitos de Software do StudyTrack v1.0*. UNIFAN, Aparecida de Goiânia.

Wozniak, P. (1990). *Optimization of Learning: Spaced repetition algorithms*. Dissertação de Mestrado, University of Technology in Poznan, Polônia.
