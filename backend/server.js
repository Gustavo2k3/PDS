const express = require('express');
const cors = require('cors');
const app = express();
const PORT = 5000;

// Importar rotas
const userRoutes = require('./routes/userRoutes');
const subjectRoutes = require('./routes/subjectRoutes');
const taskRoutes = require('./routes/taskRoutes');

// Middlewares
app.use(cors());
app.use(express.json());

// Rotas
app.use('/users', userRoutes);
app.use('/subjects', subjectRoutes);
app.use('/tasks', taskRoutes);

// Inicializa servidor
app.listen(PORT, () => console.log(`Servidor rodando na porta ${PORT}`));

// Conexão banco (db/db.js já está importado nas controllers)
