# -*- coding: utf-8 -*-
"""
Script de Geração dos Relatórios da 5ª Bateria de Testes do Ivalid (v5.0)
Avaliação de Testes Executada por: Gustavo de Almeida Sousa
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
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Ivalid_V5.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Ivalid_V5.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes Ivalid V5.pdf")

# Imagens de evidências da avaliação
IMG_DEF01 = os.path.join(EVIDENCIAS_DIR, "DEF01_bloqueio_login_mensagem_em_ingles.png")
IMG_DEF02 = os.path.join(EVIDENCIAS_DIR, "DEF02_cadastro_com_mesmo_email_sem_bloqueio.png")
IMG_DEF03 = os.path.join(EVIDENCIAS_DIR, "DEF03_bypass_login_sucesso_apos_bloqueio.png")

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
**Versão Avaliada:** 5.0 (Quinta Bateria de Testes / Homologação Mobile e Auditoria de Segurança)  
**Ambiente de Teste:** Aplicativo Móvel Android (Flutter/Dart) — Supabase Auth / PostgreSQL / Render  
**Data da Execução:** 16 de novembro de 2026  
**Autores do Sistema Avaliado:** Lucas Freitas Fé Silva, David Oliveira, Ricardo Gabriel e Maria Eduarda Viana  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos de Software (ERS-IVALID v1.6) e Instrução da 5ª Bateria (Instrução.md)  

---

## 1. Caracterização do Sistema e Metodologia

O **Ivalid** é uma plataforma móvel e web desenvolvida para combater o desperdício de alimentos, intermediando a comercialização de produtos próximos ao vencimento com descontos atrativos entre estabelecimentos comerciais e consumidores finais, além de canais para doação e entrega.

### Objetivos da 5ª Bateria de Testes:
1. **Auditoria de Internacionalização e Tratamento de Exceções (`RNF-004`, `Seção 6.2`):** Verificar se as mensagens de erro e bloqueio de segurança emitidas pelo backend de autenticação estão devidamente localizadas em Língua Portuguesa (pt-BR).
2. **Validação de Unicidade Cadastral (`RF-001`, `RN-003`, `RNF-001`):** Avaliar a consistência do formulário de criação de conta frente à inserção de endereços de e-mail já registrados no banco de dados.
3. **Avaliação da Resiliência do Mecanismo de Bloqueio por Força Bruta (`RNF-001`, `RF-002`):** Investigar se um dispositivo ou usuário com credenciais retidas temporariamente por atividade incomum consegue burlar as restrições de acesso através de rotas alternativas de cadastro com login automático.
4. **Verificação da Experiência do Usuário no Catálogo de Ofertas:** Aferir a renderização dos itens em desconto e a integridade visual da interface em modo escuro.

---

## 2. Bloco 3: Especificação e Execução dos Testes

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RNF-004<br>Seção 6.2<br>Heurística #2 | Na tela de login, submeter repetidas senhas incorretas com e-mail cadastrado (`yutobravo@gmail.com`) até ativar o bloqueio de segurança. | Exibir mensagem em português: *"Bloqueamos temporariamente as tentativas de login deste dispositivo por segurança. Tente novamente mais tarde."*. | O sistema exibiu texto cru em inglês do backend: *"We have blocked all requests from this device due to unusual activity. Try again later."*. | **Reprovado** | **IV5-DEF01** |
| **CT-02** | RF-001<br>RN-003<br>RNF-001 | Acessar tela de cadastro (`/register`) e tentar criar nova conta informando exatamente o mesmo e-mail bloqueado (`yutobravo@gmail.com`). | O sistema deve barrar a submissão e emitir aviso de conflito: *"Este e-mail já está cadastrado. Por favor, faça login ou recupere sua senha."*. | O sistema não validou a duplicidade, não exibiu *"E-mail já cadastrado"* e aceitou submeter o formulário de cadastro. | **Reprovado** | **IV5-DEF02** |
| **CT-03** | RNF-001<br>RF-002<br>Segurança | Submeter cadastro com e-mail bloqueado e verificar se a sessão do usuário consegue acessar o app durante o período de cooldown. | O bloqueio por força bruta/atividade suspeita deve ser mantido, impedindo criação de conta ou autologin até a expiração do prazo. | O sistema concluiu o cadastro e realizou login automático imediato (*"Olá, Teste"*), contornando 100% o bloqueio de segurança. | **Reprovado** | **IV5-DEF03** |
| **CT-04** | RF-006<br>RF-010 | Navegar pela tela Inicial (Home) e inspecionar a listagem de ofertas próximas da validade. | Exibir produtos com preço original, preço promocional, dias restantes para vencimento e distância do comércio. | Produtos renderizados com êxito (*"Requeijão Cremoso 200g - R$ 8,90 - Vence em 23d"* a 7,2 km). | **Aprovado** | — |
| **CT-05** | RF-012<br>RN-008 | Adicionar itens ao carrinho respeitando o limite físico de estoque da loja parceira. | Bloquear adições excedentes ao estoque disponível, somando unidades de compra e doação. | Sistema bloqueia adições com aviso de limite atingido com precisão. | **Aprovado** | — |
| **CT-06** | RNF-004<br>Seção 6.2 | Inspecionar tipografia, ícones de navegação inferior e contraste cromático no tema escuro (*Dark Mode*). | Interface escura coesa com elementos legíveis e navegação inferior ergonômica. | Excelente contraste visual, ícones intuitivos e transições fluidas entre abas. | **Aprovado** | — |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (IV5-DEF01)
* **Título:** Notificação de bloqueio temporário por tentativas excessivas no login exibida em idioma inglês (*"We have blocked all requests from this device..."*), quebrando a localização pt-BR.
* **Caso de Teste Relacionado:** CT-01
* **Requisitos Violados:** RNF-004 (Usabilidade e Acessibilidade), Heurística de Nielsen #2 (Correspondência entre o sistema e o mundo real) e Seção 6.2 da ERS (Interface padronizada em Português).
* **Ambiente de Ocorrência:** Aplicativo Móvel Android — Tela de Login (`Bem-vindo de volta`).
* **Passos para Reprodução:**
  1. Abrir o aplicativo móvel Ivalid.
  2. Na tela de login, informar o e-mail cadastrado `yutobravo@gmail.com`.
  3. Preencher propositalmente uma senha incorreta no campo Senha.
  4. Pressionar o botão vermelho **Entrar** sucessivas vezes até disparar o mecanismo de proteção contra força bruta do backend.
  5. Observar o alerta vermelho exibido entre os campos de credenciais e o botão Entrar.
* **Resultado Esperado:** O aplicativo deve tratar e localizar a mensagem de retenção de segurança em língua portuguesa: *"Bloqueamos temporariamente as tentativas de login deste dispositivo por atividade incomum. Tente novamente mais tarde."*, mantendo a consistência do sistema.
* **Resultado Obtido:** O aplicativo exibe uma caixa vermelha com mensagem crua em inglês retornada pelo provedor de autenticação: *"We have blocked all requests from this device due to unusual activity. Try again later."*, destoando completamente de todo o restante da interface.
* **Impacto no Sistema:** Prejudica a usabilidade e gera estranheza no usuário brasileiro, que pode não compreender o motivo do bloqueio nem o tempo de espera necessário.
* **Evidência do Defeito:**
  * `evidencias/DEF01_bloqueio_login_mensagem_em_ingles.png`
* **Severidade:** **Média** (Quebra de consistência linguística e internacionalização em mensagem de segurança).
* **Prioridade:** **Média** (Tratamento simples de exceção no frontend com tradução do código de erro).
* **Status:** **Aberto**

---

### 🔴 Defeito 02 (IV5-DEF02)
* **Título:** Formulário de cadastro de conta aceita endereço de e-mail já existente na base de dados (`yutobravo@gmail.com`) sem emitir alerta impeditivo de e-mail duplicado.
* **Caso de Teste Relacionado:** CT-02
* **Requisitos Violados:** RF-001 (Cadastro de Usuário Consumidor), RN-003 (Unicidade de Identificação de Usuário por E-mail) e RNF-001 (Integridade do Banco de Dados).
* **Ambiente de Ocorrência:** Aplicativo Móvel Android — Tela de Registro (`Crie sua conta`).
* **Passos para Reprodução:**
  1. Na tela de login bloqueada, tocar no link inferior **Cadastre-se**.
  2. Na tela "Crie sua conta", preencher o campo Nome completo com `Teste`.
  3. No campo E-mail, inserir o endereço já cadastrado no sistema: `yutobravo@gmail.com`.
  4. Preencher os campos Senha e Confirmar senha com `Teste10*`.
  5. Marcar o aceite dos Termos de Uso e Política de Privacidade.
  6. Tocar no botão vermelho **Criar conta**.
* **Resultado Esperado:** O sistema deve verificar a existência prévia do e-mail no Supabase/banco de dados e barrar imediatamente a criação, exibindo notificação explicativa em vermelho: *"Este e-mail já está em uso. Por favor, entre com sua senha ou recupere seu acesso."*.
* **Resultado Obtido:** O sistema não executou a validação de duplicidade, não informou que o e-mail já pertencia a uma conta existente e processou o envio do formulário sem restrições.
* **Impacto no Sistema:** Permite a sobrescrita indevida de contas, corrupção da integridade de identidade dos usuários e criação de contas fantasmas duplicadas.
* **Evidência do Defeito:**
  * `evidencias/DEF02_cadastro_com_mesmo_email_sem_bloqueio.png`
* **Severidade:** **Alta** (Violação da regra de unicidade cadastral e integridade do banco).
* **Prioridade:** **Alta** (Urgente para evitar anomalias de autenticação e contas sobrepostas).
* **Status:** **Aberto**

---

### 🔴 Defeito 03 (IV5-DEF03)
* **Título:** Bypass crítico do bloqueio de segurança contra força bruta através do fluxo de cadastro com login automático imediato.
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RNF-001 (Segurança da Informação e Controle de Acesso) e RF-002 (Autenticação de Sessão).
* **Ambiente de Ocorrência:** Fluxo integrado Cadastro $\rightarrow$ Tela Inicial (`/home`).
* **Passos para Reprodução:**
  1. Com o dispositivo e a conta bloqueados na tela de login por tentativas sucessivas de senha incorreta (*"We have blocked all requests from this device..."*).
  2. Tocar em "Cadastre-se" e submeter o formulário de registro com o mesmo e-mail bloqueado (`yutobravo@gmail.com`).
  3. Observar a resposta imediata da aplicação após o clique no botão Criar conta.
* **Resultado Esperado:** O bloqueio temporário imposto pelo mecanismo de segurança deve ser consistente em todo o ecossistema de autenticação. Mesmo que um atacante tente cadastrar a conta bloqueada, o sistema deve manter o dispositivo restrito até a expiração do período de cooldown, impedindo o login automático.
* **Resultado Obtido:** Ao submeter o formulário de cadastro, o aplicativo ignorou completamente a retenção de segurança ativa, gerou token de sessão e redirecionou o usuário de imediato para a tela Home com o cabeçalho *"Olá, Teste"*, concedendo acesso irrestrito ao catálogo, carrinho e pedidos sem qualquer bloqueio.
* **Impacto no Sistema:** Falha grave de segurança (*Security Bypass*). Qualquer usuário ou agente malicioso cujo acesso seja bloqueado por força bruta pode burlar a restrição instantaneamente através da tela de cadastro, tornando ineficaz o controle de retenção de ataques.
* **Evidência do Defeito:**
  * `evidencias/DEF03_bypass_login_sucesso_apos_bloqueio.png`
* **Severidade:** **Alta** (Vulnerabilidade de contorno de política de segurança de autenticação).
* **Prioridade:** **Alta** (Correção urgente na cadeia de interceptação e autenticação).
* **Status:** **Aberto**

---

## 4. Quadro Resumo da 5ª Bateria

* **Total de Casos de Teste Executados:** 6 cenários formais mapeados
* **Casos Aprovados:** 3 (50,0% de conformidade)
* **Casos Reprovados:** 3 (50,0% de taxa de falhas)
* **Casos Bloqueados:** 0 (0,0%)
* **Total de Defeitos Registrados (Bloco 4):** 3 defeitos formais (IV5-DEF01, IV5-DEF02 e IV5-DEF03)
* **Parecer Técnico do Avaliador:** A plataforma móvel Ivalid demonstrou boa fluidez no catálogo e navegação, contudo revelou brechas severas na integridade do fluxo de autenticação e cadastro, exigindo a tradução de mensagens de erro para pt-BR, validação rigorosa de e-mails duplicados e blindagem contra bypass de bloqueio por força bruta.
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
    run_title.font.color.rgb = RGBColor(0xDC, 0x26, 0x26) # Vermelho Ivalid

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = p_sub.add_run("Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)\nSistema Ivalid: Combate ao Desperdício de Alimentos — Versão 5.0")
    run_sub.font.size = Pt(12)
    run_sub.font.bold = True
    run_sub.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    # Tabela de Metadados
    meta_table = doc.add_table(rows=6, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Sistema Avaliado:", "Ivalid: Aplicativo para Combate ao Desperdício de Alimentos"),
        ("Versão do Sistema:", "5.0 (Ambiente Mobile Android — Flutter / Supabase / PostgreSQL)"),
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
        set_cell_background(c0, "FEE2E2") # Vermelho suave
        set_cell_background(c1, "FEF2F2")
        set_cell_margins(c0, 50, 50, 100, 100)
        set_cell_margins(c1, 50, 50, 100, 100)

    doc.add_paragraph()

    # 1. INTRODUÇÃO
    h1 = doc.add_paragraph()
    r = h1.add_run("1. INTRODUÇÃO E ESCOPO DA 5ª BATERIA")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0xDC, 0x26, 0x26)

    doc.add_paragraph(
        "Este relatório documenta a execução formal da 5ª Bateria de Testes do sistema móvel Ivalid, realizada pelo avaliador Gustavo de Almeida Sousa. O escopo concentrou-se na auditoria do ecossistema de autenticação e segurança de contas, avaliando o comportamento do aplicativo frente ao bloqueio por força bruta (rate limiting), a localização linguística de mensagens de erro e a proteção de unicidade cadastral de e-mails."
    )

    # 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO
    h2 = doc.add_paragraph()
    r = h2.add_run("2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DOS TESTES")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0xDC, 0x26, 0x26)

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
        set_cell_background(cell, "DC2626")
        set_cell_margins(cell, 60, 60, 80, 80)

    ct_data = [
        ("CT-01\n(RNF-004)", "Notificação de bloqueio por tentativas de login incorretas.", "Mensagem clara em língua portuguesa informando o bloqueio temporário.", "Exibiu mensagem em inglês cru do backend ('We have blocked all requests...').", "Reprovado"),
        ("CT-02\n(RF-001, RN-003)", "Criar conta com o mesmo e-mail já cadastrado (yutobravo@gmail.com).", "Rejeitar criação e emitir aviso de 'E-mail já cadastrado'.", "Não validou duplicidade e permitiu submeter cadastro com mesmo e-mail.", "Reprovado"),
        ("CT-03\n(RNF-001, RF-002)", "Bypass de bloqueio de segurança através do fluxo de cadastro.", "Bloqueio deve persistir impedindo criação ou autologin imediato.", "Completou cadastro e logou automaticamente no app ('Olá, Teste').", "Reprovado"),
        ("CT-04\n(RF-006, RF-010)", "Navegação e visualização de produtos com desconto na Home.", "Exibir itens em oferta com dias restantes de validade e distância.", "Itens renderizados com sucesso (Requeijão R$ 8,90 a 7,2 km).", "Aprovado"),
        ("CT-05\n(RF-012, RN-008)", "Validação de limites de estoque de produtos no carrinho.", "Consolidar compra e doação respeitando o estoque máximo.", "Barra adições acima da capacidade com aviso claro de estoque.", "Aprovado"),
        ("CT-06\n(RNF-004, Seção 6.2)", "Contraste cromático e navegação da barra inferior no tema escuro.", "Legibilidade e ergonomia visual adequadas no Dark Mode.", "Interface escura uniforme com bom contraste e boa usabilidade.", "Aprovado")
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
                set_cell_background(cell, "FEF2F2" if i % 2 == 0 else "FFFFFF")
            set_cell_margins(cell, 45, 45, 70, 70)

    doc.add_paragraph()

    # 3. BLOCO 4: REGISTRO DE DEFEITOS
    h3 = doc.add_paragraph()
    r = h3.add_run("3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS DETECTADOS")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0xDC, 0x26, 0x26)

    # Defeito 01
    p_def1 = doc.add_paragraph()
    r = p_def1.add_run("🔴 Registro de Defeito: IV5-DEF01")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    def1_details = [
        ("Título:", "Notificação de bloqueio temporário por tentativas excessivas no login exibida em idioma inglês ('We have blocked all requests from this device...')."),
        ("Passos para Reprodução:", "1. Acessar a tela de login do app Ivalid.\n2. Inserir o e-mail yutobravo@gmail.com.\n3. Digitar senha incorreta sucessivas vezes até ativar o bloqueio de força bruta.\n4. Observar a mensagem de erro em vermelho."),
        ("Resultado Esperado:", "Notificação traduzida para o português: 'Bloqueamos temporariamente as tentativas de login deste dispositivo por segurança. Tente novamente mais tarde.'."),
        ("Resultado Obtido:", "Exibiu texto cru em inglês do backend: 'We have blocked all requests from this device due to unusual activity. Try again later.'."),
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
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        doc.add_picture(IMG_DEF01, width=Inches(3.2))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figura 1: Evidência IV5-DEF01 — Mensagem de bloqueio por tentativas excessivas exibida em inglês.")
        r_cap.font.size = Pt(8.5)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    doc.add_paragraph()

    # Defeito 02
    p_def2 = doc.add_paragraph()
    r = p_def2.add_run("🔴 Registro de Defeito: IV5-DEF02")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    def2_details = [
        ("Título:", "Formulário de cadastro de conta aceita endereço de e-mail já existente na base de dados (yutobravo@gmail.com) sem emitir alerta impeditivo de e-mail duplicado."),
        ("Passos para Reprodução:", "1. Na tela de login, tocar em 'Cadastre-se'.\n2. Informar nome 'Teste' e o e-mail já cadastrado 'yutobravo@gmail.com'.\n3. Preencher senhas com 'Teste10*'.\n4. Clicar em 'Criar conta'."),
        ("Resultado Esperado:", "O sistema deve rejeitar o cadastro com aviso claro: 'Este e-mail já está cadastrado. Por favor, faça login ou recupere sua senha.'."),
        ("Resultado Obtido:", "O sistema não validou a unicidade do e-mail, não emitiu aviso de duplicidade e aceitou a submissão do formulário."),
        ("Severidade:", "Alta"),
        ("Prioridade:", "Alta"),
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
        doc.add_picture(IMG_DEF02, width=Inches(3.2))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figura 2: Evidência IV5-DEF02 — Cadastro submetido com e-mail já existente sem mensagem de duplicidade.")
        r_cap.font.size = Pt(8.5)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    doc.add_paragraph()

    # Defeito 03
    p_def3 = doc.add_paragraph()
    r = p_def3.add_run("🔴 Registro de Defeito: IV5-DEF03")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    def3_details = [
        ("Título:", "Bypass crítico do bloqueio de segurança contra força bruta através do fluxo de cadastro com login automático imediato."),
        ("Passos para Reprodução:", "1. Estar com o dispositivo bloqueado no login ('We have blocked all requests...').\n2. Acessar a tela de cadastro e submeter o mesmo e-mail bloqueado.\n3. Observar o redirecionamento imediato para a tela inicial."),
        ("Resultado Esperado:", "O bloqueio temporário deve persistir, impedindo autologin ou criação até a expiração do período de segurança."),
        ("Resultado Obtido:", "O sistema contornou o bloqueio, gerou sessão e efetuou login imediato na tela Home ('Olá, Teste'), permitindo uso irrestrito."),
        ("Severidade:", "Alta (Vulnerabilidade de Bypass)"),
        ("Prioridade:", "Alta"),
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
        r_cap = p_cap.add_run("Figura 3: Evidência IV5-DEF03 — Bloqueio burlado com login automático realizado na Home ('Olá, Teste').")
        r_cap.font.size = Pt(8.5)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    doc.add_paragraph()

    # 4. QUADRO RESUMO
    h4 = doc.add_paragraph()
    r = h4.add_run("4. QUADRO RESUMO E CONCLUSÃO DA 5ª BATERIA")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0xDC, 0x26, 0x26)

    table_res = doc.add_table(rows=5, cols=2)
    table_res.alignment = WD_TABLE_ALIGNMENT.CENTER
    res_data = [
        ("Total de Casos de Teste Executados:", "6 cenários formais mapeados"),
        ("Casos Aprovados:", "3 casos (50,0% de conformidade com a ERS)"),
        ("Casos Reprovados:", "3 casos (50,0% de taxa de falhas)"),
        ("Total de Defeitos Registrados no Bloco 4:", "3 defeitos formais (IV5-DEF01, IV5-DEF02 e IV5-DEF03)"),
        ("Gravidade Técnica:", "2 defeitos de alta severidade (Duplicidade e Bypass) e 1 defeito de usabilidade/i18n.")
    ]
    for i, (k, v) in enumerate(res_data):
        row = table_res.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(3.2)
        c1.width = Inches(3.6)
        c0.paragraphs[0].add_run(k).bold = True
        c1.paragraphs[0].add_run(v)
        set_cell_background(c0, "FEE2E2")
        set_cell_background(c1, "FEF2F2")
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
            border-bottom: 2.5px solid #DC2626;
            padding-bottom: 6px;
            margin-bottom: 10px;
        }}

        .header-title {{
            font-size: 16pt;
            font-weight: bold;
            color: #991B1B;
            margin: 0 0 2px 0;
            letter-spacing: 0.5px;
        }}

        .header-subtitle {{
            font-size: 9.5pt;
            font-weight: bold;
            color: #DC2626;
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
            background-color: #FEE2E2;
            font-weight: bold;
            color: #991B1B;
            width: 28%;
        }}

        .meta-value {{
            background-color: #FEF2F2;
            color: #1F2937;
        }}

        h2 {{
            font-size: 10.5pt;
            font-weight: bold;
            color: #991B1B;
            border-left: 4px solid #DC2626;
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
            background-color: #991B1B;
            color: #FFFFFF;
            padding: 4px 5px;
            font-weight: bold;
            text-align: left;
            border: 1px solid #991B1B;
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
            background-color: #FEE2E2;
            font-weight: bold;
            color: #991B1B;
            width: 45%;
        }}

        .summary-val {{
            background-color: #FEF2F2;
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
            <td class="meta-value">Ivalid: Plataforma Mobile de Combate ao Desperdício de Alimentos</td>
        </tr>
        <tr>
            <td class="meta-label">Versão do Sistema:</td>
            <td class="meta-value">5.0 (Ambiente Mobile Android — Flutter / Supabase / PostgreSQL)</td>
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
        O presente relatório documenta a execução técnica da <strong>5ª Bateria de Testes do sistema móvel Ivalid</strong>, conduzida pelo avaliador Gustavo de Almeida Sousa em conformidade com o documento <em>Instrução.md</em>.
    </p>
    <p>
        As atividades de teste focaram na robustez do fluxo de autenticação e proteção contra força bruta, na localização e consistência linguística das mensagens de erro e na garantia de integridade das regras de negócio que impedem a duplicação de cadastros e o contorno indevido de barreiras de segurança.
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
                <td><strong>CT-01</strong><br><small>RNF-004<br>Seção 6.2</small></td>
                <td>1. Tela de login.<br>2. Submeter repetidas senhas incorretas até ativar bloqueio.</td>
                <td>Mensagem em português claro informando retenção temporária por segurança.</td>
                <td>Exibiu mensagem em inglês cru do backend: "We have blocked all requests from this device...".</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-02</strong><br><small>RF-001<br>RN-003</small></td>
                <td>1. Tela de cadastro.<br>2. Informar mesmo e-mail bloqueado (<code>yutobravo@gmail.com</code>).</td>
                <td>Bloquear a criação emitindo alerta de "E-mail já cadastrado".</td>
                <td>Não validou a existência do e-mail, não emitiu aviso e aceitou submeter o formulário.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-03</strong><br><small>RNF-001<br>RF-002</small></td>
                <td>1. Submeter cadastro com o e-mail bloqueado no login.<br>2. Verificar se acessa o app.</td>
                <td>O bloqueio temporário deve persistir, impedindo autologin ou criação durante o cooldown.</td>
                <td>Completou cadastro e logou automaticamente na Home ("Olá, Teste"), burlando o bloqueio.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-04</strong><br><small>RF-006<br>RF-010</small></td>
                <td>1. Navegar pela Home.<br>2. Inspecionar listagem de produtos com desconto.</td>
                <td>Exibir itens em oferta com preço original, preço com desconto e validade.</td>
                <td>Produtos renderizados com sucesso (Requeijão R$ 8,90 com 23d de validade a 7,2 km).</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-05</strong><br><small>RF-012<br>RN-008</small></td>
                <td>1. Adicionar itens ao carrinho respeitando o limite físico de estoque.</td>
                <td>Bloquear adições acima do estoque disponível, somando compra e doação.</td>
                <td>Bloqueou adições excedentes com aviso de limite atingido de forma precisa.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-06</strong><br><small>RNF-004<br>Seção 6.2</small></td>
                <td>1. Inspecionar contraste e layout no modo escuro (Dark Theme).</td>
                <td>Legibilidade cromática adequada e boa ergonomia da navegação inferior.</td>
                <td>Interface escura coesa, ícones bem posicionados e boa usabilidade.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
        </tbody>
    </table>

    <div class="page-break"></div>

    <h2>3. Bloco 4: Registro e Classificação de Defeitos</h2>

    <!-- DEFEITO 01 -->
    <div class="defect-box">
        <div class="defect-title">🔴 Defeito 01 (IV5-DEF01) — Notificação de bloqueio por tentativas de login exibida em idioma inglês</div>
        <div class="defect-field"><strong>Passos para Reprodução:</strong>
            <ol style="margin: 3px 0 5px 18px; padding: 0;">
                <li>Abrir o aplicativo Ivalid na tela de autenticação (Login).</li>
                <li>Digitar o e-mail de usuário <code>yutobravo@gmail.com</code>.</li>
                <li>Preencher senha incorreta repetidas vezes consecutivas até disparar o bloqueio por força bruta.</li>
                <li>Observar o alerta vermelho exibido acima do botão Entrar.</li>
            </ol>
        </div>
        <div class="defect-field"><strong>Resultado Esperado:</strong> Mensagem de segurança em português claro: <em>"Bloqueamos temporariamente as tentativas de login deste dispositivo por segurança. Tente novamente mais tarde."</em>.</div>
        <div class="defect-field"><strong>Resultado Obtido:</strong> O sistema exibiu a mensagem crua em inglês do backend: <em>"We have blocked all requests from this device due to unusual activity. Try again later."</em>, quebrando a localização pt-BR.</div>
        <div class="defect-field"><strong>Severidade:</strong> Média &nbsp;|&nbsp; <strong>Prioridade:</strong> Média &nbsp;|&nbsp; <strong>Status:</strong> Aberto</div>
        
        <div class="evidence-img-container">
            <img class="evidence-img" src="{img_def01_b64}" alt="Evidência IV5-DEF01" />
            <div class="evidence-caption">Figura 1: Evidência IV5-DEF01 — Alerta de bloqueio de tentativas de login exibido em inglês no aplicativo brasileiro.</div>
        </div>
    </div>

    <div class="page-break"></div>

    <!-- DEFEITO 02 -->
    <div class="defect-box">
        <div class="defect-title">🔴 Defeito 02 (IV5-DEF02) — Cadastro aceita e-mail já existente na base sem alerta de duplicidade</div>
        <div class="defect-field"><strong>Passos para Reprodução:</strong>
            <ol style="margin: 3px 0 5px 18px; padding: 0;">
                <li>Na tela de login, clicar em <strong>Cadastre-se</strong> para abrir a tela "Crie sua conta".</li>
                <li>Preencher o campo Nome com <code>Teste</code>.</li>
                <li>Inserir no campo E-mail o mesmo endereço já existente na base: <code>yutobravo@gmail.com</code>.</li>
                <li>Preencher Senha e Confirmação com <code>Teste10*</code> e aceitar os termos.</li>
                <li>Tocar no botão vermelho <strong>Criar conta</strong>.</li>
            </ol>
        </div>
        <div class="defect-field"><strong>Resultado Esperado:</strong> O sistema deve verificar a existência do e-mail no banco e barrar o registro com mensagem de erro impeditiva: <em>"Este e-mail já está cadastrado. Por favor, faça login ou recupere sua senha."</em>.</div>
        <div class="defect-field"><strong>Resultado Obtido:</strong> O sistema não executou a validação de unicidade, não exibiu a mensagem de e-mail já cadastrado e aceitou submeter o cadastro.</div>
        <div class="defect-field"><strong>Severidade:</strong> Alta &nbsp;|&nbsp; <strong>Prioridade:</strong> Alta &nbsp;|&nbsp; <strong>Status:</strong> Aberto</div>

        <div class="evidence-img-container">
            <img class="evidence-img" src="{img_def02_b64}" alt="Evidência IV5-DEF02" />
            <div class="evidence-caption">Figura 2: Evidência IV5-DEF02 — Formulário de criação de conta submetido com e-mail já cadastrado sem barreira.</div>
        </div>
    </div>

    <div class="page-break"></div>

    <!-- DEFEITO 03 -->
    <div class="defect-box">
        <div class="defect-title">🔴 Defeito 03 (IV5-DEF03) — Bypass crítico do bloqueio de segurança via cadastro com login automático imediato</div>
        <div class="defect-field"><strong>Passos para Reprodução:</strong>
            <ol style="margin: 3px 0 5px 18px; padding: 0;">
                <li>Estar com o login bloqueado por atividade incomum na tela inicial.</li>
                <li>Acessar a tela de cadastro e submeter o formulário com o mesmo e-mail bloqueado.</li>
                <li>Observar a resposta e o redirecionamento imediato do aplicativo.</li>
            </ol>
        </div>
        <div class="defect-field"><strong>Resultado Esperado:</strong> O bloqueio de segurança deve ser consistente: contas ou dispositivos retidos por força bruta não podem ter autorização de acesso concedida por rotas secundárias até a expiração do prazo de retenção.</div>
        <div class="defect-field"><strong>Resultado Obtido:</strong> O sistema permitiu a criação e efetuou login automático imediato, abrindo a tela Inicial com a saudação <em>"Olá, Teste 👋"</em> e acesso irrestrito ao catálogo, contornando 100% o bloqueio de segurança.</div>
        <div class="defect-field"><strong>Severidade:</strong> Alta (Vulnerabilidade de Bypass) &nbsp;|&nbsp; <strong>Prioridade:</strong> Alta &nbsp;|&nbsp; <strong>Status:</strong> Aberto</div>

        <div class="evidence-img-container">
            <img class="evidence-img" src="{img_def03_b64}" alt="Evidência IV5-DEF03" />
            <div class="evidence-caption">Figura 3: Evidência IV5-DEF03 — Bloqueio de login burlado com sucesso através de autologin no cadastro ("Olá, Teste").</div>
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
            <td class="summary-val"><strong>3 defeitos formais (IV5-DEF01, IV5-DEF02 e IV5-DEF03)</strong></td>
        </tr>
        <tr>
            <td class="summary-label">Recomendações Prioritárias:</td>
            <td class="summary-val">1. Tratar e traduzir exceções do provedor de auth para português;<br>2. Implementar checagem prévia de e-mail existente na rota de cadastro;<br>3. Bloquear autologin no cadastro quando o dispositivo estiver sob retenção de rate limit.</td>
        </tr>
    </table>

</body>
</html>
"""
    with open(PDF_PATH, "wb") as f:
        weasyprint.HTML(string=html_content).write_pdf(f)
    print(f"✅ Documento PDF gerado com sucesso em: {PDF_PATH}")

if __name__ == "__main__":
    print("🚀 Iniciando geração dos relatórios da 5ª Bateria do Ivalid (Avaliação Gustavo)...")
    generate_markdown()
    generate_docx()
    generate_pdf()
    print("🎉 Todos os relatórios do Ivalid foram gerados com êxito!")
