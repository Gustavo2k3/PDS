const test = require('node:test');
const assert = require('node:assert');
const path = require('path');
require('dotenv').config({ path: path.resolve(__dirname, '../.env') });
const jwt = require('jsonwebtoken');

const app = require('../server');
const db = require('../db/db');

const SECRET_KEY = process.env.JWT_SECRET || 'mysecretkey';
let server;
let baseUrl;
let authToken;
let createdSubjectId;

test.before(async () => {
  await new Promise((resolve) => {
    server = app.listen(0, () => {
      const port = server.address().port;
      baseUrl = `http://localhost:${port}`;
      resolve();
    });
  });

  // Criar usuário para o teste de matérias
  const testEmail = `subject_tester_${Date.now()}@test.com`;
  await new Promise((resolve, reject) => {
    db.run(
      "INSERT INTO users (name, email, password, is_verified) VALUES (?, ?, ?, 1)",
      ['Subject Tester', testEmail, 'hashedpassword'],
      function (err) {
        if (err) return reject(err);
        const userId = this.lastID || 1;
        authToken = jwt.sign({ id: userId, email: testEmail }, SECRET_KEY, { expiresIn: '1h' });
        resolve();
      }
    );
  });
});

test.after(async () => {
  if (server) {
    await new Promise((resolve) => server.close(resolve));
  }
});

test.describe('Suíte de Testes de Matérias: Limite de Caracteres (DEF-03)', () => {
  const longName = "A".repeat(51); // 51 caracteres (excede o limite de 50)
  const validName = "A".repeat(50); // 50 caracteres exatos

  test('DEF-03: Deve rejeitar criação de matéria com nome superior a 50 caracteres (POST /subjects)', async () => {
    const res = await fetch(`${baseUrl}/subjects`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${authToken}`
      },
      body: JSON.stringify({
        name: longName,
        description: 'Teste de nome excessivo',
        color: '#4F46E5'
      })
    });

    const data = await res.json();
    assert.strictEqual(res.status, 400, 'Deveria retornar status 400 ao exceder 50 caracteres');
    assert.match(data.error || '', /50|caracteres|limite/i, 'Mensagem deve indicar a restrição de tamanho');
  });

  test('DEF-03: Deve aceitar criação de matéria com nome de até 50 caracteres (POST /subjects)', async () => {
    assert.strictEqual(validName.length, 50, 'Nome de teste deve ter exatamente 50 caracteres');

    const res = await fetch(`${baseUrl}/subjects`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${authToken}`
      },
      body: JSON.stringify({
        name: validName,
        description: 'Matéria com limite válido',
        color: '#10B981'
      })
    });

    const data = await res.json();
    assert.strictEqual(res.status, 201, 'Deveria criar matéria válida com status 201');
    assert.ok(data.id, 'Deve retornar o ID da matéria criada');
    createdSubjectId = data.id;
  });

  test('DEF-03: Deve rejeitar atualização de matéria com nome superior a 50 caracteres (PUT /subjects/:id)', async () => {
    assert.ok(createdSubjectId, 'ID da matéria criada deve existir');

    const res = await fetch(`${baseUrl}/subjects/${createdSubjectId}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${authToken}`
      },
      body: JSON.stringify({
        name: longName,
        description: 'Tentativa de estourar limite na edição'
      })
    });

    const data = await res.json();
    assert.strictEqual(res.status, 400, 'Deveria retornar 400 na edição com nome > 50 caracteres');
    assert.match(data.error || '', /50|caracteres|limite/i);
  });
});
