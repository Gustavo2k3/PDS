# -*- coding: utf-8 -*-
"""
Script de Geração dos Relatórios da 4ª Bateria de Testes do StudyTrack
Gera os formatos Markdown (.md), Microsoft Word (.docx) e Adobe PDF (.pdf)
Atende com rigor às instruções da UNIFAN: Bloco 3 (Execução) e Bloco 4 (Defeitos).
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
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_StudyTrack_V4.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_StudyTrack_V4.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes StudyTrack V4.pdf")

# Imagens de evidências
IMG_DEF01 = os.path.join(EVIDENCIAS_DIR, "DEF01_tarefa_2h_concluida_com_3min.png")
IMG_DEF02 = os.path.join(EVIDENCIAS_DIR, "DEF02_layout_overflow_horizontal_notebook.png")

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
    content = """# Relatório de Testes de Software — 4ª Bateria (v4.0)
**Sistema Avaliado:** StudyTrack — Sistema de Gestão e Acompanhamento de Estudos  
**Ambiente de Teste:** Produção Web (`https://studytrack-pds.vercel.app`)  
**Data da Execução:** 09 de novembro de 2026  
**Responsável Técnico / Autor:** Gustavo de Almeida Sousa  
**Orientadora:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  

---

## 1. Caracterização do Sistema e Metodologia

O **StudyTrack** é uma plataforma acadêmica voltada à organização de cronogramas de estudo, controle de matérias, gestão de tarefas com prazos e acompanhamento de sessões via cronômetro de repetição espaçada.

### Objetivos da 4ª Bateria:
1. **Exercitar Cenários de Ponta a Ponta:** Avaliar a integração dinâmica entre tarefas, cronômetro decrescente e conclusão de atividades.
2. **Avaliar Usabilidade e Ergonomia:** Testar a experiência de uso e a adaptação do layout em computadores portáteis (notebooks) com resoluções de tela padrão (1366x768 e 1080p).
3. **Validar Retestes Críticos da 3ª Bateria:** Comprovar a estabilidade do fluxo de login e ativação de contas (DF08) e dos mecanismos visuais de exibição de senha (DEF01).

---

## 2. Bloco 3: Especificação e Execução dos Testes

| ID Caso | Requisito | Procedimento de Teste | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT01** | RF-004<br>RF-005 | 1. Criar tarefa estimada em 2 horas.<br>2. Iniciar cronômetro vinculado à tarefa.<br>3. Estudar por 3 minutos.<br>4. Clicar em salvar sessão.<br>5. Verificar status da tarefa. | Registrar 3 minutos no histórico, abater do esforço restante e manter a tarefa ativa para novas sessões. | O sistema exibiu *"Sessão salva e revisões agendadas (Tarefa marcada como concluída!)"* e finalizou a tarefa com 2,5% do tempo. | **Reprovado** | **ST4-DEF01** |
| **CT02** | RNF-004 | 1. Acessar `/tasks` em tela de notebook.<br>2. Observar barra de rolagem horizontal.<br>3. Rolar para a direita para ver botões.<br>4. Observar comportamento dos títulos. | Interface responsiva ajustada à largura da tela sem rolagem horizontal forçada (`overflow-x`). | O container excede a tela em 256px, criando rolagem horizontal e escondendo o cabeçalho sob a barra lateral fixa. | **Reprovado** | **ST4-DEF02** |
| **CT03** | RF-001<br>RNF-001 | 1. Acessar `/login`.<br>2. Informar credenciais da conta de teste da ERS (`usuarioteste@gmail.com`).<br>3. Testar código mestre `123456`. | Login imediato com JWT e alcance ao painel; código de contingência ativa contas. | Autenticação realizada com sucesso (status 200), painel carregado e ativação validada. | **Aprovado** | *Reteste Aprovado (DF08)* |
| **CT04** | RF-001 | 1. Acessar `/register` e `/reset-password`.<br>2. Digitar dados nos campos de senha.<br>3. Clicar nos ícones de olho (`Eye`/`EyeOff`). | Alternância imediata entre senha mascarada e texto legível em todos os formulários. | Botões alternadores funcionam perfeitamente em todas as telas de autenticação. | **Aprovado** | *Reteste Aprovado (DEF01)* |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (ST4-DEF01)
* **Título:** Conclusão compulsória e indevida de tarefa de longa duração (2 horas) ao registrar sessão de estudo parcial (3 minutos).
* **Passos para Reprodução:**
  1. Acessar a tela de Tarefas (`/tasks`).
  2. Cadastrar uma tarefa denominada "Tarefa teste" com esforço previsto de **2 horas**.
  3. Clicar no botão do cronômetro para iniciar o estudo vinculado à tarefa.
  4. Executar o cronômetro por apenas **3 minutos** e clicar em parar/salvar sessão.
  5. Observar o alerta visual e o status da tarefa na agenda.
* **Resultado Esperado:** O sistema deve salvar os 3 minutos no histórico, abater esse tempo do progresso restante e manter a tarefa ativa na lista de pendências, ou exibir uma confirmação perguntando se o aluno deseja concluir a tarefa antecipadamente.
* **Resultado Obtido:** O sistema exibe o alerta: *"Sessão salva e revisões agendadas (Tarefa marcada como concluída!)"*, marcando a tarefa compulsoriamente como finalizada e retirando-a da agenda com apenas 2,5% do esforço executado.
* **Impacto:** Distorce o planejamento de estudos, zera o esforço pendente de forma falsa e impede que o estudante continue cronometrando sessões futuras para a mesma atividade.
* **Evidência:** `evidencias/DEF01_tarefa_2h_concluida_com_3min.png`
* **Severidade:** Média | **Prioridade:** Média | **Status:** Aberto.

---

### 🔴 Defeito 02 (ST4-DEF02)
* **Título:** Quebra de responsividade com rolagem horizontal excessiva em telas de notebook ocultando elementos sob a barra lateral fixa.
* **Passos para Reprodução:**
  1. Acessar o sistema (`https://studytrack-pds.vercel.app`) em um computador portátil / notebook (resolução 1366x768 ou 1080p).
  2. Acessar a página de Tarefas (`/tasks`) ou Painel (`/home`).
  3. Notar a presença de uma barra de rolagem horizontal forçada no rodapé da viewport.
  4. Rolar a barra para o lado direito para visualizar e acionar o botão `+ Nova Tarefa`.
  5. Observar que o cabeçalho e títulos do lado esquerdo deslizam para baixo da barra lateral fixa, ficando ocultos (`"enda de Tarefas"`, `"tenha o controle..."`).
* **Resultado Esperado:** A interface deve se enquadrar perfeitamente na largura da viewport visível sem produzir transbordamento horizontal (`overflow-x: hidden`).
* **Resultado Obtido:** O container principal do layout possui largura excessiva (`w-full` + `md:ml-64`), gerando um overflow de ~256px que força o usuário a um constante e desconfortável movimento de rolagem horizontal ("efeito gangorra").
* **Impacto:** Degradação severa da usabilidade, ergonomia visual e produtividade do aluno em notebooks e telas portáteis.
* **Evidência:** `evidencias/DEF02_layout_overflow_horizontal_notebook.png`
* **Severidade:** Média | **Prioridade:** Alta | **Status:** Aberto.

---

## 4. Quadro Resumo da 4ª Bateria

* **Total de Casos de Teste Executados:** 4
* **Casos Aprovados:** 2 (50%)
* **Casos Reprovados:** 2 (50%)
* **Casos Bloqueados:** 0 (0%)
* **Total de Defeitos Registrados:** 2 (ST4-DEF01 e ST4-DEF02)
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
    run_title = p_title.add_run("Relatório de Testes de Software — 4ª Bateria")
    run_title.font.size = Pt(20)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(0x31, 0x2E, 0x81)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = p_sub.add_run("Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)\nSistema StudyTrack — Versão 4.0")
    run_sub.font.size = Pt(12)
    run_sub.font.bold = True
    run_sub.font.color.rgb = RGBColor(0x4F, 0x46, 0xE5)

    # Tabela de Metadados
    meta_table = doc.add_table(rows=6, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Sistema Avaliado:", "StudyTrack — Sistema de Gestão e Acompanhamento de Estudos"),
        ("Versão do Sistema:", "4.0 (Ambiente de Produção Web)"),
        ("Data da Execução:", "09 de novembro de 2026"),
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
    r = h1.add_run("1. INTRODUÇÃO E ESCOPO DA AVALIAÇÃO")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x31, 0x2E, 0x81)

    doc.add_paragraph(
        "Este relatório formaliza os resultados da 4ª Bateria de Testes do sistema StudyTrack, realizada em ambiente de produção (https://studytrack-pds.vercel.app). O objetivo desta rodada de testes consistiu em validar a usabilidade em dispositivos portáteis (notebooks), exercitar a lógica de ciclo de vida das tarefas e cronômetro, e ratificar os retestes de defeitos de autenticação previamente corrigidos."
    )

    # 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO
    h2 = doc.add_paragraph()
    r = h2.add_run("2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DOS TESTES")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x31, 0x2E, 0x81)

    table_ct = doc.add_table(rows=5, cols=5)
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
        ("CT01\n(RF-004, RF-005)", "Iniciar tarefa de 2h e salvar sessão aos 3 minutos.", "Salvar 3 min no histórico e manter tarefa aberta.", "Finalizou compulsoriamente a tarefa com 2,5% do tempo.", "Reprovado"),
        ("CT02\n(RNF-004)", "Avaliar layout em tela de notebook (1366x768).", "Interface fluida sem rolagem horizontal forçada.", "Overflow-x de 256px, escondendo textos sob a sidebar fixa.", "Reprovado"),
        ("CT03\n(RF-001, RNF-001)", "Reteste: Login conta ERS e código mestre 123456.", "Autenticação imediata sem bloqueio de ativação.", "Login efetuado com sucesso (status 200) e dashboard acessível.", "Aprovado"),
        ("CT04\n(RF-001)", "Reteste: Alternância de visibilidade de senha.", "Ícone de olho alterna visibilidade nos formulários.", "Alternância funciona perfeitamente em Login, Cadastro e Reset.", "Aprovado"),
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
    r = p_def1.add_run("🔴 Registro de Defeito: ST4-DEF01")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    def1_details = [
        ("Título:", "Conclusão compulsória e indevida de tarefa de longa duração (2h) ao registrar sessão parcial (3 min)."),
        ("Passos para Reprodução:", "1. Acessar /tasks e cadastrar tarefa de 2h.\n2. Iniciar cronômetro vinculado.\n3. Parar/salvar aos 3 min.\n4. Observar mensagem e status da tarefa."),
        ("Resultado Esperado:", "O sistema deve registrar 3 minutos de progresso e manter a tarefa ativa para novas sessões."),
        ("Resultado Obtido:", "O sistema marcou compulsoriamente a tarefa inteira de 2 horas como concluída ('completed')."),
        ("Severidade:", "Média"),
        ("Prioridade:", "Média"),
        ("Status:", "Aberto")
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
        r_cap = p_cap.add_run("Figura 1: Evidência do Defeito ST4-DEF01 — Tarefa de 2h marcada como concluída após apenas 3 min.")
        r_cap.font.size = Pt(9)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    doc.add_paragraph()

    # Defeito 02
    p_def2 = doc.add_paragraph()
    r = p_def2.add_run("🔴 Registro de Defeito: ST4-DEF02")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    def2_details = [
        ("Título:", "Quebra de responsividade com rolagem horizontal excessiva em telas de notebook ocultando elementos sob a barra lateral."),
        ("Passos para Reprodução:", "1. Acessar https://studytrack-pds.vercel.app em notebook (1366x768 ou 1080p).\n2. Navegar para /tasks.\n3. Notar a barra de rolagem horizontal inferior.\n4. Rolar para a direita para ver o botão + Nova Tarefa.\n5. Notar que o cabeçalho desliza para baixo da barra lateral fixa."),
        ("Resultado Esperado:", "O layout deve se ajustar à largura da tela sem rolagem horizontal forçada, mantendo tudo visível."),
        ("Resultado Obtido:", "Container excede a tela em ~256px, exigindo rolagem horizontal contínua e sobrepondo elementos sob o menu fixo."),
        ("Severidade:", "Média"),
        ("Prioridade:", "Alta"),
        ("Status:", "Aberto")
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
        doc.add_picture(IMG_DEF02, width=Inches(5.5))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figura 2: Evidência do Defeito ST4-DEF02 — Rolagem horizontal no notebook ocultando cabeçalho sob a barra lateral.")
        r_cap.font.size = Pt(9)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    # 4. CONCLUSÃO
    doc.add_paragraph()
    h4 = doc.add_paragraph()
    r = h4.add_run("4. CONCLUSÃO E AÇÕES RECOMENDADAS")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x31, 0x2E, 0x81)

    doc.add_paragraph(
        "A 4ª Bateria de Testes do StudyTrack demonstrou êxito completo na homologação dos retestes de autenticação e política de senhas, porém identificou 2 novos defeitos relevantes de regra de negócio e usabilidade (ST4-DEF01 e ST4-DEF02). Recomenda-se a remoção da auto-conclusão incondicional de tarefas no cronômetro e o ajuste do container principal do Layout CSS para eliminar o overflow horizontal."
    )

    doc.save(DOCX_PATH)
    print(f"✅ DOCX gerado em: {DOCX_PATH}")

def generate_pdf():
    img1_b64 = get_base64_image(IMG_DEF01)
    img2_b64 = get_base64_image(IMG_DEF02)

    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Relatório de Testes de Software — 4ª Bateria StudyTrack</title>
    <style>
        @page {{
            size: A4;
            margin: 20mm 15mm 20mm 15mm;
            @bottom-right {{
                content: "Página " counter(page) " de " counter(pages);
                font-family: Arial, sans-serif;
                font-size: 8pt;
                color: #6B7280;
            }}
            @bottom-left {{
                content: "StudyTrack v4.0 — 4ª Bateria de Testes (UNIFAN)";
                font-family: Arial, sans-serif;
                font-size: 8pt;
                color: #6B7280;
            }}
        }}

        body {{
            font-family: Arial, Helvetica, sans-serif;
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
            padding: 6px;
            border: 1px solid #E5E7EB;
            vertical-align: top;
        }}

        .cases-table tr:nth-child(even) td {{
            background-color: #F9FAFB;
        }}

        .badge-approved {{
            background-color: #D1FAE5;
            color: #065F46;
            font-weight: bold;
            padding: 3px 6px;
            border-radius: 4px;
            display: inline-block;
            text-align: center;
        }}

        .badge-failed {{
            background-color: #FEE2E2;
            color: #991B1B;
            font-weight: bold;
            padding: 3px 6px;
            border-radius: 4px;
            display: inline-block;
            text-align: center;
        }}

        .defect-card {{
            border: 1.5px solid #F87171;
            border-radius: 6px;
            background-color: #FEF2F2;
            padding: 12px;
            margin-bottom: 16px;
            page-break-inside: avoid;
        }}

        .defect-header {{
            font-size: 11pt;
            font-weight: bold;
            color: #991B1B;
            margin-bottom: 8px;
            display: flex;
            align-items: center;
            gap: 6px;
        }}

        .defect-grid {{
            width: 100%;
            border-collapse: collapse;
            font-size: 8.5pt;
            background-color: #FFFFFF;
            border-radius: 4px;
            overflow: hidden;
            border: 1px solid #FCA5A5;
        }}

        .defect-grid td {{
            padding: 6px 10px;
            border: 1px solid #FEE2E2;
            vertical-align: top;
        }}

        .defect-label {{
            font-weight: bold;
            color: #7F1D1D;
            width: 25%;
            background-color: #FEF2F2;
        }}

        .evidence-box {{
            text-align: center;
            margin: 10px 0;
            background-color: #FFFFFF;
            padding: 8px;
            border-radius: 6px;
            border: 1px solid #E5E7EB;
        }}

        .evidence-img {{
            max-width: 95%;
            max-height: 240px;
            border-radius: 4px;
            border: 1px solid #D1D5DB;
        }}

        .evidence-caption {{
            font-size: 8pt;
            color: #6B7280;
            font-style: italic;
            margin-top: 5px;
        }}

        .summary-box {{
            background-color: #EEF2FF;
            border: 1px solid #C7D2FE;
            border-radius: 6px;
            padding: 12px;
            margin-top: 15px;
        }}

        .summary-title {{
            font-weight: bold;
            color: #3730A3;
            margin-bottom: 6px;
        }}
    </style>
</head>
<body>

    <div class="header-box">
        <div class="header-title">Relatório de Testes de Software — 4ª Bateria</div>
        <div class="header-subtitle">Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos) | Versão 4.0</div>
    </div>

    <table class="meta-table">
        <tr>
            <td class="meta-label">Sistema Avaliado:</td>
            <td class="meta-value"><strong>StudyTrack</strong> — Sistema de Gestão e Acompanhamento de Estudos</td>
        </tr>
        <tr>
            <td class="meta-label">Ambiente de Teste:</td>
            <td class="meta-value">Produção Web (https://studytrack-pds.vercel.app)</td>
        </tr>
        <tr>
            <td class="meta-label">Data da Execução:</td>
            <td class="meta-value">09 de novembro de 2026</td>
        </tr>
        <tr>
            <td class="meta-label">Avaliador / Autor:</td>
            <td class="meta-value">Gustavo de Almeida Sousa (8º Período — Engenharia de Software)</td>
        </tr>
        <tr>
            <td class="meta-label">Disciplina / Orientadora:</td>
            <td class="meta-value">Prática em Desenvolvimento de Software (PDS) — Profª. Dianne Dias Silva</td>
        </tr>
        <tr>
            <td class="meta-label">Instituição:</td>
            <td class="meta-value">Centro Universitário Alfredo Nasser (UNIFAN)</td>
        </tr>
    </table>

    <h2>1. Introdução e Objetivos</h2>
    <p>
        Este relatório formaliza a execução e os resultados obtidos na <strong>4ª Bateria de Testes</strong> do sistema <strong>StudyTrack</strong>, atendendo com rigor metodológico aos requisitos dos Blocos 3 e 4 das diretrizes da UNIFAN. O escopo abrangeu a avaliação da ergonomia em notebooks, o fluxo integrado de tarefas e cronômetro, e o reteste confirmatório das soluções de autenticação da versão v3.0.
    </p>

    <h2>2. Bloco 3: Especificação e Execução dos Testes</h2>
    <table class="cases-table">
        <thead>
            <tr>
                <th style="width: 14%;">ID / Req.</th>
                <th style="width: 25%;">Procedimentos</th>
                <th style="width: 25%;">Resultado Esperado</th>
                <th style="width: 24%;">Resultado Obtido</th>
                <th style="width: 12%; text-align: center;">Status</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>CT01</strong><br><small>RF-004<br>RF-005</small></td>
                <td>1. Cadastrar tarefa com meta de 2h.<br>2. Iniciar cronômetro vinculado.<br>3. Salvar sessão após 3 min.<br>4. Verificar status da tarefa.</td>
                <td>Registrar os 3 min no histórico e manter a tarefa ativa para novas sessões de estudo.</td>
                <td>Sistema marcou compulsoriamente a tarefa inteira de 2h como concluída com 2,5% do tempo.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT02</strong><br><small>RNF-004</small></td>
                <td>1. Acessar /tasks em notebook.<br>2. Verificar rolagem horizontal.<br>3. Rolar para visualizar botões.<br>4. Avaliar visibilidade do cabeçalho.</td>
                <td>Layout responsivo ajustado à tela sem gerar barra de rolagem horizontal forçada.</td>
                <td>Container ultrapassa a tela em 256px, criando rolagem forçada e ocultando títulos sob a barra lateral fixa.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT03</strong><br><small>RF-001<br>RNF-001</small></td>
                <td>1. Acessar /login.<br>2. Autenticar com conta ERS.<br>3. Validar código mestre 123456.</td>
                <td>Autenticação imediata sem bloqueio de ativação; código mestre funcional.</td>
                <td>Login realizado com sucesso imediato (status 200), token JWT gerado e dashboard acessível.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT04</strong><br><small>RF-001</small></td>
                <td>1. Acessar telas de cadastro e reset.<br>2. Clicar no botão do olho.<br>3. Testar alternância de máscara.</td>
                <td>Alternância ágil entre senha mascarada e texto legível em todos os campos.</td>
                <td>Alternadores funcionam perfeitamente nos formulários de Login, Cadastro e Redefinição.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
        </tbody>
    </table>

    <div style="page-break-before: always;"></div>

    <h2>3. Bloco 4: Registro e Classificação de Defeitos</h2>

    <!-- Defeito 01 -->
    <div class="defect-card">
        <div class="defect-header">🔴 Defeito ST4-DEF01: Conclusão compulsória de tarefa de 2h com sessão parcial de 3 min</div>
        <table class="defect-grid">
            <tr>
                <td class="defect-label">Requisito Violado:</td>
                <td>RF-004 (Gestão de Tarefas) e RF-005 (Controle de Sessões de Estudo)</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. Acessar a tela de Tarefas (<code>/tasks</code>).<br>
                    2. Cadastrar uma tarefa com estimativa de <strong>2 horas</strong> vinculada a uma matéria.<br>
                    3. Clicar no ícone de play para iniciar o cronômetro decrescente vinculado à tarefa.<br>
                    4. Estudar durante <strong>3 minutos</strong> e clicar em parar/salvar sessão.<br>
                    5. Observar a notificação na tela e o desaparecimento da tarefa da lista de pendências.
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>O sistema deve registrar a sessão parcial de 3 minutos no histórico, abater do esforço restante e manter a tarefa ativa para novas sessões, ou perguntar ao aluno se ele deseja concluir a tarefa.</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>O sistema exibe o alerta: <em>"Sessão salva e revisões agendadas (Tarefa marcada como concluída!)"</em> e marca a tarefa compulsoriamente como liquidada, impedindo novas sessões vinculadas.</td>
            </tr>
            <tr>
                <td class="defect-label">Severidade / Prioridade:</td>
                <td><strong>Severidade:</strong> Média | <strong>Prioridade:</strong> Média | <strong>Status:</strong> Aberto</td>
            </tr>
        </table>

        <div class="evidence-box">
            <img class="evidence-img" src="{img1_b64}" alt="Evidência DEF01">
            <div class="evidence-caption">Figura 1: Evidência do Defeito ST4-DEF01 — Tarefa de 2h finalizada compulsoriamente com apenas 3 min.</div>
        </div>
    </div>

    <!-- Defeito 02 -->
    <div class="defect-card">
        <div class="defect-header">🔴 Defeito ST4-DEF02: Rolagem horizontal forçada no notebook ocultando elementos sob o menu fixo</div>
        <table class="defect-grid">
            <tr>
                <td class="defect-label">Requisito Violado:</td>
                <td>RNF-004 (Usabilidade, Ergonomia Visual e Responsividade)</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. Acessar <code>https://studytrack-pds.vercel.app</code> em um computador portátil / notebook (1366x768 ou 1080p).<br>
                    2. Abrir a tela de Tarefas (<code>/tasks</code>) ou Painel (<code>/home</code>).<br>
                    3. Observar a presença da barra de rolagem horizontal inferior (<code>overflow-x</code>).<br>
                    4. Rolar para a direita para interagir com o botão <strong>+ Nova Tarefa</strong>.<br>
                    5. Notar que o cabeçalho e títulos deslizam para baixo da barra lateral fixa, ficando ocultos (<em>"enda de Tarefas"</em>).
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>O layout deve se ajustar a 100% da viewport visível do notebook sem transbordamento horizontal forçado.</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>O container do layout ultrapassa a tela em ~256px (<code>w-full</code> + <code>md:ml-64</code>), forçando uma rolagem contínua tipo gangorra e sobrepondo elementos sob o menu lateral fixo.</td>
            </tr>
            <tr>
                <td class="defect-label">Severidade / Prioridade:</td>
                <td><strong>Severidade:</strong> Média | <strong>Prioridade:</strong> Alta | <strong>Status:</strong> Aberto</td>
            </tr>
        </table>

        <div class="evidence-box">
            <img class="evidence-img" src="{img2_b64}" alt="Evidência DEF02">
            <div class="evidence-caption">Figura 2: Evidência do Defeito ST4-DEF02 — Barra de rolagem horizontal em notebook ocultando títulos sob a sidebar fixa.</div>
        </div>
    </div>

    <h2>4. Conclusão e Resumo Executivo</h2>
    <div class="summary-box">
        <div class="summary-title">Síntese dos Resultados da 4ª Bateria de Testes:</div>
        <ul style="margin: 0; padding-left: 20px;">
            <li><strong>Total de Casos de Teste Exercitados:</strong> 4</li>
            <li><strong>Casos Aprovados:</strong> 2 (50%) — Reteste do Login da ERS / Código Mestre e Visibilidade de Senha confirmados.</li>
            <li><strong>Casos Reprovados:</strong> 2 (50%) — Lógica de auto-conclusão de tarefas (ST4-DEF01) e transbordamento horizontal de layout em notebooks (ST4-DEF02).</li>
            <li><strong>Casos Bloqueados:</strong> 0 (0%) — Todos os fluxos autenticados foram acessíveis com fluidez.</li>
        </ul>
    </div>

</body>
</html>
"""

    weasyprint.HTML(string=html_content).write_pdf(PDF_PATH)
    print(f"✅ PDF gerado com sucesso em: {PDF_PATH}")

if __name__ == "__main__":
    generate_markdown()
    generate_docx()
    generate_pdf()

