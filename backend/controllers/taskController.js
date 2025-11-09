const db = require("../db/db");

exports.getTasks = (req, res) => {
  db.all(
    `SELECT tasks.id, tasks.title, tasks.description, tasks.due_date, subjects.name AS subject_name
     FROM tasks
     LEFT JOIN subjects ON tasks.subject_id = subjects.id`,
    [],
    (err, rows) => {
      if (err) return res.status(500).json({ error: err.message });
      res.json(rows);
    }
  );
};

exports.createTask = (req, res) => {
  const { title, description, due_date, subject_id } = req.body;

  if (!title) return res.status(400).json({ error: "Título é obrigatório." });

  db.run(
    `INSERT INTO tasks (title, description, due_date, subject_id)
     VALUES (?, ?, ?, ?)`,
    [title, description, due_date, subject_id || null],
    function (err) {
      if (err) return res.status(500).json({ error: err.message });

      res.status(201).json({
        id: this.lastID,
        title,
        description,
        due_date,
        subject_id,
      });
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
