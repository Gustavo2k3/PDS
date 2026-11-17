# -*- coding: utf-8 -*-
"""
Script de Geração dos Relatórios da 5ª Bateria de Testes do Sentinel (v5.0)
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
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Sentinel_V5.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Sentinel_V5.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes Sentinel V5.pdf")

# Imagens de evidências
IMG_DEF01 = os.path.join(EVIDENCIAS_DIR, "DEF01_usuario_nome_1_salvo.png")
IMG_DEF02 = os.path.join(EVIDENCIAS_DIR, "DEF02_colaborador_nome_1_salvo.png")
IMG_DEF03 = os.path.join(EVIDENCIAS_DIR, "DEF03_email_gmailll_persistente_usuarios_colaboradores.png")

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

**Sistema Avaliado:** Sentinel: ITAM + RMM (Gestão de Ativos de TI e Monitoramento Remoto)  
**Versão Avaliada:** 5.0 (Quinta Bateria de Testes / Homologação Web e Registro de Defeitos)  
**Ambiente de Teste:** Web Local / Produção (`SentinelWeb` — React 19 / Vite / Node.js)  
**Credenciais de Acesso Utilizadas:** E-mail: `admin@sentinel.com` | Senha: `admin` *(Perfil Administrador)*  
**Data da Execução:** 17 de novembro de 2026  
**Autores do Sistema Avaliado:** Paulo Eduardo Almeida da Silva e João Pedro Azevedo  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos de Software Sentinel v1.1, Relatório da 4ª Bateria e Instrução Normativa PDS Bloco 3 e Bloco 4  

---

## 1. Caracterização do Sistema e Metodologia da 5ª Bateria

O **Sentinel** é uma plataforma corporativa integrada para Gestão de Ativos de TI (*ITAM*) e Monitoramento e Gerenciamento Remoto (*RMM*), abrangendo controle de ciclo de vida de computadores, postos de trabalho, estoque, licenças de software, gestão de colaboradores e governança de usuários administradores e técnicos.

### Objetivos da 5ª Bateria de Testes:
1. **Auditoria de Integridade Cadastral em Gestão de Acessos (`RF-004` / `RNF-006`):** Inspecionar o modal `+ Novo usuário`, avaliando a consistência do campo de nome completo frente a entradas unicaracteres e puramente numéricas.
2. **Avaliação da Governança de Pessoas e Custódia Patrimonial (`RF-008` / `RNF-006`):** Auditar o cadastro de colaboradores corporativos, verificando a validação de identificação para custódia de equipamentos de informática.
3. **Reverificação de Typosquatting em E-mails (Persistente de V3 e V4):** Testar se os formulários cadastrais da aplicação continuam aceitando domínios tipográficos fictícios (`@gmailll.com`) com concessão de senhas temporárias ativas.
4. **Homologação e Reteste de Regras de Integridade Referencial:** Confirmar o bloqueio de exclusão/desativação de colaboradores que possuem ativos sob sua responsabilidade patrimonial (`RN-026`).

---

## 2. Bloco 3: Especificação e Execução dos Testes

Abaixo apresenta-se o quadro consolidado dos **6 casos de teste** executados na versão 5.0:

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-004<br>RNF-006<br>RNF-013 | 1. Acessar Gestão > Usuários > Novo usuário.<br>2. Preencher Nome completo com o dígito "1".<br>3. Atribuir cargo "Técnico" e salvar. | Rejeitar a submissão, exigindo nome próprio válido com tamanho mínimo (mín. 3 caracteres alfabéticos). | Sistema aceitou o número "1" sem aviso de erro, cadastrando o usuário com avatar "1" e status Ativo. | **Reprovado** | **SEN5-DEF01** |
| **CT-02** | RF-008<br>RNF-006 | 1. Acessar Pessoas > Colaboradores > Novo colaborador.<br>2. Preencher Nome com o dígito "1" e salvar. | Bloquear o cadastro, exigindo nome corporativo válido para permitir custódia auditável de patrimônio. | Sistema cadastrou o colaborador "1", gerando inconsistência referencial para vínculo de ativos de TI. | **Reprovado** | **SEN5-DEF02** |
| **CT-03** | RF-004<br>RF-005<br>RNF-006 | 1. Em Usuários e Colaboradores, cadastrar contas com domínio "teste@gmailll.com".<br>2. Salvar registros. | Validar sintaxe e domínio do e-mail, rejeitando erros evidentes de digitação antes de ativar contas. | Sistema aceitou o e-mail em ambos os módulos, gerando contas ativas com "Senha temporária" inacessível. | **Reprovado** | **SEN5-DEF03** |
| **CT-04** | RF-001<br>RF-006 | 1. Autenticar com admin@sentinel.com / admin.<br>2. Navegar entre os módulos da barra lateral. | Sessão autenticada estável com acesso completo a Computadores, Postos, Estoque e Licenças. | Sessão mantida com fluidez e carregamento instantâneo de rotas e contadores. | **Aprovado** | *Cenário Íntegro* |
| **CT-05** | RF-018<br>RF-020 | 1. Acessar Postos de trabalho.<br>2. Verificar tabela e contadores de ocupação (Total, Ocupados, Sem uso). | Renderização precisa de postos físicos com status de ocupação e indicadores sincronizados. | Indicadores de postos operando com integridade e atualização em tempo real. | **Aprovado** | *Reteste Homologado* |
| **CT-06** | RN-026<br>RN-001 | 1. Em Colaboradores, tentar desativar/excluir colaborador que possui computador vinculado. | Bloquear desativação/exclusão enquanto houver equipamento sob responsabilidade do colaborador. | Sistema bloqueia com sucesso a exclusão com alerta impeditivo, garantindo integridade patrimonial. | **Aprovado** | *Reteste Homologado* |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (SEN5-DEF01)
* **Título:** Ausência de validação de tamanho mínimo e consistência alfabética no campo obrigatório "Nome completo \*" no cadastro de Usuários do Sistema (aceita entrada unicaractere numérica `"1"`).
* **Caso de Teste Relacionado:** CT-01
* **Requisitos Violados:** RF-004 (Gestão de Usuários), RNF-006 (Segurança e Integridade Cadastral) e RNF-013 (Validação de Formulários).
* **Ambiente de Ocorrência:** Painel Web — Módulo `Gestão > Usuários` (`Modal Novo Usuário`).
* **Passos para Reprodução:**
  1. No menu lateral, navegar até **Gestão > Usuários**.
  2. Clicar no botão azul **+ Novo usuário**.
  3. No campo obrigatório **Nome completo \***, digitar apenas o caractere numérico `1`.
  4. Preencher e-mail e selecionar o cargo **Técnico** (permissão para cadastrar, editar, entregar e devolver ativos).
  5. Clicar no botão **Salvar**.
  6. Observar a nova linha inserida na tabela de usuários.
* **Resultado Esperado:** O formulário deve exigir nome próprio de identificação consistente com políticas corporativas (ao menos 3 caracteres alfabéticos, ex.: `^[A-Za-zÀ-ÖØ-öø-ÿ\s]{3,}$`), bloqueando entradas compostas unicamente por dígitos e exibindo mensagem de erro impeditiva.
* **Resultado Obtido:** O sistema aceitou o número `1` sem nenhuma crítica cadastral, gravou o registro com sucesso e exibiu o usuário na tabela com o avatar circular azul contendo o número `1`, cargo de Técnico e status `● Ativo`.
* **Evidência do Defeito:**
  * `evidencias/DEF01_usuario_nome_1_salvo.png`
* **Severidade:** **Média** (Permite cadastro de operadores com identificadores espúrios no sistema de gestão de ativos).
* **Prioridade:** **Alta** (Ajuste indispensável na governança de acessos).
* **Status:** **Aberto**

---

### 🔴 Defeito 02 (SEN5-DEF02)
* **Título:** Cadastro de Colaborador corporativo aceita nome unicaractere numérico `"1"`, comprometendo a rastreabilidade patrimonial e custódia de ativos de TI (`ITAM`).
* **Caso de Teste Relacionado:** CT-02
* **Requisitos Violados:** RF-008 (Gestão de Colaboradores), RN-007 (Custódia Patrimonial de Equipamentos) e RNF-006 (Integridade de Dados).
* **Ambiente de Ocorrência:** Painel Web — Módulo `Pessoas > Colaboradores` (`Modal Novo Colaborador`).
* **Passos para Reprodução:**
  1. Acessar o módulo **Pessoas > Colaboradores** no menu lateral.
  2. Clicar no botão **+ Novo colaborador**.
  3. No campo obrigatório **Nome completo \***, informar unicamente o número `1`.
  4. Inserir e-mail e clicar no botão **Salvar**.
  5. Consultar a listagem principal de colaboradores ativos.
* **Resultado Esperado:** Em um sistema de inventário corporativo onde computadores e licenças de alto valor são entregues sob custódia de colaboradores, o formulário deve exigir nome completo formal válido, bloqueando entradas numéricas arbitrárias.
* **Resultado Obtido:** O aplicativo cadastrou com sucesso o colaborador `1`, elevando o contador de colaboradores ativos para 6 e disponibilizando um registro fantasma para receber custódia de equipamentos de informática (`ITAM`), sem qualquer rastreabilidade sobre a identidade real do responsável.
* **Evidência do Defeito:**
  * `evidencias/DEF02_colaborador_nome_1_salvo.png`
* **Severidade:** **Alta** (Compromete o controle de custódia e auditoria patrimonial de ativos corporativos).
* **Prioridade:** **Alta** (Correção prioritária no módulo de governança de pessoal).
* **Status:** **Aberto**

---

### 🔴 Defeito 03 (SEN5-DEF03 — Persistente de V3 e V4)
* **Título:** Sistema continua aceitando e persistindo e-mails fictícios com domínio tipográfico inexistente (`@gmailll.com`) em múltiplos formulários cadastrais sem validação ou bloqueio.
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RF-004 (Gestão de Usuários), RF-005 (Definição e Envio de Senha via E-mail) e RNF-006 (Segurança e Integridade Cadastral).
* **Ambiente de Ocorrência:** Módulos `Gestão > Usuários` e `Pessoas > Colaboradores`.
* **Passos para Reprodução:**
  1. No modal de criação de usuário, preencher o campo E-mail com `teste@gmailll.com` (variante com erro evidente de digitação em `gmail.com`).
  2. Salvar o usuário e observar a tag `Senha temporária` vinculada à conta com status `● Ativo`.
  3. No modal de colaborador, repetir o preenchimento com `teste@gmailll.com` e salvar.
  4. Observar a aceitação de ambas as contas na base do Sentinel.
* **Resultado Esperado:** O sistema deve validar rigorosamente o formato e a sintaxe de e-mails corporativos, rejeitando domínios tipográficos inexistentes (*typosquatting*) e impedindo a criação de contas operacionais ativas com credenciais vinculadas a caixas postais inacessíveis.
* **Resultado Obtido:** O defeito registrado nas rodadas 3 e 4 persiste na versão 5.0: o sistema aceita `@gmailll.com` sem qualquer crítica, mantendo usuários técnicos e colaboradores operacionais com endereços fictícios que jamais receberão senhas temporárias ou notificações do inventário.
* **Evidência do Defeito:**
  * `evidencias/DEF03_email_gmailll_persistente_usuarios_colaboradores.png`
* **Severidade:** **Alta** (Risco de credenciais temporárias zumbis e vulnerabilidade contra erros tipográficos em contas operacionais).
* **Prioridade:** **Urgente** (Defeito reincidente em 3 baterias consecutivas de teste).
* **Status:** **Aberto**

---

## 4. Quadro Resumo e Métricas da 5ª Bateria

* **Total de Casos de Teste Executados:** 6 cenários formais mapeados
* **Casos Aprovados:** 3 casos homologados (50,0%)
* **Casos Reprovados:** 3 defeitos formais registrados (50,0%)
* **Casos Bloqueados:** 0 casos bloqueados (0%)
* **Severidade dos Defeitos:** 2 Altas (66,7%) | 1 Média (33,3%)
* **Prioridade de Correção:** 2 Altas (66,7%) | 1 Urgente (33,3%)

---

## 5. Recomendações Técnicas de Engenharia de Software

1. **Validação de Nomes Próprios nos Formulários de Usuários e Colaboradores:**
   * Adicionar validação no esquema Zod/Yup exigindo no mínimo 3 caracteres alfabéticos no campo `nomeCompleto` (`.regex(/^[A-Za-zÀ-ÖØ-öø-ÿ\s]{3,}$/, "Nome deve conter apenas letras e no mínimo 3 caracteres")`).
2. **Saneamento e Bloqueio de Typosquatting em E-mails:**
   * Implementar validação sintática avançada com lista de bloqueio de domínios tipográficos frequentes (ex.: `gmaill`, `gmailll`, `hotmaill`) e exigir verificação de formato antes de atribuir o status de "Senha temporária".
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

    # Cores da paleta Sentinel
    COLOR_PRIMARY = RGBColor(30, 41, 59)    # Dark Slate Blue (#1E293B)
    COLOR_SECONDARY = RGBColor(37, 99, 235) # Corporate Blue (#2563EB)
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
    run_sub = p_sub.add_run("Sistema Avaliado: Sentinel: ITAM + RMM (Gestão de Ativos de TI e Monitoramento Remoto)\nAvaliação de Gestão de Usuários, Governança de Pessoas e Validação Cadastral")
    run_sub.font.name = "Arial"
    run_sub.font.size = Pt(9.5)
    run_sub.font.color.rgb = COLOR_SECONDARY

    # Tabela de Metadados
    meta_table = doc.add_table(rows=4, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Ambiente de Teste:", "Web Local / Produção (SentinelWeb — React 19 / Vite / Node.js)"),
        ("Autores do Sistema:", "Paulo Eduardo Almeida da Silva e João Pedro Azevedo"),
        ("Avaliador Técnico:", "Gustavo de Almeida Sousa (8º Período — Engenharia de Software)"),
        ("Orientação / Disciplina:", "Profª. Dianne Dias Silva — Prática em Desenvolvimento de Software (PDS)")
    ]
    for row_idx, (label, val) in enumerate(meta_data):
        row = meta_table.rows[row_idx]
        cell_lbl, cell_val = row.cells[0], row.cells[1]
        cell_lbl.width = Inches(2.0)
        cell_val.width = Inches(5.2)
        set_cell_background(cell_lbl, "F1F5F9")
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
        "O Sentinel é uma solução corporativa integrada de Gestão de Ativos de TI (ITAM) e Monitoramento Remoto (RMM). "
        "A 5ª Bateria de Testes avaliou com rigor metodológico os módulos de cadastro de Usuários e Colaboradores, "
        "inspecionando o tratamento de entradas numéricas unicaracteres em nomes próprios, a persistência de e-mails "
        "com domínio tipográfico fictício (@gmailll.com) e a integridade referencial nas regras de custódia patrimonial."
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
        set_cell_background(cell, "1E293B")
        set_cell_margins(cell, 60, 60, 80, 80)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(text)
        r.font.name = "Arial"
        r.font.size = Pt(8)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    cases_data = [
        ("CT-01", "RF-004\nRNF-006\nRNF-013", "Preencher Nome completo com o dígito '1' no modal Novo usuário (cargo Técnico).", "Rejeitar a submissão, exigindo nome próprio válido com tamanho mínimo (mín. 3 chars).", "Sistema aceitou o número '1' sem erro, cadastrando usuário com status Ativo.", "Reprovado (SEN5-DEF01)"),
        ("CT-02", "RF-008\nRNF-006", "Preencher Nome completo com o dígito '1' no modal Novo colaborador corporativo.", "Bloquear cadastro, exigindo nome corporativo formal para custódia patrimonial.", "Sistema cadastrou o colaborador '1', gerando inconsistência referencial de ITAM.", "Reprovado (SEN5-DEF02)"),
        ("CT-03", "RF-004\nRF-005\nRNF-006", "Cadastrar contas informando e-mail com domínio tipográfico falso ('teste@gmailll.com').", "Validar sintaxe e domínio do e-mail, rejeitando erros evidentes de digitação.", "Sistema aceitou o e-mail em ambos os módulos gerando contas com senha temporária.", "Reprovado (SEN5-DEF03)"),
        ("CT-04", "RF-001\nRF-006", "Autenticar com admin@sentinel.com e navegar entre os módulos da barra lateral.", "Manter sessão autenticada estável com acesso completo aos módulos ITAM/RMM.", "Sessão mantida com fluidez e carregamento instantâneo de rotas e contadores.", "Aprovado"),
        ("CT-05", "RF-018\nRF-020", "Acessar tela Postos e verificar contadores de ocupação (Total, Ocupados, Sem uso).", "Renderização precisa de postos físicos com status de ocupação sincronizado.", "Indicadores de postos operando com integridade e atualização em tempo real.", "Aprovado"),
        ("CT-06", "RN-026\nRN-001", "Tentar desativar/excluir colaborador com computador vinculado sob sua custódia.", "Bloquear desativação/exclusão enquanto houver equipamento vinculado ao colaborador.", "Sistema bloqueia exclusão com alerta impeditivo, garantindo integridade patrimonial.", "Aprovado")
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
    r_d1 = p_d1.add_run("Defeito 01 (SEN5-DEF01): Ausência de Validação de Tamanho Mínimo no Nome de Usuário (Entrada '1' com Cargo Técnico)")
    r_d1.font.name = "Arial"
    r_d1.font.size = Pt(11)
    r_d1.font.bold = True
    r_d1.font.color.rgb = COLOR_RED

    d1_items = [
        ("Caso de Teste Relacionado:", "CT-01"),
        ("Requisitos Violados:", "RF-004 (Gestão de Usuários), RNF-006 (Integridade Cadastral) e RNF-013 (Validação de Formulários)."),
        ("Ambiente de Ocorrência:", "Módulo Gestão > Usuários (Modal Novo Usuário)."),
        ("Passos para Reprodução:", "1. Acessar Gestão > Usuários e clicar em '+ Novo usuário'.\n2. No campo Nome completo *, digitar apenas o dígito '1'.\n3. Preencher e-mail e atribuir cargo Técnico.\n4. Clicar em Salvar e consultar a listagem de usuários."),
        ("Resultado Esperado:", "O formulário deve exigir nome completo formal válido (mínimo 3 caracteres alfabéticos), bloqueando entradas unicaracteres ou puramente numéricas."),
        ("Resultado Obtido:", "O sistema aceitou o número '1' sem erro, cadastrando um novo técnico com avatar '1', status 'Ativo' e 'Senha temporária'."),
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
        doc.add_picture(IMG_DEF01, width=Inches(5.6))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(6)
        r_cap = p_cap.add_run("Figura 1: Evidência SEN5-DEF01 — Usuário cadastrado com nome '1' e cargo de Técnico com status Ativo.")
        r_cap.font.name = "Arial"
        r_cap.font.size = Pt(7.5)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(107, 114, 128)

    doc.add_page_break()

    # DEF-02
    p_d2 = doc.add_paragraph()
    p_d2.paragraph_format.space_before = Pt(4)
    p_d2.paragraph_format.space_after = Pt(4)
    r_d2 = p_d2.add_run("Defeito 02 (SEN5-DEF02): Cadastro de Colaborador Corporativo Aceita Nome Unicaractere Numérico '1'")
    r_d2.font.name = "Arial"
    r_d2.font.size = Pt(11)
    r_d2.font.bold = True
    r_d2.font.color.rgb = COLOR_RED

    d2_items = [
        ("Caso de Teste Relacionado:", "CT-02"),
        ("Requisitos Violados:", "RF-008 (Gestão de Colaboradores), RN-007 (Custódia Patrimonial de Equipamentos) e RNF-006 (Integridade)."),
        ("Ambiente de Ocorrência:", "Módulo Pessoas > Colaboradores (Modal Novo Colaborador)."),
        ("Passos para Reprodução:", "1. Acessar Pessoas > Colaboradores e clicar em '+ Novo colaborador'.\n2. No campo Nome completo *, digitar apenas '1'.\n3. Preencher e-mail e clicar em Salvar.\n4. Consultar a listagem principal de colaboradores."),
        ("Resultado Esperado:", "O formulário deve exigir nome próprio formal válido para viabilizar custódia auditável de equipamentos corporativos (ITAM)."),
        ("Resultado Obtido:", "O aplicativo cadastrou com êxito o colaborador '1', elevando os colaboradores ativos para 6 e gerando um registro fantasma para vínculo de computadores."),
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
        doc.add_picture(IMG_DEF02, width=Inches(5.6))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(6)
        r_cap = p_cap.add_run("Figura 2: Evidência SEN5-DEF02 — Colaborador '1' salvo com sucesso na tabela de colaboradores ativos.")
        r_cap.font.name = "Arial"
        r_cap.font.size = Pt(7.5)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(107, 114, 128)

    doc.add_page_break()

    # DEF-03 + Resumo e Recomendações
    p_d3 = doc.add_paragraph()
    p_d3.paragraph_format.space_before = Pt(2)
    p_d3.paragraph_format.space_after = Pt(2)
    r_d3 = p_d3.add_run("Defeito 03 (SEN5-DEF03 — Persistente V3/V4): Sistema Aceita E-mails Fictícios com Domínio Tipográfico Inválido (@gmailll.com)")
    r_d3.font.name = "Arial"
    r_d3.font.size = Pt(10.5)
    r_d3.font.bold = True
    r_d3.font.color.rgb = COLOR_RED

    d3_items = [
        ("Caso Relacionado / Requisitos:", "CT-03 | RF-004 (Usuários), RF-005 (Envio de Senha) e RNF-006 (Segurança e Integridade)."),
        ("Ambiente:", "Módulos Gestão > Usuários e Pessoas > Colaboradores."),
        ("Passos para Reprodução:", "1. Preencher campo de e-mail com 'teste@gmailll.com' em ambos os módulos.\n2. Salvar os registros e verificar persistência."),
        ("Resultado Esperado:", "Rejeitar erros de digitação em domínios (@gmailll.com) antes de criar contas operacionais ativas."),
        ("Resultado Obtido:", "Contas ativadas em ambos os módulos com e-mail inexistente, deixando 'Senha temporária' inacessível para envio."),
        ("Classificação Técnica:", "Severidade: ALTA | Prioridade: URGENTE | Status: ABERTO")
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
        doc.add_picture(IMG_DEF03, width=Inches(5.4))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(4)
        r_cap = p_cap.add_run("Figura 3: Evidência SEN5-DEF03 — E-mail '@gmailll.com' aceito em Usuários e Colaboradores.")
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
        ("Prioridade de Correção:", "2 Altas (66,7%) | 1 Urgente (33,3%)")
    ]
    for row_idx, (lbl, val) in enumerate(sum_data):
        row = sum_table.rows[row_idx]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(3.0)
        c1.width = Inches(4.2)
        set_cell_background(c0, "F1F5F9")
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
        "1. Validação de Nomes Próprios: Exigir no mínimo 3 caracteres alfabéticos nos campos de nome de usuários e colaboradores, bloqueando entradas puramente numéricas.\n"
        "2. Validação Estrita de E-mails: Implementar filtro contra typosquatting evidente em provedores conhecidos (@gmailll.com) antes de emitir senhas temporárias operacionais."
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
    <title>Relatório de Testes de Software — 5ª Bateria — Sentinel</title>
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
                content: "Sentinel (v5.0) — 5ª Bateria de Testes | PDS UNIFAN";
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
            background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%);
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
            color: #94A3B8;
            margin-bottom: 2px;
        }}

        .main-title {{
            font-size: 13.5pt;
            font-weight: bold;
            margin: 0 0 2px 0;
        }}

        .sub-title {{
            font-size: 8.3pt;
            color: #CBD5E1;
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
            background-color: #F1F5F9;
            font-weight: bold;
            color: #1E293B;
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
            color: #1E293B;
            border-bottom: 1.5px solid #1E293B;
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
            background-color: #1E293B;
            color: #FFFFFF;
            padding: 4px 4px;
            font-weight: bold;
            text-align: left;
            border: 1px solid #1E293B;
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
            color: #1E293B;
        }}

        .evidence-img-container {{
            text-align: center;
            margin: 5px 0 3px 0;
        }}

        .evidence-img {{
            max-width: 82%;
            max-height: 235px;
            border: 1px solid #D1D5DB;
            border-radius: 5px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}

        .evidence-img-sm {{
            max-width: 80%;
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
            background-color: #F1F5F9;
            font-weight: bold;
            color: #1E293B;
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
            <div class="sub-title">Sistema Avaliado: Sentinel: ITAM + RMM (Gestão de Ativos de TI e Monitoramento Remoto)</div>
        </div>

        <table class="meta-table">
            <tr>
                <td class="meta-lbl">Ambiente de Teste:</td>
                <td class="meta-val">Web Local / Produção (<code>SentinelWeb</code> — React 19 / Vite / Node.js)</td>
            </tr>
            <tr>
                <td class="meta-lbl">Autores do Sistema:</td>
                <td class="meta-val">Paulo Eduardo Almeida da Silva e João Pedro Azevedo</td>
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
            O <strong>Sentinel</strong> é uma solução corporativa integrada de Gestão de Ativos de TI (ITAM) e Monitoramento Remoto (RMM), cobrindo computadores, postos físicos, estoque e licenças. A 5ª Bateria de Testes avaliou com rigor metodológico os formulários de cadastro de Usuários e Colaboradores, inspecionando o tratamento de entradas unicaracteres numéricas, a reincidência de e-mails fictícios com domínio tipográfico (@gmailll.com) e a integridade patrimonial na custódia de equipamentos.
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
                    <td>RF-004<br>RNF-006<br>RNF-013</td>
                    <td>1. Em Gestão > Usuários > Novo usuário.<br>2. Digitar Nome '1', cargo 'Técnico' e salvar.</td>
                    <td>Rejeitar submissão exigindo nome próprio válido (ao menos 3 caracteres alfabéticos).</td>
                    <td>Sistema aceitou o número '1' sem erro, cadastrando técnico com status Ativo.</td>
                    <td><span class="badge-failed">Reprovado</span><br><small style="font-size:6.3pt; color:#B91C1C;">SEN5-DEF01</small></td>
                </tr>
                <tr>
                    <td><strong>CT-02</strong></td>
                    <td>RF-008<br>RNF-006</td>
                    <td>1. Em Pessoas > Colaboradores > Novo colaborador.<br>2. Digitar Nome '1' e salvar.</td>
                    <td>Bloquear cadastro exigindo nome formal corporativo para custódia de hardware.</td>
                    <td>Sistema cadastrou o colaborador '1', gerando inconsistência referencial no ITAM.</td>
                    <td><span class="badge-failed">Reprovado</span><br><small style="font-size:6.3pt; color:#B91C1C;">SEN5-DEF02</small></td>
                </tr>
                <tr>
                    <td><strong>CT-03</strong></td>
                    <td>RF-004<br>RF-005<br>RNF-006</td>
                    <td>1. Em Usuários e Colaboradores, cadastrar e-mail 'teste@gmailll.com'.</td>
                    <td>Validar sintaxe e rejeitar erros de digitação em domínios (@gmailll.com).</td>
                    <td>Sistema aceitou o e-mail em ambos os módulos gerando senha temporária inacessível.</td>
                    <td><span class="badge-failed">Reprovado</span><br><small style="font-size:6.3pt; color:#B91C1C;">SEN5-DEF03</small></td>
                </tr>
                <tr>
                    <td><strong>CT-04</strong></td>
                    <td>RF-001<br>RF-006</td>
                    <td>1. Autenticar com admin@sentinel.com e navegar entre os módulos da barra lateral.</td>
                    <td>Manter sessão autenticada estável com acesso completo aos módulos ITAM/RMM.</td>
                    <td>Sessão mantida com fluidez e carregamento instantâneo de rotas e contadores.</td>
                    <td><span class="badge-approved">Aprovado</span></td>
                </tr>
                <tr>
                    <td><strong>CT-05</strong></td>
                    <td>RF-018<br>RF-020</td>
                    <td>1. Acessar tela Postos e verificar contadores de ocupação (Total, Ocupados, Sem uso).</td>
                    <td>Renderização precisa de postos físicos com status de ocupação sincronizado.</td>
                    <td>Indicadores de postos operando com integridade e atualização em tempo real.</td>
                    <td><span class="badge-approved">Aprovado</span></td>
                </tr>
                <tr>
                    <td><strong>CT-06</strong></td>
                    <td>RN-026<br>RN-001</td>
                    <td>1. Em Colaboradores, tentar desativar/excluir colaborador com computador vinculado.</td>
                    <td>Bloquear desativação/exclusão enquanto houver equipamento sob responsabilidade.</td>
                    <td>Sistema bloqueia exclusão com alerta impeditivo, garantindo integridade patrimonial.</td>
                    <td><span class="badge-approved">Aprovado</span></td>
                </tr>
            </tbody>
        </table>
    </div>

    <!-- ==================== PÁGINA 2: DEFEITO 01 ==================== -->
    <div class="page">
        <h2>3. Bloco 4: Registro e Classificação de Defeitos</h2>

        <div class="defect-box">
            <div class="defect-title">🔴 Defeito 01 (SEN5-DEF01): Ausência de Validação de Tamanho Mínimo no Nome de Usuário (Entrada '1' com Cargo Técnico)</div>
            <div class="defect-field"><strong>Caso de Teste Relacionado:</strong> CT-01</div>
            <div class="defect-field"><strong>Requisitos Violados:</strong> RF-004 (Gestão de Usuários), RNF-006 (Segurança e Integridade Cadastral) e RNF-013 (Validação de Formulários).</div>
            <div class="defect-field"><strong>Ambiente de Ocorrência:</strong> Módulo Gestão > Usuários (Modal Novo Usuário).</div>
            <div class="defect-field"><strong>Passos para Reprodução:</strong><br>
                1. Acessar o módulo <strong>Gestão > Usuários</strong> no menu lateral esquerdo.<br>
                2. Clicar no botão azul <strong>+ Novo usuário</strong>.<br>
                3. No campo obrigatório <strong>Nome completo *</strong>, digitar unicamente o dígito numérico <code>1</code>.<br>
                4. Preencher e-mail e selecionar o cargo <strong>Técnico</strong> (permissão para cadastrar, editar, entregar e devolver ativos).<br>
                5. Clicar no botão <strong>Salvar</strong>.<br>
                6. Consultar a listagem de usuários do sistema.
            </div>
            <div class="defect-field"><strong>Resultado Esperado:</strong> O formulário deve exigir nome próprio de identificação consistente (mínimo 3 caracteres alfabéticos), bloqueando entradas puramente numéricas ou unicaracteres com mensagem descritiva.</div>
            <div class="defect-field"><strong>Resultado Obtido:</strong> O sistema aceitou o número <code>1</code> sem nenhuma crítica cadastral, gravando o registro com sucesso e exibindo o usuário na tabela com avatar contendo o número <code>1</code>, cargo de Técnico e status <code>● Ativo</code>.</div>
            <div class="defect-field"><strong>Classificação Técnica:</strong> Severidade: <span style="color:#B91C1C; font-weight:bold;">MÉDIA</span> | Prioridade: <span style="color:#B91C1C; font-weight:bold;">ALTA</span> | Status: <span style="color:#B91C1C; font-weight:bold;">ABERTO</span></div>
        </div>

        <div class="evidence-img-container">
            <img src="{img1_b64}" class="evidence-img" alt="Evidência do Defeito 01">
            <div class="evidence-caption">Figura 1: Evidência SEN5-DEF01 — Usuário cadastrado com nome '1' e cargo de Técnico com status Ativo.</div>
        </div>
    </div>

    <!-- ==================== PÁGINA 3: DEFEITO 02 ==================== -->
    <div class="page">
        <h2>3. Bloco 4: Registro e Classificação de Defeitos (Continuação)</h2>

        <div class="defect-box">
            <div class="defect-title">🔴 Defeito 02 (SEN5-DEF02): Cadastro de Colaborador Corporativo Aceita Nome Unicaractere Numérico '1'</div>
            <div class="defect-field"><strong>Caso de Teste Relacionado:</strong> CT-02</div>
            <div class="defect-field"><strong>Requisitos Violados:</strong> RF-008 (Gestão de Colaboradores), RN-007 (Custódia Patrimonial de Equipamentos) e RNF-006 (Integridade de Dados).</div>
            <div class="defect-field"><strong>Ambiente de Ocorrência:</strong> Módulo Pessoas > Colaboradores (Modal Novo Colaborador).</div>
            <div class="defect-field"><strong>Passos para Reprodução:</strong><br>
                1. Acessar o módulo <strong>Pessoas > Colaboradores</strong> no menu lateral.<br>
                2. Clicar no botão <strong>+ Novo colaborador</strong>.<br>
                3. No campo obrigatório <strong>Nome completo *</strong>, digitar unicamente o número <code>1</code>.<br>
                4. Informar e-mail e clicar no botão <strong>Salvar</strong>.<br>
                5. Consultar a listagem principal de colaboradores ativos.
            </div>
            <div class="defect-field"><strong>Resultado Esperado:</strong> O formulário deve exigir nome próprio formal válido para viabilizar custódia auditável de equipamentos corporativos (computadores, monitores, licenças de software).</div>
            <div class="defect-field"><strong>Resultado Obtido:</strong> O aplicativo cadastrou com êxito o colaborador <code>1</code>, elevando os colaboradores ativos para 6 e gerando um registro fantasma para vínculo de ativos de TI, sem rastreabilidade sobre a identidade real do responsável.</div>
            <div class="defect-field"><strong>Classificação Técnica:</strong> Severidade: <span style="color:#B91C1C; font-weight:bold;">ALTA</span> | Prioridade: <span style="color:#B91C1C; font-weight:bold;">ALTA</span> | Status: <span style="color:#B91C1C; font-weight:bold;">ABERTO</span></div>
        </div>

        <div class="evidence-img-container">
            <img src="{img2_b64}" class="evidence-img" alt="Evidência do Defeito 02">
            <div class="evidence-caption">Figura 2: Evidência SEN5-DEF02 — Colaborador '1' salvo com sucesso na tabela de colaboradores ativos.</div>
        </div>
    </div>

    <!-- ==================== PÁGINA 4: DEFEITO 03, QUADRO RESUMO E RECOMENDAÇÕES ==================== -->
    <div class="page">
        <h2>3. Bloco 4: Registro e Classificação de Defeitos (Continuação)</h2>

        <div class="defect-box" style="margin-bottom: 4px; padding: 6px 10px;">
            <div class="defect-title" style="font-size: 8.8pt; margin-bottom: 3px;">🔴 Defeito 03 (SEN5-DEF03 — Persistente V3/V4): Sistema Aceita E-mails Fictícios com Domínio Tipográfico Inválido (@gmailll.com)</div>
            <div class="defect-field" style="font-size: 7.6pt; margin-bottom: 2px;"><strong>Caso / Requisitos:</strong> CT-03 | RF-004 (Usuários), RF-005 (Envio de Senha) e RNF-006 (Segurança e Integridade Cadastral).</div>
            <div class="defect-field" style="font-size: 7.6pt; margin-bottom: 2px;"><strong>Passos:</strong> 1. Em Usuários e Colaboradores, preencher e-mail com <code>teste@gmailll.com</code>. 2. Salvar registros e verificar tabelas.</div>
            <div class="defect-field" style="font-size: 7.6pt; margin-bottom: 2px;"><strong>Resultado Esperado:</strong> Rejeitar erros de digitação em domínios conhecidos (<code>@gmailll.com</code>) antes de criar contas operacionais ativas.</div>
            <div class="defect-field" style="font-size: 7.6pt; margin-bottom: 2px;"><strong>Resultado Obtido:</strong> Contas ativadas em ambos os módulos com e-mail inexistente, deixando a <code>Senha temporária</code> inacessível para envio ou recuperação.</div>
            <div class="defect-field" style="font-size: 7.6pt; margin-bottom: 1px;"><strong>Classificação:</strong> Severidade: <span style="color:#B91C1C; font-weight:bold;">ALTA</span> | Prioridade: <span style="color:#B91C1C; font-weight:bold;">URGENTE</span> | Status: <span style="color:#B91C1C; font-weight:bold;">ABERTO</span></div>
        </div>

        <div class="evidence-img-container" style="margin: 3px 0 2px 0;">
            <img src="{img3_b64}" class="evidence-img-sm" alt="Evidência do Defeito 03">
            <div class="evidence-caption" style="font-size: 6.8pt; margin-top: 2px;">Figura 3: Evidência SEN5-DEF03 — E-mail '@gmailll.com' aceito e persistido em Usuários e Colaboradores.</div>
        </div>

        <h2>4. Quadro Resumo e Métricas da 5ª Bateria</h2>
        <table class="summary-table">
            <tr>
                <td class="summary-label">Total de Casos de Teste Executados:</td>
                <td class="summary-val"><strong>6 cenários formais mapeados</strong></td>
            </tr>
            <tr>
                <td class="summary-label">Casos Aprovados:</td>
                <td class="summary-val"><strong style="color:#1E293B;">3 casos homologados (50,0%)</strong></td>
            </tr>
            <tr>
                <td class="summary-label">Casos Reprovados:</td>
                <td class="summary-val"><strong style="color:#B91C1C;">3 defeitos formais registrados (50,0%)</strong></td>
            </tr>
            <tr>
                <td class="summary-label">Casos Bloqueados:</td>
                <td class="summary-val">0 casos bloqueados (0%)</td>
            </tr>
            <tr>
                <td class="summary-label">Severidade dos Defeitos:</td>
                <td class="summary-val"><strong>2 Altas (66,7%) | 1 Média (33,3%)</strong></td>
            </tr>
            <tr>
                <td class="summary-label">Prioridade de Correção:</td>
                <td class="summary-val"><strong>2 Altas (66,7%) | 1 Urgente (33,3%)</strong></td>
            </tr>
        </table>

        <h2>5. Recomendações Técnicas de Engenharia de Software</h2>
        <div class="intro-text" style="font-size: 7.6pt; line-height: 1.18; margin-bottom: 0;">
            <strong>1. Validação de Nomes Próprios:</strong> Exigir no mínimo 3 caracteres alfabéticos nos campos de nome de usuários e colaboradores (<code>.regex(/^[A-Za-zÀ-ÖØ-öø-ÿ\s]{{3,}}$/)</code>), bloqueando entradas puramente numéricas.
            <br>
            <strong>2. Validação Estrita de E-mails:</strong> Implementar filtro contra typosquatting evidente em provedores conhecidos (<code>@gmailll.com</code>) antes de emitir senhas temporárias operacionais.
        </div>
    </div>

</body>
</html>
"""
    weasyprint.HTML(string=html_content).write_pdf(PDF_PATH)
    print(f"PDF gerado com WeasyPrint: {PDF_PATH}")

if __name__ == "__main__":
    print("Iniciando compilação dos relatórios da 5ª Bateria de Testes — Sentinel...")
    generate_markdown()
    generate_docx()
    generate_pdf()
    
    # Validação do número de páginas
    reader = pypdf.PdfReader(PDF_PATH)
    print(f"Total de páginas no PDF: {len(reader.pages)}")
    print("Compilação concluída com sucesso!")
