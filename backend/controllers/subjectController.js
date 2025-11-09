const db = require('../db/db');

exports.getSubjects = (req, res) => {
  db.all("SELECT * FROM subjects", [], (err, rows) => {
    if (err) return res.status(500).json({ error: err.message });
    res.json(rows);
  });
};

exports.createSubject = (req, res) => {
  const { name, description } = req.body;
  console.log("📥 Recebido POST /subjects:", req.body);

  if (!name) return res.status(400).json({ error: "Nome da matéria é obrigatório." });

  db.run(
    "INSERT INTO subjects (name, description) VALUES (?, ?)",
    [name, description],
    function (err) {
      if (err) {
        console.error("💥 Erro ao inserir no banco:", err.message);
        return res.status(500).json({ error: err.message });
      }
      res.status(201).json({ id: this.lastID, name, description });
    }
  );
};

exports.deleteSubject = (req, res) => {
  const { id } = req.params;

  db.run("DELETE FROM subjects WHERE id = ?", [id], function (err) {
    if (err) return res.status(500).json({ error: err.message });

    if (this.changes === 0)
      return res.status(404).json({ error: "Matéria não encontrada." });

    res.json({ success: true, message: "Matéria excluída com sucesso!" });
  });
};

