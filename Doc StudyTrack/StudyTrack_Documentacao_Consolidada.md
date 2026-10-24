# StudyTrack: Um Projeto de Gestão Pessoal de Estudos

**Acadêmico(s):** Gustavo de Almeida Sousa  
**Orientadora:** Professora Dianne Dias Silva  
**Disciplina:** Engenharia de Software – 8º Período / Processo de Desenvolvimento de Software (PDS)  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  

---

## 1. Apresentação do Software e Problema Identificado

O **StudyTrack** é um sistema web desenvolvido para o gerenciamento inteligente de tempo de estudo e retenção de conhecimento. Ele permite que o estudante acompanhe suas disciplinas, mensure o esforço necessário para entregar tarefas e utilize cronômetros focados para maximizar sua produtividade. Funciona diretamente pelo navegador, sem nenhuma necessidade de instalação.

O controle de horas de estudo costuma ser feito de forma manual. Esse cenário gera problemas:
* **Procrastinação invisível:** Falta de métricas exatas de aprendizado.
* **A curva do esquecimento:** Matérias estudadas passivamente são esquecidas sem revisões programadas.
* **Acúmulo de prazos:** Falta de visibilidade da carga horária necessária para as demandas da faculdade.

O objetivo do StudyTrack é centralizar a vida acadêmica do usuário, garantindo que o aprendizado seja medido por metas (horas) e cronômetros, e passe por um fluxo automatizado e estruturado de revisões espaçadas.

---

## 2. Escopo do Sistema

O escopo do MVP (Minimum Viable Product) abrange as seguintes divisões funcionais:
* **Módulo de Identidade**: Cadastro, login seguro e controle de sessões via JWT (JSON Web Tokens).
* **Módulo de Disciplinas (Matérias)**: Cadastro, edição, personalização por cores e arquivamento lógico de matérias.
* **Módulo de Planejamento (Tarefas)**: Agenda de tarefas com prioridades, prazos e cálculo de esforço.
* **Módulo de Foco e Execução**: Cronômetro de estudos interativo em tempo real e registro manual.
* **Módulo de Memorização (Revisões)**: Agendamento automático e gestão de revisões espaçadas (ciclos de 1, 7 e 30 dias).
* **Módulo Analítico**: Dashboard contendo estatísticas acumuladas, acompanhamento de meta semanal (Progresso %) e gráficos interativos de pizza.
* **Módulo de Exportação**: Emissão nativa de relatórios e comprovantes de horas de estudo em formato PDF profissional.

**Fora do Escopo:** Integração com plataformas universitárias (Moodle), hospedagem de PDFs didáticos pesados, rede social (foco individual) e notificações ativas em aplicativos terceiros (WhatsApp).

---

## 3. Especificação de Requisitos

### 3.1 Requisitos Funcionais (RF)

| ID | Nome | Descrição |
| :--- | :--- | :--- |
| **RF-AUTH-001** | Login no Sistema | Autenticação com e-mail e senha, retornando token JWT para isolamento de sessão. |
| **RF-MAT-001** | Gerenciar Disciplinas | Cadastro, edição e arquivamento lógico de matérias (Soft Archive). |
| **RF-TSK-001** | Controle e Carga Horária | Criação de tarefas e cálculo do somatório dinâmico de horas pendentes globais. |
| **RF-TSK-002** | Conclusão de Tarefas | Opção para marcar atividades como concluídas, retirando-as do cômputo de esforço. |
| **RF-STU-001** | Registro de Sessão (Tempo Real)| Temporizador interativo na tela com gatilho direto de gravação em banco. |
| **RF-DSH-001** | Painel Analítico (Dashboard) | Exibição do tempo total, meta semanal editável e gráfico de distribuição (Recharts). |
| **RF-REV-001** | Listagem de Revisões | Geração e verificação diária de pendências do algoritmo de repetição espaçada. |
| **RF-PDF-001** | Exportação de PDF | Geração de relatório comprobatório local usando as bibliotecas jsPDF/autoTable. |

### 3.2 Requisitos Não Funcionais (RNF)

| ID | Requisito Não Funcional | Estratégia Técnica de Atendimento |
| :--- | :--- | :--- |
| **RNF01** | Segurança | Hash irreversível com algoritmo BCrypt e proteção de endpoints via middleware JWT. |
| **RNF02** | Usabilidade | Interface moderna (Tailwind CSS), Design Responsivo e botões consistentes. |
| **RNF03** | Portabilidade | Aplicação web SPA utilizável em navegadores desktop/mobile. Internacionalização (pt-BR). |
| **RNF04** | Disponibilidade | Nuvem Serverless: Frontend na **Vercel** e Backend/Banco no ecossistema **Render/Neon(AWS)**. |
| **RNF05** | Consistência de Dados | Modelo estrito em PostgreSQL utilizando Constraints e integridade `ON DELETE CASCADE`. |

---

## 4. Regras de Negócio (RN)

| ID | Nome da Regra | Detalhamento |
| :--- | :--- | :--- |
| **RN-SEG-001** | Isolamento Multi-inquilinato | Filtro SQL obrigatório pelo identificador `user_id` em queries para não expor registros. |
| **RN-SEG-002** | Criptografia Irreversível | Obrigatoriedade de codificação de senha com salt rounds=10 antes do salvamento (`INSERT`). |
| **RN-LRN-001** | Automação de Repetição Espaçada| Finalizar sessão aciona a inserção vinculada em banco de 3 ciclos D+1, D+7, e D+30. |
| **RN-DB-001** | Preservação por Arquivamento | Evitar deleção física (Hard Delete) de matérias em andamento por `is_archived=1`. |
| **RN-STU-001** | Prevenção de Dados Lixos | Sessões registradas via timer com duração inferior a 1 minuto são devidamente canceladas/ignoradas. |

---

## 5. Documento de Arquitetura e Modelagem

### 5.1 Arquitetura Proposta e Tecnologia

O **StudyTrack** adota uma **Decoupled Clean Architecture** (Cliente-Servidor), separando visualização e controle:
* **Frontend (Visual e Lógica Cliente):** React.js, Vite, React Router Dom, Tailwind CSS. Implantação na Vercel (Edge Network).
* **Backend (Serviços e APIs RESTful):** Node.js, Express, jsonwebtoken, pg. Hospedado na Render.
* **Banco de Dados (Persistência):** PostgreSQL Serverless (Neon Tech).

```mermaid
flowchart TD
    A[Navegador Cliente - SPA React] -->|Requisições HTTPS / Axios + Auth Token| B[Servidor Backend - API Express]
    B -->|Transações Seguras SQL| C[Banco de Dados Relacional - PostgreSQL]
```

### 5.2 Modelagem Entidade-Relacionamento (UML Lógico)

O Banco mantém relacionamentos fortes (Foreign Keys) para amarrar os dados à conta individual do usuário, protegendo a arquitetura multilocatária do software.

```mermaid
erDiagram
    USERS ||--o{ SUBJECTS : has
    USERS ||--o{ TASKS : has
    USERS ||--o{ STUDY_SESSIONS : records
    USERS ||--o{ GOALS : defines
    USERS ||--o{ REVISIONS : has

    SUBJECTS ||--o{ TASKS : groups
    SUBJECTS ||--o{ STUDY_SESSIONS : contains
    SUBJECTS ||--o{ REVISIONS : triggers

    USERS {
        int id PK
        string name
        string email UK
        string password
    }
    SUBJECTS {
        int id PK
        int user_id FK
        string name
        string color
        int is_archived
    }
    TASKS {
        int id PK
        int subject_id FK
        string title
        string status
        float estimated_hours
    }
    STUDY_SESSIONS {
        int id PK
        int subject_id FK
        int duration_minutes
        string date
    }
    GOALS {
        int id PK
        int weekly_target_minutes
    }
    REVISIONS {
        int id PK
        int subject_id FK
        string scheduled_date
        boolean completed
    }
```

### 5.3 Máquina de Estados e Processos (Curva de Esquecimento)

Diagrama de transição automatizada do ciclo de estudos, responsável pelo aprendizado científico do usuário:

```mermaid
flowchart TD
    A[Cronômetro Finalizado] --> B[Registra Sessão no Banco]
    B --> C[Backend Identifica Nova Sessão]
    C --> D[Gera Revisão: +1 Dia]
    C --> E[Gera Revisão: +7 Dias]
    C --> F[Gera Revisão: +30 Dias]
    D & E & F --> G{Data Alcançada?}
    G -- Sim --> H[Aviso Pendente no Dashboard]
    G -- Não --> I[Oculto Aguardando Prazos]
```

---

## 6. Protótipos e Desenvolvimento de Interface

O desenvolvimento gráfico das interfaces foi consolidado utilizando práticas avançadas de UI/UX componentizadas, resultando nas seguintes telas principais integradas ao fluxo funcional:

1. **Autenticação:** Telas de *Login* e *Registro* limpas, com resposta a erros de credenciais.
2. **Dashboard de Análise (Home):** O núcleo da plataforma, apresentando o consolidado numérico das horas estudadas, cards editáveis com Barra de Progresso visual da Meta Semanal, alertas pendentes e gráficos interativos (Pizza) com as proporções estudadas do semestre.
3. **Gerenciador de Matérias:** Um *grid responsivo* de cards temáticos que permite arquivar matérias inativas.
4. **Planejamento de Tarefas:** Interface focada em lista (*To-Do*), exibindo selos com status (Ex: "Falta X horas") e cálculo contínuo do peso das entregas totais.
5. **Estúdio de Foco e Revisões:** Integra de forma central um cronômetro e a listagem diária de revisões a realizar para combater a curva de esquecimento.

---

## Conclusão

O **StudyTrack** substitui processos informais e generalistas por um fluxo focado no desempenho e consolidação da memória do estudante. Toda a arquitetura foi desenhada e implantada em nuvem, cumprindo plenamente as disciplinas de processo, projeto e desenvolvimento em Engenharia de Software.
