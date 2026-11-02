# Workflow: Preparação de Release v2.0 do StudyTrack

1. **Checagem de Saúde:**
   - Garantir que o backend roda sem exceções (`npm start` em `backend/`).
   - Garantir que o frontend compila sem erros (`npm run build` em `frontend/`).

2. **Auditoria de Defeitos:**
   - Verificar se todos os 4 defeitos (`DEF-01` a `DEF-04`) foram remediados e testados.

3. **Homologação:**
   - Testar o fluxo completo de cadastro, login, criação de matéria com nome longo, edição/exclusão e registro de sessão Pomodoro.

4. **Sincronização Git:**
   - `git status` para garantir que nenhum arquivo temporário está pendente.
   - `git push origin main`.

