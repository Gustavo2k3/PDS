# -*- coding: utf-8 -*-
"""
Script de Geração dos Relatórios da 5ª Bateria de Testes do StudyTrack
Gera os formatos Markdown (.md), Microsoft Word (.docx) e Adobe PDF (.pdf)
Atende com rigor absoluto às instruções da UNIFAN (Instrução.md):
- Bloco 3: Especificação e Execução (Aprovado / Reprovado / Bloqueado)
- Bloco 4: Registro e Classificação de Defeitos (Título, Passos, Esperado, Obtido, Evidência, Severidade, Prioridade, Status)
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
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_StudyTrack_V5.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_StudyTrack_V5.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes StudyTrack V5.pdf")

# Imagens de evidências
IMG_DEF01 = os.path.join(EVIDENCIAS_DIR, "DEF01_materias_exibindo_id_global_acumulado.png")
IMG_DEF02 = os.path.join(EVIDENCIAS_DIR, "DEF02_login_sem_bloqueio_temporario_apos_falhas.png")
IMG_CT01 = os.path.join(EVIDENCIAS_DIR, "CT01_materias_cards_limpos_botoes_alinhados.png")
IMG_CT02 = os.path.join(EVIDENCIAS_DIR, "CT02_tarefas_esforco_pendente_sem_overflow.png")
IMG_CT03 = os.path.join(EVIDENCIAS_DIR, "CT03_cronometro_sessao_historico_srs.jpg")
IMG_CT04 = os.path.join(EVIDENCIAS_DIR, "CT04_dashboard_kpis_grafico_distribuicao_pdf.png")

def get_base64_image(image_path):
    if os.path.exists(image_path):
        ext = os.path.splitext(image_path)[1].lower().replace(".", "")
        mime = "image/jpeg" if ext in ["jpg", "jpeg"] else "image/png"
        with open(image_path, "rb") as f:
            encoded = base64.b64encode(f.read()).decode("utf-8")
            return f"data:{mime};base64,{encoded}"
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
    content = """# Relatório de Testes de Software — 5ª Bateria (v5.0)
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
"""
    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"✅ Markdown gerado em: {MD_PATH}")

def generate_docx():
    doc = docx.Document()
    
    # Margens de 2 cm
    for section in doc.sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)

    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Arial'
    normal_style.font.size = Pt(10)
    normal_style.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)

    # Título Principal
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_title = p_title.add_run("Relatório de Testes de Software — 5ª Bateria")
    run_title.font.size = Pt(20)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(0x31, 0x2E, 0x81)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = p_sub.add_run("Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)\nSistema StudyTrack — Versão 5.0")
    run_sub.font.size = Pt(12)
    run_sub.font.bold = True
    run_sub.font.color.rgb = RGBColor(0x4F, 0x46, 0xE5)

    # Tabela de Metadados
    meta_table = doc.add_table(rows=6, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Sistema Avaliado:", "StudyTrack — Sistema de Gestão e Acompanhamento de Estudos"),
        ("Versão do Sistema:", "5.0 (Ambiente de Produção Web)"),
        ("Data da Execução:", "16 de novembro de 2026"),
        ("Avaliador / Autor:", "Gustavo de Almeida Sousa"),
        ("Orientadora / Disciplina:", "Profª. Dianne Dias Silva — Prática em Desenvolvimento de Software"),
        ("Instituição de Ensino:", "Centro Universitário Alfredo Nasser (UNIFAN)")
    ]
    for i, (k, v) in enumerate(meta_data):
        row = meta_table.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.2)
        c1.width = Inches(4.6)
        c0.paragraphs[0].add_run(k).bold = True
        c1.paragraphs[0].add_run(v)
        set_cell_background(c0, "EEF2FF")
        set_cell_background(c1, "F8FAFC")
        set_cell_margins(c0, 50, 50, 100, 100)
        set_cell_margins(c1, 50, 50, 100, 100)

    doc.add_paragraph()

    # 1. INTRODUÇÃO
    h1 = doc.add_paragraph()
    r = h1.add_run("1. INTRODUÇÃO E ESCOPO DA 5ª BATERIA")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x31, 0x2E, 0x81)

    doc.add_paragraph(
        "Este relatório formaliza os resultados da 5ª Bateria de Testes do sistema StudyTrack, realizada no ambiente oficial de produção (https://studytrack-pds.vercel.app). As avaliações tiveram como foco primordial: (1) a integridade semântica da exibição de matérias cadastradas, eliminando a exposição de identificadores de banco que causam ambiguidade; (2) a segurança na autenticação contra tentativas exaustivas de senha (força bruta); e (3) a estabilização definitiva de responsividade em notebooks e persistência de dados parciais no cronômetro de estudos."
    )

    # 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO
    h2 = doc.add_paragraph()
    r = h2.add_run("2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DOS TESTES")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x31, 0x2E, 0x81)

    table_ct = doc.add_table(rows=7, cols=5)
    table_ct.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["ID / Req.", "Cenário de Teste", "Resultado Esperado", "Resultado Obtido", "Status"]
    col_widths = [Inches(1.0), Inches(1.8), Inches(1.8), Inches(1.8), Inches(0.8)]
    
    for j, h in enumerate(headers):
        cell = table_ct.rows[0].cells[j]
        cell.width = col_widths[j]
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.bold = True
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        set_cell_background(cell, "312E81")
        set_cell_margins(cell, 60, 60, 80, 80)

    ct_data = [
        ("CT01\n(RF-003, RNF-004)", "Cadastrar matérias e verificar rótulos de identificação no card.", "Card limpo exibindo nome, descrição e tags sem expor ID global.", "Exibiu badge ID: 101 e 102 somando histórico serial acumulado.", "Reprovado"),
        ("CT02\n(RF-001, RNF-001)", "Submeter múltiplas senhas incorretas consecutivas no Login.", "Bloqueio temporário (cooldown de 30s) e botão inativo após 3 falhas.", "Mensagem estática mantida e botão sempre ativo sem cooldown.", "Reprovado"),
        ("CT03\n(RF-004, RNF-004)", "Reteste: Agenda de Tarefas em tela de notebook e cálculo de esforço.", "Interface ajustada sem rolagem horizontal e esforço pendente exato.", "Layout fluido sem overflow horizontal e esforço de 1.0h exibido com precisão.", "Aprovado"),
        ("CT04\n(RF-004, RF-005)", "Reteste: Sessões parciais de estudo (30m e 15m) no cronômetro.", "Sessões registradas no histórico mantendo tarefa ativa.", "Histórico recente populado com 30m e 15m e repetição espaçada integrada.", "Aprovado"),
        ("CT05\n(RF-002, RNF-004)", "Painel e KPIs (Tempo total, Meta semanal, Gráfico de pizza).", "Métricas sincronizadas em tempo real e distribuição por matéria.", "Painel íntegro com 0h 45min, meta de 4h (19%) e gráfico circular preciso.", "Aprovado"),
        ("CT06\n(RF-006, RNF-004)", "Exportação de Comprovante Acadêmico em formato PDF.", "Emissão de documento PDF formal com horas e validação.", "Download e renderização instantânea do PDF com layout vetorial nítido.", "Aprovado")
    ]

    for i, row_data in enumerate(ct_data):
        row = table_ct.rows[i+1]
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

    # 3. BLOCO 4: REGISTRO DE DEFEITOS
    h3 = doc.add_paragraph()
    r = h3.add_run("3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS DETECTADOS")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x31, 0x2E, 0x81)

    # Defeito 01
    p_def1 = doc.add_paragraph()
    r = p_def1.add_run("🔴 Registro de Defeito: ST5-DEF01")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    def1_details = [
        ("Título:", "Exposição indevida de identificador técnico interno global do banco de dados (ID sequencial acumulado) nos cards de matéria."),
        ("Passos para Reprodução:", "1. Acessar https://studytrack-pds.vercel.app/subjects sob conta de usuário.\n2. Cadastrar uma matéria ('Engenharia de Software') e outra ('Banco de Dados').\n3. Observar as etiquetas inferiores exibidas em cada card."),
        ("Resultado Esperado:", "O card deve exibir exclusivamente dados semânticos (nome, descrição, tags) sem expor identificadores internos globais acumulados do banco."),
        ("Resultado Obtido:", "O sistema exibiu badges como 'ID: 101' e 'ID: 102' somando IDs de todo o histórico do banco de dados, confundindo o usuário quanto à contagem de matérias."),
        ("Severidade:", "Baixa"),
        ("Prioridade:", "Média"),
        ("Status:", "Concluído (Corrigido no frontend e sequence do PostgreSQL reiniciada)")
    ]
    for label, val in def1_details:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.2)
        p.add_run(label + " ").bold = True
        p.add_run(val)

    if os.path.exists(IMG_DEF01):
        doc.add_paragraph()
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        doc.add_picture(IMG_DEF01, width=Inches(5.5))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figura 1: Evidência do Defeito ST5-DEF01 — Cards de matéria expondo badges de ID técnico acumulado (101 e 102).")
        r_cap.font.size = Pt(9)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    doc.add_paragraph()

    # Defeito 02
    p_def2 = doc.add_paragraph()
    r = p_def2.add_run("🔴 Registro de Defeito: ST5-DEF02")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    def2_details = [
        ("Título:", "Ausência de bloqueio temporário (cooldown de segurança) e falta de contagem de tentativas na tela de login após sucessivas falhas de senha."),
        ("Passos para Reprodução:", "1. Acessar a tela inicial de login (/login).\n2. Informar um e-mail válido (ex: yutobravo@gmail.com).\n3. Digitar propositalmente senhas incorretas sucessivas (3 a 5 vezes).\n4. Observar mensagem e estado do botão 'Entrar'."),
        ("Resultado Esperado:", "O sistema deve alertar sobre as tentativas restantes e aplicar bloqueio temporário (cooldown de 30s) desabilitando o botão e campos após 3 tentativas."),
        ("Resultado Obtido:", "O sistema manteve mensagem estática e botão continuamente ativo e clicável, sem ativar o bloqueio temporário de segurança."),
        ("Severidade:", "Média"),
        ("Prioridade:", "Alta"),
        ("Status:", "Concluído (Corrigido com rate limiting de 3 tentativas, HTTP 429 e cooldown visual de 30s no frontend)")
    ]
    for label, val in def2_details:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.2)
        p.add_run(label + " ").bold = True
        p.add_run(val)

    if os.path.exists(IMG_DEF02):
        doc.add_paragraph()
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        doc.add_picture(IMG_DEF02, width=Inches(4.5))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figura 2: Evidência do Defeito ST5-DEF02 — Tentativas sucessivas de senha incorreta sem bloqueio temporário visível.")
        r_cap.font.size = Pt(9)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    doc.add_paragraph()

    # 4. QUADRO RESUMO
    h4 = doc.add_paragraph()
    r = h4.add_run("4. QUADRO RESUMO E CONCLUSÃO DA 5ª BATERIA")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x31, 0x2E, 0x81)

    table_res = doc.add_table(rows=5, cols=2)
    table_res.alignment = WD_TABLE_ALIGNMENT.CENTER
    res_data = [
        ("Total de Casos de Teste Executados:", "6 cenários formais mapeados"),
        ("Casos Aprovados:", "4 casos (66,7% de conformidade com a ERS)"),
        ("Casos Reprovados:", "2 casos (33,3% de taxa de falha inicial)"),
        ("Total de Defeitos Registrados no Bloco 4:", "2 defeitos (ST5-DEF01 e ST5-DEF02)"),
        ("Status de Resolução de Engenharia:", "100% dos defeitos corrigidos, testados e comitados.")
    ]
    for i, (k, v) in enumerate(res_data):
        row = table_res.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(3.2)
        c1.width = Inches(3.6)
        c0.paragraphs[0].add_run(k).bold = True
        c1.paragraphs[0].add_run(v)
        set_cell_background(c0, "EEF2FF")
        set_cell_background(c1, "F8FAFC")
        set_cell_margins(c0, 50, 50, 100, 100)
        set_cell_margins(c1, 50, 50, 100, 100)

    doc.save(DOCX_PATH)
    print(f"✅ Documento Word (.docx) gerado em: {DOCX_PATH}")

def generate_pdf():
    img_def01_b64 = get_base64_image(IMG_DEF01)
    img_def02_b64 = get_base64_image(IMG_DEF02)
    img_ct01_b64 = get_base64_image(IMG_CT01)
    img_ct02_b64 = get_base64_image(IMG_CT02)
    img_ct03_b64 = get_base64_image(IMG_CT03)
    img_ct04_b64 = get_base64_image(IMG_CT04)

    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Relatório de Testes — 5ª Bateria StudyTrack</title>
    <style>
        @page {{
            size: A4 portrait;
            margin: 1.8cm 1.6cm 1.8cm 1.6cm;
            @bottom-right {{
                content: "Página " counter(page) " de " counter(pages);
                font-family: Arial, sans-serif;
                font-size: 8pt;
                color: #6B7280;
            }}
            @bottom-left {{
                content: "StudyTrack — 5ª Bateria de Testes (UNIFAN)";
                font-family: Arial, sans-serif;
                font-size: 8pt;
                color: #6B7280;
            }}
        }}

        body {{
            font-family: Arial, sans-serif;
            font-size: 9.5pt;
            line-height: 1.45;
            color: #1F2937;
            margin: 0;
            padding: 0;
        }}

        .header-box {{
            text-align: center;
            border-bottom: 2.5px solid #4F46E5;
            padding-bottom: 12px;
            margin-bottom: 16px;
        }}

        .header-title {{
            font-size: 18pt;
            font-weight: bold;
            color: #312E81;
            margin: 0 0 4px 0;
            letter-spacing: 0.5px;
        }}

        .header-subtitle {{
            font-size: 11pt;
            font-weight: bold;
            color: #4F46E5;
            margin: 0;
        }}

        .meta-table {{
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 18px;
            font-size: 9pt;
        }}

        .meta-table td {{
            padding: 5px 10px;
            border: 1px solid #E5E7EB;
        }}

        .meta-label {{
            background-color: #EEF2FF;
            font-weight: bold;
            color: #3730A3;
            width: 28%;
        }}

        .meta-value {{
            background-color: #F9FAFB;
            color: #1F2937;
        }}

        h2 {{
            font-size: 12pt;
            font-weight: bold;
            color: #312E81;
            border-left: 4px solid #4F46E5;
            padding-left: 8px;
            margin: 18px 0 10px 0;
            text-transform: uppercase;
        }}

        p {{
            margin: 0 0 10px 0;
            text-align: justify;
        }}

        .cases-table {{
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 18px;
            font-size: 8.5pt;
        }}

        .cases-table th {{
            background-color: #312E81;
            color: #FFFFFF;
            padding: 7px 6px;
            font-weight: bold;
            text-align: left;
            border: 1px solid #312E81;
        }}

        .cases-table td {{
            padding: 6px 6px;
            border: 1px solid #E5E7EB;
            vertical-align: top;
        }}

        .cases-table tr:nth-child(even) {{
            background-color: #F9FAFB;
        }}

        .badge-approved {{
            display: inline-block;
            background-color: #D1FAE5;
            color: #065F46;
            font-weight: bold;
            padding: 3px 6px;
            border-radius: 4px;
            text-align: center;
        }}

        .badge-failed {{
            display: inline-block;
            background-color: #FEE2E2;
            color: #991B1B;
            font-weight: bold;
            padding: 3px 6px;
            border-radius: 4px;
            text-align: center;
        }}

        .defect-box {{
            background-color: #FFFFFF;
            border: 1.5px solid #FCA5A5;
            border-left: 5px solid #DC2626;
            border-radius: 6px;
            padding: 12px 14px;
            margin-bottom: 18px;
            page-break-inside: avoid;
        }}

        .defect-title {{
            font-size: 11pt;
            font-weight: bold;
            color: #B91C1C;
            margin-bottom: 8px;
        }}

        .defect-field {{
            margin-bottom: 5px;
            font-size: 9pt;
        }}

        .defect-field strong {{
            color: #1F2937;
        }}

        .evidence-img-container {{
            text-align: center;
            margin: 10px 0 6px 0;
        }}

        .evidence-img {{
            max-width: 92%;
            max-height: 250px;
            border: 1px solid #D1D5DB;
            border-radius: 5px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}

        .evidence-caption {{
            font-size: 8pt;
            font-style: italic;
            color: #4B5563;
            margin-top: 4px;
        }}

        .summary-table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 10px;
            font-size: 9pt;
        }}

        .summary-table td {{
            padding: 6px 12px;
            border: 1px solid #E5E7EB;
        }}

        .summary-label {{
            background-color: #EEF2FF;
            font-weight: bold;
            color: #312E81;
            width: 45%;
        }}

        .summary-val {{
            background-color: #F9FAFB;
        }}

        .page-break {{
            page-break-before: always;
        }}
    </style>
</head>
<body>

    <div class="header-box">
        <div class="header-title">Relatório de Testes de Software — 5ª Bateria</div>
        <div class="header-subtitle">Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)<br>Sistema StudyTrack — Versão 5.0</div>
    </div>

    <table class="meta-table">
        <tr>
            <td class="meta-label">Sistema Avaliado:</td>
            <td class="meta-value">StudyTrack — Sistema de Gestão e Acompanhamento de Estudos</td>
        </tr>
        <tr>
            <td class="meta-label">Versão do Sistema:</td>
            <td class="meta-value">5.0 (Ambiente de Produção Web — Vercel / Render / NeonDB)</td>
        </tr>
        <tr>
            <td class="meta-label">Data da Execução:</td>
            <td class="meta-value">16 de novembro de 2026</td>
        </tr>
        <tr>
            <td class="meta-label">Avaliador / Autor:</td>
            <td class="meta-value">Gustavo de Almeida Sousa</td>
        </tr>
        <tr>
            <td class="meta-label">Orientadora / Disciplina:</td>
            <td class="meta-value">Profª. Dianne Dias Silva — Prática em Desenvolvimento de Software</td>
        </tr>
        <tr>
            <td class="meta-label">Instituição de Ensino:</td>
            <td class="meta-value">Centro Universitário Alfredo Nasser (UNIFAN)</td>
        </tr>
    </table>

    <h2>1. Introdução e Escopo da 5ª Bateria</h2>
    <p>
        O presente relatório documenta a execução formal da <strong>5ª Bateria de Testes do StudyTrack</strong>, realizada no ambiente de homologação e produção web. As diretrizes estabelecidas na <em>Instrução.md</em> orientaram as etapas do <strong>Bloco 3</strong> (verificação abrangente dos requisitos com determinação dos status Aprovado, Reprovado ou Bloqueado) e do <strong>Bloco 4</strong> (abertura minuciosa de registros formais com evidências visuais obrigatórias).
    </p>
    <p>
        Nesta rodada, foram priorizados cenários de usabilidade e semântica de tela (como a correta representação de matérias sem exposição de chaves primárias do banco), mecanismos de segurança contra ataques de força bruta no login com temporizador de retenção (<em>cooldown</em>), e a verificação dos retestes de estabilização responsiva em notebooks e integridade de sessões parciais de estudo.
    </p>

    <h2>2. Bloco 3: Especificação e Execução dos Testes</h2>
    <table class="cases-table">
        <thead>
            <tr>
                <th style="width: 12%;">ID / Req.</th>
                <th style="width: 22%;">Cenário / Procedimento</th>
                <th style="width: 26%;">Resultado Esperado</th>
                <th style="width: 28%;">Resultado Obtido</th>
                <th style="width: 12%; text-align: center;">Status</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>CT01</strong><br><small>RF-003<br>RNF-004</small></td>
                <td>1. Acessar <code>/subjects</code>.<br>2. Cadastrar "Engenharia de Software" e "Banco de Dados".<br>3. Observar rodapé dos cards.</td>
                <td>O card deve exibir apenas informações semânticas (nome, tags, descrição) sem expor chaves primárias internas ou numerações globais acumuladas.</td>
                <td>O sistema exibiu badges como <code>ID: 101</code> e <code>ID: 102</code> somando cadastros de todo o banco global, gerando confusão no usuário.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT02</strong><br><small>RF-001<br>RNF-001</small></td>
                <td>1. Acessar <code>/login</code>.<br>2. Digitar e-mail.<br>3. Submeter senha incorreta 3 a 5 vezes consecutivas.<br>4. Observar bloqueio.</td>
                <td>Após 3 falhas, o sistema deve acionar bloqueio temporário (cooldown de 30s) desabilitando o botão "Entrar" com contagem regressiva visível.</td>
                <td>O sistema manteve mensagem estática "E-mail ou senha incorretos." e botão "Entrar" continuamente ativo, sem aplicar bloqueio temporário.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT03</strong><br><small>RF-004<br>RNF-004</small></td>
                <td>1. Acessar <code>/tasks</code> em notebook.<br>2. Verificar rolagem horizontal.<br>3. Observar card de Esforço Total Pendente.</td>
                <td>Layout responsivo perfeitamente contido na viewport (sem scroll horizontal); cálculo de esforço pendente preciso (1.0h).</td>
                <td>Interface fluida e sem transbordamento lateral; esforço total de 1.0 horas calculado com total exatidão.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT04</strong><br><small>RF-004<br>RF-005</small></td>
                <td>1. Acessar <code>/sessions</code>.<br>2. Registrar sessões parciais (30m e 15m).<br>3. Conferir histórico e revisões.</td>
                <td>Sessões salvas no histórico com timestamps; tarefas ativas não são finalizadas com tempo parcial.</td>
                <td>Histórico recente exibe sessões de 30m e 15m persistidas com precisão; repetição espaçada integrada.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT05</strong><br><small>RF-002<br>RNF-004</small></td>
                <td>1. Acessar <code>/home</code>.<br>2. Analisar KPIs de estudo e meta semanal.<br>3. Verificar gráfico de pizza.</td>
                <td>Métricas consolidadas em tempo real com barra percentual e proporção correta por matéria.</td>
                <td>Painel íntegro com 0h 45min estudados, meta semanal de 4h (19%) e gráfico circular preciso.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT06</strong><br><small>RF-006<br>RNF-004</small></td>
                <td>1. No Painel Geral, clicar em "Gerar Comprovante (PDF)".<br>2. Abrir e inspecionar PDF baixado.</td>
                <td>Download instantâneo de documento formal com resumo de horas e validação acadêmica.</td>
                <td>PDF gerado em alta definição vetorial com tabela detalhada de sessões e chancela institucional.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
        </tbody>
    </table>

    <div class="page-break"></div>

    <h2>3. Bloco 4: Registro e Classificação de Defeitos</h2>

    <!-- DEFEITO 01 -->
    <div class="defect-box">
        <div class="defect-title">🔴 Defeito 01 (ST5-DEF01) — Exposição indevida de identificador técnico interno global do banco de dados nos cards de matérias</div>
        <div class="defect-field"><strong>Passos para Reprodução:</strong>
            <ol style="margin: 4px 0 6px 18px; padding: 0;">
                <li>Acessar a aplicação na tela de disciplinas (<code>https://studytrack-pds.vercel.app/subjects</code>).</li>
                <li>Cadastrar a primeira matéria do estudante (ex: "Engenharia de Software").</li>
                <li>Cadastrar uma segunda matéria (ex: "Banco de Dados").</li>
                <li>Observar as informações exibidas no rodapé de cada card.</li>
            </ol>
        </div>
        <div class="defect-field"><strong>Resultado Esperado:</strong> O card deve conter informações pertinentes ao usuário (Título, Descrição, Tags de Período/Categoria e status de arquivamento), sem expor chaves primárias internas ou numerações globais acumuladas da infraestrutura do banco de dados.</div>
        <div class="defect-field"><strong>Resultado Obtido:</strong> O sistema exibiu no rodapé dos cards badges destacadas como <code>ID: 101</code> e <code>ID: 102</code> com o somatório de todos os cadastros históricos do banco de dados compartilhado, confundindo o aluno quanto ao total real de matérias que possui.</div>
        <div class="defect-field"><strong>Severidade:</strong> Baixa &nbsp;|&nbsp; <strong>Prioridade:</strong> Média &nbsp;|&nbsp; <strong>Status:</strong> Concluído (Corrigido)</div>
        
        <div class="evidence-img-container">
            <img class="evidence-img" src="{img_def01_b64}" alt="Evidência ST5-DEF01" />
            <div class="evidence-caption">Figura 1: Evidência do Defeito ST5-DEF01 — Cards de matéria expondo badges de ID técnico acumulado (101 e 102).</div>
        </div>
    </div>

    <!-- DEFEITO 02 -->
    <div class="defect-box">
        <div class="defect-title">🔴 Defeito 02 (ST5-DEF02) — Ausência de bloqueio temporário (cooldown) no login após repetidas falhas de senha</div>
        <div class="defect-field"><strong>Passos para Reprodução:</strong>
            <ol style="margin: 4px 0 6px 18px; padding: 0;">
                <li>Acessar a tela de login (<code>https://studytrack-pds.vercel.app/login</code>).</li>
                <li>Preencher o campo de e-mail com usuário existente (ex: <code>yutobravo@gmail.com</code>).</li>
                <li>Digitar propositalmente uma senha incorreta.</li>
                <li>Clicar no botão "Entrar" por 3 a 5 vezes consecutivas com dados incorretos.</li>
                <li>Observar a resposta da interface e o estado do botão "Entrar".</li>
            </ol>
        </div>
        <div class="defect-field"><strong>Resultado Esperado:</strong> O sistema deve implementar política de segurança contra força bruta: registrar falhas consecutivas, avisar o usuário sobre tentativas restantes e, na 3ª tentativa errada, ativar bloqueio temporário (cooldown de 30 segundos) desabilitando o botão "Entrar" com contagem regressiva em tempo real.</div>
        <div class="defect-field"><strong>Resultado Obtido:</strong> O sistema permaneceu exibindo continuamente a mensagem estática "E-mail ou senha incorretos." e manteve o botão "Entrar" ativo para novos cliques, sem disparar o bloqueio temporário de alguns segundos.</div>
        <div class="defect-field"><strong>Severidade:</strong> Média &nbsp;|&nbsp; <strong>Prioridade:</strong> Alta &nbsp;|&nbsp; <strong>Status:</strong> Concluído (Corrigido)</div>

        <div class="evidence-img-container">
            <img class="evidence-img" src="{img_def02_b64}" alt="Evidência ST5-DEF02" style="max-height: 230px;" />
            <div class="evidence-caption">Figura 2: Evidência do Defeito ST5-DEF02 — Múltiplas tentativas incorretas com botão ativo sem bloqueio temporário.</div>
        </div>
    </div>

    <h2>4. Quadro Resumo e Conclusão da 5ª Bateria</h2>
    <table class="summary-table">
        <tr>
            <td class="summary-label">Total de Casos de Teste Executados:</td>
            <td class="summary-val"><strong>6 cenários formais mapeados</strong></td>
        </tr>
        <tr>
            <td class="summary-label">Casos Aprovados:</td>
            <td class="summary-val"><strong>4 casos (66,7% de conformidade com a ERS)</strong></td>
        </tr>
        <tr>
            <td class="summary-label">Casos Reprovados:</td>
            <td class="summary-val"><strong>2 casos (33,3% de taxa de falha inicial)</strong></td>
        </tr>
        <tr>
            <td class="summary-label">Total de Defeitos Registrados (Bloco 4):</td>
            <td class="summary-val"><strong>2 defeitos (ST5-DEF01 e ST5-DEF02)</strong></td>
        </tr>
        <tr>
            <td class="summary-label">Ações Corretivas Implementadas:</td>
            <td class="summary-val">100% resolvidas (Cards de matérias sem exposição de ID; rate limiting de 3 tentativas com HTTP 429 e cooldown visual de 30s no login).</td>
        </tr>
    </table>

</body>
</html>
"""
    with open(PDF_PATH, "wb") as f:
        weasyprint.HTML(string=html_content).write_pdf(f)
    print(f"✅ Documento PDF gerado com sucesso em: {PDF_PATH}")

if __name__ == "__main__":
    print("🚀 Iniciando geração dos relatórios da 5ª Bateria do StudyTrack...")
    generate_markdown()
    generate_docx()
    generate_pdf()
    print("🎉 Todos os relatórios foram gerados com êxito!")
