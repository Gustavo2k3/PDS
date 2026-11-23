const path = require('path');
require('dotenv').config({ path: path.resolve(__dirname, '../.env') });
const { Pool } = require("pg");

const pool = new Pool({
  connectionString: process.env.DATABASE_URL
});

// Convert ? to $1, $2 and handle RETURNING id for SQLite compatibility
function convertQuery(query) {
  let i = 1;
  let newQuery = query.replace(/\?/g, () => `$${i++}`);
  const upper = newQuery.trim().toUpperCase();
  if (upper.startsWith('INSERT') && !upper.includes('RETURNING')) {
    newQuery += ' RETURNING id';
  }
  return newQuery;
}

const db = {
  run: function(query, params, callback) {
    if (typeof params === 'function') {
      callback = params;
      params = [];
    }
    pool.query(convertQuery(query), params || [])
      .then(res => {
        const context = { 
          changes: res.rowCount, 
          lastID: (res.rows && res.rows[0] && res.rows[0].id) ? res.rows[0].id : null 
        };
        if (callback) callback.call(context, null);
      })
      .catch(err => {
        // Ignore duplicate column errors from manual migrations
        if (err.message.includes('already exists')) {
            if (callback) callback(null);
            return;
        }
        console.error("DB RUN ERROR:", err.message, query);
        if (callback) callback(err);
      });
  },
  get: function(query, params, callback) {
    if (typeof params === 'function') {
      callback = params;
      params = [];
    }
    pool.query(convertQuery(query), params || [])
      .then(res => {
        if (callback) callback(null, res.rows[0] || null);
      })
      .catch(err => {
        console.error("DB GET ERROR:", err.message, query);
        if (callback) callback(err);
      });
  },
  all: function(query, params, callback) {
    if (typeof params === 'function') {
      callback = params;
      params = [];
    }
    pool.query(convertQuery(query), params || [])
      .then(res => {
        if (callback) callback(null, res.rows);
      })
      .catch(err => {
        console.error("DB ALL ERROR:", err.message, query);
        if (callback) callback(err);
      });
  },
  serialize: function(callback) {
    callback();
  }
};

async function initDB() {
  try {
    // Usuários
    await pool.query(`
      CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        name TEXT,
        email TEXT UNIQUE,
        password TEXT,
        reset_token TEXT,
        reset_expires BIGINT,
        is_verified INTEGER DEFAULT 0,
        verification_token TEXT
      )
    `);
    try { await pool.query("ALTER TABLE users ADD COLUMN reset_token TEXT"); } catch(e){}
    try { await pool.query("ALTER TABLE users ADD COLUMN reset_expires BIGINT"); } catch(e){}
    try { await pool.query("ALTER TABLE users ADD COLUMN is_verified INTEGER DEFAULT 0"); } catch(e){}
    try { await pool.query("ALTER TABLE users ADD COLUMN verification_token TEXT"); } catch(e){}

    // Matérias
    await pool.query(`
      CREATE TABLE IF NOT EXISTS subjects (
        id SERIAL PRIMARY KEY,
        user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
        name TEXT,
        description TEXT,
        color TEXT DEFAULT '#4F46E5',
        is_archived INTEGER DEFAULT 0,
        tags TEXT
      )
    `);
    try { await pool.query("ALTER TABLE subjects ADD COLUMN is_archived INTEGER DEFAULT 0"); } catch(e){}
    try { await pool.query("ALTER TABLE subjects ADD COLUMN tags TEXT"); } catch(e){}

    // Tarefas
    await pool.query(`
      CREATE TABLE IF NOT EXISTS tasks (
        id SERIAL PRIMARY KEY,
        user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
        subject_id INTEGER REFERENCES subjects(id) ON DELETE CASCADE,
        title TEXT,
        description TEXT,
        due_date TEXT,
        status TEXT DEFAULT 'pending',
        estimated_hours REAL,
        priority TEXT DEFAULT 'Medium'
      )
    `);
    try { await pool.query("ALTER TABLE tasks ADD COLUMN estimated_hours REAL"); } catch(e){}
    try { await pool.query("ALTER TABLE tasks ADD COLUMN priority TEXT DEFAULT 'Medium'"); } catch(e){}

    // Sessões
    await pool.query(`
      CREATE TABLE IF NOT EXISTS study_sessions (
        id SERIAL PRIMARY KEY,
        user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
        subject_id INTEGER REFERENCES subjects(id) ON DELETE CASCADE,
        duration_minutes INTEGER,
        date TEXT,
        notes TEXT
      )
    `);

    // Metas
    await pool.query(`
      CREATE TABLE IF NOT EXISTS goals (
        id SERIAL PRIMARY KEY,
        user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
        weekly_target_minutes INTEGER,
        week_start_date TEXT
      )
    `);

    // Revisões
    await pool.query(`
      CREATE TABLE IF NOT EXISTS revisions (
        id SERIAL PRIMARY KEY,
        user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
        subject_id INTEGER REFERENCES subjects(id) ON DELETE CASCADE,
        topic TEXT,
        scheduled_date TEXT,
        completed BOOLEAN DEFAULT false
      )
    `);

    console.log("✅ Tabelas PostgreSQL verificadas/criadas!");

    // Garantir conta de teste da ERS (usuarioteste@gmail.com) ativa
    try {
      const bcrypt = require('bcryptjs');
      const testHash = bcrypt.hashSync('teste123*', 8);
      const testUserCheck = await pool.query("SELECT id FROM users WHERE email = 'usuarioteste@gmail.com'");
      if (testUserCheck.rows.length === 0) {
        await pool.query(
          "INSERT INTO users (name, email, password, is_verified) VALUES ('Usuário Teste ERS', 'usuarioteste@gmail.com', $1, 1)",
          [testHash]
        );
        console.log("🌱 Conta de teste ERS (usuarioteste@gmail.com) criada e verificada!");
      } else {
        await pool.query(
          "UPDATE users SET is_verified = 1, verification_token = NULL, password = $1 WHERE email = 'usuarioteste@gmail.com'",
          [testHash]
        );
        console.log("🌱 Conta de teste ERS (usuarioteste@gmail.com) atualizada como verificada!");
      }
    } catch (seedErr) {
      console.error("Aviso ao semear usuário de teste:", seedErr.message);
    }
  } catch (err) {
    console.error("Erro ao criar tabelas no PostgreSQL:", err);
  }
}
initDB();

module.exports = db;
