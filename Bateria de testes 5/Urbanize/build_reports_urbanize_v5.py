# -*- coding: utf-8 -*-
"""
Script de Geração dos Relatórios da 5ª Bateria de Testes do Urbanize (v5.0)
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

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EVIDENCIAS_DIR = os.path.join(BASE_DIR, "evidencias")
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Urbanize_V5.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Urbanize_V5.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes Urbanize V5.pdf")

# Imagens de evidências
IMG_DEF01 = os.path.join(EVIDENCIAS_DIR, "DEF01_login_sem_bloqueio_temporario_forca_bruta.png")
IMG_DEF02 = os.path.join(EVIDENCIAS_DIR, "DEF02_secretarias_status_dropdown_texto_desaparece_tema_claro.png")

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

**Sistema Avaliado:** Urbanize — Sistema de Gestão Urbana e Solicitações de Serviços Públicos  
**Versão Avaliada:** 5.0 (Quinta Bateria de Testes / Homologação Web e Auditoria de Segurança)  
**Ambiente de Teste:** Produção Web ([https://urbanize-pds-painelweb.vercel.app/](https://urbanize-pds-painelweb.vercel.app/))  
**Data da Execução:** 16 de novembro de 2026  
**Autores do Sistema Avaliado:** Alexandry Vieira Garcia, Phelipe Vieira Guimarães, Iury Rodrigues Correia de Siqueira e Letícia Rezende Souza (Equipe Urbanize)  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos de Software (ERS Urbanize v1.0), Relatório da 4ª Bateria de Testes (Novembro/2026) e Instrução da 5ª Bateria  

---

## 1. Caracterização do Sistema e Metodologia da 5ª Bateria

O **Urbanize** é uma plataforma distribuída multi-tenant de gestão urbana voltada a prefeituras e órgãos públicos municipais. A solução integra cidadãos a gestores e equipes operacionais de campo para triagem, despacho, execução e acompanhamento de ordens de serviços urbanos (limpeza de lotes baldios, remoção de entulhos, reparo de iluminação pública, controle de vetores). A arquitetura é composta por módulo mobile cidadão (Flutter/React Native), API backend (Node.js/TypeScript/PostgreSQL) e painel web administrativo responsivo com controle de acesso baseado em papéis (RBAC: ADMIN, MANAGER, DEPARTMENT_MANAGER e EXECUTOR).

### Objetivos da 5ª Bateria de Testes:
1. **Auditoria de Segurança de Autenticação contra Força Bruta (Brute-Force / RNF-001 e RNF-002):** Avaliar se a rota de autenticação administrativa do painel web impõe bloqueio temporário (*cooldown* / *rate limiting*) ou contagem de tentativas após repetidas falhas de senha, impedindo explorações automatizadas de credenciais.
2. **Auditoria de Usabilidade e Acessibilidade Visual no Tema Claro (WCAG 2.1 AA / RNF-004 e RNF-016):** Verificar o comportamento dos componentes interativos de seleção suspensa (*dropdown menus*) de status na tela de Secretarias sob o Tema Claro, inspecionando quebras de contraste tipográfico em estados de *hover* e foco.
3. **Validação de Estabilidade dos Retestes da 4ª Bateria:** Homologar a persistência da integridade na gestão de municípios (seletor estrito às 27 UFs brasileiras), o funcionamento da listagem com paginação e o chaveamento global de temas.

---

## 2. Bloco 3: Especificação e Execução dos Testes

Abaixo apresenta-se o quadro consolidado dos 6 casos de teste executados na versão 5.0:

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-064<br>RNF-001<br>RNF-002 | 1. Acessar `/login`.<br>2. Informar e-mail de gestor (`gestorgoiania@email.com`).<br>3. Digitar senha incorreta sucessivas vezes (mais de 5 a 10 vezes).<br>4. Observar bloqueio e contador. | O sistema deve aplicar política de contenção contra força bruta: alertar sobre tentativas restantes e acionar bloqueio temporário (ex: 30s a 60s) desabilitando o botão "Entrar". | O sistema exibiu a mensagem genérica estática *"E-mail ou senha inválidos"* e manteve o botão "Entrar" continuamente ativo e clicável, sem aplicar qualquer bloqueio temporário por segundos. | **Reprovado** | **URB5-DEF01** |
| **CT-02** | RNF-004<br>RNF-016<br>RF-064 | 1. No painel, ativar o **Tema Claro**.<br>2. Navegar até a aba **Secretarias** (`/secretarias`).<br>3. Clicar no seletor suspenso de Status ("Todas", "Ativas", "Inativas").<br>4. Mover/arrastar o mouse sobre a opção "Ativas". | O menu suspenso deve manter contraste visual adequado em todos os estados: fundo claro com tipografia escura em repouso e realce legível no hover/foco (WCAG 2.1 AA &ge; 4.5:1). | No hover sobre a opção "Ativas", o texto desaparece completamente da visão do usuário, deixando um retângulo em branco entre "Todas" e "Inativas" devido a texto branco sobre fundo branco. | **Reprovado** | **URB5-DEF02** |
| **CT-03** | RF-023<br>RNF-005 | 1. Acessar `/municipios`.<br>2. Verificar seletor de UFs no cadastro de novos municípios.<br>3. Testar ativação e inativação de município cadastrado. | Restrição estrita às 27 UFs válidas brasileiras e alternância consistente de status municipal com modais de confirmação. | Gestão de municípios segue operando perfeitamente com 27 UFs fechadas e confirmações de integridade homologadas. | **Aprovado** | *Reteste Homologado com Sucesso* |
| **CT-04** | RF-037<br>RF-064 | 1. Acessar `/secretarias`.<br>2. Verificar tabela de secretarias ativas ("Secretaria de Obras", "Secretaria dos Testes").<br>3. Testar busca textual e paginação ("Página 1 de 1"). | Renderização correta da listagem de secretarias com paginação funcional e filtros por descrição e responsáveis. | Listagem exibida perfeitamente com quantitativos de usuários, solicitações e categorias associadas. | **Aprovado** | *Cenário Íntegro* |
| **CT-05** | RF-064<br>RNF-004 | 1. Clicar no interruptor de Tema Claro/Escuro no menu lateral.<br>2. Verificar atualização das cores da casca estrutural do layout. | Alternância suave e imediata das cores estruturais da interface (fundo, barras laterais e cabeçalhos). | Layout estrutural atualiza perfeitamente entre modo escuro e modo claro em todas as telas principais. | **Aprovado** | *Cenário Íntegro* |
| **CT-06** | RF-035<br>RNF-014 | 1. Navegar até a tela "Mapa" (`/mapa`).<br>2. Observar carregamento dos pontos georreferenciados de ordens de serviço municipais. | Renderização fluida de mapa cartográfico interativo com marcadores clicáveis exibindo detalhes das solicitações. | Mapa carregado com marcadores nos bairros da cidade, exibindo cards resumidos ao clique. | **Aprovado** | *Cenário Íntegro* |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (URB5-DEF01)
* **Título:** Ausência de política de bloqueio temporário (*cooldown* / *rate limiting*) na autenticação após consecutivas falhas de senha, permitindo ataques de força bruta.
* **Caso de Teste Relacionado:** CT-01
* **Requisitos Violados:** RF-064 (Painel de Autenticação do Administrador e Gestor), RNF-001 (Segurança no Acesso e Controle de Credenciais) e RNF-002 (Proteção contra Tentativas Abusivas / Ataques de Força Bruta).
* **Ambiente de Ocorrência:** Tela de Login (`https://urbanize-pds-painelweb.vercel.app/login`).
* **Passos para Reprodução:**
  1. Acessar a tela inicial de login do painel web do Urbanize.
  2. Informar um e-mail válido de gestor municipal cadastrado (ex.: `gestorgoiania@email.com`).
  3. Preencher propositalmente uma senha incorreta no campo correspondente.
  4. Clicar repetidas vezes consecutivas no botão "Entrar" (mais de 5 a 10 tentativas sucessivas).
  5. Observar o comportamento do botão "Entrar", os campos de entrada e as mensagens de resposta.
* **Resultado Esperado:** O sistema deve implementar mecanismo de contenção de requisições abusivas (*rate limiting* / *brute-force protection*): alertar o usuário sobre o limite de tentativas toleradas e, após repetidas falhas (ex.: 3 a 5 tentativas incorretas), aplicar um bloqueio temporário por tempo determinado (ex.: 30 a 60 segundos), desabilitando a submissão com aviso claro ou contagem regressiva em tempo real.
* **Resultado Obtido:** O sistema apenas exibe a mensagem estática *"E-mail ou senha inválidos"* e mantém o botão "Entrar" continuamente habilitado e clicável de forma indeterminada, sem aplicar qualquer bloqueio por segundos, sem atraso progressivo e sem limitação de tentativas, permitindo envios ilimitados de requisições maliciosas de senha.
* **Evidência do Defeito:**
  * `evidencias/DEF01_login_sem_bloqueio_temporario_forca_bruta.png`
* **Severidade:** **Alta** (Vulnerabilidade de segurança em endpoint de autenticação que expõe contas administrativas a ataques automatizados de força bruta por dicionário).
* **Prioridade:** **Alta** (Correção urgente na camada de segurança do backend e interface).
* **Status:** **Aberto**

---

### 🔴 Defeito 02 (URB5-DEF02)
* **Título:** Quebra crítica de contraste tipográfico no hover do seletor suspenso de status de Secretarias no Tema Claro (texto branco sobre fundo branco tornando a opção invisível).
* **Caso de Teste Relacionado:** CT-02
* **Requisitos Violados:** RNF-004 (Design de Interface e Usabilidade), RNF-016 (Acessibilidade Visual / Diretrizes WCAG 2.1 AA - Critério 1.4.3 Contraste Mínimo 4.5:1) e RF-064 (Módulo de Gestão de Secretarias do Painel Web).
* **Ambiente de Ocorrência:** Tela de Gestão de Secretarias (`https://urbanize-pds-painelweb.vercel.app/secretarias`), Perfil Gestor/Admin, Tema Claro ativo.
* **Passos para Reprodução:**
  1. No painel web do Urbanize, certificar-se de que o **Tema Claro** está selecionado através do interruptor de tema no topo/menu lateral.
  2. Navegar até a aba **Secretarias** no menu lateral.
  3. Localizar a barra de filtros contendo o campo *"Buscar por nome ou descrição..."* e o seletor dropdown de status ("Todas", "Ativas", "Inativas").
  4. Clicar no dropdown para expandir as opções de status.
  5. Mover/arrastar o cursor do mouse sobre as opções da lista suspensa (especificamente sobre a opção "Ativas").
  6. Observar a legibilidade do texto da opção sob foco/hover.
* **Resultado Esperado:** Ao expandir o menu suspenso e mover o cursor sobre os itens no Tema Claro, o container e o estado ativo/hover devem manter alto contraste visual (fundo branco com texto escuro em repouso e fundo verde ou cinza escuro com texto destacado no hover), assegurando conformidade com as normas de acessibilidade WCAG 2.1 AA (contraste &ge; 4.5:1).
* **Resultado Obtido:** Quando o cursor do mouse é arrastado sobre a opção "Ativas", o texto desaparece completamente da visão do usuário, deixando um retângulo em branco entre "Todas" e "Inativas". A folha de estilos do tema claro aplica tipografia branca (`color: #ffffff`) no estado hover do componente sem aplicar uma cor de fundo contrastante (`background: #ffffff`), tornando a opção invisível e inacessível.
* **Evidência do Defeito:**
  * `evidencias/DEF02_secretarias_status_dropdown_texto_desaparece_tema_claro.png`
* **Severidade:** **Média** (Defeito de usabilidade e acessibilidade que compromete a navegação e filtragem no módulo de secretarias municipais).
* **Prioridade:** **Alta** (Necessária para garantir a integridade do Design System e a acessibilidade da aplicação no Tema Claro).
* **Status:** **Aberto**

---

## 4. Análise de Retestes e Rastreabilidade com a 4ª Bateria

Na 4ª Bateria de Testes (v4.0), foram registrados defeitos de quebra de contraste tipográfico em seletores suspensos no Tema Claro nas telas de Solicitações (`DEF-01`) e Atendimento (`DEF-02`). A auditoria da 5ª Bateria revelou:
1. **Recorrência do Padrão em Novos Módulos:** Embora ajustes tenham sido realizados em pontos específicos, a tela de **Secretarias** permaneceu com a mesma falha estrutural de Design System (`URB5-DEF02`), indicando que o seletor dropdown não foi refatorado como um componente compartilhado global com suporte padronizado a tokens de tema claro/escuro.
2. **Nova Superfície de Vulnerabilidade Detectada:** O teste de estresse na tela de login (`URB5-DEF01`) comprovou a ausência de middleware de contenção de tentativas abusivas (*rate limiter*), um requisito indispensável de segurança para sistemas corporativos e governamentais de gestão urbana.
3. **Módulos Estabilizados:** A gestão de municípios com restrição estrita às 27 UFs brasileiras e o mapa georreferenciado mantiveram conformidade total.

---

## 5. Quadro Resumo e Métricas da 5ª Bateria

* **Total de Casos de Teste Executados:** 6
* **Casos Aprovados:** 4 (66,7%)
* **Casos Reprovados:** 2 (33,3%)
* **Casos Bloqueados:** 0 (0%)
* **Total de Defeitos Registrados:** 2 (URB5-DEF01 e URB5-DEF02)
* **Severidade dos Defeitos:** 1 Alta (50%), 1 Média (50%)
* **Prioridade de Correção:** 2 Altas (100%)

---

## 6. Recomendações Técnicas de Engenharia de Software

1. **Implementação de Rate Limiting no Backend (Express/Node.js):**
   * Configurar middleware como `express-rate-limit` ou armazenamento temporário em Redis/MemoryStore na rota `POST /auth/login`.
   * Definir limite de 3 a 5 falhas consecutivas por IP/e-mail em janela de 15 minutos, retornando HTTP `429 Too Many Requests` com cabeçalho `Retry-After: 30` (ou 60 segundos).
   * No frontend, capturar o status 429 e aplicar desativação do botão "Entrar" com contagem regressiva visual.
2. **Unificação e Refatoração de Componentes de Select (Design System):**
   * Centralizar os menus suspensos de filtro em um único componente reutilizável (`<Select />` com Radix UI / Headless UI ou Tailwind).
   * Corrigir as classes condicionais de hover: assegurar que quando `theme === 'light'`, o estado `:hover` aplique `bg-emerald-600 text-white` ou mantenha `bg-gray-100 text-gray-900`, eliminando a combinação indevida de texto branco sobre fundo branco.

---

**Avaliador Responsável:** Gustavo de Almeida Sousa  
**Orientadora:** Profª. Dianne Dias Silva  
**Centro Universitário Alfredo Nasser (UNIFAN)** — Goiânia/Aparecida de Goiânia, GO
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

    # Cores da paleta Urbanize
    COLOR_PRIMARY = RGBColor(6, 95, 70)      # Emerald escuro
    COLOR_SECONDARY = RGBColor(5, 150, 105)  # Emerald médio
    COLOR_DARK = RGBColor(31, 41, 55)        # Cinza escuro
    COLOR_RED = RGBColor(185, 28, 28)        # Vermelho defeito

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
    run_sub = p_sub.add_run("Sistema Avaliado: Urbanize — Sistema de Gestão Urbana e Solicitações de Serviços Públicos\nHomologação Web, Acessibilidade Visual e Auditoria de Segurança contra Força Bruta")
    run_sub.font.name = "Arial"
    run_sub.font.size = Pt(9.5)
    run_sub.font.color.rgb = COLOR_SECONDARY

    # Tabela de Metadados
    meta_table = doc.add_table(rows=4, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Ambiente de Teste:", "Produção Web (https://urbanize-pds-painelweb.vercel.app/)"),
        ("Autores do Sistema:", "Alexandry Garcia, Phelipe Guimarães, Iury Siqueira e Letícia Rezende"),
        ("Avaliador Técnico:", "Gustavo de Almeida Sousa (8º Período — Engenharia de Software)"),
        ("Orientação / Disciplina:", "Profª. Dianne Dias Silva — Prática em Desenvolvimento de Software (PDS)")
    ]
    for row_idx, (label, val) in enumerate(meta_data):
        row = meta_table.rows[row_idx]
        cell_lbl, cell_val = row.cells[0], row.cells[1]
        cell_lbl.width = Inches(2.0)
        cell_val.width = Inches(5.2)
        set_cell_background(cell_lbl, "F0FDF4")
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
        "O Urbanize é uma plataforma distribuída multi-tenant voltada à gestão de serviços urbanos municipais. "
        "A 5ª Bateria de Testes teve como foco primário a auditoria de segurança da autenticação administrativa "
        "contra ataques de força bruta (brute-force), a verificação de conformidade de acessibilidade tipográfica "
        "no Tema Claro (WCAG 2.1 AA) e a validação de estabilidade dos retestes da gestão municipal."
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
        set_cell_background(cell, "065F46")
        set_cell_margins(cell, 60, 60, 80, 80)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(text)
        r.font.name = "Arial"
        r.font.size = Pt(8)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    cases_data = [
        ("CT-01", "RF-064\nRNF-001\nRNF-002", "Digitar senha errada sucessivas vezes na tela de login (/login) para testar limite de segurança.", "Acionar bloqueio temporário (cooldown 30s-60s) desabilitando botão 'Entrar'.", "Mensagem estática 'E-mail ou senha inválidos' e botão continuamente ativo.", "Reprovado (URB5-DEF01)"),
        ("CT-02", "RNF-004\nRNF-016\nRF-064", "Ativar Tema Claro e arrastar o cursor do mouse sobre o filtro de status em Secretarias.", "Manter contraste visível em todos os estados de hover/foco (WCAG 2.1 AA).", "No hover sobre 'Ativas', o texto desaparece completamente (branco sobre branco).", "Reprovado (URB5-DEF02)"),
        ("CT-03", "RF-023\nRNF-005", "Reteste da gestão de municípios com seletor estrito de 27 UFs e inativação/ativação.", "Manter 27 UFs fechadas brasileiras e integridade de status com modais.", "Gestão de municípios opera perfeitamente com integridade homologada.", "Aprovado"),
        ("CT-04", "RF-037\nRF-064", "Listagem de secretarias ativas na tela /secretarias com paginação e busca textual.", "Renderização fluida com indicadores de usuários, solicitações e categorias.", "Tabela exibe dados íntegros e paginação funcional ('Página 1 de 1').", "Aprovado"),
        ("CT-05", "RF-064\nRNF-004", "Alternância global entre Tema Claro e Escuro pelo interruptor do menu lateral.", "Atualização instantânea das cores da interface estrutural.", "Paleta do layout estrutural atualiza perfeitamente entre os modos.", "Aprovado"),
        ("CT-06", "RF-035\nRNF-014", "Navegação e visualização georreferenciada de chamados urbanos na tela Mapa.", "Carregamento de marcadores interativos sobre os bairros do município.", "Mapa operacional com marcadores clicáveis e cards de ordens de serviço.", "Aprovado")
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
    r_d1 = p_d1.add_run("Defeito 01 (URB5-DEF01): Ausência de Política de Bloqueio Temporário (Cooldown) na Autenticação contra Ataques de Força Bruta")
    r_d1.font.name = "Arial"
    r_d1.font.size = Pt(11)
    r_d1.font.bold = True
    r_d1.font.color.rgb = COLOR_RED

    d1_items = [
        ("Caso de Teste Relacionado:", "CT-01"),
        ("Requisitos Violados:", "RF-064 (Autenticação do Painel Web), RNF-001 (Segurança de Acesso) e RNF-002 (Proteção contra Tentativas Abusivas)."),
        ("Ambiente de Ocorrência:", "Tela de Login (https://urbanize-pds-painelweb.vercel.app/login)."),
        ("Passos para Reprodução:", "1. Acessar a tela inicial de login (/login).\n2. Informar um e-mail de gestor cadastrado (gestorgoiania@email.com).\n3. Preencher propositalmente uma senha incorreta.\n4. Clicar sucessivas vezes no botão 'Entrar' (5 a 10 tentativas consecutivas).\n5. Observar as notificações de erro e o comportamento do botão 'Entrar'."),
        ("Resultado Esperado:", "O sistema deve aplicar política de contenção de requisições abusivas: alertar sobre tentativas restantes e, após falhas consecutivas (ex: 3 a 5 tentativas), acionar bloqueio temporário (cooldown de 30 a 60 segundos), desabilitando a submissão com aviso claro ou contagem regressiva em tempo real."),
        ("Resultado Obtido:", "O sistema permanece apresentando a mensagem estática 'E-mail ou senha inválidos' e mantém o botão 'Entrar' continuamente ativo e clicável de forma indeterminada, sem aplicar qualquer bloqueio por segundos ou limite de tentativas."),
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
        doc.add_picture(IMG_DEF01, width=Inches(5.8))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(6)
        r_cap = p_cap.add_run("Figura 1: Evidência URB5-DEF01 — Múltiplas tentativas de login com erro sem bloqueio temporário.")
        r_cap.font.name = "Arial"
        r_cap.font.size = Pt(7.5)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(107, 114, 128)

    doc.add_page_break()

    # DEF-02
    p_d2 = doc.add_paragraph()
    p_d2.paragraph_format.space_before = Pt(4)
    p_d2.paragraph_format.space_after = Pt(4)
    r_d2 = p_d2.add_run("Defeito 02 (URB5-DEF02): Desaparecimento de Texto no Hover do Seletor de Status de Secretarias no Tema Claro (Texto Branco sobre Fundo Branco)")
    r_d2.font.name = "Arial"
    r_d2.font.size = Pt(11)
    r_d2.font.bold = True
    r_d2.font.color.rgb = COLOR_RED

    d2_items = [
        ("Caso de Teste Relacionado:", "CT-02"),
        ("Requisitos Violados:", "RNF-004 (Design de Interface e Usabilidade), RNF-016 (Acessibilidade Visual / WCAG 2.1 AA - Critério 1.4.3 Contraste Mínimo 4.5:1) e RF-064 (Gestão de Secretarias no Painel Web)."),
        ("Ambiente de Ocorrência:", "Tela de Gestão de Secretarias (/secretarias), Tema Claro ativo."),
        ("Passos para Reprodução:", "1. Certificar-se de que o Tema Claro está ativo no painel web.\n2. Navegar até a aba Secretarias no menu lateral.\n3. Localizar o seletor suspenso de status ('Todas', 'Ativas', 'Inativas') ao lado do campo de busca.\n4. Clicar no menu para expandir as opções de status.\n5. Mover/arrastar o cursor do mouse sobre a opção 'Ativas'.\n6. Observar o desaparecimento do texto sob foco/hover."),
        ("Resultado Esperado:", "O menu suspenso deve manter coerência visual e contraste em conformidade com as diretrizes WCAG 2.1 AA (contraste >= 4.5:1), exibindo texto escuro em repouso e plano de fundo contrastante (verde ou cinza) com tipografia destacada no hover."),
        ("Resultado Obtido:", "Ao passar o cursor do mouse sobre a opção 'Ativas', a palavra simplesmente desaparece visualmente, deixando uma lacuna em branco entre 'Todas' e 'Inativas'. A classe CSS aplica fonte branca (#ffffff) sobre fundo branco (#ffffff), tornando a opção invisível."),
        ("Classificação Técnica:", "Severidade: MÉDIA | Prioridade: ALTA | Status: ABERTO")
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
        doc.add_picture(IMG_DEF02, width=Inches(5.8))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(6)
        r_cap = p_cap.add_run("Figura 2: Evidência URB5-DEF02 — Opção 'Ativas' desaparece no hover devido a contraste branco sobre branco.")
        r_cap.font.name = "Arial"
        r_cap.font.size = Pt(7.5)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(107, 114, 128)

    doc.add_page_break()

    # Seção 4: Análise de Retestes e Rastreabilidade
    h4 = doc.add_heading(level=1)
    h4.paragraph_format.space_before = Pt(4)
    h4.paragraph_format.space_after = Pt(4)
    r_h4 = h4.add_run("4. Análise de Retestes e Rastreabilidade com a 4ª Bateria")
    r_h4.font.name = "Arial"
    r_h4.font.size = Pt(11)
    r_h4.font.bold = True
    r_h4.font.color.rgb = COLOR_PRIMARY

    p_rt = doc.add_paragraph()
    p_rt.paragraph_format.space_after = Pt(4)
    p_rt.paragraph_format.line_spacing = 1.15
    r_rt = p_rt.add_run(
        "Na 4ª Bateria, verificou-se o desaparecimento de texto em seletores no Tema Claro nas telas de Solicitações e Atendimento. "
        "Na 5ª Bateria, constatou-se que a falha persiste no módulo de Secretarias (URB5-DEF02), comprovando a ausência de um Design System "
        "centralizado com classes de hover unificadas para componentes dropdown. Paralelamente, o teste de autenticação identificou "
        "uma vulnerabilidade crítica de força bruta no endpoint administrativo (URB5-DEF01)."
    )
    r_rt.font.name = "Arial"
    r_rt.font.size = Pt(8.5)
    r_rt.font.color.rgb = COLOR_DARK

    # Seção 5: Quadro Resumo
    h5 = doc.add_heading(level=1)
    h5.paragraph_format.space_before = Pt(6)
    h5.paragraph_format.space_after = Pt(4)
    r_h5 = h5.add_run("5. Quadro Resumo e Métricas Consolidadas")
    r_h5.font.name = "Arial"
    r_h5.font.size = Pt(11)
    r_h5.font.bold = True
    r_h5.font.color.rgb = COLOR_PRIMARY

    sum_table = doc.add_table(rows=6, cols=2)
    sum_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sum_data = [
        ("Total de Casos de Teste Executados:", "6 cenários formais mapeados"),
        ("Casos Aprovados:", "4 casos homologados (66,7%)"),
        ("Casos Reprovados:", "2 defeitos críticos/altos registrados (33,3%)"),
        ("Casos Bloqueados:", "0 casos bloqueados (0%)"),
        ("Severidade dos Defeitos:", "1 Alta (50%) | 1 Média (50%)"),
        ("Prioridade de Correção:", "2 Altas (100% dos defeitos)")
    ]
    for row_idx, (lbl, val) in enumerate(sum_data):
        row = sum_table.rows[row_idx]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(3.2)
        c1.width = Inches(4.0)
        set_cell_background(c0, "F0FDF4")
        set_cell_background(c1, "FAFAFA")
        set_cell_margins(c0, 40, 40, 80, 80)
        set_cell_margins(c1, 40, 40, 80, 80)
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(lbl)
        r0.font.name = "Arial"
        r0.font.size = Pt(8.2)
        r0.font.bold = True
        r0.font.color.rgb = COLOR_PRIMARY
        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(0)
        r1 = p1.add_run(val)
        r1.font.name = "Arial"
        r1.font.size = Pt(8.2)
        r1.font.color.rgb = COLOR_DARK

    # Seção 6: Recomendações
    h6 = doc.add_heading(level=1)
    h6.paragraph_format.space_before = Pt(8)
    h6.paragraph_format.space_after = Pt(4)
    r_h6 = h6.add_run("6. Recomendações Técnicas de Engenharia de Software")
    r_h6.font.name = "Arial"
    r_h6.font.size = Pt(11)
    r_h6.font.bold = True
    r_h6.font.color.rgb = COLOR_PRIMARY

    p_rec = doc.add_paragraph()
    p_rec.paragraph_format.space_after = Pt(12)
    p_rec.paragraph_format.line_spacing = 1.15
    r_rec = p_rec.add_run(
        "1. Segurança no Login: Incorporar middleware express-rate-limit no backend (rota POST /auth/login) com limite de 3 a 5 "
        "falhas consecutivas por IP/e-mail em janela de 15 minutos, retornando HTTP 429 com Retry-After: 30s. Integrar no frontend "
        "com bloqueio visual e contagem regressiva.\n"
        "2. Refatoração de Design System (Tema Claro): Centralizar o componente <Select /> utilizando bibliotecas consistentes "
        "(Radix UI / Tailwind CSS) e assegurar que no Tema Claro o hover aplique fundo contrastante (ex: bg-emerald-600 text-white) "
        "ou preserve tipografia escura (bg-gray-100 text-gray-900), eliminando o conflito de texto branco sobre fundo branco."
    )
    r_rec.font.name = "Arial"
    r_rec.font.size = Pt(8)
    r_rec.font.color.rgb = COLOR_DARK

    # Assinaturas
    p_sig = doc.add_paragraph()
    p_sig.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sig.paragraph_format.space_before = Pt(16)
    p_sig.paragraph_format.space_after = Pt(0)
    r_sig = p_sig.add_run(
        "_____________________________________________          _____________________________________________\n"
        "Gustavo de Almeida Sousa                              Profª. Dianne Dias Silva\n"
        "Responsável Técnico / Avaliador                       Orientadora Acadêmica — PDS / UNIFAN"
    )
    r_sig.font.name = "Arial"
    r_sig.font.size = Pt(8)
    r_sig.font.color.rgb = RGBColor(107, 114, 128)

    doc.save(DOCX_PATH)
    print(f"Word gerado: {DOCX_PATH}")

def generate_pdf():
    img1_b64 = get_base64_image(IMG_DEF01)
    img2_b64 = get_base64_image(IMG_DEF02)

    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Relatório de Testes de Software — 5ª Bateria — Urbanize</title>
    <style>
        @page {{
            size: A4 portrait;
            margin: 1.2cm 1.4cm 1.2cm 1.4cm;
            @bottom-right {{
                content: "Página " counter(page) " de " counter(pages);
                font-family: Arial, sans-serif;
                font-size: 7.5pt;
                color: #6B7280;
            }}
            @bottom-left {{
                content: "Urbanize (v5.0) — 5ª Bateria de Testes | PDS UNIFAN";
                font-family: Arial, sans-serif;
                font-size: 7.5pt;
                color: #6B7280;
            }}
        }}

        body {{
            font-family: Arial, Helvetica, sans-serif;
            color: #1F2937;
            font-size: 8.6pt;
            line-height: 1.28;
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
            background: linear-gradient(135deg, #064E3B 0%, #065F46 100%);
            color: #FFFFFF;
            padding: 10px 14px;
            border-radius: 6px;
            margin-bottom: 8px;
        }}

        .inst-title {{
            font-size: 8pt;
            font-weight: bold;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            color: #A7F3D0;
            margin-bottom: 2px;
        }}

        .main-title {{
            font-size: 13.5pt;
            font-weight: bold;
            margin: 0 0 3px 0;
        }}

        .sub-title {{
            font-size: 8.5pt;
            color: #E2E8F0;
            margin: 0;
        }}

        .meta-table {{
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 8px;
            font-size: 8pt;
        }}

        .meta-table td {{
            padding: 4px 7px;
            border: 1px solid #E5E7EB;
        }}

        .meta-lbl {{
            background-color: #ECFDF5;
            font-weight: bold;
            color: #065F46;
            width: 25%;
        }}

        .meta-val {{
            background-color: #FAFAFA;
            color: #1F2937;
            width: 75%;
        }}

        h2 {{
            font-size: 10.2pt;
            font-weight: bold;
            color: #065F46;
            border-bottom: 1.5px solid #065F46;
            padding-bottom: 2px;
            margin: 6px 0 5px 0;
            text-transform: uppercase;
            letter-spacing: 0.3px;
        }}

        .intro-text {{
            font-size: 8.2pt;
            line-height: 1.25;
            color: #374151;
            margin-bottom: 7px;
            text-align: justify;
        }}

        .cases-table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 7.5pt;
            margin-top: 4px;
        }}

        .cases-table th {{
            background-color: #065F46;
            color: #FFFFFF;
            padding: 5px 4px;
            font-weight: bold;
            text-align: left;
            border: 1px solid #065F46;
        }}

        .cases-table td {{
            padding: 4px 4px;
            border: 1px solid #E5E7EB;
            vertical-align: top;
            line-height: 1.18;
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
            padding: 9px 12px;
            margin-bottom: 8px;
        }}

        .defect-title {{
            font-size: 10pt;
            font-weight: bold;
            color: #B91C1C;
            margin-bottom: 6px;
        }}

        .defect-field {{
            margin-bottom: 4px;
            font-size: 8.2pt;
            line-height: 1.23;
        }}

        .defect-field strong {{
            color: #065F46;
        }}

        .evidence-img-container {{
            text-align: center;
            margin: 6px 0 4px 0;
        }}

        .evidence-img {{
            max-width: 90%;
            max-height: 250px;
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
            padding: 4px 8px;
            border: 1px solid #E5E7EB;
        }}

        .summary-label {{
            background-color: #ECFDF5;
            font-weight: bold;
            color: #065F46;
            width: 40%;
        }}

        .summary-val {{
            background-color: #FAFAFA;
            color: #1F2937;
            width: 60%;
        }}

        .signatures-container {{
            margin-top: 18px;
            display: flex;
            justify-content: space-between;
            font-size: 7.8pt;
            color: #4B5563;
            text-align: center;
        }}

        .signature-line {{
            width: 45%;
            border-top: 1px solid #9CA3AF;
            padding-top: 4px;
        }}
    </style>
</head>
<body>

    <!-- ==================== PÁGINA 1: CABEÇALHO, INTRODUÇÃO E BLOCO 3 ==================== -->
    <div class="page">
        <div class="header-box">
            <div class="inst-title">Centro Universitário Alfredo Nasser — UNIFAN | Prática em Desenvolvimento de Software</div>
            <div class="main-title">Relatório de Testes de Software — 5ª Bateria (v5.0)</div>
            <div class="sub-title">Sistema Avaliado: Urbanize — Sistema de Gestão Urbana e Solicitações de Serviços Públicos</div>
        </div>

        <table class="meta-table">
            <tr>
                <td class="meta-lbl">Ambiente de Teste:</td>
                <td class="meta-val">Produção Web (<a href="https://urbanize-pds-painelweb.vercel.app/" style="color:#065F46; text-decoration:none;">https://urbanize-pds-painelweb.vercel.app/</a>)</td>
            </tr>
            <tr>
                <td class="meta-lbl">Autores do Sistema:</td>
                <td class="meta-val">Alexandry Vieira Garcia, Phelipe Vieira Guimarães, Iury Rodrigues Correia de Siqueira e Letícia Rezende Souza</td>
            </tr>
            <tr>
                <td class="meta-lbl">Avaliador Técnico:</td>
                <td class="meta-val"><strong>Gustavo de Almeida Sousa</strong> (8º Período — Engenharia de Software)</td>
            </tr>
            <tr>
                <td class="meta-lbl">Orientação / Data:</td>
                <td class="meta-val">Profª. Dianne Dias Silva | Execução formal em 16 de novembro de 2026</td>
            </tr>
        </table>

        <h2>1. Caracterização do Sistema e Metodologia da 5ª Bateria</h2>
        <div class="intro-text">
            O <strong>Urbanize</strong> é uma plataforma multi-tenant de gestão urbana para prefeituras e órgãos públicos, integrando cidadãos, gestores municipais e equipes operacionais. A 5ª Bateria de Testes concentrou-se na auditoria de segurança da autenticação administrativa contra ataques de força bruta (brute-force), na análise de usabilidade e acessibilidade tipográfica no Tema Claro (WCAG 2.1 AA) e na verificação da manutenção de conformidade da gestão municipal e visualizações georreferenciadas.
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
                    <td>RF-064<br>RNF-001<br>RNF-002</td>
                    <td>1. Acessar tela de login (/login).<br>2. Inserir e-mail de gestor.<br>3. Digitar senha incorreta sucessivas vezes (>5 tentativas).</td>
                    <td>Acionar política de bloqueio temporário (cooldown de 30s-60s) desabilitando o botão "Entrar".</td>
                    <td>Mensagem estática "E-mail ou senha inválidos" e botão continuamente ativo e clicável.</td>
                    <td><span class="badge-failed">Reprovado</span><br><small style="font-size:6.5pt; color:#B91C1C;">URB5-DEF01</small></td>
                </tr>
                <tr>
                    <td><strong>CT-02</strong></td>
                    <td>RNF-004<br>RNF-016<br>RF-064</td>
                    <td>1. Ativar Tema Claro.<br>2. Acessar /secretarias.<br>3. Clicar no seletor de status e arrastar o cursor sobre "Ativas".</td>
                    <td>Manter contraste adequado em repouso e no hover/foco (WCAG 2.1 AA &ge; 4.5:1).</td>
                    <td>No hover sobre "Ativas", o texto desaparece completamente (texto branco sobre fundo branco).</td>
                    <td><span class="badge-failed">Reprovado</span><br><small style="font-size:6.5pt; color:#B91C1C;">URB5-DEF02</small></td>
                </tr>
                <tr>
                    <td><strong>CT-03</strong></td>
                    <td>RF-023<br>RNF-005</td>
                    <td>1. Acessar /municipios.<br>2. Verificar seletor de 27 UFs no cadastro.<br>3. Testar inativação e ativação.</td>
                    <td>Restrição estrita às 27 UFs brasileiras e confirmações seguras de inativação.</td>
                    <td>Gestão municipal mantém as 27 UFs e confirmações seguras perfeitamente homologadas.</td>
                    <td><span class="badge-approved">Aprovado</span></td>
                </tr>
                <tr>
                    <td><strong>CT-04</strong></td>
                    <td>RF-037<br>RF-064</td>
                    <td>1. Acessar /secretarias.<br>2. Conferir tabela de secretarias ativas.<br>3. Verificar paginação e busca textual.</td>
                    <td>Listagem íntegra com métricas de usuários, solicitações, categorias e paginação.</td>
                    <td>Secretarias listadas perfeitamente com paginação "Página 1 de 1 - 2 encontradas".</td>
                    <td><span class="badge-approved">Aprovado</span></td>
                </tr>
                <tr>
                    <td><strong>CT-05</strong></td>
                    <td>RF-064<br>RNF-004</td>
                    <td>1. Clicar no interruptor de alternância de tema no menu lateral.<br>2. Verificar resposta da casca visual.</td>
                    <td>Transição imediata e suave entre tema claro e tema escuro no layout estrutural.</td>
                    <td>Cores estruturais do painel atualizam com perfeição entre modo claro e escuro.</td>
                    <td><span class="badge-approved">Aprovado</span></td>
                </tr>
                <tr>
                    <td><strong>CT-06</strong></td>
                    <td>RF-035<br>RNF-014</td>
                    <td>1. Acessar tela Mapa (/mapa).<br>2. Observar plotagem de chamados urbanos georreferenciados.</td>
                    <td>Exibição fluida de mapa com marcadores interativos e cards de solicitação.</td>
                    <td>Mapa cartográfico interativo renderiza chamados municipais georreferenciados.</td>
                    <td><span class="badge-approved">Aprovado</span></td>
                </tr>
            </tbody>
        </table>
    </div>

    <!-- ==================== PÁGINA 2: DEFEITO 01 ==================== -->
    <div class="page">
        <h2>3. Bloco 4: Registro e Classificação de Defeitos</h2>

        <div class="defect-box">
            <div class="defect-title">🔴 Defeito 01 (URB5-DEF01): Ausência de Política de Bloqueio Temporário (Cooldown) na Autenticação contra Ataques de Força Bruta</div>
            <div class="defect-field"><strong>Caso de Teste Relacionado:</strong> CT-01</div>
            <div class="defect-field"><strong>Requisitos Violados:</strong> RF-064 (Autenticação do Painel Web), RNF-001 (Segurança de Acesso e Controle de Credenciais) e RNF-002 (Proteção contra Tentativas Abusivas / Ataques de Força Bruta).</div>
            <div class="defect-field"><strong>Ambiente de Ocorrência:</strong> Tela de Login (<a href="https://urbanize-pds-painelweb.vercel.app/login" style="color:#065F46; text-decoration:none;">https://urbanize-pds-painelweb.vercel.app/login</a>).</div>
            <div class="defect-field"><strong>Passos para Reprodução:</strong><br>
                1. Acessar a tela inicial de autenticação do painel web do Urbanize.<br>
                2. Informar um endereço de e-mail de gestor municipal existente (ex.: <code>gestorgoiania@email.com</code>).<br>
                3. Preencher propositalmente uma senha incorreta no campo correspondente.<br>
                4. Clicar repetidas vezes consecutivas no botão "Entrar" (mais de 5 a 10 tentativas sucessivas).<br>
                5. Observar as notificações emitidas e o estado do botão "Entrar".
            </div>
            <div class="defect-field"><strong>Resultado Esperado:</strong> O sistema deve implementar mecanismo de contenção de tentativas abusivas (rate limiting / brute-force protection): alertar o usuário sobre o limite de tentativas restantes e, ao atingir o limite (ex.: 3 a 5 falhas consecutivas), aplicar bloqueio temporário (cooldown de 30 a 60 segundos), desabilitando a submissão com aviso claro ou contagem regressiva em tempo real.</div>
            <div class="defect-field"><strong>Resultado Obtido:</strong> O sistema apenas exibe a notificação genérica estática <em>"E-mail ou senha inválidos"</em> e mantém o botão "Entrar" continuamente ativo e clicável de forma indeterminada, sem aplicar qualquer bloqueio temporário por segundos, sem atraso progressivo e sem limitação de tentativas, permitindo envios ilimitados de requisições de senha por script malicioso.</div>
            <div class="defect-field"><strong>Classificação Técnica:</strong> Severidade: <span style="color:#B91C1C; font-weight:bold;">ALTA</span> | Prioridade: <span style="color:#B91C1C; font-weight:bold;">ALTA</span> | Status: <span style="color:#B91C1C; font-weight:bold;">ABERTO</span></div>
        </div>

        <div class="evidence-img-container">
            <img src="{img1_b64}" class="evidence-img" alt="Evidência do Defeito 01">
            <div class="evidence-caption">Figura 1: Evidência URB5-DEF01 — Sucessivas tentativas de login com erro sem bloqueio temporário e botão "Entrar" continuamente ativo.</div>
        </div>
    </div>

    <!-- ==================== PÁGINA 3: DEFEITO 02 ==================== -->
    <div class="page">
        <h2>3. Bloco 4: Registro e Classificação de Defeitos (Continuação)</h2>

        <div class="defect-box">
            <div class="defect-title">🔴 Defeito 02 (URB5-DEF02): Desaparecimento de Texto no Hover do Seletor de Status de Secretarias no Tema Claro (Texto Branco sobre Fundo Branco)</div>
            <div class="defect-field"><strong>Caso de Teste Relacionado:</strong> CT-02</div>
            <div class="defect-field"><strong>Requisitos Violados:</strong> RNF-004 (Design de Interface e Usabilidade), RNF-016 (Acessibilidade Visual / Diretrizes WCAG 2.1 AA - Critério 1.4.3 Contraste Mínimo 4.5:1) e RF-064 (Gestão de Secretarias no Painel Web).</div>
            <div class="defect-field"><strong>Ambiente de Ocorrência:</strong> Tela de Gestão de Secretarias (<code>/secretarias</code>), Perfil Gestor/Admin, Tema Claro ativo.</div>
            <div class="defect-field"><strong>Passos para Reprodução:</strong><br>
                1. Certificar-se de que o <strong>Tema Claro</strong> está ativo no painel web.<br>
                2. Navegar até a aba <strong>Secretarias</strong> no menu lateral esquerdo.<br>
                3. Localizar o seletor dropdown de status ("Todas", "Ativas", "Inativas") ao lado do campo de busca.<br>
                4. Clicar no menu para expandir a lista suspensa de opções de filtragem.<br>
                5. Mover/arrastar o cursor do mouse sobre a opção "Ativas".<br>
                6. Observar o comportamento visual e a legibilidade do texto da opção sob foco/hover.
            </div>
            <div class="defect-field"><strong>Resultado Esperado:</strong> O menu suspenso deve manter coerência visual e contraste em conformidade com as diretrizes WCAG 2.1 AA (contraste &ge; 4.5:1), exibindo texto escuro em repouso e plano de fundo contrastante (verde ou cinza) com tipografia destacada no hover, assegurando legibilidade imediata de todas as opções de filtragem.</div>
            <div class="defect-field"><strong>Resultado Obtido:</strong> Ao passar o cursor do mouse sobre a opção "Ativas", a palavra simplesmente desaparece visualmente, deixando uma lacuna em branco entre "Todas" e "Inativas". A classe CSS do componente aplica fonte branca (<code>#ffffff</code>) sobre o plano de fundo também branco (<code>#ffffff</code>), tornando a opção invisível para o operador municipal.</div>
            <div class="defect-field"><strong>Classificação Técnica:</strong> Severidade: <span style="color:#B91C1C; font-weight:bold;">MÉDIA</span> | Prioridade: <span style="color:#B91C1C; font-weight:bold;">ALTA</span> | Status: <span style="color:#B91C1C; font-weight:bold;">ABERTO</span></div>
        </div>

        <div class="evidence-img-container">
            <img src="{img2_b64}" class="evidence-img" alt="Evidência do Defeito 02">
            <div class="evidence-caption">Figura 2: Evidência URB5-DEF02 — Quebra severa de contraste no hover da opção "Ativas" do seletor de Secretarias no Tema Claro.</div>
        </div>
    </div>

    <!-- ==================== PÁGINA 4: RETESTES, QUADRO RESUMO E RECOMENDAÇÕES ==================== -->
    <div class="page">
        <h2>4. Análise de Retestes e Rastreabilidade com a 4ª Bateria</h2>
        <div class="intro-text">
            Na 4ª Bateria de Testes (v4.0), foram registrados defeitos graves de quebra de contraste tipográfico em seletores suspensos no Tema Claro nas telas de Solicitações (DEF-01) e Atendimento (DEF-02). A auditoria da 5ª Bateria revelou:
            <br>• <strong>Recorrência do Padrão em Novos Módulos:</strong> Embora correções parciais tenham sido aplicadas em outros seletores, o módulo de <strong>Secretarias</strong> apresentou exatamente a mesma anomalia de estilo (URB5-DEF02). Isso evidencia que os seletores dropdown não derivam de um componente unificado com tokens de tema consolidados no Design System.
            <br>• <strong>Vulnerabilidade de Segurança Detectada:</strong> O teste de autenticação comprovou ausência de controle contra ataques de força bruta (URB5-DEF01), permitindo submissão ilimitada de requisições de senha em ambiente produtivo.
            <br>• <strong>Módulos Estabilizados:</strong> A gestão de municípios com validação fechada das 27 UFs e a visualização cartográfica no Mapa mantiveram excelente estabilidade.
        </div>

        <h2>5. Quadro Resumo e Métricas Consolidadas</h2>
        <table class="summary-table">
            <tr>
                <td class="summary-label">Total de Casos de Teste Executados:</td>
                <td class="summary-val"><strong>6 cenários formais mapeados</strong></td>
            </tr>
            <tr>
                <td class="summary-label">Casos Aprovados:</td>
                <td class="summary-val"><strong style="color:#065F46;">4 casos homologados (66,7%)</strong></td>
            </tr>
            <tr>
                <td class="summary-label">Casos Reprovados:</td>
                <td class="summary-val"><strong style="color:#B91C1C;">2 defeitos críticos/altos registrados (33,3%)</strong></td>
            </tr>
            <tr>
                <td class="summary-label">Casos Bloqueados:</td>
                <td class="summary-val">0 casos bloqueados (0,0%)</td>
            </tr>
            <tr>
                <td class="summary-label">Severidade dos Defeitos:</td>
                <td class="summary-val">1 Alta (50,0%) | 1 Média (50,0%)</td>
            </tr>
            <tr>
                <td class="summary-label">Prioridade de Correção:</td>
                <td class="summary-val"><strong>2 Altas (100% dos defeitos)</strong></td>
            </tr>
        </table>

        <h2>6. Recomendações Técnicas de Engenharia de Software</h2>
        <div class="intro-text">
            <strong>1. Implementação de Rate Limiting e Cooldown no Backend:</strong> Adicionar middleware como <code>express-rate-limit</code> na rota <code>POST /auth/login</code> com limite de 3 a 5 falhas consecutivas em janela de 15 minutos, retornando HTTP <code>429 Too Many Requests</code> com cabeçalho <code>Retry-After: 30</code> (ou 60 segundos). No frontend React/Vite, capturar o status 429, desabilitar os campos de entrada e o botão "Entrar" e renderizar uma contagem regressiva em tempo real.
            <br><br>
            <strong>2. Refatoração e Padronização do Componente de Select no Design System:</strong> Centralizar o menu suspenso em um componente compartilhado (ex.: <code>&lt;Select /&gt;</code> baseado em Tailwind CSS ou Radix UI). Ajustar a estilização para que, quando o Tema Claro estiver selecionado, a pseudoclasse <code>:hover</code> aplique fundo contrastante escuro com tipografia branca (ex.: <code>hover:bg-emerald-600 hover:text-white</code>) ou mantenha fundo suave com tipografia escura (ex.: <code>hover:bg-gray-100 hover:text-gray-900</code>), eliminando definitivamente o texto branco sobre fundo branco.
        </div>

        <div class="signatures-container">
            <div class="signature-line">
                <strong>Gustavo de Almeida Sousa</strong><br>
                Responsável Técnico / Avaliador (UNIFAN)
            </div>
            <div class="signature-line">
                <strong>Profª. Dianne Dias Silva</strong><br>
                Orientadora Acadêmica — PDS
            </div>
        </div>
    </div>

</body>
</html>
"""
    weasyprint.HTML(string=html_content).write_pdf(PDF_PATH)
    print(f"PDF gerado com WeasyPrint: {PDF_PATH}")

if __name__ == "__main__":
    print("Iniciando compilação dos relatórios da 5ª Bateria de Testes — Urbanize...")
    generate_markdown()
    generate_docx()
    generate_pdf()
    print("Compilação concluída com sucesso!")
