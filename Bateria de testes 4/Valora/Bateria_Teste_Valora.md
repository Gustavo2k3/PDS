# Relatório de Testes de Software — 4ª Bateria (v4.0)

**Sistema Avaliado:** Valora: Ferramenta de Apoio a Investimentos  
**Versão Avaliada:** 4.0 (Quarta Bateria de Testes / Homologação Web e Registro de Defeitos)  
**Ambiente de Teste:** Produção Web ([https://investvalora.vercel.app/](https://investvalora.vercel.app/)) — Supabase / PostgreSQL  
**Data da Execução:** 11 de novembro de 2026  
**Autores do Sistema Avaliado:** Lucas Freitas Fé Silva, David Oliveira, Ricardo Gabriel e Maria Eduarda Viana  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos de Software (ERS Valora v1.0 - Minuta 09/10/2026) e Relatório de Testes do Valora (Semana 4)  

---

## 1. Caracterização do Sistema e Metodologia

O **Valora** é uma plataforma web voltada ao acompanhamento e apoio à decisão em investimentos mobiliários brasileiros (Ações B3, Fundos Imobiliários e Renda Fixa), oferecendo gestão de carteiras múltiplas, consolidação de posições, preço médio, cálculo de valuation/preço-teto (ex: Bazin), Score Valora e central de alertas financeiros, operando com autenticação via e-mail/OAuth2 e banco PostgreSQL (Supabase).

### Objetivos da 4ª Bateria:
1. **Reverificação dos Defeitos da 3ª Bateria:** Reavaliar os apontamentos críticos anteriores que não haviam sido cobertos pelo relatório de regressão dos autores (Semana 4), especificamente o estouro de texto em **Alertas** e a duplicidade de nomes na criação de **Carteiras**.
2. **Validação de Fluxos de Lançamento e Posições (`RF-020`, `RN-004`):** Conferir a exatidão dos cálculos de posição e preço médio para compras padrão na B3 (`PETR4`) e auditar as validações preventivas de entrada e usabilidade no modal **"Adicionar Lançamento"**.
3. **Conformidade de Interface (`ERS Seção 6.2`):** Verificar legibilidade, contenção de texto em cards, prevenção de estados inválidos nos botões de ação e clareza visual nos gráficos de aportes.

---

## 2. Bloco 3: Especificação e Execução dos Testes

Abaixo apresenta-se o quadro consolidado dos 6 casos de teste executados na versão 4.0:

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-006<br>RF-020<br>RN-004 | Lançamento manual de compra de `PETR4` (2 cotas a R$ 43,55 em 11/11/2026) e conferência nas abas `Ativos > Posições` e `Ativos > Lançamentos`. | Calcular Patrimônio Total (`R$ 87,10`), Valor Investido (`R$ 87,10`), Preço Médio (`R$ 43,55`) e listar a ordem na tabela de Renda Variável. | Cálculos patrimoniais, DY (`8,15%`), variação (`0,00%`) e histórico de lançamentos exibidos com exatidão matemática. | **Aprovado** | — |
| **CT-02** | RF-021<br>RN-003 | Verificação da consolidação patrimonial em `Minha Carteira` sem lançamentos anômalos acumulados (reteste de sanidade após V3). | Exibir métricas coerentes com as posições ativas da carteira selecionada (`R$ 87,10` para 2 unidades de `PETR4`). | Métricas de patrimônio e ganho de capital operam de forma coerente na carteira limpa, sem distorções numéricas. | **Aprovado** | — |
| **CT-03** | RF-017<br>RF-019<br>Seção 6.2 | Reteste de edição do alerta `"Oportunidade de compra: PETR4"` inserindo cadeia contínua longa sem espaços (`eeee...`) na descrição. | Impor `maxLength` no input e aplicar `overflow-wrap: anywhere` / `word-break: break-word` para manter o texto confinado ao card. | O texto contínuo vaza pela borda direita do card, ultrapassa a área da tela e gera barra de rolagem horizontal na página. | **Reprovado** | **DEF-01** *(Persistente)* |
| **CT-04** | RF-020<br>RN-010<br>UC-03 | Reteste de criação de novas carteiras na aba `Carteiras` informando nome idêntico (`Minha Carteira`) e a mesma cor amarela. | Bloquear o cadastro duplicado com mensagem de conflito para o mesmo usuário, garantindo identificação inequívoca. | Sistema permitiu criar múltiplas carteiras com o mesmo nome (`Minha Carteira`) e mesma cor, gerando 3 cards indistinguíveis. | **Reprovado** | **DEF-02** *(Persistente)* |
| **CT-05** | RF-020<br>UC-03<br>Seção 6.2 | Inspeção preventiva do modal `"Adicionar Lançamento"` com `Quantidade = 0`, `Valor total = R$ 0,00` e campo `Data da transação`. | Manter botão `Salvar` visualmente desabilitado (`disabled`) enquanto quantidade ou total forem zero e impor restrição visual `max` no calendário contra datas futuras. | Botão azul `Salvar` permanece ativo e clicável mesmo com `Quantidade 0` (`R$ 0,00`), e o campo de data não exibe restrição visual contra datas futuras. | **Reprovado** | **DEF-03** *(Novo)* |
| **CT-06** | RF-002<br>RF-005 | Autenticação de sessão (`Gustavo Sousa`) e navegação entre módulos (`Início`, `Ativos`, `Carteiras`, `Alertas`). | Manter sessão ativa entre navegações e carregar corretamente os módulos previstos no fluxo da ERS. | Navegação estável e preservação de sessão autenticada em todas as rotas testadas. | **Aprovado** | — |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (DEF-01 — Persistente da 3ª Bateria)
* **Título:** Ausência de limite de caracteres e quebra de linha na descrição de alertas provocando estouro de layout e barra de rolagem horizontal.
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RF-017 (Configuração de alertas financeiros), RF-019 (Histórico de alertas) e Seção 6.2 da ERS (Legibilidade e consistência de interface).
* **Ambiente de Ocorrência:** Painel Web (`/alertas` — `"Alertas e notificações"`), Carteira `"carteira teste"`.
* **Passos para Reprodução:**
  1. Acessar [https://investvalora.vercel.app](https://investvalora.vercel.app) com sessão autenticada.
  2. Selecionar a carteira `"carteira teste"` no seletor superior e abrir a tela de **Alertas** (ícone de sino).
  3. Localizar o card `"Oportunidade de compra: PETR4"` e clicar no botão **Editar**.
  4. Preencher ou manter uma sequência contínua de caracteres sem espaços (`eeeeeeee...`) no campo de descrição.
  5. Salvar as alterações e inspecionar o card exibido em `"Alertas e notificações"`.
* **Resultado Esperado:** O campo de edição deve limitar a quantidade de caracteres (`maxLength`) e o container do card deve possuir regra CSS de quebra de palavra (`overflow-wrap: anywhere` ou `word-break: break-all`), mantendo o texto dentro das margens do cartão.
* **Resultado Obtido:** O defeito registrado na 3ª Bateria não foi corrigido: o texto longo contínuo ultrapassa o limite direito do card, vaza por toda a lateral direita da interface e cria uma barra de rolagem horizontal indesejada na parte inferior da página.
* **Impacto no Sistema:** Quebra severa do alinhamento visual da página de alertas e degradação da experiência de uso em desktop e telas menores.
* **Evidência do Defeito:**
  * `evidencias/DEF01_alertas_estouro_layout_persistente.png`
* **Severidade:** **Média** (Defeito de usabilidade e quebra de layout persistente entre versões).
* **Prioridade:** **Média** (Correção simples de CSS e restrição de formulário).
* **Status:** **Aberto** *(Persistente desde V3.0)*

---

### 🔴 Defeito 02 (DEF-02 — Persistente da 3ª Bateria)
* **Título:** Sistema permite criar múltiplas carteiras duplicadas com mesmo nome e cor, gerando ambiguidade crítica na tela Carteiras e no seletor global.
* **Caso de Teste Relacionado:** CT-04
* **Requisitos Violados:** RF-020 (Gerenciamento da carteira), RN-010 (Associação da carteira ao usuário) e UC-03 (Gerenciar carteira).
* **Ambiente de Ocorrência:** Painel Web (`/carteiras` — `"Carteiras"` e barra de navegação superior).
* **Passos para Reprodução:**
  1. No menu lateral esquerdo, acessar a aba **Carteiras**.
  2. Clicar no botão **+ Nova carteira**.
  3. Informar exatamente o mesmo nome da carteira principal existente (**`Minha Carteira`**) e manter a mesma cor amarela.
  4. Salvar a nova carteira e repetir o processo mais uma vez com os mesmos dados.
  5. Observar os cartões exibidos na tela `"Carteiras"` e o menu suspenso no canto superior esquerdo.
* **Resultado Esperado:** O sistema deve validar a unicidade dos nomes de carteira por usuário (inclusive protegendo `"Minha Carteira"`), recusando duplicatas e exibindo mensagem explicativa (ex: *"Já existe uma carteira cadastrada com esse nome"*).
* **Resultado Obtido:** O defeito da 3ª Bateria persiste: foi possível cadastrar duas novas cópias idênticas da carteira `"Minha Carteira"` com a mesma cor amarela, exibindo 3 cartões idênticos lado a lado na grade e tornando impossível distingui-las no seletor suspenso superior.
* **Impacto no Sistema:** Elevado risco de erro operacional pelo investidor, que pode registrar compras e vendas na carteira errada por não conseguir diferenciá-las no seletor superior.
* **Evidência do Defeito:**
  * `evidencias/DEF02_carteiras_duplicadas_mesmo_nome_e_cor.png`
* **Severidade:** **Média** (Ambiguidade funcional que compromete a gestão multicarteira).
* **Prioridade:** **Alta** (Urgente para garantir integridade organizacional entre carteiras e lançamentos).
* **Status:** **Aberto** *(Persistente desde V3.0)*

---

### 🔴 Defeito 03 (DEF-03 — Novo na 4ª Bateria)
* **Título:** Modal "Adicionar Lançamento" mantém botão Salvar visualmente habilitado com Quantidade 0 e não apresenta bloqueio visual contra datas futuras.
* **Caso de Teste Relacionado:** CT-05
* **Requisitos Violados:** RF-020 (Cadastro de posições — critérios de validação de entrada), UC-03 (Fluxo alternativo de tratamento de entradas inválidas) e Seção 6.2 da ERS (Prevenção de erros e consistência de interface).
* **Ambiente de Ocorrência:** Painel Web — Modal `"Adicionar Lançamento"` (`+ Lançamento`).
* **Passos para Reprodução:**
  1. No cabeçalho superior direito de qualquer página autenticada, clicar em **+ Lançamento**.
  2. Manter a aba **Compra**, selecionar Tipo de ativo **Ações BR** e Ativo **PETR4**.
  3. Deixar o campo **Quantidade** zerado (`0`) com Preço `43,55` (observando `Valor total: R$ 0,00`).
  4. Inspecionar o estado do botão primário **Salvar** e os atributos restritivos do campo **Data da transação** (`11 / 11 / 2026`).
* **Resultado Esperado:** O botão de submissão **Salvar** deve permanecer visualmente desabilitado (`disabled`) enquanto a quantidade for ≤ 0 ou o valor total for R$ 0,00, evitando submissões indevidas; adicionalmente, o seletor de data deve impor limite superior visual (`max={dataAtual}`) no input de calendário para impedir a seleção de datas futuras.
* **Resultado Obtido:** Com `Quantidade = 0` e `Valor total = R$ 0,00`, o botão **Salvar** continua visualmente ativo em azul sólido; além disso, o campo `Data da transação` apresenta calendário padrão sem restrição visual aparente (`max`) bloqueando datas posteriores a `11/11/2026`.
* **Observação Complementar de Interface:** Na aba `Ativos > Lançamentos`, o gráfico `"Consolidação de aportes"` renderiza barra única com largura excessiva (~80% da área de plotagem) quando há apenas 1 mês lançado (`11/26`), carecendo de `maxBarSize`.
* **Impacto no Sistema:** Induz o usuário ao erro de tentar gravar operações sem quantidade financeira e deixa brecha visual no seletor de datas para lançamentos retroativos/futuros inconsistentes.
* **Evidência do Defeito:**
  * `evidencias/DEF03_lancamento_botao_salvar_ativo_qtd_zero_sem_bloqueio_data.png`
* **Severidade:** **Baixa** (Defeito de usabilidade preventiva e feedback de formulário).
* **Prioridade:** **Média** (Melhoria recomendada de validação reativa no frontend).
* **Status:** **Aberto**

---

## 4. Indicadores de Qualidade e Conformidade (ISTQB & ISO/IEC 25010)

### 4.1 Métricas de Execução da 4ª Bateria
* **Total de Casos de Teste Mapeados e Executados:** 6
* **Casos de Teste Aprovados:** 3 (50,0%)
* **Casos de Teste Reprovados:** 3 (50,0%)
* **Casos de Teste Bloqueados:** 0 (0,0%)
* **Total de Defeitos Registrados:** 3 (`DEF-01` e `DEF-02` persistentes da V3.0; `DEF-03` novo achado)

### 4.2 Análise Comparativa de Evolução (v3.0 vs v4.0)

| Aspecto Auditado | 3ª Bateria (v3.0) | 4ª Bateria (v4.0) | Parecer Evolutivo |
| :--- | :---: | :---: | :--- |
| **Cálculos de Posição Padrão (`PETR4`)** | Aprovado | **Aprovado** | Consolidação de Patrimônio Total, Preço Médio e DY operam com precisão. |
| **Estouro de Texto em Alertas (`DEF-01`)** | Reprovado | **Reprovado (DEF-01)** | **Não corrigido:** string contínua segue vazando para fora do card e gerando scroll horizontal. |
| **Unicidade de Carteiras (`DEF-02`)** | Reprovado | **Reprovado (DEF-02)** | **Não corrigido:** sistema permite duplicar até mesmo `"Minha Carteira"` com mesma cor. |
| **Validação Preventiva de Lançamento (`DEF-03`)** | Não auditado no estado `0` | **Reprovado (DEF-03)** | Botão `Salvar` ativo com `Qtd 0` (`R$ 0,00`) e input de data sem limite `max` visível. |

### 4.3 Parecer Técnico e Recomendações de Engenharia
O **Valora** mantém ótima precisão nos cálculos básicos de posições em renda variável (`PETR4`) e interface moderna. Entretanto, dois defeitos estruturais e visuais já documentados na 3ª Bateria (`DEF-01` e `DEF-02`) **permanecem sem correção** na versão em produção, somando-se à falta de validação preventiva no modal de lançamento (`DEF-03`).

Recomenda-se à equipe de desenvolvimento:
1. **Sanar imediatamente DEF-01 (CSS & Input em Alertas):** Adicionar `maxLength={200}` no campo de descrição e aplicar `break-all` / `overflow-wrap: anywhere` no container do texto dentro do card de alertas.
2. **Sanar imediatamente DEF-02 (Unicidade de Carteiras):** Criar constraint `UNIQUE (user_id, LOWER(TRIM(nome)))` no PostgreSQL/Supabase e validação explícita no modal `+ Nova carteira` para impedir homônimos.
3. **Aprimorar Validação Reativa em `+ Lançamento` (DEF-03):** Desabilitar o botão `Salvar` (`disabled={quantidade <= 0 || preco <= 0 || !ativo}`) e adicionar `max={hoje}` no `<input type="date">`, além de configurar `maxBarSize={64}` no gráfico `"Consolidação de aportes"`.
