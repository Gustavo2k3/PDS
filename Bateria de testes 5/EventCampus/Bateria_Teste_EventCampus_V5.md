# Relatório de Testes de Software — 5ª Bateria (v5.0)

**Sistema Avaliado:** EventCampus: Gestão de Eventos Acadêmicos, Presença via QR Code e Certificados  
**Versão Avaliada:** 1.0.2 (Build Expo 3 / APK Oficial Mobile Android)  
**Ambiente de Teste:** Dispositivo Móvel Android Físico / APK `com.eventcampus.app` (v1.0.2)  
**Data da Execução:** 17 de novembro de 2026  
**Autores do Sistema Avaliado:** Nathalia Lima e Equipe EventCampus  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos EventCampus, Documentação APK Versões (v1.0.2), Relatório da 4ª Bateria e Instrução Normativa PDS Bloco 3 e Bloco 4  

---

## 1. Caracterização do Sistema e Metodologia da 5ª Bateria

O **EventCampus** é um ecossistema multiplataforma acadêmico destinado ao gerenciamento de eventos universitários, controle de inscrições de discentes, validação de presença em tempo real por QR Code dinâmico com geolocalização, além do cômputo e emissão de certificados de horas complementares.

### Objetivos da 5ª Bateria de Testes (Foco Mobile Aluno - APK v1.0.2):
1. **Auditoria de Integridade Cadastral em Certificados Externos (`RNF-005` / `RNF-013`):** Avaliar a consistência do formulário de submissão de certificados externos pelo aluno, inspecionando validação de tamanho mínimo e tipo de dados no campo obrigatório de instituição.
2. **Homologação das Regras de Negócio de Horas Complementares (`RF-CERT-001` / `RF-CERT-002`):** Verificar a obrigatoriedade de anexo de documento comprobatório (PDF ou foto) na submissão de certificados externos para a coordenação acadêmica.
3. **Auditoria de Usabilidade, Semântica de Cores e Heurísticas de Nielsen (`RNF-004`):** Analisar a consistência cromática e de design system na tela de detalhes de eventos acadêmicos concluídos, verificando aderência às convenções visuais universais de status.
4. **Verificação de Navegação Global no Aplicativo Android:** Avaliar a estabilidade e fluidez do APK v1.0.2 nas transições de abas e carregamento do histórico de presenças e horas computadas.

---

## 2. Bloco 3: Especificação e Execução dos Testes

Abaixo apresenta-se o quadro consolidado dos **6 casos de teste** executados no APK oficial v1.0.2:

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-CERT-001<br>RNF-005<br>RNF-013 | 1. Acessar aba Certificados > Novo Certificado.<br>2. Preencher curso "Curso teste".<br>3. Preencher Instituição com apenas o dígito "1".<br>4. Informar carga "1h" e submeter. | O formulário deve rejeitar a submissão, exigindo nome de instituição textual válido com tamanho mínimo (mín. 3 caracteres alfabéticos). | O aplicativo aceitou o dígito isolado "1" no campo obrigatório de Instituição e enviou a solicitação com sucesso para análise. | **Reprovado** | **EC5-DEF01** |
| **CT-02** | RF-CERT-002<br>RNF-005 | 1. No modal "Novo certificado", preencher os dados cadastrais.<br>2. Deixar o campo de anexo vazio.<br>3. Tocar em "Enviar para análise". | O anexo do comprovante (PDF ou imagem com chancela) deve ser estritamente obrigatório para cômputo de horas acadêmicas. | O campo está configurado como "(opcional)" e o sistema enviou solicitação sem anexo, gerando registro vazio para a coordenação. | **Reprovado** | **EC5-DEF02** |
| **CT-03** | RNF-004<br>Heurística #2<br>Heurística #4 | 1. Acessar tela Eventos > selecionar evento finalizado.<br>2. Observar paleta de cores e rótulos de status.<br>3. Comparar com feedback inferior de presença. | Utilizar semântica cromática positiva/neutra (verde suave ou roxo institucional) para eventos concluídos com sucesso e rótulo único. | Exibição de tarja e rótulos em vermelho chamativo ("CONCLUÍDO"), transmitindo a ideia equivocada de evento cancelado ou falho. | **Reprovado** | **EC5-DEF03** |
| **CT-04** | RF-EVT-003<br>RNF-004 | 1. Acessar aba "Eventos" no menu inferior.<br>2. Rolar a lista de eventos acadêmicos disponíveis.<br>3. Visualizar cards com datas, horários e locais. | Renderização fluida da listagem de eventos com cards estruturados, tipografia legível e indicadores visuais. | Lista de eventos renderizada perfeitamente com todas as informações essenciais acessíveis. | **Aprovado** | *Cenário Íntegro* |
| **CT-05** | RF-PRES-001<br>RF-PRES-002 | 1. Acessar detalhes de evento com presença validada.<br>2. Observar barra de confirmação e horas computadas. | Exibir confirmação formal de presença do discente com acréscimo de horas complementares (+20h). | Barra inferior exibe "✔ Presença confirmada · +20h" de forma nítida e integrada. | **Aprovado** | *Cenário Íntegro* |
| **CT-06** | RF-NAV-001<br>RNF-004 | 1. Alternar repetidamente entre as abas inferiores (Início, Eventos, Inscrições, Horas, Certificados, Perfil). | Transições suaves e instantâneas entre módulos sem travamentos, vazamento de memória ou quebra de layout. | Navegação inferior perfeitamente responsiva e estável no APK Android v1.0.2. | **Aprovado** | *Cenário Íntegro* |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (EC5-DEF01)
* **Título:** Ausência de validação sintática e de tamanho mínimo no campo obrigatório "Instituição *" no formulário de Novo Certificado Externo (aceita apenas o caractere numérico "1").
* **Caso de Teste Relacionado:** CT-01
* **Requisitos Violados:** RNF-005 (Integridade de Dados Cadastrais), RNF-013 (Validação e Mensagens Claras para Campos Inválidos) e RF-CERT-001 (Cadastro de Certificados Externos).
* **Ambiente de Ocorrência:** Aplicativo Mobile Android (APK v1.0.2), Módulo Certificados Externos (`Modal Novo Certificado`).
* **Passos para Reprodução:**
  1. No aplicativo mobile EventCampus, tocar na aba **Certificados** no menu de navegação inferior.
  2. Tocar no botão **Enviar novo certificado**.
  3. No modal "Novo certificado", preencher o campo **Nome do curso \*** com `Curso teste`.
  4. No campo obrigatório **Instituição \***, digitar unicamente o dígito numérico `1`.
  5. No campo **Carga horária (h) \***, informar `1`.
  6. Tocar no botão **Enviar para análise**.
* **Resultado Esperado:** O formulário deve validar a consistência cadastral: exigir no mínimo 3 caracteres alfabéticos para o nome da instituição emissora (ex.: *UNIFAN*, *Udemy*, *SENAI*, *Alura*) e bloquear submissões contendo apenas dígitos isolados ou caracteres especiais, apresentando mensagem descritiva de erro abaixo do campo.
* **Resultado Obtido:** O aplicativo aceitou o dígito isolado `"1"` como nome válido de instituição de ensino, submetendo o registro sem nenhum bloqueio ou aviso impeditivo.
* **Evidência do Defeito:**
  * `evidencias/DEF01_instituicao_invalida_um_digito.png`
* **Severidade:** **Média** (Falha de validação que permite inserção de lixo cadastral no banco de dados da instituição).
* **Prioridade:** **Alta** (Urgente para resguardar a integridade dos dados acadêmicos).
* **Status:** **Aberto**

---

### 🔴 Defeito 02 (EC5-DEF02)
* **Título:** Violação de regra de negócio acadêmica: Formulário de Certificados Externos permite submissão de horas complementares sem anexo comprobatório (campo definido indevidamente como opcional).
* **Caso de Teste Relacionado:** CT-02
* **Requisitos Violados:** RF-CERT-002 (Regra de Negócio de Validação de Certificados Externos), RNF-005 (Integridade e Auditoria de Registros Acadêmicos) e Diretrizes Institucionais de Horas Complementares.
* **Ambiente de Ocorrência:** Aplicativo Mobile Android (APK v1.0.2), Tela de Certificados Enviados.
* **Passos para Reprodução:**
  1. Acessar a tela de envio de novo certificado no aplicativo mobile.
  2. Preencher os campos de texto do curso e carga horária.
  3. Manter o campo **Arquivo do certificado (PDF ou foto, opcional)** totalmente vazio, sem selecionar nenhum arquivo.
  4. Tocar em **Enviar para análise**.
  5. Acessar a aba **Enviados** na listagem de Certificados Externos.
  6. Observar o card recém-criado na fila de análise da coordenação.
* **Resultado Esperado:** A submissão de certificados externos para cômputo de horas complementares universitárias deve exigir **obrigatoriamente** o anexo do comprovante formal (arquivo em PDF ou imagem com assinatura/chancela da instituição emissora). Sem o documento anexo, a submissão deve ser bloqueada.
* **Resultado Obtido:** O aplicativo define o upload de arquivo como `(opcional)` e permite a submissão sem nenhum anexo. Na aba "Enviados", o registro entra imediatamente no status *"Em análise"* (`Curso teste · 1 · 1h · 17/11/2026`), gerando um pedido fantasma na fila da coordenação que não possui documento para ser auditado ou validado.
* **Evidência do Defeito:**
  * `evidencias/DEF02_certificado_sem_anexo_obrigatorio.png`
* **Severidade:** **Alta** (Compromete o processo de negócio de validação de horas complementares da instituição de ensino).
* **Prioridade:** **Alta** (Correção imediata na camada de validação e interface do formulário).
* **Status:** **Aberto**

---

### 🔴 Defeito 03 (EC5-DEF03)
* **Título:** Quebra de semântica visual e inconsistência de Design System (`RNF-004`): Evento concluído com êxito exibido em tarja e textos vermelhos, induzindo o aluno a crer que foi cancelado.
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RNF-004 (Usabilidade, Consistência Visual e Padrões de Interface), Heurística de Nielsen #2 (Correspondência entre o Sistema e o Mundo Real) e Heurística de Nielsen #4 (Consistência e Padrões).
* **Ambiente de Ocorrência:** Aplicativo Mobile Android (APK v1.0.2), Tela de Detalhes do Evento (`Semana de Engenharia de Software`).
* **Passos para Reprodução:**
  1. No aplicativo mobile, navegar até a aba **Eventos**.
  2. Localizar e abrir os detalhes de um evento cujo ciclo já tenha sido encerrado (ex.: `Semana de Engenharia de Software`, realizado em 10/09/2026).
  3. Observar a paleta de cores aplicada ao cabeçalho superior e aos rótulos de status.
  4. Analisar o contraste cognitivo entre o cabeçalho superior e a barra de confirmação de presença no rodapé.
* **Resultado Esperado:** O status de evento concluído deve adotar convenções universais de semântica cromática: tonalidades neutras (cinza escuro, azul suave ou roxo institucional do app) ou verde suave indicando finalização bem-sucedida. O status deve ser apresentado de forma unificada e limpa.
* **Resultado Obtido:** O aplicativo renderiza uma faixa de destaque superior em **vermelho chamativo** com o texto em caixa alta **`CONCLUÍDO`**, acompanhada de texto em vermelho no campo de vagas (`Evento concluído`) e uma tag redundante em lilás (`Concluído`). No rodapé, a presença do aluno é exibida em verde (`✔ Presença confirmada · +20h`), criando um conflito cognitivo grave onde o topo aparenta um cancelamento ou erro crítico e o rodapé indica sucesso.
* **Evidência do Defeito:**
  * `evidencias/DEF03_evento_concluido_tarja_vermelha_semantica.png`
* **Severidade:** **Média** (Quebra de consistência e padrão visual que prejudica a experiência e interpretação do usuário discente).
* **Prioridade:** **Média** (Ajuste visual de Design System e harmonização de estados).
* **Status:** **Aberto**

---

## 4. Quadro Resumo e Métricas da 5ª Bateria

* **Total de Casos de Teste Executados:** 6 cenários formais mapeados
* **Casos Aprovados:** 3 casos homologados (50,0%)
* **Casos Reprovados:** 3 defeitos formais registrados (50,0%)
* **Casos Bloqueados:** 0 casos bloqueados (0,0%)
* **Severidade dos Defeitos:** 1 Alta (33,3%), 2 Médias (66,7%)
* **Prioridade de Correção:** 2 Altas (66,7%), 1 Média (33,3%)

---

## 5. Recomendações Técnicas de Engenharia de Software

1. **Validação de Formulários Mobile (Zod / Yup / React Hook Form):**
   * No esquema de validação do formulário de certificados, definir o campo `instituicao` com `.min(3, "Nome da instituição deve ter no mínimo 3 caracteres")` e regex `.regex(/^[A-Za-zÀ-ÖØ-öø-ÿ0-9\s\.\-]+$/, "Informe um nome válido")`.
   * Alterar o campo `arquivo` para `.nonempty("O anexo do comprovante é obrigatório para análise")`, bloqueando submissões sem arquivo selecionado.
2. **Harmonização do Design System e Semântica de Cores:**
   * Reservar a cor vermelha (`#EF4444` / `#DC2626`) estritamente para eventos **Cancelados** ou inscrições rejeitadas.
   * Para eventos **Concluídos**, utilizar badge neutra cinza/roxa (ex.: `bg-slate-100 text-slate-700` ou `bg-purple-100 text-purple-700`) e remover a tripla redundância de rótulos na mesma tela.
