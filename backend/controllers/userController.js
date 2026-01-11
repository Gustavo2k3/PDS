const db = require('../db/db');
const bcrypt = require('bcryptjs');
const jwt = require('jsonwebtoken');

const SECRET_KEY = "mysecretkey";

exports.registerUser = (req, res) => {
  const { name, email, password } = req.body;

  if (!name || !email || !password) {
    return res.status(400).json({ error: "Preencha todos os campos." });
  }

  const hashedPassword = bcrypt.hashSync(password, 8);

  db.run(
    "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
    [name, email, hashedPassword],
    function (err) {
      if (err) {
        console.error("Erro ao registrar usuário:", err.message);
        if (err.message.includes("UNIQUE constraint failed")) {
          return res.status(400).json({ error: "Email já cadastrado." });
        }
        return res.status(500).json({ error: err.message });
      }
      // Gerar token logo após registro
      const token = jwt.sign({ id: this.lastID, email }, SECRET_KEY, { expiresIn: '24h' });
      res.status(201).json({ id: this.lastID, name: name, email: email, accessToken: token });
    }
  );
};

exports.loginUser = (req, res) => {
  const { email, password } = req.body;

  db.get(
    "SELECT * FROM users WHERE email = ?",
    [email],
    (err, user) => {
      if (err) return res.status(500).json({ error: err.message });
      if (!user) return res.status(401).json({ error: "Usuário não encontrado." });

      const passwordIsValid = bcrypt.compareSync(password, user.password);
      if (!passwordIsValid) return res.status(401).json({ error: "Senha incorreta." });

      const token = jwt.sign({ id: user.id, email: user.email }, SECRET_KEY, { expiresIn: '24h' });

      res.json({
        id: user.id,
        name: user.name,
        email: user.email,
        accessToken: token
      });
    }
  );
};

const crypto = require('crypto');
const emailService = require('../utils/emailService');

exports.forgotPassword = (req, res) => {
  const { email } = req.body;
  if (!email) return res.status(400).json({ error: "Email obrigatório." });

  db.get("SELECT * FROM users WHERE email = ?", [email], (err, user) => {
    if (err) return res.status(500).json({ error: err.message });
    if (!user) return res.status(404).json({ error: "Email não encontrado." });

    // Gerar token
    const token = crypto.randomBytes(20).toString('hex');
    const now = Date.now();
    const expires = now + 3600000; // 1 hora

    db.run("UPDATE users SET reset_token = ?, reset_expires = ? WHERE id = ?", [token, expires, user.id], async (err) => {
      if (err) return res.status(500).json({ error: "Erro ao salvar token." });

      try {
        await emailService.sendResetEmail(email, token);
        res.json({ success: true, message: "Email de recuperação enviado!" });
      } catch (e) {
        // Se falhar o envio de email, é bom avisar no console mas retornar erro pro front
        res.status(500).json({ error: "Erro ao enviar email." });
      }
    });
  });
};

exports.resetPassword = (req, res) => {
  const { token, newPassword } = req.body;
  if (!token || !newPassword) return res.status(400).json({ error: "Dados incompletos." });

  db.get("SELECT * FROM users WHERE reset_token = ?", [token], (err, user) => {
    if (err) return res.status(500).json({ error: err.message });
    if (!user) return res.status(400).json({ error: "Token inválido." });

    if (Date.now() > user.reset_expires) {
      return res.status(400).json({ error: "Token expirado." });
    }

    const hashedPassword = bcrypt.hashSync(newPassword, 8);

    db.run("UPDATE users SET password = ?, reset_token = NULL, reset_expires = NULL WHERE id = ?", [hashedPassword, user.id], (err) => {
      if (err) return res.status(500).json({ error: "Erro ao atualizar senha." });
      res.json({ success: true, message: "Senha atualizada com sucesso!" });
    });
  });
};
