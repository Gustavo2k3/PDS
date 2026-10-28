# Bateria de Testes de Software - PDS

**Projeto Avaliado:** EventCampus: Gestão de Eventos Acadêmicos, Presença via QR Code e Certificados  
**Versão Avaliada:** 2.0 (Segunda Versão / Teste de Regressão e Evolução)  
**Ambiente Avaliado:** PainelWeb (`https://eventcampus-web.onrender.com`)  
**Data de Execução:** 28/10/2026  
**Autores do Sistema Avaliado:** Nathalia Lima e equipe EventCampus  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Orientadora Acadêmica:** Professora Dianne Dias Silva  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documento de Acesso e Referência:** [Introdução.md](Introdu%C3%A7%C3%A3o.md)  

---

## 1. APRESENTAÇÃO E OBJETIVO

Este documento formaliza a execução da **2ª Bateria de Testes de Software do sistema EventCampus (PDS de Terceiros)**, realizada especificamente sobre o módulo **PainelWeb** em produção (`https://eventcampus-web.onrender.com`), em estrito cumprimento às instruções normativas do arquivo [Instrução.md](../Instrução.md).

O EventCampus é uma plataforma acadêmica integrada destinada a professores, coordenadores e alunos para gerenciamento de eventos institucionais, validação de presença em tempo real por geolocalização e emissão de relatórios de frequência.

O escopo desta 2ª bateria de testes avaliou:
1. **Módulo de Presença Georreferenciada:** Obtenção de coordenadas GPS do navegador, cálculo de raio de proximidade (Fórmula de Haversine) e geração de QR Code dinâmico em tempo real.
2. **Interoperabilidade e Acesso via Smartphone:** Comportamento e legibilidade do QR Code quando escaneado diretamente por smartphones convencionais vs. aplicativo mobile proprietário.
3. **Ciclo de Vida de Sessões de Presença:** Encerramento voluntário de sessão pelo organizador com persistência de status e feedback visual imediato.
4. **Módulo de Relatórios Acadêmicos:** Consolidação de métricas por curso, lista de frequência individualizada e exportação/impressão de documento oficial.

O relatório organiza-se nos blocos padrão do PDS:
- **Bloco 3: Especificação e Execução de Testes:** Detalhamento formal dos 4 casos de teste executados (3 Aprovados e 1 Reprovado).
- **Bloco 4: Registro e Classificação de Defeitos:** Relatório formal do defeito identificado (DEF-01) com severidade, prioridade e evidências visuais.

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES

### 2.1 Resumo Geral da Execução

| ID do Teste | Requisito / Regra | Título do Cenário | Status Final | Defeito Vinculado |
| :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-001, RNF-002 | Captura de Geolocalização e Geração de QR Code com Presença Ativa e Raio de Proximidade | **Aprovado** | N/A |
| **CT-02** | RNF-001, RNF-003 | Leitura do QR Code por Câmera Convencional sem Link Web / Ausência de Instrução no Painel | **Reprovado** | DEF-01 |
| **CT-03** | RF-002, RNF-003 | Encerramento Manual de Sessão de Presença com Feedback em Tempo Real | **Aprovado** | N/A |
| **CT-04** | RF-003, RF-004 | Geração, Consolidação e Exportação de Relatório de Presença Acadêmica | **Aprovado** | N/A |

---

### 2.2 Detalhamento dos Casos de Teste

#### Caso de Teste 01: Captura de Geolocalização e Geração de QR Code com Presença Ativa e Raio de Proximidade
* **Identificador:** CT-01
* **Requisitos Associados:** RF-001 (Abertura de chamada com QR Code dinâmico) e RNF-002 (Validação de localização com raio de tolerância via Fórmula de Haversine).
* **Objetivo:** Verificar se o PainelWeb solicita autorização de geolocalização do navegador, armazena as coordenadas precisas do evento (-16.71524, -49.25602) e gera um QR Code dinâmico com temporizador regressivo.
* **Pré-condições:** Usuário autenticado como organizador/professor (ex: Prof. Carlos Mendes) e evento previamente criado ("Carreira e Mercado de TI").
* **Dados de Entrada:**
  * Evento: `Carreira e Mercado de TI` (09/11/2026 - 19:00 às 21:00)
  * Raio permitido: `100` metros
  * Aberto por: `30` minutos
  * Opção: `[X] Usar a localização deste computador como local do evento`
* **Passos para Execução:**
  1. Acessar o PainelWeb e navegar até a aba lateral **"QR Code (Presença)"**.
  2. Selecionar o evento "Carreira e Mercado de TI".
  3. Confirmar a caixa de permissão do navegador ("Permitir que eventcampus-web.onrender.com acesse sua localização?").
  4. Marcar o checkbox de localização do computador e definir o raio para 100m e duração para 30 minutos.
  5. Clicar no botão **"Ativar presença"**.
* **Resultado Esperado:** O sistema deve registrar as coordenadas georreferenciadas do local, exibir o badge "Ativo", iniciar o cronômetro regressivo e exibir o QR Code em alta definição com o status "● Presença ativa".
* **Resultado Obtido:** O sistema capturou com perfeição as coordenadas (`Local salvo: -16.71524, -49.25602`), renderizou o QR Code dinâmico, exibiu o badge verde "● Presença ativa" e iniciou a contagem regressiva em `29:48`.
* **Evidências de Execução:** 
  * `evidencias/CT01_permissao_localizacao_configuracao_presenca.png` (Solicitação de permissão de geolocalização pelo navegador).
  * `evidencias/CT01_qrcode_ativo_geolocalizacao_salva.png` (QR Code ativo gerado com coordenadas salvas e timer regressivo).
* **Status:** **Aprovado**

---

#### Caso de Teste 02: Leitura do QR Code por Câmera Convencional sem Link Web / Ausência de Instrução no Painel
* **Identificador:** CT-02
* **Requisitos Associados:** RNF-001 (Usabilidade e clareza de interface) e RNF-003 (Interoperabilidade e validação de presença de alunos).
* **Objetivo:** Verificar se o QR Code projetado em tela oferece link direto/universal de registro de presença ou se orienta o usuário de que o código funciona exclusivamente via leitor biométrico/bipador embutido no APK Mobile EventCampus.
* **Pré-condições:** Sessão de presença ativa com QR Code em exibição no PainelWeb.
* **Dados de Entrada:** Leitura do QR Code exibido em tela através de câmera nativa de smartphone Android/iOS.
* **Passos para Execução:**
  1. No PainelWeb, com a presença ativa e o QR Code gerado, abrir a câmera nativa de um smartphone.
  2. Apontar o aparelho para o QR Code projetado na tela.
  3. Inspecionar o retorno oferecido pelo dispositivo e verificar se a interface web orienta a necessidade do aplicativo móvel.
* **Resultado Esperado:** O QR Code deve direcionar para uma URL amigável de confirmação ou, caso seja um token criptográfico proprietário para leitura via app móvel (bipador), a interface web deve conter orientação explícita alertando os alunos de que a leitura só é válida através do aplicativo móvel EventCampus.
* **Resultado Obtido:** O QR Code não abre link nem permite confirmação direta via câmera convencional ("sem acesso na hora de utilizar o celular"). O código atua estritamente como payload interno para o leitor/bipador do aplicativo mobile, sem que haja nenhuma mensagem ou instrução visual no painel web orientando o aluno a baixar ou abrir o APK do EventCampus para escanear.
* **Evidência de Execução:** `evidencias/CT01_qrcode_ativo_geolocalizacao_salva.png` (Tela de projeção do QR Code com a legenda genérica "Ative a presença para os alunos escanearem pelo app", sem aviso de incompatibilidade com câmeras nativas).
* **Status:** **Reprovado**

---

#### Caso de Teste 03: Encerramento Manual de Sessão de Presença com Feedback em Tempo Real
* **Identificador:** CT-03
* **Requisitos Associados:** RF-002 (Gestão de status e ciclo de vida da chamada) e RNF-003 (Feedback imediato ao operador).
* **Objetivo:** Verificar se o organizador consegue encerrar manualmente a sessão de presença antes do término do tempo limite e se a aplicação notifica visualmente o sucesso da operação.
* **Pré-condições:** Chamada de presença aberta e em andamento.
* **Dados de Entrada:** Clique no botão `Encerrar presença`.
* **Passos para Execução:**
  1. Com o QR Code em contagem regressiva (ex: `26:39`), clicar no botão vermelho **"Encerrar presença"**.
  2. Observar a resposta da interface e o encerramento do temporizador.
* **Resultado Esperado:** A chamada de presença deve ser interrompida imediatamente, travando novas submissões de frequência e emitindo alerta visual de sucesso.
* **Resultado Obtido:** O sistema finalizou a sessão imediatamente e disparou notificação toast no canto inferior direito com mensagem de confirmação: *"✔ Presença encerrada."*.
* **Evidência de Execução:** `evidencias/CT03_presenca_encerrada_com_sucesso.png` (Toast verde confirmando o encerramento da presença com sucesso).
* **Status:** **Aprovado**

---

#### Caso de Teste 04: Geração, Consolidação e Exportação de Relatório de Presença Acadêmica
* **Identificador:** CT-04
* **Requisitos Associados:** RF-003 (Relatório de frequência de evento) e RF-004 (Exportação e consolidação de horas acadêmicas).
* **Objetivo:** Verificar se o PainelWeb consolida e formata corretamente os relatórios acadêmicos de presença com distribuição por curso e listagem nominal de alunos.
* **Pré-condições:** Evento com inscritos (ex: "Workshop de Inteligência Artificial").
* **Dados de Entrada:** Evento: `Workshop de Inteligência Artificial` (03/11/2026).
* **Passos para Execução:**
  1. Acessar a aba lateral **"Relatórios"**.
  2. Selecionar o evento "Workshop de Inteligência Artificial".
  3. Acionar a visualização/impressão do relatório de presença.
* **Resultado Esperado:** O sistema deve gerar um documento estruturado contendo: cabeçalho com identificação da UNIFAN e data/hora de emissão, dados do responsável docente, painel consolidado com número de inscritos, taxa de presença e horas geradas, tabela com detalhamento por curso e lista nominal de presença individualizada.
* **Resultado Obtido:** O relatório foi gerado e exportado com layout profissional de impressão, exibindo: 1 inscrito, 0 presentes, 0h horas geradas, consolidação por curso (Engenharia de Software) e listagem nominal (`Ana Clara Silva - Matrícula 2022/00345 - Ausente`).
* **Evidência de Execução:** `evidencias/CT04_relatorio_presenca_exportado_sucesso.png` (Relatório de presença impresso/exportado em formato de documento oficial).
* **Status:** **Aprovado**

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Conforme as diretrizes normativas do PDS, registra-se a não-conformidade identificada:

### Defeito Detectado: DEF-01

* **Título:** Incompatibilidade do QR Code com câmeras nativas de smartphone e ausência de instrução sobre uso compulsório do APK mobile
* **Caso de Teste Relacionado:** CT-02
* **Passos para Reprodução:**
  1. Acessar o PainelWeb como professor e abrir a chamada de um evento ativando o QR Code na aba "QR Code (Presença)".
  2. Projetar a tela para os alunos ou apontar um smartphone comum (câmera nativa do iOS ou Android) para a imagem do código.
  3. Observar a ausência de redirecionamento ou link web utilizável.
  4. Observar a tela do painel e constatar a ausência de QR Code de download do app ou aviso destacado de que câmeras comuns não são aceitas.
* **Resultado Esperado:** O QR Code deve conter uma URL universal com fallback web para confirmação de presença (com geolocalização via browser do celular), OU a tela deve explicitar de forma clara e destacada: *"Atenção: A leitura deste QR Code funciona exclusivamente pelo aplicativo EventCampus para Android. Não utilize a câmera padrão do celular."* acompanhado de um link ou QR Code para baixar o APK.
* **Resultado Obtido:** O QR Code codifica apenas um identificador bruto/payload consumível pelo componente leitor (bipador) do app móvel. Ao tentar ler com a câmera nativa do smartphone, o aluno não tem acesso e não recebe instrução explicativa na projeção, gerando dúvidas e impedindo a marcação de presença para quem não possui o aplicativo instalado.
* **Evidência do Defeito:** [CT01_qrcode_ativo_geolocalizacao_salva.png](evidencias/CT01_qrcode_ativo_geolocalizacao_salva.png)  
  *Descrição da Evidência:* Tela do painel web exibindo o QR Code com texto simplificado, sem instruções claras sobre a exclusividade do APK ou link de download.
* **Severidade:** **Média** (Afeta a experiência do usuário e impede a confirmação de presença de alunos que utilizam leitores nativos de câmera).
* **Prioridade:** **Alta** (Essencial para orientar os alunos durante a projeção em salas de aula e auditórios).
* **Status:** **Aberto**

---

## 4. CONCLUSÃO DA BATERIA DO EVENTCAMPUS

* **Total de Casos de Teste Executados:** 4
* **Casos Aprovados:** 3 (75,0%) - Sucesso na captura de geolocalização e geração do QR Code com raio em metros (CT-01), encerramento instantâneo de presença com feedback visual (CT-03) e geração/exportação completa de relatório acadêmico de presença (CT-04).
* **Casos Reprovados:** 1 (25,0%) - Incompatibilidade do QR Code com câmeras convencionais e carência de instruções visuais na interface de projeção (DEF-01).
* **Casos Bloqueados:** 0 (0%)
* **Total de Defeitos Registrados:** 1 (DEF-01)
* **Parecer Técnico:** O PainelWeb do EventCampus demonstrou excelente acabamento visual, robustez na integração com a API de geolocalização do navegador (salvando coordenadas reais e raio de tolerância) e alta fidelidade na geração de relatórios de frequência. A inclusão de uma mensagem orientativa no modo de projeção (ou implementação de página web de fallback) tornará o fluxo de chamada intuitivo e acessível para todo o corpo discente.
