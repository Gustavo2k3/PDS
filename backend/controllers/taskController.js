const db = require('../db/db');

exports.getTasks = (req, res) => {
  const userId = req.user.id;
  db.all(
    `SELECT tasks.*, subjects.name as subject_name 
     FROM tasks 
     LEFT JOIN subjects ON tasks.subject_id = subjects.id
     WHERE tasks.user_id = ?`,
    [userId],
    (err, rows) => {
      if (err) return res.status(500).json({ error: err.message });
      res.json(rows);
    });
};

exports.createTask = (req, res) => {
  const { subject_id, title, description, due_date, estimated_hours, priority } = req.body;
  const userId = req.user.id;

  if (!title || !subject_id) return res.status(400).json({ error: "Título e Matéria são obrigatórios." });

  db.run(
    "INSERT INTO tasks (user_id, subject_id, title, description, due_date, estimated_hours, priority) VALUES (?, ?, ?, ?, ?, ?, ?)",
    [userId, subject_id, title, description, due_date, estimated_hours || null, priority || 'Medium'],
    function (err) {
      if (err) return res.status(500).json({ error: err.message });
      res.status(201).json({ id: this.lastID, userId, subject_id, title, description, due_date, status: 'pending', estimated_hours, priority: priority || 'Medium' });
    }
  );
};

exports.toggleTaskStatus = (req, res) => {
  const { id } = req.params;
  const userId = req.user.id;
  // Primeiro pega o status atual
  db.get("SELECT status FROM tasks WHERE id = ? AND user_id = ?", [id, userId], (err, row) => {
    if (err) return res.status(500).json({ error: err.message });
    if (!row) return res.status(404).json({ error: "Tarefa não encontrada" });

    const newStatus = row.status === 'completed' ? 'pending' : 'completed';

    db.run("UPDATE tasks SET status = ? WHERE id = ?", [newStatus, id], function (err) {
      if (err) return res.status(500).json({ error: err.message });
      res.json({ success: true, status: newStatus });
    });
  });
}

exports.deleteTask = (req, res) => {
  const { id } = req.params;
  const userId = req.user.id;

  db.run("DELETE FROM tasks WHERE id = ? AND user_id = ?", [id, userId], function (err) {
    if (err) return res.status(500).json({ error: err.message });
    if (this.changes === 0) return res.status(404).json({ error: "Tarefa não encontrada." });
    res.json({ success: true, message: "Tarefa excluída com sucesso!" });
  });
};
