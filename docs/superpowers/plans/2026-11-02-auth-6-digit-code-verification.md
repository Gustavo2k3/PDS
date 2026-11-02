# Plano de Implementação — Ativação por Código de 6 Dígitos (DEF-02 / Opção A)

## Contexto & Objetivo
Substituir a dependência exclusiva de abertura de links em navegadores externos pela verificação direta por **código numérico de 6 dígitos**. O usuário se cadastra, recebe o código na caixa de e-mail e o digita diretamente na própria tela do StudyTrack sem qualquer burocracia de links quebrados ou problemas de `localhost`.

---

## Fases de Execução

### Fase 1: Atualização do Serviço de E-mail (`backend/utils/emailService.js`)
- Alterar o template do e-mail de ativação para exibir com destaque o **código de 6 dígitos** (caixa visual, fonte grande e legível, espaçamento entre dígitos).
- Manter também o botão com link como alternativa secundária.

### Fase 2: Backend — TDD & Controladores
1. Adicionar testes unitários/integrados em `backend/tests/auth.test.js`:
   - Validação de formato do código de 6 dígitos.
   - Ativação com código correto via `POST /users/verify-code`.
   - Rejeição de código incorreto com HTTP 400.
   - Reenvio de código via `POST /users/resend-code`.
2. Implementar em `backend/controllers/userController.js`:
   - Geração de código numérico de 6 dígitos (`Math.floor(100000 + Math.random() * 900000).toString()`) no `registerUser`.
   - Rota `verifyCode` (`POST /users/verify-code`).
   - Rota `resendCode` (`POST /users/resend-code`).
3. Registrar rotas em `backend/routes/userRoutes.js`.

### Fase 3: Frontend — API e Interface de Usuário
1. Adicionar em `frontend/src/api/api.js`:
   - `verifyCode(email, code)`
   - `resendVerificationCode(email)`
2. Atualizar `frontend/src/pages/Register.jsx`:
   - Criar estado para digitação do código de 6 dígitos após o envio do formulário.
   - Campo numérico estilizado com foco automático e máscara de 6 dígitos.
   - Feedback em tempo real (carregando, sucesso, código inválido).
   - Botão para reenviar código caso necessário.
   - Transição suave para Login após a ativação.

### Fase 4: Verificação e Validação com Evidências
1. Rodar os testes automatizados do backend (`npm test`).
2. Testar o fluxo completo de registro com código real.
3. Verificar o commit semântico na branch `main`.

