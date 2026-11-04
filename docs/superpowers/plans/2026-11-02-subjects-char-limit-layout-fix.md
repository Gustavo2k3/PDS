# Plano de Implementação — Correção de DEF-03 e DEF-04 (Módulo de Matérias)

## Contexto & Objetivos
- **DEF-03 (CT-04):** O sistema não impõe limite de tamanho no nome da matéria, permitindo cadeias com centenas de caracteres contínuos que causam overflow.
  - **Ação:** Restringir `name.length <= 50` no backend (`createSubject` e `updateSubject`) retornando HTTP 400 e adicionar `maxLength={50}` com contador visual no formulário React.
- **DEF-04 (CT-05):** Quando uma matéria possui título longo, os botões de ação (editar e excluir) são empurrados para fora do card, tornando-os inacessíveis.
  - **Ação:** Aplicar `break-words`, `min-w-0 flex-1` no título e fixar o container dos botões com `shrink-0` garantindo acessibilidade e integridade visual tanto no modo claro quanto no modo escuro.

---

## Fases de Execução

### Fase 1: Backend TDD — Suíte de Testes para Matérias
- Criar `backend/tests/subjects.test.js` com cenários:
  1. `POST /subjects`: Rejeita nome com mais de 50 caracteres (HTTP 400).
  2. `PUT /subjects/:id`: Rejeita alteração para nome com mais de 50 caracteres (HTTP 400).
  3. `POST /subjects`: Aceita e persiste matéria com nome válido (ex: 50 caracteres exatos ou menos).
- Executar teste para obter **RED**.

### Fase 2: Backend — Validação no Controlador
- Atualizar `backend/controllers/subjectController.js`:
  - `createSubject`: validar se `name.trim().length > 50` -> 400 `"O nome da matéria não pode exceder 50 caracteres."`.
  - `updateSubject`: validar se `name.trim().length > 50` -> 400 `"O nome da matéria não pode exceder 50 caracteres."`.
- Reexecutar teste para obter **GREEN**.

### Fase 3: Frontend — Input MaxLength e Ajuste de Layout no Card
- Atualizar `frontend/src/pages/Subjects.jsx`:
  - Adicionar `maxLength={50}` no `<input>` de nome.
  - Adicionar contador de caracteres visual (`${name.length}/50`).
  - Corrigir a grade de exibição dos cartões:
    - No container do cabeçalho: `flex justify-between items-start gap-3 mb-4`
    - No título `h3`: `min-w-0 flex-1 break-words text-xl font-bold text-gray-900 dark:text-white`
    - No container de ações: `flex items-center gap-1 shrink-0` (garantindo que nunca seja espremido ou jogado para fora).
    - Ajustar visibilidade dos botões para estarem sempre acessíveis no desktop e mobile.

### Fase 4: Verificação & Entrega
- Rodar `npm test` no backend.
- Rodar `npm run build` no frontend.
- Commit e push na branch `main`.

