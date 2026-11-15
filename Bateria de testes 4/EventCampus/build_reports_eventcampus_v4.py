# -*- coding: utf-8 -*-
"""
Script de Geração dos Relatórios da 4ª Bateria de Testes do EventCampus (v4.0)
Gera os formatos Markdown (.md), Microsoft Word (.docx) e Adobe PDF (.pdf)
Atende com rigor metodológico às instruções da UNIFAN: Bloco 3 (Execução) e Bloco 4 (Defeitos).
"""

import os
import base64
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
import weasyprint

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EVIDENCIAS_DIR = os.path.join(BASE_DIR, "evidencias")
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_EventCampus.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_EventCampus.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes EventCampus V4.pdf")

# Imagens de evidências
IMG_DEF01 = os.path.join(EVIDENCIAS_DIR, "DEF01_tabela_sem_ordenacao_colunas.png")
IMG_DEF02 = os.path.join(EVIDENCIAS_DIR, "DEF02_eventos_duplicados_mesmo_nome_e_vagas_intmax.png")
IMG_DEF03 = os.path.join(EVIDENCIAS_DIR, "DEF03_login_sem_rate_limiting_captcha_cooldown.png")


def get_base64_image(image_path):
    if os.path.exists(image_path):
        with open(image_path, "rb") as f:
            encoded = base64.b64encode(f.read()).decode("utf-8")
            return f"data:image/png;base64,{encoded}"
    return ""


def set_cell_background(cell, hex_color):
    tcPr = cell._element.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)


def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)


def generate_markdown():
    content = r"""# Relatório de Testes de Software — 4ª Bateria (v4.0)

**Sistema Avaliado:** EventCampus: Gestão de Eventos Acadêmicos, Presença via QR Code e Certificados  
**Versão Avaliada:** 4.0 (Quarta Bateria de Testes / Homologação Web e Registro de Defeitos)  
**Ambiente de Teste:** Painel Web Produção ([https://eventcampus-web.onrender.com/](https://eventcampus-web.onrender.com/)) — Render / PostgreSQL  
**Credenciais de Acesso Utilizadas:** `professor@uni.edu.br` *(Perfil Professor / Coordenação)*  
**Data da Execução:** 12 de novembro de 2026  
**Autores do Sistema Avaliado:** Nathalia Lima e equipe EventCampus  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos EventCampus, Relatório da 3ª Bateria (v3.0 - 04/11/2026) e Instrução Normativa PDS Bloco 3 e Bloco 4  

---

## 1. Caracterização do Sistema e Metodologia

O **EventCampus** é um ecossistema multiplataforma acadêmico destinado ao gerenciamento de eventos universitários, controle de inscrições de discentes, validação de presença em tempo real por QR Code dinâmico e geolocalização, além do cômputo e emissão de certificados de horas complementares.

### Objetivos da 4ª Bateria:
1. **Auditoria de Usabilidade e Gestão de Listagens (`RNF-004`):** Verificar a disponibilidade de ordenação de dados em colunas essenciais na tabela principal de eventos (*Meus Eventos*).
2. **Homologação das Regras de Unicidade e Limites Numéricos (`RF-EVT-001`, `RF-EVT-002`):** Testar o comportamento da aplicação frente à criação de eventos homônimos duplicados e auditar a consistência de limites mínimos de título e limites superiores de capacidade/vagas.
3. **Avaliação da Robustez de Segurança e Autenticação (`RF-AUTH-001`, `RNF-001`):** Inspecionar as defesas da aplicação contra ataques automatizados de força bruta e enumeração de credenciais no formulário de login acadêmico.

---

## 2. Bloco 3: Especificação e Execução dos Testes

Abaixo apresenta-se o quadro consolidado dos **7 casos de teste** executados na versão 4.0 pelo perfil Professor (`professor@uni.edu.br`):

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-EVT-003<br>RNF-004 | Na tabela `Meus Eventos`, tentar ordenar eventos clicando nos cabeçalhos `DATA`, `INSCRITOS/VAGAS`, `PRESENTES` e `CARGA`. | Alternar a ordenação entre ordem crescente e decrescente, exibindo indicador visual. | Os cabeçalhos são rótulos de texto estáticos sem ação de ordenação, impedindo classificar eventos por data ou lotação. | **Reprovado** | **DEF-01** *(Novo)* |
| **CT-02** | RF-EVT-001<br>RF-EVT-002<br>RNF-004 | Cadastrar novo evento informando nome idêntico (`Evento02`) ao já existente; cadastrar evento com título `.` e `2.147.483.647` vagas. | Bloquear homônimos ativos, exigir título descritivo (mín. 3 chars) e limitar vagas à capacidade física da sala. | Sistema permitiu cadastrar 2 eventos ativos chamados `Evento02`, além de aceitar o evento `.` com `2.147.483.647` vagas (`INT32_MAX`). | **Reprovado** | **DEF-02** *(Novo)* |
| **CT-03** | RF-AUTH-001<br>RNF-001 | No formulário de login, submeter repetidamente credenciais com senhas incorretas para o e-mail `professor@uni.edu.br`. | Aplicar bloqueio temporário, atraso progressivo (*cooldown*) ou exigir CAPTCHA após tentativas sucessivas falhas. | O sistema apenas exibe *"E-mail ou senha inválidos"* continuamente, sem nenhum mecanismo de proteção contra força bruta. | **Reprovado** | **DEF-03** *(Novo)* |
| **CT-04** | RF-EVT-003 | Alternar entre as abas de filtro na listagem (`Todos 16`, `Ativos 12`, `Rascunhos 0`, `Concluídos 3`, `Encerrados 1`). | Filtrar a tabela de eventos instantaneamente e manter os totalizadores sincronizados. | Filtros aplicados de forma reativa com contagem exata e segmentação íntegra dos eventos. | **Aprovado** | — |
| **CT-05** | RF-EVT-001<br>RNF-004 | **Reteste Sanidade V3 DEF-01:** Verificar visibilidade das colunas da tabela sob eventos com títulos normais/moderados. | Manter todas as 8 colunas visíveis (`Evento`, `Data`, `Vagas`, `Presentes`, `Carga`, `Status`, `Ações`). | Colunas mantêm-se visíveis e alinhadas para os títulos cadastrados *(ressalva: requer contenção estrita contra strings sem espaço)*. | **Aprovado** | — |
| **CT-06** | RF-EVT-004 | Acionamento das ações operacionais de evento ativo (`QR`, `Inscritos`, `Relatório`, menu `...`). | Exibir modais de chamada, lista de discentes e relatórios acadêmicos. | Botões operacionais acessíveis e responsivos na coluna de Ações. | **Aprovado** | — |
| **CT-07** | RF-AUTH-004 | Sessão de usuário autenticado (`Prof. Carlos ...`), verificação de avatar e encerramento de sessão (`Sair da conta`). | Manter sessão segura, dados de perfil preservados e redirecionamento no logout. | Identificação do professor no menu lateral e fluxo de logout operando normalmente. | **Aprovado** | — |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (DEF-01 — Novo na 4ª Bateria)
* **Título:** Ausência de controle de ordenação nos cabeçalhos da tabela "Meus Eventos", impedindo classificação cronológica e por volume de inscritos.
* **Caso de Teste Relacionado:** CT-01
* **Requisitos Violados:** RF-EVT-003 (Listagem de Eventos), RNF-004 (Usabilidade, Operabilidade e Gestão de Dados) e Boas Práticas de UI/UX em painéis acadêmicos.
* **Ambiente de Ocorrência:** Painel Web (`/meus-eventos` — Tabela Principal).
* **Passos para Reprodução:**
  1. Acessar o sistema com a conta de professor (`professor@uni.edu.br`).
  2. Na tela inicial **Meus Eventos**, visualizar a listagem contendo múltiplos eventos cadastrados (16 eventos).
  3. Clicar repetidas vezes sobre os cabeçalhos de coluna **DATA**, **INSCRITOS/VAGAS**, **PRESENTES** ou **CARGA**.
  4. Observar a ausência de resposta visual ou reordenação das linhas.
* **Resultado Esperado:** Os cabeçalhos de coluna devem ser clicáveis e alternar a ordenação dos registros (ascendente / descendente), apresentando ícones visuais indicadores (setas para cima/baixo) e permitindo ao organizador encontrar rapidamente eventos mais próximos, com maior carga horária ou mais lotados.
* **Resultado Obtido:** Os cabeçalhos são elementos puramente estáticos. A tabela é exibida apenas na ordem padrão de inserção, inviabilizando a ordenação de dados à medida que o volume acadêmico se expande.
* **Impacto no Sistema:** Degradação da produtividade e usabilidade para professores e coordenadores que gerenciam dezenas de eventos simultâneos no semestre.
* **Evidência do Defeito:**
  * `evidencias/DEF01_tabela_sem_ordenacao_colunas.png`
* **Severidade:** **Média** (Defeito de usabilidade e navegabilidade na gestão de tabelas).
* **Prioridade:** **Média** (Melhoria importante de frontend na experiência de gestão).
* **Status:** **Aberto** *(Novo achado na V4.0)*

---

### 🔴 Defeito 02 (DEF-02 — Novo na 4ª Bateria)
* **Título:** Sistema permite cadastrar eventos homônimos duplicados com o mesmo nome (`Evento02`), além de aceitar título de 1 caractere (`.`) e vagas no limite de estouro inteiro (`2.147.483.647`).
* **Caso de Teste Relacionado:** CT-02
* **Requisitos Violados:** RF-EVT-001 (Cadastro de Eventos — Unicidade e Identificação Inequívoca), RF-EVT-002 (Validação de Vagas e Capacidade) e RNF-004 (Prevenção de Erros de Usuário e Integridade Cadastral).
* **Ambiente de Ocorrência:** Painel Web — Modal `+ Novo Evento` e Tabela `Meus Eventos` (aba *Ativos*).
* **Passos para Reprodução:**
  1. No painel autenticado, clicar no botão **+ Novo Evento**.
  2. Preencher os campos obrigatórios informando exatamente o título **`Evento02`**, idêntico a um evento ativo já existente. Salvar o evento.
  3. Em seguida, criar outro evento informando no título apenas um ponto (**`.`**) e no campo de vagas o valor **`2147483647`** (`INT32_MAX`). Salvar o evento.
  4. Consultar a aba **Ativos 12** na listagem principal.
* **Resultado Esperado:** O sistema deve validar a unicidade de títulos ativos por organizador para evitar duplicatas ambíguas; impor tamanho mínimo descritivo para o título (ex.: mín. 3 caracteres alfanuméricos); e estabelecer um teto realista para vagas baseado na capacidade de salas físicas (ex.: máx. 5.000 vagas).
* **Resultado Obtido:** O sistema aceitou persistir dois eventos ativos exatamente com o mesmo título (`Evento02`), além de aprovar o evento intitulado `.` com `2.147.483.647 vagas`, gerando poluição cadastral, confusão de discentes no app móvel e risco de corrupção nos certificados emitidos.
* **Impacto no Sistema:** Ambiguidade operacional severa no catálogo público de eventos, insegurança na escolha de eventos pelos estudantes no aplicativo e ausência de sanitização básica de limites numéricos no banco de dados.
* **Evidência do Defeito:**
  * `evidencias/DEF02_eventos_duplicados_mesmo_nome_e_vagas_intmax.png`
* **Severidade:** **Média** (Compromete a rastreabilidade e a consistência cadastral dos eventos acadêmicos).
* **Prioridade:** **Alta** (Necessária para evitar duplicidades e registros absurdos no banco de dados).
* **Status:** **Aberto** *(Novo achado na V4.0)*

---

### 🔴 Defeito 03 (DEF-03 — Novo na 4ª Bateria)
* **Título:** Ausência de mecanismos de proteção contra ataques de força bruta (*Rate Limiting*, *Cooldown*, *CAPTCHA* ou bloqueio temporário) no formulário de login.
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RF-AUTH-001 (Autenticação de Usuários), RNF-001 (Segurança da Informação e Controle de Acesso) e OWASP Top 10 (*A07:2021 — Identification and Authentication Failures*).
* **Ambiente de Ocorrência:** Painel Web — Tela de Autenticação (`/login` — *"Entrar na conta"*).
* **Passos para Reprodução:**
  1. Acessar a tela de login do EventCampus (`/login`).
  2. Informar o e-mail institucional `professor@uni.edu.br`.
  3. Inserir sucessivas senhas inválidas aleatórias e acionar o botão **Entrar** em sequência ininterrupta (> 10 tentativas).
  4. Observar a resposta contínua do sistema.
* **Resultado Esperado:** O sistema deve aplicar políticas de mitigação de força bruta:
  - Após 5 tentativas inválidas consecutivas, aplicar atraso progressivo (*cooldown*) na resposta da API;
  - Exibir desafio visual de verificação (*CAPTCHA* / Cloudflare Turnstile);
  - Ou bloquear temporariamente o IP/conta por 15 minutos, alertando o usuário.
* **Resultado Obtido:** A aplicação permite submissões infinitas de senha incorreta sem impor nenhum mecanismo de barreira, exibindo estaticamente apenas a mensagem *"E-mail ou senha inválidos"*, permitindo enumeração de credenciais sem atrito.
* **Impacto no Sistema:** Vulnerabilidade de alta gravidade que expõe contas de docentes e coordenadores a ataques automatizados de adivinhação de senhas (*dictionary attack* e *credential stuffing*).
* **Evidência do Defeito:**
  * `evidencias/DEF03_login_sem_rate_limiting_captcha_cooldown.png`
* **Severidade:** **Alta** (Vulnerabilidade de segurança de acordo com as normas OWASP e ISO/IEC 27001).
* **Prioridade:** **Alta** (Proteção fundamental de perímetro de acesso institucional).
* **Status:** **Aberto** *(Novo achado na V4.0)*

---

## 4. Indicadores de Qualidade e Conformidade (ISTQB & ISO/IEC 25010)

### 4.1 Métricas de Execução da 4ª Bateria
* **Total de Casos de Teste Mapeados e Executados:** 7
* **Casos de Teste Aprovados:** 4 (57,1%) — `CT-04`, `CT-05`, `CT-06`, `CT-07`
* **Casos de Teste Reprovados:** 3 (42,9%) — `CT-01`, `CT-02`, `CT-03`
* **Casos de Teste Bloqueados:** 0 (0,0%)
* **Total de Defeitos Registrados:** 3 (`DEF-01` de usabilidade de grid, `DEF-02` de unicidade/validação de limites e `DEF-03` de segurança/força bruta)

### 4.2 Análise Comparativa de Evolução (v3.0 vs v4.0)

| Aspecto Auditado | 3ª Bateria (v3.0) | 4ª Bateria (v4.0) | Parecer Evolutivo |
| :--- | :---: | :---: | :--- |
| **Integridade da Grid com Títulos Moderados** | Reprovado (DEF-01 V3 em título longo) | **Aprovado (CT-05)** | Para títulos habituais, todas as 8 colunas e botões de ação mantêm alinhamento íntegro. |
| **Ordenação de Colunas na Tabela** | Não auditado formalmente | **Reprovado (DEF-01)** | Ausência de ordenação por Data, Vagas ou Carga Horária prejudica a usabilidade da grid. |
| **Unicidade de Títulos e Limites Numéricos** | Validou vagas fracionárias/zero | **Reprovado (DEF-02)** | Sistema aceita eventos homônimos duplicados (`Evento02`), título `.` e `2.147.483.647` vagas. |
| **Proteção de Força Bruta no Login** | Não auditado em estresse | **Reprovado (DEF-03)** | Ausência de Rate Limiting, CAPTCHA ou cooldown expõe a rota de autenticação a ataques. |
| **Filtragem por Status e Navegação** | Aprovado | **Aprovado (CT-04)** | Abas de status (`Todos`, `Ativos`, `Concluídos`, `Encerrados`) filtram a base com precisão. |

### 4.3 Parecer Técnico e Recomendações de Engenharia
O **EventCampus** apresenta ótima estabilidade de navegação e filtros rápidos no painel web do professor. Todavia, a 4ª bateria evidenciou lacunas importantes de usabilidade (`DEF-01`), ausência de travas de integridade cadastral e limites de grandeza (`DEF-02`), somadas a uma vulnerabilidade de segurança relevante no formulário de login (`DEF-03`).

Recomenda-se à equipe de desenvolvimento:
1. **Implementar Ordenação Interativa na Tabela (DEF-01):** Adicionar ordenação por clique nos cabeçalhos (`sortKey` e `sortOrder` em React) para ordenar eventos por data de realização, número de vagas e carga horária.
2. **Sanitizar Formulário de Eventos (DEF-02):**
   - Impor restrição de unicidade: `UNIQUE(organizador_id, LOWER(TRIM(titulo)), status = 'ATIVO')`;
   - Validar comprimento mínimo do título: `minLength={3}`;
   - Impor teto de vagas razoável: `max={10000}` ou compatível com a capacidade física do local selecionado.
3. **Mitigar Ataques de Força Bruta no Login (DEF-03):** Implementar middleware de limitação de taxa (ex.: `express-rate-limit` no Node.js ou Upstash Redis), aplicando atraso progressivo e bloqueio temporário após 5 tentativas incorretas por IP/usuário.
"""
    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"[OK] Markdown gerado em: {MD_PATH}")


def generate_docx():
    doc = docx.Document()

    for section in doc.sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)

    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Arial'
    normal_style.font.size = Pt(10)
    normal_style.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)

    # Título
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_title = p_title.add_run("Relatório de Testes de Software — 4ª Bateria")
    run_title.font.size = Pt(20)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = p_sub.add_run("Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)\nSistema EventCampus — Versão 4.0")
    run_sub.font.size = Pt(12)
    run_sub.font.bold = True
    run_sub.font.color.rgb = RGBColor(0x25, 0x63, 0xEB)

    # Metadados
    meta_table = doc.add_table(rows=7, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Sistema Avaliado:", "EventCampus: Gestão de Eventos Acadêmicos e Certificados"),
        ("Versão / Ambiente:", "4.0 (Painel Web Produção https://eventcampus-web.onrender.com/)"),
        ("Credenciais de Teste:", "Professor / Coordenação — E-mail: professor@uni.edu.br"),
        ("Data da Execução:", "12 de novembro de 2026"),
        ("Autores do Sistema:", "Nathalia Lima e equipe EventCampus"),
        ("Avaliador / Autor do Laudo:", "Gustavo de Almeida Sousa (8º Período — Engenharia de Software)"),
        ("Instituição / Disciplina:", "UNIFAN — Prática em Desenvolvimento de Software (Profª. Dianne Dias Silva)")
    ]
    for i, (k, v) in enumerate(meta_data):
        row = meta_table.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.2)
        c1.width = Inches(4.6)
        c0.paragraphs[0].add_run(k).bold = True
        c1.paragraphs[0].add_run(v)
        set_cell_background(c0, "EFF6FF")
        set_cell_background(c1, "F8FAFC")
        set_cell_margins(c0, 50, 50, 100, 100)
        set_cell_margins(c1, 50, 50, 100, 100)

    doc.add_paragraph()

    # 1. INTRODUÇÃO
    h1 = doc.add_paragraph()
    r = h1.add_run("1. INTRODUÇÃO E ESCOPO DA AVALIAÇÃO")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    doc.add_paragraph(
        "Este laudo formaliza os resultados da 4ª Bateria de Testes do sistema EventCampus (Versão 4.0), executada no painel web de produção com o perfil Professor (professor@uni.edu.br). "
        "A avaliação concentrou-se na usabilidade da tabela de eventos (recursos de ordenação), na auditoria de unicidade e limites de grandeza em cadastros de eventos e na robustez da autenticação frente a tentativas repetidas de acesso indevido."
    )

    # 2. BLOCO 3
    h2 = doc.add_paragraph()
    r = h2.add_run("2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DOS TESTES")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    table_ct = doc.add_table(rows=8, cols=5)
    table_ct.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["ID / Req.", "Cenário de Teste", "Resultado Esperado", "Resultado Obtido", "Status"]
    col_widths = [Inches(1.05), Inches(1.8), Inches(1.75), Inches(1.8), Inches(0.8)]

    for j, h in enumerate(headers):
        cell = table_ct.rows[0].cells[j]
        cell.width = col_widths[j]
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.bold = True
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        set_cell_background(cell, "0F172A")
        set_cell_margins(cell, 60, 60, 80, 80)

    ct_data = [
        ("CT-01\n(RF-EVT-003, RNF-004)", "Tentativa de ordenar eventos na tabela Meus Eventos clicando nos cabeçalhos.", "Alternar ordenação ascendente/descendente com indicador visual.", "Cabeçalhos DATA, VAGAS, PRESENTES e CARGA são estáticos sem ordenação.", "Reprovado"),
        ("CT-02\n(RF-EVT-001, RF-EVT-002)", "Cadastrar evento homônimo (Evento02), evento com título '.' e 2.147.483.647 vagas.", "Bloquear homônimos ativos, exigir título descritivo e limitar vagas à sala.", "Sistema aceitou dois Evento02 simultâneos, título '.' e 2.147.483.647 vagas (INT_MAX).", "Reprovado"),
        ("CT-03\n(RF-AUTH-001, RNF-001)", "Submissão contínua de senhas incorretas no login para professor@uni.edu.br.", "Aplicar cooldown, bloqueio temporário ou exibir CAPTCHA após falhas.", "Sistema apenas exibe alerta estático de erro sem rate limiting nem CAPTCHA.", "Reprovado"),
        ("CT-04\n(RF-EVT-003)", "Alternar abas de status na listagem (Todos, Ativos, Concluídos, Encerrados).", "Filtrar grid instantaneamente e sincronizar totalizadores.", "Filtros e contadores atualizados em tempo real com precisão.", "Aprovado"),
        ("CT-05\n(RF-EVT-001, RNF-004)", "Reteste Sanidade V3 DEF-01: visibilidade das colunas sob títulos moderados.", "Manter todas as 8 colunas e botões operacionais visíveis.", "Grid preservada para títulos habituais na versão de produção.", "Aprovado"),
        ("CT-06\n(RF-EVT-004)", "Acionamento de botões de ação na tabela (QR, Inscritos, Relatório, menu).", "Acessar chamada, lista de discentes e emissão de relatórios.", "Botões operacionais totalmente acessíveis na coluna de Ações.", "Aprovado"),
        ("CT-07\n(RF-AUTH-004)", "Sessão autenticada (Prof. Carlos), exibição de perfil e logout seguro.", "Manter sessão segura e encerrar com destruição de tokens.", "Sessão estável e logout operando normalmente com retorno ao login.", "Aprovado"),
    ]

    for i, row_data in enumerate(ct_data):
        row = table_ct.rows[i + 1]
        for j, val in enumerate(row_data):
            cell = row.cells[j]
            cell.width = col_widths[j]
            p = cell.paragraphs[0]
            r = p.add_run(val)
            if j == 4:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                r.bold = True
                if val == "Aprovado":
                    r.font.color.rgb = RGBColor(0x04, 0x78, 0x57)
                    set_cell_background(cell, "D1FAE5")
                else:
                    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)
                    set_cell_background(cell, "FEE2E2")
            else:
                set_cell_background(cell, "F8FAFC" if i % 2 == 0 else "FFFFFF")
            set_cell_margins(cell, 50, 50, 80, 80)

    doc.add_paragraph()

    # 3. BLOCO 4
    h3 = doc.add_paragraph()
    r = h3.add_run("3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS DETECTADOS")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    defects = [
        (
            "🔴 Registro de Defeito: DEF-01 (Novo na 4ª Bateria)",
            [
                ("Título:", "Ausência de controle de ordenação nos cabeçalhos da tabela 'Meus Eventos', impedindo classificação cronológica e por volume de inscritos."),
                ("Caso / Requisitos:", "CT-01 — RF-EVT-003, RNF-004 e Boas Práticas de UI/UX"),
                ("Passos para Reprodução:", "1. Acessar o painel autenticado com professor@uni.edu.br.\n2. Visualizar a lista com 16 eventos em 'Meus Eventos'.\n3. Clicar nos cabeçalhos DATA, INSCRITOS/VAGAS, PRESENTES e CARGA.\n4. Observar a ausência de alternância de ordenação."),
                ("Resultado Esperado:", "Cabeçalhos clicáveis ordenando as linhas de forma ascendente e descendente com ícones de setas indicadoras."),
                ("Resultado Obtido:", "Cabeçalhos são textos estáticos; não é possível ordenar eventos por data ou número de inscritos."),
                ("Severidade / Prioridade / Status:", "Severidade: Média | Prioridade: Média | Status: Aberto (Novo)")
            ],
            IMG_DEF01,
            Inches(5.8),
            "Figura 1: Evidência do Defeito DEF-01 — Tabela 'Meus Eventos' destacando cabeçalhos de coluna estáticos sem controles de ordenação por data, vagas ou carga horária."
        ),
        (
            "🔴 Registro de Defeito: DEF-02 (Novo na 4ª Bateria)",
            [
                ("Título:", "Sistema permite cadastrar eventos homônimos duplicados com o mesmo nome ('Evento02'), além de aceitar título de 1 caractere ('.') e vagas no limite de estouro inteiro (2.147.483.647)."),
                ("Caso / Requisitos:", "CT-02 — RF-EVT-001, RF-EVT-002 e RNF-004"),
                ("Passos para Reprodução:", "1. Clicar em '+ Novo Evento' e criar um evento com o mesmo título 'Evento02' de um evento já ativo.\n2. Em seguida, criar evento com título '.' e 2.147.483.647 vagas (INT32_MAX).\n3. Consultar a aba 'Ativos 12' na listagem."),
                ("Resultado Esperado:", "Bloquear duplicatas homônimas ativas, exigir título mínimo de 3 caracteres e limitar vagas à capacidade física do ambiente."),
                ("Resultado Obtido:", "Dois eventos ativos com nome 'Evento02' foram criados lado a lado, e o evento '.' foi aceito com mais de 2 bilhões de vagas sem validação."),
                ("Severidade / Prioridade / Status:", "Severidade: Média | Prioridade: Alta | Status: Aberto (Novo)")
            ],
            IMG_DEF02,
            Inches(5.8),
            "Figura 2: Evidência do Defeito DEF-02 — Listagem de eventos exibindo dois eventos homônimos ativos intitulados 'Evento02' e registro com título '.' e vagas de estouro inteiro."
        ),
        (
            "🔴 Registro de Defeito: DEF-03 (Novo na 4ª Bateria)",
            [
                ("Título:", "Ausência de mecanismos de proteção contra ataques de força bruta (Rate Limiting, Cooldown, CAPTCHA ou bloqueio temporário) no formulário de login."),
                ("Caso / Requisitos:", "CT-03 — RF-AUTH-001, RNF-001 e OWASP Top 10 (A07:2021)"),
                ("Passos para Reprodução:", "1. Acessar a tela de login do EventCampus (/login).\n2. Informar professor@uni.edu.br e digitar senhas incorretas consecutivas (> 10 tentativas).\n3. Clicar repetidamente em 'Entrar'."),
                ("Resultado Esperado:", "Exibir CAPTCHA, aplicar cooldown ou suspender temporariamente as requisições após múltiplas falhas de autenticação."),
                ("Resultado Obtido:", "O sistema permite submissões ilimitadas de senhas incorretas sem bloqueio, exibindo apenas o alerta genérico de erro."),
                ("Severidade / Prioridade / Status:", "Severidade: Alta | Prioridade: Alta | Status: Aberto (Novo)")
            ],
            IMG_DEF03,
            Inches(3.4),
            "Figura 3: Evidência do Defeito DEF-03 — Formulário de login 'Entrar na conta' permitindo tentativas ilimitadas sem rate limiting, cooldown ou CAPTCHA."
        )
    ]

    for heading, details, img_path, img_width, caption in defects:
        p_def = doc.add_paragraph()
        r = p_def.add_run(heading)
        r.bold = True
        r.font.size = Pt(11.5)
        r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

        for label, val in details:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.2)
            p.add_run(label + " ").bold = True
            p.add_run(val)

        if os.path.exists(img_path):
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.add_run().add_picture(img_path, width=img_width)
            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r_cap = p_cap.add_run(caption)
            r_cap.font.size = Pt(9)
            r_cap.font.italic = True
            r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)
        doc.add_paragraph()

    # 4. MÉTRICAS E RECOMENDAÇÕES
    h4 = doc.add_paragraph()
    r = h4.add_run("4. INDICADORES DE QUALIDADE E PARECER TÉCNICO")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    doc.add_paragraph(
        "Métricas da 4ª Bateria:\n"
        "• Total de Casos de Teste Executados: 7\n"
        "• Casos Aprovados: 4 (57,1%) — CT-04, CT-05, CT-06 e CT-07\n"
        "• Casos Reprovados: 3 (42,9%) — CT-01 (DEF-01), CT-02 (DEF-02) e CT-03 (DEF-03)\n"
        "• Total de Defeitos Registrados: 3 novos achados formais\n\n"
        "Recomendações de Engenharia de Software:\n"
        "1. Ordenação Interativa na Grid (DEF-01): Adicionar ordenação por clique nos cabeçalhos para classificar eventos por data, vagas e carga horária.\n"
        "2. Validação Cadastral e Limites (DEF-02): Restringir eventos homônimos ativos por organizador, exigir título com tamanho mínimo e aplicar teto de vagas.\n"
        "3. Mitigação contra Força Bruta (DEF-03): Implementar rate limiting no backend e adicionar CAPTCHA ou bloqueio temporário após 5 tentativas incorretas."
    )

    doc.save(DOCX_PATH)
    print(f"[OK] DOCX gerado em: {DOCX_PATH}")


def generate_pdf():
    b64_def01 = get_base64_image(IMG_DEF01)
    b64_def02 = get_base64_image(IMG_DEF02)
    b64_def03 = get_base64_image(IMG_DEF03)

    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Relatório de Testes de Software — 4ª Bateria — EventCampus</title>
    <style>
        @page {{
            size: A4;
            margin: 12mm 13mm 14mm 13mm;
            @bottom-right {{
                content: "Página " counter(page) " de " counter(pages);
                font-size: 8pt;
                font-family: Arial, sans-serif;
                color: #64748B;
            }}
            @bottom-left {{
                content: "EventCampus v4.0 — 4ª Bateria de Testes (UNIFAN / PDS)";
                font-size: 8pt;
                font-family: Arial, sans-serif;
                color: #64748B;
            }}
        }}

        body {{
            font-family: Arial, Helvetica, sans-serif;
            color: #1E293B;
            line-height: 1.34;
            font-size: 8.6pt;
        }}

        .header-container {{
            text-align: center;
            border-bottom: 2.5px solid #2563EB;
            padding-bottom: 7px;
            margin-bottom: 10px;
        }}

        .main-title {{
            font-size: 15.5pt;
            font-weight: bold;
            color: #0F172A;
            margin: 0;
            text-transform: uppercase;
            letter-spacing: 0.4px;
        }}

        .subtitle {{
            font-size: 10pt;
            color: #2563EB;
            margin: 2px 0 0 0;
            font-weight: bold;
        }}

        .meta-table {{
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 9px;
            font-size: 7.8pt;
        }}

        .meta-table td {{
            padding: 3.5px 6px;
            border: 1px solid #E2E8F0;
        }}

        .meta-label {{
            background-color: #EFF6FF;
            font-weight: bold;
            color: #1E40AF;
            width: 22%;
        }}

        .meta-val {{
            background-color: #F8FAFC;
            color: #334155;
            width: 28%;
        }}

        h2 {{
            font-size: 10.5pt;
            color: #0F172A;
            border-bottom: 1.5px solid #CBD5E1;
            padding-bottom: 2.5px;
            margin-top: 10px;
            margin-bottom: 5px;
            text-transform: uppercase;
        }}

        .cases-table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 7.4pt;
            margin-bottom: 8px;
        }}

        .cases-table th {{
            background-color: #0F172A;
            color: #FFFFFF;
            padding: 5px 5px;
            font-weight: bold;
            text-align: left;
            border: 1px solid #0F172A;
        }}

        .cases-table td {{
            padding: 4px 5px;
            border: 1px solid #E5E7EB;
            vertical-align: top;
        }}

        .cases-table tr:nth-child(even) td {{
            background-color: #F8FAFC;
        }}

        .badge-approved {{
            background-color: #D1FAE5;
            color: #065F46;
            font-weight: bold;
            padding: 2px 6px;
            border-radius: 4px;
            display: inline-block;
            text-align: center;
        }}

        .badge-failed {{
            background-color: #FEE2E2;
            color: #991B1B;
            font-weight: bold;
            padding: 2px 6px;
            border-radius: 4px;
            display: inline-block;
            text-align: center;
        }}

        .defect-card {{
            border: 1.5px solid #F87171;
            border-radius: 6px;
            background-color: #FEF2F2;
            padding: 10px;
            margin-bottom: 12px;
            page-break-inside: avoid;
        }}

        .defect-header {{
            font-size: 10pt;
            font-weight: bold;
            color: #991B1B;
            margin-bottom: 6px;
        }}

        .defect-grid {{
            width: 100%;
            border-collapse: collapse;
            font-size: 8pt;
            background-color: #FFFFFF;
            border: 1px solid #FCA5A5;
        }}

        .defect-grid td {{
            padding: 5px 8px;
            border: 1px solid #FEE2E2;
            vertical-align: top;
        }}

        .defect-label {{
            font-weight: bold;
            color: #7F1D1D;
            width: 24%;
            background-color: #FEF2F2;
        }}

        .evidence-box {{
            text-align: center;
            margin: 8px 0 2px 0;
            background-color: #FFFFFF;
            padding: 6px;
            border-radius: 6px;
            border: 1px solid #E5E7EB;
        }}

        .evidence-img {{
            max-width: 98%;
            max-height: 255px;
            border-radius: 4px;
            border: 1px solid #CBD5E1;
        }}

        .evidence-img-modal {{
            max-width: 48%;
            max-height: 270px;
            border-radius: 4px;
            border: 1px solid #CBD5E1;
        }}

        .evidence-caption {{
            font-size: 7.5pt;
            color: #475569;
            font-style: italic;
            margin-top: 4px;
        }}

        .summary-box {{
            background-color: #F8FAFC;
            border: 1px solid #E2E8F0;
            border-left: 4px solid #2563EB;
            padding: 8px 12px;
            margin-top: 8px;
            font-size: 8.3pt;
        }}

        .compare-table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 7.8pt;
            margin-top: 8px;
        }}

        .compare-table th {{
            background-color: #1E293B;
            color: #FFFFFF;
            padding: 5px 7px;
            text-align: left;
        }}

        .compare-table td {{
            padding: 4.5px 7px;
            border: 1px solid #E2E8F0;
        }}

        .compare-table tr:nth-child(even) td {{
            background-color: #F8FAFC;
        }}
    </style>
</head>
<body>

    <div class="header-container">
        <h1 class="main-title">Relatório de Testes de Software — 4ª Bateria</h1>
        <div class="subtitle">Bloco 3 (Especificação e Execução) e Bloco 4 (Registro e Classificação de Defeitos)</div>
    </div>

    <table class="meta-table">
        <tr>
            <td class="meta-label">Sistema Avaliado:</td>
            <td class="meta-val"><strong>EventCampus</strong></td>
            <td class="meta-label">Versão / Ambiente:</td>
            <td class="meta-val">4.0 (Painel Web https://eventcampus-web.onrender.com/)</td>
        </tr>
        <tr>
            <td class="meta-label">Credenciais Testadas:</td>
            <td class="meta-val"><code>professor@uni.edu.br</code> (Professor / Coordenação)</td>
            <td class="meta-label">Data da Execução:</td>
            <td class="meta-val">12 de novembro de 2026</td>
        </tr>
        <tr>
            <td class="meta-label">Autores do Sistema:</td>
            <td class="meta-val">Nathalia Lima e equipe EventCampus</td>
            <td class="meta-label">Avaliador / Curso:</td>
            <td class="meta-val">Gustavo de Almeida Sousa — PDS / UNIFAN (Profª. Dianne Dias Silva)</td>
        </tr>
    </table>

    <h2>1. Caracterização do Sistema e Metodologia</h2>
    <p>
        O <strong>EventCampus</strong> é um ecossistema multiplataforma acadêmico destinado ao gerenciamento de eventos universitários, controle de inscrições de discentes, validação de presença em tempo real por QR Code dinâmico e geolocalização, além do cômputo e emissão de certificados de horas complementares.
    </p>
    <p>
        Na <strong>4ª Bateria de Testes (v4.0)</strong>, os ensaios executados com o perfil de organizador docente (<code>professor@uni.edu.br</code>) auditaram a usabilidade da tabela de eventos, os limites cadastrais de eventos homônimos e de valores de vagas, além da resiliência do formulário de autenticação frente a ataques automatizados de força bruta.
    </p>

    <h2>2. Bloco 3: Especificação e Execução dos Testes</h2>
    <table class="cases-table">
        <thead>
            <tr>
                <th style="width: 14%;">ID / Req.</th>
                <th style="width: 24%;">Cenário de Teste / Procedimento</th>
                <th style="width: 26%;">Resultado Esperado</th>
                <th style="width: 26%;">Resultado Obtido</th>
                <th style="width: 10%; text-align: center;">Status</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>CT-01</strong><br><span style="color:#64748B;">RF-EVT-003, RNF-004</span></td>
                <td>Clicar nos cabeçalhos <code>DATA</code>, <code>INSCRITOS/VAGAS</code>, <code>PRESENTES</code> e <code>CARGA</code> para ordenar a listagem.</td>
                <td>Alternar a ordenação ascendente e descendente com ícone visual indicativo.</td>
                <td>Cabeçalhos são rótulos de texto estáticos sem ação de ordenação interativa.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-02</strong><br><span style="color:#64748B;">RF-EVT-001, RF-EVT-002</span></td>
                <td>Cadastrar evento duplicado (<code>Evento02</code>) e evento com título <code>.</code> e <code>2.147.483.647</code> vagas (<code>INT32_MAX</code>).</td>
                <td>Bloquear homônimos ativos, exigir título descritivo e limitar vagas à capacidade física.</td>
                <td>Sistema permitiu cadastrar 2 eventos <code>Evento02</code>, título <code>.</code> e <code>2.147.483.647</code> vagas.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-03</strong><br><span style="color:#64748B;">RF-AUTH-001, RNF-001</span></td>
                <td>Submeter senhas incorretas consecutivas no login para <code>professor@uni.edu.br</code> (> 10 tentativas).</td>
                <td>Aplicar cooldown, exigir CAPTCHA ou bloquear temporariamente a conta.</td>
                <td>Sistema apenas exibe alerta estático sem rate limiting, cooldown nem CAPTCHA.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-04</strong><br><span style="color:#64748B;">RF-EVT-003</span></td>
                <td>Navegação entre abas de status (<code>Todos 16</code>, <code>Ativos 12</code>, <code>Concluídos 3</code>, <code>Encerrados 1</code>).</td>
                <td>Filtrar eventos instantaneamente e atualizar contadores numéricos.</td>
                <td>Grid filtrada de forma reativa e contadores perfeitamente sincronizados.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-05</strong><br><span style="color:#64748B;">RF-EVT-001, RNF-004</span></td>
                <td><strong>Reteste Sanidade V3 DEF-01:</strong> Integridade das colunas na listagem sob eventos com títulos normais.</td>
                <td>Manter todas as 8 colunas visíveis sem ocultar dados ou botões de ação.</td>
                <td>Todas as 8 colunas e botões operacionais mantiveram-se visíveis e alinhados.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-06</strong><br><span style="color:#64748B;">RF-EVT-004</span></td>
                <td>Acionamento de botões de ação em eventos ativos (<code>QR</code>, <code>Inscritos</code>, <code>Relatório</code>, menu <code>...</code>).</td>
                <td>Carregar chamada via QR Code, lista de inscritos e relatórios acadêmicos.</td>
                <td>Botões operacionais totalmente acessíveis e funcionais na tabela.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-07</strong><br><span style="color:#64748B;">RF-AUTH-004</span></td>
                <td>Preservação de sessão autenticada (<code>Prof. Carlos</code>) e encerramento de sessão (<code>Sair da conta</code>).</td>
                <td>Manter sessão segura e redirecionar para tela de login após logout.</td>
                <td>Sessão estável, identificação no menu lateral e logout destruindo tokens com sucesso.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
        </tbody>
    </table>

    <div style="page-break-before: always;"></div>

    <h2>3. Bloco 4: Registro e Classificação de Defeitos</h2>

    <!-- DEF-01 -->
    <div class="defect-card">
        <div class="defect-header">🔴 Registro de Defeito: DEF-01 (Novo na 4ª Bateria)</div>
        <table class="defect-grid">
            <tr>
                <td class="defect-label">Título:</td>
                <td><strong>Ausência de controle de ordenação nos cabeçalhos da tabela 'Meus Eventos', impedindo classificação cronológica e por volume de inscritos.</strong></td>
            </tr>
            <tr>
                <td class="defect-label">Caso / Requisitos:</td>
                <td>CT-01 — Requisitos Violados: RF-EVT-003, RNF-004 e Boas Práticas de UI/UX em painéis acadêmicos</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. Acessar o sistema com a conta de professor (<code>professor@uni.edu.br</code>).<br>
                    2. Na tela <strong>Meus Eventos</strong>, visualizar a listagem contendo 16 eventos cadastrados.<br>
                    3. Clicar repetidas vezes sobre os cabeçalhos de coluna <strong>DATA</strong>, <strong>INSCRITOS/VAGAS</strong>, <strong>PRESENTES</strong> ou <strong>CARGA</strong>.<br>
                    4. Observar a ausência de resposta visual ou reordenação das linhas.
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>Os cabeçalhos de coluna devem ser clicáveis e alternar a ordenação dos registros (ascendente / descendente), apresentando ícones visuais indicadores (setas para cima/baixo) e permitindo ao organizador encontrar rapidamente eventos mais próximos, com maior carga horária ou mais lotados.</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>Os cabeçalhos são elementos puramente estáticos. A tabela é exibida apenas na ordem padrão de inserção, inviabilizando a ordenação de dados à medida que o volume acadêmico se expande.</td>
            </tr>
            <tr>
                <td class="defect-label">Classificação Técnica:</td>
                <td><strong>Severidade:</strong> Média &nbsp;|&nbsp; <strong>Prioridade:</strong> Média &nbsp;|&nbsp; <strong>Status:</strong> Aberto (Novo)</td>
            </tr>
        </table>
        <div class="evidence-box">
            <img class="evidence-img" src="{b64_def01}" alt="DEF-01 Evidência">
            <div class="evidence-caption">Figura 1: Evidência do Defeito DEF-01 — Tabela 'Meus Eventos' destacando cabeçalhos de coluna estáticos sem controles de ordenação por data, vagas ou carga horária.</div>
        </div>
    </div>

    <div style="page-break-before: always;"></div>

    <!-- DEF-02 -->
    <div class="defect-card">
        <div class="defect-header">🔴 Registro de Defeito: DEF-02 (Novo na 4ª Bateria)</div>
        <table class="defect-grid">
            <tr>
                <td class="defect-label">Título:</td>
                <td><strong>Sistema permite cadastrar eventos homônimos duplicados com o mesmo nome (<code>Evento02</code>), além de aceitar título de 1 caractere (<code>.</code>) e vagas no limite de estouro inteiro (<code>2.147.483.647</code>).</strong></td>
            </tr>
            <tr>
                <td class="defect-label">Caso / Requisitos:</td>
                <td>CT-02 — Requisitos Violados: RF-EVT-001, RF-EVT-002 e RNF-004</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. No painel autenticado, clicar no botão <strong>+ Novo Evento</strong>.<br>
                    2. Preencher os campos informando exatamente o título <strong>Evento02</strong>, idêntico a um evento ativo existente. Salvar.<br>
                    3. Criar outro evento informando no título apenas um ponto (<strong>.</strong>) e no campo de vagas o valor <strong>2147483647</strong> (<code>INT32_MAX</code>). Salvar.<br>
                    4. Consultar a aba <strong>Ativos 12</strong> na listagem principal.
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>O sistema deve validar a unicidade de títulos ativos por organizador para evitar duplicatas ambíguas; impor tamanho mínimo descritivo para o título (mín. 3 caracteres); e estabelecer um teto realista para vagas baseado na capacidade de salas físicas.</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>O sistema aceitou persistir dois eventos ativos com o mesmo título (<code>Evento02</code>), além de aprovar o evento intitulado <code>.</code> com <code>2.147.483.647 vagas</code>, gerando poluição cadastral, confusão de discentes no app móvel e risco de corrupção nos certificados.</td>
            </tr>
            <tr>
                <td class="defect-label">Classificação Técnica:</td>
                <td><strong>Severidade:</strong> Média &nbsp;|&nbsp; <strong>Prioridade:</strong> Alta &nbsp;|&nbsp; <strong>Status:</strong> Aberto (Novo)</td>
            </tr>
        </table>
        <div class="evidence-box">
            <img class="evidence-img" src="{b64_def02}" alt="DEF-02 Evidência">
            <div class="evidence-caption">Figura 2: Evidência do Defeito DEF-02 — Listagem de eventos exibindo dois eventos homônimos ativos intitulados 'Evento02' e registro com título '.' e vagas de estouro inteiro.</div>
        </div>
    </div>

    <div style="page-break-before: always;"></div>

    <!-- DEF-03 -->
    <div class="defect-card">
        <div class="defect-header">🔴 Registro de Defeito: DEF-03 (Novo na 4ª Bateria)</div>
        <table class="defect-grid">
            <tr>
                <td class="defect-label">Título:</td>
                <td><strong>Ausência de mecanismos de proteção contra ataques de força bruta (Rate Limiting, Cooldown, CAPTCHA ou bloqueio temporário) no formulário de login.</strong></td>
            </tr>
            <tr>
                <td class="defect-label">Caso / Requisitos:</td>
                <td>CT-03 — Requisitos Violados: RF-AUTH-001, RNF-001 e OWASP Top 10 (A07:2021 — Identification and Authentication Failures)</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. Acessar a tela de login do EventCampus (<code>/login</code>).<br>
                    2. Informar o e-mail institucional <code>professor@uni.edu.br</code>.<br>
                    3. Inserir sucessivas senhas inválidas aleatórias e acionar o botão <strong>Entrar</strong> em sequência ininterrupta (&gt; 10 tentativas).<br>
                    4. Observar a resposta contínua do sistema.
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>O sistema deve aplicar políticas de mitigação de força bruta: atraso progressivo (cooldown) na resposta da API, desafio visual de verificação (CAPTCHA / Turnstile) ou bloqueio temporário após múltiplas falhas de autenticação.</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>A aplicação permite submissões infinitas de senha incorreta sem impor nenhum mecanismo de barreira, exibindo estaticamente apenas a mensagem <em>"E-mail ou senha inválidos"</em>, permitindo enumeração de credenciais sem atrito.</td>
            </tr>
            <tr>
                <td class="defect-label">Classificação Técnica:</td>
                <td><strong>Severidade:</strong> Alta &nbsp;|&nbsp; <strong>Prioridade:</strong> Alta &nbsp;|&nbsp; <strong>Status:</strong> Aberto (Novo)</td>
            </tr>
        </table>
        <div class="evidence-box">
            <img class="evidence-img-modal" src="{b64_def03}" alt="DEF-03 Evidência">
            <div class="evidence-caption">Figura 3: Evidência do Defeito DEF-03 — Formulário de login 'Entrar na conta' permitindo tentativas ilimitadas sem rate limiting, cooldown ou CAPTCHA.</div>
        </div>
    </div>

    <div style="page-break-before: always;"></div>

    <h2>4. Indicadores de Qualidade e Parecer Técnico</h2>
    <div class="summary-box">
        <strong>Estatísticas da 4ª Bateria de Testes:</strong><br>
        • Total de Cenários Avaliados: <strong>7</strong> &nbsp;|&nbsp; Aprovados: <strong>4 (57,1%)</strong> &nbsp;|&nbsp; Reprovados: <strong>3 (42,9%)</strong><br>
        • Defeitos Registrados: <strong>3</strong> novos achados formais (DEF-01 usabilidade em tabelas, DEF-02 integridade cadastral e DEF-03 segurança contra força bruta).
    </div>

    <table class="compare-table">
        <thead>
            <tr>
                <th>Aspecto Auditado</th>
                <th>Versão 3.0</th>
                <th>Versão 4.0</th>
                <th>Parecer Evolutivo</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>Integridade da Grid com Títulos Moderados</strong></td>
                <td>Reprovado (DEF-01 V3)</td>
                <td><strong>Aprovado (CT-05)</strong></td>
                <td>Para títulos habituais, todas as 8 colunas e botões de ação mantêm alinhamento íntegro.</td>
            </tr>
            <tr>
                <td><strong>Ordenação de Colunas na Tabela</strong></td>
                <td>Não auditado formalmente</td>
                <td><strong>Reprovado (DEF-01)</strong></td>
                <td>Ausência de ordenação por Data, Vagas ou Carga Horária prejudica a usabilidade da grid.</td>
            </tr>
            <tr>
                <td><strong>Unicidade de Títulos e Limites Numéricos</strong></td>
                <td>Validou vagas fracionárias/zero</td>
                <td><strong>Reprovado (DEF-02)</strong></td>
                <td>Sistema aceita eventos homônimos duplicados (<code>Evento02</code>), título <code>.</code> e <code>2.147.483.647</code> vagas.</td>
            </tr>
            <tr>
                <td><strong>Proteção de Força Bruta no Login</strong></td>
                <td>Não auditado em estresse</td>
                <td><strong>Reprovado (DEF-03)</strong></td>
                <td>Ausência de Rate Limiting, CAPTCHA ou cooldown expõe a rota de autenticação a ataques.</td>
            </tr>
            <tr>
                <td><strong>Filtragem por Status e Navegação</strong></td>
                <td>Aprovado</td>
                <td><strong>Aprovado (CT-04)</strong></td>
                <td>Abas de status (<code>Todos</code>, <code>Ativos</code>, <code>Concluídos</code>, <code>Encerrados</code>) filtram a base com precisão.</td>
            </tr>
        </tbody>
    </table>

    <h3 style="font-size: 9.5pt; color: #0F172A; margin-top: 14px;">Recomendações Técnicas de Engenharia:</h3>
    <ol style="font-size: 8pt; color: #334155; padding-left: 18px; line-height: 1.45;">
        <li><strong>Implementar Ordenação Interativa na Tabela (DEF-01):</strong> Adicionar ordenação por clique nos cabeçalhos (<code>sortKey</code> e <code>sortOrder</code> em React) para ordenar eventos por data de realização, número de vagas e carga horária.</li>
        <li><strong>Sanitizar Formulário de Eventos (DEF-02):</strong>
            Impor restrição de unicidade para títulos ativos do mesmo organizador, validar comprimento mínimo do título (<code>minLength={3}</code>) e impor teto de vagas razoável (<code>max={10000}</code> ou capacidade física da sala).
        </li>
        <li><strong>Mitigar Ataques de Força Bruta no Login (DEF-03):</strong> Implementar middleware de limitação de taxa (ex.: <code>express-rate-limit</code> no Node.js ou Upstash Redis), aplicando atraso progressivo e bloqueio temporário após 5 tentativas incorretas por IP/usuário.</li>
    </ol>

</body>
</html>
"""

    weasyprint.HTML(string=html_content).write_pdf(PDF_PATH)
    print(f"[OK] PDF gerado em: {PDF_PATH}")


if __name__ == "__main__":
    print("Iniciando geração dos relatórios da 4ª Bateria do EventCampus...")
    generate_markdown()
    generate_docx()
    generate_pdf()
    print("Todos os relatórios foram gerados com sucesso!")

