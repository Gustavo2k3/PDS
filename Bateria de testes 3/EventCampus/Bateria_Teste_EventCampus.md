# Bateria de Testes de Software — PDS

**Projeto Avaliado:** EventCampus: Gestão de Eventos Acadêmicos, Presença via QR Code e Certificados  
**Versão Avaliada:** 3.0 (Terceira Bateria / Homologação Web & Mobile e Registro de Defeitos)  
**Ambiente:** Painel Web ([https://eventcampus-web.onrender.com/](https://eventcampus-web.onrender.com/)) e App Android (APK v1.0.1)  
**Data de Execução:** 04 de novembro de 2026  
**Autores do Sistema Avaliado:** Nathalia Lima e equipe EventCampus (Relatório de Retestes: Samuel Moraes, Kauê Felipe e Köhler Nunes)  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Orientadora Acadêmica:** Professora Dianne Dias Silva  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos EventCampus, Relatório de Retestes Android/Web (04/11/2026) e Instrução Normativa PDS Bloco 3 e Bloco 4  

---

## 1. APRESENTAÇÃO E OBJETIVOS

Este documento formaliza a execução e os resultados obtidos na **3ª Bateria de Testes de Software do sistema EventCampus (Versão 3.0)**, em estrita conformidade com os regulamentos pedagógicos estabelecidos para o **Bloco 3 (Especificação e Execução)** e **Bloco 4 (Registro de Defeitos)** da disciplina de Prática em Desenvolvimento de Software (PDS).

O **EventCampus** é um ecossistema multiplataforma acadêmico concebido para gerenciar eventos universitários, inscrições de discentes, validação presencial em tempo real por geolocalização e QR Code dinâmico, além do cômputo e emissão de certificados de horas complementares.

O escopo desta 3ª bateria compreendeu:
1. **Auditoria de Retestes dos Desenvolvedores:** Verificação do bloqueio de vagas fracionárias/zero (D01) e da geração de exportação em CSV/Excel (O05).
2. **Homologação dos Formulários e Sanitização de Entrada:** Teste de robustez de campos textuais (limites de caracteres `maxLength`) no cadastro e edição de eventos.
3. **Integridade da Máquina de Estados e Ciclo de Vida:** Validação da consistência temporal e transições de status (`Rascunho` -> `Ativo` -> `Concluído`).
4. **Usabilidade e Responsividade em Produção:** Avaliação da integridade do layout da tabela de eventos sob dados anômalos e visualização mobile.

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DOS CASOS DE TESTE

A matriz a seguir consolida os **12 casos de teste** planejados e executados nesta 3ª Bateria:

| ID | Cenário de Teste | Requisito | Procedimento de Teste | Resultado Esperado | Resultado Obtido | Status |
| :---: | :--- | :---: | :--- | :--- | :--- | :---: |
| **CT-01** | Projeção do QR Code e Instruções de Leitura Mobile | RF-EVT-004 / RNF-004 | Abrir a chamada de evento com QR Code na tela do Painel Web. | Exibir QR Code com orientações visuais sobre leitura exclusiva pelo app móvel. | Projeção funcional e aviso orientativo exibido na interface web. | **APROVADO** |
| **CT-02** | Rejeição de Vagas Fracionárias (Reteste D01) | RF-EVT-001 | Tentar criar/editar evento informando número fracionário de vagas (ex.: 1.5). | Bloquear o envio e alertar que o número de vagas deve ser um inteiro. | Sistema bloqueia com a mensagem *"O número de vagas deve ser um número inteiro"*. | **APROVADO** |
| **CT-03** | Rejeição de Vagas Zeradas ou Negativas (Reteste D01) | RF-EVT-002 | Tentar salvar evento com quantidade de vagas igual a 0 ou negativa. | Rejeitar valor não positivo e impedir a criação do evento. | Sistema exibe validação *"O número de vagas deve ser maior que zero"*. | **APROVADO** |
| **CT-04** | Validação de Limite de Caracteres no Título do Evento | RF-EVT-001 / RNF-004 | Preencher o campo *"Título do evento"* no modal de cadastro com sequência contínua de caracteres extensos (> 100 chars). | Impor limite máximo de caracteres (`maxLength`) e cortar/impedir excessos no formulário. | Formulário aceita cadeia arbitrária sem restrição e persiste no banco de dados. | **REPROVADO** |
| **CT-05** | Integridade Estrutural da Tabela "Meus Eventos" | RNF-004 / RNF-001 | Acessar a listagem *"Meus Eventos"* após persistência de evento com título longo e contínuo. | Aplicar truncamento de texto (`truncate` / `break-words`) preservando as demais colunas e ações. | O título longo expande a linha horizontalmente e **faz desaparecer 5 colunas inteiras** (*Inscritos*, *Presentes*, *Carga*, *Status* e *Ações*). | **REPROVADO** |
| **CT-06** | Consistência de Status em Evento Futuro | RF-EVT-003 / RNF-005 | Selecionar evento agendado para data futura (09/11/2026) e tentar marcá-lo como "Concluído" em 04/11/2026. | Bloquear transição de conclusão para eventos cuja data/hora de término ainda não ocorreu. | Sistema permite transicionar diretamente para "Concluído", alterando o status indevidamente antes do evento acontecer. | **REPROVADO** |
| **CT-07** | Consistência Temporal de Início e Término | RF-EVT-001 | Tentar cadastrar evento com carga horária superior à duração calculada (início/término). | Validar que a carga horária não exceda o intervalo real do evento. | Sistema exibe alerta em vermelho: *"A carga horária não pode ser maior que a duração do evento"*. | **APROVADO** |
| **CT-08** | Restauração de Vagas no Cancelamento de Inscrição | RF-INS-001 / RF-INS-003 | Aluno cancela inscrição no app e organizador verifica vagas no painel. | Incrementar automaticamente o saldo de vagas remanescentes. | Vaga liberada e restaurada imediatamente no detalhe do evento. | **APROVADO** |
| **CT-09** | Exportação de Lista de Presença em CSV/Excel | RF-ADM-003 | Acionar botão de exportação de inscritos em evento concluído. | Gerar arquivo legível (.csv delimitado por `;`) com lista de presença e dados acadêmicos. | Arquivo CSV exportado com sucesso contendo matrícula, curso, presença e totais. | **APROVADO** |
| **CT-10** | Conciliação e Segregação de Horas Complementares | RF-HOR-001 / RF-HOR-002 | Acessar painel de horas no App Android e conferir somatório por categorias. | Somar horas de eventos oficiais e certificados externos de forma discriminada. | Barra de progresso calculada corretamente (80h/300h - 27%), com histórico transparente. | **APROVADO** |
| **CT-11** | Filtragem Dinâmica de Eventos por Abas de Status | RF-EVT-003 | Clicar nas abas de filtro (*Todos*, *Ativos*, *Rascunhos*, *Concluídos*, *Encerrados*). | Filtrar a grid de eventos instantaneamente de acordo com a aba selecionada. | Filtros aplicados com precisão e contadores numéricos atualizados em tempo real. | **APROVADO** |
| **CT-12** | Encerramento de Sessão (Logout) Seguro | RF-AUTH-004 | Acionar opção de Logout no perfil do organizador e no app móvel. | Solicitar confirmação de saída, destruir tokens de sessão e redirecionar para Login. | Sessão encerrada com sucesso em ambas as plataformas sem retenção de cache. | **APROVADO** |

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Abaixo, formalizam-se os **2 defeitos detectados e comprovados visualmente** na versão 3.0:

```
================================================================================
REGISTRO DE DEFEITO: DEF-01
================================================================================
Título: Ausência de limite de caracteres no Título do Evento causando colapso estrutural da tabela "Meus Eventos"
Casos de Teste Relacionados: CT-04 e CT-05
Requisitos Violados: RF-EVT-001 (Cadastro de Eventos) e RNF-004 (Usabilidade e Integridade de Interface)
Severidade Técnica: Alta
Prioridade de Correção: Alta
Status: Aberto
Módulo: Painel Web / Gestão de Eventos (Modal de Cadastro e Tabela Principal)

Passos para Reprodução:
1. Acessar o Painel Web como Organizador (https://eventcampus-web.onrender.com/).
2. Clicar no botão "+ Novo Evento" para abrir o modal de cadastro.
3. No campo "Título do evento *", colar ou digitar uma sequência longa contínua sem espaços (> 100 caracteres).
4. Preencher os demais campos válidos (Data, Horários coerentes, Vagas, Local) e clicar em "Salvar evento".
5. Observar o salvamento bem-sucedido e retornar para a tela "Meus Eventos".
6. Analisar a linha correspondente ao evento recém-criado na tabela principal.

Resultado Esperado:
O campo de entrada deve restringir o comprimento do título (ex.: maxLength="100"), e o componente de tabela deve aplicar classes de truncamento (ex.: CSS truncate, text-overflow: ellipsis ou max-w-xs) para impedir que textos atípicos quebrem o grid ou empurrem as demais colunas operacionais.

Resultado Obtido:
O formulário aceita um volume indefinido de caracteres e o persiste no backend. Na tabela "Meus Eventos", o título extenso expande a célula horizontalmente, empurrando e ocultando completamente 5 colunas vitais: "INSCRITOS/VAGAS", "PRESENTES", "CARGA", "STATUS" e o menu de "AÇÕES". Como consequência, o organizador fica impossibilitado de acessar os botões de QR Code, Lista de Inscritos e Emissão de Relatório do evento.

Evidências do Defeito:
- Modal de criação aceitando título extenso sem limite: evidencias/DEF01_cadastro_titulo_sem_limite_modal.png
- Tabela com colunas vitais ocultadas/empurradas para fora da tela: evidencias/DEF01_quebra_layout_tabela_colunas_sumiram.png

Ação Corretiva Exigida:
- No frontend (React): Adicionar o atributo maxLength="100" no input de título no modal de criação e edição.
- Na tabela de eventos: Aplicar classes Tailwind de contenção de largura na célula de evento (ex.: max-w-sm truncate break-words), garantindo que as colunas subsequentes mantenham largura fixa e permaneçam sempre visíveis.
- No backend: Adicionar validação de tamanho máximo no schema da entidade Evento (máximo 100 caracteres).
================================================================================
```

```
================================================================================
REGISTRO DE DEFEITO: DEF-02
================================================================================
Título: Transição arbitrária de ciclo de vida permitindo marcar evento com data futura como "Concluído"
Caso de Teste Relacionado: CT-06
Requisitos Violados: RF-EVT-003 (Ciclo de Vida de Eventos) e RNF-005 (Integridade Lógica e Cronológica dos Dados)
Severidade Técnica: Média
Prioridade de Correção: Alta
Status: Aberto
Módulo: Painel Web / Máquina de Estados e Gestão de Status de Eventos

Passos para Reprodução:
1. Acessar o Painel Web como Organizador.
2. Localizar ou cadastrar um evento agendado para uma data futura (exemplo: evento "Carreira e Mercado de TI" agendado para 09/11/2026, das 19:00 às 21:00).
3. Na data atual de execução dos testes (04/11/2026), acessar as opções de gerenciamento de status do evento.
4. Acionar a ação para marcar o evento como "Concluído".
5. Observar a atualização de status e consultar a tabela "Meus Eventos".

Resultado Esperado:
O sistema deve validar a coerência temporal antes de permitir a conclusão do evento:
- Eventos com data futura em relação ao timestamp atual devem permanecer estritamente no estado "Ativo" (ou transicionar para "Cancelado" caso o organizador desista da realização).
- A transição para o estado "Concluído" deve ser permitida exclusivamente após o término oficial da atividade (data e hora final expiradas) ou mediante fluxo controlado de fechamento de chamada.

Resultado Obtido:
O sistema permitiu marcar arbitrariamente o evento como "Concluído" 5 dias antes de sua ocorrência programada. O evento passou a exibir o badge roxo "Concluído" na tabela em 04/11/2026, consolidando artificialmente métricas de presença (exibindo 2 presentes de 2 inscritos) e habilitando fluxos de finalização acadêmica de forma prematura.

Evidência do Defeito:
- Evento agendado para 09/11/2026 marcado prematuramente como Concluído em 04/11/2026: evidencias/DEF02_evento_futuro_marcado_como_concluido.png

Ação Corretiva Exigida:
- No backend: Implementar validação na rota de transição de status (PUT /events/:id/status): rejeitar transição para 'CONCLUDED' se now() < event.end_datetime, retornando código HTTP 400 Bad Request com mensagem explicativa ("Um evento só pode ser concluído após seu término oficial").
- No frontend: Desabilitar ou ocultar a opção "Marcar como Concluído" no menu de ações para eventos com status 'Ativo' cuja data/hora de término seja futura.
================================================================================
```

---

## 4. MÉTRICAS DE QUALIDADE E CONFORMIDADE (ISO/IEC 25010)

| Característica | Avaliação | Parecer Técnico |
| :--- | :---: | :--- |
| **Adequação Funcional** | **Regular / Boa** | Os fluxos centrais (criação de eventos, validação de horários, cálculo de carga horária e exportação CSV) operam conforme o esperado. A transição prematura para "Concluído" (DEF-02) demanda correção imediata na máquina de estados. |
| **Confiabilidade e Integridade** | **Regular** | As validações numéricas de vagas (D01) foram corrigidas. Todavia, a ausência de travas temporais compromete a fidelidade dos registros acadêmicos e do cômputo de horas complementares. |
| **Usabilidade e Interface** | **Regular** | A quebra estrutural da tabela gerada por títulos sem limite (DEF-01) oculta botões operacionais, gerando grave impacto de experiência e acessibilidade operacional. |
| **Eficiência de Desempenho** | **Excelente** | As respostas da API em produção no Render e as transições do aplicativo mobile em Expo demonstram alta fluidez e baixo tempo de carregamento. |

---

## 5. CONCLUSÃO E PARECER TÉCNICO

A **3ª Bateria de Testes de Software do sistema EventCampus (v3.0)** demonstrou expressivo amadurecimento nas regras de validação numérica (vagas e carga horária) e na integração com o ecossistema móvel. 

No entanto, a homologação final aponta duas não-conformidades de alto impacto operacional:
1. **DEF-01:** Falha de sanitização e quebra de layout que impossibilita a gestão de eventos com títulos extensos.
2. **DEF-02:** Falha de lógica temporal que permite a conclusão de eventos que ainda não ocorreram.

A correção das duas vulnerabilidades apontadas garantirá a integridade acadêmica e a prontidão do ecossistema para implantação em ambiente de produção pleno.
