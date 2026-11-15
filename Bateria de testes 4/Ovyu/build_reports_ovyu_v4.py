# -*- coding: utf-8 -*-
"""
Script de Geração dos Relatórios da 4ª Bateria de Testes do Ovyu (v4.0)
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
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Ovyu.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Ovyu.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes Ovyu V4.pdf")

# Imagens de evidências
IMG_DEF01 = os.path.join(EVIDENCIAS_DIR, "DEF01_historico_agendamentos_futuros_2031_desordenados.png")
IMG_DEF02 = os.path.join(EVIDENCIAS_DIR, "DEF02_sintoma_incoerente_dor_ombro_desconforto_respiratorio_dor10.png")
IMG_DEF03 = os.path.join(EVIDENCIAS_DIR, "DEF03_exame_data_astronomica_2031_nome_uma_letra.png")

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
**Sistema Avaliado:** Ovyu — Centralização e Gestão Pessoal de Informações de Saúde  
**Versão Avaliada:** 4.0 (Aplicativo Android Nativo — Jetpack Compose / Room SQLite)  
**Data da Execução:** 09 de novembro de 2026  
**Autor do Sistema Avaliado:** Gabriel Ribeiro Miranda Fagundes  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Orientadora:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  

---

## 1. Caracterização do Sistema e Metodologia

O **Ovyu** é uma aplicação móvel em Android voltada ao paciente, concebida para centralizar prontuários médicos pessoais, agendamentos de consultas, resultados de exames laboratoriais, medicamentos em uso e registros diários de sintomas, com persistência local em SQLite (Room).

### Objetivos da 4ª Bateria:
1. **Auditoria de Prontuário e Histórico Médico:** Avaliar a consistência cronológica e semântica da tela de Histórico Unificado do paciente frente a registros passados e futuros.
2. **Avaliação Semântica e Segurança Clínica de Sintomas:** Testar a integridade da taxonomia de sintomas e a existência de alertas preventivos frente a quadros álgicos graves (dor severa 10/10 com sintomas respiratórios).
3. **Consistência e Sanitização de Entrada em Exames:** Verificar limites temporais e regras de tamanho mínimo em agendamentos de exames.
4. **Confirmação de Retestes Anteriores:** Assegurar a permanência das correções de consultas retroativas.

---

## 2. Bloco 3: Especificação e Execução dos Testes

| ID | Requisito | Cenário / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-014<br>RNF-004 | 1. Acessar tela de Histórico.<br>2. Ler subtítulo (*"do mais recente ao mais antigo"*).<br>3. Avaliar ordenação dos itens. | Listar exclusivamente eventos passados em ordem decrescente, mantendo exames futuros em aba própria. | O topo do Histórico é ocupado por exames futuros de 2031 e 2026, desordenando o prontuário clínico. | **Reprovado** | **DEF-01** |
| **CT-02** | RF-012<br>RNF-003 | 1. Registrar sintoma "dor no ombro".<br>2. Associar a "Desconforto respiratório".<br>3. Atribuir dor máxima 10/10. | Disponibilizar categoria ortopédica/muscular e emitir aviso de emergência médica (SAMU 192) para dor 10/10 com falta de ar. | Sistema aceita categorização incongruente e não emite alerta de emergência médica frente a quadro crítico 10/10. | **Reprovado** | **DEF-02** |
| **CT-03** | RF-008<br>RNF-004 | 1. Agendar exame para o ano 2031.<br>2. Cadastrar exame com nome de apenas uma letra ("q"). | Impor limite temporal razoável (máx 1 ano) e minLength no nome do exame (mín 2 a 3 caracteres). | Sistema permitiu agendamento para daqui a 5 anos (2031) e aceitou nome de exame com apenas 1 caractere ("q"). | **Reprovado** | **DEF-03** |
| **CT-04** | RF-006<br>UC-04 | 1. Acessar Consultas > Nova consulta.<br>2. Tentar selecionar data retroativa no passado. | Bloquear seleção de datas passadas para consultas agendadas. | Sistema bloqueia com sucesso datas retroativas para novos agendamentos de consulta. | **Aprovado** | *Reteste Concluído com Sucesso* |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (DEF-01)
* **Título:** Histórico de saúde desordenado exibindo agendamentos futuros de 2031 no topo de registros clínicos passados.
* **Passos para Reprodução:**
  1. Abrir o aplicativo Ovyu e tocar no ícone de **Histórico** na barra inferior de navegação.
  2. Observar a descrição no cabeçalho: *"Tudo o que você registrou, do mais recente ao mais antigo"*.
  3. Notar os itens listados na aba "Tudo".
* **Resultado Esperado:** O prontuário histórico deve listar eventos clínicos já ocorridos em ordem cronológica decrescente. Compromissos e exames futuros devem pertencer exclusivamente à aba de agendamentos pendentes.
* **Resultado Obtido:** O aplicativo posiciona no topo do Histórico um exame agendado para **26/11/2031** (daqui a 5 anos!) e outro para **12/11/2026**, exibindo-os antes dos sintomas reais registrados na data de hoje (`09/11/2026`).
* **Impacto:** Subverte a lógica médica de prontuário, desorienta o paciente e confunde a linha do tempo do histórico de saúde.
* **Evidência:** `evidencias/DEF01_historico_agendamentos_futuros_2031_desordenados.png`
* **Severidade:** Média | **Prioridade:** Alta | **Status:** Aberto.

---

### 🔴 Defeito 02 (DEF-02)
* **Título:** Incoerência taxonômica no registro de sintomas e ausência de alerta de emergência médica para dor máxima 10/10 com desconforto respiratório.
* **Passos para Reprodução:**
  1. Tocar em **Sintomas > Registrar** na tela inicial.
  2. Informar uma queixa musculoesquelética no título ("dor no ombro").
  3. Selecionar na categoria/sintoma associado a opção "Desconforto respiratório".
  4. Atribuir a intensidade de dor máxima na escala analógica visual (**10/10**).
  5. Salvar o registro e conferir o card gerado.
* **Resultado Esperado:** O aplicativo deve oferecer taxonomia clínica adequada para dores musculoesqueléticas/ortopédicas e, ao identificar um relato de dor extrema (10/10) combinada a desconforto respiratório (potencial emergência cardiorrespiratória), emitir alerta visual orientando a busca imediata de atendimento de emergência (SAMU 192).
* **Resultado Obtido:** O sistema permite a associação incoerente ("dor no ombro" com "Desconforto respiratório") e registra dor severa 10/10 de forma fria e passiva, sem qualquer recomendação ou aviso de risco de vida ao usuário.
* **Impacto:** Risco clínico ao paciente por negligência de protocolos de triagem básica de urgência em aplicativos de saúde (*m-Health*).
* **Evidência:** `evidencias/DEF02_sintoma_incoerente_dor_ombro_desconforto_respiratorio_dor10.png`
* **Severidade:** Média | **Prioridade:** Média | **Status:** Aberto.

---

### 🔴 Defeito 03 (DEF-03)
* **Título:** Ausência de validação de limite temporal e tamanho mínimo permitindo agendamento para 2031 e exame com nome de apenas uma letra ("q").
* **Passos para Reprodução:**
  1. Abrir a seção **Exames** e tocar em **+ Novo exame**.
  2. No campo Nome, preencher com "hemograma 34" e definir a data de agendamento para **26/11/2031** (5 anos no futuro). Salvar.
  3. Abrir novo formulário, definir situação como Realizado e no nome preencher apenas com a letra **"q"**. Salvar.
  4. Observar a listagem de exames.
* **Resultado Esperado:** O sistema deve aplicar regras de validação de sanidade: rejeitar agendamentos com antecedência astronômica desarrazoada (impondo teto de até 1 ano) e exigir tamanho mínimo de nome (`minLength` de pelo menos 2 a 3 caracteres).
* **Resultado Obtido:** O aplicativo salvou sem restrições um agendamento para 2031 e aceitou o nome de exame "q", poluindo a base de dados do paciente com registros sem sentido.
* **Impacto:** Degradação da qualidade dos dados e ausência de sanitização básica de formulários no mobile.
* **Evidência:** `evidencias/DEF03_exame_data_astronomica_2031_nome_uma_letra.png`
* **Severidade:** Média | **Prioridade:** Média | **Status:** Aberto.

---

## 4. Quadro Resumo da 4ª Bateria

* **Total de Casos de Teste Executados:** 4
* **Casos Aprovados:** 1 (25%) — Reteste de consultas retroativas aprovado.
* **Casos Reprovados:** 3 (75%) — DEF-01 (Histórico desordenado), DEF-02 (Incoerência clínica e falta de alerta 10/10) e DEF-03 (Exame em 2031 e nome "q").
* **Casos Bloqueados:** 0 (0%)
"""
    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"✅ Markdown gerado em: {MD_PATH}")

def generate_docx():
    doc = docx.Document()
    
    # Configuração de Margens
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
    run_title.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A) # Slate 900

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = p_sub.add_run("Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)\nSistema Ovyu — Versão 4.0 (App v1.1)")
    run_sub.font.size = Pt(12)
    run_sub.font.bold = True
    run_sub.font.color.rgb = RGBColor(0x25, 0x63, 0xEB) # Blue 600

    # Metadados
    meta_table = doc.add_table(rows=6, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Sistema Avaliado:", "Ovyu — Centralização e Gestão Pessoal de Informações de Saúde"),
        ("Versão do Sistema:", "4.0 (Aplicativo Android Nativo — Jetpack Compose / Room SQLite)"),
        ("Data da Execução:", "09 de novembro de 2026"),
        ("Autor do Sistema:", "Gabriel Ribeiro Miranda Fagundes"),
        ("Avaliador / Autor do Laudo:", "Gustavo de Almeida Sousa (8º Período — Engenharia de Software)"),
        ("Instituição / Disciplina:", "UNIFAN — Prática em Desenvolvimento de Software (Profª. Dianne Dias)")
    ]
    for i, (k, v) in enumerate(meta_data):
        row = meta_table.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.2)
        c1.width = Inches(4.6)
        c0.paragraphs[0].add_run(k).bold = True
        c1.paragraphs[0].add_run(v)
        set_cell_background(c0, "F0F9FF")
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
        "Este documento formaliza os resultados da 4ª Bateria de Testes do aplicativo móvel Ovyu. A avaliação teve como escopo a integridade cronológica da linha do tempo do paciente (Histórico), a semântica clínica e protocolos de alerta na escala de dor e sintomas (m-Health), e a higienização de dados e consistência temporal nos agendamentos de exames laboratoriais."
    )

    # 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO
    h2 = doc.add_paragraph()
    r = h2.add_run("2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DOS TESTES")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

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
        set_cell_background(cell, "0F172A")
        set_cell_margins(cell, 60, 60, 80, 80)

    ct_data = [
        ("CT-01\n(RF-014, RNF-004)", "Avaliar ordenação da tela Histórico.", "Listar eventos passados em ordem decrescente.", "Exames futuros de 2031 aparecem no topo do Histórico.", "Reprovado"),
        ("CT-02\n(RF-012, RNF-003)", "Registrar dor no ombro com falta de ar e dor 10/10.", "Fornecer categoria muscular e alerta de emergência médica.", "Aceita incoerência e não emite alerta de emergência médica.", "Reprovado"),
        ("CT-03\n(RF-008, RNF-004)", "Agendar exame para 2031 e nome com 1 letra ('q').", "Recusar data irreal e exigir minLength no nome do exame.", "Salva exame em 2031 e aceita nome de exame com 1 letra.", "Reprovado"),
        ("CT-04\n(RF-006, UC-04)", "Reteste: Agendamento de consulta no passado.", "Bloquear datas retroativas no calendário de agendamento.", "Sistema bloqueia adequadamente datas retroativas.", "Aprovado"),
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
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    # DEF-01
    p_def1 = doc.add_paragraph()
    r = p_def1.add_run("🔴 Registro de Defeito: DEF-01")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    def1_details = [
        ("Título:", "Histórico de saúde desordenado exibindo agendamentos futuros de 2031 no topo de registros passados."),
        ("Passos para Reprodução:", "1. Abrir o app Ovyu e tocar em Histórico na barra inferior.\n2. Notar subtítulo: 'Tudo o que você registrou, do mais recente ao mais antigo'.\n3. Observar itens da aba 'Tudo'."),
        ("Resultado Esperado:", "O histórico deve exibir eventos passados em ordem cronológica decrescente, mantendo compromissos futuros segregados."),
        ("Resultado Obtido:", "O topo do Histórico é ocupado por exames futuros de 2031 e 2026, quebrando a ordem do prontuário."),
        ("Severidade:", "Média"),
        ("Prioridade:", "Alta"),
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
        doc.add_picture(IMG_DEF01, width=Inches(3.0))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figura 1: Evidência do Defeito DEF-01 — Histórico exibindo exame de 2031 no topo de registros passados.")
        r_cap.font.size = Pt(9)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    doc.add_paragraph()

    # DEF-02
    p_def2 = doc.add_paragraph()
    r = p_def2.add_run("🔴 Registro de Defeito: DEF-02")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    def2_details = [
        ("Título:", "Incoerência taxonômica no registro de sintomas e ausência de alerta de emergência médica para dor 10/10 com desconforto respiratório."),
        ("Passos para Reprodução:", "1. Tocar em Sintomas > Registrar.\n2. Informar título 'dor no ombro'.\n3. Selecionar sintoma 'Desconforto respiratório'.\n4. Informar nível de dor máxima 10/10.\n5. Salvar."),
        ("Resultado Esperado:", "O app deve disponibilizar categorização anatômica adequada e orientar busca imediata de pronto-socorro para dor 10/10 com dispneia."),
        ("Resultado Obtido:", "O sistema aceita a combinação sem restrição e não exibe nenhum aviso preventivo de emergência."),
        ("Severidade:", "Média"),
        ("Prioridade:", "Média"),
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
        doc.add_picture(IMG_DEF02, width=Inches(3.0))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figura 2: Evidência do Defeito DEF-02 — Sintoma de dor no ombro com desconforto respiratório e dor 10/10 sem alerta clínico.")
        r_cap.font.size = Pt(9)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    doc.add_paragraph()

    # DEF-03
    p_def3 = doc.add_paragraph()
    r = p_def3.add_run("🔴 Registro de Defeito: DEF-03")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    def3_details = [
        ("Título:", "Ausência de validação de limite temporal e tamanho mínimo permitindo agendamento para 2031 e exame com nome de apenas uma letra ('q')."),
        ("Passos para Reprodução:", "1. Abrir Exames > Novo exame.\n2. Agendar 'hemograma 34' para data futura irreal (26/11/2031) e salvar.\n3. Criar exame realizado preenchendo o nome apenas com a letra 'q' e salvar.\n4. Observar listagem."),
        ("Resultado Esperado:", "O formulário deve barrar agendamentos com anos arbitrários distantes (teto de 1 ano) e exigir minLength no nome."),
        ("Resultado Obtido:", "O sistema cadastrou sem bloqueio o exame para o ano 2031 e o exame de nome unicaractere 'q'."),
        ("Severidade:", "Média"),
        ("Prioridade:", "Média"),
        ("Status:", "Aberto")
    ]
    for label, val in def3_details:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.2)
        p.add_run(label + " ").bold = True
        p.add_run(val)

    if os.path.exists(IMG_DEF03):
        doc.add_paragraph()
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        doc.add_picture(IMG_DEF03, width=Inches(3.0))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figura 3: Evidência do Defeito DEF-03 — Exame agendado para 2031 e exame realizado com nome 'q'.")
        r_cap.font.size = Pt(9)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    # 4. CONCLUSÃO
    doc.add_paragraph()
    h4 = doc.add_paragraph()
    r = h4.add_run("4. CONCLUSÃO E RECOMENDAÇÕES")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    doc.add_paragraph(
        "A 4ª Bateria de Testes do Ovyu apontou que, embora o aplicativo apresente estabilidade técnica e retenha correções anteriores em consultas, subsistem falhas relevantes de arquitetura de informação no Histórico, fragilidade nas validações de formulário de exames e ausência de protocolos de segurança clínica e triagem em sintomas agudos severos."
    )

    doc.save(DOCX_PATH)
    print(f"✅ DOCX gerado em: {DOCX_PATH}")

def generate_pdf():
    img1_b64 = get_base64_image(IMG_DEF01)
    img2_b64 = get_base64_image(IMG_DEF02)
    img3_b64 = get_base64_image(IMG_DEF03)

    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Relatório de Testes de Software — 4ª Bateria Ovyu</title>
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
                content: "Ovyu v4.0 — 4ª Bateria de Testes de Software (UNIFAN)";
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
            border-bottom: 2.5px solid #2563EB;
            padding-bottom: 12px;
            margin-bottom: 16px;
        }}

        .header-title {{
            font-size: 18pt;
            font-weight: bold;
            color: #0F172A;
            margin: 0 0 4px 0;
            letter-spacing: 0.5px;
        }}

        .header-subtitle {{
            font-size: 11pt;
            font-weight: bold;
            color: #2563EB;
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
            background-color: #F0F9FF;
            font-weight: bold;
            color: #0369A1;
            width: 28%;
        }}

        .meta-value {{
            background-color: #F8FAFC;
            color: #1F2937;
        }}

        h2 {{
            font-size: 12pt;
            font-weight: bold;
            color: #0F172A;
            border-left: 4px solid #2563EB;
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
            background-color: #0F172A;
            color: #FFFFFF;
            padding: 7px 6px;
            font-weight: bold;
            text-align: left;
            border: 1px solid #0F172A;
        }}

        .cases-table td {{
            padding: 6px;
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
            max-width: 50%;
            max-height: 280px;
            border-radius: 6px;
            border: 1px solid #D1D5DB;
        }}

        .evidence-caption {{
            font-size: 8pt;
            color: #6B7280;
            font-style: italic;
            margin-top: 5px;
        }}

        .summary-box {{
            background-color: #F0F9FF;
            border: 1px solid #BAE6FD;
            border-radius: 6px;
            padding: 12px;
            margin-top: 15px;
        }}

        .summary-title {{
            font-weight: bold;
            color: #0369A1;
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
            <td class="meta-value"><strong>Ovyu</strong> — Centralização e Gestão Pessoal de Informações de Saúde</td>
        </tr>
        <tr>
            <td class="meta-label">Ambiente de Teste:</td>
            <td class="meta-value">Aplicativo Android Nativo (Kotlin / Jetpack Compose / Room SQLite)</td>
        </tr>
        <tr>
            <td class="meta-label">Data da Execução:</td>
            <td class="meta-value">09 de novembro de 2026</td>
        </tr>
        <tr>
            <td class="meta-label">Autor do Sistema:</td>
            <td class="meta-value">Gabriel Ribeiro Miranda Fagundes</td>
        </tr>
        <tr>
            <td class="meta-label">Avaliador / Autor do Laudo:</td>
            <td class="meta-value">Gustavo de Almeida Sousa (8º Período — Engenharia de Software)</td>
        </tr>
        <tr>
            <td class="meta-label">Instituição / Disciplina:</td>
            <td class="meta-value">Centro Universitário Alfredo Nasser (UNIFAN) — PDS / Profª. Dianne Dias</td>
        </tr>
    </table>

    <h2>1. Introdução e Metodologia</h2>
    <p>
        Este laudo técnico documenta a execução e as não-conformidades identificadas na <strong>4ª Bateria de Testes</strong> do aplicativo móvel <strong>Ovyu</strong>. A avaliação seguiu estritamente as diretrizes acadêmicas dos Blocos 3 e 4 da UNIFAN, com foco em arquitetura de informação médica no Histórico, protocolos de segurança clínica frente a relatos de dor severa e higienização cadastral em exames.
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
                <td><strong>CT-01</strong><br><small>RF-014<br>RNF-004</small></td>
                <td>1. Acessar tela de Histórico.<br>2. Ler subtítulo da tela.<br>3. Observar ordem dos cards na aba Tudo.</td>
                <td>Listar eventos passados em ordem decrescente, mantendo compromissos futuros segregados.</td>
                <td>Exame futuro de 2031 e de 2026 aparecem no topo do Histórico antes de sintomas passados.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-02</strong><br><small>RF-012<br>RNF-003</small></td>
                <td>1. Registrar "dor no ombro".<br>2. Associar a "Desconforto respiratório".<br>3. Atribuir nível de dor máxima 10/10.</td>
                <td>Oferecer categoria muscular e emitir alerta de emergência médica (SAMU 192) para dor 10/10 com dispneia.</td>
                <td>Sistema aceita categorização incongruente e não exibe nenhum alerta de emergência médica.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-03</strong><br><small>RF-008<br>RNF-004</small></td>
                <td>1. Agendar exame para 26/11/2031.<br>2. Cadastrar exame com nome "q".<br>3. Salvar ambos.</td>
                <td>Impor teto razoável para agendamentos (máx 1 ano) e minLength no nome do exame.</td>
                <td>Permitiu agendamento para 2031 e cadastrou exame com nome de apenas uma letra ("q").</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-04</strong><br><small>RF-006<br>UC-04</small></td>
                <td>1. Consultas > Nova consulta.<br>2. Tentar selecionar data passada com situação Agendado.</td>
                <td>Bloquear seleção de datas retroativas no calendário de agendamento de consultas.</td>
                <td>Sistema bloqueia adequadamente a seleção de datas no passado para agendamento.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
        </tbody>
    </table>

    <div style="page-break-before: always;"></div>

    <h2>3. Bloco 4: Registro e Classificação de Defeitos</h2>

    <!-- Defeito 01 -->
    <div class="defect-card">
        <div class="defect-header">🔴 Defeito DEF-01: Histórico de saúde desordenado exibindo agendamentos futuros de 2031 no topo</div>
        <table class="defect-grid">
            <tr>
                <td class="defect-label">Requisito Violado:</td>
                <td>RF-014 (Histórico Clínico do Paciente) e RNF-004 (Ergonomia e Usabilidade)</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. Abrir o aplicativo Ovyu e tocar no ícone de <strong>Histórico</strong> na barra inferior.<br>
                    2. Ler a descrição no cabeçalho: <em>"Tudo o que você registrou, do mais recente ao mais antigo"</em>.<br>
                    3. Observar a ordem dos eventos na listagem geral (aba "Tudo").
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>O prontuário histórico deve apresentar registros clínicos passados em ordem cronológica decrescente. Exames futuros agendados não podem encabeçar o histórico de eventos já ocorridos.</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>O sistema posiciona no topo da lista um exame agendado para <strong>26/11/2031</strong> e outro para <strong>12/11/2026</strong>, sobrepondo-se aos sintomas registrados na data presente (09/11/2026).</td>
            </tr>
            <tr>
                <td class="defect-label">Severidade / Prioridade:</td>
                <td><strong>Severidade:</strong> Média | <strong>Prioridade:</strong> Alta | <strong>Status:</strong> Aberto</td>
            </tr>
        </table>

        <div class="evidence-box">
            <img class="evidence-img" src="{img1_b64}" alt="Evidência DEF01">
            <div class="evidence-caption">Figura 1: Evidência do Defeito DEF-01 — Histórico exibindo exames futuros de 2031 no topo da linha do tempo.</div>
        </div>
    </div>

    <!-- Defeito 02 -->
    <div class="defect-card">
        <div class="defect-header">🔴 Defeito DEF-02: Incoerência taxonômica em sintomas e ausência de alerta de emergência médica (dor 10/10)</div>
        <table class="defect-grid">
            <tr>
                <td class="defect-label">Requisito Violado:</td>
                <td>RF-012 (Registro de Sintomas) e RNF-003 (Segurança e Orientação ao Paciente)</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. Acessar a tela inicial e tocar em <strong>Sintomas > Registrar</strong>.<br>
                    2. Preencher a queixa principal como "dor no ombro".<br>
                    3. Selecionar o sintoma associado "Desconforto respiratório".<br>
                    4. Atribuir a intensidade de dor máxima na escala analógica visual (<strong>10/10</strong>).<br>
                    5. Tocar em salvar e consultar o registro no Histórico.
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>O aplicativo deve dispor de categorização musculoesquelética adequada e, ao registrar dor máxima 10/10 com desconforto respiratório, emitir aviso de emergência médica recomendando atendimento imediato (SAMU 192).</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>O sistema aceita a associação sem taxonomia ortopédica e persiste quadro álgico crítico 10/10 de forma passiva, sem qualquer alerta ou orientação de socorro.</td>
            </tr>
            <tr>
                <td class="defect-label">Severidade / Prioridade:</td>
                <td><strong>Severidade:</strong> Média | <strong>Prioridade:</strong> Média | <strong>Status:</strong> Aberto</td>
            </tr>
        </table>

        <div class="evidence-box">
            <img class="evidence-img" src="{img2_b64}" alt="Evidência DEF02">
            <div class="evidence-caption">Figura 2: Evidência do Defeito DEF-02 — Sintoma com dor 10/10 e desconforto respiratório sem orientação de urgência.</div>
        </div>
    </div>

    <!-- Defeito 03 -->
    <div class="defect-card">
        <div class="defect-header">🔴 Defeito DEF-03: Agendamento de exame para 2031 e aceite de nome com apenas uma letra ("q")</div>
        <table class="defect-grid">
            <tr>
                <td class="defect-label">Requisito Violado:</td>
                <td>RF-008 (Gestão de Exames) e RNF-004 (Prevenção de Erros de Entrada)</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. Abrir a seção <strong>Exames</strong> e tocar em <strong>+ Novo exame</strong>.<br>
                    2. Preencher "hemograma 34", selecionar situação Agendado e definir a data para <strong>26/11/2031</strong>. Salvar.<br>
                    3. Cadastrar outro exame com situação Realizado informando no nome apenas o caractere <strong>"q"</strong>. Salvar.<br>
                    4. Observar a tela de Exames.
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>O sistema deve impor limite temporal futuro razoável (ex.: máx 1 ano) e exigir tamanho mínimo de caracteres (mínimo 2 a 3 letras no nome).</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>O aplicativo salva com sucesso agendamento para daqui a 5 anos e cadastra exame com o nome espúrio de apenas uma letra ("q").</td>
            </tr>
            <tr>
                <td class="defect-label">Severidade / Prioridade:</td>
                <td><strong>Severidade:</strong> Média | <strong>Prioridade:</strong> Média | <strong>Status:</strong> Aberto</td>
            </tr>
        </table>

        <div class="evidence-box">
            <img class="evidence-img" src="{img3_b64}" alt="Evidência DEF03">
            <div class="evidence-caption">Figura 3: Evidência do Defeito DEF-03 — Exame agendado para 2031 e exame realizado cadastrado como "q".</div>
        </div>
    </div>

    <h2>4. Conclusão e Resumo Executivo</h2>
    <div class="summary-box">
        <div class="summary-title">Quadro Estatístico da 4ª Bateria de Testes (Ovyu):</div>
        <ul style="margin: 0; padding-left: 20px;">
            <li><strong>Total de Casos de Teste Executados:</strong> 4</li>
            <li><strong>Casos Aprovados:</strong> 1 (25%) — Reteste do bloqueio de consultas agendadas no passado validado.</li>
            <li><strong>Casos Reprovados:</strong> 3 (75%) — DEF-01 (Histórico desordenado com 2031), DEF-02 (Incoerência clínica / falta de alerta 10/10) e DEF-03 (Exame em 2031 e nome 'q').</li>
            <li><strong>Casos Bloqueados:</strong> 0 (0%) — Todos os módulos do aplicativo foram plenamente acessíveis.</li>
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

