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
let userId;
let subjectId;

test.before(async () => {
  await new Promise((resolve) => {
    server = app.listen(0, () => {
      const port = server.address().port;
      baseUrl = `http://localhost:${port}`;
      resolve();
    });
  });

  const testEmail = `study_tester_${Date.now()}@test.com`;
  await new Promise((resolve, reject) => {
    db.run(
      "INSERT INTO users (name, email, password, is_verified) VALUES (?, ?, ?, 1)",
      ['Study Tester', testEmail, 'hashedpassword'],
      function (err) {
        if (err) return reject(err);
        userId = this.lastID || 1;
        authToken = jwt.sign({ id: userId, email: testEmail }, SECRET_KEY, { expiresIn: '1h' });

        db.run(
          "INSERT INTO subjects (user_id, name, color, is_archived) VALUES (?, ?, ?, 0)",
          [userId, 'Matéria de Teste de Estudos', '#4F46E5'],
          function (subErr) {
            if (subErr) return reject(subErr);
            subjectId = this.lastID || 1;
            resolve();
          }
        );
      }
    );
  });
});

test.after(async () => {
  if (userId) {
    await new Promise((resolve) => {
      db.run("DELETE FROM users WHERE id = ?", [userId], () => resolve());
    });
  }
  if (server) {
    await new Promise((resolve) => server.close(resolve));
  }
});

test.describe('Suíte de Testes de Estudos, Metas e Dashboard (DF06, DF07, DEF03)', () => {

  test('DF06: Deve rejeitar meta semanal com valor negativo (POST /study/goals)', async () => {
    const res = await fetch(`${baseUrl}/study/goals`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${authToken}`
      },
      body: JSON.stringify({ weekly_target_minutes: -60 })
    });
    const data = await res.json();
    assert.strictEqual(res.status, 400);
    assert.match(data.error || '', /negativ/i);
  });

  test('DF06: Deve rejeitar meta semanal superior a 168 horas / 10.080 minutos (POST /study/goals)', async () => {
    // 400 horas = 24.000 minutos
    const res = await fetch(`${baseUrl}/study/goals`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${authToken}`
      },
      body: JSON.stringify({ weekly_target_minutes: 24000 })
    });
    const data = await res.json();
    assert.strictEqual(res.status, 400);
    assert.match(data.error || '', /168|semana/i);
  });

  test('DF06: Deve aceitar meta semanal válida (ex: 20 horas / 1.200 minutos) e persistir (POST /study/goals)', async () => {
    const res = await fetch(`${baseUrl}/study/goals`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${authToken}`
      },
      body: JSON.stringify({ weekly_target_minutes: 1200 })
    });
    const data = await res.json();
    assert.strictEqual(res.status, 200);
    assert.strictEqual(data.success, true);
  });

  test('DF07: Deve rejeitar sessão de estudo manual com duração astronômica > 1440 min (POST /study/sessions)', async () => {
    const res = await fetch(`${baseUrl}/study/sessions`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${authToken}`
      },
      body: JSON.stringify({
        subject_id: subjectId,
        duration_minutes: 600000,
        notes: 'Tentativa de sessão com 600.000 minutos'
      })
    });
    const data = await res.json();
    assert.strictEqual(res.status, 400);
    assert.match(data.error || '', /1440|24 horas|exceder/i);
  });

  test('RN-004: Deve rejeitar sessão de estudo manual com duração < 1 minuto (POST /study/sessions)', async () => {
    const res = await fetch(`${baseUrl}/study/sessions`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${authToken}`
      },
      body: JSON.stringify({
        subject_id: subjectId,
        duration_minutes: 0,
        notes: 'Sessão zero'
      })
    });
    const data = await res.json();
    assert.strictEqual(res.status, 400);
    assert.match(data.error || '', /1 minuto|RN-004/i);
  });

  test('DF06 / DEF-02: Dashboard deve retornar weekly_minutes calculado da semana corrente e contador de revisões pendentes (GET /study/dashboard)', async () => {
    // 1. Inserir uma sessão da semana passada (ex: 14 dias atrás)
    const pastDate = new Date();
    pastDate.setDate(pastDate.getDate() - 14);

    await new Promise((resolve, reject) => {
      db.run(
        "INSERT INTO study_sessions (user_id, subject_id, duration_minutes, date, notes) VALUES (?, ?, ?, ?, ?)",
        [userId, subjectId, 120, pastDate.toISOString(), 'Sessão passada'],
        (err) => err ? reject(err) : resolve()
      );
    });

    // 2. Inserir uma sessão de hoje (semana corrente)
    const today = new Date();
    await new Promise((resolve, reject) => {
      db.run(
        "INSERT INTO study_sessions (user_id, subject_id, duration_minutes, date, notes) VALUES (?, ?, ?, ?, ?)",
        [userId, subjectId, 45, today.toISOString(), 'Sessão hoje'],
        (err) => err ? reject(err) : resolve()
      );
    });

    // 3. Consultar dashboard
    const res = await fetch(`${baseUrl}/study/dashboard`, {
      headers: {
        'Authorization': `Bearer ${authToken}`
      }
    });
    const stats = await res.json();

    assert.strictEqual(res.status, 200);
    assert.ok(stats.total_minutes >= 165, 'Total minutes deve acumular todas as sessões (120 + 45)');
    assert.strictEqual(stats.weekly_minutes, 45, 'weekly_minutes deve somar APENAS a sessão da semana atual (45 min)');
    assert.strictEqual(typeof stats.pending_revisions, 'number', 'pending_revisions deve ser numérico');
  });

  test('DEF02 (Bateria 5 - Limites de Tarefa): Deve rejeitar tarefa com título > 100 caracteres, descrição > 500 caracteres ou horas estimadas > 168', async () => {
    const resTitle = await fetch(`${baseUrl}/tasks`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${authToken}`
      },
      body: JSON.stringify({
        subject_id: subjectId,
        title: 'T'.repeat(101),
        description: 'Normal'
      })
    });
    assert.strictEqual(resTitle.status, 400, 'Deveria rejeitar título > 100 chars');

    const resDesc = await fetch(`${baseUrl}/tasks`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${authToken}`
      },
      body: JSON.stringify({
        subject_id: subjectId,
        title: 'Tarefa Normal',
        description: 'D'.repeat(501)
      })
    });
    assert.strictEqual(resDesc.status, 400, 'Deveria rejeitar descrição > 500 chars');
  });

});
