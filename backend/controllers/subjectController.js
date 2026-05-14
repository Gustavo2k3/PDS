const db = require('../db/db');

exports.getSubjects = (req, res) => {
  const userId = req.user.id;
  db.all("SELECT * FROM subjects WHERE user_id = ?", [userId], (err, rows) => {
    if (err) return res.status(500).json({ error: err.message });
    res.json(rows);
  });
};

exports.createSubject = (req, res) => {
  const { name, description, color, tags } = req.body;
  const userId = req.user.id;

  if (!name) return res.status(400).json({ error: "Nome da matéria é obrigatório." });

  db.run(
    "INSERT INTO subjects (user_id, name, description, color, tags, is_archived) VALUES (?, ?, ?, ?, ?, 0)",
    [userId, name, description, color || '#4F46E5', tags || ''],
    function (err) {
      if (err) return res.status(500).json({ error: err.message });
      res.status(201).json({ id: this.lastID, userId, name, description, color, tags, is_archived: 0 });
    }
  );
};

exports.deleteSubject = (req, res) => {
  const { id } = req.params;
  const userId = req.user.id;

  db.run("DELETE FROM subjects WHERE id = ? AND user_id = ?", [id, userId], function (err) {
    if (err) return res.status(500).json({ error: err.message });
    if (this.changes === 0) return res.status(404).json({ error: "Matéria não encontrada." });
    res.json({ success: true, message: "Matéria excluída com sucesso!" });
  });
};

exports.toggleArchiveSubject = (req, res) => {
  const { id } = req.params;
  const userId = req.user.id;

  db.get("SELECT is_archived FROM subjects WHERE id = ? AND user_id = ?", [id, userId], (err, row) => {
    if (err) return res.status(500).json({ error: err.message });
    if (!row) return res.status(404).json({ error: "Matéria não encontrada" });

    const newArchivedState = row.is_archived ? 0 : 1;
    db.run("UPDATE subjects SET is_archived = ? WHERE id = ?", [newArchivedState, id], function (err) {
      if (err) return res.status(500).json({ error: err.message });
      res.json({ success: true, is_archived: newArchivedState });
    });
  });
};
