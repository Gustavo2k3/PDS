# Plano de Implementação — Correção dos Defeitos da 2ª Bateria de Testes (Outros Testes)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Corrigir os defeitos formais identificados e documentados pelos 5 grupos de usuários durante a 2ª Bateria de Testes de Software do StudyTrack (arquivos na pasta `Bateria de testes 2/StudyTrack/outros testes/`).

**Architecture:** 
- Backend (Node.js/Express): Garantir compatibilidade total Postgres/SQLite na contagem de sessões (normalização de aliases de coluna para soft-delete RN-003); validação defensiva de limites (meta semanal ≤ 168h, duração de sessão ≤ 1440 min); cálculo de `weekly_minutes` no dashboard agregando apenas a semana corrente ISO.
- Frontend (React): Ajustar `Home.jsx` (meta semanal com minutos da semana corrente e PDF autoTable com larguras de coluna e overflow adequados); `Sessions.jsx` (remover matérias arquivadas do select, teto de 1440 min e sincronização resiliente do cronômetro para RN-004); `Tasks.jsx` (prevenção contra duplo clique/duplicação); `Login.jsx` (alternador de visibilidade de senha); `App.jsx` (redirecionamento de `/dashboard` e rota curinga `*` para evitar telas em branco).

**Tech Stack:** Node.js, Express, PostgreSQL (NeonDB), SQLite fallback, React, Vite, Tailwind CSS, Lucide React, jsPDF, jspdf-autotable.

**Spec:** ERS v1.0 e Relatórios de Teste em `Bateria de testes 2/StudyTrack/outros testes/`.

## Global Constraints
- Preservar integridade dos dados existentes sem exclusão destrutiva do banco.
- Manter compatibilidade tanto com PostgreSQL quanto com SQLite.
- Código e respostas em Português (pt-BR).
- Padrão de commits semânticos (Conventional Commits).

## Review Focus
1. Exclusão de matéria com sessões associadas nunca deve disparar `DELETE FROM subjects` (deve aplicar `is_archived = 1` e manter as sessões intactas).
2. O cálculo da meta semanal no dashboard não pode misturar o tempo total de vida da conta; deve filtrar estritamente a semana corrente.
3. Sessões manuais não podem exceder 24h (1440 min) nem ser menores que 1 min.
4. O comprovante em PDF deve ter colunas perfeitamente legíveis mesmo com nomes de matérias extensos.
5. Cadastro de tarefas não pode gerar itens duplicados sob múltiplos cliques.

---

### Task 1: Soft-Delete na Exclusão de Matérias com Sessões (RN-003 / DF03 Lucas et al.)

**Files:**
- Modify: `backend/controllers/subjectController.js`
- Test: `backend/tests/subjects.test.js`

- [ ] Adicionar teste automatizado em `backend/tests/subjects.test.js`:
  - Criar matéria de teste.
  - Criar sessão de estudo vinculada a ela.
  - Disparar `DELETE /subjects/:id`.
  - Verificar que o status retornado é 200, com `archived: true`.
  - Consultar o banco e comprovar que a matéria continua existindo com `is_archived = 1` e a sessão de estudo permanece intacta.
- [ ] Rodar o teste para comprovar o comportamento (ou falha atual com Postgres aliases).
- [ ] Corrigir `backend/controllers/subjectController.js`:
  - Tratar aliases normalizados do PostgreSQL e SQLite: `Number(row?.sessionCount ?? row?.sessioncount ?? row?.count ?? 0) > 0`.
- [ ] Executar o teste automatizado e garantir aprovação.
- [ ] Commit: `fix(subjects): garante soft-delete em materias com sessoes compativel com PostgreSQL (RN-003)`

---

### Task 2: Meta Semanal com Teto (1-168h) e Cálculo do Progresso Semanal Real (DF06 Lucas, DF03 Alexandry, DEF03 Marcos Paulo)

**Files:**
- Modify: `backend/controllers/studyController.js`
- Modify: `frontend/src/pages/Home.jsx`
- Test: `backend/tests/study.test.js`

- [ ] Criar arquivo de teste automatizado `backend/tests/study.test.js`:
  - Testar rejeição de meta negativa (`POST /study/goal` com horas < 0 retorna 400).
  - Testar rejeição de meta > 168h (`POST /study/goal` com horas > 168 retorna 400).
  - Testar aceitação de meta válida (ex: 20h).
  - Testar que `GET /study/dashboard` retorna `weekly_minutes` somando apenas sessões da semana corrente.
  - Testar teto de duração de sessão manual (`POST /study/sessions` com duração > 1440 min retorna 400 e duração < 1 min retorna 400).
- [ ] Rodar o teste e verificar as falhas (RED).
- [ ] Implementar as correções no backend (`backend/controllers/studyController.js`):
  - Em `setGoal`: validar `0 <= targetMinutes <= 10080` (168h * 60 min).
  - Em `getDashboardStats`: calcular início da semana corrente (segunda-feira 00:00:00) e consultar `SELECT COALESCE(SUM(duration_minutes), 0) as weekly_minutes FROM study_sessions WHERE user_id = ? AND date >= ?`.
  - Em `logSession`: validar `1 <= durationNum <= 1440`.
- [ ] Executar os testes em `backend/tests/study.test.js` e verificar aprovação (GREEN).
- [ ] Ajustar `frontend/src/pages/Home.jsx`:
  - Usar `stats.weekly_minutes` para exibir o progresso da Meta Semanal (`weeklyMinutes / goalMinutes`).
  - Pré-preencher a meta atual ao abrir o modal de ajuste.
  - Adicionar restrição `min="1" max="168"` no input do modal de meta.
- [ ] Commit: `fix(dashboard): limita meta semanal em 168h e calcula progresso da semana corrente (DF06, DEF03)`

---

### Task 3: Teto de Duração de Sessão, Filtro de Matérias Ativas e Resiliência do Cronômetro (DF07 Lucas, DEF-02 Paulo & João)

**Files:**
- Modify: `frontend/src/pages/Sessions.jsx`
- Test: `backend/tests/study.test.js`

- [ ] Em `frontend/src/pages/Sessions.jsx`:
  - Filtrar o dropdown de matérias para listar apenas matérias ativas (`!s.is_archived`).
  - Adicionar restrição `min="1" max="1440"` no input de duração manual.
  - Adicionar validação de teto máximo (1440 min) em `handleSaveSession`.
  - Melhorar o cálculo e salvamento da sessão: caso `manualDuration` não tenha sido digitada manualmente, mas o cronômetro tenha decorrido tempo ≥ 60s, obter automaticamente os minutos decorridos em vez de emitir alerta errôneo de RN-004.
- [ ] Verificar build do frontend (`npm --prefix frontend run build`).
- [ ] Commit: `fix(sessions): restringe materias arquivadas no select, adiciona teto de 24h e aprimora salvamento do cronometro (DF07, DEF-02)`

---

### Task 4: Ajuste do Layout e Quebra de Colunas no Comprovante PDF (DF04 Alexandry, DEF-01 Gabriel)

**Files:**
- Modify: `frontend/src/pages/Home.jsx`

- [ ] Ajustar `handleGeneratePDF` em `frontend/src/pages/Home.jsx`:
  - Truncar nomes de matérias extensos com reticências para não estourar a coluna da tabela.
  - Configurar larguras explícitas em `autoTable`:
    - Coluna 0 ("Matéria / Disciplina"): `cellWidth: 'auto'`
    - Coluna 1 ("Minutos Cursados"): `cellWidth: 40, halign: 'center'`
    - Coluna 2 ("Equivalente em Horas"): `cellWidth: 45, halign: 'center'`
  - Definir `styles: { overflow: 'linebreak', fontSize: 10, cellPadding: 3 }` e `headStyles: { fillColor: [79, 70, 229], halign: 'center' }`.
- [ ] Verificar build do frontend.
- [ ] Commit: `fix(pdf): ajusta larguras de coluna e truncamento no comprovante de horas complementares (DF04, DEF-01)`

---

### Task 5: Prevenção de Duplo Clique no Cadastro de Tarefas (DEF-01 Paulo & João)

**Files:**
- Modify: `frontend/src/pages/Tasks.jsx`

- [ ] Em `frontend/src/pages/Tasks.jsx`:
  - Adicionar estado `isSubmitting` (inicia `false`).
  - No `handleSubmit`: verificar `if (isSubmitting) return; setIsSubmitting(true);`.
  - No botão do formulário modal: desabilitar quando `isSubmitting` for verdadeiro (`disabled={isSubmitting}`) e exibir texto de carregamento ("Salvando...").
  - Finalizar com `setIsSubmitting(false)` no bloco `finally`.
- [ ] Verificar build do frontend.
- [ ] Commit: `fix(tasks): impede envio duplicado de tarefas no formulario (DEF-01)`

---

### Task 6: Alternador de Senha no Login e Rota de Fallback para /dashboard (DEF01 Marcos Paulo, DF05 Alexandry)

**Files:**
- Modify: `frontend/src/pages/Login.jsx`
- Modify: `frontend/src/App.jsx`

- [ ] Em `frontend/src/pages/Login.jsx`:
  - Adicionar estado `showPassword` (`false` por padrão).
  - Adicionar botão com ícones `Eye` e `EyeOff` da biblioteca `lucide-react` dentro do campo de senha.
  - Alternar o tipo do input entre `"password"` e `"text"`.
- [ ] Em `frontend/src/App.jsx`:
  - Adicionar rota `<Route path="/dashboard" element={<Navigate to="/home" replace />} />`.
  - Adicionar rota curinga `<Route path="*" element={<Navigate to="/home" replace />} />` para evitar telas em branco em URLs inválidas ou acessadas diretamente.
- [ ] Verificar build do frontend (`npm --prefix frontend run build`).
- [ ] Commit: `fix(auth): adiciona alternador de visibilidade de senha e redirecionamento de rotas (DEF01, DF05)`

---

### Task 7: Verificação Final Integrada

- [ ] Executar toda a suíte de testes backend: `npm --prefix backend test`.
- [ ] Executar o build de produção do frontend: `npm --prefix frontend run build`.
- [ ] Sincronizar e enviar commits para a branch principal (`git push origin main`).
- [ ] Gerar relatório consolidado de fechamento dos testes para o usuário.

