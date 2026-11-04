# -*- coding: utf-8 -*-
import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
import weasyprint

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EVIDENCIAS_DIR = os.path.join(BASE_DIR, "evidencias")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_StudyTrack.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes StudyTrack V3.pdf")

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

def create_docx():
    doc = docx.Document()
    
    # Configurar margens
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)

    # Estilo padrão
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Arial'
    normal_style.font.size = Pt(10.5)
    normal_style.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)

    # Título Principal
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_title = p_title.add_run("Bateria de Testes de Software — PDS")
    run_title.font.size = Pt(22)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(0x31, 0x2E, 0x81) # Indigo 900

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = p_sub.add_run("3ª Bateria de Testes: Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)\nVersão 3.0 — Homologação Pós-Correções da v2.0")
    run_sub.font.size = Pt(12)
    run_sub.font.bold = True
    run_sub.font.color.rgb = RGBColor(0x4F, 0x46, 0xE5) # Indigo 600

    # Tabela de Metadados
    meta_table = doc.add_table(rows=6, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Sistema Avaliado:", "StudyTrack — Sistema de Gestão e Acompanhamento de Estudos"),
        ("Versão Homologada:", "3.0 (Ambiente Web / Produção)"),
        ("Data da Execução:", "04 de novembro de 2026"),
        ("Avaliador / Responsável:", "Gustavo de Almeida Sousa"),
        ("Orientadora / Disciplina:", "Profª. Dianne Dias Silva — Prática em Desenvolvimento de Software"),
        ("Instituição:", "Centro Universitário Alfredo Nasser (UNIFAN)")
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
        set_cell_margins(c0, 60, 60, 100, 100)
        set_cell_margins(c1, 60, 60, 100, 100)
    
    doc.add_paragraph() # Espaçamento

    # 1. APRESENTAÇÃO E OBJETIVO
    h1 = doc.add_paragraph()
    r = h1.add_run("1. APRESENTAÇÃO E OBJETIVOS")
    r.font.size = Pt(14)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x31, 0x2E, 0x81)

    doc.add_paragraph(
        "Este documento formaliza a execução e os resultados obtidos na 3ª Bateria de Testes de Software do sistema StudyTrack (Versão 3.0), atendendo com rigor metodológico às instruções estabelecidas para o Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos) da disciplina de PDS."
    )
    doc.add_paragraph(
        "O objetivo central consistiu em homologar o reteste dos 4 defeitos originais da 2ª bateria (DEF-01: política de senhas; DEF-02: ativação de conta por código de 6 dígitos; DEF-03: limite de 50 caracteres no nome da matéria; DEF-04: responsividade e acessibilidade dos botões do card), além de validar a robustez da aplicação em cenários de teste abrangentes cobrindo todos os Requisitos Funcionais (RF-001 a RF-009), Não Funcionais (RNF-001 a RNF-006) e Regras de Negócio (RN-001 a RN-004)."
    )

    # 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO
    h2 = doc.add_paragraph()
    r = h2.add_run("2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES")
    r.font.size = Pt(14)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x31, 0x2E, 0x81)

    doc.add_paragraph("Abaixo apresenta-se o quadro consolidado dos 13 casos de teste executados na versão 3.0:")

    # Tabela Resumo do Bloco 3
    t_summary = doc.add_table(rows=14, cols=5)
    t_summary.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["ID", "Requisito", "Título do Cenário de Teste", "Status Final", "Defeito"]
    col_widths = [Inches(0.8), Inches(1.1), Inches(3.2), Inches(1.1), Inches(0.8)]
    for j, h in enumerate(headers):
        cell = t_summary.rows[0].cells[j]
        cell.width = col_widths[j]
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(h)
        run.bold = True
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        set_cell_background(cell, "312E81")
        set_cell_margins(cell, 80, 80, 80, 80)

    rows_data = [
        ("CT-01", "RNF-001", "Reteste DEF-01: Política de Senhas Fortes e Confirmação no Cadastro", "Aprovado", "Resolvido"),
        ("CT-02", "RF-001", "Reteste DEF-02: Ativação Obrigatória por Código de 6 Dígitos via E-mail", "Aprovado", "Resolvido"),
        ("CT-03", "RF-002", "Reteste DEF-03: Restrição Estrita de 50 Caracteres no Nome da Matéria", "Aprovado", "Resolvido"),
        ("CT-04", "RF-002", "Reteste DEF-04: Card Responsivo com Ações Sempre Acessíveis", "Aprovado", "Resolvido"),
        ("CT-05", "RN-003", "Reteste DF03: Soft-Delete (is_archived = 1) em Matéria com Sessões", "Aprovado", "Resolvido"),
        ("CT-06", "RF-008", "Reteste DF06: Meta Semanal com Teto de 168h e Cálculo da Semana Corrente", "Aprovado", "Resolvido"),
        ("CT-07", "RF-005", "Reteste DF07: Duração Manual com Teto de 1440 min (24h) e Matérias Ativas", "Aprovado", "Resolvido"),
        ("CT-08", "RF-009", "Emissão de Comprovante em PDF com Histórico Zerado (0 horas)", "Reprovado", "DEF-01"),
        ("CT-09", "RF-002", "Validação de Unicidade de Matérias (Mesmo Nome e Cor)", "Reprovado", "DEF-02"),
        ("CT-10", "RF-003", "Validação de Unicidade no Título de Tarefas na Mesma Matéria", "Reprovado", "DEF-03"),
        ("CT-11", "RF-006", "Automação SRS (D+1, D+7, D+30) e Filtro de Revisões <= Hoje", "Aprovado", "—"),
        ("CT-12", "RNF-004", "Alternância de Modo Escuro / Modo Claro com Contraste Adequado", "Aprovado", "—"),
        ("CT-13", "RN-001", "Isolamento Multi-tenant e Proteção de Dados entre Usuários", "Aprovado", "—")
    ]

    for i, row_data in enumerate(rows_data):
        row = t_summary.rows[i+1]
        for j, val in enumerate(row_data):
            cell = row.cells[j]
            cell.width = col_widths[j]
            p = cell.paragraphs[0]
            if j in [0, 1, 3, 4]:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(val)
            if j == 3:
                run.bold = True
                if val == "Aprovado":
                    run.font.color.rgb = RGBColor(0x05, 0x96, 0x69) # Verde
                    set_cell_background(cell, "ECFDF5")
                else:
                    run.font.color.rgb = RGBColor(0xDC, 0x26, 0x26) # Vermelho
                    set_cell_background(cell, "FEF2F2")
            else:
                set_cell_background(cell, "F8FAFC" if i % 2 == 0 else "FFFFFF")
            set_cell_margins(cell, 60, 60, 80, 80)

    doc.add_paragraph()

    # 3. BLOCO 4: REGISTRO DE DEFEITOS
    h3 = doc.add_paragraph()
    r = h3.add_run("3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS")
    r.font.size = Pt(14)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x31, 0x2E, 0x81)

    doc.add_paragraph("Nesta 3ª Bateria foram identificadas 3 inconformidades nos fluxos de validação de dados e emissão de relatórios:")

    # Fichas dos defeitos
    defeitos = [
        {
            "id": "DEF-01",
            "req": "RF-009 (Exportação de Comprovante em PDF)",
            "titulo": "Emissão indevida de Comprovante de Horas Complementares em PDF com histórico zerado (0 horas e tabela vazia).",
            "passos": [
                "1. Autenticar no sistema com uma conta que não possua histórico de estudos (Tempo Total: 0h 0min).",
                "2. No Painel principal (/home), clicar no botão 'Gerar Comprovante (PDF)'.",
                "3. Abrir o arquivo PDF baixado e inspecionar o texto e a tabela de disciplinas."
            ],
            "esperado": "O sistema deve verificar se total_minutes > 0. Se for zero, exibir mensagem orientando o estudante e cancelar a emissão do documento.",
            "obtido": "O sistema emite uma declaração formal declarando que o aluno cumpriu '0 horas e 0 minutos', acompanhada de tabela vazia sem linhas de dados.",
            "sev": "Baixa",
            "prio": "Média",
            "status": "Aberto",
            "imgs": [
                ("evidencias/DEF01_dashboard_zerado_gerar_pdf.png", "Figura 1: Painel do usuário com 0 horas e botão Gerar Comprovante acionado."),
                ("evidencias/DEF01_pdf_comprovante_zerado.png", "Figura 2: Comprovante PDF emitido contendo 0 horas e tabela de matérias sem registros.")
            ]
        },
        {
            "id": "DEF-02",
            "req": "RF-002 (Gestão de Matérias) e RN-002 (Prevenção de Redundância)",
            "titulo": "Ausência de validação de duplicidade no cadastro de matérias permitindo disciplinas com mesmo nome e mesma cor.",
            "passos": [
                "1. Acessar a tela 'Matérias' (/subjects).",
                "2. Clicar em '+ Nova Matéria', preencher o nome 'Materia teste', selecionar cor e salvar.",
                "3. Clicar novamente em '+ Nova Matéria', preencher com o mesmo nome 'Materia teste' e mesma cor e salvar.",
                "4. Observar a grade de matérias ativas."
            ],
            "esperado": "O sistema deve validar a unicidade do nome por usuário e impedir a criação de matérias idênticas ativas.",
            "obtido": "O sistema permite o cadastro duplicado, gerando dois cartões idênticos ('Materia teste', ID 63 e ID 64) com a mesma cor, gerando ambiguidade na seleção.",
            "sev": "Média",
            "prio": "Alta",
            "status": "Aberto",
            "imgs": [
                ("evidencias/DEF02_materias_nomes_cores_duplicadas.png", "Figura 3: Grade de matérias exibindo duas disciplinas idênticas cadastradas.")
            ]
        },
        {
            "id": "DEF-03",
            "req": "RF-003 (Controle de Tarefas e Carga Horária)",
            "titulo": "Ausência de validação de duplicidade no título de tarefas vinculadas à mesma matéria na agenda.",
            "passos": [
                "1. Acessar a tela 'Tarefas' (/tasks).",
                "2. Clicar em 'Nova Tarefa', preencher título 'Tarefa teste' vinculada à matéria 'Materia teste' e salvar.",
                "3. Criar outra tarefa com o mesmo título 'Tarefa teste' vinculada à mesma matéria e mesmo prazo.",
                "4. Observar a lista 'Agenda de Tarefas'."
            ],
            "esperado": "O sistema deve alertar sobre a existência de tarefa com mesmo título para a matéria, evitando duplicação indistinguível.",
            "obtido": "O sistema permitiu o cadastro homônimo na agenda de tarefas, dificultando a seleção de qual tarefa está sendo cronometrada.",
            "sev": "Baixa",
            "prio": "Média",
            "status": "Aberto",
            "imgs": [
                ("evidencias/DEF03_tarefas_nomes_duplicados.png", "Figura 4: Agenda de tarefas listando dois itens homônimos na mesma matéria.")
            ]
        }
    ]

    for d in defeitos:
        p_def = doc.add_paragraph()
        r_def = p_def.add_run(f"Defeito: {d['id']} — {d['titulo']}")
        r_def.bold = True
        r_def.font.size = Pt(12)
        r_def.font.color.rgb = RGBColor(0xDC, 0x26, 0x26)

        p_info = doc.add_paragraph()
        p_info.add_run("Requisito Impactado: ").bold = True
        p_info.add_run(f"{d['req']}\n")
        p_info.add_run("Severidade: ").bold = True
        p_info.add_run(f"{d['sev']}  |  ")
        p_info.add_run("Prioridade: ").bold = True
        p_info.add_run(f"{d['prio']}  |  ")
        p_info.add_run("Status: ").bold = True
        p_info.add_run(f"{d['status']}\n")

        p_passos = doc.add_paragraph()
        p_passos.add_run("Passos para Reprodução:\n").bold = True
        for passo in d['passos']:
            p_passos.add_run(f"{passo}\n")

        p_res = doc.add_paragraph()
        p_res.add_run("Resultado Esperado: ").bold = True
        p_res.add_run(f"{d['esperado']}\n")
        p_res.add_run("Resultado Obtido: ").bold = True
        p_res.add_run(f"{d['obtido']}")

        for img_rel, legenda in d['imgs']:
            img_path = os.path.join(BASE_DIR, img_rel)
            if os.path.exists(img_path):
                p_img = doc.add_paragraph()
                p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                doc.add_picture(img_path, width=Inches(5.5))
                p_leg = doc.add_paragraph()
                p_leg.alignment = WD_ALIGN_PARAGRAPH.CENTER
                r_leg = p_leg.add_run(legenda)
                r_leg.font.size = Pt(9)
                r_leg.font.italic = True
                r_leg.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

        doc.add_paragraph() # separador

    # 4. CONCLUSÃO E BALANÇO
    h4 = doc.add_paragraph()
    r = h4.add_run("4. CONCLUSÃO E BALANÇO DE QUALIDADE")
    r.font.size = Pt(14)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x31, 0x2E, 0x81)

    doc.add_paragraph(
        "A 3ª Bateria de Testes consolidou o fechamento de 100% dos defeitos críticos das rodadas anteriores. O sistema apresentou 76,9% de aprovação global (10 casos em conformidade plena sobre 13 executados). As inconformidades residuais identificadas (DEF-01, DEF-02 e DEF-03) possuem impacto restrito a consistência de entradas de dados e regras de negócio secundárias, atestando alto nível de maturidade e confiabilidade arquitetural do StudyTrack."
    )

    doc.save(DOCX_PATH)
    print("DOCX gerado com sucesso:", DOCX_PATH)

def create_pdf():
    # Carregar imagens em base64 ou URLs absolutas para o WeasyPrint
    import base64

    def img_to_b64(rel_path):
        p = os.path.join(BASE_DIR, rel_path)
        if not os.path.exists(p): return ""
        mime = "image/png" if p.endswith(".png") else "image/jpeg"
        with open(p, "rb") as f:
            data = base64.b64encode(f.read()).decode("utf-8")
        return f"data:{mime};base64,{data}"

    img_def1_dash = img_to_b64("evidencias/DEF01_dashboard_zerado_gerar_pdf.png")
    img_def1_pdf = img_to_b64("evidencias/DEF01_pdf_comprovante_zerado.png")
    img_def2_mat = img_to_b64("evidencias/DEF02_materias_nomes_cores_duplicadas.png")
    img_def3_task = img_to_b64("evidencias/DEF03_tarefas_nomes_duplicados.png")

    html_content = f"""
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <title>Bateria de Testes StudyTrack V3.0</title>
        <style>
            @page {{
                size: A4;
                margin: 18mm 16mm 20mm 16mm;
                @bottom-right {{
                    content: "Página " counter(page) " de " counter(pages);
                    font-size: 8.5pt;
                    font-family: Arial, sans-serif;
                    color: #64748b;
                }}
                @bottom-left {{
                    content: "StudyTrack — 3ª Bateria de Testes de Software";
                    font-size: 8.5pt;
                    font-family: Arial, sans-serif;
                    color: #64748b;
                }}
            }}
            body {{
                font-family: Arial, Helvetica, sans-serif;
                font-size: 10pt;
                line-height: 1.5;
                color: #1e293b;
            }}
            .header-box {{
                text-align: center;
                border-bottom: 3px solid #4f46e5;
                padding-bottom: 12px;
                margin-bottom: 16px;
            }}
            .main-title {{
                font-size: 19pt;
                font-weight: bold;
                color: #1e1b4b;
                margin: 0;
            }}
            .sub-title {{
                font-size: 11pt;
                font-weight: bold;
                color: #4f46e5;
                margin-top: 4px;
            }}
            .meta-table {{
                width: 100%;
                border-collapse: collapse;
                margin-bottom: 18px;
                font-size: 9pt;
            }}
            .meta-table td {{
                padding: 5px 8px;
                border: 1px solid #e2e8f0;
            }}
            .meta-label {{
                font-weight: bold;
                background-color: #eef2ff;
                width: 28%;
                color: #312e81;
            }}
            .meta-val {{
                background-color: #f8fafc;
            }}
            h2 {{
                font-size: 12.5pt;
                color: #312e81;
                border-left: 4px solid #4f46e5;
                padding-left: 8px;
                margin-top: 18px;
                margin-bottom: 10px;
                text-transform: uppercase;
                letter-spacing: 0.5px;
            }}
            h3 {{
                font-size: 11pt;
                color: #1e293b;
                margin-top: 12px;
                margin-bottom: 6px;
            }}
            p {{
                margin-bottom: 8px;
                text-align: justify;
            }}
            table.data-table {{
                width: 100%;
                border-collapse: collapse;
                margin: 12px 0 16px 0;
                font-size: 8.5pt;
            }}
            table.data-table th, table.data-table td {{
                border: 1px solid #cbd5e1;
                padding: 6px 8px;
            }}
            table.data-table th {{
                background-color: #312e81;
                color: white;
                text-align: center;
                font-weight: bold;
            }}
            .badge-aprovado {{
                color: #047857;
                background-color: #d1fae5;
                font-weight: bold;
                padding: 2px 6px;
                border-radius: 4px;
                text-align: center;
                display: block;
            }}
            .badge-reprovado {{
                color: #b91c1c;
                background-color: #fee2e2;
                font-weight: bold;
                padding: 2px 6px;
                border-radius: 4px;
                text-align: center;
                display: block;
            }}
            .defect-card {{
                background-color: #ffffff;
                border: 1px solid #e2e8f0;
                border-left: 5px solid #ef4444;
                border-radius: 6px;
                padding: 12px 14px;
                margin-bottom: 16px;
                page-break-inside: avoid;
            }}
            .defect-header {{
                font-size: 11pt;
                font-weight: bold;
                color: #b91c1c;
                margin-bottom: 6px;
            }}
            .defect-tag {{
                font-size: 8pt;
                padding: 2px 6px;
                border-radius: 4px;
                background-color: #f1f5f9;
                color: #475569;
                display: inline-block;
                margin-right: 6px;
                margin-bottom: 6px;
            }}
            .evidence-img {{
                max-width: 95%;
                height: auto;
                display: block;
                margin: 8px auto;
                border: 1px solid #cbd5e1;
                border-radius: 6px;
                box-shadow: 0 2px 4px rgba(0,0,0,0.05);
            }}
            .img-caption {{
                font-size: 8pt;
                font-style: italic;
                color: #64748b;
                text-align: center;
                margin-bottom: 10px;
            }}
            .page-break {{
                page-break-before: always;
            }}
        </style>
    </head>
    <body>

        <div class="header-box">
            <h1 class="main-title">Bateria de Testes de Software — PDS</h1>
            <div class="sub-title">3ª Bateria de Testes: Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)<br>Versão 3.0 — Homologação Pós-Correções da v2.0</div>
        </div>

        <table class="meta-table">
            <tr>
                <td class="meta-label">Sistema Avaliado:</td>
                <td class="meta-val"><strong>StudyTrack</strong> — Sistema de Gestão e Acompanhamento de Estudos</td>
            </tr>
            <tr>
                <td class="meta-label">Versão Homologada:</td>
                <td class="meta-val">3.0 (Ambiente Web / Produção)</td>
            </tr>
            <tr>
                <td class="meta-label">Data da Execução:</td>
                <td class="meta-val">04 de novembro de 2026</td>
            </tr>
            <tr>
                <td class="meta-label">Avaliador / Responsável:</td>
                <td class="meta-val">Gustavo de Almeida Sousa</td>
            </tr>
            <tr>
                <td class="meta-label">Orientadora / Disciplina:</td>
                <td class="meta-val">Profª. Dianne Dias Silva — Prática em Desenvolvimento de Software</td>
            </tr>
            <tr>
                <td class="meta-label">Instituição:</td>
                <td class="meta-val">Centro Universitário Alfredo Nasser (UNIFAN)</td>
            </tr>
        </table>

        <h2>1. Apresentação e Objetivos</h2>
        <p>
            Este documento formaliza a execução e os resultados da <strong>3ª Bateria de Testes de Software do sistema StudyTrack (Versão 3.0)</strong>, orientada rigorosamente pelo regulamento pedagógico do PDS (Bloco 3 e Bloco 4).
        </p>
        <p>
            O escopo desta rodada envolve a <strong>homologação de fechamento</strong> dos defeitos identificados nas baterias anteriores (DEF-01 a DEF-04 próprios e DF03 a DF07 externos), combinada a uma <strong>avaliação de cobertura ampla</strong> sobre todos os requisitos funcionais (RF-001 a RF-009), não funcionais (RNF-001 a RNF-006) e regras contratuais (RN-001 a RN-004), rastreando a consistência dos fluxos críticos de estudos e emissão de documentos.
        </p>

        <h2>2. Bloco 3: Especificação e Execução de Testes</h2>
        <p>Foram executados 13 casos de teste formais, detalhados no quadro comparativo a seguir:</p>

        <table class="data-table">
            <thead>
                <tr>
                    <th style="width: 7%;">ID</th>
                    <th style="width: 13%;">Requisito</th>
                    <th>Título do Cenário de Teste</th>
                    <th style="width: 14%;">Status</th>
                    <th style="width: 12%;">Defeito</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td style="text-align: center;"><strong>CT-01</strong></td>
                    <td style="text-align: center;">RNF-001</td>
                    <td>Reteste DEF-01: Política de Senhas Fortes e Confirmação no Cadastro</td>
                    <td><span class="badge-aprovado">Aprovado</span></td>
                    <td style="text-align: center;">Resolvido</td>
                </tr>
                <tr>
                    <td style="text-align: center;"><strong>CT-02</strong></td>
                    <td style="text-align: center;">RF-001</td>
                    <td>Reteste DEF-02: Ativação Obrigatória de Conta por Código de 6 Dígitos via E-mail</td>
                    <td><span class="badge-aprovado">Aprovado</span></td>
                    <td style="text-align: center;">Resolvido</td>
                </tr>
                <tr>
                    <td style="text-align: center;"><strong>CT-03</strong></td>
                    <td style="text-align: center;">RF-002</td>
                    <td>Reteste DEF-03: Restrição Estrita de 50 Caracteres no Nome da Matéria</td>
                    <td><span class="badge-aprovado">Aprovado</span></td>
                    <td style="text-align: center;">Resolvido</td>
                </tr>
                <tr>
                    <td style="text-align: center;"><strong>CT-04</strong></td>
                    <td style="text-align: center;">RF-002</td>
                    <td>Reteste DEF-04: Card Responsivo com Ações (Editar/Excluir) Sempre Acessíveis</td>
                    <td><span class="badge-aprovado">Aprovado</span></td>
                    <td style="text-align: center;">Resolvido</td>
                </tr>
                <tr>
                    <td style="text-align: center;"><strong>CT-05</strong></td>
                    <td style="text-align: center;">RN-003</td>
                    <td>Reteste DF03: Preservação de Histórico via Soft-Delete (is_archived = 1) com Sessões</td>
                    <td><span class="badge-aprovado">Aprovado</span></td>
                    <td style="text-align: center;">Resolvido</td>
                </tr>
                <tr>
                    <td style="text-align: center;"><strong>CT-06</strong></td>
                    <td style="text-align: center;">RF-008</td>
                    <td>Reteste DF06: Meta Semanal com Teto de 168h e Cálculo Restrito à Semana Corrente</td>
                    <td><span class="badge-aprovado">Aprovado</span></td>
                    <td style="text-align: center;">Resolvido</td>
                </tr>
                <tr>
                    <td style="text-align: center;"><strong>CT-07</strong></td>
                    <td style="text-align: center;">RF-005</td>
                    <td>Reteste DF07: Duração de Sessão com Teto de 1440 min (24h) e Matérias Ativas</td>
                    <td><span class="badge-aprovado">Aprovado</span></td>
                    <td style="text-align: center;">Resolvido</td>
                </tr>
                <tr>
                    <td style="text-align: center;"><strong>CT-08</strong></td>
                    <td style="text-align: center;">RF-009</td>
                    <td>Emissão de Comprovante de Horas em PDF em Conta com Histórico Zerado (0 horas)</td>
                    <td><span class="badge-reprovado">Reprovado</span></td>
                    <td style="text-align: center;">DEF-01</td>
                </tr>
                <tr>
                    <td style="text-align: center;"><strong>CT-09</strong></td>
                    <td style="text-align: center;">RF-002</td>
                    <td>Validação de Unicidade de Matérias (Tentativa de Cadastrar Mesmo Nome e Cor)</td>
                    <td><span class="badge-reprovado">Reprovado</span></td>
                    <td style="text-align: center;">DEF-02</td>
                </tr>
                <tr>
                    <td style="text-align: center;"><strong>CT-10</strong></td>
                    <td style="text-align: center;">RF-003</td>
                    <td>Validação de Unicidade no Título de Tarefas Vinculadas à Mesma Matéria</td>
                    <td><span class="badge-reprovado">Reprovado</span></td>
                    <td style="text-align: center;">DEF-03</td>
                </tr>
                <tr>
                    <td style="text-align: center;"><strong>CT-11</strong></td>
                    <td style="text-align: center;">RF-006</td>
                    <td>Automação de Repetição Espaçada SRS (D+1, D+7, D+30) e Filtro de Revisões <= Hoje</td>
                    <td><span class="badge-aprovado">Aprovado</span></td>
                    <td style="text-align: center;">—</td>
                </tr>
                <tr>
                    <td style="text-align: center;"><strong>CT-12</strong></td>
                    <td style="text-align: center;">RNF-004</td>
                    <td>Alternância de Tema Modo Escuro / Modo Claro com Contraste e Legibilidade</td>
                    <td><span class="badge-aprovado">Aprovado</span></td>
                    <td style="text-align: center;">—</td>
                </tr>
                <tr>
                    <td style="text-align: center;"><strong>CT-13</strong></td>
                    <td style="text-align: center;">RN-001</td>
                    <td>Isolamento Multi-tenant e Proteção de Dados entre Usuários Distintos via JWT</td>
                    <td><span class="badge-aprovado">Aprovado</span></td>
                    <td style="text-align: center;">—</td>
                </tr>
            </tbody>
        </table>

        <div class="page-break"></div>

        <h2>3. Bloco 4: Registro e Classificação de Defeitos</h2>
        <p>A seguir constam as fichas formais dos 3 defeitos detectados na versão 3.0, instruídas com passos numerados de reprodução e evidências visuais:</p>

        <!-- DEF-01 -->
        <div class="defect-card">
            <div class="defect-header">DEF-01: Emissão indevida de Comprovante de Horas em PDF em conta com histórico zerado (0 horas e tabela vazia)</div>
            <div>
                <span class="defect-tag"><strong>Requisito:</strong> RF-009</span>
                <span class="defect-tag"><strong>Severidade:</strong> Baixa</span>
                <span class="defect-tag"><strong>Prioridade:</strong> Média</span>
                <span class="defect-tag"><strong>Status:</strong> Aberto</span>
            </div>
            <p><strong>Passos para Reprodução:</strong></p>
            <ol style="margin-top: 2px; padding-left: 20px;">
                <li>Autenticar no sistema com uma conta nova sem sessões registradas (Tempo Total: 0h 0min).</li>
                <li>No Painel principal (/home), acionar o botão "Gerar Comprovante (PDF)".</li>
                <li>Abrir o arquivo PDF baixado e inspecionar os dados textuais e tabulares.</li>
            </ol>
            <p><strong>Resultado Esperado:</strong> O sistema deve verificar se há horas cursadas (total_minutes > 0). Estando zerado, deve emitir um alerta na interface e bloquear o download de um documento em branco.</p>
            <p><strong>Resultado Obtido:</strong> O sistema gera e baixa uma declaração oficial afirmando que o aluno cumpriu "0 horas e 0 minutos", com a tabela de disciplinas totalmente vazia (apenas cabeçalho azul sem linhas).</p>
            
            <img class="evidence-img" src="{img_def1_dash}" alt="Dashboard zerado">
            <div class="img-caption">Figura 1: Painel inicial sem estudos registrados com botão Gerar Comprovante acionado.</div>

            <img class="evidence-img" src="{img_def1_pdf}" alt="PDF zerado">
            <div class="img-caption">Figura 2: Declaração de Horas Complementares gerada com 0 horas e tabela sem disciplinas.</div>
        </div>

        <div class="page-break"></div>

        <!-- DEF-02 -->
        <div class="defect-card">
            <div class="defect-header">DEF-02: Ausência de validação de unicidade de matérias permitindo disciplinas com mesmo nome e mesma cor</div>
            <div>
                <span class="defect-tag"><strong>Requisito:</strong> RF-002, RN-002</span>
                <span class="defect-tag"><strong>Severidade:</strong> Média</span>
                <span class="defect-tag"><strong>Prioridade:</strong> Alta</span>
                <span class="defect-tag"><strong>Status:</strong> Aberto</span>
            </div>
            <p><strong>Passos para Reprodução:</strong></p>
            <ol style="margin-top: 2px; padding-left: 20px;">
                <li>Acessar a tela "Matérias" (/subjects).</li>
                <li>Clicar em "+ Nova Matéria", digitar "Materia teste", selecionar cor e salvar.</li>
                <li>Clicar novamente em "+ Nova Matéria", redigitar "Materia teste", mesma cor e salvar.</li>
                <li>Observar a listagem na grade de matérias ativas.</li>
            </ol>
            <p><strong>Resultado Esperado:</strong> O sistema deve validar a unicidade do nome da disciplina por usuário, alertando que a matéria já existe e impedindo o cadastro duplicado.</p>
            <p><strong>Resultado Obtido:</strong> O sistema permite cadastrar disciplinas homônimas com a mesma cor (ID 63 e ID 64), gerando redundância e confusão na associação de tarefas e cronômetro.</p>

            <img class="evidence-img" src="{img_def2_mat}" alt="Matérias duplicadas">
            <div class="img-caption">Figura 3: Grade de matérias exibindo dois cartões idênticos com o mesmo nome e cor.</div>
        </div>

        <!-- DEF-03 -->
        <div class="defect-card">
            <div class="defect-header">DEF-03: Ausência de validação de duplicidade no título de tarefas vinculadas à mesma matéria na agenda</div>
            <div>
                <span class="defect-tag"><strong>Requisito:</strong> RF-003</span>
                <span class="defect-tag"><strong>Severidade:</strong> Baixa</span>
                <span class="defect-tag"><strong>Prioridade:</strong> Média</span>
                <span class="defect-tag"><strong>Status:</strong> Aberto</span>
            </div>
            <p><strong>Passos para Reprodução:</strong></p>
            <ol style="margin-top: 2px; padding-left: 20px;">
                <li>Acessar a tela "Tarefas" (/tasks).</li>
                <li>Clicar em "Nova Tarefa", preencher título "Tarefa teste", vincular à "Materia teste" e salvar.</li>
                <li>Criar outra tarefa com o mesmo título "Tarefa teste" vinculada à mesma disciplina e mesmo prazo.</li>
                <li>Observar a listagem de tarefas pendentes.</li>
            </ol>
            <p><strong>Resultado Esperado:</strong> O sistema deve alertar o usuário quando houver tarefa com título idêntico pendente na mesma matéria, prevenindo duplicidade na agenda.</p>
            <p><strong>Resultado Obtido:</strong> O sistema salva ambas as tarefas homônimas, gerando duplicidade visual e dificultando a distinção no cronômetro.</p>

            <img class="evidence-img" src="{img_def3_task}" alt="Tarefas duplicadas">
            <div class="img-caption">Figura 4: Agenda de tarefas exibindo dois itens com títulos idênticos para a mesma disciplina.</div>
        </div>

        <h2>4. Conclusão e Indicadores de Qualidade</h2>
        <p>
            A 3ª Bateria de Testes confirmou a eficácia total das correções aplicadas sobre as falhas críticas da v2.0 (100% dos defeitos anteriores resolvidos).
            A taxa de conformidade nesta rodada alcançou <strong>76,9% (10 casos Aprovados em 13 executados)</strong>. As três inconformidades detectadas nesta rodada (DEF-01, DEF-02 e DEF-03) representam regras de refinamento de interface e validações de unicidade, que podem ser facilmente sanadas na próxima sprint de engenharia.
        </p>

    </body>
    </html>
    """

    weasyprint.HTML(string=html_content).write_pdf(PDF_PATH)
    print("PDF gerado com sucesso:", PDF_PATH)

if __name__ == "__main__":
    create_docx()
    create_pdf()
