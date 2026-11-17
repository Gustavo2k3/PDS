# -*- coding: utf-8 -*-
"""
Script de Geração dos Relatórios da 5ª Bateria de Testes do NomadeRun (v5.0)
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
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_NomadeRun_V5.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_NomadeRun_V5.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes NomadeRun V5.pdf")

# Imagens de evidências
IMG_DEF01 = os.path.join(EVIDENCIAS_DIR, "DEF01_bypass_validacao_username_ttt.png")
IMG_DEF02 = os.path.join(EVIDENCIAS_DIR, "DEF02_cadastro_email_ficticio_sem_confirmacao.png")
IMG_DEF03 = os.path.join(EVIDENCIAS_DIR, "DEF03_bypass_validacao_cidade_11_salvo.png")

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

**Sistema Avaliado:** NOMADE RUN — Um Projeto de Gestão e Gamificação de Corridas Urbanas  
**Versão Avaliada:** 5.0 (Quinta Bateria de Testes / Homologação Web & Mobile e Registro de Defeitos)  
**Ambiente de Teste:** Expo Web (`http://localhost:8081/`) / Modo Demonstração & Cadastro Local  
**Data da Execução:** 17 de novembro de 2026  
**Autores do Sistema Avaliado:** Gabryel Gomes Bahmad Camapum e Mateus Augusto De Faria Brito  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos NOMADE RUN v1.0, Relatório da 4ª Bateria (12/11/2026) e Instrução Normativa PDS Bloco 3 e Bloco 4  

---

## 1. Caracterização do Sistema e Metodologia da 5ª Bateria

O **NOMADE RUN** é uma aplicação voltada à prática esportiva de corrida de rua combinada a uma mecânica gamificada de disputa de território urbano baseado no particionamento espacial hexagonal H3, integrando monitoramento métrico (GPS, ritmo, distância), progressão por níveis, sequências semanais (*streaks*) e recursos comunitários de segurança pessoal (Corrida Segura / SOS).

### Objetivos da 5ª Bateria de Testes:
1. **Auditoria de Integridade e Validação no Fluxo de Cadastro (`RF-001` / `RNF-013`):** Inspecionar a consistência de validação de tamanho mínimo de credenciais no formulário "Criar conta" e verificar se estados de erro visual impedem efetivamente a submissão da requisição.
2. **Avaliação de Segurança e Verificação de Contas (`RF-001` / `RNF-001` / `RNF-002`):** Verificar a aplicação de políticas de confirmação de e-mail e ativação de contas antes da concessão de acesso irrestrito ao aplicativo.
3. **Homologação e Reteste de Regras de Negócio na Edição de Perfil (`RF-002` / `RN-013` / `RNF-005`):** Auditar o campo "Cidade natal", verificando se a nova restrição implementada impede submissões numéricas e preserva a regra de cota única de troca por temporada.

---

## 2. Bloco 3: Especificação e Execução dos Testes

Abaixo apresenta-se o quadro consolidado dos **6 casos de teste** executados na versão 5.0:

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-001<br>RNF-013 | 1. Acessar tela "Criar conta".<br>2. Digitar nome de usuário com 3 caracteres (`ttt`).<br>3. Observar erro e clicar em "Criar conta". | O formulário deve aceitar 3 caracteres como tamanho válido, ou, havendo erro, bloquear a submissão do formulário. | O formulário exibiu erro em vermelho ("precisa ter de 3 a 20 caracteres") mas permitiu o envio, criando a conta `ttt` com sucesso. | **Reprovado** | **NOM5-DEF01** |
| **CT-02** | RF-001<br>RNF-001<br>RNF-002 | 1. No cadastro, informar e-mail fictício (`teste@gmaill.com`).<br>2. Submeter e verificar fluxo de verificação. | O sistema deve exigir confirmação de e-mail por link de ativação ou código OTP antes de liberar o acesso. | Conta ativada instantaneamente com e-mail fictício, realizando autologin direto na tela do usuário sem verificação. | **Reprovado** | **NOM5-DEF02** |
| **CT-03** | RF-002<br>RN-013<br>RNF-005 | 1. Em "Editar perfil", digitar `11` em Cidade natal.<br>2. Observar erro em vermelho e clicar em "Salvar alterações". | Bloquear o envio impedindo salvar dados numéricos e proteger a cota única de troca de cidade da temporada. | O sistema exibiu erro ("precisa ter pelo menos 2 letras") mas salvou `11`, consumindo irreversivelmente a troca da temporada. | **Reprovado** | **NOM5-DEF03** |
| **CT-04** | RF-007<br>RNF-010 | 1. Acessar a aba "Mapa".<br>2. Inspecionar hexágonos H3 e zonas de disputa (*Neon Striders* vs *Urban Coyotes*). | Renderizar mapa vetorial com hexágonos H3 coloridos e indicadores de domínio territorial. | Territórios hexagonais e disputas entre facções renderizados perfeitamente com fluidez gráfica. | **Aprovado** | *Cenário Íntegro* |
| **CT-05** | RF-002 | 1. Em "Editar perfil", alternar Unidade de Distância entre km e mi.<br>2. Salvar preferência. | Alternar a métrica de distância e refletir a preferência no perfil do corredor. | Alternância entre Quilômetros (km) e Milhas (mi) funcional e persistida no perfil. | **Aprovado** | *Cenário Íntegro* |
| **CT-06** | RF-001<br>RF-009 | 1. Navegar entre as 4 abas principais (Mapa, Arena, Clube, Você).<br>2. Verificar retenção de estado do corredor. | Transições instantâneas entre telas sem erros de rota ou redefinição de dados locais. | Navegação rápida e íntegra com estado local sincronizado perfeitamente no Zustand. | **Aprovado** | *Cenário Íntegro* |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (NOM5-DEF01)
* **Título:** Inconsistência na validação de tamanho mínimo do nome de usuário (`ttt`) e bypass no envio do formulário de cadastro com erro ativo.
* **Caso de Teste Relacionado:** CT-01
* **Requisitos Violados:** RF-001 (Cadastro de Usuário), RNF-005 (Integridade de Dados Cadastrais) e RNF-013 (Validação e Mensagens Claras para Campos Inválidos).
* **Ambiente de Ocorrência:** Tela "Criar conta" (`http://localhost:8081/`).
* **Passos para Reprodução:**
  1. Acessar a tela inicial e acionar a opção de cadastro de conta.
  2. Preencher um e-mail e senha válidos.
  3. No campo **Nome de usuário**, digitar exatamente 3 letras (ex.: `ttt`).
  4. Observar que o campo ganha contorno vermelho e exibe a mensagem de erro: *"O nome de usuário precisa ter de 3 a 20 caracteres."*.
  5. Clicar no botão **Criar conta**.
* **Resultado Esperado:** Se a regra estipula "de 3 a 20 caracteres", a cadeia `ttt` (comprimento 3) deve ser tratada como válida. Caso o sistema adote restrição superior, o botão "Criar conta" deve permanecer desabilitado ou o manipulador de submissão (`onSubmit`) deve bloquear a requisição enquanto houver mensagens de erro ativas.
* **Resultado Obtido:** O sistema dispara um falso-positivo de erro para uma entrada de 3 caracteres e, de forma ainda mais crítica, **não impede o envio**. A requisição é processada com sucesso e o usuário é criado na base (`ttt`, avatar `TT`), ignorando a validação em tela.
* **Evidência do Defeito:**
  * `evidencias/DEF01_bypass_validacao_username_ttt.png`
* **Severidade:** **Alta** (Falha de controle no manipulador de submissão que permite criar contas com dados em desacordo com as regras visuais).
* **Prioridade:** **Alta** (Correção urgente na camada de validação do formulário).
* **Status:** **Aberto**

---

### 🔴 Defeito 02 (NOM5-DEF02)
* **Título:** Criação de conta e liberação imediata de acesso com e-mail fictício (`teste@gmaill.com`) sem fluxo de confirmação de titularidade ou ativação.
* **Caso de Teste Relacionado:** CT-02
* **Requisitos Violados:** RF-001 (Cadastro e Autenticação de Usuários), RNF-001 (Segurança de Acesso) e RNF-002 (Proteção contra Contas Espúrias e Fraudes).
* **Ambiente de Ocorrência:** Formulário "Criar conta" / Tela "Você" (`http://localhost:8081/`).
* **Passos para Reprodução:**
  1. No formulário de cadastro, preencher o campo E-mail com um endereço fictício ou incorreto (ex.: `teste@gmaill.com`).
  2. Informar senha, confirmar senha e submeter o formulário.
  3. Observar o redirecionamento imediato da aplicação.
* **Resultado Esperado:** O sistema deve exigir confirmação formal de titularidade antes de liberar o acesso operacional ao aplicativo (envio de link de ativação ou código OTP de 6 dígitos para o e-mail informado).
* **Resultado Obtido:** O sistema efetuou o cadastro imediatamente e realizou autologin direto na tela do usuário ("Você"), liberando acesso integral a corridas e disputas gamificadas sem qualquer confirmação de que o e-mail realmente pertence ao usuário.
* **Evidência do Defeito:**
  * `evidencias/DEF02_cadastro_email_ficticio_sem_confirmacao.png`
* **Severidade:** **Alta** (Vulnerabilidade de segurança que permite proliferação de contas fantasmas e apropriação indevida de e-mails de terceiros).
* **Prioridade:** **Alta** (Necessária para garantir integridade e auditabilidade da base de usuários).
* **Status:** **Aberto**

---

### 🔴 Defeito 03 (NOM5-DEF03)
* **Título:** Bypass de validação no campo "Cidade natal" permitindo salvar número fictício (`11`) e consumindo irreversivelmente a única troca da temporada (`RN-013`).
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RF-002 (Gestão de Perfil), RN-013 (Placar entre Cidades da Temporada) e RNF-005 (Integridade e Confiabilidade de Dados).
* **Ambiente de Ocorrência:** Tela "Editar perfil" (Aba *Você*).
* **Passos para Reprodução:**
  1. No perfil do usuário autenticado, clicar em **Editar perfil**.
  2. No campo **Cidade natal**, inserir o número `11`.
  3. Observar o contorno vermelho e a mensagem de erro: *"A cidade precisa ter pelo menos 2 letras."*.
  4. Clicar no botão **Salvar alterações**.
  5. Observar a resposta da tela e a persistência do valor.
* **Resultado Esperado:** O sistema deve impedir a submissão de valores inválidos (bloqueando o botão ou rejeitando o clique no `onSubmit`), evitando gravar cadeias numéricas como cidades e resguardando a única troca permitida da temporada para o corredor.
* **Resultado Obtido:** O sistema exibiu a mensagem de erro visual, mas ao clicar em "Salvar alterações", o formulário ignorou o erro e gravou com sucesso o número `11` como Cidade natal (`Pontua no placar entre cidades · 1 troca por temporada`), queimando de forma irreversível a cota de troca da temporada do usuário.
* **Evidência do Defeito:**
  * `evidencias/DEF03_bypass_validacao_cidade_11_salvo.png`
* **Severidade:** **Alta** (Falha grave de regra de negócio gamificada que corrompe o Placar entre Cidades e prejudica permanentemente o atleta na temporada).
* **Prioridade:** **Urgente** (Reincidência técnica de rodadas anteriores com impacto direto nas regras competitivas).
* **Status:** **Aberto**

---

## 4. Quadro Resumo e Métricas da 5ª Bateria

* **Total de Casos de Teste Executados:** 6 cenários formais mapeados
* **Casos Aprovados:** 3 casos homologados (50,0%)
* **Casos Reprovados:** 3 defeitos formais registrados (50,0%)
* **Casos Bloqueados:** 0 casos bloqueados (0,0%)
* **Severidade dos Defeitos:** 3 Altas (100% dos defeitos)
* **Prioridade de Correção:** 2 Altas (66,7%) | 1 Urgente (33,3%)

---

## 5. Recomendações Técnicas de Engenharia de Software

1. **Correção Sistêmica no Tratamento de Submissão de Formulários (`onSubmit`):**
   * Em todos os formulários da aplicação (Cadastro, Edição de Perfil e Contatos SOS), condicionar a execução da rotina de salvamento ao estado de validação: `if (Object.keys(errors).length > 0) return;`.
   * Desabilitar visualmente os botões principais de ação (`disabled={!isValid || isSubmitting}`) enquanto houver campos em estado de erro.
2. **Correção da Regra de Tamanho do Nome de Usuário:**
   * Ajustar a expressão de validação de comprimento para `username.length >= 3 && username.length <= 20`, evitando o falso-positivo disparado para entradas de 3 caracteres.
3. **Validação Estrita de Cidades e Verificação de E-mail:**
   * Integrar o campo "Cidade natal" com a API de localidades do IBGE ou lista fechada de municípios para garantir consistência no ranking da `RN-013`.
   * Implementar fluxo de ativação de conta por e-mail (código de 6 dígitos ou link com token JWT de curta duração) antes de permitir a entrada do corredor na plataforma.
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

    # Cores da paleta NomadeRun
    COLOR_PRIMARY = RGBColor(194, 65, 12)   # Deep Rust Orange (#C2410C)
    COLOR_SECONDARY = RGBColor(234, 88, 12) # Bright Orange (#EA580C)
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
    run_sub = p_sub.add_run("Sistema Avaliado: NOMADE RUN — Gestão e Gamificação de Corridas Urbanas\nAvaliação de Formulários, Integridade Cadastral e Proteção de Regras de Negócio da Temporada")
    run_sub.font.name = "Arial"
    run_sub.font.size = Pt(9.5)
    run_sub.font.color.rgb = COLOR_SECONDARY

    # Tabela de Metadados
    meta_table = doc.add_table(rows=4, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Ambiente de Teste:", "Expo Web (http://localhost:8081/) / Modo Demonstração & Cadastro Local"),
        ("Autores do Sistema:", "Gabryel Gomes Bahmad Camapum e Mateus Augusto De Faria Brito"),
        ("Avaliador Técnico:", "Gustavo de Almeida Sousa (8º Período — Engenharia de Software)"),
        ("Orientação / Disciplina:", "Profª. Dianne Dias Silva — Prática em Desenvolvimento de Software (PDS)")
    ]
    for row_idx, (label, val) in enumerate(meta_data):
        row = meta_table.rows[row_idx]
        cell_lbl, cell_val = row.cells[0], row.cells[1]
        cell_lbl.width = Inches(2.0)
        cell_val.width = Inches(5.2)
        set_cell_background(cell_lbl, "FFF7ED")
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
        "O NOMADE RUN é uma plataforma inovadora voltada à corrida de rua gamificada com disputa territorial em malha hexagonal H3. "
        "A 5ª Bateria de Testes avaliou criticamente os formulários de cadastro e edição de perfil da aplicação, auditando a consistência "
        "dos manipuladores de submissão (onSubmit), a retenção de dados cadastrais inválidos e a proteção de cotas restritas da temporada (RN-013)."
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
        set_cell_background(cell, "C2410C")
        set_cell_margins(cell, 60, 60, 80, 80)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(text)
        r.font.name = "Arial"
        r.font.size = Pt(8)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    cases_data = [
        ("CT-01", "RF-001\nRNF-013", "Digitar nome de usuário com 3 caracteres ('ttt') e submeter o formulário 'Criar conta'.", "Aceitar tamanho válido ou bloquear submissão enquanto houver erro ativo.", "Falso-positivo de erro ('3 a 20 caracteres') e submissão permitida com sucesso.", "Reprovado (NOM5-DEF01)"),
        ("CT-02", "RF-001\nRNF-001\nRNF-002", "Informar e-mail fictício ('teste@gmaill.com') e cadastrar conta no sistema.", "Exigir ativação de conta por e-mail antes de conceder acesso ao aplicativo.", "Conta criada instantaneamente com autologin direto na tela do usuário.", "Reprovado (NOM5-DEF02)"),
        ("CT-03", "RF-002\nRN-013\nRNF-005", "Em 'Editar perfil', digitar '11' em Cidade natal e clicar em 'Salvar alterações'.", "Bloquear envio impedindo salvar dados numéricos e proteger troca da temporada.", "Erro visual exibido, mas valor '11' salvo consumindo a única troca da temporada.", "Reprovado (NOM5-DEF03)"),
        ("CT-04", "RF-007\nRNF-010", "Acessar aba 'Mapa' e inspecionar territórios hexagonais H3 e facções dominantes.", "Renderização precisa de hexágonos H3 com cores de facções e disputas ativas.", "Malha H3 e barras de disputa territorial carregadas com fluidez e precisão.", "Aprovado"),
        ("CT-05", "RF-002", "Na tela 'Editar perfil', alternar unidade de distância entre km e milhas.", "Persistir a preferência métrica e refletir no perfil do corredor.", "Alternância entre km e mi opera perfeitamente com salvamento no formulário.", "Aprovado"),
        ("CT-06", "RF-001\nRF-009", "Navegar entre as 4 abas principais (Mapa, Arena, Clube, Você) no modo demo.", "Preservar estado da sessão do corredor sem erros de rota ou congelamento.", "Navegação rápida e íntegra com estado local sincronizado perfeitamente no Zustand.", "Aprovado")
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
    r_d1 = p_d1.add_run("Defeito 01 (NOM5-DEF01): Inconsistência na Validação de Tamanho do Nome de Usuário (ttt) e Bypass no Envio do Cadastro")
    r_d1.font.name = "Arial"
    r_d1.font.size = Pt(11)
    r_d1.font.bold = True
    r_d1.font.color.rgb = COLOR_RED

    d1_items = [
        ("Caso de Teste Relacionado:", "CT-01"),
        ("Requisitos Violados:", "RF-001 (Cadastro de Usuário), RNF-005 (Integridade de Dados) e RNF-013 (Validação de Formulários)."),
        ("Ambiente de Ocorrência:", "Tela 'Criar conta' (http://localhost:8081/)."),
        ("Passos para Reprodução:", "1. Acessar a tela Criar conta.\n2. Preencher e-mail e senha.\n3. Digitar 'ttt' no campo Nome de usuário.\n4. Observar a borda vermelha e a mensagem 'O nome de usuário precisa ter de 3 a 20 caracteres.'.\n5. Clicar no botão 'Criar conta'."),
        ("Resultado Esperado:", "Se o requisito permite nomes a partir de 3 caracteres, 'ttt' deve ser aceito sem mensagens de erro. Caso o sistema adote restrição diferente, a submissão deve ser estritamente bloqueada enquanto houver erro ativo."),
        ("Resultado Obtido:", "O sistema exibiu erro falso-positivo para 3 caracteres e, ao clicar em Criar conta, o manipulador de submissão ignorou o erro e criou o usuário 'ttt' com sucesso na base."),
        ("Classificação Técnica:", "Severidade: ALTA | Prioridade: ALTA | Status: ABERTO")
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
        r_cap = p_cap.add_run("Figura 1: Evidência NOM5-DEF01 — Cadastro com erro visual em 'ttt' submetido com sucesso e conta criada.")
        r_cap.font.name = "Arial"
        r_cap.font.size = Pt(7.5)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(107, 114, 128)

    doc.add_page_break()

    # DEF-02
    p_d2 = doc.add_paragraph()
    p_d2.paragraph_format.space_before = Pt(4)
    p_d2.paragraph_format.space_after = Pt(4)
    r_d2 = p_d2.add_run("Defeito 02 (NOM5-DEF02): Criação de Conta sem Validação de Titularidade ou Confirmação de E-mail (teste@gmaill.com)")
    r_d2.font.name = "Arial"
    r_d2.font.size = Pt(11)
    r_d2.font.bold = True
    r_d2.font.color.rgb = COLOR_RED

    d2_items = [
        ("Caso de Teste Relacionado:", "CT-02"),
        ("Requisitos Violados:", "RF-001 (Cadastro e Autenticação), RNF-001 (Segurança de Acesso) e RNF-002 (Proteção contra Contas Espúrias)."),
        ("Ambiente de Ocorrência:", "Formulário 'Criar conta' / Painel 'Você' (http://localhost:8081/)."),
        ("Passos para Reprodução:", "1. No formulário de cadastro, preencher E-mail com endereço fictício ('teste@gmaill.com').\n2. Informar senhas e nome de usuário.\n3. Clicar em 'Criar conta'.\n4. Observar redirecionamento automático."),
        ("Resultado Esperado:", "O sistema deve reter a conta em estado pendente até que o titular confirme a posse do e-mail por link de verificação ou código OTP de 6 dígitos."),
        ("Resultado Obtido:", "O sistema cadastrou a conta instantaneamente e realizou autologin direto no aplicativo, concedendo acesso irrestrito sem nenhuma verificação de e-mail."),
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
        r_cap = p_cap.add_run("Figura 2: Evidência NOM5-DEF02 — Acesso direto liberado com e-mail fictício sem ativação prévia.")
        r_cap.font.name = "Arial"
        r_cap.font.size = Pt(7.5)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(107, 114, 128)

    doc.add_page_break()

    # DEF-03 + Resumo e Recomendações
    p_d3 = doc.add_paragraph()
    p_d3.paragraph_format.space_before = Pt(2)
    p_d3.paragraph_format.space_after = Pt(2)
    r_d3 = p_d3.add_run("Defeito 03 (NOM5-DEF03): Bypass de Validação em Cidade Natal (11 Salvo com Erro Ativo) Consumindo a Única Troca da Temporada")
    r_d3.font.name = "Arial"
    r_d3.font.size = Pt(10.5)
    r_d3.font.bold = True
    r_d3.font.color.rgb = COLOR_RED

    d3_items = [
        ("Caso Relacionado / Requisitos:", "CT-03 | RF-002 (Gestão de Perfil), RN-013 (Placar entre Cidades) e RNF-005 (Integridade)."),
        ("Ambiente:", "Tela 'Editar perfil' (Aba Você), http://localhost:8081/."),
        ("Passos para Reprodução:", "1. Em Editar perfil, digitar '11' em Cidade natal.\n2. Observar erro 'precisa ter pelo menos 2 letras.'.\n3. Clicar em 'Salvar alterações'."),
        ("Resultado Esperado:", "Bloquear a submissão com erro ativo, impedindo gravar dados numéricos e resguardando a troca da temporada."),
        ("Resultado Obtido:", "O botão não bloqueou e gravou '11' como cidade natal, consumindo irreversivelmente a única troca permitida da temporada."),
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
        doc.add_picture(IMG_DEF03, width=Inches(5.0))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(4)
        r_cap = p_cap.add_run("Figura 3: Evidência NOM5-DEF03 — Valor '11' salvo como cidade natal mesmo com erro ativo, queimando a troca da temporada.")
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
        ("Severidade dos Defeitos:", "3 Altas (100% dos defeitos)"),
        ("Prioridade de Correção:", "2 Altas (66,7%) | 1 Urgente (33,3%)")
    ]
    for row_idx, (lbl, val) in enumerate(sum_data):
        row = sum_table.rows[row_idx]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(3.0)
        c1.width = Inches(4.2)
        set_cell_background(c0, "FFF7ED")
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
        "1. Bloqueio no onSubmit: Condicionar a submissão dos formulários ao estado de erros (ex: if (Object.keys(errors).length > 0) return;) e desabilitar botões quando houver campos inválidos.\n"
        "2. Validação Estrita de Cidade e E-mail: Integrar busca oficial de municípios (IBGE) para proteger a RN-013 e implementar confirmação por e-mail antes de ativar a conta."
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
    <title>Relatório de Testes de Software — 5ª Bateria — NomadeRun</title>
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
                content: "NomadeRun (v5.0) — 5ª Bateria de Testes | PDS UNIFAN";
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
            background: linear-gradient(135deg, #9A3412 0%, #C2410C 100%);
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
            color: #FFEDD5;
            margin-bottom: 2px;
        }}

        .main-title {{
            font-size: 13.5pt;
            font-weight: bold;
            margin: 0 0 2px 0;
        }}

        .sub-title {{
            font-size: 8.3pt;
            color: #FED7AA;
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
            background-color: #FFF7ED;
            font-weight: bold;
            color: #C2410C;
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
            color: #C2410C;
            border-bottom: 1.5px solid #C2410C;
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
            background-color: #C2410C;
            color: #FFFFFF;
            padding: 4px 4px;
            font-weight: bold;
            text-align: left;
            border: 1px solid #C2410C;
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
            color: #C2410C;
        }}

        .evidence-img-container {{
            text-align: center;
            margin: 5px 0 3px 0;
        }}

        .evidence-img {{
            max-width: 82%;
            max-height: 225px;
            border: 1px solid #D1D5DB;
            border-radius: 5px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}

        .evidence-img-sm {{
            max-width: 72%;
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
            background-color: #FFF7ED;
            font-weight: bold;
            color: #C2410C;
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
            <div class="sub-title">Sistema Avaliado: NOMADE RUN — Gestão e Gamificação de Corridas Urbanas</div>
        </div>

        <table class="meta-table">
            <tr>
                <td class="meta-lbl">Ambiente de Teste:</td>
                <td class="meta-val">Expo Web (<code>http://localhost:8081/</code>) / Modo Demonstração & Cadastro Local</td>
            </tr>
            <tr>
                <td class="meta-lbl">Autores do Sistema:</td>
                <td class="meta-val">Gabryel Gomes Bahmad Camapum e Mateus Augusto De Faria Brito</td>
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
            O <strong>NOMADE RUN</strong> é uma plataforma de corrida urbana com gamificação de disputa de território em malha hexagonal H3. A 5ª Bateria de Testes avaliou com profundidade técnica a camada de validação e submissão de formulários nos módulos de autenticação e gestão de perfil, inspecionando o comportamento dos manipuladores <code>onSubmit</code> frente a dados com erro ativo e a proteção de cotas restritas da temporada competitiva (RN-013).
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
                    <td>RF-001<br>RNF-013</td>
                    <td>1. Em "Criar conta", digitar nome 'ttt' (3 chars).<br>2. Observar erro e clicar em "Criar conta".</td>
                    <td>Aceitar tamanho válido ou bloquear envio enquanto houver erro visual ativo.</td>
                    <td>Falso-positivo de erro ('3 a 20 chars') e submissão permitida, criando a conta 'ttt'.</td>
                    <td><span class="badge-failed">Reprovado</span><br><small style="font-size:6.3pt; color:#B91C1C;">NOM5-DEF01</small></td>
                </tr>
                <tr>
                    <td><strong>CT-02</strong></td>
                    <td>RF-001<br>RNF-001<br>RNF-002</td>
                    <td>1. Informar e-mail fictício ('teste@gmaill.com').<br>2. Submeter e verificar confirmação.</td>
                    <td>Exigir confirmação de titularidade do e-mail por link/OTP antes de liberar acesso.</td>
                    <td>Conta ativada com autologin direto na tela do usuário sem confirmação de e-mail.</td>
                    <td><span class="badge-failed">Reprovado</span><br><small style="font-size:6.3pt; color:#B91C1C;">NOM5-DEF02</small></td>
                </tr>
                <tr>
                    <td><strong>CT-03</strong></td>
                    <td>RF-002<br>RN-013<br>RNF-005</td>
                    <td>1. Em Editar perfil, digitar '11' em Cidade natal.<br>2. Observar erro e clicar em 'Salvar alterações'.</td>
                    <td>Bloquear envio impedindo salvar dados numéricos e proteger troca da temporada.</td>
                    <td>Erro visual exibido, mas valor '11' foi salvo consumindo a única troca da temporada.</td>
                    <td><span class="badge-failed">Reprovado</span><br><small style="font-size:6.3pt; color:#B91C1C;">NOM5-DEF03</small></td>
                </tr>
                <tr>
                    <td><strong>CT-04</strong></td>
                    <td>RF-007<br>RNF-010</td>
                    <td>1. Acessar a aba "Mapa".<br>2. Inspecionar hexágonos H3 e zonas de disputa.</td>
                    <td>Renderizar mapa vetorial com hexágonos H3 coloridos e indicadores territoriais.</td>
                    <td>Malha hexagonal H3 e barras de disputa entre facções renderizadas fluidamente.</td>
                    <td><span class="badge-approved">Aprovado</span></td>
                </tr>
                <tr>
                    <td><strong>CT-05</strong></td>
                    <td>RF-002</td>
                    <td>1. Em "Editar perfil", alternar Unidade entre km e mi.<br>2. Salvar preferência.</td>
                    <td>Persistir a preferência métrica e refletir no perfil do corredor.</td>
                    <td>Alternância entre Quilômetros (km) e Milhas (mi) funcional e persistida no perfil.</td>
                    <td><span class="badge-approved">Aprovado</span></td>
                </tr>
                <tr>
                    <td><strong>CT-06</strong></td>
                    <td>RF-001<br>RF-009</td>
                    <td>1. Navegar entre as 4 abas (Mapa, Arena, Clube, Você).<br>2. Verificar retenção de estado.</td>
                    <td>Transições instantâneas entre módulos sem perda de estado do corredor no Zustand.</td>
                    <td>Navegação rápida e íntegra com sincronização precisa de XP, nível e métricas.</td>
                    <td><span class="badge-approved">Aprovado</span></td>
                </tr>
            </tbody>
        </table>
    </div>

    <!-- ==================== PÁGINA 2: DEFEITO 01 ==================== -->
    <div class="page">
        <h2>3. Bloco 4: Registro e Classificação de Defeitos</h2>

        <div class="defect-box">
            <div class="defect-title">🔴 Defeito 01 (NOM5-DEF01): Inconsistência na Validação de Tamanho do Nome de Usuário (ttt) e Bypass no Envio do Cadastro</div>
            <div class="defect-field"><strong>Caso de Teste Relacionado:</strong> CT-01</div>
            <div class="defect-field"><strong>Requisitos Violados:</strong> RF-001 (Cadastro de Usuário), RNF-005 (Integridade de Dados Cadastrais) e RNF-013 (Validação e Mensagens Claras para Campos Inválidos).</div>
            <div class="defect-field"><strong>Ambiente de Ocorrência:</strong> Tela "Criar conta" (<code>http://localhost:8081/</code>).</div>
            <div class="defect-field"><strong>Passos para Reprodução:</strong><br>
                1. Acessar a tela inicial e acionar a opção de cadastro de conta.<br>
                2. Preencher um e-mail e senha válidos.<br>
                3. No campo <strong>Nome de usuário</strong>, digitar exatamente 3 letras (ex.: <code>ttt</code>).<br>
                4. Observar que o campo ganha contorno vermelho e exibe a mensagem de erro: <em>"O nome de usuário precisa ter de 3 a 20 caracteres."</em>.<br>
                5. Clicar no botão <strong>Criar conta</strong>.
            </div>
            <div class="defect-field"><strong>Resultado Esperado:</strong> Se a regra estipula "de 3 a 20 caracteres", a cadeia <code>ttt</code> (comprimento 3) deve ser tratada como válida. Caso o sistema adote restrição superior, o botão "Criar conta" deve permanecer desabilitado ou o manipulador de submissão (<code>onSubmit</code>) deve bloquear a requisição enquanto houver mensagens de erro ativas.</div>
            <div class="defect-field"><strong>Resultado Obtido:</strong> O sistema dispara um falso-positivo de erro para uma entrada de 3 caracteres e, de forma ainda mais crítica, <strong>não impede o envio</strong>. A requisição é processada com sucesso e o usuário é criado na base (<code>ttt</code>, avatar <code>TT</code>), ignorando a validação em tela.</div>
            <div class="defect-field"><strong>Classificação Técnica:</strong> Severidade: <span style="color:#B91C1C; font-weight:bold;">ALTA</span> | Prioridade: <span style="color:#B91C1C; font-weight:bold;">ALTA</span> | Status: <span style="color:#B91C1C; font-weight:bold;">ABERTO</span></div>
        </div>

        <div class="evidence-img-container">
            <img src="{img1_b64}" class="evidence-img" alt="Evidência do Defeito 01">
            <div class="evidence-caption">Figura 1: Evidência NOM5-DEF01 — Formulário de cadastro com erro ativo em 'ttt' submetido com sucesso e conta criada na tela 'Você'.</div>
        </div>
    </div>

    <!-- ==================== PÁGINA 3: DEFEITO 02 ==================== -->
    <div class="page">
        <h2>3. Bloco 4: Registro e Classificação de Defeitos (Continuação)</h2>

        <div class="defect-box">
            <div class="defect-title">🔴 Defeito 02 (NOM5-DEF02): Criação de Conta sem Validação de Titularidade ou Confirmação de E-mail (teste@gmaill.com)</div>
            <div class="defect-field"><strong>Caso de Teste Relacionado:</strong> CT-02</div>
            <div class="defect-field"><strong>Requisitos Violados:</strong> RF-001 (Cadastro e Autenticação de Usuários), RNF-001 (Segurança de Acesso) e RNF-002 (Proteção contra Contas Espúrias e Fraudes).</div>
            <div class="defect-field"><strong>Ambiente de Ocorrência:</strong> Formulário "Criar conta" / Tela "Você" (<code>http://localhost:8081/</code>).</div>
            <div class="defect-field"><strong>Passos para Reprodução:</strong><br>
                1. No formulário de cadastro, preencher o campo E-mail com um endereço fictício ou incorreto (ex.: <code>teste@gmaill.com</code>).<br>
                2. Informar senha, confirmar senha e nome de usuário.<br>
                3. Clicar no botão <strong>Criar conta</strong>.<br>
                4. Observar o redirecionamento imediato da aplicação.
            </div>
            <div class="defect-field"><strong>Resultado Esperado:</strong> O sistema deve reter a conta em estado pendente até que o titular confirme a posse do e-mail por link de verificação ou código OTP de 6 dígitos antes de conceder acesso ao aplicativo.</div>
            <div class="defect-field"><strong>Resultado Obtido:</strong> O sistema cadastrou a conta instantaneamente e realizou autologin direto na tela do usuário ("Você"), concedendo acesso integral a corridas e disputas territoriais sem nenhuma comprovação de titularidade de e-mail.</div>
            <div class="defect-field"><strong>Classificação Técnica:</strong> Severidade: <span style="color:#B91C1C; font-weight:bold;">ALTA</span> | Prioridade: <span style="color:#B91C1C; font-weight:bold;">ALTA</span> | Status: <span style="color:#B91C1C; font-weight:bold;">ABERTO</span></div>
        </div>

        <div class="evidence-img-container">
            <img src="{img2_b64}" class="evidence-img" alt="Evidência do Defeito 02">
            <div class="evidence-caption">Figura 2: Evidência NOM5-DEF02 — Acesso direto e autologin liberados com e-mail fictício sem envio de confirmação prévia.</div>
        </div>
    </div>

    <!-- ==================== PÁGINA 4: DEFEITO 03, QUADRO RESUMO E RECOMENDAÇÕES ==================== -->
    <div class="page">
        <h2>3. Bloco 4: Registro e Classificação de Defeitos (Continuação)</h2>

        <div class="defect-box" style="margin-bottom: 4px; padding: 6px 10px;">
            <div class="defect-title" style="font-size: 8.8pt; margin-bottom: 3px;">🔴 Defeito 03 (NOM5-DEF03): Bypass de Validação em Cidade Natal (11 Salvo com Erro Ativo) Consumindo a Única Troca da Temporada</div>
            <div class="defect-field" style="font-size: 7.6pt; margin-bottom: 2px;"><strong>Caso / Requisitos:</strong> CT-03 | RF-002 (Gestão de Perfil), RN-013 (Placar entre Cidades) e RNF-005 (Integridade e Confiabilidade de Dados).</div>
            <div class="defect-field" style="font-size: 7.6pt; margin-bottom: 2px;"><strong>Passos:</strong> 1. Em Editar perfil, digitar <code>11</code> em Cidade natal. 2. Observar erro <em>"precisa ter pelo menos 2 letras."</em>. 3. Clicar em <strong>Salvar alterações</strong>.</div>
            <div class="defect-field" style="font-size: 7.6pt; margin-bottom: 2px;"><strong>Resultado Esperado:</strong> Bloquear a submissão com erro ativo, impedindo gravar dados numéricos e resguardando a troca da temporada.</div>
            <div class="defect-field" style="font-size: 7.6pt; margin-bottom: 2px;"><strong>Resultado Obtido:</strong> O botão não bloqueou e gravou <code>11</code> como cidade natal, consumindo irreversivelmente a única troca permitida da temporada (<code>RN-013</code>).</div>
            <div class="defect-field" style="font-size: 7.6pt; margin-bottom: 1px;"><strong>Classificação:</strong> Severidade: <span style="color:#B91C1C; font-weight:bold;">ALTA</span> | Prioridade: <span style="color:#B91C1C; font-weight:bold;">URGENTE</span> | Status: <span style="color:#B91C1C; font-weight:bold;">ABERTO</span></div>
        </div>

        <div class="evidence-img-container" style="margin: 3px 0 2px 0;">
            <img src="{img3_b64}" class="evidence-img-sm" alt="Evidência do Defeito 03">
            <div class="evidence-caption" style="font-size: 6.8pt; margin-top: 2px;">Figura 3: Evidência NOM5-DEF03 — Valor numérico '11' salvo com sucesso na Cidade natal mesmo com erro ativo, queimando a cota da temporada.</div>
        </div>

        <h2>4. Quadro Resumo e Métricas da 5ª Bateria</h2>
        <table class="summary-table">
            <tr>
                <td class="summary-label">Total de Casos de Teste Executados:</td>
                <td class="summary-val"><strong>6 cenários formais mapeados</strong></td>
            </tr>
            <tr>
                <td class="summary-label">Casos Aprovados:</td>
                <td class="summary-val"><strong style="color:#C2410C;">3 casos homologados (50,0%)</strong></td>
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
                <td class="summary-val"><strong>3 Altas (100% dos defeitos)</strong></td>
            </tr>
            <tr>
                <td class="summary-label">Prioridade de Correção:</td>
                <td class="summary-val"><strong>2 Altas (66,7%) | 1 Urgente (33,3%)</strong></td>
            </tr>
        </table>

        <h2>5. Recomendações Técnicas de Engenharia de Software</h2>
        <div class="intro-text" style="font-size: 7.6pt; line-height: 1.18; margin-bottom: 0;">
            <strong>1. Bloqueio no onSubmit de Formulários:</strong> Condicionar o salvamento à ausência de erros (<code>if (Object.keys(errors).length &gt; 0) return;</code>) e desabilitar botões enquanto houver campos inválidos (<code>disabled={{!isValid}}</code>).
            <br>
            <strong>2. Validação Estrita de Cidade e E-mail:</strong> Integrar lista oficial do IBGE para blindar o ranking da <code>RN-013</code> e implementar ativação por e-mail (código de 6 dígitos) antes de liberar acesso irrestrito ao app.
        </div>
    </div>

</body>
</html>
"""
    weasyprint.HTML(string=html_content).write_pdf(PDF_PATH)
    print(f"PDF gerado com WeasyPrint: {PDF_PATH}")

if __name__ == "__main__":
    print("Iniciando compilação dos relatórios da 5ª Bateria de Testes — NomadeRun...")
    generate_markdown()
    generate_docx()
    generate_pdf()
    
    # Validação do número de páginas
    reader = pypdf.PdfReader(PDF_PATH)
    print(f"Total de páginas no PDF: {len(reader.pages)}")
    print("Compilação concluída com sucesso!")
