// backend/server.js
const path = require("path");
require("dotenv").config({ path: path.resolve(__dirname, ".env") });
const express = require("express");
const cors = require("cors");
const app = express();

app.use(cors());
app.use(express.json());

const userRoutes = require("./routes/userRoutes");
const subjectRoutes = require("./routes/subjectRoutes");
const taskRoutes = require("./routes/taskRoutes");
const studyRoutes = require("./routes/studyRoutes");

app.use("/users", userRoutes);
app.use("/subjects", subjectRoutes);
app.use("/tasks", taskRoutes);
app.use("/study", studyRoutes);

// Rota raiz
app.get("/", (req, res) => {
  res.send("🎓 StudyTrack API rodando perfeitamente!");
});

// Inicia servidor
const PORT = process.env.PORT || 5000;
if (require.main === module) {
  app.listen(PORT, () => {
    console.log(`🔥 Servidor rodando na porta ${PORT}`);
  });
}

module.exports = app;
