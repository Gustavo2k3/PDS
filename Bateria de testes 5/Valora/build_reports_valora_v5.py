# -*- coding: utf-8 -*-
"""
Script de Geração dos Relatórios da 5ª Bateria de Testes do Valora (v5.0)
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
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Valora_V5.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Valora_V5.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes Valora V5.pdf")

# Imagens de evidências
IMG_DEF01 = os.path.join(EVIDENCIAS_DIR, "DEF01_telefone_invalido_sem_validacao.png")
IMG_DEF02 = os.path.join(EVIDENCIAS_DIR, "DEF02_carteiras_duplicadas_mesmo_nome.png")
IMG_DEF03 = os.path.join(EVIDENCIAS_DIR, "DEF03_exportar_csv_ativo_sem_dados_ou_estatisticas.png")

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
    content = r"""# Relatório de Testes de Software — 5ª Bateria (v5.0)

**Sistema Avaliado:** Valora: Ferramenta de Apoio a Investimentos  
**Versão Avaliada:** 5.0 (Quinta Bateria de Testes / Homologação Web e Registro de Defeitos)  
**Ambiente de Teste:** Produção Web ([https://investvalora.vercel.app/](https://investvalora.vercel.app/)) — Supabase / PostgreSQL  
**Data da Execução:** 16 de novembro de 2026  
**Autores do Sistema Avaliado:** Lucas Freitas Fé Silva, David Oliveira, Ricardo Gabriel e Maria Eduarda Viana  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos de Software (ERS Valora v1.0), Relatório da 4ª Bateria e Instruções da 5ª Bateria do PDS (Instrução.md)  

---

## 1. Caracterização do Sistema e Metodologia

O **Valora** é uma plataforma web voltada ao controle financeiro e suporte à tomada de decisões em ativos mobiliários brasileiros (Ações B3, Fundos Imobiliários e Renda Fixa). O ecossistema disponibiliza recursos de gestão multicarteiras, cálculo de preço médio e valuation (método Décio Bazin), consolidação de posições, acompanhamento de rentabilidade comparada a índices de mercado (CDI, IBOV, IFIX) e exportação analítica de relatórios.

### Objetivos da 5ª Bateria de Testes:
1. **Auditoria de Validação Cadastral e Integridade de Dados (`RF-002`, `RNF-001`):** Inspecionar o módulo de perfil do investidor quanto à consistência e regras de validação sintática no preenchimento de campos de contato telefônico.
2. **Reverificação de Restrições Estruturais e Unicidade em Carteiras (`RF-020`, `RN-010`):** Avaliar se a regra impeditiva contra a criação de carteiras homônimas (duplicadas com o mesmo nome) foi sanada na plataforma.
3. **Tratamento de Estados Vazios (*Empty States*) e Controle de Ações (`RF-023`, `RNF-004`):** Verificar se as rotinas de geração e exportação de dados analíticos (CSV de rentabilidade) tratam adequadamente contas sem histórico financeiro computado no período.
4. **Verificação de Regressão de Módulos Operacionais:** Aferir a estabilidade da autenticação de sessão, navegação entre abas e renderização do tema escuro.

---

## 2. Bloco 3: Especificação e Execução dos Testes

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-002<br>RNF-001<br>Seção 6.2 | Acessar `Perfil e conta > Meus dados`, informar número fictício `1111111111` no campo `Telefone (opcional)` e salvar. | O sistema deve rejeitar números inválidos, exigir máscara/formato válido (DDD + 8 ou 9 dígitos) ou padrão internacional E.164. | O sistema aceitou o número fictício `1111111111`, salvou com sucesso e exibiu *"Dados pessoais atualizados."*. | **Reprovado** | **VAL5-DEF01** |
| **CT-02** | RF-020<br>RN-010<br>UC-03 | Acessar aba `Carteiras`, clicar em `+ Nova carteira` e criar nova carteira com o nome idêntico à existente (`Minha Carteira`). | Bloquear o cadastro com mensagem de duplicidade impeditiva, impedindo duas carteiras com o mesmo nome sob o mesmo usuário. | Sistema permitiu cadastrar uma segunda carteira homônima, exibindo dois cards com o mesmo título `Minha Carteira`. | **Reprovado** | **VAL5-DEF02** *(Persistente)* |
| **CT-03** | RF-023<br>RNF-004<br>Seção 6.2 | Acessar `Desempenho > Rentabilidade` em conta sem lançamentos nem estatísticas e inspecionar o botão `Exportar CSV`. | Em estado vazio (*empty state*), o botão `Exportar CSV` deve estar desabilitado (`disabled`) com estilo atenuado e tooltip informativo. | O botão `Exportar CSV` permanece ativo e clicável, permitindo o download de um arquivo CSV inútil e sem dados estatísticos. | **Reprovado** | **VAL5-DEF03** |
| **CT-04** | RF-002<br>RF-005 | Autenticação de sessão de usuário (`Gustavo Sousa`) e navegação contínua entre abas (`Início`, `Ativos`, `Carteiras`, `Desempenho`). | Manter token JWT de autenticação íntegro entre rotas sem desconexões involuntárias. | Sessão preservada e navegação estável entre todos os módulos principais da plataforma. | **Aprovado** | — |
| **CT-05** | RF-006<br>RF-020 | Lançamento manual de aquisição de ativo na B3 e conferência na tabela de posições consolidadas. | Registro da operação na carteira ativa e atualização do patrimônio total e preço médio. | Ordem processada com êxito e posições exibidas com integridade matemática. | **Aprovado** | — |
| **CT-06** | RNF-004<br>Seção 6.2 | Verificação visual de contraste, tipografia e expansão/recolhimento do menu lateral no tema escuro (*Dark Mode*). | Interface consistente com legibilidade adequada e controles responsivos na viewport. | Layout escuro coeso, ícones bem alinhados e transições suaves da barra lateral. | **Aprovado** | — |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (VAL5-DEF01)
* **Título:** Ausência de validação sintática e semântica no campo de telefone de perfil, permitindo o cadastro de números inexistentes e fora de padrão (`1111111111`).
* **Caso de Teste Relacionado:** CT-01
* **Requisitos Violados:** RF-002 (Cadastro e edição de perfil de investidor), RNF-001 (Integridade e consistência de dados cadastrais) e Seção 6.2 da ERS (Prevenção e validação de erros de preenchimento).
* **Ambiente de Ocorrência:** Painel Web (`https://investvalora.vercel.app/`) — Seção `Perfil e conta` $\rightarrow$ `Meus dados`.
* **Passos para Reprodução:**
  1. Acessar a plataforma Valora com sessão de usuário autenticada.
  2. No menu lateral, selecionar a opção **Perfil e conta**.
  3. No painel **Meus dados**, localizar o campo **Telefone (opcional)** com o texto explicativo *"DDD + número, ou +DDI para outro país. Deixe vazio para remover."*.
  4. Preencher o campo com uma sequência repetida de dez dígitos iguais: `1111111111`.
  5. Clicar no botão roxo **Salvar dados**.
  6. Observar a mensagem de resposta do sistema.
* **Resultado Esperado:** O sistema deve aplicar máscara dinâmica e validar a formatação do número antes da persistência (recusar dígitos repetidos inválidos, validar DDD nacional entre 11 e 99 com 8 ou 9 dígitos para fixo/móvel, ou validar padrão internacional com código de país `+DDI`), alertando o investidor com mensagem impeditiva em caso de inconsistência.
* **Resultado Obtido:** O sistema aceita a entrada inválida `1111111111`, salva a informação no banco de dados e exibe notificação de sucesso em verde: *"Dados pessoais atualizados."*, mantendo um número fictício nos registros da conta.
* **Impacto no Sistema:** Compromete a qualidade cadastral do banco de dados, prejudica eventuais integrações futuras de verificação em duas etapas (2FA via SMS) ou notificações financeiras via WhatsApp.
* **Evidência do Defeito:** `evidencias/DEF01_telefone_invalido_sem_validacao.png`
* **Severidade:** **Média** (Falha de validação de dados em formulário essencial).
* **Prioridade:** **Média** (Correção por expressão regular e máscara no front-end).
* **Status:** **Aberto**

---

### 🔴 Defeito 02 (VAL5-DEF02 — Persistente da 3ª e 4ª Bateria)
* **Título:** Sistema permite a criação de múltiplas carteiras com o mesmo nome (`Minha Carteira`), gerando duplicidade crítica e ambiguidade no seletor global.
* **Caso de Teste Relacionado:** CT-02
* **Requisitos Violados:** RF-020 (Gerenciamento da carteira de investimentos), RN-010 (Associação e identificação unívoca de carteiras por usuário) e UC-03 (Gerenciar carteira).
* **Ambiente de Ocorrência:** Painel Web — Módulo `Carteiras` (`/carteiras`) e seletor suspenso no cabeçalho superior.
* **Passos para Reprodução:**
  1. Acessar a aplicação Valora e navegar até a aba **Carteiras**.
  2. Observar a presença da carteira existente denominada `"Minha Carteira"` (marcada como Carteira principal).
  3. Clicar no botão superior direito **+ Nova carteira**.
  4. Digitar exatamente o mesmo nome já cadastrado: `"Minha Carteira"`.
  5. Salvar a nova carteira e analisar os cards renderizados na página.
* **Resultado Esperado:** O sistema deve verificar a unicidade de nomes de carteiras vinculadas ao mesmo usuário (`WHERE user_id = ? AND lower(trim(nome)) = ?`), impedindo o cadastro de duplicatas e alertando o investidor: *"Já existe uma carteira cadastrada com este nome. Por favor, escolha outro nome."*.
* **Resultado Obtido:** O defeito registrado nas baterias 3 e 4 permanece sem tratamento: o sistema permitiu cadastrar uma segunda carteira com o mesmo título `"Minha Carteira"`, gerando dois cartões idênticos lado a lado e impossibilitando distinguir com segurança qual carteira está sendo manipulada no seletor do topo.
* **Impacto no Sistema:** Elevado risco de lançamentos acidentais na carteira equivocada, corrompendo métricas patrimoniais, preços médios e histórico de rentabilidade.
* **Evidência do Defeito:** `evidencias/DEF02_carteiras_duplicadas_mesmo_nome.png`
* **Severidade:** **Alta** (Defeito persistente que quebra a integridade operacional da arquitetura multicarteira).
* **Prioridade:** **Alta** (Urgente para evitar inconsistências contábeis entre ativos do investidor).
* **Status:** **Aberto** *(Persistente desde a 3ª Bateria)*

---

### 🔴 Defeito 03 (VAL5-DEF03)
* **Título:** Botão "Exportar CSV" habilitado e funcional no módulo de Rentabilidade em carteiras sem dados estatísticos ou movimentações no período.
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RF-023 (Geração e exportação de relatórios analíticos de desempenho), RNF-004 (Usabilidade e tratamento de estados vazios — *empty states*) e Seção 6.2 da ERS (Prevenção de ações inconsistentes na interface).
* **Ambiente de Ocorrência:** Painel Web — Módulo `Desempenho` $\rightarrow$ Aba `Rentabilidade`.
* **Passos para Reprodução:**
  1. No menu principal, clicar na aba **Desempenho**.
  2. Selecionar o submenu **Rentabilidade**.
  3. Observar que a carteira selecionada não possui dados nem estatísticas calculadas no período, exibindo os alertas de estado vazio: *"Sem dados no período"* e *"Sem dados suficientes para a tabela mensal"*.
  4. Localizar no canto superior direito do bloco de rentabilidade o botão **Exportar CSV**.
  5. Notar que o botão está em estado ativo (cor cinza, ícone de download e cursor pointer) e clicar sobre ele.
* **Resultado Esperado:** Em conformidade com boas práticas de usabilidade e tratamento de estados vazios (*empty states*), quando não houver histórico de rentabilidade gerado no período, o botão **Exportar CSV** deve permanecer desabilitado (`disabled`), estilizado com opacidade reduzida e cursor `not-allowed`, ou exibir um aviso amigável explicando que não há registros a exportar.
* **Resultado Obtido:** O botão **Exportar CSV** permanece plenamente habilitado e interativo. Ao ser acionado, dispara a rotina de download e gera um arquivo CSV vazio ou desprovido de métricas patrimoniais reais, induzindo o usuário ao erro.
* **Impacto no Sistema:** Degradação da usabilidade e desperdício de tempo do investidor com arquivos CSV vazios no computador local.
* **Evidência do Defeito:** `evidencias/DEF03_exportar_csv_ativo_sem_dados_ou_estatisticas.png`
* **Severidade:** **Média** (Tratamento ausente de estado vazio em funcionalidade de exportação).
* **Prioridade:** **Média** (Ajuste de condição de desativação do botão no componente React).
* **Status:** **Aberto**

---

## 4. Quadro Resumo da 5ª Bateria

* **Total de Casos de Teste Executados:** 6 cenários formais
* **Casos Aprovados:** 3 (50,0%)
* **Casos Reprovados:** 3 (50,0%)
* **Casos Bloqueados:** 0 (0,0%)
* **Total de Defeitos Registrados (Bloco 4):** 3 defeitos formais (VAL5-DEF01, VAL5-DEF02 e VAL5-DEF03)
* **Status Geral da Avaliação:** O sistema Valora apresenta estabilidade nos módulos centrais de autenticação e lançamento de ativos, porém requer atenção urgente à validação de campos cadastrais, bloqueio de carteiras homônimas (defeito reincidente) e controle visual de ações em telas sem dados.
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
    run_title.font.color.rgb = RGBColor(0x78, 0x35, 0x0F) # Dourado/Amarelo Valora Escuro

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = p_sub.add_run("Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)\nSistema Valora: Ferramenta de Apoio a Investimentos — Versão 5.0")
    run_sub.font.size = Pt(12)
    run_sub.font.bold = True
    run_sub.font.color.rgb = RGBColor(0xD9, 0x77, 0x06)

    # Tabela de Metadados
    meta_table = doc.add_table(rows=6, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Sistema Avaliado:", "Valora: Ferramenta de Apoio a Investimentos"),
        ("Versão do Sistema:", "5.0 (Ambiente de Produção Web — Supabase / PostgreSQL)"),
        ("Data da Execução:", "16 de novembro de 2026"),
        ("Avaliador / Autor:", "Gustavo de Almeida Sousa (8º Período — Engenharia de Software)"),
        ("Autores do Valora:", "Lucas Freitas Fé Silva, David Oliveira, Ricardo Gabriel e Maria Eduarda Viana"),
        ("Orientadora / Disciplina:", "Profª. Dianne Dias Silva — Prática em Desenvolvimento de Software (UNIFAN)")
    ]
    for i, (k, v) in enumerate(meta_data):
        row = meta_table.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.2)
        c1.width = Inches(4.6)
        c0.paragraphs[0].add_run(k).bold = True
        c1.paragraphs[0].add_run(v)
        set_cell_background(c0, "FEF3C7") # Amarelo/âmbar claro
        set_cell_background(c1, "FFFBEB")
        set_cell_margins(c0, 50, 50, 100, 100)
        set_cell_margins(c1, 50, 50, 100, 100)

    doc.add_paragraph()

    # 1. INTRODUÇÃO
    h1 = doc.add_paragraph()
    r = h1.add_run("1. INTRODUÇÃO E ESCOPO DA 5ª BATERIA")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x78, 0x35, 0x0F)

    doc.add_paragraph(
        "Este relatório documenta a execução formal da 5ª Bateria de Testes do sistema Valora, plataforma de gestão de investimentos e suporte à decisão mobiliária. As avaliações tiveram como escopo prioritário a integridade das informações cadastrais do perfil, a reavaliação da duplicidade de carteiras homônimas (defeito persistente) e o tratamento de estados vazios (empty states) na exportação analítica de arquivos CSV de rentabilidade."
    )

    # 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO
    h2 = doc.add_paragraph()
    r = h2.add_run("2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DOS TESTES")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x78, 0x35, 0x0F)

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
        set_cell_background(cell, "78350F")
        set_cell_margins(cell, 60, 60, 80, 80)

    ct_data = [
        ("CT-01\n(RF-002, RNF-001)", "Cadastrar telefone inválido (1111111111) no perfil.", "Exigir máscara e validação de DDD e padrão nacional/E.164.", "Aceitou número fictício e salvou com mensagem de sucesso.", "Reprovado"),
        ("CT-02\n(RF-020, RN-010)", "Cadastrar nova carteira com nome idêntico (Minha Carteira).", "Bloquear com mensagem de duplicidade para a mesma conta.", "Criou segunda carteira idêntica, gerando dois cards homônimos.", "Reprovado"),
        ("CT-03\n(RF-023, RNF-004)", "Exportar CSV de Rentabilidade em conta sem movimentação.", "Botão Exportar CSV desabilitado (disabled) em estado vazio.", "Botão ativo permitindo baixar arquivo CSV vazio/sem dados.", "Reprovado"),
        ("CT-04\n(RF-002, RF-005)", "Sessão autenticada e navegação entre abas principais.", "Manter sessão JWT e rotas operacionais sem deslogar.", "Autenticação preservada e navegação fluida entre os módulos.", "Aprovado"),
        ("CT-05\n(RF-006, RF-020)", "Lançamento manual de compra de ações B3 e consolidação.", "Atualizar patrimônio total e preço médio nas posições.", "Cálculos patrimoniais exibidos com exatidão matemática.", "Aprovado"),
        ("CT-06\n(RNF-004, Seção 6.2)", "Contraste e ergonomia do modo escuro (Dark Theme).", "Elementos legíveis e boa contenção visual da barra lateral.", "Interface escura uniforme com bom contraste e usabilidade.", "Aprovado")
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
    r.font.color.rgb = RGBColor(0x78, 0x35, 0x0F)

    # Defeito 01
    p_def1 = doc.add_paragraph()
    r = p_def1.add_run("🔴 Registro de Defeito: VAL5-DEF01")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    def1_details = [
        ("Título:", "Ausência de validação sintática e semântica no campo de telefone de perfil, permitindo o cadastro de números inexistentes e fora de padrão (1111111111)."),
        ("Passos para Reprodução:", "1. Acessar https://investvalora.vercel.app/ autenticado.\n2. Abrir o menu 'Perfil e conta' e a aba 'Meus dados'.\n3. Preencher o campo 'Telefone (opcional)' com '1111111111'.\n4. Clicar em 'Salvar dados'.\n5. Observar a confirmação de atualização."),
        ("Resultado Esperado:", "O sistema deve rejeitar números inválidos e exigir formato com DDD (11-99) e 8 ou 9 dígitos ou padrão internacional E.164 (+DDI)."),
        ("Resultado Obtido:", "O sistema aceitou o número fictício '1111111111', persistiu no banco e exibiu mensagem de sucesso em verde: 'Dados pessoais atualizados.'."),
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
        r_cap = p_cap.add_run("Figura 1: Evidência do Defeito VAL5-DEF01 — Número de telefone inválido (1111111111) aceito sem validação.")
        r_cap.font.size = Pt(9)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    doc.add_paragraph()

    # Defeito 02
    p_def2 = doc.add_paragraph()
    r = p_def2.add_run("🔴 Registro de Defeito: VAL5-DEF02 (Persistente da 3ª e 4ª Bateria)")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    def2_details = [
        ("Título:", "Sistema permite a criação de múltiplas carteiras com o mesmo nome (Minha Carteira), gerando duplicidade crítica e ambiguidade no seletor global."),
        ("Passos para Reprodução:", "1. Acessar a tela Carteiras (/carteiras).\n2. Observar a carteira existente 'Minha Carteira'.\n3. Clicar em '+ Nova carteira'.\n4. Informar exatamente o mesmo nome 'Minha Carteira' e salvar.\n5. Inspecionar os cartões gerados."),
        ("Resultado Esperado:", "O sistema deve barrar a criação com regra de unicidade de nome por usuário, alertando que a carteira já existe."),
        ("Resultado Obtido:", "O sistema permitiu cadastrar uma segunda carteira idêntica 'Minha Carteira', exibindo dois cards homônimos na interface."),
        ("Severidade:", "Alta (Persistente)"),
        ("Prioridade:", "Alta"),
        ("Status:", "Aberto (Persistente desde a 3ª Bateria)")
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
        r_cap = p_cap.add_run("Figura 2: Evidência do Defeito VAL5-DEF02 — Carteiras duplicadas com o mesmo nome ('Minha Carteira').")
        r_cap.font.size = Pt(9)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    doc.add_paragraph()

    # Defeito 03
    p_def3 = doc.add_paragraph()
    r = p_def3.add_run("🔴 Registro de Defeito: VAL5-DEF03")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    def3_details = [
        ("Título:", "Botão 'Exportar CSV' habilitado e funcional no módulo de Rentabilidade em carteiras sem dados estatísticos ou movimentações no período."),
        ("Passos para Reprodução:", "1. Acessar a aba Desempenho e o submenu Rentabilidade.\n2. Constatar as mensagens de estado vazio: 'Sem dados no período' e 'Sem dados suficientes para a tabela mensal'.\n3. Localizar o botão 'Exportar CSV' no canto superior direito.\n4. Clicar sobre o botão ativo."),
        ("Resultado Esperado:", "O botão Exportar CSV deve estar desabilitado (disabled) com estilo atenuado em estados vazios onde não há dados."),
        ("Resultado Obtido:", "O botão permanece ativo e interativo, disparando o download de um arquivo CSV vazio e sem métricas."),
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
        doc.add_picture(IMG_DEF03, width=Inches(5.5))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figura 3: Evidência do Defeito VAL5-DEF03 — Botão 'Exportar CSV' habilitado em tela sem dados de rentabilidade.")
        r_cap.font.size = Pt(9)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    doc.add_paragraph()

    # 4. QUADRO RESUMO
    h4 = doc.add_paragraph()
    r = h4.add_run("4. QUADRO RESUMO E CONCLUSÃO DA 5ª BATERIA")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x78, 0x35, 0x0F)

    table_res = doc.add_table(rows=5, cols=2)
    table_res.alignment = WD_TABLE_ALIGNMENT.CENTER
    res_data = [
        ("Total de Casos de Teste Executados:", "6 cenários formais mapeados"),
        ("Casos Aprovados:", "3 casos (50,0% de conformidade com a ERS)"),
        ("Casos Reprovados:", "3 casos (50,0% de taxa de falhas)"),
        ("Total de Defeitos Registrados no Bloco 4:", "3 defeitos (VAL5-DEF01, VAL5-DEF02 e VAL5-DEF03)"),
        ("Classificação Crítica:", "1 defeito persistente de alta severidade (Carteiras homônimas) e 2 novos defeitos médios.")
    ]
    for i, (k, v) in enumerate(res_data):
        row = table_res.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(3.2)
        c1.width = Inches(3.6)
        c0.paragraphs[0].add_run(k).bold = True
        c1.paragraphs[0].add_run(v)
        set_cell_background(c0, "FEF3C7")
        set_cell_background(c1, "FFFBEB")
        set_cell_margins(c0, 50, 50, 100, 100)
        set_cell_margins(c1, 50, 50, 100, 100)

    doc.save(DOCX_PATH)
    print(f"✅ Documento Word (.docx) gerado em: {DOCX_PATH}")

def generate_pdf():
    img_def01_b64 = get_base64_image(IMG_DEF01)
    img_def02_b64 = get_base64_image(IMG_DEF02)
    img_def03_b64 = get_base64_image(IMG_DEF03)

    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Relatório de Testes — 5ª Bateria Valora</title>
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
                content: "Valora: Apoio a Investimentos — 5ª Bateria de Testes (UNIFAN)";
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
            border-bottom: 2.5px solid #D97706;
            padding-bottom: 6px;
            margin-bottom: 10px;
        }}

        .header-title {{
            font-size: 16pt;
            font-weight: bold;
            color: #78350F;
            margin: 0 0 2px 0;
            letter-spacing: 0.5px;
        }}

        .header-subtitle {{
            font-size: 9.5pt;
            font-weight: bold;
            color: #D97706;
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
            background-color: #FEF3C7;
            font-weight: bold;
            color: #92400E;
            width: 28%;
        }}

        .meta-value {{
            background-color: #FFFBEB;
            color: #1F2937;
        }}

        h2 {{
            font-size: 10.5pt;
            font-weight: bold;
            color: #78350F;
            border-left: 4px solid #D97706;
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
            background-color: #78350F;
            color: #FFFFFF;
            padding: 4px 5px;
            font-weight: bold;
            text-align: left;
            border: 1px solid #78350F;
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
            max-height: 185px;
            border: 1px solid #D1D5DB;
            border-radius: 5px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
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
            background-color: #FEF3C7;
            font-weight: bold;
            color: #92400E;
            width: 45%;
        }}

        .summary-val {{
            background-color: #FFFBEB;
        }}

        .page-break {{
            page-break-before: always;
        }}
    </style>
</head>
<body>

    <div class="header-box">
        <div class="header-title">Relatório de Testes de Software — 5ª Bateria</div>
        <div class="header-subtitle">Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)<br>Sistema Valora: Ferramenta de Apoio a Investimentos — Versão 5.0</div>
    </div>

    <table class="meta-table">
        <tr>
            <td class="meta-label">Sistema Avaliado:</td>
            <td class="meta-value">Valora: Ferramenta de Apoio a Investimentos</td>
        </tr>
        <tr>
            <td class="meta-label">Versão do Sistema:</td>
            <td class="meta-value">5.0 (Ambiente de Produção Web — Supabase / PostgreSQL)</td>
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
            <td class="meta-label">Autores do Valora:</td>
            <td class="meta-value">Lucas Freitas Fé Silva, David Oliveira, Ricardo Gabriel e Maria Eduarda Viana</td>
        </tr>
        <tr>
            <td class="meta-label">Orientadora / Disciplina:</td>
            <td class="meta-value">Profª. Dianne Dias Silva — Prática em Desenvolvimento de Software (UNIFAN)</td>
        </tr>
    </table>

    <h2>1. Introdução e Escopo da 5ª Bateria</h2>
    <p>
        O presente relatório registra a execução técnica da <strong>5ª Bateria de Testes do sistema Valora</strong>, conduzida no ambiente web de produção (<code>https://investvalora.vercel.app/</code>). A avaliação segue as diretrizes do documento <em>Instrução.md</em>, englobando a verificação de requisitos no <strong>Bloco 3</strong> e o levantamento analítico com evidências de tela no <strong>Bloco 4</strong>.
    </p>
    <p>
        O foco principal desta bateria concentrou-se na robustez das regras de validação cadastrais em formulários de perfil, na reavaliação da unicidade e segregação de carteiras de investimento (defeito de homonímia persistente) e na consistência ergonômica de botões de ação e exportação analítica frente a estados vazios de dados.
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
                <td><strong>CT-01</strong><br><small>RF-002<br>RNF-001</small></td>
                <td>1. Acessar <code>Perfil e conta > Meus dados</code>.<br>2. Digitar <code>1111111111</code> no campo Telefone.<br>3. Salvar alterações.</td>
                <td>Exigir validação sintática estrita com máscara, DDD válido e 8/9 dígitos, ou código internacional E.164.</td>
                <td>O sistema aceitou o número fictício <code>1111111111</code> e salvou com mensagem de sucesso "Dados pessoais atualizados.".</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-02</strong><br><small>RF-020<br>RN-010</small></td>
                <td>1. Acessar <code>Carteiras</code>.<br>2. Clicar em <code>+ Nova carteira</code>.<br>3. Informar nome idêntico (<code>Minha Carteira</code>).</td>
                <td>Bloquear a criação informando que já existe carteira cadastrada com este nome para a mesma conta de usuário.</td>
                <td>Permitiu cadastrar uma segunda carteira homônima, exibindo dois cards com o mesmo título "Minha Carteira".</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-03</strong><br><small>RF-023<br>RNF-004</small></td>
                <td>1. Acessar <code>Desempenho > Rentabilidade</code>.<br>2. Observar tela sem dados no período.<br>3. Clicar em <code>Exportar CSV</code>.</td>
                <td>Botão de exportação deve permanecer desabilitado (disabled) em estado vazio (empty state).</td>
                <td>Botão Exportar CSV ativo e clicável, realizando download de arquivo CSV vazio/sem dados estatísticos.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-04</strong><br><small>RF-002<br>RF-005</small></td>
                <td>1. Autenticar usuário <code>Gustavo Sousa</code>.<br>2. Navegar entre abas Início, Ativos, Carteiras e Desempenho.</td>
                <td>Sessão JWT mantida sem perdas de autenticação entre as rotas da plataforma.</td>
                <td>Navegação estável e preservação contínua de sessão autenticada em todos os módulos.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-05</strong><br><small>RF-006<br>RF-020</small></td>
                <td>1. Registrar compra manual de ações B3.<br>2. Conferir exibição em Ativos > Posições.</td>
                <td>Registro salvo na carteira selecionada e atualização do preço médio e patrimônio.</td>
                <td>Posição consolidada e exibida com fidelidade matemática e cotações da B3.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-06</strong><br><small>RNF-004<br>Seção 6.2</small></td>
                <td>1. Inspecionar contraste e layout no modo escuro.<br>2. Alternar expansão do menu lateral.</td>
                <td>Legibilidade cromática adequada (WCAG) e transições suaves de layout.</td>
                <td>Tema escuro homogêneo, tipografia nítida e barra lateral fluida.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
        </tbody>
    </table>

    <div class="page-break"></div>

    <h2>3. Bloco 4: Registro e Classificação de Defeitos</h2>

    <!-- DEFEITO 01 -->
    <div class="defect-box">
        <div class="defect-title">🔴 Defeito 01 (VAL5-DEF01) — Ausência de validação sintática e semântica no campo de telefone de perfil</div>
        <div class="defect-field"><strong>Passos para Reprodução:</strong>
            <ol style="margin: 3px 0 5px 18px; padding: 0;">
                <li>Acessar a plataforma web Valora (<code>https://investvalora.vercel.app/</code>) com login autenticado.</li>
                <li>No menu de navegação, selecionar a opção <strong>Perfil e conta</strong>.</li>
                <li>Na seção <strong>Meus dados</strong>, localizar o campo <strong>Telefone (opcional)</strong>.</li>
                <li>Digitar a sequência de dez dígitos iguais repetidos: <code>1111111111</code>.</li>
                <li>Clicar no botão roxo <strong>Salvar dados</strong> e observar a resposta.</li>
            </ol>
        </div>
        <div class="defect-field"><strong>Resultado Esperado:</strong> O sistema deve validar a consistência do número de contato (exigir máscara telefônica, validar DDD e quantidade de dígitos, ou código internacional E.164 com +DDI), rejeitando sequências repetidas ou inválidas com mensagem de erro explicativa.</div>
        <div class="defect-field"><strong>Resultado Obtido:</strong> O sistema persistiu o valor <code>1111111111</code> no banco de dados e exibiu a confirmação em verde <em>"Dados pessoais atualizados."</em>, permitindo o armazenamento de números de contato manifestamente fictícios.</div>
        <div class="defect-field"><strong>Severidade:</strong> Média &nbsp;|&nbsp; <strong>Prioridade:</strong> Média &nbsp;|&nbsp; <strong>Status:</strong> Aberto</div>
        
        <div class="evidence-img-container">
            <img class="evidence-img" src="{img_def01_b64}" alt="Evidência VAL5-DEF01" />
            <div class="evidence-caption">Figura 1: Evidência do Defeito VAL5-DEF01 — Número de telefone fictício (1111111111) aceito sem validação.</div>
        </div>
    </div>

    <div class="page-break"></div>

    <!-- DEFEITO 02 -->
    <div class="defect-box">
        <div class="defect-title">🔴 Defeito 02 (VAL5-DEF02 — Persistente) — Criação de carteiras duplicadas com o mesmo nome gerando ambiguidade</div>
        <div class="defect-field"><strong>Passos para Reprodução:</strong>
            <ol style="margin: 3px 0 5px 18px; padding: 0;">
                <li>Acessar a aba <strong>Carteiras</strong> no menu lateral.</li>
                <li>Observar a carteira principal já existente (<strong>Minha Carteira</strong>).</li>
                <li>Clicar no botão <strong>+ Nova carteira</strong>.</li>
                <li>Preencher exatamente o mesmo nome já cadastrado: <code>Minha Carteira</code>.</li>
                <li>Salvar a nova carteira e inspecionar a listagem.</li>
            </ol>
        </div>
        <div class="defect-field"><strong>Resultado Esperado:</strong> O sistema deve aplicar restrição de unicidade por usuário (case-insensitive e trim), recusando o cadastro com mensagem explicativa: <em>"Já existe uma carteira cadastrada com este nome."</em>.</div>
        <div class="defect-field"><strong>Resultado Obtido:</strong> O defeito apontado nas baterias anteriores continua ativo: foi permitida a criação de uma segunda carteira homônima, exibindo dois cards com o mesmo nome "Minha Carteira" e gerando grave ambiguidade no seletor global.</div>
        <div class="defect-field"><strong>Severidade:</strong> Alta (Persistente) &nbsp;|&nbsp; <strong>Prioridade:</strong> Alta &nbsp;|&nbsp; <strong>Status:</strong> Aberto</div>

        <div class="evidence-img-container">
            <img class="evidence-img" src="{img_def02_b64}" alt="Evidência VAL5-DEF02" />
            <div class="evidence-caption">Figura 2: Evidência do Defeito VAL5-DEF02 — Dois cards homônimos com o nome "Minha Carteira".</div>
        </div>
    </div>

    <div class="page-break"></div>

    <!-- DEFEITO 03 -->
    <div class="defect-box">
        <div class="defect-title">🔴 Defeito 03 (VAL5-DEF03) — Botão "Exportar CSV" habilitado no módulo de Rentabilidade em conta sem dados</div>
        <div class="defect-field"><strong>Passos para Reprodução:</strong>
            <ol style="margin: 3px 0 5px 18px; padding: 0;">
                <li>No menu lateral, acessar a seção <strong>Desempenho</strong> e selecionar a aba <strong>Rentabilidade</strong>.</li>
                <li>Constatar que a conta não possui histórico nem movimentações no período (<em>"Sem dados no período"</em>).</li>
                <li>Localizar o botão de ação <strong>Exportar CSV</strong> no canto superior direito.</li>
                <li>Observar que o botão está habilitado e clicar sobre ele.</li>
            </ol>
        </div>
        <div class="defect-field"><strong>Resultado Esperado:</strong> Em conformidade com as diretrizes de usabilidade para estados vazios (<em>empty states</em>), o botão <strong>Exportar CSV</strong> deve permanecer desabilitado (<code>disabled</code>) com estilo visual atenuado e cursor <code>not-allowed</code> quando não houver dados no período.</div>
        <div class="defect-field"><strong>Resultado Obtido:</strong> O botão permanece plenamente ativo e clicável, disparando o download de um arquivo CSV vazio e sem valor estatístico para o investidor.</div>
        <div class="defect-field"><strong>Severidade:</strong> Média &nbsp;|&nbsp; <strong>Prioridade:</strong> Média &nbsp;|&nbsp; <strong>Status:</strong> Aberto</div>

        <div class="evidence-img-container">
            <img class="evidence-img" src="{img_def03_b64}" alt="Evidência VAL5-DEF03" />
            <div class="evidence-caption">Figura 3: Evidência do Defeito VAL5-DEF03 — Botão "Exportar CSV" ativo em tela com mensagens de ausência de dados.</div>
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
            <td class="summary-val"><strong>3 casos (50,0% de conformidade com a ERS)</strong></td>
        </tr>
        <tr>
            <td class="summary-label">Casos Reprovados:</td>
            <td class="summary-val"><strong>3 casos (50,0% de taxa de falhas)</strong></td>
        </tr>
        <tr>
            <td class="summary-label">Total de Defeitos Registrados (Bloco 4):</td>
            <td class="summary-val"><strong>3 defeitos (VAL5-DEF01, VAL5-DEF02 e VAL5-DEF03)</strong></td>
        </tr>
        <tr>
            <td class="summary-label">Recomendações Prioritárias:</td>
            <td class="summary-val">1. Implementar regex e máscara no campo de telefone;<br>2. Adicionar constraint UNIQUE(user_id, lower(trim(nome))) no Supabase/PostgreSQL para carteiras;<br>3. Desabilitar o botão Exportar CSV quando a lista de métricas estiver vazia.</td>
        </tr>
    </table>

</body>
</html>
"""
    with open(PDF_PATH, "wb") as f:
        weasyprint.HTML(string=html_content).write_pdf(f)
    print(f"✅ Documento PDF gerado com sucesso em: {PDF_PATH}")

if __name__ == "__main__":
    print("🚀 Iniciando geração dos relatórios da 5ª Bateria do Valora...")
    generate_markdown()
    generate_docx()
    generate_pdf()
    print("🎉 Todos os relatórios do Valora foram gerados com êxito!")
