# Relatório de Testes de Software — 5ª Bateria (v5.0)

**Sistema Avaliado:** Ovyu — Centralização e Gestão Pessoal de Informações de Saúde  
**Versão Avaliada:** 5.0 (Aplicativo Android Nativo — Jetpack Compose / Room SQLite)  
**Ambiente de Teste:** Dispositivo Móvel Android Físico / APK Nativo Ovyu  
**Data da Execução:** 17 de novembro de 2026  
**Autor do Sistema Avaliado:** Gabriel Ribeiro Miranda Fagundes  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos Ovyu v1.0, Relatório da 4ª Bateria e Instrução Normativa PDS Bloco 3 e Bloco 4  

---

## 1. Caracterização do Sistema e Metodologia da 5ª Bateria

O **Ovyu** é uma aplicação móvel Android voltada à gestão pessoal da saúde do paciente, concebida para centralizar prontuários médicos, histórico de consultas, resultados de exames laboratoriais, medicamentos contínuos e registros diários de sintomas, com persistência local em SQLite (Room).

### Objetivos da 5ª Bateria de Testes:
1. **Auditoria de Integridade e Validação Cadastral (`RF-001` / `RNF-005` / `RNF-013`):** Avaliar o formulário de cadastro de novos usuários ("Crie sua conta!"), inspecionando restrições de tamanho mínimo no campo de nome e rejeição de dados unicaracteres.
2. **Avaliação da Política de Segurança de Senhas em Prontuário Clínico (`RF-001` / `RNF-001`):** Inspecionar se o aplicativo exige complexidade alfanumérica mínima com caracteres especiais para proteger dados sensíveis de saúde (conformidade com LGPD).
3. **Auditoria de Confirmação e Ativação de Contas (`RF-001` / `RNF-002`):** Verificar a aplicação de mecanismos de verificação de titularidade de e-mail antes da liberação de acesso operacional ao prontuário médico.
4. **Homologação e Reteste de Agendamento de Consultas:** Conferir o bloqueio de datas retroativas no passado em novos agendamentos clínicos.

---

## 2. Bloco 3: Especificação e Execução dos Testes

Abaixo apresenta-se o quadro consolidado dos **6 casos de teste** executados na versão 5.0:

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-001<br>RNF-005<br>RNF-013 | 1. Acessar "Crie sua conta!".<br>2. Preencher Nome com apenas a letra "t".<br>3. Submeter cadastro e verificar mensagem de boas-vindas. | Rejeitar a submissão, exigindo nome próprio válido com tamanho mínimo (ao menos 2 a 3 caracteres alfabéticos). | Sistema aceitou o nome unicaractere "t" e realizou o cadastro com sucesso, saudando o paciente como "Olá, t!". | **Reprovado** | **OVY5-DEF01** |
| **CT-02** | RF-001<br>RNF-001 | 1. No cadastro, preencher senha fraca e trivial ("teste123") sem maiúsculas ou símbolos.<br>2. Submeter formulário. | Exigir política de senha forte (mín. 8 caracteres, maiúsculas, minúsculas, números e caracteres especiais). | Aplicativo aceitou a senha trivial "teste123" sem exigir caracteres especiais ou complexidade alfanumérica. | **Reprovado** | **OVY5-DEF02** |
| **CT-03** | RF-001<br>RNF-002 | 1. Informar e-mail com domínio inválido ("teste@gmailll.com").<br>2. Submeter cadastro e verificar ativação. | Reter a conta em estado pendente até confirmação de titularidade por e-mail (link ou código OTP). | Cadastro concluído instantaneamente com e-mail falso com autologin direto na tela inicial sem verificação. | **Reprovado** | **OVY5-DEF03** |
| **CT-04** | RF-002<br>RNF-004 | 1. Acessar tela inicial do aplicativo.<br>2. Verificar atalhos de Sintomas, Medicamentos, Consultas e Exames. | Renderização fluida da tela inicial com banner "Sua saúde em um só lugar" e atalhos operacionais funcionais. | Interface inicial carregada perfeitamente com cartões de acesso rápido intuitivos e navegação funcional. | **Aprovado** | *Cenário Íntegro* |
| **CT-05** | RF-006<br>UC-04 | 1. Acessar Consultas > Nova consulta.<br>2. Tentar selecionar data retroativa no passado. | Bloquear seleção de datas passadas para novos agendamentos clínicos. | Seletor de data bloqueia com sucesso dias anteriores à data atual, mantendo a integridade homologada. | **Aprovado** | *Reteste Homologado* |
| **CT-06** | RF-NAV-001<br>RNF-004 | 1. Alternar entre as 4 abas da barra inferior de navegação (Início, Saúde, Histórico, Perfil). | Transições suaves e instantâneas sem travamento ou perda de estado da sessão local do paciente. | Navegação inferior perfeitamente responsiva e fluida em todo o aplicativo mobile Android. | **Aprovado** | *Cenário Íntegro* |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (OVY5-DEF01)
* **Título:** Ausência de validação de tamanho mínimo no campo Nome de usuário no cadastro (aceita entrada unicaractere `"t"`).
* **Caso de Teste Relacionado:** CT-01
* **Requisitos Violados:** RF-001 (Cadastro de Usuário), RNF-005 (Integridade de Dados Cadastrais) e RNF-013 (Validação e Mensagens Claras para Campos Inválidos).
* **Ambiente de Ocorrência:** Tela "Crie sua conta!" / Tela Inicial "Olá, t!".
* **Passos para Reprodução:**
  1. Abrir o aplicativo Ovyu e acionar a opção de criar nova conta.
  2. No primeiro campo de entrada (**Nome**), digitar unicamente uma letra: `t`.
  3. Preencher e-mail e senhas.
  4. Marcar a caixa de concordância com os Termos de Uso.
  5. Tocar no botão azul **Cadastrar**.
  6. Observar a tela inicial carregada após o cadastro.
* **Resultado Esperado:** O formulário deve exigir nome próprio de identificação do paciente consistente com registros médicos, rejeitando entradas de apenas uma letra e exigindo ao menos 2 a 3 caracteres alfabéticos (ex.: regex `^[A-Za-zÀ-ÖØ-öø-ÿ\s]{2,}$`), apresentando aviso impeditivo em caso de não conformidade.
* **Resultado Obtido:** O aplicativo aceitou o valor unicaractere `t` sem qualquer aviso de erro, cadastrou a conta e redirecionou para o painel principal exibindo a saudação formal: *"Olá, t! Como você está se sentindo hoje?"*.
* **Evidência do Defeito:**
  * `evidencias/DEF01_nome_usuario_uma_letra_ola_t.png`
* **Severidade:** **Média** (Falha de validação que permite inserção de dados inconsistentes de identificação de prontuário).
* **Prioridade:** **Alta** (Correção necessária na camada de validação cadastral).
* **Status:** **Aberto**

---

### 🔴 Defeito 02 (OVY5-DEF02)
* **Título:** Ausência de política de complexidade de senha no cadastro de prontuário de saúde (aceita senha fraca `"teste123"` sem caracteres especiais ou maiúsculas).
* **Caso de Teste Relacionado:** CT-02
* **Requisitos Violados:** RF-001 (Autenticação e Cadastro), RNF-001 (Segurança de Acesso e Proteção de Dados Sensíveis de Saúde / LGPD).
* **Ambiente de Ocorrência:** Tela "Crie sua conta!".
* **Passos para Reprodução:**
  1. No formulário de cadastro, preencher os dados de nome e e-mail.
  2. No campo **Senha**, digitar a sequência trivial `teste123`.
  3. No campo **Confirmar senha**, repetir `teste123`.
  4. Tocar no botão **Cadastrar**.
  5. Observar a aceitação das credenciais pelo sistema.
* **Resultado Esperado:** Por se tratar de um aplicativo de prontuário e histórico de saúde pessoal (dados altamente sensíveis amparados pela LGPD), o sistema deve impor política rigorosa de senha: no mínimo 8 caracteres com combinação obrigatória de letras maiúsculas, minúsculas, números e caracteres especiais (`!@#$%^&*`), bloqueando senhas triviais.
* **Resultado Obtido:** O aplicativo aceitou a senha fraca `teste123` sem qualquer resistência, sem exigir caracteres especiais ou maiúsculas, deixando o prontuário vulnerável a ataques de força bruta e enumeração de credenciais.
* **Evidência do Defeito:**
  * `evidencias/DEF02_senha_fraca_sem_caractere_especial.png`
* **Severidade:** **Alta** (Fragilidade de segurança em aplicação que armazena diagnósticos médicos, receitas e sintomas).
* **Prioridade:** **Alta** (Ajuste indispensável na política de segurança do backend e interface).
* **Status:** **Aberto**

---

### 🔴 Defeito 03 (OVY5-DEF03)
* **Título:** Criação de conta e liberação imediata de acesso com e-mail fictício (`teste@gmailll.com`) sem fluxo de confirmação de titularidade ou ativação.
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RF-001 (Cadastro e Autenticação de Usuários), RNF-001 (Segurança de Acesso) e RNF-002 (Proteção contra Contas Espúrias e Fraudes).
* **Ambiente de Ocorrência:** Tela "Crie sua conta!" / Home.
* **Passos para Reprodução:**
  1. No formulário de cadastro, inserir um endereço de e-mail fictício com domínio espúrio (ex.: `teste@gmailll.com`).
  2. Preencher os demais campos obrigatórios e tocar em **Cadastrar**.
  3. Observar a resposta e o redirecionamento imediato da aplicação.
* **Resultado Esperado:** O sistema deve exigir confirmação formal de titularidade antes de conceder acesso ao prontuário médico (envio de link de validação ou código numérico de ativação para a caixa postal informada).
* **Resultado Obtido:** O sistema efetuou o cadastro de forma instantânea e realizou autologin direto na tela inicial, concedendo acesso irrestrito para registro de sintomas, medicamentos e exames sem nenhuma comprovação de que o e-mail realmente existe ou pertence ao usuário.
* **Evidência do Defeito:**
  * `evidencias/DEF03_email_ficticio_gmailll_sem_confirmacao.png`
* **Severidade:** **Alta** (Permite proliferação de contas fantasmas e apropriação indevida de cadastros médicos por terceiros).
* **Prioridade:** **Alta** (Necessária para assegurar a idoneidade do prontuário eletrônico).
* **Status:** **Aberto**

---

## 4. Quadro Resumo e Métricas da 5ª Bateria

* **Total de Casos de Teste Executados:** 6 cenários formais mapeados
* **Casos Aprovados:** 3 casos homologados (50,0%)
* **Casos Reprovados:** 3 defeitos formais registrados (50,0%)
* **Casos Bloqueados:** 0 casos bloqueados (0%)
* **Severidade dos Defeitos:** 2 Altas (66,7%) | 1 Média (33,3%)
* **Prioridade de Correção:** 3 Altas (100% dos defeitos)

---

## 5. Recomendações Técnicas de Engenharia de Software

1. **Validação Estrita de Dados Cadastrais:** No esquema de validação do formulário de cadastro, adicionar validação de tamanho mínimo de nome (`minLength: 3`) com filtro alfabético, rejeitando entradas unicaracteres ou compostas apenas por números.
2. **Implementação de Política de Senha Forte:** Exigir no mínimo 8 caracteres com regex que obrigue ao menos uma letra maiúscula, um número e um caractere especial (`(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])`), fornecendo medidor de força de senha visual.
3. **Fluxo de Ativação de Conta por E-mail:** Bloquear o acesso às rotas de saúde enquanto o e-mail não for verificado mediante código OTP ou token de ativação, garantindo conformidade com a LGPD e evitando contas fantasmas.
