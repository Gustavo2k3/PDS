# Bateria de Testes de Software - PDS

**Projeto Avaliado:** Urbanize: Sistema de Gestão Urbana  
**Versão Avaliada:** 2.0 (Segunda Versão / Teste de Regressão e Evolução)  
**Data de Execução:** 27/10/2026  
**Autores do Sistema Avaliado:** Alexandry Vieira Garcia, Phelipe Vieira Guimarães, Iury Rodrigues Correia de Siqueira e Letícia Rezende Souza  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Orientadora Acadêmica:** Professora Dianne Dias Silva  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documento de Requisitos de Referência:** [1.0 - Urbanize - Especificação de Requisitos.pdf](1.0%20-%20Urbanize%20-%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf)  

---

## 1. APRESENTAÇÃO E OBJETIVO

Este documento formaliza a execução da **2ª Bateria de Testes de Software do sistema Urbanize (PDS de Terceiros)**, executada na aplicação web oficial publicada em nuvem na Vercel (`https://urbanize-painelweb.vercel.app`), em estrita conformidade com as diretrizes do arquivo [Instrução.md](../Instrução.md).

O escopo desta bateria avaliou:
1. **Módulo Cartográfico e Georreferenciamento:** Aferição da capacidade do sistema em geolocalizar ocorrências urbanas, atualizar destinos e filtrar chamados de manutenção dinamicamente no mapa interativo.
2. **Triagem de Solicitações e Acessibilidade no Tema Claro:** Validação da exibição de opções no seletor de prioridade de atendimento sob o modo claro da aplicação.
3. **Consistência Cromática e Design System:** Análise da harmonia visual e contraste dos menus suspensos de filtragem de status no módulo de Atendimento e Suporte.

O relatório organiza-se nos blocos normativos do PDS:
- **Bloco 3: Especificação e Execução de Testes:** Detalhamento formal dos 3 casos de teste executados (1 Aprovado e 2 Reprovados).
- **Bloco 4: Registro e Classificação de Defeitos:** Registro detalhado das 2 não-conformidades detectadas (DEF-01 e DEF-02) com análise de severidade, prioridade e evidências visuais comprobatórias.

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES

### 2.1 Resumo Geral da Execução

| ID do Teste | Requisito / Regra | Título do Cenário | Status Final | Defeito Vinculado |
| :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-018, RF-021 | Geolocalização de Solicitações Urbanas e Atualização Dinâmica de Destinos no Mapa | **Aprovado** | N/A |
| **CT-02** | RF-026, RNF-014 | Inconsistência de Contraste e Ocultação de Itens de Prioridade no Modo Claro | **Reprovado** | DEF-01 |
| **CT-03** | RF-040, RNF-016 | Incompatibilidade Cromática e Baixo Contraste no Menu Suspenso de Status no Tema Claro | **Reprovado** | DEF-02 |

---

### 2.2 Detalhamento dos Casos de Teste

#### Caso de Teste 01: Geolocalização de Solicitações Urbanas e Atualização Dinâmica de Destinos no Mapa
* **Identificador:** CT-01
* **Requisitos Associados:** [RF-018](1.0%20-%20Urbanize%20-%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Visualização Georreferenciada de Solicitações no Mapa) e [RF-021](1.0%20-%20Urbanize%20-%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Filtragem Dinâmica de Chamados por Status e Categoria).
* **Objetivo:** Verificar se a aba Mapa renderiza com precisão a malha urbana, plota os pontos geolocalizados das ocorrências abertas e atualiza instantaneamente as marcações de destino conforme a alteração dos filtros de status e categoria.
* **Pré-condições:** 
  1. Usuário gestor autenticado no Urbanize (`https://urbanize-painelweb.vercel.app`).
  2. Chamados com coordenadas de latitude/longitude previamente registrados no município de Goiânia.
* **Dados de Entrada:**
  * Status: `Todos os status`
  * Categoria: `Manutenção Urbana e Rural`
  * Prioridade: `Todas as prioridades`
  * Secretaria: `Todas as secretarias`
* **Passos para Execução:**
  1. No menu lateral, clicar na opção **"Mapa"**.
  2. No seletor de Categoria, escolher a opção *"Manutenção Urbana e Rural"*.
  3. Manter o status em *"Todos os status"*.
  4. Observar a renderização da camada de mapa (OpenStreetMap/Leaflet) e o contador de resultados.
  5. Inspecionar o posicionamento dos marcadores georreferenciados na malha urbana.
* **Resultado Esperado:** 
  * O mapa deve ser centralizado e renderizado sem falhas de tiles.
  * O contador deve totalizar as solicitações compatíveis (ex: "2 solicitações").
  * O mapa deve exibir marcadores dinâmicos nos destinos correspondentes (ex: cluster/pin verde "2" no Setor Sul / Viela 107), reagindo de forma fluida às mudanças de filtros de status.
* **Resultado Obtido:** 
  * O mapa carregou perfeitamente e atualizou os destinos correspondentes à categoria filtrada, identificando as 2 solicitações no Setor Sul e renderizando o marcador verde responsivo.
* **Evidência de Execução:** `evidencias/CT01_mapa_geolocalizacao_destinos.png` (Visualização da aba Mapa com o filtro de Manutenção Urbana e Rural exibindo o pin de 2 solicitações geolocalizadas).
* **Status:** **Aprovado**

---

#### Caso de Teste 02: Inconsistência de Contraste e Ocultação de Itens de Prioridade no Modo Claro
* **Identificador:** CT-02
* **Requisitos Associados:** [RF-026](1.0%20-%20Urbanize%20-%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Triagem e Definição de Prioridade de Atendimento) e [RNF-014](1.0%20-%20Urbanize%20-%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Acessibilidade Visual e Conformidade WCAG).
* **Objetivo:** Avaliar a acessibilidade e legibilidade das opções de prioridade de atendimento no formulário de triagem quando a aplicação está operando em Tema Claro.
* **Pré-condições:** Usuário com perfil de Gestor logado no sistema, navegando na tela de detalhe de uma solicitação com o Tema Claro ativo.
* **Dados de Entrada:** Abertura do dropdown "Nova prioridade".
* **Passos para Execução:**
  1. Acessar o menu **"Solicitações"**.
  2. Abrir um chamado para triagem do gestor.
  3. No card *"TRIAGEM DO GESTOR - Prioridade de atendimento"*, clicar no campo select *"Nova prioridade"*.
  4. Sem mover o cursor do mouse sobre a lista suspensa, observar as opções renderizadas.
* **Resultado Esperado:** 
  * Todas as opções de prioridade (Baixa, Normal, Alta, Urgente) devem possuir contraste cromático suficiente e permanecer perfeitamente legíveis mesmo antes do hover do mouse, utilizando cor escura sobre fundo claro (`#1F2937` sobre `#FFFFFF`).
* **Resultado Obtido:** 
  * A primeira opção do menu suspenso abaixo do placeholder fica totalmente oculta/invisível (texto branco ou cinza claríssimo sobre fundo branco). Apenas as opções "Alta" e "Urgente" são perceptíveis, impedindo a visualização da prioridade padrão sem passar o mouse.
* **Evidência de Execução:** `evidencias/DEF01_contraste_invisivel_prioridade_modo_claro.png` (Captura do seletor aberto demonstrando a opção em branco no tema claro).
* **Status:** **Reprovado**

---

#### Caso de Teste 03: Incompatibilidade Cromática e Baixo Contraste no Menu Suspenso de Status no Tema Claro
* **Identificador:** CT-03
* **Requisitos Associados:** [RF-040](1.0%20-%20Urbanize%20-%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Filtros de Atendimento e Suporte) e [RNF-016](1.0%20-%20Urbanize%20-%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Consistência Cromática e Suporte a Temas Visuais).
* **Objetivo:** Verificar a conformidade estética e a integridade de contraste dos filtros de atendimento ao cidadão em relação ao design system do Tema Claro.
* **Pré-condições:** Aplicação Urbanize aberta na página "Atendimento e Suporte" sob Tema Claro.
* **Dados de Entrada:** Clique sobre o filtro "Todos os status".
* **Passos para Execução:**
  1. Acessar a tela **"Atendimento e Suporte"** (`/suporte`).
  2. Localizar a barra de filtros de chamados.
  3. Clicar no dropdown *"Todos os status"*.
  4. Analisar a paleta de cores aplicada ao menu flutuante e a legibilidade dos textos.
* **Resultado Esperado:** 
  * O menu suspenso deve acompanhar o design do tema claro (fundo branco, bordas suaves e tipografia verde/cinza escuro), mantendo harmonia com o cabeçalho verde e o fundo claro da página.
* **Resultado Obtido:** 
  * O container do dropdown renderiza com um plano de fundo escuro grafite/preto herdado do tema escuro (`bg-gray-900`) e texto cinza-escuro opaco ("Novo", "Em atendimento", "Aguardando cidadão", "Resolvido", "Encerrado", "Cancelado"), gerando contraste insuficiente e dissonância visual grave com o restante da tela clara.
* **Evidência de Execução:** `evidencias/DEF02_cores_incompativeis_status_atendimento.png` (Captura demonstrando o menu suspenso escuro desconexo e com baixa legibilidade sobre a tela clara).
* **Status:** **Reprovado**

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Conforme preconizado na Fase 2 da instrução oficial, registram-se abaixo as duas não-conformidades detectadas:

### Defeito Detectado: DEF-01

* **Título:** Ocultação de opções de prioridade no seletor dropdown por contraste nulo no tema claro (texto invisível)
* **Caso de Teste Relacionado:** CT-02
* **Passos para Reprodução:**
  1. Acessar o Urbanize no modo claro e navegar até o menu "Solicitações".
  2. Abrir uma solicitação atribuída para triagem.
  3. Clicar na caixa de seleção "Nova prioridade".
  4. Observar que a primeira opção de prioridade abaixo de "Selecione uma nova prioridade" não é visível sem interação com o mouse.
* **Resultado Esperado:** Todas as opções devem apresentar cor de fonte contrastante (ex: preto ou cinza escuro) sobre o fundo branco do menu, atendendo à taxa mínima de contraste 4.5:1 da WCAG 2.1 (RNF-014).
* **Resultado Obtido:** A opção é renderizada com texto branco/transparente, tornando-se invisível sobre o fundo claro da lista suspensa.
* **Evidência do Defeito:** [DEF01_contraste_invisivel_prioridade_modo_claro.png](evidencias/DEF01_contraste_invisivel_prioridade_modo_claro.png)  
  *Descrição da Evidência:* Interface de triagem com o dropdown aberto exibindo um espaço totalmente em branco onde deveria constar a opção de prioridade.
* **Severidade:** **Média** (Dificulta a triagem ágil de chamados urgentes pelo gestor).
* **Prioridade:** **Alta** (Correção simples de CSS/Tailwind: garantir `text-gray-900` nas opções).
* **Status:** **Aberto**

---

### Defeito Detectado: DEF-02

* **Título:** Incompatibilidade cromática e estilo escuro desconexo no menu suspenso de status durante exibição no tema claro
* **Caso de Teste Relacionado:** CT-03
* **Passos para Reprodução:**
  1. No painel web do Urbanize operando em Tema Claro, acessar o módulo "Atendimento e Suporte".
  2. Clicar sobre a caixa de seleção de filtro "Todos os status".
  3. Observar a paleta de cores do menu suspenso flutuante.
* **Resultado Esperado:** O componente deve respeitar o tema ativo, apresentando fundo claro e texto de alto contraste integrado à identidade visual do sistema (RNF-016).
* **Resultado Obtido:** O dropdown abre com fundo cinza-escuro/preto e texto escuro de difícil leitura, evidenciando herança incorreta de classes do Dark Mode no componente de Select.
* **Evidência do Defeito:** [DEF02_cores_incompativeis_status_atendimento.png](evidencias/DEF02_cores_incompativeis_status_atendimento.png)  
  *Descrição da Evidência:* Barra de filtros do módulo de suporte com a caixa suspensa escura sobreposta de maneira dissonante à página clara.
* **Severidade:** **Baixa** (Defeito de usabilidade e consistência visual, sem bloquear a seleção de itens).
* **Prioridade:** **Média** (Ajuste recomendado para padronização do Design System).
* **Status:** **Aberto**

---

## 4. CONCLUSÃO DA BATERIA DO URBANIZE

* **Total de Casos de Teste Executados:** 3
* **Casos Aprovados:** 1 (33,3%) - Geolocalização de ocorrências e atualização dinâmica dos destinos na aba Mapa (CT-01).
* **Casos Reprovados:** 2 (66,7%) - Ocultação de opções de prioridade por contraste nulo no tema claro (DEF-01) e incompatibilidade cromática no menu de status de atendimento (DEF-02).
* **Casos Bloqueados:** 0 (0%)
* **Total de Defeitos Registrados:** 2 (DEF-01 e DEF-02)
* **Parecer Técnico:** O Urbanize v2.0 apresentou excelente maturidade e precisão no processamento geoespacial e renderização interativa do mapa municipal. Entretanto, a camada de apresentação ainda possui falhas de consistência e contraste no Tema Claro que afetam a acessibilidade e devem ser corrigidas na folha de estilos dos componentes de seleção.
