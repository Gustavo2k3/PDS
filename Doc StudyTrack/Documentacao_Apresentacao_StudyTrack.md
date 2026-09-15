# Centro Universitário Alfredo Nasser
### Bacharelado em Engenharia de Software

# StudyTrack
## Sistema de Gestão Pessoal de Estudos
*Documentação de Apresentação*

**Gustavo**
Projeto de Desenvolvimento de Software
2026

---

## 1. Apresentação do Software

O StudyTrack é um sistema web desenvolvido para o gerenciamento inteligente de tempo de estudo e retenção de conhecimento. Ele permite que o estudante acompanhe suas disciplinas, mensure o esforço necessário para entregar tarefas e utilize cronômetros focados para maximizar sua produtividade.

O sistema foi desenvolvido como Projeto de Desenvolvimento de Software no Centro Universitário Alfredo Nasser e funciona diretamente pelo navegador, sem nenhuma necessidade de instalação por parte do usuário.

---

## 2. Problema Identificado

O controle de horas de estudo e prazos acadêmicos costuma ser feito de forma manual, mental ou com ferramentas genéricas como planilhas e agendas de papel. Esse cenário gera uma série de problemas no dia a dia do estudante:

* **Procrastinação invisível**: O aluno estuda menos horas do que acredita estar estudando, pois não há métricas exatas.
* **A curva do esquecimento**: Matérias estudadas passivamente são esquecidas semanas depois por falta de revisões periódicas programadas.
* **Acúmulo de prazos**: Falta visibilidade em tempo real da carga horária necessária para limpar a agenda de entregas da faculdade.

Sem uma solução adequada, o estudante perde o controle sobre o seu processo de aprendizagem, aumentando o estresse próximo a semanas de provas e prejudicando o desempenho geral.

---

## 3. Objetivo do Software

O objetivo do StudyTrack é centralizar toda a vida acadêmica do usuário, garantindo que o aprendizado:

* Seja medido e acompanhado através de metas semanais visíveis e cronômetros exatos.
* Passe por um fluxo estruturado de revisões espaçadas para consolidar a memória de longo prazo.
* Esteja organizado em uma interface agradável, moderna e livre de distrações.

Com isso, o sistema substitui processos manuais (papel, planilhas) por um fluxo automatizado, reduzindo a ansiedade com prazos e dando ao estudante uma visão clara e confiável do seu progresso.

---

## 4. Público-Alvo

O StudyTrack é voltado para pessoas que precisam organizar um grande volume de informações, prazos e sessões de estudo constante. O sistema atende diferentes perfis:

* **Estudantes Universitários**: Alunos de graduação lidando com múltiplas disciplinas, projetos, provas e TCCs.
* **Concurseiros**: Pessoas que estudam a longo prazo para provas e precisam dominar a repetição espaçada.
* **Autodidatas**: Estudantes de tecnologia, idiomas e outras áreas que buscam organizar o próprio tempo.

---

## 5. Escopo do Projeto

Uma aplicação pessoal para gestão de estudos, permitindo o cadastro de matérias, controle de tarefas com estimativa de horas, execução de cronômetro de foco, geração automática de revisões espaçadas e acompanhamento via painel de indicadores (Dashboard) com opção de exportação de relatório.

---

## 6. Fora do Escopo

Esta versão do sistema não inclui:
* Integração com sistemas externos (Sistemas acadêmicos da faculdade, Moodle, etc.).
* Hospedagem de vídeoaulas ou materiais didáticos pesados.
* Rede social ou compartilhamento em tempo real com amigos.
* Notificações automáticas por e-mail ou WhatsApp.

---

## 7. Benefícios do Software

**Organização centralizada**
Todos os dados de matérias, prazos e horas estudadas ficam em um único sistema, acessível de qualquer computador.

**Retenção científica do conhecimento**
O sistema automatiza a repetição espaçada, agendando revisões exatas para combater a curva de esquecimento.

**Previsibilidade de Esforço**
Soma automática de carga horária das tarefas pendentes, ajudando a planejar o tempo.

**Acesso via navegador**
Sem instalação necessária. O sistema funciona em qualquer computador com acesso à internet.

---

## 8. Funcionalidades Principais

* Login e autenticação de usuários
* Cadastro e edição de disciplinas e matérias
* Registro de tarefas com carga horária estimada
* Sessões de foco via Cronômetro digital interativo
* Geração automática de Revisões Espaçadas
* Dashboard analítico de produtividade
* Exportação nativa de comprovante de estudo em PDF

---

## 9. Fluxo de Uso

**Fluxo principal: Sessão de Estudo**
1. O usuário acessa o sistema pelo navegador e realiza o login com e-mail e senha.
2. Na tela de Sessões, seleciona a matéria e inicia o cronômetro.
3. Ao finalizar, clica em concluir e adiciona anotações.
4. O sistema agenda automaticamente as revisões para 1, 7 e 30 dias.
5. O gráfico de produtividade do Dashboard é atualizado na hora.

---

## 10. Telas Principais

**Tela de Login**
Permite que o usuário acesse o sistema de forma segura informando suas credenciais.

**Tela Principal: Dashboard**
Exibe métricas chave, progresso semanal e um gráfico dividindo o tempo por disciplina.

**Grade de Matérias**
Organiza a vida acadêmica com cartões para cada disciplina.

**Agenda de Tarefas**
Lista as entregas e soma as horas estimadas de esforço.

**Sessões e Revisões**
Abriga o cronômetro e a lista de revisões inteligentes pendentes no dia.

---

## 11. Melhorias Futuras

Com base no que foi desenvolvido até agora, as principais melhorias planejadas para versões futuras são:
* **Aplicativo mobile** - para acesso via celular e tablet.
* **Notificações automáticas** - lembretes por e-mail das revisões.
* **Módulo Turmas** - para permitir grupos de estudo e mentorias.

---

## 12. Requisitos Funcionais

### 12.1 Autenticação

RF-AUTH-001 — Login no Sistema
- **ID:** RF-AUTH-001
- **Nome:** Login no Sistema
- **Atores:** Usuário, Sistema
- **Descrição:** O sistema deve exibir uma página de login com campos de usuário e senha. Ao autenticar com sucesso, o servidor deve retornar um token JWT contendo os dados do usuário. O token deve ser armazenado e enviado nas requisições seguintes. Se as credenciais estiverem incorretas, o sistema deve exibir uma mensagem de erro.
- **Rastreabilidade:** RN-SEG-002

### 12.2 Gestão de Matérias

RF-MAT-001 — Gerenciar Cadastro de Disciplinas
- **ID:** RF-MAT-001
- **Nome:** Gerenciar Cadastro de Disciplinas
- **Atores:** Usuário
- **Descrição:** O sistema deve permitir que o usuário crie novas matérias definindo nome e cor de identificação. O sistema deve também permitir a edição e o arquivamento lógico dessas disciplinas, ocultando-as do painel principal sem deletar o histórico de horas associado.
- **Rastreabilidade:** RN-SEG-001, RN-DB-001

### 12.3 Tarefas e Prazos

RF-TSK-001 — Controle de Agenda e Carga Horária
- **ID:** RF-TSK-001
- **Nome:** Controle de Agenda e Carga Horária
- **Atores:** Usuário, Sistema
- **Descrição:** O usuário deve ser capaz de criar tarefas vinculadas às disciplinas, especificando datas e a estimativa de esforço em horas. O sistema deve consolidar e exibir o somatório total de horas pendentes de todas as tarefas ativas.
- **Rastreabilidade:** RN-SEG-001

### 12.4 Execução de Estudos e Dashboard

RF-STU-001 — Registrar Sessão via Cronômetro
- **ID:** RF-STU-001
- **Nome:** Registrar Sessão via Cronômetro
- **Atores:** Usuário, Sistema
- **Descrição:** O sistema deve oferecer um temporizador dinâmico para acompanhamento de sessões em tempo real. Após a conclusão, o sistema deve registrar o tempo no banco de dados e disparar o agendamento de repetição espaçada.
- **Rastreabilidade:** RN-SEG-001, RN-LRN-001

RF-DSH-001 — Gerar Painel Analítico
- **ID:** RF-DSH-001
- **Nome:** Gerar Painel Analítico
- **Atores:** Usuário, Sistema
- **Descrição:** O sistema deve agregar o histórico de sessões do usuário e exibir indicadores visuais: total de horas no dia, progresso percentual da meta semanal e um gráfico contendo a proporção de tempo dedicado a cada disciplina ativa.
- **Rastreabilidade:** RN-SEG-001

---

## 13. Regras de Negócio

### 13.1 Segurança e Autorização

RN-SEG-001 — Isolamento Multi-inquilinato
- **ID:** RN-SEG-001
- **Nome:** Isolamento Multi-inquilinato
- **Descrição:** O sistema DEVE garantir que todas as consultas ao banco de dados relacionadas a matérias, tarefas e sessões sejam filtradas obrigatoriamente pelo ID do usuário extraído do token JWT. Um usuário NÃO DEVE acessar dados de terceiros.
- **Origem/Fonte:** Requisito de Segurança de Dados
- **Gravidade:** Rígida

RN-SEG-002 — Criptografia Irreversível de Senha
- **ID:** RN-SEG-002
- **Nome:** Criptografia Irreversível de Senha
- **Descrição:** O sistema DEVE aplicar hash criptográfico (BCrypt com salt de 10 rounds) em todas as senhas cadastradas ANTES de sua persistência no banco de dados. Senhas NÃO DEVEM ser armazenadas em texto puro.
- **Origem/Fonte:** Boas práticas OWASP
- **Gravidade:** Rígida

### 13.2 Regras Operacionais e de Aprendizagem

RN-LRN-001 — Gatilho de Revisões Espaçadas Automáticas
- **ID:** RN-LRN-001
- **Nome:** Gatilho de Revisões Espaçadas Automáticas
- **Descrição:** SE o usuário registrar a conclusão de uma sessão de estudos, ENTÃO o sistema DEVE agendar automaticamente três novas revisões para a mesma matéria nas seguintes datas futuras: D+1 (1 dia), D+7 (7 dias) e D+30 (30 dias).
- **Origem/Fonte:** Regra de Negócio Pedagógica
- **Gravidade:** Rígida

RN-DB-001 — Integridade de Arquivamento de Matérias
- **ID:** RN-DB-001
- **Nome:** Integridade de Arquivamento de Matérias
- **Descrição:** O usuário NÃO DEVE excluir fisicamente uma matéria que possua histórico de sessões. O sistema DEVE aplicar um arquivamento lógico preservando os registros para cálculos estatísticos.
- **Origem/Fonte:** Integridade Referencial
- **Gravidade:** Rígida

---

## 14. Conclusão

O StudyTrack foi desenvolvido para resolver a desorganização, a procrastinação e o esquecimento em rotinas pesadas de estudo. Ao centralizar as operações em um sistema fluido, ele substitui métodos manuais e entrega inteligência através da repetição espaçada.

Toda a arquitetura de banco de dados e fluxos de tela garante que o foco do aluno permaneça no aprendizado, deixando para o software o trabalho pesado de calcular prazos, gerenciar horas e lembrar o momento exato das revisões.
