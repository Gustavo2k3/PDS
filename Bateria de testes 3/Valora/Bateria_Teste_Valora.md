# Bateria de Testes de Software — PDS

**Projeto Avaliado:** Valora: Ferramenta de Apoio a Investimentos  
**Versão Avaliada:** 3.0 (Terceira Bateria / Homologação Web e Registro de Defeitos)  
**Ambiente:** Web / Produção ([https://investvalora.vercel.app/](https://investvalora.vercel.app/))  
**Data de Execução:** 04 de novembro de 2026  
**Autores do Sistema Avaliado:** Equipe Valora (Lucas e desenvolvedores)  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Orientadora Acadêmica:** Professora Dianne Dias Silva  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** ERS - Valora: Ferramenta de Apoio a Investimentos e Relatório de Testes do Valora (Semana 3)  

---

## 1. APRESENTAÇÃO E OBJETIVOS

Este documento formaliza a execução e os resultados obtidos na **3ª Bateria de Testes de Software do sistema Valora (Versão 3.0)**, em estrita conformidade com os regulamentos metodológicos estabelecidos para o **Bloco 3 (Especificação e Execução)** e **Bloco 4 (Registro de Defeitos)** da disciplina de Prática em Desenvolvimento de Software (PDS).

O objetivo principal desta avaliação consistiu em submeter a plataforma web a uma bateria de testes funcionais, de integridade de dados e de robustez financeira, verificando:
1. **Consistência do Fluxo de Gestão de Ativos e Carteiras:** Criação e alternância de carteiras de investimento, consulta de cotações em tempo real de ativos da B3 (ex: PETR4, ITUB4) e exibição de métricas de rentabilidade.
2. **Análise de Valores-Limite (BVA) e Robustez Financeira:** Avaliação do comportamento da aplicação diante de entradas anômalas, valores astronômicos ou fora do padrão de mercado em lançamentos de compra e venda.
3. **Integridade de Interface e Resiliência Cadastral:** Rastreabilidade de falhas na camada visual de alertas de preços e validação de unicidade de entidades (prevenção de duplicidade de carteiras homônimas no mesmo usuário).

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES

### 2.1 Resumo Consolidado dos Casos de Teste

Abaixo apresenta-se o quadro consolidado dos 12 casos de teste executados na versão 3.0 do Valora:

| ID do Teste | Requisito / Regra | Título do Cenário de Teste | Status Final | Defeito Vinculado |
| :---: | :---: | :--- | :---: | :---: |
| **CT-01** | RF-001, RF-002 | Autenticação e Manutenção de Sessão de Usuário via Web | **Aprovado** | — |
| **CT-02** | RF-004 | Painel Principal com Indicadores de Patrimônio e Ganho de Capital | **Aprovado** | — |
| **CT-03** | RF-006 | Consulta e Integração de Cotações da B3 em Tempo Real (PETR4) | **Aprovado** | — |
| **CT-04** | RF-008 | Cálculo Correto de Preço Médio e Rentabilidade com Valores Padrão | **Aprovado** | — |
| **CT-05** | RF-010 | Agrupamento e Filtragem por Tipos de Ativo (Ações BR, FIIs, Renda Fixa) | **Aprovado** | — |
| **CT-06** | RF-012 | Exportação de Dados da Carteira e Posições em Formato CSV | **Aprovado** | — |
| **CT-07** | RF-015 | Configuração de Regras de Preço-Teto pelo Método Bazin / Graham | **Aprovado** | — |
| **CT-08** | RF-018 | Alternância Ágil entre Carteiras Distintas no Menu Superior | **Aprovado** | — |
| **CT-09** | RNF-004 | Responsividade e Usabilidade da Grade de Ativos em Modo Escuro | **Aprovado** | — |
| **CT-10** | RF-016, RNF-003 | Edição de Alerta de Preço com Estouro de Caracteres e Quebra de Layout | **Reprovado** | **DEF-01** |
| **CT-11** | RF-007, RNF-001 | Lançamento de Compra com Valor Astronômico e Distorção Patrimonial | **Reprovado** | **DEF-02** |
| **CT-12** | RF-005, RN-003 | Criação de Carteiras Duplicadas com o Mesmo Nome no Mesmo Usuário | **Reprovado** | **DEF-03** |

---

### 2.2 Detalhamento dos Casos de Teste Executados

#### CT-01: Autenticação e Manutenção de Sessão de Usuário via Web
* **Requisitos Associados:** RF-001 (Cadastro/Login) e RF-002 (Autenticação).
* **Objetivo:** Verificar se o sistema permite login seguro e mantém o token de autenticação ativo entre recarregamentos de página.
* **Passos para Execução:**
  1. Acessar o endereço da aplicação no navegador.
  2. Efetuar login com credenciais válidas.
  3. Navegar entre as páginas internas e atualizar a aba (F5).
* **Resultado Esperado:** Usuário autenticado com sucesso e sessão preservada sem requisição de novo login.
* **Resultado Obtido:** Acesso imediato à área restrita com perfil carregado.
* **Status:** **Aprovado**.

#### CT-02: Painel Principal com Indicadores de Patrimônio e Ganho de Capital
* **Requisitos Associados:** RF-004 (Visão Geral de Patrimônio).
* **Objetivo:** Avaliar se os cards da Home consolidam o patrimônio total, valor investido e saldo da carteira.
* **Passos para Execução:**
  1. Acessar a tela inicial "Ativos" ou "Início".
  2. Conferir os valores de Patrimônio Total, Valor Investido e Ganho de Capital.
* **Resultado Esperado:** Valores totalizadores coerentes com a soma dos lançamentos vigentes.
* **Resultado Obtido:** Totalizadores calculados e renderizados corretamente para valores padrão.
* **Status:** **Aprovado**.

#### CT-03: Consulta e Integração de Cotações da B3 em Tempo Real
* **Requisitos Associados:** RF-006 (Integração de Cotações de Mercado).
* **Objetivo:** Validar a busca por tickers da B3 e atualização automática do preço de mercado.
* **Passos para Execução:**
  1. No modal de lançamento ou na barra de busca, digitar "PETR4".
  2. Observar a identificação do ativo "Petrobras PN" e a cotação carregada.
* **Resultado Esperado:** Reconhecimento imediato do ativo com preço atualizado.
* **Resultado Obtido:** Cotação de PETR4 obtida com precisão e exibida no grid.
* **Status:** **Aprovado**.

#### CT-04: Cálculo Correto de Preço Médio e Rentabilidade com Valores Padrão
* **Requisitos Associados:** RF-008 (Cálculo Financeiro de Carteira).
* **Objetivo:** Verificar se o preço médio e a rentabilidade percentual refletem as compras registradas.
* **Passos para Execução:**
  1. Realizar compra de 10 cotas com valor convencional de mercado.
  2. Acessar a listagem de posições.
  3. Conferir o preço médio e a variação percentual.
* **Resultado Esperado:** Preço médio idêntico ao custo ponderado de aquisição.
* **Resultado Obtido:** Cálculos matemáticos executados com precisão.
* **Status:** **Aprovado**.

#### CT-05: Agrupamento e Filtragem por Tipos de Ativo
* **Requisitos Associados:** RF-010 (Segmentação de Ativos).
* **Objetivo:** Garantir a separação visual entre Ações BR, FIIs e Renda Fixa na tela de posições.
* **Passos para Execução:**
  1. Acessar "Ativos" > "Posições".
  2. Visualizar a categoria "Ações BR" e recolher/expandir o grupo.
* **Resultado Esperado:** Agrupamento claro com percentual de alocação correspondente.
* **Resultado Obtido:** Grupo "Ações BR" exibido com ícone dedicado e percentual na carteira.
* **Status:** **Aprovado**.

#### CT-06: Exportação de Dados da Carteira e Posições em Formato CSV
* **Requisitos Associados:** RF-012 (Exportação de Dados).
* **Objetivo:** Avaliar o recurso de download da carteira em arquivo estruturado.
* **Passos para Execução:**
  1. Na tela de Ativos, clicar no botão "Exportar CSV".
  2. Abrir o arquivo baixado no Excel ou editor de texto.
* **Resultado Esperado:** Arquivo CSV gerado contendo colunas de ticker, quantidade, preço médio e saldo.
* **Resultado Obtido:** Download realizado com os dados estruturados das posições.
* **Status:** **Aprovado**.

#### CT-07: Configuração de Regras de Preço-Teto pelo Método Bazin / Graham
* **Requisitos Associados:** RF-015 (Análise Fundamentalista / Alertas de Preço).
* **Objetivo:** Verificar a sinalização automática de oportunidades com base no método Décio Bazin (DY mínimo de 6%).
* **Passos para Execução:**
  1. Acessar a tela "Alertas".
  2. Verificar os cards gerados automaticamente para ativos com margem de segurança positiva.
* **Resultado Esperado:** Apresentação do preço-teto Bazin, margem de segurança e identificação da oportunidade.
* **Resultado Obtido:** Oportunidade para PETR4 exibida com cálculo de preço-teto (R$ 61,07) e margem (+22,9%).
* **Status:** **Aprovado**.

#### CT-08: Alternância Ágil entre Carteiras Distintas no Menu Superior
* **Requisitos Associados:** RF-018 (Múltiplas Carteiras).
* **Objetivo:** Verificar se a troca de carteira no topo altera instantaneamente o contexto da tela.
* **Passos para Execução:**
  1. Clicar no seletor de carteiras na navbar superior.
  2. Escolher uma carteira cadastrada.
* **Resultado Esperado:** Recarregamento dos ativos e saldos pertinentes à carteira selecionada.
* **Resultado Obtido:** Contexto atualizado com sucesso.
* **Status:** **Aprovado**.

#### CT-09: Responsividade e Usabilidade da Grade de Ativos em Modo Escuro
* **Requisitos Associados:** RNF-004 (Design de Interface e Usabilidade).
* **Objetivo:** Avaliar a legibilidade de textos, contraste de tabelas e botões no tema escuro.
* **Passos para Execução:**
  1. Navegar pelas telas Ativos, Lançamentos e Carteiras no tema padrão escuro.
  2. Conferir o alinhamento das colunas e destaque de números positivos/negativos.
* **Resultado Esperado:** Interface agradável, legível e em conformidade com contraste visual mínimo.
* **Resultado Obtido:** Cores contrastantes e tipografia consistente.
* **Status:** **Aprovado**.

#### CT-10: Edição de Alerta de Preço com Estouro de Caracteres e Quebra de Layout
* **Requisitos Associados:** RF-016 (Gestão de Alertas) e RNF-003 (Consistência de Interface).
* **Objetivo:** Avaliar se o campo de edição de alerta restringe a quantidade de caracteres e impede o estouro visual do container.
* **Passos para Execução:**
  1. Acessar a aba "Alertas".
  2. Localizar o card "Oportunidade de compra: PETR4".
  3. Clicar no botão "Editar" e inserir um texto descritivo longo contendo caracteres contínuos sem espaços ("eeee...").
  4. Salvar a edição e observar o card resultante na tela.
* **Resultado Esperado:** O campo deve limitar a inserção (`maxLength="150"` ou similar) e o container CSS deve aplicar `overflow-wrap: anywhere` ou `word-break: break-word`, quebrando a linha sem vazar do card.
* **Resultado Obtido:** O texto digitado ultrapassou a borda direita do card, vazando para o espaço escuro exterior e quebrando o layout da interface.
* **Status:** **Reprovado** (Vinculado ao defeito **DEF-01**).

#### CT-11: Lançamento de Compra com Valor Astronômico e Distorção Patrimonial
* **Requisitos Associados:** RF-007 (Lançamento de Operações), RNF-001 (Integridade Financeira) e Análise de Valores-Limite (BVA).
* **Objetivo:** Verificar se o formulário de lançamentos valida limites superiores razoáveis de preço por ação e quantidade.
* **Passos para Execução:**
  1. Clicar no botão "+ Lançamento" no topo da tela.
  2. Selecionar Tipo "Ações BR", Ativo "PETR4", Quantidade "2".
  3. No campo "Preço (BRL)", digitar a quantia absurda `999999999999` (quase 1 trilhão de reais por cota).
  4. Observar o cálculo do "Valor total" exibindo `R$ 2.000.000.000.000,00` e clicar no botão "Salvar".
  5. Acessar a aba "Ativos" para verificar os lançamentos previamente aceitos.
* **Resultado Esperado:** O sistema deve impor um teto máximo de valor unitário ou alertar inconsistência com a cotação real do ativo (ex: teto de R$ 1.000.000,00), impedindo o envio de valores irreais. Em caso de payload excessivo, a API deve responder de forma amigável com validação HTTP 400.
* **Resultado Obtido:** O modal permitiu digitar valores na casa dos trilhões. Ao submeter, o backend sofreu falha de banco de dados/overflow retornando o erro genérico *"Não foi possível salvar o lançamento. Tente novamente."*. Adicionalmente, lançamentos desproporcionais já persistidos geraram um *Valor Investido* de `R$ 2.000.000.000.128,00` e um *Preço Médio* surreal de `R$ 500 bilhões`, corrompendo totalmente a inteligência financeira do sistema.
* **Status:** **Reprovado** (Vinculado ao defeito **DEF-02**).

#### CT-12: Criação de Carteiras Duplicadas com o Mesmo Nome no Mesmo Usuário
* **Requisitos Associados:** RF-005 (Gestão de Carteiras) e RN-003 (Unicidade de Carteiras por Usuário).
* **Objetivo:** Avaliar se o sistema bloqueia a criação de carteiras homônimas no mesmo perfil de usuário.
* **Passos para Execução:**
  1. Acessar o menu "Carteiras".
  2. Clicar em "+ Nova carteira" e cadastrar o nome "carteira teste".
  3. Clicar novamente em "+ Nova carteira", preencher o mesmo nome "carteira teste" e salvar.
  4. Observar a grade de carteiras disponíveis.
* **Resultado Esperado:** O sistema deve validar a unicidade do nome da carteira para o usuário conectado, alertando que já existe uma carteira com essa nomenclatura e bloqueando a duplicidade.
* **Resultado Obtido:** O sistema aceitou o cadastro sem qualquer validação, gerando dois cards idênticos chamados "carteira teste". Isso cria ambiguidade crítica de usabilidade no seletor da navbar, onde o usuário não consegue discernir qual das duas carteiras homônimas está ativa.
* **Status:** **Reprovado** (Vinculado ao defeito **DEF-03**).

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Em conformidade rigorosa com a Fase 2 da instrução oficial da 3ª Bateria de Testes, formalizam-se abaixo os 3 defeitos detectados e evidenciados visualmente no Valora:

### Defeito Detectado: DEF-01

* **Título:** Ausência de limite de caracteres e quebra de linha no campo de edição de alerta provocando estouro de layout
* **Caso de Teste Relacionado:** CT-10
* **Requisitos Violados:** RF-016 (Edição de Alertas) e RNF-003 (Consistência de Interface)
* **Passos para Reprodução:**
  1. Na barra superior da aplicação, acessar a tela "Alertas".
  2. No card de alerta ("Oportunidade de compra: PETR4"), clicar em "Editar".
  3. Inserir uma sequência de caracteres contínuos sem espaços ("eeee...").
  4. Salvar as alterações e inspecionar visualmente o card.
* **Resultado Esperado:** O campo de edição deve possuir atributo `maxLength` para impedir textos excessivos e a classe CSS do card deve incluir regras de quebra forçada de palavras (`word-break: break-word` ou `overflow-wrap: anywhere`), mantendo o conteúdo confinado ao container.
* **Resultado Obtido:** O texto digitado ultrapassou a borda do card, estendendo-se horizontalmente sobre a área externa escura da tela e quebrando o layout da aplicação.
* **Evidência do Defeito:**
  * `evidencias/DEF01_alerta_estouro_layout_caracteres.png`: Captura do card de alertas demonstrando a cadeia de caracteres "e" vazando para fora da margem delimitadora.
* **Severidade:** **Média** (Defeito de usabilidade e responsividade visual).
* **Prioridade:** **Média** (Requer ajuste simples de CSS e restrição de input).
* **Status:** **Aberto**

---

### Defeito Detectado: DEF-02

* **Título:** Permissão de valores astronômicos em lançamentos causando erro de servidor e distorção total das métricas patrimoniais
* **Caso de Teste Relacionado:** CT-11
* **Requisitos Violados:** RF-007 (Lançamentos de Ativos), RNF-001 (Integridade e Robustez Financeira) e Princípios de BVA
* **Passos para Reprodução:**
  1. Abrir o modal "+ Lançamento" na aplicação web.
  2. Preencher Ativo como `PETR4`, Quantidade como `2` e Preço unitário como `999999999999` (R$ 999 bilhões).
  3. Observar a soma total calculada em `R$ 2.000.000.000.000,00` e clicar em "Salvar".
  4. Analisar a resposta de erro retornada no modal.
  5. Navegar até a tela "Ativos" para inspecionar os números consolidados de patrimônio.
* **Resultado Esperado:** O formulário de lançamentos deve aplicar validação de valor-limite máximo (ex: teto de R$ 1 milhão por ativo) ou alertar inconsistência com o preço de mercado da B3, bloqueando a submissão de valores absurdos. Em caso de dados anômalos, o backend deve retornar código HTTP 400 amigável.
* **Resultado Obtido:** O formulário permitiu submeter R$ 2 trilhões, estourando os tipos numéricos do banco de dados e disparando a mensagem de erro: *"Não foi possível salvar o lançamento. Tente novamente."*. Adicionalmente, nos lançamentos já salvos com valores anômalos, a tela de ativos exibiu um *Valor Investido* de **R$ 2.000.000.000.128,00** e um *Preço Médio* de **R$ 500 bilhões por ação**, gerando distorção patrimonial catastrófica na carteira.
* **Evidências do Defeito:**
  * `evidencias/DEF02_lancamento_valor_astronomico_erro.png`: Modal "Adicionar Lançamento" com preço de R$ 999 bilhões e erro vermelho de falha ao salvar.
  * `evidencias/DEF02_patrimonio_distorcido_valor_absurdo.png`: Tela de Ativos exibindo Valor Investido de R$ 2 trilhões e Preço Médio de R$ 500 bilhões.
* **Severidade:** **Alta** (Compromete a confiabilidade dos dados contábeis e quebra a persistência do backend).
* **Prioridade:** **Alta** (Urgente para salvaguardar a integridade das fórmulas de rentabilidade e tipos de dados no banco).
* **Status:** **Aberto**

---

### Defeito Detectado: DEF-03

* **Título:** Ausência de validação de unicidade de nomes de carteiras gerando duplicidade e ambiguidade no seletor de navegação
* **Caso de Teste Relacionado:** CT-12
* **Requisitos Violados:** RF-005 (Gestão de Carteiras) e RN-003 (Unicidade de Carteiras por Usuário)
* **Passos para Reprodução:**
  1. Acessar a tela "Carteiras" na aplicação.
  2. Cadastrar uma carteira com o nome `carteira teste`.
  3. Clicar novamente em "+ Nova carteira" e cadastrar outro registro com o nome idêntico `carteira teste`.
  4. Acessar o seletor de carteiras no topo da tela (navbar).
* **Resultado Esperado:** O sistema deve verificar a existência prévia de carteira com a mesma denominação para o usuário ativo e impedir o cadastro duplicado, exibindo aviso informativo (ex: *"Você já possui uma carteira chamada 'carteira teste'"*).
* **Resultado Obtido:** A aplicação permitiu o cadastramento irrestrito de carteiras homônimas, exibindo dois cards gêmeos "carteira teste". No seletor rápido do topo, ambas aparecem indistinguíveis, impossibilitando o usuário de identificar qual carteira está sendo manipulada.
* **Evidência do Defeito:**
  * `evidencias/DEF03_carteiras_duplicadas_mesmo_nome.png`: Tela Carteiras apresentando dois cartões idênticos com o nome "carteira teste".
* **Severidade:** **Média** (Ambiguidade de navegação e risco de associação incorreta de investimentos).
* **Prioridade:** **Alta** (Necessária para garantir a integridade relacional entre carteiras, lançamentos e ativos).
* **Status:** **Aberto**

---

## 4. INDICADORES DE QUALIDADE E CONFORMIDADE (ISTQB & ISO/IEC 25010)

### 4.1 Métricas de Execução da 3ª Bateria
* **Total de Casos de Teste Mapeados e Executados:** 12
* **Casos de Teste Aprovados:** 9 (75,00%)
* **Casos de Teste Reprovados:** 3 (25,00%)
* **Casos de Teste Bloqueados:** 0 (0,00%)
* **Total de Defeitos Críticos Registrados:** 3 (DEF-01, DEF-02 e DEF-03)

### 4.2 Avaliação segundo as Dimensões da ISO/IEC 25010
| Característica de Qualidade | Grau de Maturidade | Análise Técnica e Diagnóstico |
| :--- | :---: | :--- |
| **Adequação Funcional** | **Bom** | Integração em tempo real com cotações da B3 e cálculos de preço-teto Bazin operam conforme especificado. |
| **Confiabilidade & Integridade** | **Atenção** | A falta de restrição para números astronômicos (DEF-02) e duplicidade de carteiras (DEF-03) expõe fraquezas na consistência dos dados contábeis. |
| **Usabilidade & Acessibilidade** | **Atenção** | Interface moderna com tema escuro elegante, porém prejudicada pelo vazamento de texto no card de alertas (DEF-01) e ambiguidade no seletor de carteiras. |
| **Eficiência de Desempenho** | **Excelente** | Resposta rápida nas consultas de ativos e carregamento ágil das telas publicadas na Vercel. |

### 4.3 Parecer Técnico e Recomendações
O sistema **Valora** apresenta uma proposta visual atraente e recursos analíticos sofisticados para o mercado de ações brasileiro. Para que a solução atinja grau institucional de qualidade, recomenda-se à equipe de engenharia:
1. **Sanitização de Valores Financeiros:** Impor regras estritas de valor-limite nos campos de preço e quantidade, alinhando os lançamentos a parâmetros reais de mercado.
2. **Unicidade de Carteiras:** Adicionar índice único composto (`UNIQUE(user_id, nome)`) no banco de dados e validação correspondente no formulário frontend.
3. **Refinamento CSS:** Aplicar `overflow-wrap: anywhere` em todos os blocos de texto dinâmicos da plataforma.
