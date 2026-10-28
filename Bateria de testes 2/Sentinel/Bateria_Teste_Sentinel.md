# Bateria de Testes de Software - PDS

**Projeto Avaliado:** Sentinel: ITAM + RMM (Gestão de Ativos de TI e Monitoramento Remoto)  
**Versão Avaliada:** 2.0 (Segunda Versão / Teste de Regressão e Evolução)  
**Data de Execução:** 28/10/2026  
**Autores do Sistema Avaliado:** Paulo Eduardo Almeida da Silva e João Pedro Azevedo  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Orientadora Acadêmica:** Professora Dianne Dias Silva  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Credenciais de Acesso Utilizadas:** E-mail: `admin@sentinel.local` | Senha: `admin123`  
**Documento de Requisitos de Referência:** [Sentinel_Elaboração da Especificação de Requisitos.pdf](Sentinel_Elabora%C3%A7%C3%A3o%20da%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf)  

---

## 1. APRESENTAÇÃO E OBJETIVO

Este documento formaliza a execução da **2ª Bateria de Testes de Software do sistema Sentinel: ITAM + RMM (PDS de Terceiros)**, executada sobre o protótipo funcional em ambiente local, em conformidade com as diretrizes do arquivo [Instrução.md](../Instrução.md).

O escopo avaliado na segunda versão contemplou:
1. **Módulo de Licenças de Software:** Validações de consistência cronológica e temporal no cadastro de novas licenças (datas de compra, vigência, vencimento e encerramento de contrato).
2. **Módulo de Estoque e Almoxarifado de TI:** Verificação do controle de saldo disponível nas saídas e entregas de consumíveis/periféricos (*Mouse USB*).
3. **Auditoria e Integridade Temporal de Movimentações:** Validação de restrição de datas retroativas na entrega de itens a colaboradores frente à data do sistema (*sysdate*).

O relatório segue estritamente o padrão normativo da disciplina de PDS:
- **Bloco 3: Especificação e Execução de Testes:** Detalhamento formal dos 4 casos de teste executados (3 Aprovados e 1 Reprovado).
- **Bloco 4: Registro e Classificação de Defeitos:** Registro do defeito identificado (DEF-01) com severidade, prioridade e evidências visuais.

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES

### 2.1 Resumo Geral da Execução

| ID do Teste | Requisito / Regra | Título do Cenário | Status Final | Defeito Vinculado |
| :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-023, RNF-013 | Validação Cronológica e Bloqueio de Licença com Data de Compra Posterior ao Vencimento | **Aprovado** | N/A |
| **CT-02** | RF-023, RNF-013 | Validação Temporal de Vigência e Bloqueio de Licença com Vencimento Retroativo | **Aprovado** | N/A |
| **CT-03** | RF-018, RF-020, RN-010 | Validação de Saldo e Bloqueio de Saída de Estoque Superior à Quantidade Disponível | **Aprovado** | N/A |
| **CT-04** | RF-018, RF-021, RNF-009 | Registro de Saída de Estoque com Data de Entrega Retroativa Anterior à Data Atual (< Sysdate) | **Reprovado** | DEF-01 |

---

### 2.2 Detalhamento dos Casos de Teste

#### Caso de Teste 01: Validação Cronológica e Bloqueio de Licença com Data de Compra Posterior ao Vencimento
* **Identificador:** CT-01
* **Requisitos Associados:** [RF-023](Sentinel_Elabora%C3%A7%C3%A3o%20da%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Cadastro de licenças) e [RNF-013](Sentinel_Elabora%C3%A7%C3%A3o%20da%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Usabilidade e mensagens de recusa informativas).
* **Objetivo:** Verificar se o sistema valida a cronologia das datas no modal "NOVA LICENÇA", impedindo que a data de vencimento seja anterior à data da compra do software.
* **Pré-condições:** Usuário autenticado como Administrador (`admin@sentinel.local`).
* **Dados de Entrada:**
  * Nome: `licença teste`
  * Categoria: `Design`
  * Fabricante: `Asus`
  * Quantidade comprada: `1`
  * Vencimento: `30/10/2026`
  * Encerramento: `04/11/2026`
  * Licenciado para: `123456`
  * E-mail do licenciado: `teste@gmail.com`
  * Data da compra: `19/11/2026` (Data futura posterior ao vencimento)
  * Valor da compra: `R$ 100,00`
* **Passos para Execução:**
  1. Acessar o SentinelWeb e navegar até o menu **Licenças**.
  2. Clicar em **"+ NOVA LICENÇA"**.
  3. Preencher os campos conforme os dados de entrada, definindo a data de compra como `19/11/2026` e vencimento como `30/10/2026`.
  4. Tentar submeter o formulário.
* **Resultado Esperado:** O sistema deve rejeitar o cadastro e exibir mensagem clara de erro alertando a inconsistência cronológica entre as datas.
* **Resultado Obtido:** O sistema bloqueou a criação e exibiu banner de erro em destaque: *"O vencimento (30/10/2026) não pode ser antes da data da compra (19/11/2026)."*, impedindo a inserção de dados inconsistentes.
* **Evidência de Execução:** `evidencias/CT01_nova_licenca_bloqueio_data_compra_futura.png` (Modal exibindo a mensagem de erro impeditiva em vermelho).
* **Status:** **Aprovado**

---

#### Caso de Teste 02: Validação Temporal de Vigência e Bloqueio de Licença com Vencimento Retroativo
* **Identificador:** CT-02
* **Requisitos Associados:** [RF-023](Sentinel_Elabora%C3%A7%C3%A3o%20da%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Cadastro de licenças) e [RNF-013](Sentinel_Elabora%C3%A7%C3%A3o%20da%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Usabilidade e consistência temporal).
* **Objetivo:** Verificar se o sistema bloqueia tentativas de registro de licença com datas de encerramento e vencimento anteriores à data de aquisição/compra.
* **Pré-condições:** Usuário autenticado como Administrador.
* **Dados de Entrada:**
  * Nome: `licença teste`
  * Categoria: `Design`
  * Fabricante: `Asus`
  * Quantidade comprada: `1`
  * Vencimento: `26/10/2026`
  * Encerramento: `15/10/2026`
  * Licenciado para: `123456`
  * E-mail do licenciado: `teste@gmail.com`
  * Data da compra: `31/10/2026`
  * Valor da compra: `R$ 100,00`
* **Passos para Execução:**
  1. No modal "NOVA LICENÇA", definir o vencimento para `26/10/2026`, encerramento para `15/10/2026` e data de compra para `31/10/2026`.
  2. Tentar confirmar a inclusão da licença.
* **Resultado Esperado:** O sistema deve validar a precedência temporal das datas de vigência e compra e bloquear o registro.
* **Resultado Obtido:** O sistema rejeitou a inclusão com o alerta: *"O vencimento (26/10/2026) não pode ser antes da data da compra (31/10/2026)."*, preservando a coerência temporal do inventário de software.
* **Evidência de Execução:** `evidencias/CT02_nova_licenca_bloqueio_vencimento_retroativo.png` (Bloqueio formal da licença com datas retroativas e conflitantes).
* **Status:** **Aprovado**

---

#### Caso de Teste 03: Validação de Saldo e Bloqueio de Saída de Estoque Superior à Quantidade Disponível
* **Identificador:** CT-03
* **Requisitos Associados:** [RF-018](Sentinel_Elabora%C3%A7%C3%A3o%20da%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Saída de estoque), [RF-020](Sentinel_Elabora%C3%A7%C3%A3o%20da%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Saldo disponível), [RN-010](Sentinel_Elabora%C3%A7%C3%A3o%20da%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Limite da saída) e [RNF-008](Sentinel_Elabora%C3%A7%C3%A3o%20da%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Transação com bloqueio e integridade).
* **Objetivo:** Verificar se o sistema impede saídas de itens de estoque com quantidade superior ao saldo físico disponível.
* **Pré-condições:** Item "Mouse USB" cadastrado no estoque com saldo de 20 unidades disponíveis (20 no total, 0 em uso).
* **Dados de Entrada:**
  * Item selecionado: `Mouse USB`
  * Destino: `COLABORADOR`
  * Colaborador: `PESSOA1 — pessoa1@gmail.com`
  * Quantidade solicitada: `70`
  * Data da entrega: `28/10/2026`
  * Observações: `teste`
* **Passos para Execução:**
  1. Acessar o módulo de **Estoque** e selecionar o item `Mouse USB`.
  2. Clicar na ação de **Entregar** unidades.
  3. Selecionar o colaborador `PESSOA1` e informar a quantidade de `70` unidades (superior ao saldo de 20).
  4. Clicar no botão **"ENTREGAR"**.
* **Resultado Esperado:** O sistema deve recusar a operação e exibir mensagem informando a insuficiência de saldo, impedindo estoque negativo.
* **Resultado Obtido:** A operação foi imediatamente bloqueada com o alerta em vermelho: *"Sem unidade suficiente de 'Mouse USB': a entrega pede 70 e há 20 disponíveis (20 no total, 0 em uso)."*, assegurando o cumprimento estrito da regra RN-010.
* **Evidência de Execução:** `evidencias/CT03_entrega_estoque_bloqueio_saldo_insuficiente.png` (Modal de entrega bloqueando a saída excedente com detalhamento do saldo).
* **Status:** **Aprovado**

---

#### Caso de Teste 04: Registro de Saída de Estoque com Data de Entrega Retroativa Anterior à Data Atual (< Sysdate)
* **Identificador:** CT-04
* **Requisitos Associados:** [RF-018](Sentinel_Elabora%C3%A7%C3%A3o%20da%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Saída de estoque), [RF-021](Sentinel_Elabora%C3%A7%C3%A3o%20da%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Histórico de movimentações) e [RNF-009](Sentinel_Elabora%C3%A7%C3%A3o%20da%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Auditoria fidedigna com registro de quem e quando).
* **Objetivo:** Avaliar se o sistema bloqueia ou restringe o lançamento de entregas de estoque com datas retroativas no passado em relação à data corrente (*sysdate* = 28/10/2026).
* **Pré-condições:** Item "Mouse USB" com unidades disponíveis.
* **Dados de Entrada:**
  * Item: `Mouse USB`
  * Destino: `COLABORADOR` (`PESSOA1`)
  * Quantidade: `1`
  * Data da entrega informada: `14/10/2026` (14 dias anterior ao sysdate)
  * Observações: `teste`
* **Passos para Execução:**
  1. Abrir o modal **ENTREGAR** para o item `Mouse USB`.
  2. Selecionar o colaborador `PESSOA1`.
  3. Preencher a quantidade `1`.
  4. Alterar o campo **Data da entrega** para `14/10/2026` (data retroativa no passado).
  5. Clicar no botão **"ENTREGAR"**.
* **Resultado Esperado:** O sistema deve validar o campo de data e impedir o lançamento com data retroativa sem justificativa formal ou privilégio de ajuste de inventário, alertando que a data de entrega não pode ser anterior à data atual.
* **Resultado Obtido:** O sistema aceitou o valor retroativo sem qualquer impedimento e disparou o envio da entrega (botão alternou para *"ENTREGANDO..."*), permitindo distorções cronológicas no livro de registros de saída de estoque.
* **Evidência de Execução:** `evidencias/DEF01_entrega_estoque_data_retroativa_permitida.png` (Modal permitindo entrega com data 14/10/2026 e acionando estado "ENTREGANDO...").
* **Status:** **Reprovado**

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Em conformidade com o padrão metodológico do PDS, registra-se a não-conformidade identificada:

### Defeito Detectado: DEF-01

* **Título:** Permissão de saída e entrega de itens de estoque com data retroativa no passado (< sysdate) sem validação ou bloqueio
* **Caso de Teste Relacionado:** CT-04
* **Passos para Reprodução:**
  1. Efetuar login como Administrador ou Técnico no SentinelWeb.
  2. Acessar **Estoque**, selecionar um item disponível (ex: `Mouse USB`) e clicar em **Entregar**.
  3. Selecionar um colaborador de destino.
  4. No campo **Data da entrega**, digitar ou selecionar uma data retroativa anterior à data de hoje (ex: `14/10/2026` quando a data atual é `28/10/2026`).
  5. Clicar em **"ENTREGAR"**.
* **Resultado Esperado:** A aplicação deve validar que a data da entrega não pode ser anterior à data do sistema (*sysdate*), ou deve restringir lançamentos retroativos a perfis com permissão especial de conciliação de auditoria, alertando o operador.
* **Resultado Obtido:** O sistema autorizou a entrega normalmente, exibindo o status de envio em progresso (*"ENTREGANDO..."*) com data retroativa a 14 dias no passado, permitindo corrupção da cronologia de movimentações e auditoria (RNF-009).
* **Evidência do Defeito:** [DEF01_entrega_estoque_data_retroativa_permitida.png](evidencias/DEF01_entrega_estoque_data_retroativa_permitida.png)  
  *Descrição da Evidência:* Captura da tela do modal de entrega com data 14/10/2026 e botão acionado com label "ENTREGANDO...", comprovando a ausência de trava temporal.
* **Severidade:** **Média** (Compromete a integridade cronológica dos relatórios de auditoria e prestação de contas de estoque).
* **Prioridade:** **Média** (Recomenda-se adicionar validação no schema Zod do backend e no datepicker do frontend com `min = sysdate`).
* **Status:** **Aberto**

---

## 4. CONCLUSÃO DA BATERIA DO SENTINEL

* **Total de Casos de Teste Executados:** 4
* **Casos Aprovados:** 3 (75,0%) - Bloqueio de licença com data de compra posterior ao vencimento (CT-01), bloqueio de licença com vigência retroativa conflitante (CT-02) e bloqueio de entrega de estoque com quantidade excedente ao saldo (CT-03).
* **Casos Reprovados:** 1 (25,0%) - Autorização de entrega de estoque com data retroativa no passado sem restrição temporal (DEF-01).
* **Casos Bloqueados:** 0 (0%)
* **Total de Defeitos Registrados:** 1 (DEF-01)
* **Parecer Técnico:** O Sentinel v2.0 demonstrou maturidade e consistência elevada nas regras críticas de integridade de estoque (RN-010) e consistência cronológica de licenças contratuais (RF-023). A implementação de validação temporal no fluxo de entregas de estoque (impedindo retroatividade não justificada) consolidará plenamente a confiabilidade de auditoria do sistema.
