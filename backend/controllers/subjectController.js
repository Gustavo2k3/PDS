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

  if (!name || !name.trim()) {
    return res.status(400).json({ error: "Nome da matéria é obrigatório." });
  }

  // Validação de limite de caracteres (DEF-03 / DF09 / RNF-004)
  if (name.trim().length > 50) {
    return res.status(400).json({ error: "O nome da matéria não pode exceder o limite de 50 caracteres." });
  }
  if (description && String(description).length > 300) {
    return res.status(400).json({ error: "A descrição da matéria não pode exceder o limite de 300 caracteres." });
  }
  if (tags && String(tags).length > 100) {
    return res.status(400).json({ error: "As tags/categorias da matéria não podem exceder o limite de 100 caracteres." });
  }

  const trimmedName = name.trim();
  const cleanDescription = description ? String(description).trim() : '';
  const cleanColor = color || '#4F46E5';
  const cleanTags = tags ? String(tags).trim() : '';

  db.get(
    "SELECT id FROM subjects WHERE user_id = ? AND LOWER(TRIM(name)) = LOWER(?)",
    [userId, trimmedName],
    (dupErr, existing) => {
      if (dupErr) return res.status(500).json({ error: dupErr.message });
      if (existing) {
        return res.status(409).json({ error: "Já existe uma matéria cadastrada com este nome." });
      }

      db.run(
        "INSERT INTO subjects (user_id, name, description, color, tags, is_archived) VALUES (?, ?, ?, ?, ?, 0)",
        [userId, trimmedName, cleanDescription, cleanColor, cleanTags],
        function (err) {
          if (err) return res.status(500).json({ error: err.message });
          res.status(201).json({ id: this.lastID, userId, name: trimmedName, description: cleanDescription, color: cleanColor, tags: cleanTags, is_archived: 0 });
        }
      );
    }
  );
};

exports.updateSubject = (req, res) => {
  const { id } = req.params;
  const userId = req.user.id;
  const { name, description, color, tags } = req.body;

  if (!name || !name.trim()) {
    return res.status(400).json({ error: "Nome da matéria é obrigatório." });
  }

  // Validação de limite de caracteres (DEF-03 / DF09 / RNF-004)
  if (name.trim().length > 50) {
    return res.status(400).json({ error: "O nome da matéria não pode exceder o limite de 50 caracteres." });
  }
  if (description && String(description).length > 300) {
    return res.status(400).json({ error: "A descrição da matéria não pode exceder o limite de 300 caracteres." });
  }
  if (tags && String(tags).length > 100) {
    return res.status(400).json({ error: "As tags/categorias da matéria não podem exceder o limite de 100 caracteres." });
  }

  const trimmedName = name.trim();
  const cleanDescription = description ? String(description).trim() : '';
  const cleanColor = color || '#4F46E5';
  const cleanTags = tags ? String(tags).trim() : '';

  db.get(
    "SELECT id FROM subjects WHERE user_id = ? AND LOWER(TRIM(name)) = LOWER(?) AND id != ?",
    [userId, trimmedName, id],
    (dupErr, existing) => {
      if (dupErr) return res.status(500).json({ error: dupErr.message });
      if (existing) {
        return res.status(409).json({ error: "Já existe outra matéria cadastrada com este nome." });
      }

      db.run(
        "UPDATE subjects SET name = ?, description = ?, color = ?, tags = ? WHERE id = ? AND user_id = ?",
        [trimmedName, cleanDescription, cleanColor, cleanTags, id, userId],
        function (err) {
          if (err) return res.status(500).json({ error: err.message });
          if (this.changes === 0) return res.status(404).json({ error: "Matéria não encontrada." });
          res.json({ success: true, id, name: trimmedName, description: cleanDescription, color: cleanColor, tags: cleanTags });
        }
      );
    }
  );
};

exports.deleteSubject = (req, res) => {
  const { id } = req.params;
  const userId = req.user.id;

  // Conforme a regra RN-003 (Soft Delete Histórico):
  // Matérias com registros em sessões de estudo não devem ser excluídas fisicamente.
  // O sistema aplicará arquivamento/inativação (is_archived = 1) para preservar o histórico.
  db.get("SELECT COUNT(*) as sessionCount FROM study_sessions WHERE subject_id = ? AND user_id = ?", [id, userId], (err, row) => {
    if (err) return res.status(500).json({ error: err.message });

    const sessionCount = row ? Number(row.sessionCount ?? row.sessioncount ?? row.count ?? 0) : 0;

    if (sessionCount > 0) {
      db.run("UPDATE subjects SET is_archived = 1 WHERE id = ? AND user_id = ?", [id, userId], function (updateErr) {
        if (updateErr) return res.status(500).json({ error: updateErr.message });
        return res.json({
          success: true,
          archived: true,
          message: "A matéria possui sessões registradas e foi automaticamente arquivada para preservar o histórico acadêmico (RN-003)."
        });
      });
      return;
    }

    db.run("DELETE FROM subjects WHERE id = ? AND user_id = ?", [id, userId], function (deleteErr) {
      if (deleteErr) return res.status(500).json({ error: deleteErr.message });
      if (this.changes === 0) return res.status(404).json({ error: "Matéria não encontrada." });
      res.json({ success: true, archived: false, message: "Matéria excluída com sucesso!" });
    });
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
