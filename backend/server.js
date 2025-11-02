const express = require('express');
const cors = require('cors');
const app = express();
const PORT = 5000;
const db = require('./db/db');

// Criação das tabelas ao iniciar o servidor
db.serialize(() => {
  db.run("DROP TABLE IF EXISTS users");
  db.run("DROP TABLE IF EXISTS subjects");
  db.run("DROP TABLE IF EXISTS tasks");

  db.run(`
    CREATE TABLE users (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      name TEXT,
      email TEXT,
      password TEXT
    )
  `);

  db.run(`
    CREATE TABLE subjects (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      name TEXT NOT NULL,
      description TEXT
    )
  `);

  db.run(`
    CREATE TABLE tasks (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      title TEXT NOT NULL,
      description TEXT,
      due_date TEXT,
      subject_id INTEGER,
      completed INTEGER DEFAULT 0,
      FOREIGN KEY(subject_id) REFERENCES subjects(id)
    )
  `);

  console.log("✅ Tabelas recriadas do zero!");
});


// Rotas
const userRoutes = require('./routes/userRoutes');
const subjectRoutes = require('./routes/subjectRoutes');
const taskRoutes = require('./routes/taskRoutes');

app.use(cors());
app.use(express.json());
app.use('/users', userRoutes);
app.use('/subjects', subjectRoutes);
app.use('/tasks', taskRoutes);

// Inicia servidor
app.listen(PORT, () => console.log(`Servidor rodando na porta ${PORT}`));
