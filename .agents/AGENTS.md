# 🤖 StudyTrack — Diretrizes Operacionais do Agente de IA

> **Fonte Única de Verdade (Single Source of Truth)** para o desenvolvimento, manutenção e evolução do projeto **StudyTrack** (Prática em Desenvolvimento de Software - UNIFAN).
> Todos os agentes de IA atuando neste repositório devem seguir rigorosamente estes padrões e o ciclo de vida do framework **Superpowers**.

---

## 🎯 1. Visão Geral do Projeto

O **StudyTrack** é uma plataforma acadêmica e pessoal para organização de estudos, controle de matérias, tarefas e sessões de estudo baseadas na técnica Pomodoro com metas cronometradas.

### Arquitetura do Sistema
* **Backend (`backend/`):**
  * Node.js com Express.js (porta `5000`).
  * Banco de Dados: SQLite (`backend/database_v2.sqlite`) com fallback/suporte a PostgreSQL (NeonDB).
  * Autenticação: JSON Web Tokens (JWT) e hashing de senhas com bcrypt.
  * Organização MVC: `routes/`, `controllers/`, `middleware/`, `db/`, `utils/`.
* **Frontend (`frontend/`):**
  * React.js com Vite (porta padrão `5173`).
  * Estilização: Tailwind CSS e PostCSS.
  * Ícones: Lucide React.
  * Comunicação com API: Fetch / Axios apontando para `http://localhost:5000`.

---

## ⚡ 2. Metodologia de Trabalho (Superpowers Lifecycle)

O agente deve utilizar as **15 habilidades do plugin Superpowers** instalado no ambiente em todas as fases de modificação de código:

1. **Brainstorming (`/brainstorm`)**: Antes de propor novas funcionalidades ou alterações de design, discuta opções técnicas e impactos.
2. **Planejamento (`/plan`)**: Divida tarefas complexas em passos atômicos e ordenados em planos claros.
3. **Execução com TDD (`test-driven-development`)**:
   * Escreva o teste automatizado ou cenário de validação que falha antes de escrever a solução (RED).
   * Implemente o código mínimo para satisfazer o teste (GREEN).
   * Refatore com segurança (REFACTOR).
4. **Depuração Sistemática (`systematic-debugging`)**: Para resolução de bugs, investigue a causa raiz através do fluxo de 4 fases antes de tentar aplicar correções pontuais.
5. **Verificação com Evidências (`verification-before-completion`)**: Nunca afirme que um defeito foi corrigido sem executar o teste e demonstrar o resultado aprovado no terminal ou na interface.

---

## 🚨 3. Roadmap Prioritário: Correção dos Defeitos da 2ª Bateria de Testes

Os seguintes defeitos formais registrados na **2ª Bateria de Testes de Software (v2.0)** têm prioridade máxima de implementação:

| ID Defeito | Requisito Violado | Problema Identificado | Ação Corretiva Exigida |
| :--- | :--- | :--- | :--- |
| **DEF-01** | RF-001 / RNF-001 | Aceite de senha fraca/trivial ("123456") no cadastro. | Implementar política no backend (`userController.js`) e validação visual no frontend exigindo no mínimo 8 caracteres com combinação alfanumérica. |
| **DEF-02** | RF-001 / RNF-002 | Criação de conta sem confirmação ou validação estrita de e-mail. | Validar formato de e-mail institucional/válido via regex e fluxo de ativação/confirmação. |
| **DEF-03** | RF-003 / RNF-004 | Ausência de limite de caracteres (`maxLength`) no campo de nome da matéria. | Adicionar `maxLength="50"` no formulário React e restrição `VARCHAR(50)` no schema/validação da rota `POST /subjects`. |
| **DEF-04** | RF-003 / RNF-004 | Botões de ação (editar/excluir matéria) inacessíveis por quebra de layout quando o título é longo. | Aplicar classes CSS `truncate`, `break-words` e posicionamento flexível com largura máxima definida no card da matéria. |

---

## 🛡️ 4. Padrões de Código e Versionamento

1. **Commits Semânticos (Conventional Commits):**
   * `feat:` nova funcionalidade.
   * `fix:` correção de bug ou defeito registrado.
   * `test:` adição ou ajuste de testes.
   * `docs:` atualizações na documentação ou relatórios de teste.
   * `refactor:` melhoria de código sem alteração funcional.
2. **Preservação de Integridade:**
   * Nunca apague dados reais do banco `database_v2.sqlite` sem backup prévio.
   * Não altere as rotas já existentes consumidas pelo frontend sem manter retrocompatibilidade.
   * Manter documentações e relatórios das baterias de teste na pasta `Bateria de testes/` e `Bateria de testes 2/` íntegros.

