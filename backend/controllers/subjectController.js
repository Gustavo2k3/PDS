const db = require('../db/db');

// Cria tabela de matérias, se não existir
db.run(`
  CREATE TABLE IF NOT EXISTS subjects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    description TEXT
  )
`);

exports.getSubjects = (req, res) => {
  db.all("SELECT * FROM subjects", [], (err, rows) => {
    if (err) return res.status(500).json({ error: err.message });
    res.json(rows);
  });
};

exports.createSubject = (req, res) => {
  const { name, description } = req.body;
  if (!name) return res.status(400).json({ error: "Nome da matéria é obrigatório." });

  db.run(
    "INSERT INTO subjects (name, description) VALUES (?, ?)",
    [name, description],
    function (err) {
      if (err) return res.status(500).json({ error: err.message });
      res.status(201).json({ id: this.lastID, name, description });
    }
  );
};
