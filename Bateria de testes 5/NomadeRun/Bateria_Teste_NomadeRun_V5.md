# Relatório de Testes de Software — 5ª Bateria (v5.0)

**Sistema Avaliado:** NOMADE RUN — Um Projeto de Gestão e Gamificação de Corridas Urbanas  
**Versão Avaliada:** 5.0 (Quinta Bateria de Testes / Homologação Web & Mobile e Registro de Defeitos)  
**Ambiente de Teste:** Expo Web (`http://localhost:8081/`) / Modo Demonstração & Cadastro Local  
**Data da Execução:** 17 de novembro de 2026  
**Autores do Sistema Avaliado:** Gabryel Gomes Bahmad Camapum e Mateus Augusto De Faria Brito  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos NOMADE RUN v1.0, Relatório da 4ª Bateria (12/11/2026) e Instrução Normativa PDS Bloco 3 e Bloco 4  

---

## 1. Caracterização do Sistema e Metodologia da 5ª Bateria

O **NOMADE RUN** é uma aplicação voltada à prática esportiva de corrida de rua combinada a uma mecânica gamificada de disputa de território urbano baseado no particionamento espacial hexagonal H3, integrando monitoramento métrico (GPS, ritmo, distância), progressão por níveis, sequências semanais (*streaks*) e recursos comunitários de segurança pessoal (Corrida Segura / SOS).

### Objetivos da 5ª Bateria de Testes:
1. **Auditoria de Integridade e Validação no Fluxo de Cadastro (`RF-001` / `RNF-013`):** Inspecionar a consistência de validação de tamanho mínimo de credenciais no formulário "Criar conta" e verificar se estados de erro visual impedem efetivamente a submissão da requisição.
2. **Avaliação de Segurança e Verificação de Contas (`RF-001` / `RNF-001` / `RNF-002`):** Verificar a aplicação de políticas de confirmação de e-mail e ativação de contas antes da concessão de acesso irrestrito ao aplicativo.
3. **Homologação e Reteste de Regras de Negócio na Edição de Perfil (`RF-002` / `RN-013` / `RNF-005`):** Auditar o campo "Cidade natal", verificando se a nova restrição implementada impede submissões numéricas e preserva a regra de cota única de troca por temporada.

---

## 2. Bloco 3: Especificação e Execução dos Testes

Abaixo apresenta-se o quadro consolidado dos **6 casos de teste** executados na versão 5.0:

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-001<br>RNF-013 | 1. Acessar tela "Criar conta".<br>2. Digitar nome de usuário com 3 caracteres (`ttt`).<br>3. Observar erro e clicar em "Criar conta". | O formulário deve aceitar 3 caracteres como tamanho válido, ou, havendo erro, bloquear a submissão do formulário. | O formulário exibiu erro em vermelho ("precisa ter de 3 a 20 caracteres") mas permitiu o envio, criando a conta `ttt` com sucesso. | **Reprovado** | **NOM5-DEF01** |
| **CT-02** | RF-001<br>RNF-001<br>RNF-002 | 1. No cadastro, informar e-mail fictício (`teste@gmaill.com`).<br>2. Submeter e verificar fluxo de verificação. | O sistema deve exigir confirmação de e-mail por link de ativação ou código OTP antes de liberar o acesso. | Conta ativada instantaneamente com e-mail fictício, realizando autologin direto na tela do usuário sem verificação. | **Reprovado** | **NOM5-DEF02** |
| **CT-03** | RF-002<br>RN-013<br>RNF-005 | 1. Em "Editar perfil", digitar `11` em Cidade natal.<br>2. Observar erro em vermelho e clicar em "Salvar alterações". | Bloquear o envio impedindo salvar dados numéricos e proteger a cota única de troca de cidade da temporada. | O sistema exibiu erro ("precisa ter pelo menos 2 letras") mas salvou `11`, consumindo irreversivelmente a troca da temporada. | **Reprovado** | **NOM5-DEF03** |
| **CT-04** | RF-007<br>RNF-010 | 1. Acessar a aba "Mapa".<br>2. Inspecionar hexágonos H3 e zonas de disputa (*Neon Striders* vs *Urban Coyotes*). | Renderizar mapa vetorial com hexágonos H3 coloridos e indicadores de domínio territorial. | Territórios hexagonais e disputas entre facções renderizados perfeitamente com fluidez gráfica. | **Aprovado** | *Cenário Íntegro* |
| **CT-05** | RF-002 | 1. Em "Editar perfil", alternar Unidade de Distância entre km e mi.<br>2. Salvar preferência. | Alternar a métrica de distância e refletir a preferência no perfil do corredor. | Alternância entre Quilômetros (km) e Milhas (mi) funcional e persistida no perfil. | **Aprovado** | *Cenário Íntegro* |
| **CT-06** | RF-001<br>RF-009 | 1. Navegar entre as 4 abas principais (Mapa, Arena, Clube, Você).<br>2. Verificar retenção de estado do corredor. | Transições instantâneas entre telas sem erros de rota ou redefinição de dados locais. | Navegação rápida e íntegra com estado local sincronizado perfeitamente no Zustand. | **Aprovado** | *Cenário Íntegro* |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (NOM5-DEF01)
* **Título:** Inconsistência na validação de tamanho mínimo do nome de usuário (`ttt`) e bypass no envio do formulário de cadastro com erro ativo.
* **Caso de Teste Relacionado:** CT-01
* **Requisitos Violados:** RF-001 (Cadastro de Usuário), RNF-005 (Integridade de Dados Cadastrais) e RNF-013 (Validação e Mensagens Claras para Campos Inválidos).
* **Ambiente de Ocorrência:** Tela "Criar conta" (`http://localhost:8081/`).
* **Passos para Reprodução:**
  1. Acessar a tela inicial e acionar a opção de cadastro de conta.
  2. Preencher um e-mail e senha válidos.
  3. No campo **Nome de usuário**, digitar exatamente 3 letras (ex.: `ttt`).
  4. Observar que o campo ganha contorno vermelho e exibe a mensagem de erro: *"O nome de usuário precisa ter de 3 a 20 caracteres."*.
  5. Clicar no botão **Criar conta**.
* **Resultado Esperado:** Se a regra estipula "de 3 a 20 caracteres", a cadeia `ttt` (comprimento 3) deve ser tratada como válida. Caso o sistema adote restrição superior, o botão "Criar conta" deve permanecer desabilitado ou o manipulador de submissão (`onSubmit`) deve bloquear a requisição enquanto houver mensagens de erro ativas.
* **Resultado Obtido:** O sistema dispara um falso-positivo de erro para uma entrada de 3 caracteres e, de forma ainda mais crítica, **não impede o envio**. A requisição é processada com sucesso e o usuário é criado na base (`ttt`, avatar `TT`), ignorando a validação em tela.
* **Evidência do Defeito:**
  * `evidencias/DEF01_bypass_validacao_username_ttt.png`
* **Severidade:** **Alta** (Falha de controle no manipulador de submissão que permite criar contas com dados em desacordo com as regras visuais).
* **Prioridade:** **Alta** (Correção urgente na camada de validação do formulário).
* **Status:** **Aberto**

---

### 🔴 Defeito 02 (NOM5-DEF02)
* **Título:** Criação de conta e liberação imediata de acesso com e-mail fictício (`teste@gmaill.com`) sem fluxo de confirmação de titularidade ou ativação.
* **Caso de Teste Relacionado:** CT-02
* **Requisitos Violados:** RF-001 (Cadastro e Autenticação de Usuários), RNF-001 (Segurança de Acesso) e RNF-002 (Proteção contra Contas Espúrias e Fraudes).
* **Ambiente de Ocorrência:** Formulário "Criar conta" / Tela "Você" (`http://localhost:8081/`).
* **Passos para Reprodução:**
  1. No formulário de cadastro, preencher o campo E-mail com um endereço fictício ou incorreto (ex.: `teste@gmaill.com`).
  2. Informar senha, confirmar senha e submeter o formulário.
  3. Observar o redirecionamento imediato da aplicação.
* **Resultado Esperado:** O sistema deve exigir confirmação formal de titularidade antes de liberar o acesso operacional ao aplicativo (envio de link de ativação ou código OTP de 6 dígitos para o e-mail informado).
* **Resultado Obtido:** O sistema efetuou o cadastro imediatamente e realizou autologin direto na tela do usuário ("Você"), liberando acesso integral a corridas e disputas gamificadas sem qualquer confirmação de que o e-mail realmente pertence ao usuário.
* **Evidência do Defeito:**
  * `evidencias/DEF02_cadastro_email_ficticio_sem_confirmacao.png`
* **Severidade:** **Alta** (Vulnerabilidade de segurança que permite proliferação de contas fantasmas e apropriação indevida de e-mails de terceiros).
* **Prioridade:** **Alta** (Necessária para garantir integridade e auditabilidade da base de usuários).
* **Status:** **Aberto**

---

### 🔴 Defeito 03 (NOM5-DEF03)
* **Título:** Bypass de validação no campo "Cidade natal" permitindo salvar número fictício (`11`) e consumindo irreversivelmente a única troca da temporada (`RN-013`).
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RF-002 (Gestão de Perfil), RN-013 (Placar entre Cidades da Temporada) e RNF-005 (Integridade e Confiabilidade de Dados).
* **Ambiente de Ocorrência:** Tela "Editar perfil" (Aba *Você*).
* **Passos para Reprodução:**
  1. No perfil do usuário autenticado, clicar em **Editar perfil**.
  2. No campo **Cidade natal**, inserir o número `11`.
  3. Observar o contorno vermelho e a mensagem de erro: *"A cidade precisa ter pelo menos 2 letras."*.
  4. Clicar no botão **Salvar alterações**.
  5. Observar a resposta da tela e a persistência do valor.
* **Resultado Esperado:** O sistema deve impedir a submissão de valores inválidos (bloqueando o botão ou rejeitando o clique no `onSubmit`), evitando gravar cadeias numéricas como cidades e resguardando a única troca permitida da temporada para o corredor.
* **Resultado Obtido:** O sistema exibiu a mensagem de erro visual, mas ao clicar em "Salvar alterações", o formulário ignorou o erro e gravou com sucesso o número `11` como Cidade natal (`Pontua no placar entre cidades · 1 troca por temporada`), queimando de forma irreversível a cota de troca da temporada do usuário.
* **Evidência do Defeito:**
  * `evidencias/DEF03_bypass_validacao_cidade_11_salvo.png`
* **Severidade:** **Alta** (Falha grave de regra de negócio gamificada que corrompe o Placar entre Cidades e prejudica permanentemente o atleta na temporada).
* **Prioridade:** **Urgente** (Reincidência técnica de rodadas anteriores com impacto direto nas regras competitivas).
* **Status:** **Aberto**

---

## 4. Quadro Resumo e Métricas da 5ª Bateria

* **Total de Casos de Teste Executados:** 6 cenários formais mapeados
* **Casos Aprovados:** 3 casos homologados (50,0%)
* **Casos Reprovados:** 3 defeitos formais registrados (50,0%)
* **Casos Bloqueados:** 0 casos bloqueados (0,0%)
* **Severidade dos Defeitos:** 3 Altas (100% dos defeitos)
* **Prioridade de Correção:** 2 Altas (66,7%) | 1 Urgente (33,3%)

---

## 5. Recomendações Técnicas de Engenharia de Software

1. **Correção Sistêmica no Tratamento de Submissão de Formulários (`onSubmit`):**
   * Em todos os formulários da aplicação (Cadastro, Edição de Perfil e Contatos SOS), condicionar a execução da rotina de salvamento ao estado de validação: `if (Object.keys(errors).length > 0) return;`.
   * Desabilitar visualmente os botões principais de ação (`disabled={!isValid || isSubmitting}`) enquanto houver campos em estado de erro.
2. **Correção da Regra de Tamanho do Nome de Usuário:**
   * Ajustar a expressão de validação de comprimento para `username.length >= 3 && username.length <= 20`, evitando o falso-positivo disparado para entradas de 3 caracteres.
3. **Validação Estrita de Cidades e Verificação de E-mail:**
   * Integrar o campo "Cidade natal" com a API de localidades do IBGE ou lista fechada de municípios para garantir consistência no ranking da `RN-013`.
   * Implementar fluxo de ativação de conta por e-mail (código de 6 dígitos ou link com token JWT de curta duração) antes de permitir a entrada do corredor na plataforma.
