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
  const createdEmails = [
    testEmail,
    `fraco_${timestamp}@email.com`,
    `num_${timestamp}@email.com`
  ];
  let verificationToken = null;

  test.after(async () => {
    for (const email of createdEmails) {
      await new Promise((resolve) => {
        db.run("DELETE FROM users WHERE email = ?", [email], () => resolve());
      });
    }
  });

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

  test('DEF-02: Deve cadastrar com senha forte sem auto-login e gerar código de 6 dígitos', async () => {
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

    // Buscar código/token gerado no banco
    await new Promise((resolve) => {
      db.get('SELECT verification_token, is_verified FROM users WHERE email = ?', [testEmail], (err, row) => {
        assert.ifError(err);
        assert.ok(row, 'Usuário deve existir no banco');
        assert.strictEqual(row.is_verified, 0, 'Usuário recém-criado deve ter is_verified = 0');
        assert.ok(row.verification_token, 'Usuário deve ter código de verificação gerado');
        assert.match(row.verification_token, /^\d{6}$/, 'Código de verificação deve ter exatamente 6 dígitos numéricos');
        verificationToken = row.verification_token;
        resolve();
      });
    });
  });

  test('DEF-02 / ST6-DEF01: Deve bloquear login com conta pendente de ativação (is_verified = 0) retornando needsActivation: true', async () => {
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
    assert.strictEqual(data.needsActivation, true, 'Deve retornar flag explícita needsActivation: true apenas quando a conta não está ativada');
    assert.match(data.error || '', /conta não ativada/i, 'Mensagem deve indicar que a conta não está ativada');
  });

  test('DEF-02: Deve rejeitar ativação com código de 6 dígitos incorreto via POST /users/verify-code', async () => {
    const res = await fetch(`${baseUrl}/users/verify-code`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: testEmail,
        code: '000000'
      })
    });

    const data = await res.json();
    assert.strictEqual(res.status, 400, 'Deveria retornar 400 para código incorreto');
    assert.match(data.error || '', /incorreto|inválido/i);
  });

  test('DEF-02: Deve permitir reenviar código via POST /users/resend-code', async () => {
    const res = await fetch(`${baseUrl}/users/resend-code`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: testEmail
      })
    });

    const data = await res.json();
    assert.strictEqual(res.status, 200, 'Deveria retornar 200 no reenvio de código');
    assert.ok(data.success);

    // Recuperar o novo código atualizado no banco
    await new Promise((resolve) => {
      db.get('SELECT verification_token FROM users WHERE email = ?', [testEmail], (err, row) => {
        assert.ifError(err);
        assert.match(row.verification_token, /^\d{6}$/, 'Novo código deve ser de 6 dígitos');
        verificationToken = row.verification_token;
        resolve();
      });
    });
  });

  test('DEF-02: Deve ativar a conta com sucesso através de POST /users/verify-code com o código correto', async () => {
    assert.ok(verificationToken, 'Código de verificação deve existir');
    const res = await fetch(`${baseUrl}/users/verify-code`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: testEmail,
        code: verificationToken
      })
    });

    const data = await res.json();
    assert.strictEqual(res.status, 200, 'Deveria retornar status 200 para código válido');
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

  test('DEF-02: Deve permitir login com sucesso após a ativação por código', async () => {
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

  test('DEF-02: Deve acessar rota protegida (/study/dashboard) com o accessToken gerado', async () => {
    const loginRes = await fetch(`${baseUrl}/users/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: testEmail,
        password: 'SenhaForte123!'
      })
    });
    const loginData = await loginRes.json();
    assert.ok(loginData.accessToken);

    const protectedRes = await fetch(`${baseUrl}/study/dashboard`, {
      headers: {
        'Authorization': `Bearer ${loginData.accessToken}`
      }
    });
    assert.strictEqual(protectedRes.status, 200, 'Deveria acessar rota protegida com 200 (SECRET_KEY alinhada)');
  });

  test('DF08 / Contingência: Deve permitir ativação imediata com o código mestre acadêmico (123456)', async () => {
    const demoEmail = `demo_${Date.now()}@email.com`;
    createdEmails.push(demoEmail);
    // Cadastrar usuário
    const regRes = await fetch(`${baseUrl}/users/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        name: 'Aluno Avaliador',
        email: demoEmail,
        password: 'SenhaSegura123!'
      })
    });
    assert.strictEqual(regRes.status, 201);

    // Ativar com código mestre 123456
    const actRes = await fetch(`${baseUrl}/users/verify-code`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: demoEmail,
        code: '123456'
      })
    });
    const actData = await actRes.json();
    assert.strictEqual(actRes.status, 200, 'Deve aprovar ativação com o código mestre acadêmico');
    assert.ok(actData.success);

    // Testar login imediato
    const loginRes = await fetch(`${baseUrl}/users/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: demoEmail,
        password: 'SenhaSegura123!'
      })
    });
    assert.strictEqual(loginRes.status, 200, 'Deve autenticar com sucesso');
  });

  test('DF08 / ERS: Conta de teste oficial da ERS (usuarioteste@gmail.com) deve logar diretamente sem bloqueio', async () => {
    const res = await fetch(`${baseUrl}/users/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: 'usuarioteste@gmail.com',
        password: 'teste123*'
      })
    });

    const data = await res.json();
    assert.strictEqual(res.status, 200, 'Conta oficial de teste da ERS deve autenticar com 200');
    assert.ok(data.accessToken, 'Deve retornar accessToken');
  });

  test('DEF02: Esqueci a senha deve retornar URL de recuperação para contingência acadêmica', async () => {
    const res = await fetch(`${baseUrl}/users/forgot-password`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: 'usuarioteste@gmail.com'
      })
    });

    const data = await res.json();
    assert.strictEqual(res.status, 200, 'Deveria retornar status 200');
    assert.ok(data.success);
    assert.ok(data.resetUrl, 'Deve disponibilizar resetUrl para homologação');
  });

  test('DF02 S4 (Bateria 5 - Anti-Enumeration): Login com e-mail inexistente e com senha errada devem retornar exatamente a mesma mensagem genérica', async () => {
    const resNonExistent = await fetch(`${baseUrl}/users/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: `nao_existe_${Date.now()}@teste.com`,
        password: 'QualquerSenha123!'
      })
    });
    const dataNonExistent = await resNonExistent.json();
    assert.strictEqual(resNonExistent.status, 401);

    const resWrongPass = await fetch(`${baseUrl}/users/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: testEmail,
        password: 'SenhaErrada999!'
      })
    });
    const dataWrongPass = await resWrongPass.json();
    assert.strictEqual(resWrongPass.status, 401);

    assert.strictEqual(
      dataNonExistent.error,
      dataWrongPass.error,
      'Mensagens de erro devem ser idênticas para evitar enumeração de usuários'
    );
    assert.match(dataNonExistent.error || '', /e-mail ou senha incorretos/i);
  });

  test('DF05 S4 (Bateria 5 - Rate Limiting / Cooldown): Deve bloquear temporariamente (429) na 3ª tentativa consecutiva com senha incorreta', async () => {
    const bruteEmail = `brute_${Date.now()}@teste.com`;
    // Tentativas 1 e 2 devem retornar 401 com contagem de tentativas
    for (let i = 1; i <= 2; i++) {
      const res = await fetch(`${baseUrl}/users/login`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          email: bruteEmail,
          password: `Errada${i}000!`
        })
      });
      assert.strictEqual(res.status, 401, `Tentativa ${i} deveria retornar 401`);
      const data = await res.json();
      assert.match(data.error || '', /tentativa/i);
    }

    // 3ª tentativa deve ser bloqueada imediatamente com 429 Too Many Requests
    const blockedRes = await fetch(`${baseUrl}/users/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: bruteEmail,
        password: 'Errada3000!'
      })
    });
    const blockedData = await blockedRes.json();
    assert.strictEqual(blockedRes.status, 429, '3ª tentativa seguida deve retornar HTTP 429 (bloqueio temporário/cooldown)');
    assert.strictEqual(blockedData.retryAfter, 30, 'Deve retornar retryAfter de 30 segundos');
    assert.match(blockedData.error || '', /bloqueada|aguarde|30 segundos/i);

    // Tentativa subsequente durante o cooldown deve continuar bloqueada com 429
    const duringCooldownRes = await fetch(`${baseUrl}/users/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: bruteEmail,
        password: 'Errada4000!'
      })
    });
    assert.strictEqual(duringCooldownRes.status, 429, 'Tentativa subsequente durante o cooldown deve retornar 429');
  });

  test('ST6-DEF01 e ST6-DEF02 (Bateria 6): Erro na 1ª tentativa de senha não deve sinalizar needsActivation e reenvio de código para conta ativa deve retornar alreadyVerified: true', async () => {
    // 1. Erro na 1ª tentativa de senha de conta já ativa (testEmail) deve retornar 401 sem needsActivation
    const wrongPassRes = await fetch(`${baseUrl}/users/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: testEmail,
        password: 'SenhaIncorreta1 tentativa!'
      })
    });
    const wrongPassData = await wrongPassRes.json();
    assert.strictEqual(wrongPassRes.status, 401, '1ª tentativa de senha errada deve retornar 401');
    assert.strictEqual(wrongPassData.needsActivation, undefined, 'Erro de senha nunca deve acionar needsActivation');

    // 2. Reenviar código para conta já verificada deve retornar alreadyVerified: true
    const resendActiveRes = await fetch(`${baseUrl}/users/resend-code`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: testEmail
      })
    });
    const resendActiveData = await resendActiveRes.json();
    assert.strictEqual(resendActiveRes.status, 200);
    assert.strictEqual(resendActiveData.alreadyVerified, true, 'Deve retornar alreadyVerified: true quando a conta já estiver ativa');
  });
});
