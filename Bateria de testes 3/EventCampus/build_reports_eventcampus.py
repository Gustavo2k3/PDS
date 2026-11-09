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
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_EventCampus.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_EventCampus.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes EventCampus V3.pdf")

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

**Projeto Avaliado:** EventCampus: Gestão de Eventos Acadêmicos, Presença via QR Code e Certificados  
**Versão Avaliada:** 3.0 (Terceira Bateria / Homologação Web & Mobile e Registro de Defeitos)  
**Ambiente:** Painel Web ([https://eventcampus-web.onrender.com/](https://eventcampus-web.onrender.com/)) e App Android (APK v1.0.1)  
**Data de Execução:** 04 de novembro de 2026  
**Autores do Sistema Avaliado:** Nathalia Lima e equipe EventCampus (Relatório de Retestes: Samuel Moraes, Kauê Felipe e Köhler Nunes)  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Orientadora Acadêmica:** Professora Dianne Dias Silva  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos EventCampus, Relatório de Retestes Android/Web (04/11/2026) e Instrução Normativa PDS Bloco 3 e Bloco 4  

---

## 1. APRESENTAÇÃO E OBJETIVOS

Este documento formaliza a execução e os resultados obtidos na **3ª Bateria de Testes de Software do sistema EventCampus (Versão 3.0)**, em estrita conformidade com os regulamentos pedagógicos estabelecidos para o **Bloco 3 (Especificação e Execução)** e **Bloco 4 (Registro de Defeitos)** da disciplina de Prática em Desenvolvimento de Software (PDS).

O **EventCampus** é um ecossistema multiplataforma acadêmico concebido para gerenciar eventos universitários, inscrições de discentes, validação presencial em tempo real por geolocalização e QR Code dinâmico, além do cômputo e emissão de certificados de horas complementares.

O escopo desta 3ª bateria compreendeu:
1. **Auditoria de Retestes dos Desenvolvedores:** Verificação do bloqueio de vagas fracionárias/zero (D01) e da geração de exportação em CSV/Excel (O05).
2. **Homologação dos Formulários e Sanitização de Entrada:** Teste de robustez de campos textuais (limites de caracteres `maxLength`) no cadastro e edição de eventos.
3. **Integridade da Máquina de Estados e Ciclo de Vida:** Validação da consistência temporal e transições de status (`Rascunho` -> `Ativo` -> `Concluído`).
4. **Usabilidade e Responsividade em Produção:** Avaliação da integridade do layout da tabela de eventos sob dados anômalos e visualização mobile.

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DOS CASOS DE TESTE

A matriz a seguir consolida os **12 casos de teste** planejados e executados nesta 3ª Bateria:

| ID | Cenário de Teste | Requisito | Procedimento de Teste | Resultado Esperado | Resultado Obtido | Status |
| :---: | :--- | :---: | :--- | :--- | :--- | :---: |
| **CT-01** | Projeção do QR Code e Instruções de Leitura Mobile | RF-EVT-004 / RNF-004 | Abrir a chamada de evento com QR Code na tela do Painel Web. | Exibir QR Code com orientações visuais sobre leitura exclusiva pelo app móvel. | Projeção funcional e aviso orientativo exibido na interface web. | **APROVADO** |
| **CT-02** | Rejeição de Vagas Fracionárias (Reteste D01) | RF-EVT-001 | Tentar criar/editar evento informando número fracionário de vagas (ex.: 1.5). | Bloquear o envio e alertar que o número de vagas deve ser um inteiro. | Sistema bloqueia com a mensagem *"O número de vagas deve ser um número inteiro"*. | **APROVADO** |
| **CT-03** | Rejeição de Vagas Zeradas ou Negativas (Reteste D01) | RF-EVT-002 | Tentar salvar evento com quantidade de vagas igual a 0 ou negativa. | Rejeitar valor não positivo e impedir a criação do evento. | Sistema exibe validação *"O número de vagas deve ser maior que zero"*. | **APROVADO** |
| **CT-04** | Validação de Limite de Caracteres no Título do Evento | RF-EVT-001 / RNF-004 | Preencher o campo *"Título do evento"* no modal de cadastro com sequência contínua de caracteres extensos (> 100 chars). | Impor limite máximo de caracteres (`maxLength`) e cortar/impedir excessos no formulário. | Formulário aceita cadeia arbitrária sem restrição e persiste no banco de dados. | **REPROVADO** |
| **CT-05** | Integridade Estrutural da Tabela "Meus Eventos" | RNF-004 / RNF-001 | Acessar a listagem *"Meus Eventos"* após persistência de evento com título longo e contínuo. | Aplicar truncamento de texto (`truncate` / `break-words`) preservando as demais colunas e ações. | O título longo expande a linha horizontalmente e **faz desaparecer 5 colunas inteiras** (*Inscritos*, *Presentes*, *Carga*, *Status* e *Ações*). | **REPROVADO** |
| **CT-06** | Consistência de Status em Evento Futuro | RF-EVT-003 / RNF-005 | Selecionar evento agendado para data futura (09/11/2026) e tentar marcá-lo como "Concluído" em 04/11/2026. | Bloquear transição de conclusão para eventos cuja data/hora de término ainda não ocorreu. | Sistema permite transicionar diretamente para "Concluído", alterando o status indevidamente antes do evento acontecer. | **REPROVADO** |
| **CT-07** | Consistência Temporal de Início e Término | RF-EVT-001 | Tentar cadastrar evento com carga horária superior à duração calculada (início/término). | Validar que a carga horária não exceda o intervalo real do evento. | Sistema exibe alerta em vermelho: *"A carga horária não pode ser maior que a duração do evento"*. | **APROVADO** |
| **CT-08** | Restauração de Vagas no Cancelamento de Inscrição | RF-INS-001 / RF-INS-003 | Aluno cancela inscrição no app e organizador verifica vagas no painel. | Incrementar automaticamente o saldo de vagas remanescentes. | Vaga liberada e restaurada imediatamente no detalhe do evento. | **APROVADO** |
| **CT-09** | Exportação de Lista de Presença em CSV/Excel | RF-ADM-003 | Acionar botão de exportação de inscritos em evento concluído. | Gerar arquivo legível (.csv delimitado por `;`) com lista de presença e dados acadêmicos. | Arquivo CSV exportado com sucesso contendo matrícula, curso, presença e totais. | **APROVADO** |
| **CT-10** | Conciliação e Segregação de Horas Complementares | RF-HOR-001 / RF-HOR-002 | Acessar painel de horas no App Android e conferir somatório por categorias. | Somar horas de eventos oficiais e certificados externos de forma discriminada. | Barra de progresso calculada corretamente (80h/300h - 27%), com histórico transparente. | **APROVADO** |
| **CT-11** | Filtragem Dinâmica de Eventos por Abas de Status | RF-EVT-003 | Clicar nas abas de filtro (*Todos*, *Ativos*, *Rascunhos*, *Concluídos*, *Encerrados*). | Filtrar a grid de eventos instantaneamente de acordo com a aba selecionada. | Filtros aplicados com precisão e contadores numéricos atualizados em tempo real. | **APROVADO** |
| **CT-12** | Encerramento de Sessão (Logout) Seguro | RF-AUTH-004 | Acionar opção de Logout no perfil do organizador e no app móvel. | Solicitar confirmação de saída, destruir tokens de sessão e redirecionar para Login. | Sessão encerrada com sucesso em ambas as plataformas sem retenção de cache. | **APROVADO** |

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Abaixo, formalizam-se os **2 defeitos detectados e comprovados visualmente** na versão 3.0:

```
================================================================================
REGISTRO DE DEFEITO: DEF-01
================================================================================
Título: Ausência de limite de caracteres no Título do Evento causando colapso estrutural da tabela "Meus Eventos"
Casos de Teste Relacionados: CT-04 e CT-05
Requisitos Violados: RF-EVT-001 (Cadastro de Eventos) e RNF-004 (Usabilidade e Integridade de Interface)
Severidade Técnica: Alta
Prioridade de Correção: Alta
Status: Aberto
Módulo: Painel Web / Gestão de Eventos (Modal de Cadastro e Tabela Principal)

Passos para Reprodução:
1. Acessar o Painel Web como Organizador (https://eventcampus-web.onrender.com/).
2. Clicar no botão "+ Novo Evento" para abrir o modal de cadastro.
3. No campo "Título do evento *", colar ou digitar uma sequência longa contínua sem espaços (> 100 caracteres).
4. Preencher os demais campos válidos (Data, Horários coerentes, Vagas, Local) e clicar em "Salvar evento".
5. Observar o salvamento bem-sucedido e retornar para a tela "Meus Eventos".
6. Analisar a linha correspondente ao evento recém-criado na tabela principal.

Resultado Esperado:
O campo de entrada deve restringir o comprimento do título (ex.: maxLength="100"), e o componente de tabela deve aplicar classes de truncamento (ex.: CSS truncate, text-overflow: ellipsis ou max-w-xs) para impedir que textos atípicos quebrem o grid ou empurrem as demais colunas operacionais.

Resultado Obtido:
O formulário aceita um volume indefinido de caracteres e o persiste no backend. Na tabela "Meus Eventos", o título extenso expande a célula horizontalmente, empurrando e ocultando completamente 5 colunas vitais: "INSCRITOS/VAGAS", "PRESENTES", "CARGA", "STATUS" e o menu de "AÇÕES". Como consequência, o organizador fica impossibilitado de acessar os botões de QR Code, Lista de Inscritos e Emissão de Relatório do evento.

Evidências do Defeito:
- Modal de criação aceitando título extenso sem limite: evidencias/DEF01_cadastro_titulo_sem_limite_modal.png
- Tabela com colunas vitais ocultadas/empurradas para fora da tela: evidencias/DEF01_quebra_layout_tabela_colunas_sumiram.png

Ação Corretiva Exigida:
- No frontend (React): Adicionar o atributo maxLength="100" no input de título no modal de criação e edição.
- Na tabela de eventos: Aplicar classes Tailwind de contenção de largura na célula de evento (ex.: max-w-sm truncate break-words), garantindo que as colunas subsequentes mantenham largura fixa e permaneçam sempre visíveis.
- No backend: Adicionar validação de tamanho máximo no schema da entidade Evento (máximo 100 caracteres).
================================================================================
```

```
================================================================================
REGISTRO DE DEFEITO: DEF-02
================================================================================
Título: Transição arbitrária de ciclo de vida permitindo marcar evento com data futura como "Concluído"
Caso de Teste Relacionado: CT-06
Requisitos Violados: RF-EVT-003 (Ciclo de Vida de Eventos) e RNF-005 (Integridade Lógica e Cronológica dos Dados)
Severidade Técnica: Média
Prioridade de Correção: Alta
Status: Aberto
Módulo: Painel Web / Máquina de Estados e Gestão de Status de Eventos

Passos para Reprodução:
1. Acessar o Painel Web como Organizador.
2. Localizar ou cadastrar um evento agendado para uma data futura (exemplo: evento "Carreira e Mercado de TI" agendado para 09/11/2026, das 19:00 às 21:00).
3. Na data atual de execução dos testes (04/11/2026), acessar as opções de gerenciamento de status do evento.
4. Acionar a ação para marcar o evento como "Concluído".
5. Observar a atualização de status e consultar a tabela "Meus Eventos".

Resultado Esperado:
O sistema deve validar a coerência temporal antes de permitir a conclusão do evento:
- Eventos com data futura em relação ao timestamp atual devem permanecer estritamente no estado "Ativo" (ou transicionar para "Cancelado" caso o organizador desista da realização).
- A transição para o estado "Concluído" deve ser permitida exclusivamente após o término oficial da atividade (data e hora final expiradas) ou mediante fluxo controlado de fechamento de chamada.

Resultado Obtido:
O sistema permitiu marcar arbitrariamente o evento como "Concluído" 5 dias antes de sua ocorrência programada. O evento passou a exibir o badge roxo "Concluído" na tabela em 04/11/2026, consolidando artificialmente métricas de presença (exibindo 2 presentes de 2 inscritos) e habilitando fluxos de finalização acadêmica de forma prematura.

Evidência do Defeito:
- Evento agendado para 09/11/2026 marcado prematuramente como Concluído em 04/11/2026: evidencias/DEF02_evento_futuro_marcado_como_concluido.png

Ação Corretiva Exigida:
- No backend: Implementar validação na rota de transição de status (PUT /events/:id/status): rejeitar transição para 'CONCLUDED' se now() < event.end_datetime, retornando código HTTP 400 Bad Request com mensagem explicativa ("Um evento só pode ser concluído após seu término oficial").
- No frontend: Desabilitar ou ocultar a opção "Marcar como Concluído" no menu de ações para eventos com status 'Ativo' cuja data/hora de término seja futura.
================================================================================
```

---

## 4. MÉTRICAS DE QUALIDADE E CONFORMIDADE (ISO/IEC 25010)

| Característica | Avaliação | Parecer Técnico |
| :--- | :---: | :--- |
| **Adequação Funcional** | **Regular / Boa** | Os fluxos centrais (criação de eventos, validação de horários, cálculo de carga horária e exportação CSV) operam conforme o esperado. A transição prematura para "Concluído" (DEF-02) demanda correção imediata na máquina de estados. |
| **Confiabilidade e Integridade** | **Regular** | As validações numéricas de vagas (D01) foram corrigidas. Todavia, a ausência de travas temporais compromete a fidelidade dos registros acadêmicos e do cômputo de horas complementares. |
| **Usabilidade e Interface** | **Regular** | A quebra estrutural da tabela gerada por títulos sem limite (DEF-01) oculta botões operacionais, gerando grave impacto de experiência e acessibilidade operacional. |
| **Eficiência de Desempenho** | **Excelente** | As respostas da API em produção no Render e as transições do aplicativo mobile em Expo demonstram alta fluidez e baixo tempo de carregamento. |

---

## 5. CONCLUSÃO E PARECER TÉCNICO

A **3ª Bateria de Testes de Software do sistema EventCampus (v3.0)** demonstrou expressivo amadurecimento nas regras de validação numérica (vagas e carga horária) e na integração com o ecossistema móvel. 

No entanto, a homologação final aponta duas não-conformidades de alto impacto operacional:
1. **DEF-01:** Falha de sanitização e quebra de layout que impossibilita a gestão de eventos com títulos extensos.
2. **DEF-02:** Falha de lógica temporal que permite a conclusão de eventos que ainda não ocorreram.

A correção das duas vulnerabilidades apontadas garantirá a integridade acadêmica e a prontidão do ecossistema para implantação em ambiente de produção pleno.
"""
    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Generated {MD_PATH}")

def create_docx():
    doc = docx.Document()
    
    # Configure 2 cm margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)

    # Palette
    COLOR_PRIMARY = RGBColor(67, 56, 202)    # Indigo 700 #4338CA
    COLOR_SECONDARY = RGBColor(79, 70, 229)  # Indigo 600 #4F46E5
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
    run_sub = p_sub.add_run("3ª Bateria de Testes: Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)\nVersão 3.0 — Avaliação e Homologação do Sistema EventCampus")
    run_sub.font.name = 'Calibri'
    run_sub.font.size = Pt(11)
    run_sub.font.bold = True
    run_sub.font.color.rgb = COLOR_SECONDARY

    # Metadata Table
    meta_table = doc.add_table(rows=5, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False

    meta_data = [
        ("Projeto Avaliado:", "EventCampus: Gestão de Eventos Acadêmicos, Presença via QR Code e Certificados"),
        ("Ambiente Avaliado:", "Painel Web (https://eventcampus-web.onrender.com/) e App Mobile Android (APK v1.0.1)"),
        ("Autores do Sistema:", "Nathalia Lima e equipe EventCampus (Retestes: Samuel Moraes, Kauê Felipe e Köhler Nunes)"),
        ("Responsável Técnico / Avaliador:", "Gustavo de Almeida Sousa — PDS / UNIFAN"),
        ("Data de Execução & Versão:", "04 de novembro de 2026 — Versão 3.0 (Terceira Bateria)")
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

        set_cell_background(cell_lbl, "F5F3FF")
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
        "Este documento formaliza a execução e os resultados da 3ª Bateria de Testes de Software do sistema EventCampus (Versão 3.0), "
        "em conformidade com as diretrizes do Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos) da disciplina de PDS da UNIFAN. "
        "A avaliação abrangeu o Painel Web em produção e o aplicativo móvel Android, focando em retestes de defeitos prévios da equipe, limites de entrada de dados, "
        "consistência da máquina de estados do ciclo de vida dos eventos e integridade visual responsiva."
    )

    # 2. Casos de Teste (Bloco 3)
    h2 = doc.add_heading(level=1)
    r_h2 = h2.add_run("2. Bloco 3: Especificação e Execução dos Casos de Teste")
    r_h2.font.color.rgb = COLOR_PRIMARY
    r_h2.font.bold = True

    test_cases = [
        ("CT-01", "Projeção do QR Code e Instruções Mobile", "RF-EVT-004", "Projeção com aviso sobre aplicativo mobile", "Aviso e projeção funcionais", "APROVADO"),
        ("CT-02", "Rejeição de Vagas Fracionárias (Reteste D01)", "RF-EVT-001", "Impedir valores decimais no cadastro/edição", "Bloqueia e exibe alerta de inteiro", "APROVADO"),
        ("CT-03", "Rejeição de Vagas Zero ou Negativas", "RF-EVT-002", "Impedir quantidade de vagas <= 0", "Valida: 'Vagas deve ser maior que zero'", "APROVADO"),
        ("CT-04", "Limite de Caracteres no Título do Evento", "RF-EVT-001", "Impor maxLength e sanitizar entrada longa", "Aceita cadeia indefinida sem restrição", "REPROVADO"),
        ("CT-05", "Integridade da Tabela Meus Eventos", "RNF-004", "Preservar colunas sob textos atípicos", "Título contínuo empurra e oculta 5 colunas", "REPROVADO"),
        ("CT-06", "Consistência de Status em Evento Futuro", "RF-EVT-003", "Bloquear conclusão de evento com data futura", "Permite concluir evento antes da ocorrência", "REPROVADO"),
        ("CT-07", "Consistência Temporal Início/Fim", "RF-EVT-001", "Validar carga horária vs. duração calculada", "Bloqueia carga horária excessiva", "APROVADO"),
        ("CT-08", "Restauração de Vagas no Cancelamento", "RF-INS-001", "Devolver vaga ao cancelar inscrição", "Vaga é incrementada imediatamente", "APROVADO"),
        ("CT-09", "Exportação de Lista de Presença em CSV", "RF-ADM-003", "Gerar CSV legível com delimitador ponto e vírgula", "Arquivo exportado com dados consistentes", "APROVADO"),
        ("CT-10", "Conciliação de Horas no App Mobile", "RF-HOR-001", "Segregar eventos oficiais e certificados externos", "Totais e histórico coerentes (80h / 27%)", "APROVADO"),
        ("CT-11", "Filtragem por Abas de Status", "RF-EVT-003", "Filtrar por Todos, Ativos, Rascunhos, Concluídos", "Filtros rápidos operam com precisão", "APROVADO"),
        ("CT-12", "Encerramento de Sessão (Logout) Seguro", "RF-AUTH-004", "Encerrar sessão web e mobile com confirmação", "Tokens destruídos e redireciona ao Login", "APROVADO")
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
        set_cell_background(cell, "4338CA")
        set_cell_margins(cell, 60, 60, 60, 60)

    for r_idx, row_data in enumerate(test_cases):
        row = ct_table.rows[r_idx + 1]
        bg_col = "FFFFFF" if r_idx % 2 == 0 else "F8FAFC"
        status_color = RGBColor(16, 185, 129) if row_data[5] == "APROVADO" else RGBColor(239, 68, 68)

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
    r_def1_t = p_def1.add_run("Defeito Detectado: DEF-01 — Ausência de limite de caracteres no Título do Evento causando colapso estrutural da tabela 'Meus Eventos'")
    r_def1_t.font.bold = True
    r_def1_t.font.size = Pt(11)
    r_def1_t.font.color.rgb = RGBColor(220, 38, 38)

    def1_details = [
        ("Casos de Teste:", "CT-04 (Limite de Caracteres) e CT-05 (Integridade da Tabela Meus Eventos)"),
        ("Requisitos Violados:", "RF-EVT-001 (Cadastro de Eventos) e RNF-004 (Usabilidade e Integridade de Interface)"),
        ("Severidade Técnica:", "Alta (Impede acesso a botões vitais de ação) | Prioridade: Alta | Status: Aberto"),
        ("Descrição do Problema:", "O modal de cadastro aceita cadeias indefinidas de caracteres no campo de título. Na tabela 'Meus Eventos', a string longa contínua não sofre truncamento, expandindo a célula horizontalmente e empurrando completamente para fora do viewport as colunas de Inscritos, Presentes, Carga, Status e Ações."),
        ("Ação Corretiva Exigida:", "Adicionar maxLength='100' no campo de formulário, aplicar max-w-sm truncate no CSS da tabela e validar restrição de 100 caracteres no backend.")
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

    # Insert DEF-01 images
    p_img1_lbl = doc.add_paragraph()
    p_img1_lbl.paragraph_format.left_indent = Inches(0.2)
    p_img1_lbl.paragraph_format.space_after = Pt(2)
    r_lbl1 = p_img1_lbl.add_run("Evidências Fotográficas do Defeito DEF-01:")
    r_lbl1.font.bold = True
    r_lbl1.font.size = Pt(9)

    img1_path = os.path.join(EVIDENCIAS_DIR, "DEF01_cadastro_titulo_sem_limite_modal.png")
    img2_path = os.path.join(EVIDENCIAS_DIR, "DEF01_quebra_layout_tabela_colunas_sumiram.png")
    if os.path.exists(img1_path) and os.path.exists(img2_path):
        p_imgs = doc.add_paragraph()
        p_imgs.paragraph_format.left_indent = Inches(0.2)
        p_imgs.paragraph_format.space_after = Pt(4)
        doc.add_picture(img1_path, width=Inches(3.2))
        p_cap1 = doc.add_paragraph()
        p_cap1.paragraph_format.left_indent = Inches(0.2)
        p_cap1.paragraph_format.space_after = Pt(4)
        r_cap1 = p_cap1.add_run("Figura 1: Modal 'Novo Evento' aceitando sequência extensa sem limite de caracteres.")
        r_cap1.font.italic = True
        r_cap1.font.size = Pt(8)
        r_cap1.font.color.rgb = COLOR_MUTED

        doc.add_picture(img2_path, width=Inches(5.5))
        p_cap2 = doc.add_paragraph()
        p_cap2.paragraph_format.left_indent = Inches(0.2)
        p_cap2.paragraph_format.space_after = Pt(8)
        r_cap2 = p_cap2.add_run("Figura 2: Tabela 'Meus Eventos' com 5 colunas operacionais suprimidas pelo título contínuo.")
        r_cap2.font.italic = True
        r_cap2.font.size = Pt(8)
        r_cap2.font.color.rgb = COLOR_MUTED

    # DEF-02
    p_def2 = doc.add_paragraph()
    r_def2_t = p_def2.add_run("Defeito Detectado: DEF-02 — Transição arbitrária de ciclo de vida permitindo marcar evento com data futura como 'Concluído'")
    r_def2_t.font.bold = True
    r_def2_t.font.size = Pt(11)
    r_def2_t.font.color.rgb = RGBColor(220, 38, 38)

    def2_details = [
        ("Caso de Teste:", "CT-06 (Consistência de Status em Evento Futuro)"),
        ("Requisitos Violados:", "RF-EVT-003 (Ciclo de Vida de Eventos) e RNF-005 (Integridade Lógica e Cronológica)"),
        ("Severidade Técnica:", "Média (Violação de regra de negócio temporal) | Prioridade: Alta | Status: Aberto"),
        ("Descrição do Problema:", "O sistema permite marcar arbitrariamente como 'Concluído' um evento com data programada para o futuro (ex.: 09/11/2026, testado em 04/11/2026). Isso antecipa artificialmente o fechamento da chamada e a liberação indevida de horas."),
        ("Ação Corretiva Exigida:", "Bloquear a transição no backend quando now() < event.end_datetime e desabilitar a ação no frontend para eventos ativos com horário futuro.")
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

    img3_path = os.path.join(EVIDENCIAS_DIR, "DEF02_evento_futuro_marcado_como_concluido.png")
    if os.path.exists(img3_path):
        doc.add_picture(img3_path, width=Inches(5.5))
        p_cap3 = doc.add_paragraph()
        p_cap3.paragraph_format.left_indent = Inches(0.2)
        p_cap3.paragraph_format.space_after = Pt(8)
        r_cap3 = p_cap3.add_run("Figura 3: Evento agendado para 09/11/2026 marcado prematuramente como Concluído em 04/11/2026.")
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
        "Métricas da 3ª Bateria: 12 Casos de Teste Executados | 10 Aprovados (83,3%) | 2 Reprovados (16,7%).\n"
        "Parecer Técnico: O sistema EventCampus v3.0 apresentou robustez nas rotinas numéricas de vagas e conciliação mobile de horas. "
        "A homologação requer a implementação do limite de caracteres e contenção de layout (DEF-01) e a validação temporal na máquina de estados (DEF-02), "
        "garantindo a segurança e confiabilidade do ecossistema acadêmico."
    )

    doc.save(DOCX_PATH)
    print(f"Generated {DOCX_PATH}")

def create_pdf():
    img_def1_modal = img_to_b64("DEF01_cadastro_titulo_sem_limite_modal.png")
    img_def1_tabela = img_to_b64("DEF01_quebra_layout_tabela_colunas_sumiram.png")
    img_def2_futuro = img_to_b64("DEF02_evento_futuro_marcado_como_concluido.png")

    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>3ª Bateria de Testes — EventCampus v3.0</title>
    <style>
        @page {{
            size: A4;
            margin: 10mm 12mm 10mm 12mm;
            @top-right {{
                content: "3ª Bateria de Testes — EventCampus v3.0";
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
            line-height: 1.38;
            font-size: 8.8pt;
        }}

        .header-container {{
            text-align: center;
            border-bottom: 2.5px solid #4f46e5;
            padding-bottom: 5px;
            margin-bottom: 7px;
        }}

        .main-title {{
            font-size: 16pt;
            font-weight: 800;
            color: #4338ca;
            margin: 0 0 2px 0;
            letter-spacing: -0.5px;
        }}

        .sub-title {{
            font-size: 9.2pt;
            font-weight: 600;
            color: #4f46e5;
            margin: 0;
            line-height: 1.3;
        }}

        .meta-table {{
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 7px;
            border: 1px solid #e2e8f0;
            border-radius: 4px;
            overflow: hidden;
        }}

        .meta-table td {{
            padding: 3px 7px;
            font-size: 8pt;
            border-bottom: 1px solid #f1f5f9;
        }}

        .meta-label {{
            font-weight: bold;
            color: #4338ca;
            width: 25%;
            background-color: #f5f3ff;
            border-right: 1px solid #e2e8f0;
        }}

        .meta-val {{
            color: #334155;
            background-color: #ffffff;
        }}

        h2 {{
            color: #4338ca;
            font-size: 10.5pt;
            border-left: 3.5px solid #4f46e5;
            padding-left: 6px;
            margin: 5px 0 3px 0;
            text-transform: uppercase;
            letter-spacing: 0.3px;
        }}

        p {{
            margin: 0 0 5px 0;
            text-align: justify;
        }}

        .stats-grid {{
            width: 100%;
            border-collapse: collapse;
            margin: 6px 0 8px 0;
        }}

        .stats-box {{
            text-align: center;
            padding: 5px 4px;
            border-radius: 5px;
            border: 1px solid #e2e8f0;
        }}

        .stat-num {{
            font-size: 13pt;
            font-weight: 800;
            line-height: 1.1;
        }}

        .stat-desc {{
            font-size: 7.2pt;
            text-transform: uppercase;
            font-weight: bold;
            color: #64748b;
        }}

        .table-data {{
            width: 100%;
            border-collapse: collapse;
            font-size: 7.7pt;
            margin-bottom: 8px;
            page-break-inside: auto;
        }}

        .table-data th {{
            background-color: #4338ca;
            color: #ffffff;
            font-weight: bold;
            padding: 4px 5px;
            text-align: left;
            border: 1px solid #3730a3;
        }}

        .table-data td {{
            padding: 3px 5px;
            border: 1px solid #e2e8f0;
            vertical-align: middle;
        }}

        .table-data tr:nth-child(even) {{
            background-color: #f8fafc;
        }}

        .badge {{
            display: inline-block;
            padding: 1.5px 5px;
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
            border: 1.5px solid #fca5a5;
            border-left: 4px solid #ef4444;
            background-color: #fffaf0;
            padding: 4px 7px;
            border-radius: 4px;
            margin-bottom: 5px;
            page-break-inside: avoid;
        }}

        .defect-title {{
            font-size: 9.2pt;
            font-weight: bold;
            color: #991b1b;
            margin-bottom: 3px;
        }}

        .defect-meta {{
            font-size: 7.7pt;
            color: #7f1d1d;
            margin-bottom: 4px;
            background-color: #fef2f2;
            padding: 2.5px 5px;
            border-radius: 3px;
            border: 1px solid #fee2e2;
        }}

        .evidence-table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 4px;
        }}

        .evidence-table td {{
            padding: 2px 4px;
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
            font-size: 6.8pt;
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

    <div class="header-container">
        <h1 class="main-title">Bateria de Testes de Software — PDS</h1>
        <div class="sub-title">3ª Bateria de Testes: Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)<br>Versão 3.0 — Avaliação e Homologação do Sistema EventCampus</div>
    </div>

    <table class="meta-table">
        <tr>
            <td class="meta-label">Projeto Avaliado:</td>
            <td class="meta-val"><strong>EventCampus</strong>: Gestão de Eventos Acadêmicos, Presença via QR Code e Certificados</td>
        </tr>
        <tr>
            <td class="meta-label">Ambiente Avaliado:</td>
            <td class="meta-val">Painel Web (<code>https://eventcampus-web.onrender.com/</code>) e App Mobile Android (APK v1.0.1)</td>
        </tr>
        <tr>
            <td class="meta-label">Autores do Sistema:</td>
            <td class="meta-val">Nathalia Lima e equipe EventCampus (Relatório de Retestes: Samuel Moraes, Kauê Felipe e Köhler Nunes)</td>
        </tr>
        <tr>
            <td class="meta-label">Responsável Técnico:</td>
            <td class="meta-val"><strong>Gustavo de Almeida Sousa</strong> — Prática em Desenvolvimento de Software (UNIFAN)</td>
        </tr>
        <tr>
            <td class="meta-label">Data de Execução & Versão:</td>
            <td class="meta-val">04 de novembro de 2026 — <strong>Versão 3.0 (Terceira Bateria)</strong></td>
        </tr>
    </table>

    <h2>1. Apresentação e Objetivos</h2>
    <p>
        Este documento formaliza a execução e os resultados obtidos na <strong>3ª Bateria de Testes de Software do sistema EventCampus (Versão 3.0)</strong>, em estrito cumprimento às instruções normativas do <strong>Bloco 3</strong> e <strong>Bloco 4</strong> da disciplina de PDS (UNIFAN / Profª Dianne Dias Silva).
        O escopo contemplou a auditoria dos retestes executados pelos desenvolvedores (bloqueio de vagas decimais/zero e exportação CSV), testes de robustez e sanitização de entrada nos formulários, validação da máquina de estados do ciclo de vida dos eventos e integridade visual responsiva em produção.
    </p>

    <table class="stats-grid">
        <tr>
            <td width="25%" style="padding-right: 4px;">
                <div class="stats-box" style="background-color: #f5f3ff; border-color: #ddd6fe;">
                    <div class="stat-num" style="color: #4338ca;">12</div>
                    <div class="stat-desc">Casos Avaliados</div>
                </div>
            </td>
            <td width="25%" style="padding: 0 4px;">
                <div class="stats-box" style="background-color: #ecfdf5; border-color: #a7f3d0;">
                    <div class="stat-num" style="color: #065f46;">10</div>
                    <div class="stat-desc">Aprovados (83,3%)</div>
                </div>
            </td>
            <td width="25%" style="padding: 0 4px;">
                <div class="stats-box" style="background-color: #fef2f2; border-color: #fecaca;">
                    <div class="stat-num" style="color: #991b1b;">2</div>
                    <div class="stat-desc">Reprovados (16,7%)</div>
                </div>
            </td>
            <td width="25%" style="padding-left: 4px;">
                <div class="stats-box" style="background-color: #eef2ff; border-color: #c7d2fe;">
                    <div class="stat-num" style="color: #3730a3;">83,3%</div>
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
                <th width="23%">Cenário de Teste</th>
                <th width="10%">Requisito</th>
                <th width="26%">Resultado Esperado</th>
                <th width="23%">Resultado Obtido</th>
                <th width="11%" style="text-align: center;">Status</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>CT-01</strong></td>
                <td>Projeção do QR Code e Avisos Mobile</td>
                <td>RF-EVT-004</td>
                <td>Projeção do QR Code com orientação de leitura mobile.</td>
                <td>Aviso de leitura exclusiva pelo app e projeção operantes.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-02</strong></td>
                <td>Rejeição de Vagas Decimais (Reteste D01)</td>
                <td>RF-EVT-001</td>
                <td>Rejeitar vagas fracionárias (ex.: 1.5) no cadastro/edição.</td>
                <td>Bloqueia e alerta que vagas deve ser número inteiro.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-03</strong></td>
                <td>Rejeição de Limite Zero de Vagas</td>
                <td>RF-EVT-002</td>
                <td>Impedir salvar evento com 0 ou vagas negativas.</td>
                <td>Validação bloqueia: "Vagas deve ser maior que zero".</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-04</strong></td>
                <td>Limite de Caracteres no Título do Evento</td>
                <td>RF-EVT-001</td>
                <td>Restringir tamanho de entrada no campo (ex.: maxLength=100).</td>
                <td>Aceita sequência indefinida sem corte ou bloqueio.</td>
                <td style="text-align: center;"><span class="badge badge-reproved">REPROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-05</strong></td>
                <td>Integridade da Tabela Meus Eventos</td>
                <td>RNF-004</td>
                <td>Tratar títulos extensos preservando colunas da listagem.</td>
                <td>Título contínuo empurra e oculta 5 colunas vitais da tabela.</td>
                <td style="text-align: center;"><span class="badge badge-reproved">REPROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-06</strong></td>
                <td>Consistência de Status em Evento Futuro</td>
                <td>RF-EVT-003</td>
                <td>Bloquear conclusão de evento com data/hora futura.</td>
                <td>Permite concluir evento antes da data/hora de ocorrência.</td>
                <td style="text-align: center;"><span class="badge badge-reproved">REPROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-07</strong></td>
                <td>Consistência Temporal Início/Término</td>
                <td>RF-EVT-001</td>
                <td>Impedir carga horária superior à duração do evento.</td>
                <td>Sistema alerta: "Carga horária não pode ser maior que duração".</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-08</strong></td>
                <td>Restauração de Vagas no Cancelamento</td>
                <td>RF-INS-001</td>
                <td>Devolver vaga automaticamente ao cancelar inscrição mobile.</td>
                <td>Vaga restaurada imediatamente no detalhe e painel web.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-09</strong></td>
                <td>Exportação de Presença em CSV (Reteste O05)</td>
                <td>RF-ADM-003</td>
                <td>Gerar CSV com lista de presença e dados acadêmicos.</td>
                <td>Arquivo CSV gerado com separador ponto e vírgula e totais.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-10</strong></td>
                <td>Conciliação de Horas no App Mobile</td>
                <td>RF-HOR-001</td>
                <td>Segregar horas de eventos oficiais e comprovantes externos.</td>
                <td>Barra de progresso e histórico calculados corretamente.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-11</strong></td>
                <td>Filtragem Rápida por Abas de Status</td>
                <td>RF-EVT-003</td>
                <td>Filtrar por Todos, Ativos, Rascunhos, Concluídos, Encerrados.</td>
                <td>Grid e contadores numéricos atualizados instantaneamente.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-12</strong></td>
                <td>Encerramento Seguro de Sessão (Logout)</td>
                <td>RF-AUTH-004</td>
                <td>Encerrar sessão web e mobile com destruição de tokens.</td>
                <td>Logout executado com sucesso com redirecionamento ao Login.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
        </tbody>
    </table>

    <div class="page-break"></div>

    <h2>3. Bloco 4: Registro e Classificação de Defeitos</h2>
    <p>A seguir, formalizam-se os <strong>2 defeitos detectados e comprovados visualmente</strong> na versão 3.0:</p>

    <!-- DEF-01 -->
    <div class="defect-box">
        <div class="defect-title">Defeito Detectado: DEF-01 — Ausência de limite de caracteres no Título do Evento causando colapso estrutural da tabela "Meus Eventos"</div>
        <div class="defect-meta">
            <strong>Casos de Teste:</strong> CT-04 (Limite de Entrada) e CT-05 (Integridade da Tabela) | 
            <strong>Requisitos Violados:</strong> RF-EVT-001 e RNF-004 | 
            <strong>Severidade:</strong> Alta | 
            <strong>Prioridade:</strong> Alta | 
            <strong>Status:</strong> Aberto
        </div>
        <p style="font-size: 7.9pt; margin-bottom: 3px;">
            <strong>Passos para Reprodução:</strong> No Painel Web, acionar "+ Novo Evento". No campo <em>"Título do evento *"</em>, inserir cadeia extensa contínua sem espaços (> 100 caracteres). Preencher campos obrigatórios válidos e clicar em "Salvar evento". Acessar a listagem "Meus Eventos".<br>
            <strong>Resultado Esperado:</strong> O input deve conter <code>maxLength="100"</code> e a célula da tabela deve aplicar classes de truncamento (<code>truncate</code> / <code>max-w-sm</code>), mantendo a grade intacta.<br>
            <strong>Resultado Obtido:</strong> O formulário aceita a string indefinida. Na listagem, o texto contínuo expande horizontalmente a linha, <strong>empurrando e ocultando 5 colunas vitais</strong> (<em>Inscritos/Vagas</em>, <em>Presentes</em>, <em>Carga</em>, <em>Status</em> e <em>Ações</em>), bloqueando a gestão do evento.
        </p>

        <table class="evidence-table">
            <tr>
                <td width="38%">
                    <img src="{img_def1_modal}" class="evidence-img" style="max-height: 108px; max-width: 95%;">
                    <div class="evidence-caption">Figura 1: Modal "Novo Evento" sem restrição de caracteres no título.</div>
                </td>
                <td width="62%">
                    <img src="{img_def1_tabela}" class="evidence-img" style="max-height: 108px; max-width: 95%;">
                    <div class="evidence-caption">Figura 2: Tabela com 5 colunas suprimidas pelo título contínuo extenso.</div>
                </td>
            </tr>
        </table>
        <p style="font-size: 7.6pt; margin: 3px 0 0 0; color: #4338ca;">
            <strong>Ação Corretiva:</strong> Definir <code>maxLength="100"</code> no input React, adicionar <code>max-w-sm truncate break-words</code> na célula da tabela e validar restrição de 100 caracteres no backend.
        </p>
    </div>

    <!-- DEF-02 -->
    <div class="defect-box" style="border-left-color: #d97706; background-color: #fffbeb; border-color: #fde68a;">
        <div class="defect-title" style="color: #92400e;">Defeito Detectado: DEF-02 — Transição arbitrária de ciclo de vida permitindo marcar evento futuro como "Concluído"</div>
        <div class="defect-meta" style="color: #78350f; background-color: #fef3c7; border-color: #fde68a;">
            <strong>Caso de Teste:</strong> CT-06 (Consistência de Status em Evento Futuro) | 
            <strong>Requisitos Violados:</strong> RF-EVT-003 (Ciclo de Vida) e RNF-005 (Integridade Lógica) | 
            <strong>Severidade:</strong> Média | 
            <strong>Prioridade:</strong> Alta | 
            <strong>Status:</strong> Aberto
        </div>
        <p style="font-size: 7.9pt; margin-bottom: 3px;">
            <strong>Passos para Reprodução:</strong> No Painel Web, localizar evento com data programada para o futuro (ex.: "Carreira e Mercado de TI", agendado para 09/11/2026, 19:00–21:00). Na data atual (04/11/2026), acessar as ações do evento e marcar como "Concluído".<br>
            <strong>Resultado Esperado:</strong> A transição para o estado "Concluído" deve ser impedida para eventos futuros (<code>now() &lt; event.end_datetime</code>), devendo permanecer estritamente como "Ativo" ou permitir "Cancelar".<br>
            <strong>Resultado Obtido:</strong> O sistema alterou o status para "Concluído" 5 dias antes da data real do evento, consolidando artificialmente presenças (2 presentes) e antecipando o encerramento do ciclo acadêmico.
        </p>

        <table class="evidence-table">
            <tr>
                <td width="100%">
                    <img src="{img_def2_futuro}" class="evidence-img" style="max-height: 95px; max-width: 95%;">
                    <div class="evidence-caption">Figura 3: Evento agendado para 09/11/2026 marcado prematuramente como Concluído em 04/11/2026.</div>
                </td>
            </tr>
        </table>
        <p style="font-size: 7.6pt; margin: 3px 0 0 0; color: #4338ca;">
            <strong>Ação Corretiva:</strong> No backend, rejeitar a transição com HTTP 400 se <code>now() &lt; event.end_datetime</code>. No frontend, desabilitar ou ocultar o botão "Concluir" para eventos com data/hora futura.
        </p>
    </div>

    <h2>4. Métricas de Qualidade e Conformidade (ISO/IEC 25010)</h2>
    <table class="table-data" style="margin-bottom: 6px;">
        <thead>
            <tr>
                <th width="30%">Característica</th>
                <th width="15%">Avaliação</th>
                <th width="55%">Parecer Técnico Consolidado</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>Adequação Funcional</strong></td>
                <td><span class="badge badge-approved">Boa</span></td>
                <td>Fluxos principais de criação, inscrições, QR Code e exportação CSV operam com precisão. A transição prematura de status (DEF-02) exige correção na máquina de estados.</td>
            </tr>
            <tr>
                <td><strong>Confiabilidade e Integridade</strong></td>
                <td><span class="badge badge-reproved">Regular</span></td>
                <td>Validações numéricas de vagas foram sanadas com sucesso. A ausência de travas temporais compromete a fidelidade dos registros acadêmicos.</td>
            </tr>
            <tr>
                <td><strong>Usabilidade e Interface</strong></td>
                <td><span class="badge badge-reproved">Regular</span></td>
                <td>A tabela "Meus Eventos" sofre quebra severa quando o título não possui espaços ou limites (DEF-01), ocultando botões de ação e prejudicando a gestão.</td>
            </tr>
            <tr>
                <td><strong>Eficiência de Desempenho</strong></td>
                <td><span class="badge badge-approved">Excelente</span></td>
                <td>Excelente tempo de carregamento no Render e resposta imediata do app mobile Expo nas rotinas de inscrição e conciliação de horas.</td>
            </tr>
        </tbody>
    </table>

    <h2>5. Conclusão e Parecer Técnico</h2>
    <p>
        A <strong>3ª Bateria de Testes de Software do sistema EventCampus</strong> comprovou que a equipe de desenvolvimento corrigiu com êxito as falhas de entrada numérica de vagas (D01) e estruturou de maneira consistente a exportação de frequências e a conciliação móvel. Todavia, os dois defeitos formais registrados (DEF-01 e DEF-02) necessitam de atuação imediata: a sanitização de tamanho de títulos com proteção responsiva da tabela e a trava cronológica na máquina de estados de conclusão de eventos, assegurando a prontidão e confiabilidade para homologação definitiva.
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
