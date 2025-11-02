const sqlite3 = require("sqlite3").verbose();
const path = require("path");

const dbPath = path.resolve(__dirname, "database.sqlite");
const db = new sqlite3.Database(dbPath, (err) => {
  if (err) console.error("Erro ao conectar ao SQLite:", err);
  else console.log("Banco de dados SQLite conectado!");
});

// 🔹 Criação das tabelas dentro de serialize (ordem garantida)
db.serialize(() => {

  db.run("DROP TABLE IF EXISTS users");
  db.run("DROP TABLE IF EXISTS subjects");
  db.run("DROP TABLE IF EXISTS tasks");
  
  db.run(`
    CREATE TABLE IF NOT EXISTS users (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      name TEXT,
      email TEXT UNIQUE,
      password TEXT
    )
  `);

  db.run(`
    CREATE TABLE IF NOT EXISTS subjects (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      name TEXT,
      description TEXT
    )
  `);

  db.run(`
    CREATE TABLE IF NOT EXISTS tasks (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      title TEXT,
      description TEXT,
      due_date TEXT,
      subject_id INTEGER,
      FOREIGN KEY (subject_id) REFERENCES subjects(id)
    )
  `);

  console.log("✅ Tabelas criadas/verificadas com sucesso!");
});

module.exports = db;
