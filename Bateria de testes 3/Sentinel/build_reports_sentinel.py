# -*- coding: utf-8 -*-
import os
import sys
import base64
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from PIL import Image
import weasyprint

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EVIDENCIAS_DIR = os.path.join(BASE_DIR, "evidencias")
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Sentinel.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Sentinel.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes Sentinel V3.pdf")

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

def img_to_b64(filename):
    p = os.path.join(EVIDENCIAS_DIR, filename)
    if not os.path.exists(p):
        return ""
    with open(p, "rb") as f:
        data = base64.b64encode(f.read()).decode("utf-8")
    return f"data:image/png;base64,{data}"

def generate_markdown():
    content = """# Bateria de Testes de Software — PDS

**Projeto Avaliado:** Sentinel: ITAM + RMM (Gestão de Ativos de TI e Monitoramento Remoto)  
**Versão Avaliada:** 3.0 (Terceira Bateria / Homologação Web e Registro de Defeitos)  
**Ambiente:** Web Local / Produção (SentinelWeb — React 19 / Vite / Node.js)  
**Data de Execução:** 06 de novembro de 2026  
**Autores do Sistema Avaliado:** Paulo Eduardo Almeida da Silva e João Pedro Azevedo  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Orientadora Acadêmica:** Professora Dianne Dias Silva  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Credenciais de Acesso Utilizadas:** E-mail: `admin@sentinel.com` | Senha: `admin`  
**Documentos de Referência:** Especificação de Requisitos de Software (ERS Sentinel v1.1 - 02/11/2026) e Instrução Normativa PDS Bloco 3 e Bloco 4  

---

## 1. APRESENTAÇÃO E OBJETIVOS

Este documento formaliza a execução e os resultados obtidos na **3ª Bateria de Testes de Software do sistema Sentinel: ITAM + RMM (Versão 3.0)**, em estrito cumprimento às instruções normativas do **Bloco 3 (Especificação e Execução)** e **Bloco 4 (Registro de Defeitos)** da disciplina de Prática em Desenvolvimento de Software (PDS / UNIFAN).

O **Sentinel** é uma plataforma corporativa integrada concebida para unir a gestão de ativos de tecnologia da informação (*ITAM*) ao monitoramento e gerenciamento remoto de máquinas (*RMM*), provendo controle patrimonial de computadores, estoque de componentes e periféricos, governança de licenças de software e telemetria de máquinas Linux via WebSocket.

O escopo desta 3ª bateria compreendeu:
1. **Auditoria de Retestes da Bateria Anterior:** Verificação do saneamento do defeito DEF-01 da 2ª Bateria (bloqueio de saída de estoque com data retroativa).
2. **Homologação da Gestão de Contas e Acessos:** Validação cadastral do formulário de usuários e sanitização de e-mails corporativos (`RF-004`).
3. **Robustez e Responsividade em Fichas de Ativos:** Testes de limites de caracteres e comportamento de layout frente a textos longos nos campos de *"Notas"* de computadores (`RF-010`) e *"Observações"* de entrega de equipamentos (`RF-012`).
4. **Governança de Custódia e Histórico de Posse:** Avaliação da integridade da aba *Posse* na ficha de computadores e consistência das regras da nova ERS v1.1.

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DOS CASOS DE TESTE

A matriz a seguir consolida os **12 casos de teste** planejados e executados nesta 3ª Bateria:

| ID | Cenário de Teste | Requisito | Procedimento de Teste | Resultado Esperado | Resultado Obtido | Status |
| :---: | :--- | :---: | :--- | :--- | :--- | :---: |
| **CT-01** | Bloqueio de Entrega de Estoque com Data Retroativa (Reteste DEF-01) | RF-023 / RN-006 | Realizar entrega de item de estoque informando data anterior ao sysdate. | Bloquear entrega retroativa ou exigir perfil de auditoria com validação temporal. | Sistema bloqueia com sucesso e restringe lançamentos com data anterior à atual. | **APROVADO** |
| **CT-02** | Consistência Cronológica de Licenças de Software | RF-028 / RNF-013 | Cadastrar licença com data de compra posterior à data de vencimento. | Impedir cadastro inconsistente alertando sobre a cronologia de vigência. | Sistema valida intervalo e bloqueia persistência de datas conflitantes. | **APROVADO** |
| **CT-03** | Controle de Saldo de Estoque e Almoxarifado | RF-025 | Tentar entregar quantidade de periféricos/consumíveis superior ao saldo disponível. | Bloquear operação alertando saldo insuficiente em estoque. | Sistema impede entrega excedente preservando o saldo físico do almoxarifado. | **APROVADO** |
| **CT-04** | Validação de E-mail no Cadastro de Usuários | RF-004 / RNF-006 | Cadastrar novo usuário informando e-mail com domínio tipográfico inexistente ("teste@gmailll.com"). | Rejeitar domínios tipográficos e validar formato estrito de e-mail corporativo. | Sistema aceita e cadastra a conta com e-mail inválido sem bloqueio ou confirmação. | **REPROVADO** |
| **CT-05** | Limite de Caracteres no Campo "Notas" do Computador | RF-010 / RF-015 | Inserir sequência contínua de caracteres extensos no campo "Notas" do cadastro de ativo. | Impor maxLength no formulário e aplicar quebra de linha CSS (break-words) na visualização. | Texto extenso não quebra linha e ultrapassa a margem da tela (horizontal overflow) na aba Detalhes. | **REPROVADO** |
| **CT-06** | Limite e Quebra de Linha em Observação de Entrega | RF-012 / RF-015 | Entregar computador AVT-0001 a colaborador inserindo cadeia longa de caracteres nas observações. | Conter o texto dentro dos limites do card de histórico de posse. | Texto quebra o limite do card e vaza para fora da tela na aba Posse. | **REPROVADO** |
| **CT-07** | Autenticação e Controle de Acesso por Cargo (Admin) | RF-001 / RF-006 | Efetuar login com credenciais de Administrador (`admin@sentinel.com`). | Emitir cookie de sessão seguro e liberar acesso irrestrito às rotas administrativas. | Autenticação rápida com perfil de Administrador e permissões completas ativas. | **APROVADO** |
| **CT-08** | Listagem e Busca de Ativos por Etiqueta e Série | RF-011 | Filtrar e buscar computadores por patrimônio ("AVT-0001") e serial number. | Retornar o ativo correspondente de forma reativa e conduzir à ficha completa. | Busca imediata com carregamento instantâneo da ficha do computador. | **APROVADO** |
| **CT-09** | Gestão de Colaboradores e Vinculação de Posse | RF-008 / RF-012 | Cadastrar colaborador ("PESSOA1") e selecioná-lo no fluxo de entrega do ativo. | Vincular colaborador à custódia do equipamento atualizando status para "EM USO". | Ativo vinculado com sucesso exibindo status "EM USO" e colaborador responsável. | **APROVADO** |
| **CT-10** | Fluxo de Baixa e Lixeira de Ativos (ERS v1.1) | RF-016 / RN-003 | Testar acionamento da ação "Dar baixa" em computador disponível. | Exigir motivo e data da baixa, enviando o ativo para a vista de baixados. | Modal de baixa valida dependências e exige devolução prévia caso em uso. | **APROVADO** |
| **CT-11** | Auditoria Compulsória de Movimentações | RNF-009 / RF-014 | Inspecionar histórico do ativo após entrega e alteração cadastral. | Registrar timestamp, operação e autor da modificação no log de auditoria. | Registro gravado com identificador do operador e data/hora do evento. | **APROVADO** |
| **CT-12** | Encerramento de Sessão (Logout) Seguro | RF-002 | Acionar logout na interface do usuário autenticado. | Remover cookie de sessão JWT e redirecionar imediatamente para a tela de Login. | Sessão destruída e rotas privadas inacessíveis após saída. | **APROVADO** |

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Abaixo, formalizam-se os **3 defeitos detectados e comprovados visualmente** na versão 3.0:

```
================================================================================
REGISTRO DE DEFEITO: DEF-01
================================================================================
Título: Aceite de e-mail corporativo com domínio fictício / erro tipográfico (teste@gmailll.com) no cadastro de novos operadores
Caso de Teste Relacionado: CT-04
Requisitos Violados: RF-004 (Gestão de Usuários), RNF-006 (Segurança e Integridade) e RNF-004 (Prevenção de Erros de Usuário)
Severidade Técnica: Média
Prioridade de Correção: Alta
Status: Aberto
Módulo: SentinelWeb / Usuários / Cadastro de Contas

Passos para Reprodução:
1. Acessar o sistema autenticado com perfil Administrador (admin@sentinel.com).
2. No menu lateral, navegar até a seção "Gestão" e clicar em "Usuários".
3. Clicar no botão "+ NOVO USUÁRIO".
4. Preencher o nome do operador ("TESTE"), selecionar o cargo ("Técnico") e, no campo "E-MAIL", inserir um endereço com domínio tipográfico evidente e inexistente: "teste@gmailll.com" (com 3 letras 'l').
5. Confirmar a criação do usuário.
6. Consultar a listagem principal de Usuários.

Resultado Esperado:
O sistema deve validar o formato de e-mail contra expressões regulares estritas e aplicar sanitização de domínios públicos conhecidos (impedindo typosquatting como @gmailll.com), exigindo confirmação de e-mail ou restringindo cadastros a domínios corporativos homologados pela organização.

Resultado Obtido:
A aplicação persistiu a conta normalmente sem qualquer aviso ou bloqueio. O usuário "TESTE" foi criado no sistema com o e-mail "teste@gmailll.com", gerando uma conta zumbi inacessível que jamais receberá comunicados operacionais ou senhas temporárias de redefinição (RF-005), além de expor a infraestrutura corporativa a riscos de segurança e sequestro de credenciais.

Evidência do Defeito:
- Listagem de usuários exibindo conta cadastrada com "teste@gmailll.com": evidencias/DEF01_usuario_email_ficticio_gmailll.png

Ação Corretiva Exigida:
- No frontend: Implementar validação com regex RFC 5322 e biblioteca de detecção de erros comuns de digitação de domínios (ex.: mailcheck.js).
- No backend: Validar existência de formato rigoroso no schema Zod da API e implementar envio compulsório de e-mail de ativação antes da liberação do acesso.
================================================================================
```

```
================================================================================
REGISTRO DE DEFEITO: DEF-02
================================================================================
Título: Ausência de limite de caracteres no campo "Notas" do computador causando transbordamento de tela (overflow) na ficha do ativo
Caso de Teste Relacionado: CT-05
Requisitos Violados: RF-010 (Cadastro de Ativos), RF-015 (Ficha do Ativo) e RNF-004 (Usabilidade, Responsividade e Integridade Visual)
Severidade Técnica: Alta
Prioridade de Correção: Alta
Status: Aberto
Módulo: SentinelWeb / Ativos / Computadores (Aba Detalhes)

Passos para Reprodução:
1. No menu lateral, acessar "Computadores" e clicar em "+ NOVO COMPUTADOR" (ou editar um computador existente, ex.: AVT-0001).
2. No campo "Notas", inserir ou colar uma cadeia contínua e extensa de caracteres sem quebras de linha ("TESTEEEEEEEEEEEE...").
3. Salvar o ativo e abrir a sua ficha cadastral.
4. Permanecer na aba "DETALHES" e inspecionar a seção inferior de "NOTAS".

Resultado Esperado:
O campo de notas deve restringir o volume de entrada (ex.: maxLength="500") e a interface de visualização deve aplicar propriedades CSS de quebra automática de texto (break-words, break-all ou overflow-wrap: anywhere), garantindo que o texto permaneça contido na largura útil do grid.

Resultado Obtido:
O formulário aceitou a entrada sem limite e, na tela de detalhes, a string é renderizada em linha única horizontal contínua. O texto rompe os limites do container do ativo e ultrapassa a margem direita do monitor (overflow horizontal), gerando barra de rolagem indesejada e quebrando a integridade visual da interface de gestão.

Evidência do Defeito:
- Ficha do computador AVT-0001 com texto de notas ultrapassando a tela: evidencias/DEF02_computador_notas_sem_limite_overflow.png

Ação Corretiva Exigida:
- Adicionar o atributo maxLength="500" no campo de notas no modal de criação e edição.
- Aplicar classes Tailwind de contenção no elemento renderizado na ficha de detalhes: `break-words break-all max-w-full overflow-hidden`.
================================================================================
```

```
================================================================================
REGISTRO DE DEFEITO: DEF-03
================================================================================
Título: Observação de entrega de ativo sem limite de caracteres e sem quebra automática de linha, rompendo o card de Histórico de Posse na aba Posse
Caso de Teste Relacionado: CT-06
Requisitos Violados: RF-012 (Entrega de Ativo), RF-015 (Ficha do Ativo — Aba Posse) e RNF-004 (Usabilidade e Integridade Visual)
Severidade Técnica: Média
Prioridade de Correção: Alta
Status: Aberto
Módulo: SentinelWeb / Ativos / Computadores (Aba Posse / Histórico de Custódia)

Passos para Reprodução:
1. Na listagem de Computadores, abrir o ativo "AVT-0001" e clicar na ação "Entregar".
2. Selecionar o colaborador de destino ("PESSOA1").
3. No campo de observação da entrega, inserir uma sequência extensa de caracteres contínuos sem espaços ("yyyyyyyyyyyyyyyyyy...").
4. Confirmar a entrega.
5. Acessar a aba "POSSE" na ficha do ativo AVT-0001 e inspecionar a seção "HISTÓRICO DE POSSE".

Resultado Esperado:
O card azul de histórico de posse deve delimitar o conteúdo das observações de entrega de forma responsiva, aplicando quebra de linha automática e preservando a integridade do layout do card e do badge de status ("ABERTA").

Resultado Obtido:
O texto da observação de entrega não quebra linha e se estende indefinidamente para a direita, rompendo a borda delimitadora do card azul e vazando para fora dos limites da tela, degradando a legibilidade e a estética profissional da ferramenta de auditoria.

Evidência do Defeito:
- Card do Histórico de Posse rompido pela observação com caracteres contínuos: evidencias/DEF03_entrega_observacao_sem_limite_rompe_card_posse.png

Ação Corretiva Exigida:
- Definir limite maxLength="255" no input de observação da entrega de ativos.
- Adicionar no card de histórico de posse a classe CSS `break-words break-all whitespace-pre-wrap` para forçar o empacotamento de textos atípicos dentro da largura interna do card.
================================================================================
```

---

## 4. MÉTRICAS DE QUALIDADE E CONFORMIDADE (ISO/IEC 25010)

| Característica | Avaliação | Parecer Técnico Consolidado |
| :--- | :---: | :--- |
| **Adequação Funcional** | **Boa** | A solução implementou com fidelidade os novos conceitos da ERS v1.1 (separação de usuários e colaboradores, controle de posse e baixa de ativos). A aceitação de e-mails inválidos (DEF-01) deve ser corrigida. |
| **Segurança e Confiabilidade** | **Boa** | A autenticação por cookies seguros com JWT e as travas temporais de estoque (reteste DEF-01) operam com estabilidade. É necessário sanar a validação de domínios corporativos. |
| **Usabilidade e Responsividade** | **Regular** | A presença de dois transbordamentos horizontais por ausência de `break-words` nas abas Detalhes (DEF-02) e Posse (DEF-03) compromete a ergonomia visual do painel. |
| **Eficiência de Desempenho** | **Excelente** | Transições de abas velozes alimentadas por TanStack Query e Vite, com baixa latência nas consultas ao banco de dados SQLite/PostgreSQL. |

---

## 5. CONCLUSÃO E PARECER TÉCNICO

A **3ª Bateria de Testes de Software do sistema Sentinel (Versão 3.0)** comprovou que a evolução arquitetural introduzida na ERS v1.1 conferiu robustez e maturidade à gestão patrimonial de TI (ITAM). 

A homologação final para operação plena demanda a correção de 3 apontamentos:
1. **DEF-01:** Bloqueio de e-mails fictícios com validação de domínios corporativos no cadastro de usuários (`RF-004`).
2. **DEF-02:** Aplicação de restrição de tamanho (`maxLength`) e CSS `break-words` nas notas de computadores (`RF-010`).
3. **DEF-03:** Contenção de layout e quebra de palavras nas observações de entrega de ativos na aba Posse (`RF-012`).

A resolução dessas não-conformidades garantirá um padrão corporativo rigoroso de auditoria, usabilidade e segurança para o ecossistema Sentinel.
"""
    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Generated {MD_PATH}")

def create_docx():
    doc = docx.Document()
    
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)

    # Palette Sentinel: Cyber Emerald / Dark Slate
    COLOR_PRIMARY = RGBColor(15, 118, 110)   # Teal 700 #0F766E
    COLOR_SECONDARY = RGBColor(16, 185, 129) # Emerald 500 #10B981
    COLOR_DARK = RGBColor(30, 41, 59)        # Slate 800
    COLOR_MUTED = RGBColor(100, 116, 139)    # Slate 500

    # Header / Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_after = Pt(2)
    run_title = p_title.add_run("Bateria de Testes de Software — PDS")
    run_title.font.name = 'Calibri'
    run_title.font.size = Pt(20)
    run_title.font.bold = True
    run_title.font.color.rgb = COLOR_PRIMARY

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(12)
    run_sub = p_sub.add_run("3ª Bateria de Testes: Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)\nVersão 3.0 — Avaliação e Homologação do Sistema Sentinel (ITAM + RMM)")
    run_sub.font.name = 'Calibri'
    run_sub.font.size = Pt(11)
    run_sub.font.bold = True
    run_sub.font.color.rgb = COLOR_SECONDARY

    # Metadata Table
    meta_table = doc.add_table(rows=5, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False

    meta_data = [
        ("Projeto Avaliado:", "Sentinel: ITAM + RMM (Gestão de Ativos de TI e Monitoramento Remoto)"),
        ("Ambiente Avaliado:", "SentinelWeb Local / Produção — React 19 / Node.js (Conta: admin@sentinel.com)"),
        ("Autores do Sistema:", "Paulo Eduardo Almeida da Silva e João Pedro Azevedo"),
        ("Responsável Técnico / Avaliador:", "Gustavo de Almeida Sousa — PDS / UNIFAN"),
        ("Data de Execução & Versão:", "06 de novembro de 2026 — Versão 3.0 (Terceira Bateria)")
    ]

    for idx, (label, val) in enumerate(meta_data):
        row = meta_table.rows[idx]
        cell_lbl, cell_val = row.cells[0], row.cells[1]
        cell_lbl.width = Inches(2.2)
        cell_val.width = Inches(4.7)
        
        p0 = cell_lbl.paragraphs[0]
        p0.paragraph_format.space_after = Pt(2)
        r0 = p0.add_run(label)
        r0.font.bold = True
        r0.font.size = Pt(9.5)
        r0.font.color.rgb = COLOR_PRIMARY

        p1 = cell_val.paragraphs[0]
        p1.paragraph_format.space_after = Pt(2)
        r1 = p1.add_run(val)
        r1.font.size = Pt(9.5)
        r1.font.color.rgb = COLOR_DARK

        set_cell_background(cell_lbl, "F0FDF4")
        set_cell_background(cell_val, "FAFAFA")
        set_cell_margins(cell_lbl, 60, 60, 100, 100)
        set_cell_margins(cell_val, 60, 60, 100, 100)

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # 1. Apresentação e Objetivos
    h1 = doc.add_heading(level=1)
    r_h1 = h1.add_run("1. Apresentação e Objetivos")
    r_h1.font.color.rgb = COLOR_PRIMARY
    r_h1.font.bold = True

    p_intro = doc.add_paragraph()
    p_intro.paragraph_format.space_after = Pt(8)
    p_intro.paragraph_format.line_spacing = 1.15
    p_intro.add_run(
        "Este documento formaliza a execução e os resultados obtidos na 3ª Bateria de Testes de Software do sistema Sentinel (Versão 3.0), "
        "em conformidade com as diretrizes do Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos) da disciplina de PDS da UNIFAN. "
        "A avaliação abordou a homologação dos requisitos da ERS v1.1 (02/11/2026), a validação de saneamento de datas retroativas em estoque (DEF-01 Bateria 2), "
        "a governança de cadastros de usuários e a contenção de layout visual nas fichas de ativos de computadores."
    )

    # 2. Casos de Teste (Bloco 3)
    h2 = doc.add_heading(level=1)
    r_h2 = h2.add_run("2. Bloco 3: Especificação e Execução dos Casos de Teste")
    r_h2.font.color.rgb = COLOR_PRIMARY
    r_h2.font.bold = True

    test_cases = [
        ("CT-01", "Bloqueio de Estoque Retroativo (Reteste DEF-01)", "RF-023", "Impedir entrega com data anterior ao sysdate", "Bloqueio temporal executado com sucesso", "APROVADO"),
        ("CT-02", "Cronologia de Licenças de Software", "RF-028", "Validar data de compra anterior ao vencimento", "Bloqueia datas de vigência conflitantes", "APROVADO"),
        ("CT-03", "Controle de Saldo de Estoque", "RF-025", "Impedir entrega com quantidade maior que o saldo", "Bloqueia saídas excedentes do estoque", "APROVADO"),
        ("CT-04", "Validação de E-mail de Usuários", "RF-004", "Rejeitar domínios tipográficos fictícios", "Aceita 'teste@gmailll.com' sem bloqueio", "REPROVADO"),
        ("CT-05", "Limite de Caracteres em Notas do Ativo", "RF-010", "Impor maxLength e break-words na tela", "Texto contínuo causa overflow horizontal", "REPROVADO"),
        ("CT-06", "Quebra de Linha em Observação de Entrega", "RF-012", "Conter observação nos limites do card", "Texto rompe card de Posse e vaza da tela", "REPROVADO"),
        ("CT-07", "Autenticação de Administrador", "RF-001", "Acesso com perfil completo (admin@sentinel.com)", "Sessão JWT emitida e rotas operantes", "APROVADO"),
        ("CT-08", "Listagem e Busca de Ativos", "RF-011", "Buscar computador por patrimônio ('AVT-0001')", "Retorna ativo e abre ficha completa", "APROVADO"),
        ("CT-09", "Gestão de Colaboradores e Posse", "RF-008", "Vincular equipamento ao colaborador PESSOA1", "Ativo alocado exibindo status 'EM USO'", "APROVADO"),
        ("CT-10", "Fluxo de Baixa de Ativos", "RF-016", "Exigir motivo e data da baixa patrimonial", "Modal valida devolução prévia obrigatória", "APROVADO"),
        ("CT-11", "Auditoria de Movimentações", "RNF-009", "Gravar autor e timestamp da entrega", "Registro de auditoria gravado com fidelidade", "APROVADO"),
        ("CT-12", "Logout Seguro da Sessão", "RF-002", "Destruir cookie de sessão e bloquear rotas", "Sessão encerrada com retorno ao Login", "APROVADO")
    ]

    ct_table = doc.add_table(rows=len(test_cases) + 1, cols=6)
    ct_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    ct_table.autofit = False

    headers = ["ID", "Cenário de Teste", "Req.", "Resultado Esperado", "Resultado Obtido", "Status"]
    col_widths = [Inches(0.6), Inches(1.8), Inches(0.8), Inches(1.5), Inches(1.5), Inches(0.8)]

    hdr_row = ct_table.rows[0]
    for c_idx, title in enumerate(headers):
        cell = hdr_row.cells[c_idx]
        cell.width = col_widths[c_idx]
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(title)
        r.font.bold = True
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(255, 255, 255)
        set_cell_background(cell, "0F766E")
        set_cell_margins(cell, 60, 60, 60, 60)

    for r_idx, row_data in enumerate(test_cases):
        row = ct_table.rows[r_idx + 1]
        bg_col = "FFFFFF" if r_idx % 2 == 0 else "F0FDF4"
        status_color = RGBColor(16, 185, 129) if "APROVADO" in row_data[5] else RGBColor(239, 68, 68)

        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.width = col_widths[c_idx]
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            r = p.add_run(val)
            r.font.size = Pt(8)
            if c_idx in (0, 2):
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                r.font.bold = True
            elif c_idx == 5:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                r.font.bold = True
                r.font.color.rgb = status_color
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            
            set_cell_background(cell, bg_col)
            set_cell_margins(cell, 40, 40, 60, 60)

    doc.add_paragraph().paragraph_format.space_after = Pt(10)

    # 3. Bloco 4: Registro de Defeitos
    h3 = doc.add_heading(level=1)
    r_h3 = h3.add_run("3. Bloco 4: Registro e Classificação de Defeitos")
    r_h3.font.color.rgb = COLOR_PRIMARY
    r_h3.font.bold = True

    # DEF-01
    p_def1 = doc.add_paragraph()
    r_def1_t = p_def1.add_run("Defeito Detectado: DEF-01 — Aceite de e-mail corporativo com domínio fictício / erro tipográfico (teste@gmailll.com) no cadastro de novos operadores")
    r_def1_t.font.bold = True
    r_def1_t.font.size = Pt(11)
    r_def1_t.font.color.rgb = RGBColor(220, 38, 38)

    def1_details = [
        ("Caso de Teste:", "CT-04 (Validação de E-mail de Usuários)"),
        ("Requisitos Violados:", "RF-004 (Gestão de Usuários), RNF-006 (Segurança) e RNF-004 (Prevenção de Erros)"),
        ("Severidade Técnica:", "Média | Prioridade: Alta | Status: Aberto"),
        ("Descrição do Problema:", "O cadastro de usuários aceita contas com domínios tipográficos inexistentes ('teste@gmailll.com'), criando acessos com privilégios de TI vinculados a endereços inválidos e impossibilitando o envio de senhas temporárias."),
        ("Ação Corretiva Exigida:", "Aplicar validação com regex RFC 5322, detecção de typosquatting em domínios públicos e validação estrita no schema Zod do backend.")
    ]

    for k, v in def1_details:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.2)
        p.paragraph_format.space_after = Pt(2)
        rk = p.add_run(f"{k} ")
        rk.font.bold = True
        rk.font.size = Pt(9)
        rv = p.add_run(v)
        rv.font.size = Pt(9)

    img1_path = os.path.join(EVIDENCIAS_DIR, "DEF01_usuario_email_ficticio_gmailll.png")
    if os.path.exists(img1_path):
        doc.add_picture(img1_path, width=Inches(5.5))
        p_cap1 = doc.add_paragraph()
        p_cap1.paragraph_format.left_indent = Inches(0.2)
        p_cap1.paragraph_format.space_after = Pt(8)
        r_cap1 = p_cap1.add_run("Figura 1: Usuário cadastrado no sistema com e-mail inválido contendo erro de digitação (@gmailll.com).")
        r_cap1.font.italic = True
        r_cap1.font.size = Pt(8)
        r_cap1.font.color.rgb = COLOR_MUTED

    # DEF-02
    p_def2 = doc.add_paragraph()
    r_def2_t = p_def2.add_run("Defeito Detectado: DEF-02 — Ausência de limite de caracteres no campo 'Notas' do computador causando transbordamento de tela (overflow) na ficha do ativo")
    r_def2_t.font.bold = True
    r_def2_t.font.size = Pt(11)
    r_def2_t.font.color.rgb = RGBColor(220, 38, 38)

    def2_details = [
        ("Caso de Teste:", "CT-05 (Limite de Caracteres em Notas do Ativo)"),
        ("Requisitos Violados:", "RF-010 (Cadastro de Ativos), RF-015 (Ficha do Ativo) e RNF-004 (Usabilidade e Responsividade)"),
        ("Severidade Técnica:", "Alta (Quebra visual e overflow horizontal) | Prioridade: Alta | Status: Aberto"),
        ("Descrição do Problema:", "O campo de notas aceita texto contínuo indefinido sem quebra de linha CSS, fazendo com que o texto traspasse a margem direita da tela na aba Detalhes da ficha do ativo AVT-0001."),
        ("Ação Corretiva Exigida:", "Definir maxLength='500' no formulário e aplicar classes CSS break-words e break-all no container de exibição.")
    ]

    for k, v in def2_details:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.2)
        p.paragraph_format.space_after = Pt(2)
        rk = p.add_run(f"{k} ")
        rk.font.bold = True
        rk.font.size = Pt(9)
        rv = p.add_run(v)
        rv.font.size = Pt(9)

    img2_path = os.path.join(EVIDENCIAS_DIR, "DEF02_computador_notas_sem_limite_overflow.png")
    if os.path.exists(img2_path):
        doc.add_picture(img2_path, width=Inches(5.5))
        p_cap2 = doc.add_paragraph()
        p_cap2.paragraph_format.left_indent = Inches(0.2)
        p_cap2.paragraph_format.space_after = Pt(8)
        r_cap2 = p_cap2.add_run("Figura 2: Ficha de detalhes do ativo AVT-0001 com texto de notas ultrapassando a tela para a direita.")
        r_cap2.font.italic = True
        r_cap2.font.size = Pt(8)
        r_cap2.font.color.rgb = COLOR_MUTED

    # DEF-03
    p_def3 = doc.add_paragraph()
    r_def3_t = p_def3.add_run("Defeito Detectado: DEF-03 — Observação de entrega de ativo sem limite de caracteres e sem quebra automática de linha, rompendo o card de Histórico de Posse na aba Posse")
    r_def3_t.font.bold = True
    r_def3_t.font.size = Pt(11)
    r_def3_t.font.color.rgb = RGBColor(220, 38, 38)

    def3_details = [
        ("Caso de Teste:", "CT-06 (Quebra de Linha em Observação de Entrega)"),
        ("Requisitos Violados:", "RF-012 (Entrega de Ativo), RF-015 (Ficha do Ativo — Aba Posse) e RNF-004 (Usabilidade e Interface)"),
        ("Severidade Técnica:", "Média | Prioridade: Alta | Status: Aberto"),
        ("Descrição do Problema:", "A observação de entrega com texto contínuo não sofre quebra automática dentro do card azul de Histórico de Posse, rompendo sua borda e transbordando para fora da tela."),
        ("Ação Corretiva Exigida:", "Limitar maxLength='255' na observação de entrega e adicionar break-words break-all no card da aba Posse.")
    ]

    for k, v in def3_details:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.2)
        p.paragraph_format.space_after = Pt(2)
        rk = p.add_run(f"{k} ")
        rk.font.bold = True
        rk.font.size = Pt(9)
        rv = p.add_run(v)
        rv.font.size = Pt(9)

    img3_path = os.path.join(EVIDENCIAS_DIR, "DEF03_entrega_observacao_sem_limite_rompe_card_posse.png")
    if os.path.exists(img3_path):
        doc.add_picture(img3_path, width=Inches(5.5))
        p_cap3 = doc.add_paragraph()
        p_cap3.paragraph_format.left_indent = Inches(0.2)
        p_cap3.paragraph_format.space_after = Pt(8)
        r_cap3 = p_cap3.add_run("Figura 3: Card azul de Histórico de Posse com borda rompida e overflow por texto de observação contínuo.")
        r_cap3.font.italic = True
        r_cap3.font.size = Pt(8)
        r_cap3.font.color.rgb = COLOR_MUTED

    # 4. Métricas e Conclusão
    h4 = doc.add_heading(level=1)
    r_h4 = h4.add_run("4. Métricas de Qualidade e Parecer Técnico")
    r_h4.font.color.rgb = COLOR_PRIMARY
    r_h4.font.bold = True

    p_conc = doc.add_paragraph()
    p_conc.paragraph_format.space_after = Pt(4)
    p_conc.paragraph_format.line_spacing = 1.15
    p_conc.add_run(
        "Métricas da 3ª Bateria: 12 Casos de Teste Executados | 9 Aprovados (75,0%) | 3 Reprovados (25,0%).\n"
        "Parecer Técnico: O sistema Sentinel demonstrou excelente maturidade conceitual após a publicação da ERS v1.1. "
        "A homologação requer a validação de formato e domínios corporativos no cadastro de usuários (DEF-01) e a correção da contenção visual CSS (break-words) "
        "nos campos de notas (DEF-02) e observações de custódia (DEF-03), assegurando robustez profissional para implantação corporativa."
    )

    doc.save(DOCX_PATH)
    print(f"Generated {DOCX_PATH}")

def create_pdf():
    img_def1_email = img_to_b64("DEF01_usuario_email_ficticio_gmailll.png")
    img_def2_notas = img_to_b64("DEF02_computador_notas_sem_limite_overflow.png")
    img_def3_posse = img_to_b64("DEF03_entrega_observacao_sem_limite_rompe_card_posse.png")

    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>3ª Bateria de Testes — Sentinel v3.0</title>
    <style>
        @page {{
            size: A4;
            margin: 11mm 13mm 11mm 13mm;
            @top-right {{
                content: "3ª Bateria de Testes — Sentinel v3.0 (ITAM + RMM)";
                font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
                font-size: 8pt;
                color: #64748b;
            }}
            @bottom-left {{
                content: "UNIFAN — Prática em Desenvolvimento de Software (PDS)";
                font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
                font-size: 8pt;
                color: #64748b;
            }}
            @bottom-right {{
                content: "Página " counter(page) " de " counter(pages);
                font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
                font-size: 8pt;
                color: #64748b;
                font-weight: bold;
            }}
        }}

        body {{
            font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
            color: #1e293b;
            line-height: 1.36;
            font-size: 8.7pt;
        }}

        .header-container {{
            text-align: center;
            border-bottom: 2.5px solid #0f766e;
            padding-bottom: 4px;
            margin-bottom: 6px;
        }}

        .main-title {{
            font-size: 16pt;
            font-weight: 800;
            color: #0f766e;
            margin: 0 0 2px 0;
            letter-spacing: -0.5px;
        }}

        .sub-title {{
            font-size: 9.2pt;
            font-weight: 600;
            color: #0d9488;
            margin: 0;
            line-height: 1.3;
        }}

        .meta-table {{
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 6px;
            border: 1px solid #ccfbf1;
            border-radius: 4px;
            overflow: hidden;
        }}

        .meta-table td {{
            padding: 2.5px 6px;
            font-size: 7.9pt;
            border-bottom: 1px solid #f0fdfa;
        }}

        .meta-label {{
            font-weight: bold;
            color: #0f766e;
            width: 25%;
            background-color: #f0fdf4;
            border-right: 1px solid #ccfbf1;
        }}

        .meta-val {{
            color: #334155;
            background-color: #ffffff;
        }}

        h2 {{
            color: #0f766e;
            font-size: 10.3pt;
            border-left: 3.5px solid #0d9488;
            padding-left: 6px;
            margin: 6px 0 4px 0;
            text-transform: uppercase;
            letter-spacing: 0.3px;
        }}

        p {{
            margin: 0 0 4px 0;
            text-align: justify;
        }}

        .stats-grid {{
            width: 100%;
            border-collapse: collapse;
            margin: 5px 0 7px 0;
        }}

        .stats-box {{
            text-align: center;
            padding: 4px 3px;
            border-radius: 5px;
            border: 1px solid #ccfbf1;
        }}

        .stat-num {{
            font-size: 12.5pt;
            font-weight: 800;
            line-height: 1.1;
        }}

        .stat-desc {{
            font-size: 7pt;
            text-transform: uppercase;
            font-weight: bold;
            color: #64748b;
        }}

        .table-data {{
            width: 100%;
            border-collapse: collapse;
            font-size: 7.6pt;
            margin-bottom: 6px;
            page-break-inside: auto;
        }}

        .table-data th {{
            background-color: #0f766e;
            color: #ffffff;
            font-weight: bold;
            padding: 3.5px 5px;
            text-align: left;
            border: 1px solid #115e59;
        }}

        .table-data td {{
            padding: 2.8px 5px;
            border: 1px solid #e2e8f0;
            vertical-align: middle;
        }}

        .table-data tr:nth-child(even) {{
            background-color: #f0fdfa;
        }}

        .badge {{
            display: inline-block;
            padding: 1.5px 4.5px;
            border-radius: 3px;
            font-weight: bold;
            font-size: 6.8pt;
            text-align: center;
        }}

        .badge-approved {{
            background-color: #d1fae5;
            color: #065f46;
            border: 1px solid #a7f3d0;
        }}

        .badge-reproved {{
            background-color: #fee2e2;
            color: #991b1b;
            border: 1px solid #fecaca;
        }}

        .defect-box {{
            border: 1.5px solid #ccfbf1;
            border-left: 4px solid #0f766e;
            background-color: #fafffd;
            padding: 4px 7px;
            border-radius: 4px;
            margin-bottom: 6px;
            page-break-inside: avoid;
        }}

        .defect-title {{
            font-size: 8.9pt;
            font-weight: bold;
            color: #0f766e;
            margin-bottom: 2px;
        }}

        .defect-meta {{
            font-size: 7.5pt;
            color: #115e59;
            margin-bottom: 3px;
            background-color: #f0fdfa;
            padding: 2px 5px;
            border-radius: 3px;
            border: 1px solid #ccfbf1;
        }}

        .evidence-table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 3px;
        }}

        .evidence-table td {{
            padding: 2px;
            vertical-align: top;
            text-align: center;
            border: none;
        }}

        .evidence-img {{
            border: 1px solid #cbd5e1;
            border-radius: 3px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.06);
            display: block;
            margin: 0 auto;
        }}

        .evidence-caption {{
            font-size: 6.7pt;
            color: #64748b;
            margin-top: 2px;
            font-style: italic;
        }}

        .page-break {{
            page-break-before: always;
        }}
    </style>
</head>
<body>

    <!-- PÁGINA 1: Cabeçalho, Metadados, Apresentação e Matriz de Testes (Bloco 3) -->
    <div class="header-container">
        <h1 class="main-title">Bateria de Testes de Software — PDS</h1>
        <div class="sub-title">3ª Bateria de Testes: Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)<br>Versão 3.0 — Avaliação e Homologação do Sistema Sentinel (ITAM + RMM)</div>
    </div>

    <table class="meta-table">
        <tr>
            <td class="meta-label">Projeto Avaliado:</td>
            <td class="meta-val"><strong>Sentinel</strong>: ITAM + RMM (Gestão de Ativos de TI e Gerenciamento Remoto)</td>
        </tr>
        <tr>
            <td class="meta-label">Ambiente Avaliado:</td>
            <td class="meta-val">SentinelWeb Local / Produção (React 19 / Node.js — Admin: <code>admin@sentinel.com</code>)</td>
        </tr>
        <tr>
            <td class="meta-label">Autores do Sistema:</td>
            <td class="meta-val">Paulo Eduardo Almeida da Silva e João Pedro Azevedo</td>
        </tr>
        <tr>
            <td class="meta-label">Responsável Técnico:</td>
            <td class="meta-val"><strong>Gustavo de Almeida Sousa</strong> — Prática em Desenvolvimento de Software (UNIFAN)</td>
        </tr>
        <tr>
            <td class="meta-label">Data de Execução & Versão:</td>
            <td class="meta-val">06 de novembro de 2026 — <strong>Versão 3.0 (Terceira Bateria)</strong></td>
        </tr>
    </table>

    <h2>1. Apresentação e Objetivos</h2>
    <p>
        Este documento formaliza a execução e os resultados obtidos na <strong>3ª Bateria de Testes de Software do sistema Sentinel (Versão 3.0)</strong>, em estrito cumprimento às instruções normativas do <strong>Bloco 3</strong> e <strong>Bloco 4</strong> da disciplina de PDS (UNIFAN / Profª Dianne Dias Silva).
        A homologação cobriu os requisitos atualizados na ERS v1.1 (02/11/2026), a validação de saneamento do defeito de data retroativa em estoque (DEF-01 da Bateria 2), a integridade do cadastro de contas de usuários e operadores, e a contenção visual de interface nas fichas patrimoniais de computadores.
    </p>

    <table class="stats-grid">
        <tr>
            <td width="25%" style="padding-right: 4px;">
                <div class="stats-box" style="background-color: #f0fdfa; border-color: #ccfbf1;">
                    <div class="stat-num" style="color: #0f766e;">12</div>
                    <div class="stat-desc">Casos Avaliados</div>
                </div>
            </td>
            <td width="25%" style="padding: 0 4px;">
                <div class="stats-box" style="background-color: #ecfdf5; border-color: #a7f3d0;">
                    <div class="stat-num" style="color: #065f46;">9</div>
                    <div class="stat-desc">Aprovados (75,0%)</div>
                </div>
            </td>
            <td width="25%" style="padding: 0 4px;">
                <div class="stats-box" style="background-color: #fef2f2; border-color: #fecaca;">
                    <div class="stat-num" style="color: #991b1b;">3</div>
                    <div class="stat-desc">Reprovados (25,0%)</div>
                </div>
            </td>
            <td width="25%" style="padding-left: 4px;">
                <div class="stats-box" style="background-color: #f0fdf4; border-color: #bbf7d0;">
                    <div class="stat-num" style="color: #15803d;">75,0%</div>
                    <div class="stat-desc">Taxa de Conformidade</div>
                </div>
            </td>
        </tr>
    </table>

    <h2>2. Bloco 3: Especificação e Execução dos Casos de Teste</h2>
    <table class="table-data">
        <thead>
            <tr>
                <th width="7%">ID</th>
                <th width="24%">Cenário de Teste</th>
                <th width="9%">Requisito</th>
                <th width="26%">Resultado Esperado</th>
                <th width="23%">Resultado Obtido</th>
                <th width="11%" style="text-align: center;">Status</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>CT-01</strong></td>
                <td>Bloqueio de Estoque Retroativo (Reteste DEF-01)</td>
                <td>RF-023</td>
                <td>Impedir entrega com data anterior ao sysdate.</td>
                <td>Bloqueio temporal validado impedindo retroatividade.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-02</strong></td>
                <td>Consistência Cronológica de Licenças</td>
                <td>RF-028</td>
                <td>Impedir compra de licença posterior ao vencimento.</td>
                <td>Sistema bloqueia vigência conflitante no cadastro.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-03</strong></td>
                <td>Controle de Saldo de Estoque</td>
                <td>RF-025</td>
                <td>Impedir entrega em quantidade excedente ao saldo.</td>
                <td>Bloqueia saída superior ao estoque físico disponível.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-04</strong></td>
                <td>Validação de E-mail de Usuários</td>
                <td>RF-004</td>
                <td>Rejeitar domínios tipográficos incorretos e fictícios.</td>
                <td>Aceita "teste@gmailll.com" sem bloqueio ou aviso.</td>
                <td style="text-align: center;"><span class="badge badge-reproved">REPROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-05</strong></td>
                <td>Limite de Caracteres em Notas do Ativo</td>
                <td>RF-010</td>
                <td>Restringir tamanho (maxLength) e aplicar break-words.</td>
                <td>Texto contínuo gera transbordamento fora da tela.</td>
                <td style="text-align: center;"><span class="badge badge-reproved">REPROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-06</strong></td>
                <td>Quebra de Linha em Observação de Entrega</td>
                <td>RF-012</td>
                <td>Conter observações dentro do card de histórico.</td>
                <td>Texto rompe a borda do card e vaza da tela na Posse.</td>
                <td style="text-align: center;"><span class="badge badge-reproved">REPROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-07</strong></td>
                <td>Autenticação com Perfil de Administrador</td>
                <td>RF-001</td>
                <td>Acesso com credenciais completas (admin@sentinel.com).</td>
                <td>Cookie JWT emitido com permissões totais ativas.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-08</strong></td>
                <td>Busca de Computadores por Patrimônio</td>
                <td>RF-011</td>
                <td>Localizar ativo por etiqueta ("AVT-0001") e serial.</td>
                <td>Busca reativa instantânea carregando a ficha.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-09</strong></td>
                <td>Gestão de Colaboradores e Vinculação</td>
                <td>RF-008</td>
                <td>Cadastrar "PESSOA1" e vincular custódia do ativo.</td>
                <td>Ativo transferido com sucesso para status "EM USO".</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-10</strong></td>
                <td>Fluxo de Baixa e Lixeira de Ativos</td>
                <td>RF-016</td>
                <td>Exigir motivo e data da baixa patrimonial.</td>
                <td>Validações íntegras exigindo devolução prévia.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-11</strong></td>
                <td>Auditoria Compulsória de Movimentações</td>
                <td>RNF-009</td>
                <td>Registrar operador, timestamp e dados da entrega.</td>
                <td>Logs de auditoria persistidos no banco de dados.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-12</strong></td>
                <td>Encerramento Seguro de Sessão (Logout)</td>
                <td>RF-002</td>
                <td>Destruir cookie de sessão e bloquear rotas privadas.</td>
                <td>Logout executado com sucesso e retorno ao Login.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
        </tbody>
    </table>

    <div class="page-break"></div>

    <!-- PÁGINA 2: Bloco 4: Registro e Classificação de Defeitos com Evidências -->
    <h2>3. Bloco 4: Registro e Classificação de Defeitos</h2>
    <p>A seguir, formalizam-se os <strong>3 defeitos detectados e comprovados visualmente</strong> na versão 3.0:</p>

    <!-- DEF-01 -->
    <div class="defect-box" style="border-left-color: #d97706; background-color: #fffbeb; border-color: #fde68a;">
        <div class="defect-title" style="color: #92400e;">Defeito Detectado: DEF-01 — Aceite de e-mail corporativo com domínio fictício / erro tipográfico (teste@gmailll.com) no cadastro de operadores</div>
        <div class="defect-meta" style="color: #78350f; background-color: #fef3c7; border-color: #fde68a;">
            <strong>Caso de Teste:</strong> CT-04 | 
            <strong>Requisitos Violados:</strong> RF-004, RNF-006 e RNF-004 | 
            <strong>Severidade:</strong> Média | 
            <strong>Prioridade:</strong> Alta | 
            <strong>Status:</strong> Aberto
        </div>
        <p style="font-size: 7.8pt; margin-bottom: 3px;">
            <strong>Passos para Reprodução:</strong> Acessar Usuários &gt; "+ NOVO USUÁRIO". Inserir nome "TESTE", cargo "Técnico" e e-mail "teste@gmailll.com". Salvar.<br>
            <strong>Resultado Esperado:</strong> Aplicar validação rigorosa contra domínios com erros de digitação (typosquatting), exigindo domínio corporativo ou confirmação de conta.<br>
            <strong>Resultado Obtido:</strong> O sistema cadastrou o usuário com e-mail inválido, gerando conta zumbi que jamais receberá senhas temporárias e abrindo brecha de segurança.
        </p>
        <table class="evidence-table">
            <tr>
                <td>
                    <img src="{img_def1_email}" class="evidence-img" style="max-height: 60px; max-width: 95%;">
                    <div class="evidence-caption">Figura 1: Listagem de usuários exibindo conta cadastrada com domínio incorreto (@gmailll.com).</div>
                </td>
            </tr>
        </table>
        <p style="font-size: 7.5pt; margin: 2px 0 0 0; color: #0f766e;">
            <strong>Ação Corretiva:</strong> Implementar validação RFC 5322 e detecção de typos em domínios públicos no schema Zod e formulário React.
        </p>
    </div>

    <!-- DEF-02 -->
    <div class="defect-box" style="border-left-color: #dc2626; background-color: #fef2f2; border-color: #fecaca;">
        <div class="defect-title" style="color: #991b1b;">Defeito Detectado: DEF-02 — Ausência de limite de caracteres no campo "Notas" do computador causando transbordamento de tela (overflow) na ficha do ativo</div>
        <div class="defect-meta" style="color: #7f1d1d; background-color: #fee2e2; border-color: #fca5a5;">
            <strong>Caso de Teste:</strong> CT-05 | 
            <strong>Requisitos Violados:</strong> RF-010, RF-015 e RNF-004 | 
            <strong>Severidade:</strong> Alta | 
            <strong>Prioridade:</strong> Alta | 
            <strong>Status:</strong> Aberto
        </div>
        <p style="font-size: 7.8pt; margin-bottom: 3px;">
            <strong>Passos para Reprodução:</strong> No cadastro/edição do computador AVT-0001, colar texto contínuo no campo "Notas" ("TESTEEEE..."). Salvar e abrir a aba "DETALHES".<br>
            <strong>Resultado Esperado:</strong> O campo deve possuir maxLength e a visualização deve quebrar linhas (CSS break-words), mantendo o conteúdo contido no grid.<br>
            <strong>Resultado Obtido:</strong> O texto extenso não quebra linha e se expande indefinidamente para a direita, ultrapassando os limites da tela (overflow horizontal).
        </p>
        <table class="evidence-table">
            <tr>
                <td>
                    <img src="{img_def2_notas}" class="evidence-img" style="max-height: 62px; max-width: 95%;">
                    <div class="evidence-caption">Figura 2: Aba Detalhes do ativo AVT-0001 com texto de notas ultrapassando a margem direita do monitor.</div>
                </td>
            </tr>
        </table>
        <p style="font-size: 7.5pt; margin: 2px 0 0 0; color: #0f766e;">
            <strong>Ação Corretiva:</strong> Aplicar maxLength="500" no input e classes Tailwind break-words break-all no container de exibição.
        </p>
    </div>

    <!-- DEF-03 -->
    <div class="defect-box">
        <div class="defect-title">Defeito Detectado: DEF-03 — Observação de entrega de ativo sem limite de caracteres e sem quebra automática de linha, rompendo o card de Histórico de Posse na aba Posse</div>
        <div class="defect-meta">
            <strong>Caso de Teste:</strong> CT-06 | 
            <strong>Requisitos Violados:</strong> RF-012, RF-015 e RNF-004 | 
            <strong>Severidade:</strong> Média | 
            <strong>Prioridade:</strong> Alta | 
            <strong>Status:</strong> Aberto
        </div>
        <p style="font-size: 7.8pt; margin-bottom: 3px;">
            <strong>Passos para Reprodução:</strong> Entregar o computador AVT-0001 a PESSOA1 informando observação longa contínua ("yyyyyyyy..."). Concluir e abrir a aba "POSSE".<br>
            <strong>Resultado Esperado:</strong> O card azul de Histórico de Posse deve ajustar o texto com quebra de linha interna automática, preservando bordas e botões.<br>
            <strong>Resultado Obtido:</strong> O texto da observação rompe a borda delimitadora do card azul e vaza para fora da tela, desestruturando a visualização de posse.
        </p>
        <table class="evidence-table">
            <tr>
                <td>
                    <img src="{img_def3_posse}" class="evidence-img" style="max-height: 75px; max-width: 95%;">
                    <div class="evidence-caption">Figura 3: Card azul de Histórico de Posse rompido pela observação contínua na aba Posse.</div>
                </td>
            </tr>
        </table>
        <p style="font-size: 7.5pt; margin: 2px 0 0 0; color: #0f766e;">
            <strong>Ação Corretiva:</strong> Limitar observações a 255 caracteres e adicionar break-words break-all no card do histórico.
        </p>
    </div>

    <div class="page-break"></div>

    <!-- PÁGINA 3: Métricas ISO 25010, Evolução ERS v1.1 e Conclusão -->
    <h2>4. Métricas de Qualidade e Conformidade (ISO/IEC 25010)</h2>
    <table class="table-data" style="margin-bottom: 7px;">
        <thead>
            <tr>
                <th width="28%">Característica</th>
                <th width="15%">Avaliação</th>
                <th width="57%">Parecer Técnico Consolidado</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>Adequação Funcional</strong></td>
                <td><span class="badge badge-approved">Boa</span></td>
                <td>Requisitos da ERS v1.1 amplamente atendidos (fluxos de posse, baixa e estoque). A aceitação de e-mails inválidos (DEF-01) deve ser corrigida.</td>
            </tr>
            <tr>
                <td><strong>Segurança e Integridade</strong></td>
                <td><span class="badge badge-approved">Boa</span></td>
                <td>Autenticação JWT segura por cookies, travas temporais de estoque operantes (reteste DEF-01) e auditoria completa de escrita no banco.</td>
            </tr>
            <tr>
                <td><strong>Usabilidade e Responsividade</strong></td>
                <td><span class="badge badge-reproved">Regular</span></td>
                <td>Dois defeitos de transbordamento horizontal por ausência de `break-words` nas abas Detalhes (DEF-02) e Posse (DEF-03) degradam a visualização.</td>
            </tr>
            <tr>
                <td><strong>Eficiência de Desempenho</strong></td>
                <td><span class="badge badge-approved">Excelente</span></td>
                <td>Navegação instantânea alimentada por TanStack Query, carregamento de rotas ágil e respostas imediatas do backend Node.js.</td>
            </tr>
        </tbody>
    </table>

    <h2>Rastreabilidade das Inovações da ERS v1.1 (02/11/2026)</h2>
    <table class="table-data" style="margin-bottom: 8px;">
        <thead>
            <tr>
                <th width="20%">Módulo ERS v1.1</th>
                <th width="35%">Inovação Arquitetural Formalizada</th>
                <th width="45%">Status Observado Nesta Bateria de Homologação</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>Controle de Acesso</strong></td>
                <td>Três cargos formais (Técnico, Supervisor e Admin) com RBAC estrito.</td>
                <td>Aprovado. Interface restringe ações conforme cargo e valida no servidor.</td>
            </tr>
            <tr>
                <td><strong>Entidades e Papéis</strong></td>
                <td>Separação nítida entre Usuário (login) e Colaborador (custodiante).</td>
                <td>Aprovado. Estrutura permitiu vinculação correta de posse a PESSOA1.</td>
            </tr>
            <tr>
                <td><strong>Ciclo de Vida de Ativos</strong></td>
                <td>Fluxo formal de baixa com motivo, data e lixeira de restauração.</td>
                <td>Aprovado. Ação "Dar baixa" exige devolução prévia de equipamentos em uso.</td>
            </tr>
            <tr>
                <td><strong>Estoque e Almoxarifado</strong></td>
                <td>Categorização em Estoque, Componente e Consumível.</td>
                <td>Aprovado. Reteste do DEF-01 da Bateria 2 confirmou bloqueio de data retroativa.</td>
            </tr>
            <tr>
                <td><strong>Auditoria Universal</strong></td>
                <td>Registro de log em toda e qualquer escrita no banco de dados.</td>
                <td>Aprovado. Operações de custódia e alterações registradas com autor e timestamp.</td>
            </tr>
        </tbody>
    </table>

    <h2>5. Conclusão e Parecer Técnico</h2>
    <p>
        A <strong>3ª Bateria de Testes de Software do sistema Sentinel (Versão 3.0)</strong> atesta que a plataforma consolidou com êxito os novos pilares da ERS v1.1, sanando falhas cronológicas anteriores e oferecendo excelente agilidade de navegação. Para a homologação definitiva da solução, é mandatório sanar os 3 defeitos registrados nesta avaliação: a validação de domínios corporativos no cadastro de operadores (DEF-01) e a implementação de classes CSS de quebra automática de palavras (break-words) nas notas de ativos (DEF-02) e observações de custódia (DEF-03), garantindo a robustez indispensável para governança corporativa de TI.
    </p>

</body>
</html>"""

    weasyprint.HTML(string=html_content).write_pdf(PDF_PATH)
    print(f"Generated {PDF_PATH}")

if __name__ == "__main__":
    generate_markdown()
    create_docx()
    create_pdf()
    print("All reports generated successfully!")

