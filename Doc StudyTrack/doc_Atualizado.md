CENTRO UNIVERSITÁRIO ALFREDO NASSER (UNIFAN)
ENGENHARIA DE SOFTWARE – 8º PERÍODO 

DOCUMENTAÇÃO TÉCNICA 



StudyTrack 
Sistema de Gestão Pessoal de Estudos 

Acadêmico(s): Gustavo de Almeida Sousa 
Orientadora: Professora Dianne Dias Silva 















1. Apresentação do Software 
O StudyTrack é um sistema web desenvolvido para o gerenciamento inteligente de tempo de estudo e retenção de conhecimento. Ele permite que o estudante acompanhe suas disciplinas, mensure o esforço necessário para entregar tarefas e utilize cronômetros focados para maximizar sua produtividade. 
O sistema foi desenvolvido como Projeto de Desenvolvimento de Software no Centro Universitário Alfredo Nasser e funciona diretamente pelo navegador, sem nenhuma necessidade de instalação por parte do usuário. 


2. Problema Identificado 
O controle de horas de estudo e prazos acadêmicos costuma ser feito de forma manual, mental ou com ferramentas genéricas como planilhas e agendas de papel. Esse cenário gera uma série de problemas no dia a dia do estudante: 
•	Procrastinação invisível: O aluno estuda menos horas do que acredita estar estudando, pois não há métricas exatas. 
•	A curva do esquecimento: Matérias estudadas passivamente são esquecidas semanas depois por falta de revisões periódicas programadas. 
•	Acúmulo de prazos: Falta visibilidade em tempo real da carga horária necessária para limpar a agenda de entregas da faculdade. 
Sem uma solução adequada, o estudante perde o controle sobre o seu processo de aprendizagem, aumentando o estresse próximo a semanas de provas e prejudicando o desempenho geral. 


3. Objetivo do Software 
O objetivo do StudyTrack é centralizar toda a vida acadêmica do usuário, garantindo que o aprendizado: 
•	Seja medido e acompanhado através de metas semanais visíveis e cronômetros exatos. 
•	Passe por um fluxo estruturado de revisões espaçadas para consolidar a memória de longo prazo. 
•	Esteja organizado em uma interface agradável, moderna e livre de distrações. 
Com isso, o sistema substitui processos manuais (papel, planilhas) por um fluxo automatizado, reduzindo a ansiedade com prazos e dando ao estudante uma visão clara e confiável do seu progresso. 


4. Público-Alvo 
O StudyTrack é voltado para pessoas que precisam organizar um grande volume de informações, prazos e sessões de estudo constante. O sistema atende diferentes perfis: 
 


5. Escopo do Projeto 
Uma aplicação pessoal para gestão de estudos, permitindo o cadastro de matérias, controle de tarefas com estimativa de horas, execução de cronômetro de foco, geração automática de revisões espaçadas e acompanhamento via painel de indicadores (Dashboard) com opção de exportação de relatório. 


6. Fora do Escopo 
Esta versão do sistema não inclui: 
•	Integração com sistemas externos (Sistemas acadêmicos da faculdade, Moodle, etc.). 
•	Hospedagem de vídeoaulas ou materiais didáticos (PDFs pesados de livros). 
•	Rede social ou compartilhamento em tempo real com amigos (foco é no estudo individual no momento). 
•	Notificações via WhatsApp (apenas notificações visuais dentro da própria plataforma). 


7. Benefícios do Software 
Organização centralizada: 
Todos os dados de matérias, prazos e horas estudadas ficam em um único sistema, acessível de qualquer computador. 
Retenção científica do conhecimento:
O sistema automatiza a repetição espaçada, agendando revisões exatas para combater a curva de esquecimento. 
Previsibilidade de esforço:
Soma automática de carga horária das tarefas pendentes, ajudando a planejar o tempo. 
Acesso via navegador:
Sem instalação necessária. O sistema funciona em qualquer computador com acesso à internet. 


8. Funcionalidades Principais 
•	Login e autenticação criptografada de usuários 
•	Cadastro e edição de disciplinas e matérias com cores personalizadas 
•	Registro de tarefas com datas e carga horária estimada 
•	Sessões de foco via Cronômetro digital interativo em tempo real 
•	Registro manual de sessões de estudo retroativas 
•	Geração automática e gerenciamento de lista de Revisões Espaçadas 
•	Dashboard analítico com gráficos de pizza e progresso contra a meta semanal 
•	Exportação nativa de comprovante de estudo em formato PDF 


9. Arquitetura e Tecnologias Utilizadas
•	Frontend: React.js e Vite (para criar uma Single Page Application rápida e moderna).
•	Backend: Node.js com Express (para construir uma API RESTful leve e escalável).
•	Banco de Dados: PostgreSQL (para garantir integridade referencial)
•	Segurança: JWT (JSON Web Tokens) e BCrypt.


10. Fluxo de Uso 
Fluxo principal: Sessão de Estudo 
1.	O usuário acessa o sistema pelo navegador e realiza o login. 
2.	Na aba de Sessões, o usuário seleciona a matéria, define o foco e inicia o Cronômetro (Play). 
3.	Ao finalizar, ele clica em Concluir e adiciona anotações opcionais da aula. 
4.	O sistema grava as horas no Dashboard e, nos bastidores, agenda magicamente três revisões futuras (Para daqui a 1 dia, 7 dias e 30 dias). 
5.	O usuário visualiza imediatamente seu progresso subir no gráfico da Home. 


11. Telas Principais 
Tela de Login 
Permite que o usuário acesse o sistema de forma isolada. Apenas o próprio usuário vê seus dados graças à segurança do token JWT. 
Dashboard Principal 
Exibe métricas chave: Tempo estudado hoje, % da meta semanal, e um gráfico de pizza gerado pela biblioteca Recharts dividindo o tempo por disciplina. 
Grade de Matérias 
Permite organizar a vida acadêmica criando cartões (cards) para cada disciplina, escolhendo cores e semestres, e podendo arquivá-las quando o semestre acabar. 
Agenda de Tarefas 
Lista as entregas, provas e trabalhos pendentes. O grande diferencial é calcular a soma das horas estimadas, mostrando ao aluno exatamente o peso do que falta entregar. 
Sessões e Revisões 
O coração da produtividade. Abriga o cronômetro, a lista inteligente de revisões a fazer no dia e o histórico de tudo o que foi estudado. 


12. Melhorias Futuras 
Com base no que foi desenvolvido até agora, as principais melhorias planejadas para versões futuras são: 
•	Aplicativo mobile nativo - para facilitar o início do cronômetro direto do celular. 
•	Notificações ativas - envio de e-mails lembrando das revisões pendentes no dia. 
•	Módulo Professor/Turmas - ampliação para o tipo de projeto 'Salas de Aula' (X), 'Mentorias' (Y) e 'Grupos de Estudo Compartilhados' (Z), permitindo que um professor cadastre uma trilha de estudos e acompanhe os gráficos de desempenho dos seus alunos em tempo real. 


13. Requisitos Funcionais 
13.1 Autenticação 
RF-AUTH-001 — Login no Sistema 
•   ID: RF-AUTH-001 
•   Nome: Login no Sistema 
•   Atores: Usuário, Sistema 
•   Descrição: O sistema deve exibir uma página de login com campos de usuário e senha. Ao autenticar com sucesso, o servidor deve retornar um token JWT contendo os dados do usuário. O token deve ser armazenado e enviado nas requisições seguintes. Se as credenciais estiverem incorretas, o sistema deve exibir uma mensagem de erro. 
•   Rastreabilidade: RN-SEG-002 

13.2 Gestão de Matérias 
RF-MAT-001 — Gerenciar Cadastro de Disciplinas 
•   ID: RF-MAT-001 
•   Nome: Gerenciar Cadastro de Disciplinas 
•   Atores: Usuário 
•   Descrição: O sistema deve permitir que o usuário crie novas matérias definindo nome e cor de identificação. O sistema deve também permitir a edição e o arquivamento lógico dessas disciplinas, ocultando-as do painel principal sem deletar o histórico de horas associado. 
•   Rastreabilidade: RN-SEG-001, RN-DB-001 

13.3 Tarefas e Prazos 
RF-TSK-001 — Controle de Agenda e Carga Horária 
•   ID: RF-TSK-001 
•   Nome: Controle de Agenda e Carga Horária 
•   Atores: Usuário, Sistema 
•   Descrição: O usuário deve ser capaz de criar tarefas vinculadas às disciplinas, especificando datas e a estimativa de esforço em horas. O sistema deve consolidar e exibir o somatório total de horas pendentes de todas as tarefas ativas. 
•   Rastreabilidade: RN-SEG-001 

RF-TSK-002 — Conclusão de Tarefas 
•   ID: RF-TSK-002 
•   Nome: Conclusão de Tarefas 
•   Atores: Usuário 
•   Descrição: O sistema deve permitir que o usuário marque uma tarefa como concluída através de uma ação visual (ex: checkbox). Tarefas concluídas devem deixar de contabilizar no somatório de horas pendentes, sendo movidas para um histórico de entregas. 
•   Rastreabilidade: RN-SEG-001 

13.4 Execução de Estudos e Dashboard 
RF-STU-001 — Registrar Sessão via Cronômetro 
•   ID: RF-STU-001 
•   Nome: Registrar Sessão via Cronômetro 
•   Atores: Usuário, Sistema 
•   Descrição: O sistema deve oferecer um temporizador dinâmico para acompanhamento de sessões em tempo real. Após a conclusão, o sistema deve registrar o tempo no banco de dados e disparar o agendamento de repetição espaçada. 
•   Rastreabilidade: RN-SEG-001, RN-LRN-001 

RF-DSH-001 — Gerar Painel Analítico 
•   ID: RF-DSH-001 
•   Nome: Gerar Painel Analítico 
•   Atores: Usuário, Sistema 
•   Descrição: O sistema deve agregar o histórico de sessões do usuário e exibir indicadores visuais: total de horas no dia, progresso percentual da meta semanal e um gráfico contendo a proporção de tempo dedicado a cada disciplina ativa. 
•   Rastreabilidade: RN-SEG-001 

RF-REV-001 — Listagem de Revisões Diárias 
•   ID: RF-REV-001 
•   Nome: Listagem de Revisões Diárias 
•   Atores: Usuário, Sistema 
•   Descrição: O sistema deve exibir diariamente uma lista dinâmica contendo apenas as matérias cujas datas de revisão coincidam com a data atual (D+1, D+7, D+30). Após a revisão, o item deve desaparecer da lista. 
•   Rastreabilidade: RN-LRN-001 

RF-PDF-001 — Exportação de Relatório de Estudos 
•   ID: RF-PDF-001 
•   Nome: Exportação de Relatório de Estudos 
•   Atores: Usuário 
•   Descrição: O sistema deve permitir a geração de um arquivo PDF contendo um extrato resumido das horas estudadas por matéria, servindo como comprovante de horas extracurriculares. 
•   Rastreabilidade: RN-SEG-001 


14. Regras de Negócio 
14.1 Segurança e Autorização 
RN-SEG-001 — Isolamento Multi-inquilinato 
•   ID: RN-SEG-001 
•   Nome: Isolamento Multi-inquilinato 
•   Descrição: O sistema DEVE garantir que todas as consultas ao banco de dados relacionadas a matérias, tarefas e sessões sejam filtradas obrigatoriamente pelo ID do usuário extraído do token JWT. Um usuário NÃO DEVE acessar dados de terceiros. 
•   Origem/Fonte: Requisito de Segurança de Dados 
•   Gravidade: Rígida 

RN-SEG-002 — Criptografia Irreversível de Senha 
•   ID: RN-SEG-002 
•   Nome: Criptografia Irreversível de Senha 
•   Descrição: O sistema DEVE aplicar hash criptográfico (BCrypt com salt de 10 rounds) em todas as senhas cadastradas ANTES de sua persistência no banco de dados. Senhas NÃO DEVEM ser armazenadas em texto puro. 
•   Origem/Fonte: Boas práticas OWASP 
•   Gravidade: Rígida 

RN-USR-001 — Unicidade de E-mail de Cadastro 
•   ID: RN-USR-001 
•   Nome: Unicidade de E-mail de Cadastro 
•   Descrição: O sistema NÃO DEVE permitir a criação de mais de uma conta utilizando o mesmo endereço de e-mail. Caso detectado, deve retornar erro de conflito. 
•   Origem/Fonte: Regra de Integridade de Autenticação 
•   Gravidade: Rígida 

14.2 Regras Operacionais e de Aprendizagem 
RN-LRN-001 — Gatilho de Revisões Espaçadas Automáticas 
•   ID: RN-LRN-001 
•   Nome: Gatilho de Revisões Espaçadas Automáticas 
•   Descrição: SE o usuário registrar a conclusão de uma sessão de estudos, ENTÃO o sistema DEVE agendar automaticamente três novas revisões para a mesma matéria nas seguintes datas futuras: D+1 (1 dia), D+7 (7 dias) e D+30 (30 dias). 
•   Origem/Fonte: Regra de Negócio Pedagógica 
•   Gravidade: Rígida 

RN-DB-001 — Integridade de Arquivamento de Matérias 
•   ID: RN-DB-001 
•   Nome: Integridade de Arquivamento de Matérias 
•   Descrição: O usuário NÃO DEVE excluir fisicamente uma matéria que possua histórico de sessões. O sistema DEVE aplicar um arquivamento lógico preservando os registros para cálculos estatísticos. 
•   Origem/Fonte: Integridade Referencial 
•   Gravidade: Rígida 

RN-TSK-001 — Bloqueio de Prazo de Tarefa Retroativo 
•   ID: RN-TSK-001 
•   Nome: Bloqueio de Prazo de Tarefa Retroativo 
•   Descrição: O sistema NÃO DEVE permitir a criação de uma tarefa cuja data de entrega seja menor do que a data atual do sistema operacional. 
•   Origem/Fonte: Regra de Negócio de Processo 
•   Gravidade: Média 

RN-STU-002 — Tempo Mínimo de Sessão Válida 
•   ID: RN-STU-002 
•   Nome: Tempo Mínimo de Sessão Válida 
•   Descrição: O sistema DEVE descartar automaticamente registros de sessões originadas pelo cronômetro cujo tempo de duração final seja inferior a 1 (um) minuto. 
•   Origem/Fonte: Regra de Qualidade de Dados 
•   Gravidade: Média 


15. Conclusão 
O StudyTrack foi desenvolvido para resolver a desorganização, a procrastinação e o esquecimento em rotinas pesadas de estudo. Ao centralizar as operações em um sistema fluido, ele substitui métodos manuais e entrega inteligência através da repetição espaçada. 
Toda a arquitetura de banco de dados e fluxos de tela garante que o foco do aluno permaneça no aprendizado, deixando para o software o trabalho pesado de calcular prazos, gerenciar horas e lembrar o momento exato das revisões. 
