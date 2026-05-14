const sqlite3 = require("sqlite3").verbose();
const path = require("path");

const dbPath = path.resolve(__dirname, "../database_v2.sqlite");
const db = new sqlite3.Database(dbPath, (err) => {
  if (err) {
    console.error("Erro ao conectar ao SQLite:", err);
  } else {
    console.log("Banco de dados SQLite conectado!");
    db.run("PRAGMA foreign_keys = ON", (err) => {
      if (err) console.error("Erro ao ativar Foreign Keys:", err);
    });
    // Limpeza de orfãos (caso tenha deletado matérias sem FK ativado antes)
    db.run("DELETE FROM study_sessions WHERE subject_id NOT IN (SELECT id FROM subjects)", () => { });
    db.run("DELETE FROM tasks WHERE subject_id NOT IN (SELECT id FROM subjects)", () => { });
    db.run("DELETE FROM revisions WHERE subject_id NOT IN (SELECT id FROM subjects)", () => { });
  }
});

// Criação das tabelas
db.serialize(() => {
  // Usuários
  db.run(`
    CREATE TABLE IF NOT EXISTS users (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      name TEXT,
      email TEXT UNIQUE,
      password TEXT,
      reset_token TEXT,
      reset_expires INTEGER
    )
  `, (err) => {
    if (!err) {
      // Tenta adicionar colunas caso a tabela já exista sem elas (migração manual simples)
      db.run("ALTER TABLE users ADD COLUMN reset_token TEXT", () => { });
      db.run("ALTER TABLE users ADD COLUMN reset_expires INTEGER", () => { });
    }
  });

  // Matérias (Vinculadas ao usuário)
  db.run(`
    CREATE TABLE IF NOT EXISTS subjects (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      user_id INTEGER,
      name TEXT,
      description TEXT,
      color TEXT DEFAULT '#4F46E5',
      is_archived INTEGER DEFAULT 0,
      tags TEXT,
      FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    )
  `, (err) => {
    if (!err) {
      db.run("ALTER TABLE subjects ADD COLUMN is_archived INTEGER DEFAULT 0", () => { });
      db.run("ALTER TABLE subjects ADD COLUMN tags TEXT", () => { });
    }
  });

  // Tarefas (Vinculadas ao usuário e matéria)
  db.run(`
    CREATE TABLE IF NOT EXISTS tasks (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      user_id INTEGER,
      subject_id INTEGER,
      title TEXT,
      description TEXT,
      due_date TEXT,
      status TEXT DEFAULT 'pending',
      estimated_hours REAL,
      priority TEXT DEFAULT 'Medium',
      FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
      FOREIGN KEY (subject_id) REFERENCES subjects(id) ON DELETE CASCADE
    )
  `, (err) => {
    if (!err) {
      db.run("ALTER TABLE tasks ADD COLUMN estimated_hours REAL", () => { });
      db.run("ALTER TABLE tasks ADD COLUMN priority TEXT DEFAULT 'Medium'", () => { });
    }
  });

  // Sessões de Estudo (Registro de tempo)
  db.run(`
    CREATE TABLE IF NOT EXISTS study_sessions (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      user_id INTEGER,
      subject_id INTEGER,
      duration_minutes INTEGER,
      date TEXT,
      notes TEXT,
      FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
      FOREIGN KEY (subject_id) REFERENCES subjects(id) ON DELETE CASCADE
    )
  `);

  // Metas Semanais (Por usuário)
  db.run(`
    CREATE TABLE IF NOT EXISTS goals (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      user_id INTEGER,
      weekly_target_minutes INTEGER,
      week_start_date TEXT,
      FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    )
  `);

  // Revisões Automáticas
  db.run(`
    CREATE TABLE IF NOT EXISTS revisions (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      user_id INTEGER,
      subject_id INTEGER,
      topic TEXT,
      scheduled_date TEXT,
      completed BOOLEAN DEFAULT 0,
      FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
      FOREIGN KEY (subject_id) REFERENCES subjects(id) ON DELETE CASCADE
    )
  `);

  console.log("✅ Tabelas criadas/verificadas com sucesso!");
});

module.exports = db;
