const db = require('./db/db');
const bcrypt = require('bcryptjs');

const users = [
  { name: 'Carlos Silva', email: 'carlos.silva@universidade.edu.br', password: 'Senha@123' },
  { name: 'Ana Santos', email: 'ana.santos@universidade.edu.br', password: 'Senha@123' },
  { name: 'João Aluno', email: 'joao.aluno@universidade.edu.br', password: 'Senha@123' },
  { name: 'Maria Aluna', email: 'maria.aluna@universidade.edu.br', password: 'Senha@123' },
  { name: 'Pedro Aluno', email: 'pedro.aluno@universidade.edu.br', password: 'Senha@123' }
];

console.log("Iniciando criação de credenciais para a turma...");

// Esperar 1 segundo para garantir que o db.js terminou de inicializar as tabelas
setTimeout(() => {
  let completed = 0;

  users.forEach(u => {
    const hashedPassword = bcrypt.hashSync(u.password, 8);
    db.run("INSERT INTO users (name, email, password) VALUES (?, ?, ?)", [u.name, u.email, hashedPassword], function(err) {
      if (err) {
        if (err.message.includes("UNIQUE")) {
          console.log(`O e-mail ${u.email} já estava cadastrado.`);
        } else {
          console.error(`Erro inserindo ${u.email}:`, err.message);
        }
      } else {
        console.log(`✅ Credencial criada com sucesso: ${u.email}`);
      }
      
      completed++;
      if (completed === users.length) {
        console.log("Finalizado!");
        process.exit(0);
      }
    });
  });
}, 1000);
