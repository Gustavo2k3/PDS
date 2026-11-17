# Relatório de Testes de Software — 5ª Bateria (v5.0)

**Sistema Avaliado:** Urbanize — Sistema de Gestão Urbana e Solicitações de Serviços Públicos  
**Versão Avaliada:** 5.0 (Quinta Bateria de Testes / Homologação Web e Auditoria de Segurança)  
**Ambiente de Teste:** Produção Web ([https://urbanize-pds-painelweb.vercel.app/](https://urbanize-pds-painelweb.vercel.app/))  
**Data da Execução:** 16 de novembro de 2026  
**Autores do Sistema Avaliado:** Alexandry Vieira Garcia, Phelipe Vieira Guimarães, Iury Rodrigues Correia de Siqueira e Letícia Rezende Souza (Equipe Urbanize)  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos de Software (ERS Urbanize v1.0), Relatório da 4ª Bateria de Testes (Novembro/2026) e Instrução da 5ª Bateria  

---

## 1. Caracterização do Sistema e Metodologia da 5ª Bateria

O **Urbanize** é uma plataforma distribuída multi-tenant de gestão urbana voltada a prefeituras e órgãos públicos municipais. A solução integra cidadãos a gestores e equipes operacionais de campo para triagem, despacho, execução e acompanhamento de ordens de serviços urbanos (limpeza de lotes baldios, remoção de entulhos, reparo de iluminação pública, controle de vetores). A arquitetura é composta por módulo mobile cidadão (Flutter/React Native), API backend (Node.js/TypeScript/PostgreSQL) e painel web administrativo responsivo com controle de acesso baseado em papéis (RBAC: ADMIN, MANAGER, DEPARTMENT_MANAGER e EXECUTOR).

### Objetivos da 5ª Bateria de Testes:
1. **Auditoria de Segurança de Autenticação contra Força Bruta (Brute-Force / RNF-001 e RNF-002):** Avaliar se a rota de autenticação administrativa do painel web impõe bloqueio temporário (*cooldown* / *rate limiting*) ou contagem de tentativas após repetidas falhas de senha, impedindo explorações automatizadas de credenciais.
2. **Auditoria de Usabilidade e Acessibilidade Visual no Tema Claro (WCAG 2.1 AA / RNF-004 e RNF-016):** Verificar o comportamento dos componentes interativos de seleção suspensa (*dropdown menus*) de status na tela de Secretarias sob o Tema Claro, inspecionando quebras de contraste tipográfico em estados de *hover* e foco.
3. **Validação de Estabilidade dos Retestes da 4ª Bateria:** Homologar a persistência da integridade na gestão de municípios (seletor estrito às 27 UFs brasileiras), o funcionamento da listagem com paginação e o chaveamento global de temas.

---

## 2. Bloco 3: Especificação e Execução dos Testes

Abaixo apresenta-se o quadro consolidado dos 6 casos de teste executados na versão 5.0:

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-064<br>RNF-001<br>RNF-002 | 1. Acessar `/login`.<br>2. Informar e-mail de gestor (`gestorgoiania@email.com`).<br>3. Digitar senha incorreta sucessivas vezes (mais de 5 a 10 vezes).<br>4. Observar bloqueio e contador. | O sistema deve aplicar política de contenção contra força bruta: alertar sobre tentativas restantes e acionar bloqueio temporário (ex: 30s a 60s) desabilitando o botão "Entrar". | O sistema exibiu a mensagem genérica estática *"E-mail ou senha inválidos"* e manteve o botão "Entrar" continuamente ativo e clicável, sem aplicar qualquer bloqueio temporário por segundos. | **Reprovado** | **URB5-DEF01** |
| **CT-02** | RNF-004<br>RNF-016<br>RF-064 | 1. No painel, ativar o **Tema Claro**.<br>2. Navegar até a aba **Secretarias** (`/secretarias`).<br>3. Clicar no seletor suspenso de Status ("Todas", "Ativas", "Inativas").<br>4. Mover/arrastar o mouse sobre a opção "Ativas". | O menu suspenso deve manter contraste visual adequado em todos os estados: fundo claro com tipografia escura em repouso e realce legível no hover/foco (WCAG 2.1 AA &ge; 4.5:1). | No hover sobre a opção "Ativas", o texto desaparece completamente da visão do usuário, deixando um retângulo em branco entre "Todas" e "Inativas" devido a texto branco sobre fundo branco. | **Reprovado** | **URB5-DEF02** |
| **CT-03** | RF-023<br>RNF-005 | 1. Acessar `/municipios`.<br>2. Verificar seletor de UFs no cadastro de novos municípios.<br>3. Testar ativação e inativação de município cadastrado. | Restrição estrita às 27 UFs válidas brasileiras e alternância consistente de status municipal com modais de confirmação. | Gestão de municípios segue operando perfeitamente com 27 UFs fechadas e confirmações de integridade homologadas. | **Aprovado** | *Reteste Homologado com Sucesso* |
| **CT-04** | RF-037<br>RF-064 | 1. Acessar `/secretarias`.<br>2. Verificar tabela de secretarias ativas ("Secretaria de Obras", "Secretaria dos Testes").<br>3. Testar busca textual e paginação ("Página 1 de 1"). | Renderização correta da listagem de secretarias com paginação funcional e filtros por descrição e responsáveis. | Listagem exibida perfeitamente com quantitativos de usuários, solicitações e categorias associadas. | **Aprovado** | *Cenário Íntegro* |
| **CT-05** | RF-064<br>RNF-004 | 1. Clicar no interruptor de Tema Claro/Escuro no menu lateral.<br>2. Verificar atualização das cores da casca estrutural do layout. | Alternância suave e imediata das cores estruturais da interface (fundo, barras laterais e cabeçalhos). | Layout estrutural atualiza perfeitamente entre modo escuro e modo claro em todas as telas principais. | **Aprovado** | *Cenário Íntegro* |
| **CT-06** | RF-035<br>RNF-014 | 1. Navegar até a tela "Mapa" (`/mapa`).<br>2. Observar carregamento dos pontos georreferenciados de ordens de serviço municipais. | Renderização fluida de mapa cartográfico interativo com marcadores clicáveis exibindo detalhes das solicitações. | Mapa carregado com marcadores nos bairros da cidade, exibindo cards resumidos ao clique. | **Aprovado** | *Cenário Íntegro* |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (URB5-DEF01)
* **Título:** Ausência de política de bloqueio temporário (*cooldown* / *rate limiting*) na autenticação após consecutivas falhas de senha, permitindo ataques de força bruta.
* **Caso de Teste Relacionado:** CT-01
* **Requisitos Violados:** RF-064 (Painel de Autenticação do Administrador e Gestor), RNF-001 (Segurança no Acesso e Controle de Credenciais) e RNF-002 (Proteção contra Tentativas Abusivas / Ataques de Força Bruta).
* **Ambiente de Ocorrência:** Tela de Login (`https://urbanize-pds-painelweb.vercel.app/login`).
* **Passos para Reprodução:**
  1. Acessar a tela inicial de login do painel web do Urbanize.
  2. Informar um e-mail válido de gestor municipal cadastrado (ex.: `gestorgoiania@email.com`).
  3. Preencher propositalmente uma senha incorreta no campo correspondente.
  4. Clicar repetidas vezes consecutivas no botão "Entrar" (mais de 5 a 10 tentativas sucessivas).
  5. Observar o comportamento do botão "Entrar", os campos de entrada e as mensagens de resposta.
* **Resultado Esperado:** O sistema deve implementar mecanismo de contenção de requisições abusivas (*rate limiting* / *brute-force protection*): alertar o usuário sobre o limite de tentativas toleradas e, após repetidas falhas (ex.: 3 a 5 tentativas incorretas), aplicar um bloqueio temporário por tempo determinado (ex.: 30 a 60 segundos), desabilitando a submissão com aviso claro ou contagem regressiva em tempo real.
* **Resultado Obtido:** O sistema apenas exibe a mensagem estática *"E-mail ou senha inválidos"* e mantém o botão "Entrar" continuamente habilitado e clicável de forma indeterminada, sem aplicar qualquer bloqueio por segundos, sem atraso progressivo e sem limitação de tentativas, permitindo envios ilimitados de requisições maliciosas de senha.
* **Evidência do Defeito:**
  * `evidencias/DEF01_login_sem_bloqueio_temporario_forca_bruta.png`
* **Severidade:** **Alta** (Vulnerabilidade de segurança em endpoint de autenticação que expõe contas administrativas a ataques automatizados de força bruta por dicionário).
* **Prioridade:** **Alta** (Correção urgente na camada de segurança do backend e interface).
* **Status:** **Aberto**

---

### 🔴 Defeito 02 (URB5-DEF02)
* **Título:** Quebra crítica de contraste tipográfico no hover do seletor suspenso de status de Secretarias no Tema Claro (texto branco sobre fundo branco tornando a opção invisível).
* **Caso de Teste Relacionado:** CT-02
* **Requisitos Violados:** RNF-004 (Design de Interface e Usabilidade), RNF-016 (Acessibilidade Visual / Diretrizes WCAG 2.1 AA - Critério 1.4.3 Contraste Mínimo 4.5:1) e RF-064 (Módulo de Gestão de Secretarias do Painel Web).
* **Ambiente de Ocorrência:** Tela de Gestão de Secretarias (`https://urbanize-pds-painelweb.vercel.app/secretarias`), Perfil Gestor/Admin, Tema Claro ativo.
* **Passos para Reprodução:**
  1. No painel web do Urbanize, certificar-se de que o **Tema Claro** está selecionado através do interruptor de tema no topo/menu lateral.
  2. Navegar até a aba **Secretarias** no menu lateral.
  3. Localizar a barra de filtros contendo o campo *"Buscar por nome ou descrição..."* e o seletor dropdown de status ("Todas", "Ativas", "Inativas").
  4. Clicar no dropdown para expandir as opções de status.
  5. Mover/arrastar o cursor do mouse sobre as opções da lista suspensa (especificamente sobre a opção "Ativas").
  6. Observar a legibilidade do texto da opção sob foco/hover.
* **Resultado Esperado:** Ao expandir o menu suspenso e mover o cursor sobre os itens no Tema Claro, o container e o estado ativo/hover devem manter alto contraste visual (fundo branco com texto escuro em repouso e fundo verde ou cinza escuro com texto destacado no hover), assegurando conformidade com as normas de acessibilidade WCAG 2.1 AA (contraste &ge; 4.5:1).
* **Resultado Obtido:** Quando o cursor do mouse é arrastado sobre a opção "Ativas", o texto desaparece completamente da visão do usuário, deixando um retângulo em branco entre "Todas" e "Inativas". A folha de estilos do tema claro aplica tipografia branca (`color: #ffffff`) no estado hover do componente sem aplicar uma cor de fundo contrastante (`background: #ffffff`), tornando a opção invisível e inacessível.
* **Evidência do Defeito:**
  * `evidencias/DEF02_secretarias_status_dropdown_texto_desaparece_tema_claro.png`
* **Severidade:** **Média** (Defeito de usabilidade e acessibilidade que compromete a navegação e filtragem no módulo de secretarias municipais).
* **Prioridade:** **Alta** (Necessária para garantir a integridade do Design System e a acessibilidade da aplicação no Tema Claro).
* **Status:** **Aberto**

---

## 4. Análise de Retestes e Rastreabilidade com a 4ª Bateria

Na 4ª Bateria de Testes (v4.0), foram registrados defeitos de quebra de contraste tipográfico em seletores suspensos no Tema Claro nas telas de Solicitações (`DEF-01`) e Atendimento (`DEF-02`). A auditoria da 5ª Bateria revelou:
1. **Recorrência do Padrão em Novos Módulos:** Embora ajustes tenham sido realizados em pontos específicos, a tela de **Secretarias** permaneceu com a mesma falha estrutural de Design System (`URB5-DEF02`), indicando que o seletor dropdown não foi refatorado como um componente compartilhado global com suporte padronizado a tokens de tema claro/escuro.
2. **Nova Superfície de Vulnerabilidade Detectada:** O teste de estresse na tela de login (`URB5-DEF01`) comprovou a ausência de middleware de contenção de tentativas abusivas (*rate limiter*), um requisito indispensável de segurança para sistemas corporativos e governamentais de gestão urbana.
3. **Módulos Estabilizados:** A gestão de municípios com restrição estrita às 27 UFs brasileiras e o mapa georreferenciado mantiveram conformidade total.

---

## 5. Quadro Resumo e Métricas da 5ª Bateria

* **Total de Casos de Teste Executados:** 6
* **Casos Aprovados:** 4 (66,7%)
* **Casos Reprovados:** 2 (33,3%)
* **Casos Bloqueados:** 0 (0%)
* **Total de Defeitos Registrados:** 2 (URB5-DEF01 e URB5-DEF02)
* **Severidade dos Defeitos:** 1 Alta (50%), 1 Média (50%)
* **Prioridade de Correção:** 2 Altas (100%)

---

## 6. Recomendações Técnicas de Engenharia de Software

1. **Implementação de Rate Limiting no Backend (Express/Node.js):**
   * Configurar middleware como `express-rate-limit` ou armazenamento temporário em Redis/MemoryStore na rota `POST /auth/login`.
   * Definir limite de 3 a 5 falhas consecutivas por IP/e-mail em janela de 15 minutos, retornando HTTP `429 Too Many Requests` com cabeçalho `Retry-After: 30` (ou 60 segundos).
   * No frontend, capturar o status 429 e aplicar desativação do botão "Entrar" com contagem regressiva visual.
2. **Unificação e Refatoração de Componentes de Select (Design System):**
   * Centralizar os menus suspensos de filtro em um único componente reutilizável (`<Select />` com Radix UI / Headless UI ou Tailwind).
   * Corrigir as classes condicionais de hover: assegurar que quando `theme === 'light'`, o estado `:hover` aplique `bg-emerald-600 text-white` ou mantenha `bg-gray-100 text-gray-900`, eliminando a combinação indevida de texto branco sobre fundo branco.

---

**Avaliador Responsável:** Gustavo de Almeida Sousa  
**Orientadora:** Profª. Dianne Dias Silva  
**Centro Universitário Alfredo Nasser (UNIFAN)** — Goiânia/Aparecida de Goiânia, GO
