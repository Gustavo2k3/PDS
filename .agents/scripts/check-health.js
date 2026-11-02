/**
 * StudyTrack Health Check Script
 * Executa uma verificação rápida no backend e na base de dados SQLite.
 */

const fs = require('fs');
const path = require('path');

const dbPath = path.resolve(__dirname, '../../backend/database_v2.sqlite');
const backendPkg = path.resolve(__dirname, '../../backend/package.json');
const frontendPkg = path.resolve(__dirname, '../../frontend/package.json');

console.log('==============================================');
console.log('🩺 Verificação de Integridade — StudyTrack');
console.log('==============================================');

console.log(`1. Banco de Dados SQLite: ${fs.existsSync(dbPath) ? '✅ Presente (' + (fs.statSync(dbPath).size / 1024).toFixed(1) + ' KB)' : '❌ Ausente'}`);
console.log(`2. Backend Config:        ${fs.existsSync(backendPkg) ? '✅ OK' : '❌ Ausente'}`);
console.log(`3. Frontend Config:       ${fs.existsSync(frontendPkg) ? '✅ OK' : '❌ Ausente'}`);

// Tentar conectar via módulo sqlite3 do backend
try {
  const sqlite3 = require(path.resolve(__dirname, '../../backend/node_modules/sqlite3')).verbose();
  const db = new sqlite3.Database(dbPath, (err) => {
    if (err) {
      console.log('4. Conexão SQLite:        ❌ Erro: ' + err.message);
    } else {
      console.log('4. Conexão SQLite:        ✅ Conectado com sucesso');
      db.all("SELECT name FROM sqlite_master WHERE type='table'", [], (err, tables) => {
        if (!err && tables) {
          console.log('5. Tabelas Ativas:        📋 ' + tables.map(t => t.name).filter(n => !n.startsWith('sqlite_')).join(', '));
        }
        db.close();
        console.log('==============================================');
        console.log('🚀 Ambiente pronto para desenvolvimento e testes!');
        console.log('==============================================');
      });
    }
  });
} catch (e) {
  console.log('4. Driver SQLite:         ⚠️ Rodar "npm install" no backend para habilitar driver');
  console.log('==============================================');
}
