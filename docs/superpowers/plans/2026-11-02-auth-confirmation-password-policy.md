# Implementação: Política de Senha Forte e Confirmação de E-mail (DEF-01 e DEF-02)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Implementar política de senha forte (mínimo 8 caracteres, alfanumérica), campo "Confirmar Senha" na interface e fluxo de confirmação de conta por e-mail com bloqueio de acesso direto, resolvendo integralmente os defeitos DEF-01 e DEF-02 do StudyTrack.

**Architecture:** A tabela `users` é expandida com `is_verified` e `verification_token`. O endpoint de registro valida a força da senha, rejeita senhas triviais e cria o usuário com status inativo disparando o e-mail de ativação sem gerar sessão imediata. Uma nova rota de ativação consome o token e libera o login. O frontend adiciona o campo de confirmação de senha, validação em tempo real e uma nova rota `/activate`.

**Tech Stack:** Node.js (v24), Express.js, SQLite (`database_v2.sqlite`), PostgreSQL/NeonDB (`db.js`), bcryptjs, React (Vite), Tailwind CSS, Lucide React, `node:test` e `node:assert`.

**Spec:** Documento de Design aprovado no diálogo anterior e requisitos `RF-001`, `RNF-001`, `RNF-002` da Especificação de Requisitos do StudyTrack.

## Global Constraints
- Senhas fracas como "123456", "12345678" ou com menos de 8 caracteres devem retornar `400 Bad Request`.
- Contas recém-criadas devem ser persistidas com `is_verified = 0` e não devem receber token JWT no registro.
- Tentativas de login com conta não verificada devem retornar `403 Forbidden`.
- Usuários existentes anteriores à migração devem ser preservados como `is_verified = 1` para retrocompatibilidade.
- O build do frontend (`npm run build`) não pode quebrar.

## Review Focus
- Tentativa de cadastro com senhas divergentes (deve ser bloqueada no frontend antes de enviar a requisição).
- Tentativa de cadastro com senha puramente numérica (deve ser bloqueada tanto no front quanto no backend).
- Tentativa de login antes de clicar no link de ativação (deve receber status 403 informando a pendência).
- Reuso de token de ativação expirado ou já utilizado (deve retornar erro 400 amigável).
- Links de simulação exibidos no console caso o servidor não tenha credenciais SMTP ativas.

---

### Task 1: Schema e Migração do Banco de Dados para Ativação de Conta

**Files:**
- Modify: `backend/db/db.js:76-105`

- [ ] **Step 1: Atualizar o schema de inicialização em `backend/db/db.js`**
  Adicionar colunas `is_verified` (INTEGER/BOOLEAN DEFAULT 0) e `verification_token` (TEXT) na criação e migração da tabela `users`.
- [ ] **Step 2: Executar migração segura no banco SQLite local (`backend/database_v2.sqlite`)**
  Garantir que as colunas existam no SQLite e atualizar contas pré-existentes para `is_verified = 1`.
- [ ] **Step 3: Testar integridade da base**
  Rodar `node .agents/scripts/check-health.js` para certificar que a base continua respondendo perfeitamente.

---

### Task 2: Backend — TDD para Validação de Senha e Ativação de Conta

**Files:**
- Create: `backend/tests/auth.test.js`
- Modify: `backend/controllers/userController.js`
- Modify: `backend/routes/userRoutes.js`
- Modify: `backend/utils/emailService.js`

- [ ] **Step 1: Escrever teste automatizado que falha (RED)**
  Criar `backend/tests/auth.test.js` usando `node:test` e `node:assert`, cobrindo:
  1. Rejeição de senha fraca (`123456` -> 400).
  2. Cadastro com senha forte sem retorno de JWT e com `is_verified = 0`.
  3. Bloqueio de login para conta não verificada (`403`).
  4. Ativação da conta via endpoint `GET /users/verify/:token` -> `200`.
  5. Login bem-sucedido após a ativação -> `200` com accessToken.
- [ ] **Step 2: Executar o teste para confirmar que falha (RED)**
  Rodar `node backend/tests/auth.test.js` e validar falha esperada.
- [ ] **Step 3: Implementar lógica no controller, rotas e emailService (GREEN)**
  - Em `backend/controllers/userController.js`:
    - Adicionar validação de regex para senha (min 8 caracteres, pelo menos 1 letra e 1 número).
    - Criar token de ativação e salvar usuário inativo.
    - Bloquear login se `user.is_verified === 0`.
    - Implementar action `verifyEmail`.
  - Em `backend/routes/userRoutes.js`: adicionar `GET /verify/:token`.
  - Em `backend/utils/emailService.js`: implementar `sendActivationEmail(email, token)` com fallback claro para log de simulação.
- [ ] **Step 4: Executar os testes automatizados e validar 100% de sucesso (GREEN)**
  Rodar `node backend/tests/auth.test.js` e confirmar todos os testes passando.
- [ ] **Step 5: Commit semântico**
  `git commit -m "feat(backend): implementa validacao de senha forte e fluxo de ativacao de conta (DEF-01, DEF-02)"`

---

### Task 3: Frontend — Formulário de Cadastro com Confirmação de Senha e Feedback de E-mail

**Files:**
- Modify: `frontend/src/pages/Register.jsx`
- Modify: `frontend/src/context/AuthContext.jsx`

- [ ] **Step 1: Atualizar `frontend/src/context/AuthContext.jsx`**
  Ajustar a função `register` para retornar a mensagem de sucesso sem salvar token no `localStorage` nem definir `user` ativo.
- [ ] **Step 2: Atualizar `frontend/src/pages/Register.jsx`**
  - Adicionar estado `confirmPassword`.
  - Adicionar campo "Confirmar Senha" com ícone de cadeado.
  - Validação antes do submit:
    - Senhas idênticas.
    - Mínimo de 8 caracteres contendo letras e números.
  - Estado de sucesso: exibir card com mensagem amigável instruindo o usuário a verificar o link no e-mail e botão "Ir para Login".
- [ ] **Step 3: Testar compilação do frontend**
  Executar `npm run build` na pasta `frontend` para garantir ausência de erros de sintaxe ou imports.

---

### Task 4: Frontend — Página de Ativação de Conta (`/activate`)

**Files:**
- Create: `frontend/src/pages/ActivateAccount.jsx`
- Modify: `frontend/src/api/api.js`
- Modify: `frontend/src/App.jsx`

- [ ] **Step 1: Adicionar chamada de API em `frontend/src/api/api.js`**
  Implementar função `verifyAccount(token)` chamando `GET /users/verify/${token}`.
- [ ] **Step 2: Criar página `frontend/src/pages/ActivateAccount.jsx`**
  Exibir estado de carregamento ao ler `?token=...` da URL, mensagem de sucesso e botão para ir à tela de login.
- [ ] **Step 3: Registrar rota `/activate` em `frontend/src/App.jsx`**
- [ ] **Step 4: Validar build do frontend**
  Executar `npm run build` na pasta `frontend/`.
- [ ] **Step 5: Commit semântico**
  `git commit -m "feat(frontend): adiciona campo de confirmacao de senha e tela de ativacao de conta (DEF-01, DEF-02)"`

---

### Task 5: Homologação e Verificação com Evidências

**Files:**
- Teste integrado ponta a ponta.

- [ ] **Step 1: Rodar backend e frontend localmente**
- [ ] **Step 2: Executar cenário de teste DEF-01 e DEF-02 na prática**
  1. Tentar cadastrar com senha `123456` -> verificar recusa.
  2. Tentar cadastrar com senhas divergentes -> verificar recusa.
  3. Cadastrar com sucesso -> verificar se exibe tela de confirmação de e-mail e não faz login automático.
  4. Tentar logar com a conta criada -> verificar bloqueio 403.
  5. Acessar link de ativação -> verificar ativação da conta.
  6. Fazer login com a conta ativada -> acesso liberado com sucesso.
- [ ] **Step 3: Sincronização Git com repositório remoto**
  `git push origin main`.

