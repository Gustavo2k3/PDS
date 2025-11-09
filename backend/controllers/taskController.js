const db = require('../db/db');

// Cria tabela de tarefas, se não existir
db.run(`
  CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    due_date TEXT,
    subject_id INTEGER,
    completed INTEGER DEFAULT 0,
    FOREIGN KEY(subject_id) REFERENCES subjects(id)
  )
`);

exports.getTasks = (req, res) => {
  db.all("SELECT * FROM tasks", [], (err, rows) => {
    if (err) return res.status(500).json({ error: err.message });
    res.json(rows);
  });
};

exports.createTask = (req, res) => {
  const { title, description, due_date, subject_id } = req.body;
  if (!title) return res.status(400).json({ error: "Título da tarefa é obrigatório." });

  db.run(
    "INSERT INTO tasks (title, description, due_date, subject_id) VALUES (?, ?, ?, ?)",
    [title, description, due_date, subject_id],
    function (err) {
      if (err) return res.status(500).json({ error: err.message });
      res.status(201).json({ id: this.lastID, title, description, due_date, subject_id });
    }
  );
};

exports.deleteTask = (req, res) => {
  const { id } = req.params;

  db.run("DELETE FROM tasks WHERE id = ?", [id], function (err) {
    if (err) return res.status(500).json({ error: err.message });

    if (this.changes === 0) {
      return res.status(404).json({ error: "Tarefa não encontrada." });
    }

    res.json({ message: "✅ Tarefa excluída com sucesso" });
  });
};
