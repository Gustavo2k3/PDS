const db = require('../db/db');
const bcrypt = require('bcryptjs');
const jwt = require('jsonwebtoken');
const crypto = require('crypto');
const emailService = require('../utils/emailService');

const SECRET_KEY = process.env.JWT_SECRET || "mysecretkey";

// Validador de política de senha forte (DEF-01)
function validatePassword(password) {
  if (!password || typeof password !== 'string' || password.length < 8) {
    return "A senha deve ter no mínimo 8 caracteres.";
  }
  const hasLetter = /[a-zA-Z]/.test(password);
  const hasNumber = /[0-9]/.test(password);
  if (!hasLetter || !hasNumber) {
    return "A senha deve conter pelo menos uma letra e um número.";
  }
  if (/^(123456|12345678|password|qwerty|11111111)$/i.test(password)) {
    return "Senha muito comum ou trivial. Escolha uma senha mais segura.";
  }
  return null;
}

// Validador de formato de e-mail (DEF-02)
function validateEmail(email) {
  if (!email || typeof email !== 'string') return false;
  const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return regex.test(email.trim());
}

exports.registerUser = (req, res) => {
  const { name, email, password } = req.body;

  if (!name || !email || !password) {
    return res.status(400).json({ error: "Preencha todos os campos." });
  }

  const normalizedEmail = email.trim().toLowerCase();

  if (!validateEmail(normalizedEmail)) {
    return res.status(400).json({ error: "Formato de e-mail inválido." });
  }

  const passwordError = validatePassword(password);
  if (passwordError) {
    return res.status(400).json({ error: passwordError });
  }

  const hashedPassword = bcrypt.hashSync(password, 8);
  const verificationToken = crypto.randomBytes(24).toString('hex');

  db.run(
    "INSERT INTO users (name, email, password, is_verified, verification_token) VALUES (?, ?, ?, 0, ?)",
    [name.trim(), normalizedEmail, hashedPassword, verificationToken],
    async function (err) {
      if (err) {
        console.error("Erro ao registrar usuário:", err.message);
        if (err.message.includes("UNIQUE constraint failed") || err.message.includes("duplicate key")) {
          return res.status(400).json({ error: "Email já cadastrado." });
        }
        return res.status(500).json({ error: err.message });
      }

      // Enviar e-mail com link de confirmação (sem gerar token JWT direto)
      try {
        await emailService.sendActivationEmail(normalizedEmail, verificationToken);
      } catch (mailErr) {
        console.error("Aviso: falha no envio de e-mail de ativação:", mailErr.message);
      }

      res.status(201).json({
        success: true,
        message: "Conta criada com sucesso! Enviamos um link de confirmação para seu e-mail. Por favor, ative sua conta para fazer login.",
        email: normalizedEmail
      });
    }
  );
};

exports.verifyEmail = (req, res) => {
  const { token } = req.params;

  if (!token) {
    return res.status(400).json({ error: "Token de verificação obrigatório." });
  }

  db.get(
    "SELECT id, name, email, is_verified FROM users WHERE verification_token = ?",
    [token],
    (err, user) => {
      if (err) return res.status(500).json({ error: err.message });
      if (!user) {
        return res.status(400).json({ error: "Token de verificação inválido ou expirado." });
      }

      db.run(
        "UPDATE users SET is_verified = 1, verification_token = NULL WHERE id = ?",
        [user.id],
        (updateErr) => {
          if (updateErr) return res.status(500).json({ error: "Erro ao ativar conta." });

          res.json({
            success: true,
            message: "Conta ativada com sucesso! Você já pode fazer login no StudyTrack."
          });
        }
      );
    }
  );
};

exports.loginUser = (req, res) => {
  const { email, password } = req.body;

  if (!email || !password) {
    return res.status(400).json({ error: "Preencha e-mail e senha." });
  }

  const normalizedEmail = email.trim().toLowerCase();

  db.get(
    "SELECT * FROM users WHERE email = ?",
    [normalizedEmail],
    (err, user) => {
      if (err) return res.status(500).json({ error: err.message });
      if (!user) return res.status(401).json({ error: "Usuário não encontrado." });

      const passwordIsValid = bcrypt.compareSync(password, user.password);
      if (!passwordIsValid) return res.status(401).json({ error: "Senha incorreta." });

      // Validação de conta ativada (DEF-02)
      if (user.is_verified === 0 || user.is_verified === false) {
        return res.status(403).json({
          error: "Conta não ativada. Verifique o link de confirmação enviado para seu e-mail antes de fazer login."
        });
      }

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

exports.forgotPassword = (req, res) => {
  const { email } = req.body;
  if (!email) return res.status(400).json({ error: "Email obrigatório." });

  db.get("SELECT * FROM users WHERE email = ?", [email.trim().toLowerCase()], (err, user) => {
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
        res.status(500).json({ error: "Erro ao enviar email." });
      }
    });
  });
};

exports.resetPassword = (req, res) => {
  const { token, newPassword } = req.body;
  if (!token || !newPassword) return res.status(400).json({ error: "Dados incompletos." });

  const passwordError = validatePassword(newPassword);
  if (passwordError) {
    return res.status(400).json({ error: passwordError });
  }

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
