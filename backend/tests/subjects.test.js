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
let testUserId;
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
        testUserId = this.lastID || 1;
        authToken = jwt.sign({ id: testUserId, email: testEmail }, SECRET_KEY, { expiresIn: '1h' });
        resolve();
      }
    );
  });
});

test.after(async () => {
  if (testUserId) {
    await new Promise((resolve) => {
      db.run("DELETE FROM users WHERE id = ?", [testUserId], () => resolve());
    });
  }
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

  test('RN-003: Deve arquivar matéria (is_archived = 1) em vez de apagar caso possua sessões registradas (DELETE /subjects/:id)', async () => {
    // 1. Criar uma matéria específica para o teste
    const subRes = await fetch(`${baseUrl}/subjects`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${authToken}`
      },
      body: JSON.stringify({
        name: 'Matéria com Sessão RN-003',
        description: 'Teste de soft-delete',
        color: '#6366F1'
      })
    });
    const subData = await subRes.json();
    assert.strictEqual(subRes.status, 201);
    const subjectId = subData.id;

    // 2. Criar uma sessão de estudo para essa matéria
    const sessRes = await fetch(`${baseUrl}/study/sessions`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${authToken}`
      },
      body: JSON.stringify({
        subject_id: subjectId,
        duration_minutes: 30,
        notes: 'Sessão para testar RN-003'
      })
    });
    assert.strictEqual(sessRes.status, 201);

    // 3. Tentar excluir a matéria
    const delRes = await fetch(`${baseUrl}/subjects/${subjectId}`, {
      method: 'DELETE',
      headers: {
        'Authorization': `Bearer ${authToken}`
      }
    });
    const delData = await delRes.json();
    assert.strictEqual(delRes.status, 200, 'DELETE deve retornar 200');
    assert.strictEqual(delData.archived, true, 'Deve indicar archived: true');

    // 4. Verificar se a matéria continua no banco com is_archived = 1
    const checkSubject = await new Promise((resolve, reject) => {
      db.get("SELECT * FROM subjects WHERE id = ?", [subjectId], (err, row) => {
        if (err) return reject(err);
        resolve(row);
      });
    });
    assert.ok(checkSubject, 'Matéria não pode ter sido apagada fisicamente');
    assert.strictEqual(Number(checkSubject.is_archived), 1, 'is_archived deve ser 1');

    // 5. Verificar se a sessão de estudo permanece intacta no banco
    const checkSessions = await new Promise((resolve, reject) => {
      db.all("SELECT * FROM study_sessions WHERE subject_id = ?", [subjectId], (err, rows) => {
        if (err) return reject(err);
        resolve(rows);
      });
    });
    assert.ok(checkSessions && checkSessions.length > 0, 'As sessões de estudo da matéria arquivada devem ser preservadas');
  });

  test('DF09 (Bateria 5): Deve rejeitar matéria com descrição > 300 caracteres ou tags > 100 caracteres', async () => {
    const resDesc = await fetch(`${baseUrl}/subjects`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${authToken}`
      },
      body: JSON.stringify({
        name: 'Matéria Desc Longa',
        description: 'D'.repeat(301),
        color: '#4F46E5'
      })
    });
    const dataDesc = await resDesc.json();
    assert.strictEqual(resDesc.status, 400, 'Deveria retornar 400 para descrição > 300 caracteres');
    assert.match(dataDesc.error || '', /descrição|300|caracteres/i);

    const resTags = await fetch(`${baseUrl}/subjects`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${authToken}`
      },
      body: JSON.stringify({
        name: 'Matéria Tags Longa',
        description: 'Descrição normal',
        tags: 'T'.repeat(101),
        color: '#4F46E5'
      })
    });
    const dataTags = await resTags.json();
    assert.strictEqual(resTags.status, 400, 'Deveria retornar 400 para tags > 100 caracteres');
    assert.match(dataTags.error || '', /tag|100|caracteres/i);
  });

  test('Duplicidade: Deve rejeitar criação ou edição de matéria com nome já existente para o mesmo usuário (HTTP 409)', async () => {
    const res1 = await fetch(`${baseUrl}/subjects`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${authToken}`
      },
      body: JSON.stringify({
        name: 'Algoritmos',
        description: 'Primeira matéria',
        color: '#4F46E5'
      })
    });
    assert.strictEqual(res1.status, 201, 'Primeira criação deve ter sucesso');

    const resDup = await fetch(`${baseUrl}/subjects`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${authToken}`
      },
      body: JSON.stringify({
        name: '  algoritmos  ',
        description: 'Duplicada',
        color: '#4F46E5'
      })
    });
    const dataDup = await resDup.json();
    assert.strictEqual(resDup.status, 409, 'Deveria retornar 409 ao duplicar nome de matéria');
    assert.match(dataDup.error || '', /já existe|duplicad/i);

    const res2 = await fetch(`${baseUrl}/subjects`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${authToken}`
      },
      body: JSON.stringify({
        name: 'Redes de Computadores',
        description: 'Segunda matéria',
        color: '#10B981'
      })
    });
    const data2 = await res2.json();
    assert.strictEqual(res2.status, 201);

    const resEditDup = await fetch(`${baseUrl}/subjects/${data2.id}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${authToken}`
      },
      body: JSON.stringify({
        name: 'Algoritmos',
        description: 'Tentando renomear para nome duplicado',
        color: '#10B981'
      })
    });
    const dataEditDup = await resEditDup.json();
    assert.strictEqual(resEditDup.status, 409, 'Deveria retornar 409 ao editar para nome já existente');
    assert.match(dataEditDup.error || '', /já existe|duplicad/i);
  });
});
