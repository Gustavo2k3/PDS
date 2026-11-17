# Relatório de Testes de Software — 5ª Bateria (v5.0)
**Sistema Avaliado:** StudyTrack — Sistema de Gestão e Acompanhamento de Estudos  
**Ambiente de Teste:** Produção Web (`https://studytrack-pds.vercel.app`) / Backend API (`https://pds-bx7k.onrender.com`)  
**Data da Execução:** 16 de novembro de 2026  
**Responsável Técnico / Autor:** Gustavo de Almeida Sousa  
**Orientadora:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  

---

## 1. Caracterização do Sistema e Metodologia da 5ª Bateria

O **StudyTrack** é uma plataforma acadêmica completa concebida para gerenciamento de disciplinas, agendamento de tarefas com estimativa de esforço, cronometragem de sessões de estudo baseadas na técnica Pomodoro com revisão espaçada (SRS) e emissão de comprovantes formais de horas de estudo.

### Objetivos da 5ª Bateria de Testes:
1. **Auditoria de Usabilidade e Semântica de Interface:** Investigar se identificadores técnicos de banco de dados ou acúmulos numéricos globais estão sendo expostos indevidamente ao usuário final nos cards de matérias.
2. **Avaliação de Segurança contra Ataques de Força Bruta (Brute-Force):** Verificar a aplicação de políticas de contenção, contagem de tentativas e ativação de bloqueio temporário (*cooldown*) na tela de autenticação após consecutivas falhas de senha.
3. **Validação de Estabilidade dos Retestes da 4ª Bateria:** Homologar o comportamento responsivo sem transbordamento horizontal (*overflow-x*) em telas de computadores portáteis e confirmar a preservação de tarefas ativas durante o registro de sessões parciais de estudo.

---

## 2. Bloco 3: Especificação e Execução dos Testes

| ID Caso | Requisito | Procedimento de Teste | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT01** | RF-003<br>RNF-004 | 1. Acessar `/subjects`.<br>2. Cadastrar matérias ("Engenharia de Software" e "Banco de Dados").<br>3. Observar as etiquetas de rodapé exibidas em cada card. | O card deve conter exclusivamente o nome, descrição, tags e opções de edição/exclusão, sem expor chaves primárias internas ou numerações globais acumuladas. | O card exibe uma badge `ID: 101` e `ID: 102` com a contagem serial acumulada do banco relacional, confundindo o usuário quanto ao número de matérias existentes. | **Reprovado** | **ST5-DEF01** |
| **CT02** | RF-001<br>RNF-001 | 1. Acessar `/login`.<br>2. Preencher e-mail (`yutobravo@gmail.com`).<br>3. Submeter formulário com senha incorreta repetidas vezes.<br>4. Observar bloqueio e contador. | Após 3 falhas consecutivas, o sistema deve ativar bloqueio temporário (cooldown de 30s) desabilitando o envio com contagem regressiva visível. | O sistema manteve a mensagem genérica estática *"E-mail ou senha incorretos."* e o botão "Entrar" continuamente ativo, sem aplicar o bloqueio temporário de alguns segundos. | **Reprovado** | **ST5-DEF02** |
| **CT03** | RF-004<br>RNF-004 | 1. Acessar `/tasks` em tela de notebook.<br>2. Verificar rolagem horizontal.<br>3. Observar card de Esforço Total Pendente ("Configurar Postgresql"). | Layout responsivo sem transbordamento horizontal; somatória correta de horas pendentes em horas decimais. | Interface perfeitamente ajustada à viewport sem overflow horizontal; esforço exibido de forma nítida ("1.0 horas"). | **Aprovado** | *Reteste Aprovado (ST4-DEF02)* |
| **CT04** | RF-004<br>RF-005 | 1. Acessar `/sessions`.<br>2. Selecionar matéria.<br>3. Registrar sessões parciais (30 min e 15 min).<br>4. Verificar histórico recente e revisões. | Sessões salvas no histórico com timestamps; tarefas vinculadas não são concluídas compulsoriamente antes do esforço previsto. | Histórico recente exibe sessões de 30 min e 15 min com marcas de data/horário perfeitamente persistidas e revisões integradas. | **Aprovado** | *Reteste Aprovado (ST4-DEF01)* |
| **CT05** | RF-002<br>RNF-004 | 1. Acessar `/home`.<br>2. Conferir KPIs de tempo total, meta semanal e matérias ativas.<br>3. Verificar gráfico circular de distribuição. | Dashboard consolidado em tempo real, percentual de meta semanal calculado e distribuição visual por cores. | Painel exibe 0h 45min estudados, meta semanal de 4h (19%), 2 matérias ativas e gráfico circular proporcional. | **Aprovado** | *Cenário Íntegro* |
| **CT06** | RF-006<br>RNF-004 | 1. No Painel Geral, clicar em "Gerar Comprovante (PDF)".<br>2. Abrir o arquivo baixado. | Geração de documento PDF formal contendo resumo analítico de horas, matérias e código de autenticidade. | Documento PDF emitido instantaneamente com formatação vetorial limpa, tabela de sessões e chancela institucional. | **Aprovado** | *Cenário Íntegro* |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (ST5-DEF01)
* **Título:** Exposição indevida de identificador técnico interno global do banco de dados (`ID: 101`, `ID: 102`) nos cards de matérias.
* **Passos para Reprodução:**
  1. Acessar a aplicação no módulo de matérias (`https://studytrack-pds.vercel.app/subjects`).
  2. Cadastrar uma matéria sob a conta do usuário (ex: "Engenharia de Software").
  3. Cadastrar uma segunda matéria (ex: "Banco de Dados").
  4. Observar o canto inferior esquerdo de cada card gerado na grade.
* **Resultado Esperado:** O card de matéria deve apresentar informações pertinentes ao estudante (Título, Descrição, Tags de Período/Categoria e status de arquivamento quando aplicável), sem expor a chave primária sequencial acumulada do banco relacional global.
* **Resultado Obtido:** O sistema exibe uma etiqueta técnica destacada `ID: 101` e `ID: 102`, somando todas as inserções prévias de múltiplos usuários ocorridas no banco NeonDB/PostgreSQL, fazendo o estudante crer que possui dezenas de matérias fantasmas ou que o sistema contabilizou incorretamente seu cadastro.
* **Evidência do Defeito:** `evidencias/DEF01_materias_exibindo_id_global_acumulado.png`
* **Severidade:** Baixa
* **Prioridade:** Média
* **Status:** Concluído (Corrigido no frontend com a remoção da badge `ID: {s.id}` e redefinição da sequence técnica no PostgreSQL).

---

### 🔴 Defeito 02 (ST5-DEF02)
* **Título:** Ausência de bloqueio temporário (*cooldown*) e ausência de contagem de tentativas na tela de login após consecutivas falhas de senha.
* **Passos para Reprodução:**
  1. Acessar a tela inicial de login (`https://studytrack-pds.vercel.app/login`).
  2. Informar um e-mail de usuário registrado (ex: `yutobravo@gmail.com`).
  3. Preencher propositalmente uma senha inválida no campo correspondente.
  4. Clicar sucessivas vezes no botão "Entrar" (3 a 5 tentativas erradas).
  5. Observar as notificações de erro e o comportamento do botão "Entrar".
* **Resultado Esperado:** O sistema deve implementar política de contenção de força bruta: alertar o estudante sobre as tentativas restantes e, ao atingir o limite tolerável (3 falhas consecutivas), impor um bloqueio temporário de alguns segundos (cooldown de 30 segundos), desabilitando os campos e o botão "Entrar" com contagem regressiva em tempo real.
* **Resultado Obtido:** O sistema permanece apresentando a mensagem estática "E-mail ou senha incorretos." e mantém o botão "Entrar" continuamente ativo e clicável, sem ativar o bloqueio temporário de alguns segundos e sem indicar ao usuário quantas tentativas restam antes da retenção.
* **Evidência do Defeito:** `evidencias/DEF02_login_sem_bloqueio_temporario_apos_falhas.jpg`
* **Severidade:** Média
* **Prioridade:** Alta
* **Status:** Concluído (Corrigido com implementação de rate limiting de 3 tentativas e HTTP 429 com `retryAfter: 30` no backend, integrado ao frontend com bloqueio visual do botão e contagem regressiva de 30s).

---

## 4. Quadro Resumo da 5ª Bateria

* **Total de Casos de Teste Executados:** 6
* **Casos Aprovados:** 4 (66,7%)
* **Casos Reprovados:** 2 (33,3%)
* **Casos Bloqueados:** 0 (0%)
* **Total de Defeitos Registrados:** 2 (ST5-DEF01 e ST5-DEF02)
* **Índice de Resolução Pós-Bateria:** 100% dos defeitos corrigidos, testados e comitados no repositório oficial.
