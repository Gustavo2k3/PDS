# Relatório de Testes de Software — 4ª Bateria (v4.0)

**Sistema Avaliado:** EventCampus: Gestão de Eventos Acadêmicos, Presença via QR Code e Certificados  
**Versão Avaliada:** 4.0 (Quarta Bateria de Testes / Homologação Web e Registro de Defeitos)  
**Ambiente de Teste:** Painel Web Produção ([https://eventcampus-web.onrender.com/](https://eventcampus-web.onrender.com/)) — Render / PostgreSQL  
**Credenciais de Acesso Utilizadas:** `professor@uni.edu.br` *(Perfil Professor / Coordenação)*  
**Data da Execução:** 12 de novembro de 2026  
**Autores do Sistema Avaliado:** Nathalia Lima e equipe EventCampus  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos EventCampus, Relatório da 3ª Bateria (v3.0 - 04/11/2026) e Instrução Normativa PDS Bloco 3 e Bloco 4  

---

## 1. Caracterização do Sistema e Metodologia

O **EventCampus** é um ecossistema multiplataforma acadêmico destinado ao gerenciamento de eventos universitários, controle de inscrições de discentes, validação de presença em tempo real por QR Code dinâmico e geolocalização, além do cômputo e emissão de certificados de horas complementares.

### Objetivos da 4ª Bateria:
1. **Auditoria de Usabilidade e Gestão de Listagens (`RNF-004`):** Verificar a disponibilidade de ordenação de dados em colunas essenciais na tabela principal de eventos (*Meus Eventos*).
2. **Homologação das Regras de Unicidade e Limites Numéricos (`RF-EVT-001`, `RF-EVT-002`):** Testar o comportamento da aplicação frente à criação de eventos homônimos duplicados e auditar a consistência de limites mínimos de título e limites superiores de capacidade/vagas.
3. **Avaliação da Robustez de Segurança e Autenticação (`RF-AUTH-001`, `RNF-001`):** Inspecionar as defesas da aplicação contra ataques automatizados de força bruta e enumeração de credenciais no formulário de login acadêmico.

---

## 2. Bloco 3: Especificação e Execução dos Testes

Abaixo apresenta-se o quadro consolidado dos **7 casos de teste** executados na versão 4.0 pelo perfil Professor (`professor@uni.edu.br`):

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-EVT-003<br>RNF-004 | Na tabela `Meus Eventos`, tentar ordenar eventos clicando nos cabeçalhos `DATA`, `INSCRITOS/VAGAS`, `PRESENTES` e `CARGA`. | Alternar a ordenação entre ordem crescente e decrescente, exibindo indicador visual. | Os cabeçalhos são rótulos de texto estáticos sem ação de ordenação, impedindo classificar eventos por data ou lotação. | **Reprovado** | **DEF-01** *(Novo)* |
| **CT-02** | RF-EVT-001<br>RF-EVT-002<br>RNF-004 | Cadastrar novo evento informando nome idêntico (`Evento02`) ao já existente; cadastrar evento com título `.` e `2.147.483.647` vagas. | Bloquear homônimos ativos, exigir título descritivo (mín. 3 chars) e limitar vagas à capacidade física da sala. | Sistema permitiu cadastrar 2 eventos ativos chamados `Evento02`, além de aceitar o evento `.` com `2.147.483.647` vagas (`INT32_MAX`). | **Reprovado** | **DEF-02** *(Novo)* |
| **CT-03** | RF-AUTH-001<br>RNF-001 | No formulário de login, submeter repetidamente credenciais com senhas incorretas para o e-mail `professor@uni.edu.br`. | Aplicar bloqueio temporário, atraso progressivo (*cooldown*) ou exigir CAPTCHA após tentativas sucessivas falhas. | O sistema apenas exibe *"E-mail ou senha inválidos"* continuamente, sem nenhum mecanismo de proteção contra força bruta. | **Reprovado** | **DEF-03** *(Novo)* |
| **CT-04** | RF-EVT-003 | Alternar entre as abas de filtro na listagem (`Todos 16`, `Ativos 12`, `Rascunhos 0`, `Concluídos 3`, `Encerrados 1`). | Filtrar a tabela de eventos instantaneamente e manter os totalizadores sincronizados. | Filtros aplicados de forma reativa com contagem exata e segmentação íntegra dos eventos. | **Aprovado** | — |
| **CT-05** | RF-EVT-001<br>RNF-004 | **Reteste Sanidade V3 DEF-01:** Verificar visibilidade das colunas da tabela sob eventos com títulos normais/moderados. | Manter todas as 8 colunas visíveis (`Evento`, `Data`, `Vagas`, `Presentes`, `Carga`, `Status`, `Ações`). | Colunas mantêm-se visíveis e alinhadas para os títulos cadastrados *(ressalva: requer contenção estrita contra strings sem espaço)*. | **Aprovado** | — |
| **CT-06** | RF-EVT-004 | Acionamento das ações operacionais de evento ativo (`QR`, `Inscritos`, `Relatório`, menu `...`). | Exibir modais de chamada, lista de discentes e relatórios acadêmicos. | Botões operacionais acessíveis e responsivos na coluna de Ações. | **Aprovado** | — |
| **CT-07** | RF-AUTH-004 | Sessão de usuário autenticado (`Prof. Carlos ...`), verificação de avatar e encerramento de sessão (`Sair da conta`). | Manter sessão segura, dados de perfil preservados e redirecionamento no logout. | Identificação do professor no menu lateral e fluxo de logout operando normalmente. | **Aprovado** | — |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (DEF-01 — Novo na 4ª Bateria)
* **Título:** Ausência de controle de ordenação nos cabeçalhos da tabela "Meus Eventos", impedindo classificação cronológica e por volume de inscritos.
* **Caso de Teste Relacionado:** CT-01
* **Requisitos Violados:** RF-EVT-003 (Listagem de Eventos), RNF-004 (Usabilidade, Operabilidade e Gestão de Dados) e Boas Práticas de UI/UX em painéis acadêmicos.
* **Ambiente de Ocorrência:** Painel Web (`/meus-eventos` — Tabela Principal).
* **Passos para Reprodução:**
  1. Acessar o sistema com a conta de professor (`professor@uni.edu.br`).
  2. Na tela inicial **Meus Eventos**, visualizar a listagem contendo múltiplos eventos cadastrados (16 eventos).
  3. Clicar repetidas vezes sobre os cabeçalhos de coluna **DATA**, **INSCRITOS/VAGAS**, **PRESENTES** ou **CARGA**.
  4. Observar a ausência de resposta visual ou reordenação das linhas.
* **Resultado Esperado:** Os cabeçalhos de coluna devem ser clicáveis e alternar a ordenação dos registros (ascendente / descendente), apresentando ícones visuais indicadores (setas para cima/baixo) e permitindo ao organizador encontrar rapidamente eventos mais próximos, com maior carga horária ou mais lotados.
* **Resultado Obtido:** Os cabeçalhos são elementos puramente estáticos. A tabela é exibida apenas na ordem padrão de inserção, inviabilizando a ordenação de dados à medida que o volume acadêmico se expande.
* **Impacto no Sistema:** Degradação da produtividade e usabilidade para professores e coordenadores que gerenciam dezenas de eventos simultâneos no semestre.
* **Evidência do Defeito:**
  * `evidencias/DEF01_tabela_sem_ordenacao_colunas.png`
* **Severidade:** **Média** (Defeito de usabilidade e navegabilidade na gestão de tabelas).
* **Prioridade:** **Média** (Melhoria importante de frontend na experiência de gestão).
* **Status:** **Aberto** *(Novo achado na V4.0)*

---

### 🔴 Defeito 02 (DEF-02 — Novo na 4ª Bateria)
* **Título:** Sistema permite cadastrar eventos homônimos duplicados com o mesmo nome (`Evento02`), além de aceitar título de 1 caractere (`.`) e vagas no limite de estouro inteiro (`2.147.483.647`).
* **Caso de Teste Relacionado:** CT-02
* **Requisitos Violados:** RF-EVT-001 (Cadastro de Eventos — Unicidade e Identificação Inequívoca), RF-EVT-002 (Validação de Vagas e Capacidade) e RNF-004 (Prevenção de Erros de Usuário e Integridade Cadastral).
* **Ambiente de Ocorrência:** Painel Web — Modal `+ Novo Evento` e Tabela `Meus Eventos` (aba *Ativos*).
* **Passos para Reprodução:**
  1. No painel autenticado, clicar no botão **+ Novo Evento**.
  2. Preencher os campos obrigatórios informando exatamente o título **`Evento02`**, idêntico a um evento ativo já existente. Salvar o evento.
  3. Em seguida, criar outro evento informando no título apenas um ponto (**`.`**) e no campo de vagas o valor **`2147483647`** (`INT32_MAX`). Salvar o evento.
  4. Consultar a aba **Ativos 12** na listagem principal.
* **Resultado Esperado:** O sistema deve validar a unicidade de títulos ativos por organizador para evitar duplicatas ambíguas; impor tamanho mínimo descritivo para o título (ex.: mín. 3 caracteres alfanuméricos); e estabelecer um teto realista para vagas baseado na capacidade de salas físicas (ex.: máx. 5.000 vagas).
* **Resultado Obtido:** O sistema aceitou persistir dois eventos ativos exatamente com o mesmo título (`Evento02`), além de aprovar o evento intitulado `.` com `2.147.483.647 vagas`, gerando poluição cadastral, confusão de discentes no app móvel e risco de corrupção nos certificados emitidos.
* **Impacto no Sistema:** Ambiguidade operacional severa no catálogo público de eventos, insegurança na escolha de eventos pelos estudantes no aplicativo e ausência de sanitização básica de limites numéricos no banco de dados.
* **Evidência do Defeito:**
  * `evidencias/DEF02_eventos_duplicados_mesmo_nome_e_vagas_intmax.png`
* **Severidade:** **Média** (Compromete a rastreabilidade e a consistência cadastral dos eventos acadêmicos).
* **Prioridade:** **Alta** (Necessária para evitar duplicidades e registros absurdos no banco de dados).
* **Status:** **Aberto** *(Novo achado na V4.0)*

---

### 🔴 Defeito 03 (DEF-03 — Novo na 4ª Bateria)
* **Título:** Ausência de mecanismos de proteção contra ataques de força bruta (*Rate Limiting*, *Cooldown*, *CAPTCHA* ou bloqueio temporário) no formulário de login.
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RF-AUTH-001 (Autenticação de Usuários), RNF-001 (Segurança da Informação e Controle de Acesso) e OWASP Top 10 (*A07:2021 — Identification and Authentication Failures*).
* **Ambiente de Ocorrência:** Painel Web — Tela de Autenticação (`/login` — *"Entrar na conta"*).
* **Passos para Reprodução:**
  1. Acessar a tela de login do EventCampus (`/login`).
  2. Informar o e-mail institucional `professor@uni.edu.br`.
  3. Inserir sucessivas senhas inválidas aleatórias e acionar o botão **Entrar** em sequência ininterrupta (> 10 tentativas).
  4. Observar a resposta contínua do sistema.
* **Resultado Esperado:** O sistema deve aplicar políticas de mitigação de força bruta:
  - Após 5 tentativas inválidas consecutivas, aplicar atraso progressivo (*cooldown*) na resposta da API;
  - Exibir desafio visual de verificação (*CAPTCHA* / Cloudflare Turnstile);
  - Ou bloquear temporariamente o IP/conta por 15 minutos, alertando o usuário.
* **Resultado Obtido:** A aplicação permite submissões infinitas de senha incorreta sem impor nenhum mecanismo de barreira, exibindo estaticamente apenas a mensagem *"E-mail ou senha inválidos"*, permitindo enumeração de credenciais sem atrito.
* **Impacto no Sistema:** Vulnerabilidade de alta gravidade que expõe contas de docentes e coordenadores a ataques automatizados de adivinhação de senhas (*dictionary attack* e *credential stuffing*).
* **Evidência do Defeito:**
  * `evidencias/DEF03_login_sem_rate_limiting_captcha_cooldown.png`
* **Severidade:** **Alta** (Vulnerabilidade de segurança de acordo com as normas OWASP e ISO/IEC 27001).
* **Prioridade:** **Alta** (Proteção fundamental de perímetro de acesso institucional).
* **Status:** **Aberto** *(Novo achado na V4.0)*

---

## 4. Indicadores de Qualidade e Conformidade (ISTQB & ISO/IEC 25010)

### 4.1 Métricas de Execução da 4ª Bateria
* **Total de Casos de Teste Mapeados e Executados:** 7
* **Casos de Teste Aprovados:** 4 (57,1%) — `CT-04`, `CT-05`, `CT-06`, `CT-07`
* **Casos de Teste Reprovados:** 3 (42,9%) — `CT-01`, `CT-02`, `CT-03`
* **Casos de Teste Bloqueados:** 0 (0,0%)
* **Total de Defeitos Registrados:** 3 (`DEF-01` de usabilidade de grid, `DEF-02` de unicidade/validação de limites e `DEF-03` de segurança/força bruta)

### 4.2 Análise Comparativa de Evolução (v3.0 vs v4.0)

| Aspecto Auditado | 3ª Bateria (v3.0) | 4ª Bateria (v4.0) | Parecer Evolutivo |
| :--- | :---: | :---: | :--- |
| **Integridade da Grid com Títulos Moderados** | Reprovado (DEF-01 V3 em título longo) | **Aprovado (CT-05)** | Para títulos habituais, todas as 8 colunas e botões de ação mantêm alinhamento íntegro. |
| **Ordenação de Colunas na Tabela** | Não auditado formalmente | **Reprovado (DEF-01)** | Ausência de ordenação por Data, Vagas ou Carga Horária prejudica a usabilidade da grid. |
| **Unicidade de Títulos e Limites Numéricos** | Validou vagas fracionárias/zero | **Reprovado (DEF-02)** | Sistema aceita eventos homônimos duplicados (`Evento02`), título `.` e `2.147.483.647` vagas. |
| **Proteção de Força Bruta no Login** | Não auditado em estresse | **Reprovado (DEF-03)** | Ausência de Rate Limiting, CAPTCHA ou cooldown expõe a rota de autenticação a ataques. |
| **Filtragem por Status e Navegação** | Aprovado | **Aprovado (CT-04)** | Abas de status (`Todos`, `Ativos`, `Concluídos`, `Encerrados`) filtram a base com precisão. |

### 4.3 Parecer Técnico e Recomendações de Engenharia
O **EventCampus** apresenta ótima estabilidade de navegação e filtros rápidos no painel web do professor. Todavia, a 4ª bateria evidenciou lacunas importantes de usabilidade (`DEF-01`), ausência de travas de integridade cadastral e limites de grandeza (`DEF-02`), somadas a uma vulnerabilidade de segurança relevante no formulário de login (`DEF-03`).

Recomenda-se à equipe de desenvolvimento:
1. **Implementar Ordenação Interativa na Tabela (DEF-01):** Adicionar ordenação por clique nos cabeçalhos (`sortKey` e `sortOrder` em React) para ordenar eventos por data de realização, número de vagas e carga horária.
2. **Sanitizar Formulário de Eventos (DEF-02):**
   - Impor restrição de unicidade: `UNIQUE(organizador_id, LOWER(TRIM(titulo)), status = 'ATIVO')`;
   - Validar comprimento mínimo do título: `minLength={3}`;
   - Impor teto de vagas razoável: `max={10000}` ou compatível com a capacidade física do local selecionado.
3. **Mitigar Ataques de Força Bruta no Login (DEF-03):** Implementar middleware de limitação de taxa (ex.: `express-rate-limit` no Node.js ou Upstash Redis), aplicando atraso progressivo e bloqueio temporário após 5 tentativas incorretas por IP/usuário.
