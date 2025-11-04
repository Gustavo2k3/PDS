// backend/server.js
const express = require("express");
const cors = require("cors");
const db = require("./db/db"); // importa o banco
const app = express();

app.use(cors());
app.use(express.json());

// Importa rotas
const userRoutes = require("./routes/userRoutes");
const subjectRoutes = require("./routes/subjectRoutes");
const taskRoutes = require("./routes/taskRoutes");

// Usa as rotas
app.use("/users", userRoutes);
app.use("/subjects", subjectRoutes);
app.use("/tasks", taskRoutes);

// Rota raiz para teste
app.get("/", (req, res) => {
  res.send("🎓 StudyTrack API rodando perfeitamente!");
});

// Sobe o servidor
const PORT = 5000;
app.listen(PORT, () => {
  console.log(`🔥 Servidor rodando na porta ${PORT}`);
});
