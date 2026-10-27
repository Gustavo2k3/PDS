# Bateria de Testes de Software - PDS

**Projeto:** StudyTrack - Sistema de Gestão e Acompanhamento de Estudos  
**Versão:** 2.0 (Homologação Pós-Correções da v1.0)  
**Data de Execução:** 27/10/2026  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Orientadora:** Professora Dianne Dias Silva  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documento de Requisitos de Referência:** [Requisição_StudyTrack.md](Requisição_StudyTrack.md)  

---

## 1. APRESENTAÇÃO E OBJETIVO

Este documento formaliza a execução da **2ª Bateria de Testes de Software do sistema StudyTrack (Versão 2.0)**, atendendo rigorosamente às orientações contidas nas [Instruções de Execução da 2ª Bateria de Testes (Instrução.md)](../Instrução.md).

O propósito desta bateria de testes compreende:
1. **Verificação de Regressão e Reteste:** Avaliar se as correções de engenharia aplicadas na versão 2.0 (em especial o descarte compulsório de sessões de estudo inferiores a 1 minuto no cronômetro) foram efetivamente consolidadas e atendem às regras contratuais.
2. **Avaliação Crítica de Robustez e Testes de Valor-Limite (Edge Cases):** Submeter os módulos de controle de acesso (cadastro de novos usuários) e de gerenciamento de matérias a cenários adversos de segurança e testes de estresse de caracteres, identificando vulnerabilidades de validação e quebras de integridade na interface de usuário.

O documento é estruturado nos blocos normativos do PDS:
- **Bloco 3: Especificação e Execução de Testes:** Detalhamento formal dos 5 casos de teste funcionais e não-funcionais (1 Aprovado e 4 Reprovados).
- **Bloco 4: Registro e Classificação de Defeitos:** 4 relatórios formais de não-conformidade (DEF-01 a DEF-04) devidamente classificados por severidade e prioridade, acompanhados de passos numerados de reprodução e evidências visuais comprobatórias.

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES

### 2.1 Resumo Geral da Execução

| ID do Teste | Requisito / Regra | Título do Cenário | Status Final | Defeito Vinculado |
| :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-005, RN-004 | Validação de Tempo Mínimo no Cronômetro e Bloqueio de Sessão Espúria (< 1 min) | **Aprovado** | N/A |
| **CT-02** | RNF-001 | Validação de Política de Senhas Fortes e Complexidade Mínima no Cadastro | **Reprovado** | DEF-01 |
| **CT-03** | RF-001, RNF-001 | Ativação Imediata de Conta de Usuário sem Confirmação de E-mail | **Reprovado** | DEF-02 |
| **CT-04** | RF-002, RNF-002 | Validação de Tamanho Limite de Caracteres no Nome da Matéria (Ausência de MaxLength) | **Reprovado** | DEF-03 |
| **CT-05** | RF-002, RNF-002 | Inacessibilidade dos Botões de Edição e Exclusão após Quebra de Layout em Matérias Longas | **Reprovado** | DEF-04 |

---

### 2.2 Detalhamento dos Casos de Teste

#### Caso de Teste 01: Validação de Tempo Mínimo no Cronômetro e Bloqueio de Sessão Espúria (< 1 min)
* **Identificador:** CT-01
* **Requisitos Associados:** [RF-005](Requisição_StudyTrack.md#L69) (Cronômetro de Sessão) e [RN-004](Requisição_StudyTrack.md#L110) (Filtro e Descarte Mandatário de Sessões Espúrias < 1 min).
* **Objetivo:** Verificar se o sistema impede o registro de sessões de estudo com tempo inferior a 1 minuto (60 segundos) e bloqueia o agendamento indevido de revisões espaçadas no banco de dados.
* **Pré-condições:** Usuário autenticado na aplicação e navegando na tela `/sessions`. Matéria previamente selecionada.
* **Dados de Entrada:**
  * Disciplina: Qualquer matéria cadastrada (ex: Algoritmos)
  * Tempo cronometrado: Menor que 60 segundos (ex: 15 segundos)
* **Passos para Execução:**
  1. Acessar a tela de "Sessões / Timer" (`/sessions`).
  2. Selecionar uma disciplina no formulário de registro.
  3. Acionar o cronômetro digital clicando em "Play".
  4. Aguardar alguns segundos (ex: 15 segundos) e clicar em "Pausar / Parar".
  5. Tentar salvar ou submeter a sessão com tempo inferior a 1 minuto.
* **Resultado Esperado:** O sistema deve aplicar a regra de negócio RN-004, desconsiderando tempos menores que 1 minuto, alertando o usuário que sessões com menos de 1 minuto não são válidas para histórico e impedindo a gravação de dados espúrios e o agendamento de revisões SRS.
* **Resultado Obtido:** O sistema bloqueou o registro com duração inferior a 1 minuto, exibindo feedback claro e não persistindo a sessão nem agendando revisões indevidas no banco. Comportamento em conformidade estrita com a RN-004 e RF-005.
* **Status:** **Aprovado**

---

#### Caso de Teste 02: Validação de Política de Senhas Fortes e Complexidade Mínima no Cadastro
* **Identificador:** CT-02
* **Requisitos Associados:** [RNF-001](Requisição_StudyTrack.md#L90) (Segurança da Informação, Criptografia e Políticas de Acesso).
* **Objetivo:** Verificar se a tela de registro de novos usuários rejeita senhas fracas, curtas ou sequenciais previsíveis (ex: "123456").
* **Pré-condições:** Acesso à tela de cadastro (`/register`).
* **Dados de Entrada:**
  * Nome: `Gustavo Sousa`
  * E-mail: `teste@gmail.com`
  * Senha: `123456`
* **Passos para Execução:**
  1. Acessar a aplicação no endpoint de cadastro (`/register`).
  2. No campo "Nome", preencher `Gustavo Sousa`.
  3. No campo "Email", preencher `teste@gmail.com`.
  4. No campo "Senha", digitar a sequência trivial `123456`.
  5. Clicar no botão "Criar Conta".
* **Resultado Esperado:** O formulário deve validar a complexidade da senha, exigindo requisitos mínimos de segurança (mínimo de 8 caracteres, mesclando letras maiúsculas, minúsculas, números e caracteres especiais) e bloqueando o envio com mensagem de erro explicativa.
* **Resultado Obtido:** O sistema aceitou a senha trivial `123456` sem qualquer validação de segurança ou alerta de complexidade, gravando o hash no banco e autenticando o usuário diretamente.
* **Evidência de Execução:** `evidencias/DEF01_cadastro_senha_fraca_123456.png`
* **Status:** **Reprovado**

---

#### Caso de Teste 03: Ativação Imediata de Conta de Usuário sem Confirmação de E-mail
* **Identificador:** CT-03
* **Requisitos Associados:** [RF-001](Requisição_StudyTrack.md#L59) (Autenticação Segura) e [RNF-001](Requisição_StudyTrack.md#L90) (Segurança da Informação e Conformidade LGPD).
* **Objetivo:** Verificar se o sistema exige a validação/confirmação do endereço de e-mail informado antes de conceder acesso irrestrito ao painel da aplicação.
* **Pré-condições:** Cadastro efetuado com um e-mail novo (`teste@gmail.com`).
* **Dados de Entrada:** E-mail de cadastro `teste@gmail.com`.
* **Passos para Execução:**
  1. Submeter o cadastro de novo usuário na tela `/register`.
  2. Observar o fluxo pós-submissão e o redirecionamento efetuado pela aplicação.
* **Resultado Esperado:** O sistema deve colocar a conta no estado pendente de ativação e exibir uma mensagem solicitando que o usuário confirme o link de ativação enviado para o endereço de e-mail cadastrado, impedindo o login até que a posse do e-mail seja comprovada.
* **Resultado Obtido:** O sistema gerou o token JWT imediatamente após o INSERT e redirecionou o usuário de imediato para o Painel principal (`/home`), permitindo uso pleno sem qualquer confirmação de que o e-mail informado realmente pertence ao usuário.
* **Evidência de Execução:** `evidencias/DEF02_cadastro_sem_confirmacao_email.png`
* **Status:** **Reprovado**

---

#### Caso de Teste 04: Validação de Tamanho Limite de Caracteres no Nome da Matéria (Ausência de MaxLength)
* **Identificador:** CT-04
* **Requisitos Associados:** [RF-002](Requisição_StudyTrack.md#L62) (Gestão de Disciplinas) e [RNF-002](Requisição_StudyTrack.md#L93) (Interface do Usuário e Usabilidade).
* **Objetivo:** Verificar se o formulário de cadastro de matérias restringe a quantidade máxima de caracteres inseridos no campo Nome, prevenindo estouro de buffer e quebra de interface.
* **Pré-condições:** Usuário logado navegando em "Matérias" (`/subjects`).
* **Dados de Entrada:** Nome da matéria: `TESTEEEEEEEEEEEEEEEEEEEEEE...` (repetição excessiva sem espaços). Descrição: `TESTE`.
* **Passos para Execução:**
  1. Navegar até o menu "Matérias" (`/subjects`).
  2. Clicar no botão "+ Nova Matéria".
  3. No campo "Nome da Matéria", digitar uma cadeia contínua de caracteres extensa (`TESTEEEEEEEEEEEEEEEEEEEEEE...`).
  4. Clicar em "Salvar".
* **Resultado Esperado:** O campo de texto deve ter atributo `maxLength` definido (ex: no máximo 50 caracteres) e o backend deve validar o comprimento da string, alertando caso o limite seja ultrapassado.
* **Resultado Obtido:** O sistema permitiu salvar a disciplina com quantidade ilimitada de caracteres contínuos sem truncamento ou sanitização, provocando estouro horizontal do texto sobre a moldura do card.
* **Evidência de Execução:** `evidencias/DEF03_limite_caracteres_overflow_materia_light.png`
* **Status:** **Reprovado**

---

#### Caso de Teste 05: Inacessibilidade dos Botões de Edição e Exclusão após Quebra de Layout em Matérias Longas
* **Identificador:** CT-05
* **Requisitos Associados:** [RF-002](Requisição_StudyTrack.md#L62) (Edição e Exclusão de Matérias) e [RNF-002](Requisição_StudyTrack.md#L93) (Integridade Visual e Usabilidade).
* **Objetivo:** Verificar se os botões de ação do cartão de matéria (Editar e Excluir) permanecem visíveis e clicáveis quando um texto longo é inserido.
* **Pré-condições:** Matéria com nome longo cadastrada e renderizada na grade de disciplinas.
* **Dados de Entrada:** Inspeção visual do card nos modos Claro e Escuro.
* **Passos para Execução:**
  1. Acessar a tela "Suas Matérias" (`/subjects`).
  2. Localizar o cartão da matéria recém-criada com nome longo.
  3. Tentar acessar os ícones de ação para editar ou excluir a matéria.
  4. Alternar entre o Tema Claro e o Tema Escuro (*Dark Mode*).
* **Resultado Esperado:** Os botões de editar e excluir devem permanecer fixos e sempre acessíveis no cabeçalho ou rodapé do card, aplicando quebra de linha (`break-words`) ou reticências (`truncate`) no título para preservar os controles interativos.
* **Resultado Obtido:** O overflow horizontal do título ocultou ou empurrou os botões de editar e excluir para fora da área visível do card, tornando impossível qualquer ação de manutenção (edição cadastral ou exclusão/arquivamento da matéria). A falha ocorre de forma idêntica tanto no tema claro quanto no tema escuro.
* **Evidência de Execução:** `evidencias/DEF04_botoes_editar_excluir_inacessiveis_dark.png`
* **Status:** **Reprovado**

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Conforme estipulado na Fase 2 da instrução oficial, registram-se abaixo os 4 defeitos detectados durante a execução da 2ª bateria:

### Defeito Detectado: DEF-01

* **Título:** Aceite de senha fraca e trivial ("123456") no cadastro de novos usuários sem política de complexidade mínima
* **Caso de Teste Relacionado:** CT-02
* **Passos para Reprodução:**
  1. Acessar a tela de cadastro do sistema (`/register`).
  2. Informar Nome (`Gustavo Sousa`) e E-mail (`teste@gmail.com`).
  3. No campo Senha, digitar a sequência numérica trivial `123456`.
  4. Clicar no botão "Criar Conta".
* **Resultado Esperado:** O sistema deve rejeitar a senha fraca, exigindo comprimento mínimo de 8 caracteres com combinação de letras maiúsculas, minúsculas, números e caracteres especiais, alertando o usuário sobre a vulnerabilidade.
* **Resultado Obtido:** O sistema aceita a senha `123456`, cria a conta no banco e loga o usuário diretamente, sem qualquer aviso ou bloqueio de senha fraca.
* **Evidência do Defeito:** [DEF01_cadastro_senha_fraca_123456.png](evidencias/DEF01_cadastro_senha_fraca_123456.png)  
  *Descrição da Evidência:* Formulário de cadastro preenchido com a senha sequencial de 6 dígitos `123456` sendo aceita e submetida sem validação client-side.
* **Severidade:** **Média** (Vulnerabilidade de segurança em dados cadastrais).
* **Prioridade:** **Alta** (Urgente para adequação às boas práticas de segurança da informação).
* **Status:** **Aberto**

---

### Defeito Detectado: DEF-02

* **Título:** Ativação instantânea de conta sem verificação ou confirmação do endereço de e-mail informado
* **Caso de Teste Relacionado:** CT-03
* **Passos para Reprodução:**
  1. No formulário de cadastro (`/register`), digitar qualquer endereço de e-mail (ex: `teste@gmail.com`).
  2. Preencher nome e senha e clicar em "Criar Conta".
  3. Observar o redirecionamento imediato para a rota `/home`.
* **Resultado Esperado:** A conta deve requerer confirmação via link ou código token enviado por e-mail antes da liberação do painel principal, evitando contas fantasmas ou uso indevido de e-mails alheios.
* **Resultado Obtido:** O sistema loga o usuário diretamente no painel sem verificar a autenticidade ou existência do e-mail informado.
* **Evidência do Defeito:** [DEF02_cadastro_sem_confirmacao_email.png](evidencias/DEF02_cadastro_sem_confirmacao_email.png)  
  *Descrição da Evidência:* Painel inicial da aplicação acessado imediatamente após a submissão, com sessão ativa e sem qualquer etapa de confirmação.
* **Severidade:** **Média** (Permite criação de contas com e-mails inválidos ou pertencentes a terceiros).
* **Prioridade:** **Média** (Melhoria necessária para validação de ciclo de vida de contas).
* **Status:** **Aberto**

---

### Defeito Detectado: DEF-03

* **Título:** Ausência de limitação no tamanho de caracteres (maxlength) no cadastro de disciplinas com quebra de layout
* **Caso de Teste Relacionado:** CT-04
* **Passos para Reprodução:**
  1. Acessar "Matérias" (`/subjects`) e abrir o modal de nova matéria.
  2. Digitar uma sequência contínua de caracteres extensa no campo Nome (ex: `TESTEEEEEEEEEEEEEEEEEEEEEE`).
  3. Clicar em "Salvar".
* **Resultado Esperado:** O campo de entrada e a API devem limitar o tamanho do nome a um valor razoável (ex: 50 caracteres) e aplicar truncamento na interface.
* **Resultado Obtido:** A matéria é gravada com tamanho arbitrário e vaza os limites físicos do cartão na listagem.
* **Evidência do Defeito:** [DEF03_limite_caracteres_overflow_materia_light.png](evidencias/DEF03_limite_caracteres_overflow_materia_light.png)  
  *Descrição da Evidência:* Cartão da disciplina no modo claro exibindo o título longo estourando os limites do container visual.
* **Severidade:** **Média** (Compromete a estética visual e a usabilidade do módulo).
* **Prioridade:** **Média** (Correção rápida via `maxLength` no input e `truncate` no CSS).
* **Status:** **Aberto**

---

### Defeito Detectado: DEF-04

* **Título:** Inacessibilidade dos botões de editar e excluir matéria devido ao estouro de largura provocado por textos longos
* **Caso de Teste Relacionado:** CT-05
* **Passos para Reprodução:**
  1. Na tela "Suas Matérias" (`/subjects`), observar um cartão que possua nome longo.
  2. Procurar pelos ícones de edição (lápis) e exclusão (lixeira).
  3. Alternar entre modo claro e modo escuro.
* **Resultado Esperado:** Os botões de editar e excluir devem permanecer sempre visíveis e acionáveis pelo usuário em qualquer condição de texto.
* **Resultado Obtido:** O overflow empurrou/ocultou os botões de ação para fora da moldura do card, impedindo que a matéria seja editada ou excluída pelo usuário.
* **Evidência do Defeito:** [DEF04_botoes_editar_excluir_inacessiveis_dark.png](evidencias/DEF04_botoes_editar_excluir_inacessiveis_dark.png)  
  *Descrição da Evidência:* Cartão no modo escuro comprovando a total ausência dos botões de editar e excluir no componente renderizado.
* **Severidade:** **Alta** (Bloqueia funcionalidades essenciais de CRUD e manutenção da disciplina).
* **Prioridade:** **Alta** (Impede o usuário de gerenciar matérias cadastradas com anomalia de texto).
* **Status:** **Aberto**

---

## 4. CONCLUSÃO DA BATERIA

* **Total de Casos de Teste Executados:** 5
* **Casos Aprovados:** 1 (20%) - Confirmação do descarte de sessões espúrias < 1 min (reteste v2.0 bem-sucedido).
* **Casos Reprovados:** 4 (80%) - Mapeamento de 4 oportunidades críticas de evolução em segurança e usabilidade de interface.
* **Casos Bloqueados:** 0 (0%)
* **Total de Defeitos Registrados no Bloco 4:** 4 (DEF-01 a DEF-04)
* **Parecer Técnico:** A 2ª Bateria de Testes do StudyTrack v2.0 cumpriu com maestria os objetivos da garantia de qualidade. Comprovou-se a eficácia da correção da RN-004 e identificaram-se com precisão quatro não-conformidades de valor-limite e segurança que nortearão a homologação da próxima versão do software.
