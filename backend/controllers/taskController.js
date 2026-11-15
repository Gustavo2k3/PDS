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

  if (!title || !String(title).trim() || !subject_id) {
    return res.status(400).json({ error: "Título e Matéria são obrigatórios." });
  }

  const cleanTitle = String(title).trim();
  const cleanDescription = description ? String(description).trim() : "";

  if (cleanTitle.length > 100) {
    return res.status(400).json({ error: "O título da tarefa não pode exceder o limite de 100 caracteres." });
  }

  if (cleanDescription.length > 500) {
    return res.status(400).json({ error: "A descrição da tarefa não pode exceder o limite de 500 caracteres." });
  }

  if (estimated_hours !== undefined && estimated_hours !== null && estimated_hours !== "") {
    const hrs = parseFloat(estimated_hours);
    if (isNaN(hrs) || hrs < 0 || hrs > 168) {
      return res.status(400).json({ error: "As horas estimadas devem estar entre 0 e 168 horas." });
    }
  }

  db.run(
    "INSERT INTO tasks (user_id, subject_id, title, description, due_date, estimated_hours, priority) VALUES (?, ?, ?, ?, ?, ?, ?)",
    [userId, subject_id, cleanTitle, cleanDescription, due_date, estimated_hours || null, priority || 'Medium'],
    function (err) {
      if (err) return res.status(500).json({ error: err.message });
      res.status(201).json({ id: this.lastID, userId, subject_id, title: cleanTitle, description: cleanDescription, due_date, status: 'pending', estimated_hours, priority: priority || 'Medium' });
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
