const test = require('node:test');
const assert = require('node:assert');
const path = require('path');
require('dotenv').config({ path: path.resolve(__dirname, '../.env') });

const app = require('../server');
const db = require('../db/db');

let server;
let baseUrl;

test.before(async () => {
  await new Promise((resolve) => {
    server = app.listen(0, () => {
      const port = server.address().port;
      baseUrl = `http://localhost:${port}`;
      resolve();
    });
  });
});

test.after(async () => {
  if (server) {
    await new Promise((resolve) => server.close(resolve));
  }
});

test.describe('Suíte de Autenticação, Senhas Fortes e Verificação de E-mail (DEF-01 e DEF-02)', () => {
  const timestamp = Date.now();
  const testEmail = `teste_tdd_${timestamp}@email.com`;
  let verificationToken = null;

  test('DEF-01: Deve rejeitar cadastro com senha curta/fraca (123456)', async () => {
    const res = await fetch(`${baseUrl}/users/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        name: 'Usuario Fraco',
        email: `fraco_${timestamp}@email.com`,
        password: '123456'
      })
    });

    const data = await res.json();
    assert.strictEqual(res.status, 400, 'Deveria retornar status 400 para senha fraca');
    assert.match(data.error || '', /senha/i, 'Mensagem deve indicar erro na senha');
  });

  test('DEF-01: Deve rejeitar cadastro com senha puramente numérica (12345678)', async () => {
    const res = await fetch(`${baseUrl}/users/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        name: 'Usuario Numerico',
        email: `num_${timestamp}@email.com`,
        password: '12345678'
      })
    });

    const data = await res.json();
    assert.strictEqual(res.status, 400, 'Deveria retornar status 400 para senha sequencial/numerica');
    assert.match(data.error || '', /senha/i, 'Mensagem deve indicar erro na senha');
  });

  test('DEF-02: Deve cadastrar com senha forte sem auto-login e com status pendente de ativação', async () => {
    const res = await fetch(`${baseUrl}/users/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        name: 'Usuario TDD',
        email: testEmail,
        password: 'SenhaForte123!'
      })
    });

    const data = await res.json();
    assert.strictEqual(res.status, 201, 'Deveria criar usuário com status 201');
    assert.strictEqual(data.accessToken, undefined, 'Não deve emitir accessToken no cadastro (bloquear auto-login)');
    assert.ok(data.message, 'Deve conter mensagem instruindo a confirmação por e-mail');

    // Buscar token gerado no banco para o próximo passo do teste
    await new Promise((resolve) => {
      db.get('SELECT verification_token, is_verified FROM users WHERE email = ?', [testEmail], (err, row) => {
        assert.ifError(err);
        assert.ok(row, 'Usuário deve existir no banco');
        assert.strictEqual(row.is_verified, 0, 'Usuário recém-criado deve ter is_verified = 0');
        assert.ok(row.verification_token, 'Usuário deve ter token de verificação gerado');
        verificationToken = row.verification_token;
        resolve();
      });
    });
  });

  test('DEF-02: Deve bloquear login com conta pendente de ativação (is_verified = 0)', async () => {
    const res = await fetch(`${baseUrl}/users/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: testEmail,
        password: 'SenhaForte123!'
      })
    });

    const data = await res.json();
    assert.strictEqual(res.status, 403, 'Deveria retornar 403 Forbidden para conta não verificada');
    assert.match(data.error || '', /ativa|confirma/i, 'Mensagem deve indicar que a conta precisa ser ativada');
  });

  test('DEF-02: Deve ativar a conta com sucesso através do endpoint de verificação', async () => {
    assert.ok(verificationToken, 'Token de verificação deve ter sido recuperado');
    const res = await fetch(`${baseUrl}/users/verify/${verificationToken}`);
    const data = await res.json();

    assert.strictEqual(res.status, 200, 'Deveria retornar status 200 para token válido');
    assert.ok(data.success, 'Deveria indicar sucesso na ativação');

    // Confirmar atualização no banco
    await new Promise((resolve) => {
      db.get('SELECT is_verified, verification_token FROM users WHERE email = ?', [testEmail], (err, row) => {
        assert.ifError(err);
        assert.strictEqual(row.is_verified, 1, 'is_verified deve ser 1 após ativação');
        assert.strictEqual(row.verification_token, null, 'verification_token deve ser limpo');
        resolve();
      });
    });
  });

  test('DEF-02: Deve permitir login com sucesso após a ativação da conta', async () => {
    const res = await fetch(`${baseUrl}/users/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: testEmail,
        password: 'SenhaForte123!'
      })
    });

    const data = await res.json();
    assert.strictEqual(res.status, 200, 'Deveria autenticar com 200 após ativação');
    assert.ok(data.accessToken, 'Deve retornar accessToken válido');
    assert.strictEqual(data.email, testEmail);
  });
});
