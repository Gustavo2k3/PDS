# -*- coding: utf-8 -*-
"""
Script de Geração dos Relatórios da 5ª Bateria de Testes do Ivalid (v5.0)
Gera os formatos Markdown (.md), Microsoft Word (.docx) e Adobe PDF (.pdf)
Atende com rigor metodológico às instruções da UNIFAN:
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
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Ivalid_V5.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Ivalid_V5.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes Ivalid V5.pdf")

# Imagens de evidências
IMG_DEF01_6M = os.path.join(EVIDENCIAS_DIR, "DEF01_calculadora_6_meses_economia_zero.png")
IMG_DEF01_12M = os.path.join(EVIDENCIAS_DIR, "DEF01_calculadora_12_meses_economia_zero.png")
IMG_DEF02 = os.path.join(EVIDENCIAS_DIR, "DEF02_entrega_seletor_offline_baixo_contraste.png")
IMG_DEF03 = os.path.join(EVIDENCIAS_DIR, "DEF03_entrega_data_nascimento_sem_mascara.png")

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

def set_cell_margins(cell, top=80, bottom=80, left=120, right=120):
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def generate_markdown():
    content = r"""# Relatório de Testes de Software — 5ª Bateria (v5.0)

**Sistema Avaliado:** Ivalid: Um Aplicativo para Combate ao Desperdício de Alimentos  
**Módulos Avaliados:** Aplicativo do Cliente e Aplicativo Ivalid Entrega (Flutter/Dart — Android)  
**Versão Avaliada:** 5.0 (Quinta Bateria de Testes / Homologação Mobile e Registro de Defeitos)  
**Ambiente de Teste:** Emulador Android Pixel 6 Pro (Android API 37.2) e Smartphone Físico Android  
**Data da Execução:** 16 de novembro de 2026  
**Autores do Sistema Avaliado:** Lucas Freitas Fé Silva, David Oliveira, Ricardo Gabriel e Maria Eduarda Viana  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos de Software (ERS-IVALID v1.6), Planilha de Casos de Teste (Entrega Semanal 5) e Instrução do PDS (Instrução.md)  

---

## 1. Caracterização do Sistema e Metodologia

O ecossistema **Ivalid** é uma solução mobile completa voltada ao consumo sustentável e combate ao desperdício de alimentos. É composto pelo aplicativo principal do consumidor e pelo aplicativo especializado **Ivalid Entrega**, dedicado à logística de entregadores parceiros. O ecossistema opera sobre Flutter/Dart integrado a backend em Supabase e PostgreSQL.

### Objetivos da 5ª Bateria de Testes:
1. **Auditoria de Cálculos e Métricas de Impacto no App Cliente:** Verificar a acurácia da Calculadora de Impacto Social/Financeiro em projeções de 6 e 12 meses.
2. **Avaliação Ergonômica e Acessibilidade no App Ivalid Entrega (WCAG 2.1):** Analisar a visibilidade e taxa de contraste do interruptor central de disponibilidade (Online/Offline) na tela inicial do entregador.
3. **Validação de Entrada de Dados no Cadastro de Entregadores:** Verificar a existência de máscaras automáticas e prevenção de erros no preenchimento de campos de data no fluxo de onboarding.
4. **Homologação de Regras de Carrinho e Estados Vazios (*Empty States*):** Validar a restrição de estoque conjunto (compra e doação) e a apresentação amigável de abas sem itens.

---

## 2. Bloco 3: Especificação e Execução dos Testes

| ID Caso | Requisito / Regra | Procedimento de Teste | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT99** | RF-018<br>RN-012 | App Cliente: Acessar `Perfil > Seu impacto > Calculadora de impacto`, selecionar 3 itens/sem, 50% doação e período de 6 meses. | Exibir economia maior que zero proporcional aos 39 itens de consumo próprio (~R$ 3,49/item $\rightarrow$ ~R$ 136,11). | O sistema exibe 78 itens salvos (39 próprios, 39 doados), porém a Economia estimada permanece zerada (`R$ 0,00`). | **Reprovado** | **DF85 / IV5-DEF01** |
| **CT100** | RF-018<br>RN-012 | App Cliente: Na Calculadora de impacto, alterar período para 12 meses (78 itens próprios, 78 doados). | Economia estimada deve ser positiva e dobrar em relação ao período semestral. | Economia estimada continua sendo renderizada como `R$ 0,00`, enquanto CO2 e água são calculados. | **Reprovado** | **DF85 / IV5-DEF01** |
| **CT101** | RNF-004<br>WCAG 1.4.11 | App Ivalid Entrega: Abrir tela Início com entregador offline e localizar controle de disponibilidade. | Interruptor com contraste mínimo de 3:1 e rótulo claro indicando a ação de ficar online. | Controle aparece como contorno cinza muito claro (#E0E0E0 sobre #FFFFFF, contraste 1,4:1) quase invisível. | **Reprovado** | **DF86 / IV5-DEF02** |
| **CT102** | RNF-004<br>Seção 6.2 | App Ivalid Entrega: No cadastro (Passo 1/6), digitar `18082005` no campo `Data de nascimento`. | Aplicar máscara dinâmica `dd/mm/aaaa` durante a digitação aceitando a data válida. | Texto permanece `18082005` sem barras e exibe alerta em vermelho *"Formato inválido"*, bloqueando o avanço. | **Reprovado** | **DF87 / IV5-DEF03** |
| **CT103** | RF-012<br>RN-008 | App Cliente: Carrinho com limite de estoque de 13 unidades, adicionando itens para compra e doação. | O limite de estoque deve consolidar a soma das unidades para consumo e para doação social. | Sistema barra adições excedentes com o aviso *"Limite de estoque atingido (13 un.)"* de forma precisa. | **Aprovado** | — |
| **CT104** | RF-012<br>RN-001 | App Cliente: Carrinho — validação do cálculo total da compra com múltiplos itens e descontos. | Cálculo aritmético exato de subtotais e taxa de entrega sem divergências de centavos. | Valores conferidos perfeitamente: 3 itens a R$ 8,90 = R$ 26,70; +1 = R$ 35,60; total com 12 itens = R$ 115,70. | **Aprovado** | — |
| **CT105** | RNF-004<br>Seção 6.2 | App Cliente: Acessar a aba `Flash` em momento que não há produtos cadastrados com até 10 dias de validade. | Apresentar estado vazio (*empty state*) com ilustração amigável e texto explicativo. | Exibe corretamente a mensagem *"Nenhuma oferta Flash no momento"* sem quebras de layout. | **Aprovado** | — |
| **CT106** | RNF-004<br>Seção 6.2 | App Cliente: Tocar no ícone de sino de Notificações na Home quando não houver avisos recebidos. | Apresentar estado vazio limpo com atalho para configuração de preferências. | Exibe a mensagem *"Nenhuma notificação por enquanto"* e botão funcional para gerenciar preferências. | **Aprovado** | — |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (DF85 / IV5-DEF01)
* **Título:** Calculadora de impacto mostra Economia `R$ 0,00` mesmo com itens de consumo próprio selecionados nos períodos de 6 e 12 meses.
* **Casos de Teste Relacionados:** CT99 e CT100
* **Requisitos Violados:** RF-018 (Impacto e histórico de economia do consumidor), RN-012 (Cálculo de economia estimada) e RNF-004 (Adequação funcional).
* **Ambiente de Ocorrência:** Aplicativo do Cliente (Flutter) — Tela `Perfil` $\rightarrow$ `Seu impacto` $\rightarrow$ `Calculadora de impacto`.
* **Passos para Reprodução:**
  1. Abrir o aplicativo Ivalid Cliente e navegar para a aba **Perfil**.
  2. Tocar no cartão **Seu impacto**.
  3. No modal da Calculadora, selecionar o ritmo de compra de **3 itens por semana** com proporção de **50% para doação**.
  4. Selecionar o período de **6 meses** (39 itens de consumo próprio e 39 itens doados).
  5. Inspecionar a seção "Resultado estimado" e ler o valor do campo **Economia**.
  6. Repetir o teste alterando a chave de período para **12 meses** (78 itens de consumo próprio).
* **Resultado Esperado:** O campo Economia deve apresentar um valor monetário positivo estimado e proporcional aos itens de consumo próprio. Como referência da própria tela, o usuário já economizou R$ 59,38 com 17 itens salvos (~R$ 3,49/item). Logo, para 39 itens a economia estimada deveria ser de aproximadamente **R$ 136,11** (6 meses) e **R$ 272,22** (12 meses).
* **Resultado Obtido:** O aplicativo exibe **`R$ 0,00`** para ambos os períodos de 6 e 12 meses, calculando corretamente o volume de água e CO2 poupados, mas deixando o cálculo financeiro totalmente zerado.
* **Impacto no Sistema:** Descredibiliza a proposta de valor do aplicativo e frustra o consumidor, que não visualiza o benefício financeiro de comprar produtos com desconto.
* **Evidências do Defeito:**
  * `evidencias/DEF01_calculadora_6_meses_economia_zero.png` (Economia R$ 0,00 com 39 itens em 6 meses)
  * `evidencias/DEF01_calculadora_12_meses_economia_zero.png` (Economia R$ 0,00 com 78 itens em 12 meses)
* **Severidade:** **Média** (Inconsistência funcional em funcionalidade promocional/motivacional).
* **Prioridade:** **Média** (Ajuste de fórmula na controller Flutter).
* **Status:** **Aberto**

---

### 🔴 Defeito 02 (DF86 / IV5-DEF02)
* **Título:** Seletor de disponibilidade offline/online do Ivalid Entrega com baixíssimo contraste e quase invisível (violação WCAG 2.1).
* **Caso de Teste Relacionado:** CT101
* **Requisitos Violados:** RNF-004 (Acessibilidade e Usabilidade), WCAG 2.1 Critério 1.4.11 (Contraste de componentes de interface não-textuais $\ge$ 3:1) e Seção 6.2 da ERS.
* **Ambiente de Ocorrência:** Aplicativo Ivalid Entrega (Flutter) — Tela `Início` (Home do entregador parceiro).
* **Passos para Reprodução:**
  1. Abrir o aplicativo **Ivalid Entrega** com uma conta de entregador previamente cadastrada e em estado **offline**.
  2. Observar o cabeçalho e a área central do cartão de disponibilidade na tela inicial.
  3. Localizar o interruptor responsável por conectar o profissional à rede de entregas.
* **Resultado Esperado:** O seletor principal de disponibilidade deve ter destaque visual imediato, com contraste mínimo de 3:1 contra o fundo branco, contorno bem definido e texto explícito de apoio (ex: *"Ficar online"* / *"Disponível para entregas"*), permitindo ao entregador operar o app sob sol forte na rua.
* **Resultado Obtido:** O seletor é renderizado com um contorno cinza extremamente claro (`#E0E0E0` sobre fundo `#FFFFFF`, relação de contraste de apenas **1,4:1**), sem preenchimento ou rótulo textual legível, parecendo um elemento desativado ou imperceptível.
* **Impacto no Sistema:** Barreira severa de acessibilidade e usabilidade para o entregador motociclista/ciclista em trânsito, que pode acreditar que o sistema está travado ou que não é possível iniciar o turno de trabalho.
* **Evidência do Defeito:**
  * `evidencias/DEF02_entrega_seletor_offline_baixo_contraste.png`
* **Severidade:** **Média** (Barreira de acessibilidade e visualização em botão primário).
* **Prioridade:** **Média** (Ajuste de cores primárias e contraste no tema Flutter).
* **Status:** **Aberto**

---

### 🔴 Defeito 03 (DF87 / IV5-DEF03)
* **Título:** Campo "Data de nascimento" no cadastro do Ivalid Entrega carece de máscara dinâmica, aceita 18082005 e rejeita como formato inválido.
* **Caso de Teste Relacionado:** CT102
* **Requisitos Violados:** RNF-004 (Prevenção e tratamento de erros de entrada de dados) e Seção 6.2 da ERS (Formulários amigáveis no onboarding).
* **Ambiente de Ocorrência:** Aplicativo Ivalid Entrega — Fluxo de Cadastro de Entregador (`Passo 1 de 6: Seus dados`).
* **Passos para Reprodução:**
  1. Abrir o aplicativo Ivalid Entrega e clicar em **Cadastrar como entregador**.
  2. No Passo 1 de 6, preencher nome e tocar no campo **Data de nascimento** (`Inserir data`).
  3. Utilizar o teclado numérico para digitar os 8 dígitos de uma data válida: `18082005`.
  4. Tocar fora do campo ou tentar avançar para a próxima etapa.
* **Resultado Esperado:** O campo de formulário deve aplicar máscara dinâmica automática (`dd/mm/aaaa`), inserindo as barras automaticamente conforme a digitação (`18/08/2005`), ou alternativamente fornecer um seletor visual de calendário (*DatePicker*), evitando rejeições por formato.
* **Resultado Obtido:** O campo exibe os números brutos sem formatação (`18082005`) e imediatamente emite uma mensagem de erro em vermelho abaixo do campo: *"Formato inválido"*, bloqueando o avanço e forçando o candidato a adivinhar como inserir barras no teclado numérico mobile.
* **Impacto no Sistema:** Aumento da taxa de atrito e abandono de novos entregadores parceiros durante a fase de cadastro no aplicativo.
* **Evidência do Defeito:**
  * `evidencias/DEF03_entrega_data_nascimento_sem_mascara.png`
* **Severidade:** **Média** (Atrito impeditivo no funil de aquisição de entregadores).
* **Prioridade:** **Média** (Aplicação do pacote `mask_text_input_formatter` no Flutter).
* **Status:** **Aberto**

---

## 4. Quadro Resumo da 5ª Bateria

* **Total de Casos de Teste Executados:** 8 cenários formais mapeados
* **Casos Aprovados:** 4 (50,0%)
* **Casos Reprovados:** 4 (50,0%)
* **Casos Bloqueados:** 0 (0,0%)
* **Total de Defeitos Registrados (Bloco 4):** 3 defeitos formais (DF85, DF86 e DF87)
* **Distribuição de Severidade:** 3 defeitos de severidade Média (0 Alta, 0 Baixa)
* **Recomendações Técnicas:**
  1. Corrigir a lógica de cálculo de economia financeira na Calculadora de Impacto (`SeuImpactoController.dart`);
  2. Aumentar a espessura e contraste do switch de disponibilidade no app Entrega para conformidade com a WCAG 2.1;
  3. Implementar formatação com máscara dinâmica `TextInputFormatter` no campo de data de nascimento.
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
    run_title.font.color.rgb = RGBColor(0x06, 0x5F, 0x46) # Verde Ivalid Escuro

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = p_sub.add_run("Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)\nSistema Ivalid: Combate ao Desperdício de Alimentos — Versão 5.0")
    run_sub.font.size = Pt(12)
    run_sub.font.bold = True
    run_sub.font.color.rgb = RGBColor(0x05, 0x96, 0x69)

    # Tabela de Metadados
    meta_table = doc.add_table(rows=6, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Sistema Avaliado:", "Ivalid: Combate ao Desperdício de Alimentos (Cliente e Entrega)"),
        ("Versão do Sistema:", "5.0 (Ambiente de Homologação Mobile — Flutter / Android)"),
        ("Data da Execução:", "16 de novembro de 2026"),
        ("Avaliador / Autor:", "Gustavo de Almeida Sousa (8º Período — Engenharia de Software)"),
        ("Autores do Ivalid:", "Lucas Freitas Fé Silva, David Oliveira, Ricardo Gabriel e Maria Eduarda Viana"),
        ("Orientadora / Disciplina:", "Profª. Dianne Dias Silva — Prática em Desenvolvimento de Software (UNIFAN)")
    ]
    for i, (k, v) in enumerate(meta_data):
        row = meta_table.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.2)
        c1.width = Inches(4.6)
        c0.paragraphs[0].add_run(k).bold = True
        c1.paragraphs[0].add_run(v)
        set_cell_background(c0, "D1FAE5") # Verde menta claro
        set_cell_background(c1, "F0FDF4")
        set_cell_margins(c0, 50, 50, 100, 100)
        set_cell_margins(c1, 50, 50, 100, 100)

    doc.add_paragraph()

    # 1. INTRODUÇÃO
    h1 = doc.add_paragraph()
    r = h1.add_run("1. INTRODUÇÃO E ESCOPO DA 5ª BATERIA")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x06, 0x5F, 0x46)

    doc.add_paragraph(
        "Este relatório formaliza os resultados da 5ª Bateria de Testes do ecossistema Ivalid, cobrindo tanto o aplicativo móvel do consumidor quanto o aplicativo operacional Ivalid Entrega. As avaliações tiveram como escopo prioritário a acurácia das métricas na Calculadora de Impacto Social, a acessibilidade visual do seletor de disponibilidade do entregador (WCAG 2.1) e a validação de formato no onboarding de parceiros."
    )

    # 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO
    h2 = doc.add_paragraph()
    r = h2.add_run("2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DOS TESTES")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x06, 0x5F, 0x46)

    table_ct = doc.add_table(rows=9, cols=5)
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
        set_cell_background(cell, "065F46")
        set_cell_margins(cell, 60, 60, 80, 80)

    ct_data = [
        ("CT99\n(RF-018)", "Calculadora de impacto em 6 meses com 39 itens próprios.", "Economia estimada positiva e proporcional aos itens.", "Calcula água e CO2, mas Economia fica R$ 0,00.", "Reprovado"),
        ("CT100\n(RF-018)", "Calculadora de impacto em 12 meses com 78 itens próprios.", "Economia proporcional ao dobro do período semestral.", "Economia estimada permanece exibindo R$ 0,00.", "Reprovado"),
        ("CT101\n(RNF-004)", "Seletor de disponibilidade offline no Ivalid Entrega.", "Interruptor com contraste >= 3:1 e indicação clara.", "Contorno cinza claro (contraste 1,4:1) quase invisível.", "Reprovado"),
        ("CT102\n(RNF-004)", "Digitar data '18082005' no cadastro de entregador.", "Aplicar máscara dinâmica dd/mm/aaaa sem rejeição.", "Texto fica sem barras e acusa 'Formato inválido'.", "Reprovado"),
        ("CT103\n(RF-012)", "Limite de estoque somando compra e doação (13 un.).", "Consolidar compra e doação no teto do estoque.", "Aviso de limite atingido bloqueia adições excedentes.", "Aprovado"),
        ("CT104\n(RF-012)", "Cálculo aritmético do total de compras no carrinho.", "Total exato somando preços unitários e descontos.", "Valores matematicamente corretos em todas as etapas.", "Aprovado"),
        ("CT105\n(RNF-004)", "Aba Flash sem ofertas (estado vazio).", "Exibir mensagem clara de ausência de produtos Flash.", "Renderiza empty state amigável sem quebras de tela.", "Aprovado"),
        ("CT106\n(RNF-004)", "Tela de Notificações sem avisos pendentes.", "Estado vazio informativo com atalho de preferências.", "Exibe 'Nenhuma notificação por enquanto' com botão.", "Aprovado")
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
                set_cell_background(cell, "F0FDF4" if i % 2 == 0 else "FFFFFF")
            set_cell_margins(cell, 40, 40, 60, 60)

    doc.add_paragraph()

    # 3. BLOCO 4: REGISTRO DE DEFEITOS
    h3 = doc.add_paragraph()
    r = h3.add_run("3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS DETECTADOS")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x06, 0x5F, 0x46)

    # Defeito 01
    p_def1 = doc.add_paragraph()
    r = p_def1.add_run("🔴 Registro de Defeito: DF85 (IV5-DEF01)")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    def1_details = [
        ("Título:", "Calculadora de impacto mostra Economia R$ 0,00 com itens de consumo próprio selecionados nos períodos de 6 e 12 meses."),
        ("Passos para Reprodução:", "1. Abrir Perfil > Seu impacto.\n2. Na Calculadora, selecionar 3 itens/sem e 50% de doação.\n3. Selecionar período de 6 meses e ler campo Economia.\n4. Repetir com período de 12 meses."),
        ("Resultado Esperado:", "Economia positiva e proporcional aos itens de consumo próprio (~R$ 136,11 em 6m e ~R$ 272,22 em 12m)."),
        ("Resultado Obtido:", "O sistema exibe Economia 'R$ 0,00' em ambos os períodos, mesmo computando água e CO2."),
        ("Severidade:", "Média"),
        ("Prioridade:", "Média"),
        ("Status:", "Aberto")
    ]
    for label, val in def1_details:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.2)
        p.add_run(label + " ").bold = True
        p.add_run(val)

    if os.path.exists(IMG_DEF01_6M):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        doc.add_picture(IMG_DEF01_6M, width=Inches(3.2))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figura 1: Evidência DF85 — Calculadora de impacto com Economia R$ 0,00 em 6 meses.")
        r_cap.font.size = Pt(8.5)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    doc.add_paragraph()

    # Defeito 02
    p_def2 = doc.add_paragraph()
    r = p_def2.add_run("🔴 Registro de Defeito: DF86 (IV5-DEF02)")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    def2_details = [
        ("Título:", "Seletor de disponibilidade offline/online do Ivalid Entrega com baixíssimo contraste e quase invisível (WCAG 2.1)."),
        ("Passos para Reprodução:", "1. Abrir o app Ivalid Entrega com entregador em estado offline.\n2. Observar a tela inicial e localizar o interruptor de ficar online."),
        ("Resultado Esperado:", "Controle com contraste >= 3:1 e texto claro ('Ficar online') destacando a ação principal."),
        ("Resultado Obtido:", "Contorno cinza claro (#E0E0E0 sobre #FFFFFF, contraste de apenas 1,4:1) quase invisível na tela."),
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
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        doc.add_picture(IMG_DEF02, width=Inches(3.4))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figura 2: Evidência DF86 — Seletor de disponibilidade com baixo contraste no app de entregas.")
        r_cap.font.size = Pt(8.5)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    doc.add_paragraph()

    # Defeito 03
    p_def3 = doc.add_paragraph()
    r = p_def3.add_run("🔴 Registro de Defeito: DF87 (IV5-DEF03)")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    def3_details = [
        ("Título:", "Campo 'Data de nascimento' no cadastro do Ivalid Entrega carece de máscara dinâmica, aceita 18082005 e acusa formato inválido."),
        ("Passos para Reprodução:", "1. Abrir cadastro de entregador no app Ivalid Entrega (Passo 1/6).\n2. Digitar '18082005' no campo Data de nascimento.\n3. Tentar avançar no fluxo."),
        ("Resultado Esperado:", "Aplicação automática de máscara dd/mm/aaaa convertendo para 18/08/2005 sem erros impeditivos."),
        ("Resultado Obtido:", "Texto fica 18082005 sem barras e exibe mensagem em vermelho 'Formato inválido'."),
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
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        doc.add_picture(IMG_DEF03, width=Inches(3.2))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figura 3: Evidência DF87 — Data digitada sem barras gerando mensagem de 'Formato inválido'.")
        r_cap.font.size = Pt(8.5)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    doc.add_paragraph()

    # 4. QUADRO RESUMO
    h4 = doc.add_paragraph()
    r = h4.add_run("4. QUADRO RESUMO E CONCLUSÃO DA 5ª BATERIA")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x06, 0x5F, 0x46)

    table_res = doc.add_table(rows=5, cols=2)
    table_res.alignment = WD_TABLE_ALIGNMENT.CENTER
    res_data = [
        ("Total de Casos de Teste Executados:", "8 cenários formais mapeados"),
        ("Casos Aprovados:", "4 casos (50,0% de conformidade)"),
        ("Casos Reprovados:", "4 casos (50,0% de taxa de falhas)"),
        ("Total de Defeitos Registrados no Bloco 4:", "3 defeitos formais (DF85, DF86 e DF87)"),
        ("Severidade Geral:", "3 defeitos de severidade Média (foco em usabilidade e acessibilidade).")
    ]
    for i, (k, v) in enumerate(res_data):
        row = table_res.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(3.2)
        c1.width = Inches(3.6)
        c0.paragraphs[0].add_run(k).bold = True
        c1.paragraphs[0].add_run(v)
        set_cell_background(c0, "D1FAE5")
        set_cell_background(c1, "F0FDF4")
        set_cell_margins(c0, 50, 50, 100, 100)
        set_cell_margins(c1, 50, 50, 100, 100)

    doc.save(DOCX_PATH)
    print(f"✅ Documento Word (.docx) gerado em: {DOCX_PATH}")

def generate_pdf():
    img_def01_6m_b64 = get_base64_image(IMG_DEF01_6M)
    img_def01_12m_b64 = get_base64_image(IMG_DEF01_12M)
    img_def02_b64 = get_base64_image(IMG_DEF02)
    img_def03_b64 = get_base64_image(IMG_DEF03)

    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Relatório de Testes — 5ª Bateria Ivalid</title>
    <style>
        @page {{
            size: A4 portrait;
            margin: 1.3cm 1.4cm 1.3cm 1.4cm;
            @bottom-right {{
                content: "Página " counter(page) " de " counter(pages);
                font-family: Arial, sans-serif;
                font-size: 8pt;
                color: #6B7280;
            }}
            @bottom-left {{
                content: "Ivalid: Combate ao Desperdício — 5ª Bateria de Testes (UNIFAN)";
                font-family: Arial, sans-serif;
                font-size: 8pt;
                color: #6B7280;
            }}
        }}

        body {{
            font-family: Arial, sans-serif;
            font-size: 8.8pt;
            line-height: 1.38;
            color: #1F2937;
            margin: 0;
            padding: 0;
        }}

        .header-box {{
            text-align: center;
            border-bottom: 2.5px solid #059669;
            padding-bottom: 6px;
            margin-bottom: 10px;
        }}

        .header-title {{
            font-size: 16pt;
            font-weight: bold;
            color: #065F46;
            margin: 0 0 2px 0;
            letter-spacing: 0.5px;
        }}

        .header-subtitle {{
            font-size: 9.5pt;
            font-weight: bold;
            color: #059669;
            margin: 0;
        }}

        .meta-table {{
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 10px;
            font-size: 8.2pt;
        }}

        .meta-table td {{
            padding: 3px 6px;
            border: 1px solid #E5E7EB;
        }}

        .meta-label {{
            background-color: #D1FAE5;
            font-weight: bold;
            color: #065F46;
            width: 28%;
        }}

        .meta-value {{
            background-color: #F0FDF4;
            color: #1F2937;
        }}

        h2 {{
            font-size: 10.5pt;
            font-weight: bold;
            color: #065F46;
            border-left: 4px solid #059669;
            padding-left: 8px;
            margin: 10px 0 6px 0;
            text-transform: uppercase;
        }}

        p {{
            margin: 0 0 6px 0;
            text-align: justify;
        }}

        .cases-table {{
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 10px;
            font-size: 7.8pt;
        }}

        .cases-table th {{
            background-color: #065F46;
            color: #FFFFFF;
            padding: 4px 5px;
            font-weight: bold;
            text-align: left;
            border: 1px solid #065F46;
        }}

        .cases-table td {{
            padding: 3.5px 5px;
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
            padding: 2px 5px;
            border-radius: 4px;
            text-align: center;
        }}

        .badge-failed {{
            display: inline-block;
            background-color: #FEE2E2;
            color: #991B1B;
            font-weight: bold;
            padding: 2px 5px;
            border-radius: 4px;
            text-align: center;
        }}

        .defect-box {{
            background-color: #FFFFFF;
            border: 1.5px solid #FCA5A5;
            border-left: 5px solid #DC2626;
            border-radius: 6px;
            padding: 9px 12px;
            margin-bottom: 10px;
            page-break-inside: avoid;
        }}

        .defect-title {{
            font-size: 9.8pt;
            font-weight: bold;
            color: #B91C1C;
            margin-bottom: 5px;
        }}

        .defect-field {{
            margin-bottom: 3.5px;
            font-size: 8.2pt;
        }}

        .defect-field strong {{
            color: #1F2937;
        }}

        .evidence-img-container {{
            text-align: center;
            margin: 6px 0 2px 0;
        }}

        .evidence-img {{
            max-width: 90%;
            max-height: 180px;
            border: 1px solid #D1D5DB;
            border-radius: 5px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}

        .evidence-img-duo {{
            max-height: 160px;
            margin: 0 4px;
            border: 1px solid #D1D5DB;
            border-radius: 5px;
        }}

        .evidence-caption {{
            font-size: 7.5pt;
            font-style: italic;
            color: #4B5563;
            margin-top: 3px;
        }}

        .summary-table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 6px;
            font-size: 8.2pt;
        }}

        .summary-table td {{
            padding: 4.5px 8px;
            border: 1px solid #E5E7EB;
        }}

        .summary-label {{
            background-color: #D1FAE5;
            font-weight: bold;
            color: #065F46;
            width: 45%;
        }}

        .summary-val {{
            background-color: #F0FDF4;
        }}

        .page-break {{
            page-break-before: always;
        }}
    </style>
</head>
<body>

    <div class="header-box">
        <div class="header-title">Relatório de Testes de Software — 5ª Bateria</div>
        <div class="header-subtitle">Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)<br>Sistema Ivalid: Combate ao Desperdício de Alimentos — Versão 5.0</div>
    </div>

    <table class="meta-table">
        <tr>
            <td class="meta-label">Sistema Avaliado:</td>
            <td class="meta-value">Ivalid: Plataforma de Combate ao Desperdício (App Cliente e App Entrega)</td>
        </tr>
        <tr>
            <td class="meta-label">Versão do Sistema:</td>
            <td class="meta-value">5.0 (Ambiente de Homologação Mobile — Flutter / Android)</td>
        </tr>
        <tr>
            <td class="meta-label">Data da Execução:</td>
            <td class="meta-value">16 de novembro de 2026</td>
        </tr>
        <tr>
            <td class="meta-label">Avaliador / Autor:</td>
            <td class="meta-value">Gustavo de Almeida Sousa (8º Período — Engenharia de Software)</td>
        </tr>
        <tr>
            <td class="meta-label">Autores do Ivalid:</td>
            <td class="meta-value">Lucas Freitas Fé Silva, David Oliveira, Ricardo Gabriel e Maria Eduarda Viana</td>
        </tr>
        <tr>
            <td class="meta-label">Orientadora / Disciplina:</td>
            <td class="meta-value">Profª. Dianne Dias Silva — Prática em Desenvolvimento de Software (UNIFAN)</td>
        </tr>
    </table>

    <h2>1. Introdução e Escopo da 5ª Bateria</h2>
    <p>
        O presente relatório documenta a execução técnica da <strong>5ª Bateria de Testes do ecossistema Ivalid</strong>, cobrindo o aplicativo móvel do cliente e o aplicativo Ivalid Entrega. A atividade atende aos parâmetros do documento <em>Instrução.md</em>, aplicando a modelagem de casos e rastreabilidade pelo padrão do ISTQB e diretrizes de acessibilidade WCAG 2.1.
    </p>
    <p>
        Foram prioritariamente investigadas: a acurácia matemática nas estimativas financeiras da Calculadora de Impacto, a conformidade de taxa de contraste do seletor de disponibilidade no app de entregas e a usabilidade de entrada de dados no formulário de cadastro de entregadores parceiros.
    </p>

    <h2>2. Bloco 3: Especificação e Execução dos Testes</h2>
    <table class="cases-table">
        <thead>
            <tr>
                <th style="width: 11%;">ID / Req.</th>
                <th style="width: 23%;">Cenário / Procedimento</th>
                <th style="width: 26%;">Resultado Esperado</th>
                <th style="width: 28%;">Resultado Obtido</th>
                <th style="width: 12%; text-align: center;">Status</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>CT99</strong><br><small>RF-018<br>RN-012</small></td>
                <td>1. Abrir Perfil > Seu impacto.<br>2. Calculadora: 3 itens/sem, 50% doação, 6 meses.</td>
                <td>Economia estimada positiva e proporcional aos 39 itens de consumo próprio (~R$ 136,11).</td>
                <td>Computou 78 itens salvos (39 próprios e 39 doados), porém Economia fica zerada (`R$ 0,00`).</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT100</strong><br><small>RF-018<br>RN-012</small></td>
                <td>1. Na Calculadora de impacto, alterar para 12 meses (78 itens próprios).</td>
                <td>Economia deve dobrar proporcionalmente em relação ao período semestral (~R$ 272,22).</td>
                <td>Economia estimada continua exibindo `R$ 0,00`, enquanto água e CO2 são calculados.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT101</strong><br><small>RNF-004<br>WCAG 1.4.11</small></td>
                <td>1. App Ivalid Entrega: Abrir Início com entregador offline.<br>2. Localizar controle online.</td>
                <td>Interruptor com contraste mínimo de 3:1 e texto explícito indicando a ação de ficar online.</td>
                <td>Controle aparece como contorno cinza claro (#E0E0E0 sobre #FFFFFF, contraste 1,4:1) quase invisível.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT102</strong><br><small>RNF-004<br>Seção 6.2</small></td>
                <td>1. App Entrega: Cadastro Passo 1/6.<br>2. Digitar `18082005` em Data de nascimento.</td>
                <td>Aplicar máscara automática `dd/mm/aaaa` durante a digitação aceitando a data válida.</td>
                <td>Texto permanece sem barras e exibe alerta em vermelho "Formato inválido", impedindo o avanço.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT103</strong><br><small>RF-012<br>RN-008</small></td>
                <td>1. Carrinho com limite de estoque de 13 unidades (itens de compra e doação).</td>
                <td>O limite de estoque deve consolidar compra e doação no teto disponível.</td>
                <td>Aviso de limite de estoque atingido (13 un.) barra adições excedentes com precisão.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT104</strong><br><small>RF-012<br>RN-001</small></td>
                <td>1. Validação do total do carrinho com 3, 4 e 12 itens promocionais.</td>
                <td>Cálculo aritmético exato de subtotais e taxas sem discrepâncias de centavos.</td>
                <td>Valores conferidos exatamente conforme cálculo manual: R$ 26,70, R$ 35,60 e R$ 115,70.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT105</strong><br><small>RNF-004<br>Seção 6.2</small></td>
                <td>1. Acessar aba Flash quando não houver produtos com até 10 dias.</td>
                <td>Apresentar estado vazio amigável com mensagem explicativa clara.</td>
                <td>Renderiza perfeitamente a mensagem "Nenhuma oferta Flash no momento".</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT106</strong><br><small>RNF-004<br>Seção 6.2</small></td>
                <td>1. Tocar no sino de Notificações da Home sem notificações pendentes.</td>
                <td>Estado vazio com texto amigável e atalho de preferências.</td>
                <td>Exibe "Nenhuma notificação por enquanto" e botão funcional de preferências.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
        </tbody>
    </table>

    <div class="page-break"></div>

    <h2>3. Bloco 4: Registro e Classificação de Defeitos</h2>

    <!-- DEFEITO 01 -->
    <div class="defect-box">
        <div class="defect-title">🔴 Defeito 01 (DF85 / IV5-DEF01) — Calculadora de impacto mostra Economia R$ 0,00 com itens de consumo próprio</div>
        <div class="defect-field"><strong>Passos para Reprodução:</strong>
            <ol style="margin: 3px 0 5px 18px; padding: 0;">
                <li>Abrir o aplicativo Ivalid Cliente e acessar a aba <strong>Perfil</strong> $\rightarrow$ <strong>Seu impacto</strong>.</li>
                <li>Na Calculadora, manter 3 itens por semana e 50% de doação.</li>
                <li>Selecionar o período de <strong>6 meses</strong> e ler o campo <strong>Economia</strong> no bloco Resultado estimado.</li>
                <li>Repetir o procedimento selecionando o período de <strong>12 meses</strong>.</li>
            </ol>
        </div>
        <div class="defect-field"><strong>Resultado Esperado:</strong> Economia monetária positiva proporcional aos itens de consumo próprio (estimativa esperada de aproximadamente R$ 136,11 para 6 meses e R$ 272,22 para 12 meses, conforme histórico da própria tela de R$ 59,38 por 17 itens).</div>
        <div class="defect-field"><strong>Resultado Obtido:</strong> O sistema calcula perfeitamente os litros de água e kg de CO2 poupados, porém a Economia estimada é renderizada como <code>R$ 0,00</code> nos dois períodos.</div>
        <div class="defect-field"><strong>Severidade:</strong> Média &nbsp;|&nbsp; <strong>Prioridade:</strong> Média &nbsp;|&nbsp; <strong>Status:</strong> Aberto</div>
        
        <div class="evidence-img-container">
            <img class="evidence-img-duo" src="{img_def01_6m_b64}" alt="DF85 6 Meses" />
            <img class="evidence-img-duo" src="{img_def01_12m_b64}" alt="DF85 12 Meses" />
            <div class="evidence-caption">Figura 1: Evidência DF85 — Calculadora de impacto exibindo Economia R$ 0,00 para 6 meses (39 itens) e 12 meses (78 itens).</div>
        </div>
    </div>

    <div class="page-break"></div>

    <!-- DEFEITO 02 -->
    <div class="defect-box">
        <div class="defect-title">🔴 Defeito 02 (DF86 / IV5-DEF02) — Seletor de disponibilidade offline/online do Ivalid Entrega quase invisível</div>
        <div class="defect-field"><strong>Passos para Reprodução:</strong>
            <ol style="margin: 3px 0 5px 18px; padding: 0;">
                <li>Abrir o aplicativo Ivalid Entrega com o entregador em estado offline.</li>
                <li>Observar a área central superior da tela inicial (Home) e localizar o interruptor de disponibilidade.</li>
            </ol>
        </div>
        <div class="defect-field"><strong>Resultado Esperado:</strong> Controle com contraste mínimo de 3:1 (WCAG 2.1 Critério 1.4.11) contra o fundo branco e rótulo claro (ex: "Ficar online"), destacando o controle principal de operação do entregador.</div>
        <div class="defect-field"><strong>Resultado Obtido:</strong> O seletor aparece apenas como um contorno cinza claro (#E0E0E0 sobre #FFFFFF, contraste de apenas 1,4:1) sem rótulo visível, fazendo o botão central de ficar online parecer desativado ou imperceptível.</div>
        <div class="defect-field"><strong>Severidade:</strong> Média &nbsp;|&nbsp; <strong>Prioridade:</strong> Média &nbsp;|&nbsp; <strong>Status:</strong> Aberto</div>

        <div class="evidence-img-container">
            <img class="evidence-img" src="{img_def02_b64}" alt="Evidência DF86" />
            <div class="evidence-caption">Figura 2: Evidência DF86 — Seletor de disponibilidade offline com baixo contraste no app Ivalid Entrega.</div>
        </div>
    </div>

    <div class="page-break"></div>

    <!-- DEFEITO 03 -->
    <div class="defect-box">
        <div class="defect-title">🔴 Defeito 03 (DF87 / IV5-DEF03) — Data de nascimento no cadastro do Ivalid Entrega sem máscara dinâmica</div>
        <div class="defect-field"><strong>Passos para Reprodução:</strong>
            <ol style="margin: 3px 0 5px 18px; padding: 0;">
                <li>Abrir o fluxo de cadastro do Ivalid Entrega (Passo 1 de 6 — Seus dados).</li>
                <li>Tocar no campo de formulário <strong>Data de nascimento</strong>.</li>
                <li>Digitar continuamente os 8 dígitos numéricos de uma data válida: <code>18082005</code>.</li>
                <li>Tocar fora do campo ou tentar avançar para a próxima etapa.</li>
            </ol>
        </div>
        <div class="defect-field"><strong>Resultado Esperado:</strong> O campo deve aplicar máscara dinâmica automática <code>dd/mm/aaaa</code> durante a digitação (formatando como 18/08/2005), ou fornecer DatePicker, aceitando a data válida.</div>
        <div class="defect-field"><strong>Resultado Obtido:</strong> O campo mantém o texto 18082005 sem barras e dispara a mensagem de erro em vermelho <em>"Formato inválido"</em>, bloqueando o cadastro do profissional.</div>
        <div class="defect-field"><strong>Severidade:</strong> Média &nbsp;|&nbsp; <strong>Prioridade:</strong> Média &nbsp;|&nbsp; <strong>Status:</strong> Aberto</div>

        <div class="evidence-img-container">
            <img class="evidence-img" src="{img_def03_b64}" alt="Evidência DF87" />
            <div class="evidence-caption">Figura 3: Evidência DF87 — Campo data de nascimento sem máscara exibindo erro de formato inválido.</div>
        </div>
    </div>

    <h2>4. Quadro Resumo e Conclusão da 5ª Bateria</h2>
    <table class="summary-table">
        <tr>
            <td class="summary-label">Total de Casos de Teste Executados:</td>
            <td class="summary-val"><strong>8 cenários formais mapeados</strong></td>
        </tr>
        <tr>
            <td class="summary-label">Casos Aprovados:</td>
            <td class="summary-val"><strong>4 casos (50,0% de conformidade com a ERS)</strong></td>
        </tr>
        <tr>
            <td class="summary-label">Casos Reprovados:</td>
            <td class="summary-val"><strong>4 casos (50,0% de taxa de falhas)</strong></td>
        </tr>
        <tr>
            <td class="summary-label">Total de Defeitos Registrados (Bloco 4):</td>
            <td class="summary-val"><strong>3 defeitos formais (DF85, DF86 e DF87)</strong></td>
        </tr>
        <tr>
            <td class="summary-label">Recomendações Prioritárias:</td>
            <td class="summary-val">1. Ajustar fórmula de cálculo de economia financeira na Calculadora de Impacto;<br>2. Adicionar contraste >= 3:1 e rótulo no switch de disponibilidade do Ivalid Entrega;<br>3. Integrar TextInputFormatter com máscara dd/mm/aaaa no formulário de cadastro.</td>
        </tr>
    </table>

</body>
</html>
"""
    with open(PDF_PATH, "wb") as f:
        weasyprint.HTML(string=html_content).write_pdf(f)
    print(f"✅ Documento PDF gerado com sucesso em: {PDF_PATH}")

if __name__ == "__main__":
    print("🚀 Iniciando geração dos relatórios da 5ª Bateria do Ivalid...")
    generate_markdown()
    generate_docx()
    generate_pdf()
    print("🎉 Todos os relatórios do Ivalid foram gerados com êxito!")
