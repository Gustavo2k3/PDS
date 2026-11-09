# Bateria de Testes de Software — PDS

**Projeto Avaliado:** Urbanize: Sistema de Gestão Urbana e Solicitações de Serviços Públicos  
**Versão Avaliada:** 3.0 (Terceira Bateria / Homologação Web e Registro de Defeitos)  
**Ambiente:** Web / Produção ([https://urbanize-pds-painelweb.vercel.app/](https://urbanize-pds-painelweb.vercel.app/))  
**Data de Execução:** 04 de novembro de 2026  
**Autores do Sistema Avaliado:** Equipe Urbanize (Samuel Moraes, Kauê Felipe e Köhler Nunes)  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Orientadora Acadêmica:** Professora Dianne Dias Silva  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos de Software (ERS Urbanize v1.0) e Relatório de Testes dos Desenvolvedores (Semana 3)  

---

## 1. APRESENTAÇÃO E OBJETIVOS

Este documento formaliza a execução e os resultados obtidos na **3ª Bateria de Testes de Software do sistema Urbanize (Versão 3.0)**, em estrita conformidade com os regulamentos pedagógicos estabelecidos para o **Bloco 3 (Especificação e Execução)** e **Bloco 4 (Registro de Defeitos)** da disciplina de Prática em Desenvolvimento de Software (PDS).

O objetivo principal desta avaliação consistiu em auditar a aplicação web administrativa do Urbanize sob a perspectiva do perfil de **Administrador**, verificando:
1. **Homologação das Correções da 2ª Bateria:** Avaliação da eficácia dos retestes de cadastro municipal (fechamento de seletor com as 27 UFs válidas brasileiras) e visualização de prioridades na fila operacional.
2. **Avaliação da Usabilidade e Acessibilidade (WCAG 2.1 AA):** Inspeção minuciosa da alternância entre o Modo Claro e o Modo Escuro, investigando problemas de contraste de fontes sobre cartões e comportamento dinâmico de filtros no estado de seleção/hover.
3. **Completude Funcional de CRUD e Integridade Cadastral:** Rastreamento do ciclo de vida das entidades municipais, identificando limitações operacionais na gestão de prefeituras sem vínculos.

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES

### 2.1 Resumo Consolidado dos Casos de Teste

Abaixo apresenta-se o quadro consolidado dos 13 casos de teste executados na versão 3.0 do Urbanize:

| ID do Teste | Requisito / Regra | Título do Cenário de Teste | Status Final | Defeito Vinculado |
| :---: | :---: | :--- | :---: | :---: |
| **CT-01** | RF-001, RF-064 | Autenticação do Administrador e Bloqueio de Campos Vazios | **Aprovado** | — |
| **CT-02** | RF-023, RNF-005 | Reteste de UF Válida: Seletor Fechado com 27 Estados no Cadastro Municipal | **Aprovado** | Resolvido (D-01) |
| **CT-03** | RF-023 | Cadastro Municipal Obrigatório com Preenchimento Integral | **Aprovado** | — |
| **CT-04** | RF-067 | Busca Textual de Municípios por Nome e Estado | **Aprovado** | — |
| **CT-05** | RF-023, RF-067 | Filtro de Prefeituras por Status (Ativos e Inativos) | **Aprovado** | — |
| **CT-06** | RF-023 | Inativação e Reativação de Prefeituras com Modal de Confirmação | **Aprovado** | — |
| **CT-07** | RF-035 | Visualização Georreferenciada de Ocorrências na Tela de Mapa | **Aprovado** | — |
| **CT-08** | RF-028, RF-031 | Atribuição de Executores Responsáveis e Gestão de Secretarias | **Aprovado** | — |
| **CT-09** | RF-028 | Reteste da Prioridade de Execução (Prioridade "Normal" Visível) | **Aprovado** | Resolvido (D-02) |
| **CT-10** | RF-064 | Encerramento Seguro de Sessão Administrativa (Logout) | **Aprovado** | — |
| **CT-11** | RNF-004, RNF-016 | Contraste de Cores em Modo Escuro no Card de Executores Responsáveis | **Reprovado** | **DEF-01** |
| **CT-12** | RNF-004, RNF-016 | Desaparecimento de Texto no Estado Hover do Dropdown de Status (Modo Claro) | **Reprovado** | **DEF-02** |
| **CT-13** | RF-023 | Ausência de Funcionalidade para Excluir Município (CRUD Incompleto) | **Reprovado** | **DEF-03** |

---

### 2.2 Detalhamento dos Casos de Teste Executados

#### CT-01: Autenticação do Administrador e Bloqueio de Campos Vazios
* **Requisitos Associados:** RF-001 (Login) e RF-064 (Autenticação Administrativa).
* **Objetivo:** Verificar a validação de campos obrigatórios no formulário de autenticação e o redirecionamento ao dashboard.
* **Passos para Execução:**
  1. Acessar a tela inicial de login do Urbanize.
  2. Tentar submeter o formulário sem preencher e-mail e senha.
  3. Preencher credenciais de Administrador válidas e entrar.
* **Resultado Esperado:** Bloqueio inicial com mensagens de alerta e posterior autenticação com acesso ao painel de administração.
* **Resultado Obtido:** Bloqueio eficaz para inputs vazios e login realizado com sucesso.
* **Status:** **Aprovado**.

#### CT-02: Reteste de UF Válida: Seletor Fechado com 27 Estados no Cadastro Municipal
* **Requisitos Associados:** RF-023 (Gestão de Municípios) e RNF-005 (Integridade Cadastral).
* **Objetivo:** Homologar a correção do defeito D-01/DEF-04 da 2ª bateria, verificando se o sistema impede a inserção de UFs fictícias (ex: XX ou QQ).
* **Passos para Execução:**
  1. No menu lateral, acessar "Municípios" e clicar em "Cadastrar município".
  2. Inspecionar as opções do campo Estado/UF.
  3. Repetir o procedimento na modalidade de edição de município existente.
* **Resultado Esperado:** O sistema deve oferecer um menu suspenso fechado contendo estritamente as 27 UFs federativas legítimas do Brasil.
* **Resultado Obtido:** Ambas as telas usam seletor fechado com as 27 UFs, sem possibilidade de digitação livre de siglas inexistentes.
* **Status:** **Aprovado** (Defeito da V2.0 Resolvido).

#### CT-03: Cadastro Municipal Obrigatório com Preenchimento Integral
* **Requisitos Associados:** RF-023 (Cadastro de Municípios).
* **Objetivo:** Verificar a persistência de um novo município no banco de dados.
* **Passos para Execução:**
  1. Abrir o modal de cadastro de município.
  2. Informar nome de município válido e selecionar o estado correspondente.
  3. Salvar o registro.
* **Resultado Esperado:** Município gravado com sucesso e exibido na listagem com contadores zerados.
* **Resultado Obtido:** Novo município salvo e listado na grade com sucesso.
* **Status:** **Aprovado**.

#### CT-04: Busca Textual de Municípios por Nome e Estado
* **Requisitos Associados:** RF-067 (Busca e Filtragem).
* **Objetivo:** Validar o mecanismo de pesquisa na listagem de prefeituras.
* **Passos para Execução:**
  1. Digitar o nome de um município na barra de busca (ex: "Goiânia").
  2. Clicar em "Pesquisar".
* **Resultado Esperado:** Listagem filtrada contendo apenas os municípios correspondentes ao termo digitado.
* **Resultado Obtido:** Filtragem precisa exibindo apenas os registros pertinentes.
* **Status:** **Aprovado**.

#### CT-05: Filtro de Prefeituras por Status (Ativos e Inativos)
* **Requisitos Associados:** RF-023 e RF-067.
* **Objetivo:** Verificar a segmentação entre prefeituras ativas e inativadas.
* **Passos para Execução:**
  1. Selecionar o filtro "Inativo" no seletor da listagem.
  2. Observar a atualização da tabela.
* **Resultado Esperado:** Apresentação exclusiva de municípios com tag vermelha "Inativo".
* **Resultado Obtido:** Tabela exibiu apenas os municípios inativos, ocultando os ativos.
* **Status:** **Aprovado**.

#### CT-06: Inativação e Reativação de Prefeituras com Modal de Confirmação
* **Requisitos Associados:** RF-023 (Inativação de Municípios).
* **Objetivo:** Avaliar a alternância de status de operação municipal.
* **Passos para Execução:**
  1. Localizar um município ativo e clicar em "Inativar".
  2. Confirmar a operação no diálogo de confirmação.
  3. Em seguida, clicar no botão verde "Ativar".
* **Resultado Esperado:** Mudança de estado registrada no backend com atualização do badge visual.
* **Resultado Obtido:** Alternância de status realizada com consistência operacional.
* **Status:** **Aprovado**.

#### CT-07: Visualização Georreferenciada de Ocorrências na Tela de Mapa
* **Requisitos Associados:** RF-035 (Mapeamento Georreferenciado).
* **Objetivo:** Avaliar a renderização dos marcadores de chamados no mapa interativo.
* **Passos para Execução:**
  1. Acessar a opção "Mapa" no menu lateral.
  2. Navegar pelo mapa urbano e verificar a dispersão dos pontos de ocorrência.
* **Resultado Esperado:** Carregamento fluido do mapa com marcadores clicáveis indicando a localização dos problemas urbanos.
* **Resultado Obtido:** Mapa interativo carregado com marcadores nos setores mapeados.
* **Status:** **Aprovado**.

#### CT-08: Atribuição de Executores Responsáveis e Gestão de Secretarias
* **Requisitos Associados:** RF-028 (Atribuição de Ordens de Serviço) e RF-031 (Secretarias).
* **Objetivo:** Verificar o detalhamento da solicitação e os dados do executor designado.
* **Passos para Execução:**
  1. Acessar "Solicitações" e abrir o detalhe de um chamado em andamento.
  2. Verificar as seções "Secretaria Responsável" e "Executores responsáveis".
* **Resultado Esperado:** Exibição da secretaria de destino, nome do profissional, e-mail e data de atribuição.
* **Resultado Obtido:** Dados carregados com identificação do executor atribuído pela secretaria de obras.
* **Status:** **Aprovado**.

#### CT-09: Reteste da Prioridade de Execução (Prioridade "Normal" Visível)
* **Requisitos Associados:** RF-028 (Prioridade de Solicitação).
* **Objetivo:** Homologar a resolução do apontamento D-02 da bateria anterior quanto à visualização de prioridades.
* **Passos para Execução:**
  1. Abrir a fila de tarefas do executor.
  2. Verificar a presença e formatação da coluna de prioridade.
* **Resultado Esperado:** Indicação clara do nível de urgência/prioridade (ex: Baixa, Normal, Alta).
* **Resultado Obtido:** Tag "Normal" perfeitamente visível nos chamados.
* **Status:** **Aprovado** (Defeito da V2.0 Resolvido).

#### CT-10: Encerramento Seguro de Sessão Administrativa (Logout)
* **Requisitos Associados:** RF-064 (Gestão de Sessão).
* **Objetivo:** Verificar se a ação de sair expira o token JWT e bloqueia acesso a rotas protegidas.
* **Passos para Execução:**
  1. Clicar no perfil no canto inferior esquerdo e selecionar "Sair".
  2. Tentar retornar à página anterior usando o histórico do navegador.
* **Resultado Esperado:** Redirecionamento compulsório para a tela de login.
* **Resultado Obtido:** Sessão destruída e rotas bloqueadas.
* **Status:** **Aprovado**.

#### CT-11: Contraste de Cores em Modo Escuro no Card de Executores Responsáveis
* **Requisitos Associados:** RNF-004 (Design de Interface) e RNF-016 (Acessibilidade WCAG 2.1 AA).
* **Objetivo:** Avaliar a legibilidade de textos ao alternar para o tema escuro.
* **Passos para Execução:**
  1. Na barra lateral esquerda, acionar o interruptor de Modo Escuro.
  2. Navegar até a tela de detalhe de uma solicitação atribuída a um executor.
  3. Observar a legibilidade dos títulos no card "Executores responsáveis".
* **Resultado Esperado:** As cores de fundo e tipografia devem manter contraste adequado (mínimo de 4,5:1), garantindo que os títulos permaneçam perfeitamente legíveis.
* **Resultado Obtido:** O container do card manteve um fundo gradiente claro/metálico, mas o texto do título ("Executores responsáveis") e do subtítulo foi forçado para a cor branca (`#ffffff`). Isso causou o erro clássico de texto branco sobre fundo claro, tornando a seção praticamente invisível e ilegível.
* **Status:** **Reprovado** (Vinculado ao defeito **DEF-01**).

#### CT-12: Desaparecimento de Texto no Estado Hover do Dropdown de Status (Modo Claro)
* **Requisitos Associados:** RNF-004 (Usabilidade) e RNF-016 (Acessibilidade de Controles).
* **Objetivo:** Avaliar o comportamento dinâmico de foco e seleção no filtro suspenso de Status no tema claro.
* **Passos para Execução:**
  1. Com o sistema no Modo Claro, acessar a tela "Mapa" (ou qualquer tela com filtros superiores).
  2. Clicar no menu suspenso "STATUS" para abrir as opções.
  3. Mover o cursor do mouse sobre as opções da lista ("Recebida", "Em análise", etc.).
  4. Observar o estado hover de cada linha.
* **Resultado Esperado:** Ao passar o mouse sobre a opção, o elemento deve receber destaque com fundo contrastante e tipografia legível.
* **Resultado Obtido:** A opção sob o cursor do mouse altera a cor da fonte para branco sem aplicar um plano de fundo escuro correspondente (o fundo permanece branco). Como consequência, o texto da opção selecionada "desaparece" completamente aos olhos do usuário durante a navegação.
* **Status:** **Reprovado** (Vinculado ao defeito **DEF-02**).

#### CT-13: Ausência de Funcionalidade para Excluir Município (CRUD Incompleto)
* **Requisitos Associados:** RF-023 (Gestão Completa de Municípios).
* **Objetivo:** Avaliar se o Administrador possui controle total do ciclo de vida das prefeituras, incluindo a capacidade de exclusão definitiva de registros de teste ou cadastrados por engano.
* **Passos para Execução:**
  1. Acessar o módulo "Municípios" no menu lateral.
  2. Localizar um município de teste recém-cadastrado, contendo 0 gestores e 0 solicitações vinculadas (ex: `Teste` ou `Qa Urbanize B3 04-11-2026`).
  3. Inspecionar a coluna "Ações" da tabela.
* **Resultado Esperado:** O sistema deve oferecer um botão de exclusão (`[Excluir]`) para prefeituras sem vínculos ativos, permitindo a limpeza da base de dados com confirmação prévia.
* **Resultado Obtido:** A interface disponibiliza apenas as opções `[Editar]` e `[Ativar/Inativar]`. Não existe qualquer mecanismo para remover ou excluir o município, forçando o acúmulo irreversível de prefeituras de teste e lixo cadastral no sistema.
* **Status:** **Reprovado** (Vinculado ao defeito **DEF-03**).

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Em conformidade rigorosa com a Fase 2 da instrução oficial da 3ª Bateria de Testes, formalizam-se abaixo os 3 defeitos detectados e evidenciados visualmente no Urbanize:

### Defeito Detectado: DEF-01

* **Título:** Quebra severa de contraste no Modo Escuro no card de Executores Responsáveis gerando texto branco sobre fundo claro
* **Caso de Teste Relacionado:** CT-11
* **Requisitos Violados:** RNF-004 (Design de Interface) e RNF-016 (Acessibilidade Visual / WCAG 2.1 AA)
* **Passos para Reprodução:**
  1. No painel web do Urbanize, ativar o interruptor de Modo Escuro no menu lateral esquerdo.
  2. Clicar em "Solicitações" e abrir o detalhe de uma solicitação com executor atribuído.
  3. Inspecionar o card central "Executores responsáveis".
* **Resultado Esperado:** No tema escuro, os componentes de card devem adotar fundo escuro com tipografia clara, ou manter fundo claro com tipografia escura, garantindo contraste mínimo de 4,5:1 (WCAG AA).
* **Resultado Obtido:** O card manteve o gradiente metálico esbranquiçado, enquanto a classe de texto forçou a cor branca (`#ffffff`), tornando o título "Executores responsáveis" e o texto de orientação completamente ilegíveis.
* **Evidências do Defeito:**
  * `evidencias/DEF01_modo_escuro_texto_branco_fundo_branco.png`: Card de executores no modo escuro apresentando texto branco camuflado sobre fundo claro.
  * `evidencias/DEF01_modo_claro_referencia_normal.png`: Mesma tela no modo claro servindo de contraprova de legibilidade normal.
* **Severidade:** **Média** (Defeito visual e de acessibilidade que prejudica a experiência do usuário).
* **Prioridade:** **Alta** (Urgente para adequação às normas de acessibilidade e consistência de temas).
* **Status:** **Aberto**

---

### Defeito Detectado: DEF-02

* **Título:** Desaparecimento do texto das opções de filtro no estado hover no Modo Claro por ausência de contraste
* **Caso de Teste Relacionado:** CT-12
* **Requisitos Violados:** RNF-004 (Usabilidade) e RNF-016 (Acessibilidade de Controles Interativos)
* **Passos para Reprodução:**
  1. Com o sistema configurado no Modo Claro, acessar a tela "Mapa" na barra lateral.
  2. Clicar sobre o dropdown de seleção "STATUS".
  3. Passar o ponteiro do mouse sobre as opções da lista suspensa.
  4. Observar a opção sob o cursor do mouse.
* **Resultado Esperado:** A opção em hover deve manter alto contraste com o fundo (ex: fundo verde com letras brancas, ou fundo cinza claro com letras escuras), permitindo a leitura contínua.
* **Resultado Obtido:** O texto da opção sob hover assume a cor branca sobre o fundo que permanece branco, criando um "vazio" na lista e fazendo com que a opção selecionada desapareça visualmente para o operador.
* **Evidência do Defeito:**
  * `evidencias/DEF02_hover_filtro_status_texto_some.png`: Dropdown de Status exibindo uma lacuna vazia no ponto em que o mouse passa sobre a opção.
* **Severidade:** **Média** (Falha de usabilidade em componente central de navegação e filtragem).
* **Prioridade:** **Média** (Ajuste em regras de pseudo-classes CSS `:hover` / `:focus`).
* **Status:** **Aberto**

---

### Defeito Detectado: DEF-03

* **Título:** Ausência de funcionalidade de exclusão de prefeituras gerando incompletude de CRUD e acúmulo de lixo cadastral
* **Caso de Teste Relacionado:** CT-13
* **Requisitos Violados:** RF-023 (Gestão de Municípios) e RNF-005 (Integridade da Base de Dados)
* **Passos para Reprodução:**
  1. Acessar o módulo "Municípios" no menu administrativo.
  2. Localizar um município cadastrado para fins de teste ou homologação (ex: `Teste` ou `Qa Urbanize B3 04-11-2026`).
  3. Verificar as ações disponíveis na última coluna da tabela.
* **Resultado Esperado:** Para municípios que não possuem gestores ou chamados vinculados (contadores zerados), o sistema deve oferecer um botão de exclusão (`[Excluir]`) para permitir a limpeza da base cadastral.
* **Resultado Obtido:** A tabela oferece exclusivamente os botões `[Editar]` e `[Ativar/Inativar]`. É impossível apagar um município cadastrado incorretamente, mesmo sem dados operacionais vinculados.
* **Evidência do Defeito:**
  * `evidencias/DEF03_ausencia_exclusao_municipio_crud_incompleto.png`: Listagem de municípios comprovando a inexistência do botão Excluir na coluna Ações.
* **Severidade:** **Média** (Incompletude funcional no ciclo de vida de entidades administrativas).
* **Prioridade:** **Média** (Requer implementação de endpoint de remoção com validação de dependências).
* **Status:** **Aberto**

---

## 4. INDICADORES DE QUALIDADE E CONFORMIDADE (ISTQB & ISO/IEC 25010)

### 4.1 Métricas de Execução da 3ª Bateria
* **Total de Casos de Teste Mapeados e Executados:** 13
* **Casos de Teste Aprovados:** 10 (76,92%)
* **Casos de Teste Reprovados:** 3 (23,08%)
* **Casos de Teste Bloqueados:** 0 (0,00%)
* **Total de Defeitos Críticos Registrados:** 3 (DEF-01, DEF-02 e DEF-03)

### 4.2 Avaliação segundo as Dimensões da ISO/IEC 25010
| Característica de Qualidade | Grau de Maturidade | Análise Técnica e Diagnóstico |
| :--- | :---: | :--- |
| **Adequação Funcional** | **Bom** | O reteste de UF válida (D-01) foi homologado com sucesso; contudo, a falta da operação de exclusão em municípios (DEF-03) deixa o CRUD incompleto. |
| **Usabilidade & Acessibilidade** | **Atenção** | A interface possui design moderno, mas viola preceitos fundamentais de contraste da WCAG 2.1 AA tanto no tema escuro (DEF-01) quanto no tema claro (DEF-02). |
| **Confiabilidade & Integridade** | **Bom** | A gestão de sessões, rotas geográficas e vinculação de secretarias e executores operam com boa estabilidade e rapidez. |
| **Eficiência de Desempenho** | **Excelente** | O painel web publicado na Vercel apresenta tempos de carregamento ágeis e transições rápidas no mapa interativo. |

### 4.3 Parecer Técnico e Recomendações Finais
O sistema **Urbanize** demonstrou evolução perceptível em relação à bateria anterior, com destaque para a resolução definitiva da inconsistência de UFs no cadastro municipal.

Para a próxima rodada evolutiva (v3.1), recomenda-se prioritariamente:
1. **Padronização de Folhas de Estilo (CSS):** Auditar todos os componentes nos dois temas, garantindo que o Modo Escuro utilize fundos escuros sob tipografias claras e que o estado `:hover` dos dropdowns mantenha contraste adequado.
2. **Ciclo Completo de Municípios:** Adicionar o botão e o endpoint de exclusão de prefeituras sem vínculos ativos.
