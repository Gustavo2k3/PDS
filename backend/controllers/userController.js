// backend/controllers/userController.js
const sqlite3 = require("sqlite3").verbose();
const path = require("path");
const dbPath = path.resolve(__dirname, "../database.sqlite");
const db = new sqlite3.Database(dbPath);
//const db = require("../server");

exports.registerUser = (req, res) => {
  const { name, email, password } = req.body;

  db.run(
    "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
    [name, email, password],
    function (err) {
      if (err) {
        console.error("Erro ao registrar usuário:", err.message);
        return res.status(500).json({ error: err.message });
      }
      res.json({ id: this.lastID, name, email });
    }
  );
};

exports.loginUser = (req, res) => {
  const { email, password } = req.body;

  db.get(
    "SELECT * FROM users WHERE email = ? AND password = ?",
    [email, password],
    (err, row) => {
      if (err) {
        console.error("Erro ao fazer login:", err.message);
        return res.status(500).json({ error: err.message });
      }
      if (!row) return res.status(401).json({ error: "Credenciais inválidas" });
      res.json({ id: row.id, name: row.name, email: row.email });
    }
  );
};
