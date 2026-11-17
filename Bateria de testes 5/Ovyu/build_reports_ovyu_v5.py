# -*- coding: utf-8 -*-
"""
Script de Geração dos Relatórios da 5ª Bateria de Testes do Ovyu (v5.0)
Gera os formatos Markdown (.md), Microsoft Word (.docx) e Adobe PDF (.pdf)
Atende com rigor metodológico às instruções da UNIFAN (Instrução.md):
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
import pypdf

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EVIDENCIAS_DIR = os.path.join(BASE_DIR, "evidencias")
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Ovyu_V5.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Ovyu_V5.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes Ovyu V5.pdf")

# Imagens de evidências
IMG_DEF01 = os.path.join(EVIDENCIAS_DIR, "DEF01_nome_usuario_uma_letra_ola_t.png")
IMG_DEF02 = os.path.join(EVIDENCIAS_DIR, "DEF02_senha_fraca_sem_caractere_especial.png")
IMG_DEF03 = os.path.join(EVIDENCIAS_DIR, "DEF03_email_ficticio_gmailll_sem_confirmacao.png")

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

**Sistema Avaliado:** Ovyu — Centralização e Gestão Pessoal de Informações de Saúde  
**Versão Avaliada:** 5.0 (Aplicativo Android Nativo — Jetpack Compose / Room SQLite)  
**Ambiente de Teste:** Dispositivo Móvel Android Físico / APK Nativo Ovyu  
**Data da Execução:** 17 de novembro de 2026  
**Autor do Sistema Avaliado:** Gabriel Ribeiro Miranda Fagundes  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos Ovyu v1.0, Relatório da 4ª Bateria e Instrução Normativa PDS Bloco 3 e Bloco 4  

---

## 1. Caracterização do Sistema e Metodologia da 5ª Bateria

O **Ovyu** é uma aplicação móvel Android voltada à gestão pessoal da saúde do paciente, concebida para centralizar prontuários médicos, histórico de consultas, resultados de exames laboratoriais, medicamentos contínuos e registros diários de sintomas, com persistência local em SQLite (Room).

### Objetivos da 5ª Bateria de Testes:
1. **Auditoria de Integridade e Validação Cadastral (`RF-001` / `RNF-005` / `RNF-013`):** Avaliar o formulário de cadastro de novos usuários ("Crie sua conta!"), inspecionando restrições de tamanho mínimo no campo de nome e rejeição de dados unicaracteres.
2. **Avaliação da Política de Segurança de Senhas em Prontuário Clínico (`RF-001` / `RNF-001`):** Inspecionar se o aplicativo exige complexidade alfanumérica mínima com caracteres especiais para proteger dados sensíveis de saúde (conformidade com LGPD).
3. **Auditoria de Confirmação e Ativação de Contas (`RF-001` / `RNF-002`):** Verificar a aplicação de mecanismos de verificação de titularidade de e-mail antes da liberação de acesso operacional ao prontuário médico.
4. **Homologação e Reteste de Agendamento de Consultas:** Conferir o bloqueio de datas retroativas no passado em novos agendamentos clínicos.

---

## 2. Bloco 3: Especificação e Execução dos Testes

Abaixo apresenta-se o quadro consolidado dos **6 casos de teste** executados na versão 5.0:

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-001<br>RNF-005<br>RNF-013 | 1. Acessar "Crie sua conta!".<br>2. Preencher Nome com apenas a letra "t".<br>3. Submeter cadastro e verificar mensagem de boas-vindas. | Rejeitar a submissão, exigindo nome próprio válido com tamanho mínimo (ao menos 2 a 3 caracteres alfabéticos). | Sistema aceitou o nome unicaractere "t" e realizou o cadastro com sucesso, saudando o paciente como "Olá, t!". | **Reprovado** | **OVY5-DEF01** |
| **CT-02** | RF-001<br>RNF-001 | 1. No cadastro, preencher senha fraca e trivial ("teste123") sem maiúsculas ou símbolos.<br>2. Submeter formulário. | Exigir política de senha forte (mín. 8 caracteres, maiúsculas, minúsculas, números e caracteres especiais). | Aplicativo aceitou a senha trivial "teste123" sem exigir caracteres especiais ou complexidade alfanumérica. | **Reprovado** | **OVY5-DEF02** |
| **CT-03** | RF-001<br>RNF-002 | 1. Informar e-mail com domínio inválido ("teste@gmailll.com").<br>2. Submeter cadastro e verificar ativação. | Reter a conta em estado pendente até confirmação de titularidade por e-mail (link ou código OTP). | Cadastro concluído instantaneamente com e-mail falso com autologin direto na tela inicial sem verificação. | **Reprovado** | **OVY5-DEF03** |
| **CT-04** | RF-002<br>RNF-004 | 1. Acessar tela inicial do aplicativo.<br>2. Verificar atalhos de Sintomas, Medicamentos, Consultas e Exames. | Renderização fluida da tela inicial com banner "Sua saúde em um só lugar" e atalhos operacionais funcionais. | Interface inicial carregada perfeitamente com cartões de acesso rápido intuitivos e navegação funcional. | **Aprovado** | *Cenário Íntegro* |
| **CT-05** | RF-006<br>UC-04 | 1. Acessar Consultas > Nova consulta.<br>2. Tentar selecionar data retroativa no passado. | Bloquear seleção de datas passadas para novos agendamentos clínicos. | Seletor de data bloqueia com sucesso dias anteriores à data atual, mantendo a integridade homologada. | **Aprovado** | *Reteste Homologado* |
| **CT-06** | RF-NAV-001<br>RNF-004 | 1. Alternar entre as 4 abas da barra inferior de navegação (Início, Saúde, Histórico, Perfil). | Transições suaves e instantâneas sem travamento ou perda de estado da sessão local do paciente. | Navegação inferior perfeitamente responsiva e fluida em todo o aplicativo mobile Android. | **Aprovado** | *Cenário Íntegro* |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (OVY5-DEF01)
* **Título:** Ausência de validação de tamanho mínimo no campo Nome de usuário no cadastro (aceita entrada unicaractere `"t"`).
* **Caso de Teste Relacionado:** CT-01
* **Requisitos Violados:** RF-001 (Cadastro de Usuário), RNF-005 (Integridade de Dados Cadastrais) e RNF-013 (Validação e Mensagens Claras para Campos Inválidos).
* **Ambiente de Ocorrência:** Tela "Crie sua conta!" / Tela Inicial "Olá, t!".
* **Passos para Reprodução:**
  1. Abrir o aplicativo Ovyu e acionar a opção de criar nova conta.
  2. No primeiro campo de entrada (**Nome**), digitar unicamente uma letra: `t`.
  3. Preencher e-mail e senhas.
  4. Marcar a caixa de concordância com os Termos de Uso.
  5. Tocar no botão azul **Cadastrar**.
  6. Observar a tela inicial carregada após o cadastro.
* **Resultado Esperado:** O formulário deve exigir nome próprio de identificação do paciente consistente com registros médicos, rejeitando entradas de apenas uma letra e exigindo ao menos 2 a 3 caracteres alfabéticos (ex.: regex `^[A-Za-zÀ-ÖØ-öø-ÿ\s]{2,}$`), apresentando aviso impeditivo em caso de não conformidade.
* **Resultado Obtido:** O aplicativo aceitou o valor unicaractere `t` sem qualquer aviso de erro, cadastrou a conta e redirecionou para o painel principal exibindo a saudação formal: *"Olá, t! Como você está se sentindo hoje?"*.
* **Evidência do Defeito:**
  * `evidencias/DEF01_nome_usuario_uma_letra_ola_t.png`
* **Severidade:** **Média** (Falha de validação que permite inserção de dados inconsistentes de identificação de prontuário).
* **Prioridade:** **Alta** (Correção necessária na camada de validação cadastral).
* **Status:** **Aberto**

---

### 🔴 Defeito 02 (OVY5-DEF02)
* **Título:** Ausência de política de complexidade de senha no cadastro de prontuário de saúde (aceita senha fraca `"teste123"` sem caracteres especiais ou maiúsculas).
* **Caso de Teste Relacionado:** CT-02
* **Requisitos Violados:** RF-001 (Autenticação e Cadastro), RNF-001 (Segurança de Acesso e Proteção de Dados Sensíveis de Saúde / LGPD).
* **Ambiente de Ocorrência:** Tela "Crie sua conta!".
* **Passos para Reprodução:**
  1. No formulário de cadastro, preencher os dados de nome e e-mail.
  2. No campo **Senha**, digitar a sequência trivial `teste123`.
  3. No campo **Confirmar senha**, repetir `teste123`.
  4. Tocar no botão **Cadastrar**.
  5. Observar a aceitação das credenciais pelo sistema.
* **Resultado Esperado:** Por se tratar de um aplicativo de prontuário e histórico de saúde pessoal (dados altamente sensíveis amparados pela LGPD), o sistema deve impor política rigorosa de senha: no mínimo 8 caracteres com combinação obrigatória de letras maiúsculas, minúsculas, números e caracteres especiais (`!@#$%^&*`), bloqueando senhas triviais.
* **Resultado Obtido:** O aplicativo aceitou a senha fraca `teste123` sem qualquer resistência, sem exigir caracteres especiais ou maiúsculas, deixando o prontuário vulnerável a ataques de força bruta e enumeração de credenciais.
* **Evidência do Defeito:**
  * `evidencias/DEF02_senha_fraca_sem_caractere_especial.png`
* **Severidade:** **Alta** (Fragilidade de segurança em aplicação que armazena diagnósticos médicos, receitas e sintomas).
* **Prioridade:** **Alta** (Ajuste indispensável na política de segurança do backend e interface).
* **Status:** **Aberto**

---

### 🔴 Defeito 03 (OVY5-DEF03)
* **Título:** Criação de conta e liberação imediata de acesso com e-mail fictício (`teste@gmailll.com`) sem fluxo de confirmação de titularidade ou ativação.
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RF-001 (Cadastro e Autenticação de Usuários), RNF-001 (Segurança de Acesso) e RNF-002 (Proteção contra Contas Espúrias e Fraudes).
* **Ambiente de Ocorrência:** Tela "Crie sua conta!" / Home.
* **Passos para Reprodução:**
  1. No formulário de cadastro, inserir um endereço de e-mail fictício com domínio espúrio (ex.: `teste@gmailll.com`).
  2. Preencher os demais campos obrigatórios e tocar em **Cadastrar**.
  3. Observar a resposta e o redirecionamento imediato da aplicação.
* **Resultado Esperado:** O sistema deve exigir confirmação formal de titularidade antes de conceder acesso ao prontuário médico (envio de link de validação ou código numérico de ativação para a caixa postal informada).
* **Resultado Obtido:** O sistema efetuou o cadastro de forma instantânea e realizou autologin direto na tela inicial, concedendo acesso irrestrito para registro de sintomas, medicamentos e exames sem nenhuma comprovação de que o e-mail realmente existe ou pertence ao usuário.
* **Evidência do Defeito:**
  * `evidencias/DEF03_email_ficticio_gmailll_sem_confirmacao.png`
* **Severidade:** **Alta** (Permite proliferação de contas fantasmas e apropriação indevida de cadastros médicos por terceiros).
* **Prioridade:** **Alta** (Necessária para assegurar a idoneidade do prontuário eletrônico).
* **Status:** **Aberto**

---

## 4. Quadro Resumo e Métricas da 5ª Bateria

* **Total de Casos de Teste Executados:** 6 cenários formais mapeados
* **Casos Aprovados:** 3 casos homologados (50,0%)
* **Casos Reprovados:** 3 defeitos formais registrados (50,0%)
* **Casos Bloqueados:** 0 casos bloqueados (0%)
* **Severidade dos Defeitos:** 2 Altas (66,7%) | 1 Média (33,3%)
* **Prioridade de Correção:** 3 Altas (100% dos defeitos)

---

## 5. Recomendações Técnicas de Engenharia de Software

1. **Validação Estrita de Dados Cadastrais:** No esquema de validação do formulário de cadastro, adicionar validação de tamanho mínimo de nome (`minLength: 3`) com filtro alfabético, rejeitando entradas unicaracteres ou compostas apenas por números.
2. **Implementação de Política de Senha Forte:** Exigir no mínimo 8 caracteres com regex que obrigue ao menos uma letra maiúscula, um número e um caractere especial (`(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])`), fornecendo medidor de força de senha visual.
3. **Fluxo de Ativação de Conta por E-mail:** Bloquear o acesso às rotas de saúde enquanto o e-mail não for verificado mediante código OTP ou token de ativação, garantindo conformidade com a LGPD e evitando contas fantasmas.
"""
    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Markdown gerado: {MD_PATH}")

def generate_docx():
    doc = docx.Document()
    
    # Configurar margens: 1.5 cm
    for section in doc.sections:
        section.top_margin = Inches(0.6)
        section.bottom_margin = Inches(0.6)
        section.left_margin = Inches(0.6)
        section.right_margin = Inches(0.6)

    # Cores da paleta Ovyu
    COLOR_PRIMARY = RGBColor(30, 64, 175)   # Deep Blue (#1E40AF)
    COLOR_SECONDARY = RGBColor(37, 99, 235) # Electric Blue (#2563EB)
    COLOR_DARK = RGBColor(31, 41, 55)       # Cinza escuro (#1F2937)
    COLOR_RED = RGBColor(185, 28, 28)       # Vermelho defeito (#B91C1C)

    # Título Principal
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(2)
    run_inst = p_title.add_run("CENTRO UNIVERSITÁRIO ALFREDO NASSER — UNIFAN\n")
    run_inst.font.name = "Arial"
    run_inst.font.size = Pt(10)
    run_inst.font.bold = True
    run_inst.font.color.rgb = RGBColor(107, 114, 128)

    run_title = p_title.add_run("Relatório de Testes de Software — 5ª Bateria (v5.0)")
    run_title.font.name = "Arial"
    run_title.font.size = Pt(16)
    run_title.font.bold = True
    run_title.font.color.rgb = COLOR_PRIMARY

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(2)
    p_sub.paragraph_format.space_after = Pt(10)
    run_sub = p_sub.add_run("Sistema Avaliado: Ovyu — Centralização e Gestão Pessoal de Informações de Saúde\nAvaliação de Cadastro, Segurança de Credenciais e Verificação de Contas Clínicas")
    run_sub.font.name = "Arial"
    run_sub.font.size = Pt(9.5)
    run_sub.font.color.rgb = COLOR_SECONDARY

    # Tabela de Metadados
    meta_table = doc.add_table(rows=4, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Ambiente de Teste:", "Dispositivo Móvel Android Físico / APK Nativo Ovyu (v5.0)"),
        ("Autor do Sistema:", "Gabriel Ribeiro Miranda Fagundes"),
        ("Avaliador Técnico:", "Gustavo de Almeida Sousa (8º Período — Engenharia de Software)"),
        ("Orientação / Disciplina:", "Profª. Dianne Dias Silva — Prática em Desenvolvimento de Software (PDS)")
    ]
    for row_idx, (label, val) in enumerate(meta_data):
        row = meta_table.rows[row_idx]
        cell_lbl, cell_val = row.cells[0], row.cells[1]
        cell_lbl.width = Inches(2.0)
        cell_val.width = Inches(5.2)
        set_cell_background(cell_lbl, "EFF6FF")
        set_cell_background(cell_val, "FAFAFA")
        set_cell_margins(cell_lbl, 50, 50, 100, 100)
        set_cell_margins(cell_val, 50, 50, 100, 100)
        
        p0 = cell_lbl.paragraphs[0]
        p0.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(label)
        r0.font.name = "Arial"
        r0.font.size = Pt(8.5)
        r0.font.bold = True
        r0.font.color.rgb = COLOR_PRIMARY

        p1 = cell_val.paragraphs[0]
        p1.paragraph_format.space_after = Pt(0)
        r1 = p1.add_run(val)
        r1.font.name = "Arial"
        r1.font.size = Pt(8.5)
        r1.font.color.rgb = COLOR_DARK

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # Seção 1: Caracterização
    h1 = doc.add_heading(level=1)
    h1.paragraph_format.space_before = Pt(8)
    h1.paragraph_format.space_after = Pt(4)
    r_h1 = h1.add_run("1. Caracterização do Sistema e Metodologia da 5ª Bateria")
    r_h1.font.name = "Arial"
    r_h1.font.size = Pt(11.5)
    r_h1.font.bold = True
    r_h1.font.color.rgb = COLOR_PRIMARY

    p_intro = doc.add_paragraph()
    p_intro.paragraph_format.space_after = Pt(4)
    p_intro.paragraph_format.line_spacing = 1.15
    r_intro = p_intro.add_run(
        "O Ovyu é um aplicativo móvel voltado ao paciente para gestão pessoal de saúde, agregando consultas, "
        "exames, sintomas e prescrições médicas. A 5ª Bateria de Testes concentrou-se na auditoria da camada de "
        "cadastro e autenticação, avaliando a consistência dos dados de identificação do usuário, a robustez das "
        "senhas frente a dados clínicos sensíveis (LGPD) e o controle contra contas fantasmas sem verificação de e-mail."
    )
    r_intro.font.name = "Arial"
    r_intro.font.size = Pt(8.8)
    r_intro.font.color.rgb = COLOR_DARK

    # Seção 2: Bloco 3
    h2 = doc.add_heading(level=1)
    h2.paragraph_format.space_before = Pt(8)
    h2.paragraph_format.space_after = Pt(4)
    r_h2 = h2.add_run("2. Bloco 3: Especificação e Execução dos Testes")
    r_h2.font.name = "Arial"
    r_h2.font.size = Pt(11.5)
    r_h2.font.bold = True
    r_h2.font.color.rgb = COLOR_PRIMARY

    # Tabela de Casos de Teste
    table_cases = doc.add_table(rows=7, cols=6)
    table_cases.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["ID", "Requisitos", "Procedimento de Teste", "Resultado Esperado", "Resultado Obtido", "Status"]
    col_widths = [Inches(0.6), Inches(1.0), Inches(1.8), Inches(1.6), Inches(1.6), Inches(0.9)]

    hdr_row = table_cases.rows[0]
    for idx, text in enumerate(headers):
        cell = hdr_row.cells[idx]
        cell.width = col_widths[idx]
        set_cell_background(cell, "1E40AF")
        set_cell_margins(cell, 60, 60, 80, 80)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(text)
        r.font.name = "Arial"
        r.font.size = Pt(8)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    cases_data = [
        ("CT-01", "RF-001\nRNF-005\nRNF-013", "Preencher Nome com apenas uma letra ('t') no formulário de cadastro e submeter.", "Rejeitar a submissão, exigindo nome próprio válido com tamanho mínimo (mín. 2-3 chars).", "Sistema aceitou o nome 't' e cadastrou com sucesso, saudando como 'Olá, t!'.", "Reprovado (OVY5-DEF01)"),
        ("CT-02", "RF-001\nRNF-001", "Cadastrar conta com senha fraca e trivial ('teste123') sem maiúsculas ou símbolos.", "Exigir política de senha forte (mín. 8 caracteres, maiúsculas, minúsculas, números e símbolos).", "Aplicativo aceitou a senha trivial sem exigir complexidade alfanumérica mínima.", "Reprovado (OVY5-DEF02)"),
        ("CT-03", "RF-001\nRNF-002", "Cadastrar com e-mail de domínio fictício ('teste@gmailll.com') e verificar ativação.", "Reter conta até confirmação de titularidade do e-mail por link ou código OTP.", "Cadastro concluído instantaneamente com autologin direto sem validação de e-mail.", "Reprovado (OVY5-DEF03)"),
        ("CT-04", "RF-002\nRNF-004", "Acessar tela inicial e verificar atalhos de Sintomas, Medicamentos, Consultas e Exames.", "Renderização fluida com cartões de acesso rápido intuitivos e navegação funcional.", "Interface inicial carregada com excelente contraste e atalhos rápidos operacionais.", "Aprovado"),
        ("CT-05", "RF-006\nUC-04", "Acessar Consultas > Nova consulta e tentar selecionar data retroativa no passado.", "Bloquear seleção de datas passadas para novos agendamentos clínicos.", "Seletor de data impede seleção de dias anteriores à data atual com sucesso.", "Aprovado"),
        ("CT-06", "RF-NAV-001\nRNF-004", "Alternar entre as abas inferiores de navegação (Início, Saúde, Histórico, Perfil).", "Transições suaves e instantâneas sem travamentos ou quebra visual no app Android.", "Navegação inferior perfeitamente responsiva e fluida em todo o aplicativo mobile.", "Aprovado")
    ]

    for row_idx, data in enumerate(cases_data, start=1):
        row = table_cases.rows[row_idx]
        bg_color = "F9FAFB" if row_idx % 2 == 0 else "FFFFFF"
        for col_idx, text in enumerate(data):
            cell = row.cells[col_idx]
            cell.width = col_widths[col_idx]
            set_cell_background(cell, bg_color)
            set_cell_margins(cell, 40, 40, 60, 60)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(text)
            r.font.name = "Arial"
            r.font.size = Pt(7.5)
            if col_idx == 0:
                r.font.bold = True
                r.font.color.rgb = COLOR_PRIMARY
            elif col_idx == 5:
                r.font.bold = True
                if "Reprovado" in text:
                    r.font.color.rgb = COLOR_RED
                    set_cell_background(cell, "FEE2E2")
                else:
                    r.font.color.rgb = RGBColor(6, 95, 70)
                    set_cell_background(cell, "D1FAE5")
            else:
                r.font.color.rgb = COLOR_DARK

    doc.add_page_break()

    # Seção 3: Bloco 4 - Defeitos
    h3 = doc.add_heading(level=1)
    h3.paragraph_format.space_before = Pt(4)
    h3.paragraph_format.space_after = Pt(6)
    r_h3 = h3.add_run("3. Bloco 4: Registro e Classificação de Defeitos")
    r_h3.font.name = "Arial"
    r_h3.font.size = Pt(13)
    r_h3.font.bold = True
    r_h3.font.color.rgb = COLOR_PRIMARY

    # DEF-01
    p_d1 = doc.add_paragraph()
    p_d1.paragraph_format.space_before = Pt(4)
    p_d1.paragraph_format.space_after = Pt(4)
    r_d1 = p_d1.add_run("Defeito 01 (OVY5-DEF01): Ausência de Validação de Tamanho Mínimo no Campo Nome de Usuário (Entrada 't')")
    r_d1.font.name = "Arial"
    r_d1.font.size = Pt(11)
    r_d1.font.bold = True
    r_d1.font.color.rgb = COLOR_RED

    d1_items = [
        ("Caso de Teste Relacionado:", "CT-01"),
        ("Requisitos Violados:", "RF-001 (Cadastro de Usuário), RNF-005 (Integridade de Dados) e RNF-013 (Validação de Formulários)."),
        ("Ambiente de Ocorrência:", "Tela 'Crie sua conta!' / Tela Inicial 'Olá, t!'."),
        ("Passos para Reprodução:", "1. Abrir o app Ovyu e acionar 'Crie sua conta!'.\n2. No campo Nome, digitar unicamente a letra 't'.\n3. Preencher e-mail e senha e tocar em 'Cadastrar'.\n4. Observar a saudação exibida na tela inicial."),
        ("Resultado Esperado:", "O formulário deve exigir nome próprio de identificação válido (ao menos 2 a 3 caracteres alfabéticos), bloqueando valores unicaracteres com mensagem descritiva."),
        ("Resultado Obtido:", "O sistema aceitou o valor 't' sem emitir nenhum aviso impeditivo, cadastrando a conta e saudando o usuário formalmente como 'Olá, t!' na Home."),
        ("Classificação Técnica:", "Severidade: MÉDIA | Prioridade: ALTA | Status: ABERTO")
    ]

    for lbl, txt in d1_items:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.12
        r_l = p.add_run(lbl + " ")
        r_l.font.name = "Arial"
        r_l.font.size = Pt(8.5)
        r_l.font.bold = True
        r_l.font.color.rgb = COLOR_PRIMARY
        r_t = p.add_run(txt)
        r_t.font.name = "Arial"
        r_t.font.size = Pt(8.5)
        r_t.font.color.rgb = COLOR_DARK
        if "Classificação" in lbl:
            r_t.font.bold = True
            r_t.font.color.rgb = COLOR_RED

    if os.path.exists(IMG_DEF01):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(4)
        p_img.paragraph_format.space_after = Pt(2)
        doc.add_picture(IMG_DEF01, width=Inches(3.8))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(6)
        r_cap = p_cap.add_run("Figura 1: Evidência OVY5-DEF01 — Nome 't' aceito no cadastro e saudação 'Olá, t!' na Home.")
        r_cap.font.name = "Arial"
        r_cap.font.size = Pt(7.5)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(107, 114, 128)

    doc.add_page_break()

    # DEF-02
    p_d2 = doc.add_paragraph()
    p_d2.paragraph_format.space_before = Pt(4)
    p_d2.paragraph_format.space_after = Pt(4)
    r_d2 = p_d2.add_run("Defeito 02 (OVY5-DEF02): Ausência de Política de Senha Forte no Cadastro de Prontuário Clínico")
    r_d2.font.name = "Arial"
    r_d2.font.size = Pt(11)
    r_d2.font.bold = True
    r_d2.font.color.rgb = COLOR_RED

    d2_items = [
        ("Caso de Teste Relacionado:", "CT-02"),
        ("Requisitos Violados:", "RF-001 (Autenticação) e RNF-001 (Segurança de Acesso a Dados Clínicos Sensíveis / LGPD)."),
        ("Ambiente de Ocorrência:", "Tela 'Crie sua conta!'."),
        ("Passos para Reprodução:", "1. No formulário de cadastro, preencher o campo Senha com a sequência trivial 'teste123'.\n2. Repetir 'teste123' na confirmação.\n3. Tocar no botão 'Cadastrar'."),
        ("Resultado Esperado:", "O sistema deve exigir senha forte (mínimo 8 caracteres contendo maiúsculas, minúsculas, números e símbolos especiais), bloqueando senhas triviais."),
        ("Resultado Obtido:", "O sistema aceitou a senha trivial 'teste123' sem qualquer exigência de caracteres especiais ou maiúsculas, expondo o prontuário a riscos de invasão."),
        ("Classificação Técnica:", "Severidade: ALTA | Prioridade: ALTA | Status: ABERTO")
    ]

    for lbl, txt in d2_items:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.12
        r_l = p.add_run(lbl + " ")
        r_l.font.name = "Arial"
        r_l.font.size = Pt(8.5)
        r_l.font.bold = True
        r_l.font.color.rgb = COLOR_PRIMARY
        r_t = p.add_run(txt)
        r_t.font.name = "Arial"
        r_t.font.size = Pt(8.5)
        r_t.font.color.rgb = COLOR_DARK
        if "Classificação" in lbl:
            r_t.font.bold = True
            r_t.font.color.rgb = COLOR_RED

    if os.path.exists(IMG_DEF02):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(4)
        p_img.paragraph_format.space_after = Pt(2)
        doc.add_picture(IMG_DEF02, width=Inches(2.5))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(6)
        r_cap = p_cap.add_run("Figura 2: Evidência OVY5-DEF02 — Senha trivial 'teste123' aceita sem símbolos ou maiúsculas.")
        r_cap.font.name = "Arial"
        r_cap.font.size = Pt(7.5)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(107, 114, 128)

    doc.add_page_break()

    # DEF-03 + Resumo e Recomendações
    p_d3 = doc.add_paragraph()
    p_d3.paragraph_format.space_before = Pt(2)
    p_d3.paragraph_format.space_after = Pt(2)
    r_d3 = p_d3.add_run("Defeito 03 (OVY5-DEF03): Criação de Conta com E-mail Fictício (teste@gmailll.com) sem Confirmação de Titularidade")
    r_d3.font.name = "Arial"
    r_d3.font.size = Pt(10.5)
    r_d3.font.bold = True
    r_d3.font.color.rgb = COLOR_RED

    d3_items = [
        ("Caso Relacionado / Requisitos:", "CT-03 | RF-001 (Cadastro), RNF-001 (Segurança) e RNF-002 (Proteção contra Contas Espúrias)."),
        ("Ambiente:", "Tela 'Crie sua conta!' / Tela Inicial."),
        ("Passos para Reprodução:", "1. Preencher campo de e-mail com endereço fictício ('teste@gmailll.com').\n2. Tocar em 'Cadastrar'.\n3. Observar redirecionamento automático."),
        ("Resultado Esperado:", "Reter a conta em estado pendente até que o titular confirme a posse do e-mail através de link ou código OTP."),
        ("Resultado Obtido:", "Cadastro imediato com autologin direto, liberando prontuário de saúde sem nenhuma verificação de titularidade de e-mail."),
        ("Classificação Técnica:", "Severidade: ALTA | Prioridade: ALTA | Status: ABERTO")
    ]

    for lbl, txt in d3_items:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.line_spacing = 1.08
        r_l = p.add_run(lbl + " ")
        r_l.font.name = "Arial"
        r_l.font.size = Pt(8)
        r_l.font.bold = True
        r_l.font.color.rgb = COLOR_PRIMARY
        r_t = p.add_run(txt)
        r_t.font.name = "Arial"
        r_t.font.size = Pt(8)
        r_t.font.color.rgb = COLOR_DARK
        if "Classificação" in lbl:
            r_t.font.bold = True
            r_t.font.color.rgb = COLOR_RED

    if os.path.exists(IMG_DEF03):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(2)
        p_img.paragraph_format.space_after = Pt(1)
        doc.add_picture(IMG_DEF03, width=Inches(3.2))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(4)
        r_cap = p_cap.add_run("Figura 3: Evidência OVY5-DEF03 — Acesso irrestrito concedido com e-mail fictício sem ativação prévia.")
        r_cap.font.name = "Arial"
        r_cap.font.size = Pt(7)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(107, 114, 128)

    # Seção 4: Quadro Resumo
    h4 = doc.add_heading(level=1)
    h4.paragraph_format.space_before = Pt(4)
    h4.paragraph_format.space_after = Pt(2)
    r_h4 = h4.add_run("4. Quadro Resumo e Métricas da 5ª Bateria")
    r_h4.font.name = "Arial"
    r_h4.font.size = Pt(10)
    r_h4.font.bold = True
    r_h4.font.color.rgb = COLOR_PRIMARY

    sum_table = doc.add_table(rows=5, cols=2)
    sum_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sum_data = [
        ("Total de Casos Executados:", "6 cenários formais mapeados"),
        ("Casos Aprovados / Reprovados:", "3 Aprovados (50,0%) | 3 Reprovados (50,0%)"),
        ("Casos Bloqueados:", "0 casos bloqueados (0%)"),
        ("Severidade dos Defeitos:", "2 Altas (66,7%) | 1 Média (33,3%)"),
        ("Prioridade de Correção:", "3 Altas (100% dos defeitos)")
    ]
    for row_idx, (lbl, val) in enumerate(sum_data):
        row = sum_table.rows[row_idx]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(3.0)
        c1.width = Inches(4.2)
        set_cell_background(c0, "EFF6FF")
        set_cell_background(c1, "FAFAFA")
        set_cell_margins(c0, 20, 20, 60, 60)
        set_cell_margins(c1, 20, 20, 60, 60)
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(lbl)
        r0.font.name = "Arial"
        r0.font.size = Pt(7.5)
        r0.font.bold = True
        r0.font.color.rgb = COLOR_PRIMARY
        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(0)
        r1 = p1.add_run(val)
        r1.font.name = "Arial"
        r1.font.size = Pt(7.5)
        r1.font.color.rgb = COLOR_DARK

    # Seção 5: Recomendações
    h5 = doc.add_heading(level=1)
    h5.paragraph_format.space_before = Pt(4)
    h5.paragraph_format.space_after = Pt(2)
    r_h5 = h5.add_run("5. Recomendações Técnicas de Engenharia de Software")
    r_h5.font.name = "Arial"
    r_h5.font.size = Pt(10)
    r_h5.font.bold = True
    r_h5.font.color.rgb = COLOR_PRIMARY

    p_rec = doc.add_paragraph()
    p_rec.paragraph_format.space_after = Pt(2)
    p_rec.paragraph_format.line_spacing = 1.1
    r_rec = p_rec.add_run(
        "1. Validação de Nome e Sanitização: Exigir no mínimo 3 caracteres alfabéticos no campo de Nome, rejeitando entradas unicaracteres.\n"
        "2. Segurança de Senhas e Verificação de E-mail: Impor senha forte com caracteres especiais e exigir confirmação por código OTP antes de liberar o acesso a prontuários e receitas médicas."
    )
    r_rec.font.name = "Arial"
    r_rec.font.size = Pt(7.5)
    r_rec.font.color.rgb = COLOR_DARK

    doc.save(DOCX_PATH)
    print(f"Word gerado: {DOCX_PATH}")

def generate_pdf():
    img1_b64 = get_base64_image(IMG_DEF01)
    img2_b64 = get_base64_image(IMG_DEF02)
    img3_b64 = get_base64_image(IMG_DEF03)

    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Relatório de Testes de Software — 5ª Bateria — Ovyu</title>
    <style>
        @page {{
            size: A4 portrait;
            margin: 1.1cm 1.3cm 1.1cm 1.3cm;
            @bottom-right {{
                content: "Página " counter(page) " de " counter(pages);
                font-family: Arial, sans-serif;
                font-size: 7.5pt;
                color: #6B7280;
            }}
            @bottom-left {{
                content: "Ovyu (v5.0) — 5ª Bateria de Testes | PDS UNIFAN";
                font-family: Arial, sans-serif;
                font-size: 7.5pt;
                color: #6B7280;
            }}
        }}

        body {{
            font-family: Arial, Helvetica, sans-serif;
            color: #1F2937;
            font-size: 8.4pt;
            line-height: 1.25;
            margin: 0;
            padding: 0;
        }}

        .page {{
            page-break-after: always;
            height: 100%;
            display: flex;
            flex-direction: column;
            justify-content: flex-start;
        }}

        .page:last-child {{
            page-break-after: avoid;
        }}

        .header-box {{
            background: linear-gradient(135deg, #1E3A8A 0%, #1E40AF 100%);
            color: #FFFFFF;
            padding: 9px 13px;
            border-radius: 6px;
            margin-bottom: 7px;
        }}

        .inst-title {{
            font-size: 7.8pt;
            font-weight: bold;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            color: #BFDBFE;
            margin-bottom: 2px;
        }}

        .main-title {{
            font-size: 13.5pt;
            font-weight: bold;
            margin: 0 0 2px 0;
        }}

        .sub-title {{
            font-size: 8.3pt;
            color: #DBEAFE;
            margin: 0;
        }}

        .meta-table {{
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 7px;
            font-size: 7.8pt;
        }}

        .meta-table td {{
            padding: 3.5px 6px;
            border: 1px solid #E5E7EB;
        }}

        .meta-lbl {{
            background-color: #EFF6FF;
            font-weight: bold;
            color: #1E40AF;
            width: 25%;
        }}

        .meta-val {{
            background-color: #FAFAFA;
            color: #1F2937;
            width: 75%;
        }}

        h2 {{
            font-size: 9.8pt;
            font-weight: bold;
            color: #1E40AF;
            border-bottom: 1.5px solid #1E40AF;
            padding-bottom: 2px;
            margin: 5px 0 4px 0;
            text-transform: uppercase;
            letter-spacing: 0.3px;
        }}

        .intro-text {{
            font-size: 8pt;
            line-height: 1.22;
            color: #374151;
            margin-bottom: 6px;
            text-align: justify;
        }}

        .cases-table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 7.3pt;
            margin-top: 3px;
        }}

        .cases-table th {{
            background-color: #1E40AF;
            color: #FFFFFF;
            padding: 4px 4px;
            font-weight: bold;
            text-align: left;
            border: 1px solid #1E40AF;
        }}

        .cases-table td {{
            padding: 3.5px 4px;
            border: 1px solid #E5E7EB;
            vertical-align: top;
            line-height: 1.15;
        }}

        .cases-table tr:nth-child(even) {{
            background-color: #F9FAFB;
        }}

        .badge-approved {{
            display: inline-block;
            background-color: #D1FAE5;
            color: #065F46;
            font-weight: bold;
            padding: 2px 4px;
            border-radius: 3px;
            text-align: center;
        }}

        .badge-failed {{
            display: inline-block;
            background-color: #FEE2E2;
            color: #991B1B;
            font-weight: bold;
            padding: 2px 4px;
            border-radius: 3px;
            text-align: center;
        }}

        .defect-box {{
            background-color: #FFFFFF;
            border: 1.2px solid #FCA5A5;
            border-left: 4px solid #DC2626;
            border-radius: 5px;
            padding: 8px 11px;
            margin-bottom: 6px;
        }}

        .defect-title {{
            font-size: 9.6pt;
            font-weight: bold;
            color: #B91C1C;
            margin-bottom: 5px;
        }}

        .defect-field {{
            margin-bottom: 3px;
            font-size: 8pt;
            line-height: 1.2;
        }}

        .defect-field strong {{
            color: #1E40AF;
        }}

        .evidence-img-container {{
            text-align: center;
            margin: 5px 0 3px 0;
        }}

        .evidence-img {{
            max-width: 52%;
            max-height: 225px;
            border: 1px solid #D1D5DB;
            border-radius: 5px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}

        .evidence-img-sm {{
            max-width: 44%;
            max-height: 165px;
            border: 1px solid #D1D5DB;
            border-radius: 5px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}

        .evidence-caption {{
            font-size: 7.2pt;
            font-style: italic;
            color: #4B5563;
            margin-top: 3px;
        }}

        .summary-table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 4px;
            font-size: 7.8pt;
        }}

        .summary-table td {{
            padding: 3px 7px;
            border: 1px solid #E5E7EB;
        }}

        .summary-label {{
            background-color: #EFF6FF;
            font-weight: bold;
            color: #1E40AF;
            width: 38%;
        }}

        .summary-val {{
            background-color: #FAFAFA;
            color: #1F2937;
            width: 62%;
        }}
    </style>
</head>
<body>

    <!-- ==================== PÁGINA 1: CABEÇALHO, INTRODUÇÃO E BLOCO 3 ==================== -->
    <div class="page">
        <div class="header-box">
            <div class="inst-title">Centro Universitário Alfredo Nasser — UNIFAN | Prática em Desenvolvimento de Software</div>
            <div class="main-title">Relatório de Testes de Software — 5ª Bateria (v5.0)</div>
            <div class="sub-title">Sistema Avaliado: Ovyu — Centralização e Gestão Pessoal de Informações de Saúde</div>
        </div>

        <table class="meta-table">
            <tr>
                <td class="meta-lbl">Ambiente de Teste:</td>
                <td class="meta-val">Dispositivo Móvel Android Físico / APK Nativo Ovyu (v5.0)</td>
            </tr>
            <tr>
                <td class="meta-lbl">Autor do Sistema:</td>
                <td class="meta-val">Gabriel Ribeiro Miranda Fagundes</td>
            </tr>
            <tr>
                <td class="meta-lbl">Avaliador Técnico:</td>
                <td class="meta-val"><strong>Gustavo de Almeida Sousa</strong> (8º Período — Engenharia de Software)</td>
            </tr>
            <tr>
                <td class="meta-lbl">Orientação / Data:</td>
                <td class="meta-val">Profª. Dianne Dias Silva | Execução formal em 17 de novembro de 2026</td>
            </tr>
        </table>

        <h2>1. Caracterização do Sistema e Metodologia da 5ª Bateria</h2>
        <div class="intro-text">
            O <strong>Ovyu</strong> é uma aplicação móvel em Android voltada ao paciente, concebida para centralizar prontuários médicos pessoais, agendamentos de consultas, exames laboratoriais e registros diários de sintomas. A 5ª Bateria de Testes avaliou minuciosamente a robustez do fluxo de cadastro e autenticação, inspecionando restrições de tamanho de nome, políticas de complexidade de senhas para dados clínicos sensíveis (LGPD) e controle contra contas espúrias.
        </div>

        <h2>2. Bloco 3: Especificação e Execução dos Testes</h2>
        <table class="cases-table">
            <thead>
                <tr>
                    <th style="width: 7%;">ID</th>
                    <th style="width: 14%;">Requisitos</th>
                    <th style="width: 28%;">Procedimento de Teste</th>
                    <th style="width: 24%;">Resultado Esperado</th>
                    <th style="width: 17%;">Resultado Obtido</th>
                    <th style="width: 10%;">Status</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><strong>CT-01</strong></td>
                    <td>RF-001<br>RNF-005<br>RNF-013</td>
                    <td>1. Em "Crie sua conta!", digitar Nome 't'.<br>2. Submeter formulário e verificar Home.</td>
                    <td>Rejeitar submissão exigindo nome próprio válido (ao menos 2 a 3 caracteres).</td>
                    <td>Sistema aceitou o nome unicaractere 't' e cadastrou com sucesso ("Olá, t!").</td>
                    <td><span class="badge-failed">Reprovado</span><br><small style="font-size:6.3pt; color:#B91C1C;">OVY5-DEF01</small></td>
                </tr>
                <tr>
                    <td><strong>CT-02</strong></td>
                    <td>RF-001<br>RNF-001</td>
                    <td>1. Cadastrar senha trivial 'teste123'.<br>2. Submeter formulário sem símbolos ou maiúsculas.</td>
                    <td>Exigir senha forte (mín. 8 caracteres, maiúsculas, minúsculas, números e símbolos).</td>
                    <td>Aplicativo aceitou a senha trivial 'teste123' sem exigir complexidade mínima.</td>
                    <td><span class="badge-failed">Reprovado</span><br><small style="font-size:6.3pt; color:#B91C1C;">OVY5-DEF02</small></td>
                </tr>
                <tr>
                    <td><strong>CT-03</strong></td>
                    <td>RF-001<br>RNF-002</td>
                    <td>1. Informar e-mail fictício ('teste@gmailll.com').<br>2. Submeter e verificar ativação.</td>
                    <td>Reter a conta em estado pendente até confirmação de titularidade por link/OTP.</td>
                    <td>Cadastro concluído instantaneamente com autologin direto sem verificação de e-mail.</td>
                    <td><span class="badge-failed">Reprovado</span><br><small style="font-size:6.3pt; color:#B91C1C;">OVY5-DEF03</small></td>
                </tr>
                <tr>
                    <td><strong>CT-04</strong></td>
                    <td>RF-002<br>RNF-004</td>
                    <td>1. Acessar tela inicial do aplicativo.<br>2. Inspecionar atalhos de Sintomas, Remédios, Consultas.</td>
                    <td>Renderização fluida com cartões de acesso rápido intuitivos e navegação funcional.</td>
                    <td>Interface inicial carregada com alto contraste e atalhos operacionais responsivos.</td>
                    <td><span class="badge-approved">Aprovado</span></td>
                </tr>
                <tr>
                    <td><strong>CT-05</strong></td>
                    <td>RF-006<br>UC-04</td>
                    <td>1. Acessar Consultas > Nova consulta.<br>2. Tentar selecionar data retroativa no passado.</td>
                    <td>Bloquear seleção de datas passadas para novos agendamentos clínicos.</td>
                    <td>Seletor de data bloqueia com sucesso dias anteriores à data atual.</td>
                    <td><span class="badge-approved">Aprovado</span></td>
                </tr>
                <tr>
                    <td><strong>CT-06</strong></td>
                    <td>RF-NAV-001<br>RNF-004</td>
                    <td>1. Alternar entre as 4 abas da barra inferior (Início, Saúde, Histórico, Perfil).</td>
                    <td>Transições suaves e instantâneas sem travamento ou quebra de layout no Android.</td>
                    <td>Navegação inferior perfeitamente responsiva e fluida em todo o aplicativo mobile.</td>
                    <td><span class="badge-approved">Aprovado</span></td>
                </tr>
            </tbody>
        </table>
    </div>

    <!-- ==================== PÁGINA 2: DEFEITO 01 ==================== -->
    <div class="page">
        <h2>3. Bloco 4: Registro e Classificação de Defeitos</h2>

        <div class="defect-box">
            <div class="defect-title">🔴 Defeito 01 (OVY5-DEF01): Ausência de Validação de Tamanho Mínimo no Campo Nome de Usuário (Entrada 't')</div>
            <div class="defect-field"><strong>Caso de Teste Relacionado:</strong> CT-01</div>
            <div class="defect-field"><strong>Requisitos Violados:</strong> RF-001 (Cadastro de Usuário), RNF-005 (Integridade de Dados) e RNF-013 (Validação de Formulários).</div>
            <div class="defect-field"><strong>Ambiente de Ocorrência:</strong> Tela "Crie sua conta!" / Tela Inicial "Olá, t!".</div>
            <div class="defect-field"><strong>Passos para Reprodução:</strong><br>
                1. Abrir o aplicativo Ovyu e acionar a opção de criar nova conta.<br>
                2. No primeiro campo de entrada (<strong>Nome</strong>), digitar unicamente uma letra: <code>t</code>.<br>
                3. Preencher e-mail e senhas e tocar em <strong>Cadastrar</strong>.<br>
                4. Observar a tela inicial carregada após o cadastro.
            </div>
            <div class="defect-field"><strong>Resultado Esperado:</strong> O formulário deve exigir nome próprio de identificação do paciente consistente com registros médicos, rejeitando entradas de apenas uma letra e exigindo ao menos 2 a 3 caracteres alfabéticos, apresentando aviso impeditivo.</div>
            <div class="defect-field"><strong>Resultado Obtido:</strong> O aplicativo aceitou o valor unicaractere <code>t</code> sem qualquer aviso de erro, cadastrou a conta e redirecionou para o painel principal exibindo a saudação formal: <em>"Olá, t! Como você está se sentindo hoje?"</em>.</div>
            <div class="defect-field"><strong>Classificação Técnica:</strong> Severidade: <span style="color:#B91C1C; font-weight:bold;">MÉDIA</span> | Prioridade: <span style="color:#B91C1C; font-weight:bold;">ALTA</span> | Status: <span style="color:#B91C1C; font-weight:bold;">ABERTO</span></div>
        </div>

        <div class="evidence-img-container">
            <img src="{img1_b64}" class="evidence-img" alt="Evidência do Defeito 01">
            <div class="evidence-caption">Figura 1: Evidência OVY5-DEF01 — Nome 't' aceito no cadastro e saudação 'Olá, t!' na Home.</div>
        </div>
    </div>

    <!-- ==================== PÁGINA 3: DEFEITO 02 ==================== -->
    <div class="page">
        <h2>3. Bloco 4: Registro e Classificação de Defeitos (Continuação)</h2>

        <div class="defect-box">
            <div class="defect-title">🔴 Defeito 02 (OVY5-DEF02): Ausência de Política de Senha Forte no Cadastro de Prontuário Clínico</div>
            <div class="defect-field"><strong>Caso de Teste Relacionado:</strong> CT-02</div>
            <div class="defect-field"><strong>Requisitos Violados:</strong> RF-001 (Autenticação) e RNF-001 (Segurança de Acesso a Dados Clínicos Sensíveis / LGPD).</div>
            <div class="defect-field"><strong>Ambiente de Ocorrência:</strong> Tela "Crie sua conta!".</div>
            <div class="defect-field"><strong>Passos para Reprodução:</strong><br>
                1. No formulário de cadastro, preencher o campo Senha com a sequência trivial <code>teste123</code>.<br>
                2. Repetir <code>teste123</code> na confirmação.<br>
                3. Tocar no botão <strong>Cadastrar</strong>.
            </div>
            <div class="defect-field"><strong>Resultado Esperado:</strong> O sistema deve impor política rigorosa de senha: no mínimo 8 caracteres com combinação obrigatória de maiúsculas, minúsculas, números e caracteres especiais (<code>!@#$%^&*</code>), bloqueando senhas triviais.</div>
            <div class="defect-field"><strong>Resultado Obtido:</strong> O aplicativo aceitou a senha fraca <code>teste123</code> sem qualquer resistência, sem exigir caracteres especiais ou maiúsculas, deixando o prontuário vulnerável a ataques de força bruta.</div>
            <div class="defect-field"><strong>Classificação Técnica:</strong> Severidade: <span style="color:#B91C1C; font-weight:bold;">ALTA</span> | Prioridade: <span style="color:#B91C1C; font-weight:bold;">ALTA</span> | Status: <span style="color:#B91C1C; font-weight:bold;">ABERTO</span></div>
        </div>

        <div class="evidence-img-container">
            <img src="{img2_b64}" class="evidence-img" alt="Evidência do Defeito 02" style="max-width: 32%;">
            <div class="evidence-caption">Figura 2: Evidência OVY5-DEF02 — Senha trivial 'teste123' aceita sem símbolos ou maiúsculas.</div>
        </div>
    </div>

    <!-- ==================== PÁGINA 4: DEFEITO 03, QUADRO RESUMO E RECOMENDAÇÕES ==================== -->
    <div class="page">
        <h2>3. Bloco 4: Registro e Classificação de Defeitos (Continuação)</h2>

        <div class="defect-box" style="margin-bottom: 4px; padding: 6px 10px;">
            <div class="defect-title" style="font-size: 8.8pt; margin-bottom: 3px;">🔴 Defeito 03 (OVY5-DEF03): Criação de Conta com E-mail Fictício (teste@gmailll.com) sem Confirmação de Titularidade</div>
            <div class="defect-field" style="font-size: 7.6pt; margin-bottom: 2px;"><strong>Caso / Requisitos:</strong> CT-03 | RF-001 (Cadastro), RNF-001 (Segurança) e RNF-002 (Proteção contra Contas Espúrias).</div>
            <div class="defect-field" style="font-size: 7.6pt; margin-bottom: 2px;"><strong>Passos:</strong> 1. Inserir e-mail fictício (<code>teste@gmailll.com</code>). 2. Tocar em <strong>Cadastrar</strong>. 3. Observar autologin direto.</div>
            <div class="defect-field" style="font-size: 7.6pt; margin-bottom: 2px;"><strong>Resultado Esperado:</strong> Reter a conta em estado pendente até que o titular confirme a posse do e-mail através de link ou código OTP.</div>
            <div class="defect-field" style="font-size: 7.6pt; margin-bottom: 2px;"><strong>Resultado Obtido:</strong> Cadastro imediato com autologin direto, liberando prontuário de saúde sem nenhuma verificação de titularidade de e-mail.</div>
            <div class="defect-field" style="font-size: 7.6pt; margin-bottom: 1px;"><strong>Classificação:</strong> Severidade: <span style="color:#B91C1C; font-weight:bold;">ALTA</span> | Prioridade: <span style="color:#B91C1C; font-weight:bold;">ALTA</span> | Status: <span style="color:#B91C1C; font-weight:bold;">ABERTO</span></div>
        </div>

        <div class="evidence-img-container" style="margin: 3px 0 2px 0;">
            <img src="{img3_b64}" class="evidence-img-sm" alt="Evidência do Defeito 03" style="max-width: 44%;">
            <div class="evidence-caption" style="font-size: 6.8pt; margin-top: 2px;">Figura 3: Evidência OVY5-DEF03 — Acesso irrestrito concedido com e-mail fictício sem ativação prévia.</div>
        </div>

        <h2>4. Quadro Resumo e Métricas da 5ª Bateria</h2>
        <table class="summary-table">
            <tr>
                <td class="summary-label">Total de Casos de Teste Executados:</td>
                <td class="summary-val"><strong>6 cenários formais mapeados</strong></td>
            </tr>
            <tr>
                <td class="summary-label">Casos Aprovados:</td>
                <td class="summary-val"><strong style="color:#1E40AF;">3 casos homologados (50,0%)</strong></td>
            </tr>
            <tr>
                <td class="summary-label">Casos Reprovados:</td>
                <td class="summary-val"><strong style="color:#B91C1C;">3 defeitos formais registrados (50,0%)</strong></td>
            </tr>
            <tr>
                <td class="summary-label">Casos Bloqueados:</td>
                <td class="summary-val">0 casos bloqueados (0,0%)</td>
            </tr>
            <tr>
                <td class="summary-label">Severidade dos Defeitos:</td>
                <td class="summary-val"><strong>2 Altas (66,7%) | 1 Média (33,3%)</strong></td>
            </tr>
            <tr>
                <td class="summary-label">Prioridade de Correção:</td>
                <td class="summary-val"><strong>3 Altas (100% dos defeitos)</strong></td>
            </tr>
        </table>

        <h2>5. Recomendações Técnicas de Engenharia de Software</h2>
        <div class="intro-text" style="font-size: 7.6pt; line-height: 1.18; margin-bottom: 0;">
            <strong>1. Validação de Nome e Sanitização:</strong> Exigir no mínimo 3 caracteres alfabéticos no campo de Nome, rejeitando entradas unicaracteres ou compostas apenas por números.
            <br>
            <strong>2. Segurança de Senhas e Verificação de E-mail:</strong> Impor senha forte com caracteres especiais e exigir confirmação por código OTP antes de liberar o acesso a prontuários e receitas médicas (LGPD).
        </div>
    </div>

</body>
</html>
"""
    weasyprint.HTML(string=html_content).write_pdf(PDF_PATH)
    print(f"PDF gerado com WeasyPrint: {PDF_PATH}")

if __name__ == "__main__":
    print("Iniciando compilação dos relatórios da 5ª Bateria de Testes — Ovyu...")
    generate_markdown()
    generate_docx()
    generate_pdf()
    
    # Validação do número de páginas
    reader = pypdf.PdfReader(PDF_PATH)
    print(f"Total de páginas no PDF: {len(reader.pages)}")
    print("Compilação concluída com sucesso!")
