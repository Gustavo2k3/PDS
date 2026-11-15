# Relatório de Testes de Software — 4ª Bateria (v4.0)

**Sistema Avaliado:** NOMADE RUN — Um Projeto de Gestão e Gamificação de Corridas Urbanas  
**Versão Avaliada:** 4.0 (Quarta Bateria de Testes / Homologação Web & Mobile e Registro de Defeitos)  
**Ambiente de Teste:** Expo Web ([http://localhost:8081](http://localhost:8081)) e Modo Demonstração  
**Credenciais de Acesso Utilizadas:** Conta Demo (`voce.demo` / `corredor.demo@nomaderun.app`) — Facção Neon Striders  
**Data da Execução:** 12 de novembro de 2026  
**Autores do Sistema Avaliado:** Gabryel Gomes Bahmad Camapum e Mateus Augusto De Faria Brito  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos ERS NOMADE RUN v1.0, Relatório Oficial da 4ª Bateria (12/11/2026) e Instrução Normativa PDS Bloco 3 e Bloco 4  

---

## 1. Caracterização do Sistema e Metodologia

O **NOMADE RUN** é uma aplicação voltada à prática esportiva de corrida de rua combinada a uma mecânica gamificada de disputa de território urbano baseado no particionamento espacial hexagonal H3, integrando monitoramento métrico (GPS, ritmo, distância), progressão por níveis, sequências semanais (*streaks*) e recursos comunitários de segurança pessoal (Corrida Segura / SOS).

### Objetivos da 4ª Bateria:
1. **Reverificação de Defeitos Críticos da 3ª Bateria:** Reavaliar a persistência da entrada arbitrária no campo *"Cidade natal"* (`RF-002`, `RN-013`, antigo `DEF-01`) e da ausência de máscara/validação no cadastro de contatos de emergência SOS (`RF-024`, antigo `DEF-02`).
2. **Homologação da Navegabilidade e Usabilidade no Mapa Territorial (`RF-007`, `RNF-010`):** Avaliar a tela de detalhe e disputa de zona (*Parque Flamboyant*) e auditar a existência de controles in-app de fechamento e retorno ao mapa.
3. **Validação dos Fluxos Centrais de Perfil e Gamificação:** Conferir a alternância de unidades de distância (km/mi) e a estabilidade da navegação por abas em modo de demonstração.

---

## 2. Bloco 3: Especificação e Execução dos Testes

Abaixo apresenta-se o quadro consolidado dos **7 casos de teste** executados na versão 4.0:

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-002<br>RN-013 | **Reteste V3 DEF-01:** Na tela `Editar perfil`, preencher o campo `Cidade natal` com o termo fictício `teste` e salvar. | Rejeitar cidades fictícias, validar contra base oficial do IBGE e impedir queima indevida da única troca da temporada. | O sistema aceitou salvar `teste` normalmente sem crítica cadastral, corrompendo o agrupamento do placar entre cidades. | **Reprovado** | **DEF-01** *(Persistente)* |
| **CT-02** | RF-024<br>RNF-004 | **Reteste V3 DEF-02:** Em `Contatos de segurança`, cadastrar contato informando número de 19 dígitos (`1111111111111111111`). | Rejeitar sequências fora do padrão E.164 (máx. 15 dígitos), exigir DDD e aplicar máscara telefônica. | O sistema cadastrou o contato `teste` com `1111111111111111111` sem máscara nem validação de integridade. | **Reprovado** | **DEF-02** *(Persistente)* |
| **CT-03** | RF-007<br>RNF-010 | **Reteste DF01 S4:** No mapa, tocar na zona sob ataque *Parque Flamboyant* e tentar retornar à visualização do mapa. | Fornecer botão in-app explícito de retorno (seta de voltar ou "X" de fechar) para voltar ao mapa. | Tela não possui seta, botão de fechar nem barra inferior; o usuário fica preso, só conseguindo voltar pela seta do navegador. | **Reprovado** | **DEF-03** *(Persistente)* |
| **CT-04** | RF-004<br>RN-007 | Executar corrida simulada (10×) no Parque Flamboyant e acompanhar as métricas em tempo real no painel. | Incrementar tempo, distância e ritmo com fluidez e exibir o traçado no mapa. | Simulação executada com sucesso, calculando métricas e registrando parciais corretamente. | **Aprovado** | — |
| **CT-05** | RF-007 | Inspecionar a renderização de territórios hexagonais H3 e facções dominantes na aba `Mapa`. | Renderizar hexágonos coloridos com identificação de facções e alertas de zonas sob ataque. | Mapa exibe hexágonos H3, zonas ativas e barras de disputa (*Neon Striders* vs *Coyotes*) com precisão visual. | **Aprovado** | — |
| **CT-06** | RF-002 | Na tela `Editar perfil`, alternar a configuração de `Unidade de distância` entre km e milhas. | Salvar preferência de exibição métrica e refletir no perfil do corredor. | Alternância entre Quilômetros (km) e Milhas (mi) funcional e persistida no formulário. | **Aprovado** | — |
| **CT-07** | RF-001 | Navegação entre os módulos principais (`Mapa`, `Arena`, `Clube`, `Você`) em modo demonstração. | Preservar estado da sessão do usuário demo (`voce.demo`) sem erros de rota. | Navegação rápida e íntegra com estado local gerenciado no Zustand. | **Aprovado** | — |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (DEF-01 — Persistente da 3ª Bateria)
* **Título:** Entrada de texto livre sem validação geográfica no campo "Cidade natal" corrompendo o Placar entre Cidades da temporada.
* **Caso de Teste Relacionado:** CT-01
* **Requisitos Violados:** RF-002 (Gestão de Perfil), RN-013 (Placar entre Cidades) e RNF-005 (Integridade e Confiabilidade).
* **Ambiente de Ocorrência:** Painel Web / Mobile — Tela `Editar perfil` (Aba *Você*).
* **Passos para Reprodução:**
  1. Acessar o sistema com a conta demo (`voce.demo`).
  2. Navegar até a aba **Você** e acionar a opção **Editar perfil**.
  3. No campo **Cidade natal**, inserir uma cadeia de texto fictícia arbitrária (ex.: `teste`).
  4. Clicar no botão **Salvar alterações**.
* **Resultado Esperado:** O campo deve integrar componente com validação de municípios oficiais (ex.: base do IBGE com UF obrigatória), rejeitando termos fictícios e impedindo que o corredor queime sua única troca da temporada com um registro inválido.
* **Resultado Obtido:** O formulário aceitou salvar o valor `teste` normalmente. Corredores da mesma região que usem grafias divergentes ou termos inválidos são alocados em cidades separadas no banco, fragmentando o quórum mínimo de 20 corredores exigido pela `RN-013` para pontuar na temporada.
* **Impacto no Sistema:** Comprometimento da integridade do ranking competitivo entre cidades e desperdício irreversível da única troca permitida ao corredor na temporada.
* **Evidência do Defeito:**
  * `evidencias/DEF01_cidade_natal_ficticia_sem_validacao.png`
* **Severidade:** **Média** (Corrupção de regra de negócio em mecânica de gamificação territorial).
* **Prioridade:** **Alta** (Defeito persistente pendente de correção desde a 3ª bateria).
* **Status:** **Aberto** *(Persistente desde V3.0)*

---

### 🔴 Defeito 02 (DEF-02 — Persistente da 3ª Bateria)
* **Título:** Cadastro de contato de emergência (SOS) aceitando sequência arbitrária de 19 dígitos sem DDD, código de país e máscara telefônica.
* **Caso de Teste Relacionado:** CT-02
* **Requisitos Violados:** RF-024 (Módulo de Segurança e SOS), RNF-004 (Validação de Entrada) e RNF-005 (Confiabilidade e Segurança Pessoal).
* **Ambiente de Ocorrência:** Painel Web / Mobile — Módulo `Contatos de segurança` (Corrida Segura).
* **Passos para Reprodução:**
  1. Acessar a tela **Contatos de segurança** a partir do perfil do corredor.
  2. Clicar em **Adicionar contato**.
  3. Preencher o nome `teste` e no campo de telefone inserir uma sequência contínua de 19 dígitos (`1111111111111111111`).
  4. Confirmar a inclusão e inspecionar a listagem de contatos.
* **Resultado Esperado:** O formulário deve exigir formato internacional E.164 ou nacional brasileiro (DDD + 9 dígitos), aplicando máscara telefônica automática e rejeitando números fora dos limites e padrões aceitos pelas operadoras de telefonia.
* **Resultado Obtido:** O sistema persistiu o contato `teste` exibindo o número absurdo `1111111111111111111` sem formatação, ao lado dos contatos demo formatados (`+55 62 90000-0001`).
* **Impacto no Sistema:** Em caso de acionamento real do botão de pânico (SOS) durante a corrida noturna, os serviços de SMS e alerta de emergência falharão imediatamente, anulando a proposta de segurança do módulo Corrida Segura.
* **Evidência do Defeito:**
  * `evidencias/DEF02_contato_emergencia_numero_ficticio_19_digitos.png`
* **Severidade:** **Alta** (Falha funcional em funcionalidade crítica de segurança e integridade física).
* **Prioridade:** **Alta** (Correção urgente em rotinas de emergência).
* **Status:** **Aberto** *(Persistente desde V3.0)*

---

### 🔴 Defeito 03 (DEF-03 — Persistente da 4ª Bateria Oficial)
* **Título:** Tela de detalhe e disputa de zona não oferece controle in-app de navegação (voltar/fechar), retendo o usuário e exigindo o botão nativo do navegador.
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RF-007 (Visualização de Territórios) e RNF-010 (Usabilidade, Navegabilidade e Controle do Usuário).
* **Ambiente de Ocorrência:** Painel Web / Mobile — Tela de Detalhe de Zona (*Parque Flamboyant*).
* **Passos para Reprodução:**
  1. Acessar a aba **Mapa** na aplicação.
  2. Tocar sobre qualquer zona hexagonal em disputa (ex.: *Parque Flamboyant — Dos Neon Striders · sob ataque*).
  3. Observar a tela aberta com os botões `Defender esta zona` e `Ver histórico`.
  4. Procurar controles de navegação para fechar a tela e retornar à navegação livre do mapa.
* **Resultado Esperado:** A interface deve renderizar uma seta de retorno no canto superior esquerdo ou um botão "X" de fechar no canto superior direito, garantindo que o corredor possa regressar ao mapa em qualquer plataforma sem atrito.
* **Resultado Obtido:** A tela oculta o cabeçalho de navegação padrão e a barra inferior de abas. O usuário fica **preso** na tela, sendo forçado a utilizar a seta de voltar nativa do navegador para sair — comportamento inaceitável em um app móvel, onde não há botões de navegador (especialmente em iOS ou APKs em tela cheia).
* **Impacto no Sistema:** Quebra severa do fluxo de usabilidade e navegação básica (3ª Heurística de Nielsen — *Controle do Usuário e Liberdade*).
* **Evidência do Defeito:**
  * `evidencias/DEF03_detalhe_zona_sem_botao_voltar_fechar.png`
* **Severidade:** **Média** (Defeito de arquitetura de navegação móvel).
* **Prioridade:** **Média** (Necessária para garantir paridade e navegabilidade no ecossistema mobile).
* **Status:** **Aberto** *(Persistente desde a 1ª bateria oficial)*

---

## 4. Indicadores de Qualidade e Conformidade (ISTQB & ISO/IEC 25010)

### 4.1 Métricas de Execução da 4ª Bateria
* **Total de Casos de Teste Mapeados e Executados:** 7
* **Casos de Teste Aprovados:** 4 (57,1%) — `CT-04`, `CT-05`, `CT-06`, `CT-07`
* **Casos de Teste Reprovados:** 3 (42,9%) — `CT-01`, `CT-02`, `CT-03`
* **Casos de Teste Bloqueados:** 0 (0,0%)
* **Total de Defeitos Registrados:** 3 (`DEF-01` e `DEF-02` persistentes da V3.0; `DEF-03` confirmado a partir do relatório oficial da V4.0)

### 4.2 Análise Comparativa de Evolução (v3.0 vs v4.0)

| Aspecto Auditado | 3ª Bateria (v3.0) | 4ª Bateria (v4.0) | Parecer Evolutivo |
| :--- | :---: | :---: | :--- |
| **Simulação de Corrida e GPS (10×)** | Aprovado | **Aprovado (CT-04)** | Métricas fluidas e registro correto do percurso no Parque Flamboyant. |
| **Mapa e Territórios Hexagonais H3** | Aprovado | **Aprovado (CT-05)** | Camadas visuais por facção e status de disputa renderizados de forma estável. |
| **Configuração de Unidade (km/mi)** | Aprovado | **Aprovado (CT-06)** | Alternância entre quilômetros e milhas funcional no formulário de perfil. |
| **Validação da Cidade Natal (RN-013)** | Reprovado (DEF-01 V3) | **Reprovado (DEF-01)** | **Não corrigido:** campo segue aceitando texto fictício (`teste`) e queimando troca da temporada. |
| **Validação de Telefone no SOS (RF-024)** | Reprovado (DEF-02 V3) | **Reprovado (DEF-02)** | **Não corrigido:** aceitou contato de 19 dígitos (`1111...`) sem máscara nem validação. |
| **Navegação na Tela de Zona (RNF-010)** | Não auditado em campo | **Reprovado (DEF-03)** | **Confirmado:** tela não possui botão in-app de voltar/fechar, prendendo o usuário. |

### 4.3 Parecer Técnico e Recomendações de Engenharia
O **NOMADE RUN** consolida uma excelente proposta de gamificação esportiva e fluidez visual na simulação de corridas e na plotagem de territórios hexagonais H3. Entretanto, a persistência de defeitos cadastrais elementares (`DEF-01` e `DEF-02`) compromete regras centrais da temporada e a eficácia de segurança do botão SOS, aliando-se a uma deficiência estrutural de navegação na tela de zonas (`DEF-03`).

Recomenda-se à equipe de desenvolvimento:
1. **Sanar DEF-01 (Validação de Cidade Natal):** Substituir o input livre por um seletor *autocomplete* conectado à lista oficial de municípios do IBGE com UF obrigatória, exigindo confirmação explícita antes de travar a troca pela temporada.
2. **Sanar DEF-02 (Máscara e Validação de SOS):** Implementar máscara telefônica e validação estrita com `libphonenumber-js` no formulário de contatos de emergência, bloqueando números fictícios ou fora do padrão internacional.
3. **Sanar DEF-03 (Controles de Navegação em Zonas):** Inserir botão de retorno no cabeçalho da tela de detalhe de zona (`<Ionicons name="arrow-back" />` ou botão flutuante de fechar), garantindo autonomia de navegação in-app independente do navegador.
