# Relatório de Testes de Software — 4ª Bateria (v4.0)

**Sistema Avaliado:** Sentinel: ITAM + RMM (Gestão de Ativos de TI e Monitoramento Remoto)  
**Versão Avaliada:** 4.0 (Quarta Bateria de Testes / Homologação Web e Registro de Defeitos)  
**Ambiente de Teste:** Web Local / Produção (SentinelWeb — React 19 / Vite / Node.js)  
**Credenciais de Acesso Utilizadas:** E-mail: `admin@sentinel.com` | Senha: `admin` *(Perfil Administrador)*  
**Data da Execução:** 11 de novembro de 2026  
**Autores do Sistema Avaliado:** Paulo Eduardo Almeida da Silva e João Pedro Azevedo  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos de Software (ERS Sentinel v1.1 - 02/11/2026), Relatório da 3ª Bateria (v3.0 - 06/11/2026) e Instrução Normativa PDS Bloco 3 e Bloco 4  

---

## 1. Caracterização do Sistema e Metodologia

O **Sentinel** é uma plataforma corporativa integrada para Gestão de Ativos de TI (*ITAM*) e Monitoramento e Gerenciamento Remoto (*RMM*), abrangendo controle de ciclo de vida de computadores, postos de trabalho, estoque, licenças de software, gestão de colaboradores e governança de usuários administradores e técnicos.

### Objetivos da 4ª Bateria:
1. **Reverificação dos Defeitos da 3ª Bateria:** Reavaliar o cadastro de usuários com domínios tipográficos (`RF-004`, antigo `DEF-01`), o tratamento de strings extensas na ficha de ativos (`RF-010`/`RF-015`, antigo `DEF-02`) e a contenção visual de notas na entrega de computadores (`RF-012`/`RF-015`, antigo `DEF-03`, agora na aba `Responsáveis`).
2. **Validação de Regras de Custódia e Ciclo de Vida (`RF-012`, `RN-007`, `RN-026`):** Testar a entrega de computador (`MAC 0001`) verificando a coerência do `Status após a entrega` e validar o bloqueio de desativação/exclusão de colaborador que possui equipamento vinculado.
3. **Homologação do Módulo de Postos de Trabalho (`RF-018`, `RF-020`):** Validar o cadastro de novo posto (`N`) e a atribuição de ocupante (`PESSOA2`) com atualização dos indicadores de ocupação.

---

## 2. Bloco 3: Especificação e Execução dos Testes

Abaixo apresenta-se o quadro consolidado dos **7 casos de teste** executados na versão 4.0 pelo perfil Administrador (`admin@sentinel.com`):

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-001<br>RF-006 | Autenticação com `admin@sentinel.com` / `admin` e navegação entre `Computadores`, `Postos`, `Colaboradores` e `Usuários`. | Manter sessão administrativa autenticada e carregar rotas e totalizadores sem erros. | Sessão ativa com acesso completo e renderização estável dos módulos avaliados. | **Aprovado** | — |
| **CT-02** | RF-010<br>RNF-004 | Cadastro do computador `MAC 0001` (`MacBook Air`, série `49856934857`, `Número do pedido` com sequência extensa de dígitos `1`, `Valor: R$ 0,10`) e abertura da ficha. | Persistir o computador e aplicar quebra automática de linha na grade de detalhes sem estouro lateral. | Ativo cadastrado e exibido com quebra limpa em 2 linhas no campo `Número do pedido` *(form ainda sem máscara/limite de dígitos)*. Evidência: `OK_ficha_mac0001_detalhes_wrap.png`. | **Aprovado** | — |
| **CT-03** | RF-012<br>RN-007 | Em `MAC 0001` → `Entregar computador`, selecionar `Colaborador: PESSOA2`, definir `Status após a entrega = Inutilizável` e confirmar entrega (`11/11/2026`). | Impedir entrega vinculada ao status `Inutilizável`, restringindo a custódia ativa a estados operacionais válidos. | Sistema permitiu concluir a entrega marcando o computador como `● Inutilizável` enquanto exibe `Responsáveis: PESSOA2`. | **Reprovado** | **DEF-03** *(Novo)* |
| **CT-04** | RF-012<br>RF-015<br>RNF-004 | **Reteste V3 DEF-03:** Inserir sequência contínua sem espaços (`sssss...`) no campo `Notas` de `Entregar computador` (`MAC 0001`) e verificar aba `Responsáveis`. | Limitar caracteres e aplicar quebra de palavra CSS mantendo o texto contido dentro do card de `PESSOA2`. | Embora a aba `Posse` tenha sido renomeada para `Responsáveis`, a nota contínua ainda rompe a borda direita do card e vaza fora da tela. | **Reprovado** | **DEF-02** *(Persistente)* |
| **CT-05** | RN-026<br>RN-001 | Em `Colaboradores`, tentar desativar e/ou excluir o colaborador que possui computador vinculado sob sua responsabilidade. | Bloquear desativação e exclusão enquanto houver ativo vinculado em posse do colaborador. | O sistema bloqueou corretamente a desativação/exclusão do colaborador vinculado ao computador, garantindo integridade referencial. | **Aprovado** | — |
| **CT-06** | RF-018<br>RF-020 | Em `Postos`, cadastrar o posto `N` (`Depósito de TI`) via `Novo posto` e vincular `PESSOA2` (`Turno: S`, `Data: 11/11/2026`) via `Adicionar ao posto`. | Criar o posto (`Sem uso`), atualizar para `Ocupado` com `PESSOA2` e recalcular os KPIs (`Ocupados: 1`, `Sem uso: 0`). | Fluxo concluído com atualização imediata da tabela e KPIs (`Turno` em texto livre conforme `RF-020`; obs.: `Nome` aceitou 1 caractere `"N"`). Evidência: `OK_postos_ocupado_pessoa2.png`. | **Aprovado** | — |
| **CT-07** | RF-004<br>RF-005<br>RNF-006 | **Reteste V3 DEF-01:** Em `Gestão > Usuários`, cadastrar novo usuário (`teste teste`, cargo `Técnico`) com e-mail fictício/tipográfico contendo múltiplas letras `"l"` (`teste@gmaillll.com`, análogo a `gmailll`). | Rejeitar domínios tipográficos/inexistentes ou exigir ativação prévia por e-mail antes de ativar a conta. | Sistema aceitou o cadastro sem bloqueio, mantendo 4 usuários ativos — `TESTE` (`teste@gmailll.com`) e o novo `teste teste` (`@gmaillll.com`, `Senha temporária`). | **Reprovado** | **DEF-01** *(Persistente)* |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (DEF-01 — Persistente da 3ª Bateria)
* **Título:** Cadastro de usuários continua aceitando e-mails fictícios com domínio tipográfico inválido (`@gmailll` / `@gmaillll.com`) sem validação rigorosa nem confirmação.
* **Caso de Teste Relacionado:** CT-07
* **Requisitos Violados:** RF-004 (Gestão de usuários), RF-005 (Definição e envio de senha via e-mail) e RNF-006 (Segurança e integridade cadastral).
* **Ambiente de Ocorrência:** Módulo `Gestão > Usuários` (`+ Novo usuário`).
* **Passos para Reprodução:**
  1. Autenticar-se com a conta administradora (`admin@sentinel.com` / `admin`).
  2. Acessar **Gestão > Usuários** no menu lateral esquerdo.
  3. Clicar no botão **+ Novo usuário**, informar Nome `teste teste`, Cargo `Técnico` e inserir e-mail com erro tipográfico evidente em domínio (`teste@gmaillll.com`, variante de `gmailll`).
  4. Salvar o formulário e consultar a tabela de usuários.
* **Resultado Esperado:** O sistema deve validar o domínio do e-mail (rejeitando typosquatting evidente ou domínios sem registro MX válido) e exigir confirmação/ativação antes de tornar a conta operacional.
* **Resultado Obtido:** O defeito registrado na 3ª bateria (`TESTE` — `teste@gmailll.com`) persiste na versão 4.0: foi possível cadastrar um novo usuário (`teste teste`, badge `Senha temporária`, status `● Ativo`), elevando a listagem para 4 contas ativas com endereços tipográficos inexistentes.
* **Impacto no Sistema:** Criação de contas operacionais inacessíveis para envio de senha temporária/recuperação (`RF-005`) e risco de envio de credenciais para domínios maliciosos semelhantes (*typosquatting*).
* **Evidência do Defeito:**
  * `evidencias/DEF01_usuarios_email_ficticio_gmailll_persistente.png`
* **Severidade:** **Média** (Vulnerabilidade cadastral e perda de entregabilidade de credenciais, persistente entre versões).
* **Prioridade:** **Alta** (Risco de integridade de acesso administrativo e técnico).
* **Status:** **Aberto** *(Persistente desde V3.0)*

---

### 🔴 Defeito 02 (DEF-02 — Persistente da 3ª Bateria)
* **Título:** Observação contínua sem espaços no campo `Notas` da entrega de computador rompe o card de custódia e vaza horizontalmente na aba `Responsáveis`.
* **Caso de Teste Relacionado:** CT-04
* **Requisitos Violados:** RF-012 (Entrega de ativo), RF-015 (Ficha do ativo — aba de posse/responsáveis) e RNF-004 (Usabilidade, responsividade e integridade visual).
* **Ambiente de Ocorrência:** Ficha do Computador (`MAC 0001`) → Aba **`Responsáveis`** (antiga aba `Posse`).
* **Passos para Reprodução:**
  1. Abrir a ficha do computador `MAC 0001` e clicar em **Entregar**.
  2. Selecionar o colaborador `PESSOA2` e informar datas de entrega/devolução (`11/11/2026`).
  3. No campo **Notas**, inserir sequência contínua de letras sem espaços (`ssssssss...`).
  4. Confirmar a entrega e acessar a aba **Responsáveis 1** na ficha do ativo.
* **Resultado Esperado:** Limitar o tamanho de entrada no formulário (`maxLength`) e aplicar quebra forçada de linha via CSS (`overflow-wrap: anywhere` / `break-all`) dentro do card de `PESSOA2`, preservando a largura do container.
* **Resultado Obtido:** Embora a aba `Posse` da V3 tenha sido renomeada para `Responsáveis`, o defeito de layout permanece sem correção: a linha `desde 11/11/2026 · devolução prevista para 11/11/2026 · ssssssss...` ultrapassa a borda direita do card e transborda para fora dos limites visíveis da tela.
* **Impacto no Sistema:** Quebra visual severa da aba de rastreabilidade de posse do ativo e surgimento de rolagem horizontal indesejada na ficha do equipamento.
* **Evidência do Defeito:**
  * `evidencias/DEF02_responsaveis_estouro_notas_entrega_persistente.png`
* **Severidade:** **Média** (Quebra de layout persistente que degrada a visualização da custódia do ativo).
* **Prioridade:** **Alta** (Correção recorrente pendente desde a bateria anterior).
* **Status:** **Aberto** *(Persistente desde V3.0)*

---

### 🔴 Defeito 03 (DEF-03 — Novo na 4ª Bateria)
* **Título:** Sistema permite entregar computador a colaborador atribuindo `Status após a entrega = Inutilizável`, gerando estado operacional contraditório de custódia ativa.
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RF-012 (Entrega de ativo) e RN-007 (Status na posse — coerência de ciclo de vida do ativo entregue).
* **Ambiente de Ocorrência:** Ficha do Computador (`MAC 0001`) → Drawer **`Entregar computador`** e cabeçalho da ficha do ativo.
* **Passos para Reprodução:**
  1. Cadastrar ou selecionar o computador disponível `MAC 0001` (`Apple MacBook Air`, série `49856934857`).
  2. Clicar no botão **Entregar** na ficha do ativo.
  3. Selecionar `Colaborador: PESSOA2`, alterar o seletor **Status após a entrega** para **`Inutilizável`**, informar `Devolução prevista: 11/11/2026` e `Data da entrega: 11/11/2026`.
  4. Confirmar a entrega e inspecionar o cabeçalho e a aba **Responsáveis** da ficha de `MAC 0001`.
* **Resultado Esperado:** Embora a `RN-007` permita escolha de status na entrega (vedando explicitamente status de estoque), a operação de entregar equipamento em custódia/empréstimo a colaborador não deve permitir definir o status pós-entrega como `Inutilizável`, restringindo a lista a estados compatíveis com uso ativo ou exigindo fluxo específico de manutenção/baixa antes de qualquer vínculo de posse.
* **Resultado Obtido:** O formulário aceitou a combinação `Colaborador: PESSOA2` com `Status após a entrega: Inutilizável` e prazo de devolução prevista. Na ficha resultante (`MAC 0001`), o equipamento passa a exibir simultaneamente **`Status: ● Inutilizável`** e **`Responsáveis: PESSOA2`**, com posse aberta ativa e botão `Devolver`.
* **Observação Complementar:** No modal `Novo computador`, o campo `Número do pedido` aceitou dezenas de dígitos contínuos (`1111...`) sem limite/máscara e `Valor da compra: R$ 0,10`, embora a grade da ficha já contenha a string com quebra em 2 linhas.
* **Evidência do Defeito:**
  * `evidencias/DEF03_entregar_computador_status_inutilizavel.png` *(Seleção no drawer de entrega)*
  * Estado resultante visível na Figura 2 (`evidencias/DEF02_responsaveis_estouro_notas_entrega_persistente.png`, cabeçalho `Status: ● Inutilizável` + `Responsáveis: PESSOA2`)
* **Severidade:** **Alta** (Inconsistência de regra de negócio e corrupção semântica do ciclo de vida do patrimônio).
* **Prioridade:** **Alta** (Impede integridade confiável entre métricas de ativos inutilizáveis e ativos em uso).
* **Status:** **Aberto** *(Novo achado na V4.0)*

---

## 4. Indicadores de Qualidade e Conformidade (ISTQB & ISO/IEC 25010)

### 4.1 Métricas de Execução da 4ª Bateria
* **Total de Casos de Teste Mapeados e Executados:** 7
* **Casos de Teste Aprovados:** 4 (57,1%) — `CT-01`, `CT-02`, `CT-05`, `CT-06`
* **Casos de Teste Reprovados:** 3 (42,9%) — `CT-03`, `CT-04`, `CT-07`
* **Casos de Teste Bloqueados:** 0 (0,0%)
* **Total de Defeitos Registrados:** 3 (`DEF-01` e `DEF-02` persistentes da V3.0; `DEF-03` novo achado da V4.0)

### 4.2 Análise Comparativa de Evolução (v3.0 vs v4.0)

| Aspecto Auditado | 3ª Bateria (v3.0) | 4ª Bateria (v4.0) | Parecer Evolutivo |
| :--- | :---: | :---: | :--- |
| **Bloqueio de Colaborador com Ativo (`RN-026`)** | Não testado diretamente | **Aprovado (`CT-05`)** | Sistema barrou corretamente a desativação e exclusão de colaborador com computador vinculado. |
| **Postos de Trabalho e Ocupantes (`RF-018`/`RF-020`)** | Não auditado em campo | **Aprovado (`CT-06`)** | Cadastro do posto `N` e vinculação de `PESSOA2` atualizaram KPIs e tabela corretamente. |
| **Quebra de Texto na Ficha Detalhes (`DEF-02` V3)** | Reprovado (`Notas` V3) | **Mitigado na Grade (`CT-02`)** | Campo `Notas` em Detalhes não foi retestado diretamente; porém, `Número do pedido` longo aplicou quebra em 2 linhas com sucesso. |
| **Validação de E-mail em Usuários (`RF-004`)** | Reprovado (`DEF-01` V3) | **Reprovado (`DEF-01` V4)** | **Não corrigido:** aceitou novo cadastro `teste teste` com domínio tipográfico (`@gmaillll.com`), ao lado de `TESTE` (`teste@gmailll.com`). |
| **Estouro de Notas na Entrega (`Posse` → `Responsáveis`)** | Reprovado (`DEF-03` V3) | **Reprovado (`DEF-02` V4)** | **Não corrigido:** aba foi renomeada para `Responsáveis`, mas cadeia contínua (`ssss...`) segue rompendo o card lateralmente. |
| **Coerência de Status na Entrega (`RF-012`/`RN-007`)** | Entrega padrão `EM USO` | **Reprovado (`DEF-03` V4)** | **Novo achado:** entrega aceitou `Status após a entrega = Inutilizável`, mantendo ativo inutilizável com responsável ativo. |

### 4.3 Parecer Técnico e Recomendações de Engenharia
O **Sentinel** demonstrou evolução positiva na proteção referencial de colaboradores com ativos vinculados (`RN-026` aprovado), na operação do módulo de `Postos` (`RF-018`/`RF-020`) e na contenção visual da grade principal da ficha de computadores. Contudo, dois defeitos da 3ª bateria permanecem sem correção (`DEF-01` em Usuários e `DEF-02` na aba `Responsáveis`), acompanhados de uma brecha crítica de regra de negócio na transição de status durante a entrega (`DEF-03`).

Recomenda-se à equipe de desenvolvimento:
1. **Sanar imediatamente DEF-01 (Validação de E-mail e Ativação):** Bloquear domínios tipográficos ou inexistentes no cadastro de usuários (verificação MX no backend + confirmação obrigatória ou alerta no frontend antes de ativar `Senha temporária`).
2. **Sanar imediatamente DEF-02 (Contenção CSS em `Responsáveis`):** Limitar o input `Notas` da entrega (`maxLength={255}`) e aplicar `break-all` / `overflow-wrap: anywhere` + `min-w-0` no container flex/card da aba `Responsáveis`.
3. **Corrigir DEF-03 (Restrição de Status em `Entregar computador`):** Filtrar as opções de `Status após a entrega` no backend e na UI para permitir apenas estados compatíveis com custódia ativa (vedando tanto status de estoque/`Disponível` quanto `Inutilizável`).
