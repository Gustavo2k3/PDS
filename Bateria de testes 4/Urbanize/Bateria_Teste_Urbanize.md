# Relatório de Testes de Software — 4ª Bateria (v4.0)

**Sistema Avaliado:** Urbanize — Sistema de Gestão Urbana e Solicitações de Serviços Públicos  
**Versão Avaliada:** 4.0 (Quarta Bateria de Testes / Homologação Web e Registro de Defeitos)  
**Ambiente de Teste:** Produção Web ([https://urbanize-pds-painelweb.vercel.app/](https://urbanize-pds-painelweb.vercel.app/))  
**Data da Execução:** 09 de novembro de 2026  
**Autores do Sistema Avaliado:** Alexandry Vieira Garcia, Phelipe Vieira Guimarães, Iury Rodrigues Correia de Siqueira e Letícia Rezende Souza (Equipe Urbanize)  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos de Software (ERS Urbanize v1.0) e Relatório da 3ª Bateria de Testes (Novembro/2026)  

---

## 1. Caracterização do Sistema e Metodologia

O **Urbanize** é uma plataforma distribuída multi-tenant de gestão urbana voltada a prefeituras e órgãos públicos municipais. A solução integra cidadãos a gestores e equipes operacionais de campo para triagem, despacho, execução e acompanhamento de ordens de serviços urbanos (limpeza de lotes baldios, remoção de entulhos, reparo de iluminação pública, controle de vetores). A arquitetura é composta por módulo mobile cidadão (Flutter/React Native), API backend (Node.js/TypeScript/PostgreSQL) e painel web administrativo responsivo com controle de acesso baseado em papéis (RBAC: ADMIN, MANAGER, DEPARTMENT_MANAGER e EXECUTOR).

### Objetivos da 4ª Bateria:
1. **Auditoria de Usabilidade e Acessibilidade Visual (WCAG 2.1 AA / RNF-004 e RNF-016):** Inspecionar o comportamento das interfaces no **Modo Claro**, avaliando quebras de contraste tipográfico em controles interativos e menus suspensos de filtragem.
2. **Consistência de Design System e Padrões de Tema:** Verificar se componentes dinâmicos (menus dropdowns) herdam adequadamente as classes e variáveis de cores do tema ativo, evitando misturas desordenadas de estilos claros e escuros.
3. **Integridade Cadastral e Validação Temporal em Formulários Administrativos (RF-062 / RNF-005):** Avaliar a robustez do modal de edição de usuários frente a dados anômalos, como datas de nascimento futuras e números de telefone com DDDs inexistentes (`00`).
4. **Verificação de Regressão e Retestes Anteriores:** Confirmar a manutenção da integridade na gestão de municípios e controle de autenticação do perfil ADMIN.

---

## 2. Bloco 3: Especificação e Execução dos Testes

Abaixo apresenta-se o quadro consolidado dos 6 casos de teste executados na versão 4.0:

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-023<br>RNF-005 | Reteste de Gestão Municipal: Verificar seletor fechado de 27 UFs federativas e fluxo de inativação/ativação com modal de confirmação. | Manter restrição estrita às 27 UFs válidas brasileiras e permitir inativar/ativar municípios com consistência de estado. | Gestão de municípios segue operando perfeitamente com as 27 UFs e confirmações seguras. | **Aprovado** | *Reteste Homologado com Sucesso* |
| **CT-02** | RNF-004<br>RNF-016<br>RF-064 | Seleção de filtros de Status na tela "Solicitações" com o Tema Claro ativado no painel administrativo. | As opções do menu suspenso devem apresentar contraste legível em todos os estados (repouso, hover e selecionado), sem sumiço de textos. | No tema claro, as palavras somem ao selecionar os status devido a texto branco renderizado sobre fundo branco. | **Reprovado** | **DEF-01** |
| **CT-03** | RNF-004<br>RNF-016<br>RF-064 | Abertura do menu suspenso de filtro de Status na tela "Atendimento e Suporte" no Tema Claro. | O dropdown deve renderizar container com tema claro compatível e tipografia escura de alto contraste (&ge; 4.5:1). | O menu abre com fundo escuro/preto dissonante do tema claro e opções em cinza escuro praticamente ilegíveis. | **Reprovado** | **DEF-02** |
| **CT-04** | RF-062<br>RNF-005<br>RNF-013 | Edição de usuário na aba "Usuários" informando data de nascimento futura (`26/11/2026`) e telefone com DDD `00` (`(00) 00002-0000`). | O formulário deve bloquear a submissão, impedindo datas futuras para nascimento e exigindo DDD brasileiro válido (11 a 99). | O sistema aceitou a data futura (17 dias à frente) e o telefone fictício com DDD 00, salvando com êxito no banco de dados. | **Reprovado** | **DEF-03** |
| **CT-05** | RF-001<br>RF-064 | Autenticação do perfil ADMIN com credenciais oficiais (`admin@email.com` / `Admin1706@Urbanize`). | Acesso liberado ao painel administrativo com token JWT armazenado e proteção de rotas privadas. | Login efetuado com sucesso e rotas administrativas liberadas com perfil ADMIN. | **Aprovado** | — |
| **CT-06** | RF-035<br>RNF-014 | Navegação e interação com chamados georreferenciados na tela "Mapa". | Renderizar mapa interativo com marcadores de solicitações urbanas nos respectivos bairros. | Mapa carregou fluidamente com marcadores clicáveis exibindo os dados das ordens de serviço. | **Aprovado** | — |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (DEF-01)
* **Título:** Desaparecimento de palavras e opções de filtro no tema claro na tela de Solicitações devido à quebra de contraste tipográfico (texto branco sobre fundo branco).
* **Caso de Teste Relacionado:** CT-02
* **Requisitos Violados:** RNF-004 (Design de Interface e Usabilidade), RNF-016 (Acessibilidade Visual / WCAG 2.1 AA - Critério 1.4.3 Contraste Mínimo 4.5:1) e RF-064 (Painel Web do Administrador).
* **Ambiente de Ocorrência:** Painel Web Administrativo (`/solicitacoes`), Perfil ADMIN, Tema Claro ativo.
* **Passos para Reprodução:**
  1. Acessar o painel web do Urbanize e efetuar login com o perfil ADMIN (`admin@email.com`).
  2. Certificar-se de que o interruptor de modo escuro no menu lateral esquerdo está desligado (**Tema Claro** ativo).
  3. Navegar até a aba **Solicitações** no menu lateral.
  4. Clicar no seletor suspenso de **Status** (ao lado do campo de busca textual).
  5. Mover o cursor do mouse ou tentar selecionar os status disponíveis na lista ("Recebida", "Em análise", "Em andamento", etc.).
  6. Observar o comportamento dos textos e das opções renderizadas.
* **Resultado Esperado:** O componente deve manter contraste visual adequado em todos os estados de interação: fundo branco com tipografia grafite escura em repouso, e plano de fundo contrastante (verde/cinza escuro) com texto de alta legibilidade no foco/seleção, em conformidade com as diretrizes de acessibilidade WCAG 2.1 AA (contraste $\ge 4.5:1$).
* **Resultado Obtido:** Ao tentar selecionar os status no tema claro, as palavras somem ou tornam-se completamente invisíveis, pois a cor da tipografia é forçada para branco (`#ffffff`) sobre o plano de fundo também branco do dropdown. No tema escuro, a visualização opera normalmente porque o fundo é escuro, comprovando a ausência de tratamento condicional das classes de estilo para o tema claro.
* **Impacto no Sistema:** Prejudica diretamente a rotina de triagem do administrador e gestor municipal, que não conseguem discernir qual filtro de status está sendo acionado para filtrar as ordens de serviço da cidade.
* **Evidência do Defeito:**
  * `evidencias/DEF01_solicitacoes_status_dropdown_texto_desaparece_tema_claro.png`
* **Severidade:** **Média** (Defeito visual e de acessibilidade que compromete a usabilidade do filtro operacional principal).
* **Prioridade:** **Alta** (Urgente para a navegabilidade do painel web administrativo).
* **Status:** **Aberto**

---

### 🔴 Defeito 02 (DEF-02)
* **Título:** Seletor de status da tela de Atendimento e Suporte renderiza container escuro incompatível com o tema claro e opções com tipografia em cinza escuro ilegível.
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RNF-004 (Consistência Visual e Padrões de Design), RNF-016 (Acessibilidade WCAG 2.1 AA - Legibilidade e Contraste) e RF-064 (Interface Web de Atendimento ao Cidadão).
* **Ambiente de Ocorrência:** Painel Web Administrativo (`/atendimento`), Perfil ADMIN, Tema Claro ativo.
* **Passos para Reprodução:**
  1. No painel web com o **Tema Claro** ativo, clicar na aba **Atendimento e Suporte** no menu lateral.
  2. Localizar a barra de filtros superiores ("Buscar por protocolo ou conteúdo...", "Todos os status", "Todos os tipos", "Todas as categorias").
  3. Clicar sobre o filtro suspenso **Todos os status**.
  4. Analisar a paleta de cores aplicada ao menu aberto e a legibilidade das opções de atendimento.
* **Resultado Esperado:** Estando a aplicação configurada no Tema Claro, o menu suspenso deve manter coerência visual com o restante da página (fundo branco/gelo com bordas suaves e tipografia escura legível), assegurando harmonia estética e legibilidade imediata das opções.
* **Resultado Obtido:** O container do menu suspenso abre com coloração preta/antracite escura (`#1f2937` / `#111827`), criando uma quebra estética grosseira com a página clara. Além disso, as opções internas ("Novo", "Em atendimento", "Aguardando cidadão", "Resolvido", "Encerrado", "Cancelado") utilizam tipografia cinza escuro sobre fundo preto (`#374151` sobre `#111827`), resultando em taxa de contraste inferior a 1.5:1, tornando as opções extremamente difíceis de ler e discernir.
* **Impacto no Sistema:** Viola gravemente as diretrizes de design system da aplicação, gerando estranheza visual e dificultando a localização rápida de protocolos de atendimento abertos pelos munícipes.
* **Evidência do Defeito:**
  * `evidencias/DEF02_atendimento_suporte_status_dropdown_escuro_incompativel_ilegivel.png`
* **Severidade:** **Média** (Quebra de consistência entre temas e severa violação de acessibilidade visual).
* **Prioridade:** **Alta** (Necessária para unificar a experiência do usuário nos módulos de atendimento).
* **Status:** **Aberto**

---

### 🔴 Defeito 03 (DEF-03)
* **Título:** Modal de edição de usuário aceita e persiste data de nascimento futura e telefone fictício com DDD inexistente (`00`).
* **Caso de Teste Relacionado:** CT-04
* **Requisitos Violados:** RF-062 (Gestão de Perfis e Usuários no Painel Administrativo), RNF-005 (Integridade de Dados e Validação Cadastral) e RNF-013 (Mensagens Claras para Campos Inválidos).
* **Ambiente de Ocorrência:** Painel Web Administrativo (`/usuarios`), Modal "Editar usuário", Perfil ADMIN.
* **Passos para Reprodução:**
  1. Acessar a aba **Usuários** no menu lateral esquerdo.
  2. Localizar qualquer usuário cadastrado e clicar na ação de edição (**Editar**).
  3. No modal "Editar usuário", alterar o campo **Nome** para `fsdafasfasf` (11/80 caracteres).
  4. No campo **Telefone**, digitar uma sequência fictícia com DDD nulo: `(00) 00002-0000`.
  5. No campo **Data de nascimento**, selecionar ou digitar a data futura `26/11/2026` (sendo a data do teste `09/11/2026`).
  6. Observar que o botão **Salvar alterações** permanece ativo e clicável em verde.
  7. Clicar em **Salvar alterações** e inspecionar o retorno do sistema.
* **Resultado Esperado:** O formulário deve validar estritamente as regras de negócio cadastrais no frontend e backend:
  - Data de nascimento: impor restrição `max={hoje}` e bloquear datas futuras, exibindo alerta: *"A data de nascimento não pode ser posterior à data atual"*.
  - Telefone: exigir DDD nacional válido (11 a 99, recusando `00` ou prefixos inexistentes) e rejeitar sequências genéricas (`00000-0000`).
  - O botão "Salvar alterações" deve ser desabilitado enquanto houver campos inválidos.
* **Resultado Obtido:** O sistema aceitou todas as entradas inconsistentes sem emitir qualquer advertência ou bloqueio, permitindo a gravação com sucesso de um usuário nascido no futuro e com telefone fictício no banco de dados governamental.
* **Impacto no Sistema:** Corrupção da base de dados com informações flagrantemente ilegítimas, gerando inconsistências jurídicas em cadastros municipais e inviabilizando canais de notificação por SMS/WhatsApp.
* **Evidência do Defeito:**
  * `evidencias/DEF03_editar_usuario_data_nascimento_futura_telefone_ficticio.png`
* **Severidade:** **Alta** (Compromete a integridade referencial e confiabilidade do cadastro de usuários).
* **Prioridade:** **Alta** (Urgente para saneamento de regras de validação no frontend e na API).
* **Status:** **Aberto**

---

## 4. Indicadores de Qualidade e Conformidade (ISTQB & ISO/IEC 25010)

### 4.1 Métricas de Execução da 4ª Bateria
* **Total de Casos de Teste Mapeados e Executados:** 6
* **Casos de Teste Aprovados:** 3 (50,0%)
* **Casos de Teste Reprovados:** 3 (50,0%)
* **Casos de Teste Bloqueados:** 0 (0,0%)
* **Total de Defeitos Críticos Registrados:** 3 (DEF-01, DEF-02 e DEF-03)

### 4.2 Análise Comparativa de Evolução (v3.0 vs v4.0)

| Aspecto Auditado | 3ª Bateria (v3.0) | 4ª Bateria (v4.0) | Parecer Técnico Evolutivo |
| :--- | :---: | :---: | :--- |
| **Gestão Municipal (27 UFs)** | Aprovado | **Aprovado** | Estabilidade mantida com integridade de UFs. |
| **Filtro de Status (Solicitações)** | Reprovado (Hover) | **Reprovado (DEF-01)** | O problema de texto branco sobre fundo branco persiste no tema claro. |
| **Filtro de Atendimento e Suporte** | Não auditado em detalhe | **Reprovado (DEF-02)** | Dropdown com estilo escuro e texto quase invisível no tema claro. |
| **Validação de Edição de Usuários** | Não auditada com data futura | **Reprovado (DEF-03)** | Aceite de data futura (26/11/2026) e telefone com DDD 00. |
| **Autenticação e Sessão ADMIN** | Aprovado | **Aprovado** | Sessão JWT e rotas administrativas protegidas com sucesso. |

### 4.3 Parecer Técnico e Recomendações de Engenharia
A plataforma **Urbanize** apresenta excelente robustez em suas regras territoriais e no controle de sessões administrativas. No entanto, os testes da 4ª bateria evidenciam que a transição entre temas (Claro/Escuro) sofre com acoplamento incorreto de classes de estilização CSS/Tailwind nos menus suspensos (`select` customizados), além da ausência de validações defensivas no formulário de edição de usuários.

Recomenda-se à equipe técnica do Urbanize:
1. **Refatoração dos Menus Suspensos no Tailwind CSS:** Utilizar classes contextuais baseadas em `dark:` (ex: `bg-white text-gray-900 border-gray-200 dark:bg-gray-800 dark:text-gray-100 dark:border-gray-700`) tanto no dropdown de Solicitações quanto no de Atendimento e Suporte, eliminando fundos pretos estáticos e garantindo contraste WCAG AA superior a 4.5:1.
2. **Validação Temporal e Sanitização Cadastral:** Adicionar no frontend React a restrição `max={new Date().toISOString().split('T')[0]}` no input de data de nascimento e máscara com validação de DDD oficial no campo de telefone.
3. **Validação Estrita no Backend (API REST):** No schema do Zod/Joi da rota `PUT /users/:id`, rejeitar qualquer data de nascimento no futuro (`date.max(new Date())`) e validar o padrão de telefone com regex oficial brasileira (`/^\([1-9]{2}\)\s[0-9]{4,5}-[0-9]{4}$/`), retornando código HTTP `400 Bad Request` em caso de dados inválidos.
