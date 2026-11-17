# -*- coding: utf-8 -*-
"""
Script de Geração dos Relatórios da 5ª Bateria de Testes do EventCampus (v5.0)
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
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_EventCampus_V5.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_EventCampus_V5.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes EventCampus V5.pdf")

# Imagens de evidências
IMG_DEF01 = os.path.join(EVIDENCIAS_DIR, "DEF01_instituicao_invalida_um_digito.png")
IMG_DEF02 = os.path.join(EVIDENCIAS_DIR, "DEF02_certificado_sem_anexo_obrigatorio.png")
IMG_DEF03 = os.path.join(EVIDENCIAS_DIR, "DEF03_evento_concluido_tarja_vermelha_semantica.png")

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

**Sistema Avaliado:** EventCampus: Gestão de Eventos Acadêmicos, Presença via QR Code e Certificados  
**Versão Avaliada:** 1.0.2 (Build Expo 3 / APK Oficial Mobile Android)  
**Ambiente de Teste:** Dispositivo Móvel Android Físico / APK `com.eventcampus.app` (v1.0.2)  
**Data da Execução:** 17 de novembro de 2026  
**Autores do Sistema Avaliado:** Nathalia Lima e Equipe EventCampus  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos EventCampus, Documentação APK Versões (v1.0.2), Relatório da 4ª Bateria e Instrução Normativa PDS Bloco 3 e Bloco 4  

---

## 1. Caracterização do Sistema e Metodologia da 5ª Bateria

O **EventCampus** é um ecossistema multiplataforma acadêmico destinado ao gerenciamento de eventos universitários, controle de inscrições de discentes, validação de presença em tempo real por QR Code dinâmico com geolocalização, além do cômputo e emissão de certificados de horas complementares.

### Objetivos da 5ª Bateria de Testes (Foco Mobile Aluno - APK v1.0.2):
1. **Auditoria de Integridade Cadastral em Certificados Externos (`RNF-005` / `RNF-013`):** Avaliar a consistência do formulário de submissão de certificados externos pelo aluno, inspecionando validação de tamanho mínimo e tipo de dados no campo obrigatório de instituição.
2. **Homologação das Regras de Negócio de Horas Complementares (`RF-CERT-001` / `RF-CERT-002`):** Verificar a obrigatoriedade de anexo de documento comprobatório (PDF ou foto) na submissão de certificados externos para a coordenação acadêmica.
3. **Auditoria de Usabilidade, Semântica de Cores e Heurísticas de Nielsen (`RNF-004`):** Analisar a consistência cromática e de design system na tela de detalhes de eventos acadêmicos concluídos, verificando aderência às convenções visuais universais de status.
4. **Verificação de Navegação Global no Aplicativo Android:** Avaliar a estabilidade e fluidez do APK v1.0.2 nas transições de abas e carregamento do histórico de presenças e horas computadas.

---

## 2. Bloco 3: Especificação e Execução dos Testes

Abaixo apresenta-se o quadro consolidado dos **6 casos de teste** executados no APK oficial v1.0.2:

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-CERT-001<br>RNF-005<br>RNF-013 | 1. Acessar aba Certificados > Novo Certificado.<br>2. Preencher curso "Curso teste".<br>3. Preencher Instituição com apenas o dígito "1".<br>4. Informar carga "1h" e submeter. | O formulário deve rejeitar a submissão, exigindo nome de instituição textual válido com tamanho mínimo (mín. 3 caracteres alfabéticos). | O aplicativo aceitou o dígito isolado "1" no campo obrigatório de Instituição e enviou a solicitação com sucesso para análise. | **Reprovado** | **EC5-DEF01** |
| **CT-02** | RF-CERT-002<br>RNF-005 | 1. No modal "Novo certificado", preencher os dados cadastrais.<br>2. Deixar o campo de anexo vazio.<br>3. Tocar em "Enviar para análise". | O anexo do comprovante (PDF ou imagem com chancela) deve ser estritamente obrigatório para cômputo de horas acadêmicas. | O campo está configurado como "(opcional)" e o sistema enviou solicitação sem anexo, gerando registro vazio para a coordenação. | **Reprovado** | **EC5-DEF02** |
| **CT-03** | RNF-004<br>Heurística #2<br>Heurística #4 | 1. Acessar tela Eventos > selecionar evento finalizado.<br>2. Observar paleta de cores e rótulos de status.<br>3. Comparar com feedback inferior de presença. | Utilizar semântica cromática positiva/neutra (verde suave ou roxo institucional) para eventos concluídos com sucesso e rótulo único. | Exibição de tarja e rótulos em vermelho chamativo ("CONCLUÍDO"), transmitindo a ideia equivocada de evento cancelado ou falho. | **Reprovado** | **EC5-DEF03** |
| **CT-04** | RF-EVT-003<br>RNF-004 | 1. Acessar aba "Eventos" no menu inferior.<br>2. Rolar a lista de eventos acadêmicos disponíveis.<br>3. Visualizar cards com datas, horários e locais. | Renderização fluida da listagem de eventos com cards estruturados, tipografia legível e indicadores visuais. | Lista de eventos renderizada perfeitamente com todas as informações essenciais acessíveis. | **Aprovado** | *Cenário Íntegro* |
| **CT-05** | RF-PRES-001<br>RF-PRES-002 | 1. Acessar detalhes de evento com presença validada.<br>2. Observar barra de confirmação e horas computadas. | Exibir confirmação formal de presença do discente com acréscimo de horas complementares (+20h). | Barra inferior exibe "✔ Presença confirmada · +20h" de forma nítida e integrada. | **Aprovado** | *Cenário Íntegro* |
| **CT-06** | RF-NAV-001<br>RNF-004 | 1. Alternar repetidamente entre as abas inferiores (Início, Eventos, Inscrições, Horas, Certificados, Perfil). | Transições suaves e instantâneas entre módulos sem travamentos, vazamento de memória ou quebra de layout. | Navegação inferior perfeitamente responsiva e estável no APK Android v1.0.2. | **Aprovado** | *Cenário Íntegro* |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (EC5-DEF01)
* **Título:** Ausência de validação sintática e de tamanho mínimo no campo obrigatório "Instituição *" no formulário de Novo Certificado Externo (aceita apenas o caractere numérico "1").
* **Caso de Teste Relacionado:** CT-01
* **Requisitos Violados:** RNF-005 (Integridade de Dados Cadastrais), RNF-013 (Validação e Mensagens Claras para Campos Inválidos) e RF-CERT-001 (Cadastro de Certificados Externos).
* **Ambiente de Ocorrência:** Aplicativo Mobile Android (APK v1.0.2), Módulo Certificados Externos (`Modal Novo Certificado`).
* **Passos para Reprodução:**
  1. No aplicativo mobile EventCampus, tocar na aba **Certificados** no menu de navegação inferior.
  2. Tocar no botão **Enviar novo certificado**.
  3. No modal "Novo certificado", preencher o campo **Nome do curso \*** com `Curso teste`.
  4. No campo obrigatório **Instituição \***, digitar unicamente o dígito numérico `1`.
  5. No campo **Carga horária (h) \***, informar `1`.
  6. Tocar no botão **Enviar para análise**.
* **Resultado Esperado:** O formulário deve validar a consistência cadastral: exigir no mínimo 3 caracteres alfabéticos para o nome da instituição emissora (ex.: *UNIFAN*, *Udemy*, *SENAI*, *Alura*) e bloquear submissões contendo apenas dígitos isolados ou caracteres especiais, apresentando mensagem descritiva de erro abaixo do campo.
* **Resultado Obtido:** O aplicativo aceitou o dígito isolado `"1"` como nome válido de instituição de ensino, submetendo o registro sem nenhum bloqueio ou aviso impeditivo.
* **Evidência do Defeito:**
  * `evidencias/DEF01_instituicao_invalida_um_digito.png`
* **Severidade:** **Média** (Falha de validação que permite inserção de lixo cadastral no banco de dados da instituição).
* **Prioridade:** **Alta** (Urgente para resguardar a integridade dos dados acadêmicos).
* **Status:** **Aberto**

---

### 🔴 Defeito 02 (EC5-DEF02)
* **Título:** Violação de regra de negócio acadêmica: Formulário de Certificados Externos permite submissão de horas complementares sem anexo comprobatório (campo definido indevidamente como opcional).
* **Caso de Teste Relacionado:** CT-02
* **Requisitos Violados:** RF-CERT-002 (Regra de Negócio de Validação de Certificados Externos), RNF-005 (Integridade e Auditoria de Registros Acadêmicos) e Diretrizes Institucionais de Horas Complementares.
* **Ambiente de Ocorrência:** Aplicativo Mobile Android (APK v1.0.2), Tela de Certificados Enviados.
* **Passos para Reprodução:**
  1. Acessar a tela de envio de novo certificado no aplicativo mobile.
  2. Preencher os campos de texto do curso e carga horária.
  3. Manter o campo **Arquivo do certificado (PDF ou foto, opcional)** totalmente vazio, sem selecionar nenhum arquivo.
  4. Tocar em **Enviar para análise**.
  5. Acessar a aba **Enviados** na listagem de Certificados Externos.
  6. Observar o card recém-criado na fila de análise da coordenação.
* **Resultado Esperado:** A submissão de certificados externos para cômputo de horas complementares universitárias deve exigir **obrigatoriamente** o anexo do comprovante formal (arquivo em PDF ou imagem com assinatura/chancela da instituição emissora). Sem o documento anexo, a submissão deve ser bloqueada.
* **Resultado Obtido:** O aplicativo define o upload de arquivo como `(opcional)` e permite a submissão sem nenhum anexo. Na aba "Enviados", o registro entra imediatamente no status *"Em análise"* (`Curso teste · 1 · 1h · 17/11/2026`), gerando um pedido fantasma na fila da coordenação que não possui documento para ser auditado ou validado.
* **Evidência do Defeito:**
  * `evidencias/DEF02_certificado_sem_anexo_obrigatorio.png`
* **Severidade:** **Alta** (Compromete o processo de negócio de validação de horas complementares da instituição de ensino).
* **Prioridade:** **Alta** (Correção imediata na camada de validação e interface do formulário).
* **Status:** **Aberto**

---

### 🔴 Defeito 03 (EC5-DEF03)
* **Título:** Quebra de semântica visual e inconsistência de Design System (`RNF-004`): Evento concluído com êxito exibido em tarja e textos vermelhos, induzindo o aluno a crer que foi cancelado.
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RNF-004 (Usabilidade, Consistência Visual e Padrões de Interface), Heurística de Nielsen #2 (Correspondência entre o Sistema e o Mundo Real) e Heurística de Nielsen #4 (Consistência e Padrões).
* **Ambiente de Ocorrência:** Aplicativo Mobile Android (APK v1.0.2), Tela de Detalhes do Evento (`Semana de Engenharia de Software`).
* **Passos para Reprodução:**
  1. No aplicativo mobile, navegar até a aba **Eventos**.
  2. Localizar e abrir os detalhes de um evento cujo ciclo já tenha sido encerrado (ex.: `Semana de Engenharia de Software`, realizado em 10/09/2026).
  3. Observar a paleta de cores aplicada ao cabeçalho superior e aos rótulos de status.
  4. Analisar o contraste cognitivo entre o cabeçalho superior e a barra de confirmação de presença no rodapé.
* **Resultado Esperado:** O status de evento concluído deve adotar convenções universais de semântica cromática: tonalidades neutras (cinza escuro, azul suave ou roxo institucional do app) ou verde suave indicando finalização bem-sucedida. O status deve ser apresentado de forma unificada e limpa.
* **Resultado Obtido:** O aplicativo renderiza uma faixa de destaque superior em **vermelho chamativo** com o texto em caixa alta **`CONCLUÍDO`**, acompanhada de texto em vermelho no campo de vagas (`Evento concluído`) e uma tag redundante em lilás (`Concluído`). No rodapé, a presença do aluno é exibida em verde (`✔ Presença confirmada · +20h`), criando um conflito cognitivo grave onde o topo aparenta um cancelamento ou erro crítico e o rodapé indica sucesso.
* **Evidência do Defeito:**
  * `evidencias/DEF03_evento_concluido_tarja_vermelha_semantica.png`
* **Severidade:** **Média** (Quebra de consistência e padrão visual que prejudica a experiência e interpretação do usuário discente).
* **Prioridade:** **Média** (Ajuste visual de Design System e harmonização de estados).
* **Status:** **Aberto**

---

## 4. Quadro Resumo e Métricas da 5ª Bateria

* **Total de Casos de Teste Executados:** 6 cenários formais mapeados
* **Casos Aprovados:** 3 casos homologados (50,0%)
* **Casos Reprovados:** 3 defeitos formais registrados (50,0%)
* **Casos Bloqueados:** 0 casos bloqueados (0,0%)
* **Severidade dos Defeitos:** 1 Alta (33,3%), 2 Médias (66,7%)
* **Prioridade de Correção:** 2 Altas (66,7%), 1 Média (33,3%)

---

## 5. Recomendações Técnicas de Engenharia de Software

1. **Validação de Formulários Mobile (Zod / Yup / React Hook Form):**
   * No esquema de validação do formulário de certificados, definir o campo `instituicao` com `.min(3, "Nome da instituição deve ter no mínimo 3 caracteres")` e regex `.regex(/^[A-Za-zÀ-ÖØ-öø-ÿ0-9\s\.\-]+$/, "Informe um nome válido")`.
   * Alterar o campo `arquivo` para `.nonempty("O anexo do comprovante é obrigatório para análise")`, bloqueando submissões sem arquivo selecionado.
2. **Harmonização do Design System e Semântica de Cores:**
   * Reservar a cor vermelha (`#EF4444` / `#DC2626`) estritamente para eventos **Cancelados** ou inscrições rejeitadas.
   * Para eventos **Concluídos**, utilizar badge neutra cinza/roxa (ex.: `bg-slate-100 text-slate-700` ou `bg-purple-100 text-purple-700`) e remover a tripla redundância de rótulos na mesma tela.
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

    # Cores da paleta EventCampus
    COLOR_PRIMARY = RGBColor(67, 56, 202)    # Indigo escuro (#4338CA)
    COLOR_SECONDARY = RGBColor(99, 102, 241) # Indigo médio (#6366F1)
    COLOR_DARK = RGBColor(31, 41, 55)        # Cinza escuro (#1F2937)
    COLOR_RED = RGBColor(185, 28, 28)        # Vermelho defeito (#B91C1C)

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
    run_sub = p_sub.add_run("Sistema Avaliado: EventCampus — Gestão de Eventos Acadêmicos, Presença e Certificados\nAvaliação do Aplicativo Mobile Android (APK Oficial v1.0.2 - Build Expo 3)")
    run_sub.font.name = "Arial"
    run_sub.font.size = Pt(9.5)
    run_sub.font.color.rgb = COLOR_SECONDARY

    # Tabela de Metadados
    meta_table = doc.add_table(rows=4, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Ambiente / Versão:", "Dispositivo Móvel Android Físico / APK v1.0.2 (Build Expo 3)"),
        ("Autores do Sistema:", "Nathalia Lima e Equipe EventCampus"),
        ("Avaliador Técnico:", "Gustavo de Almeida Sousa (8º Período — Engenharia de Software)"),
        ("Orientação / Disciplina:", "Profª. Dianne Dias Silva — Prática em Desenvolvimento de Software (PDS)")
    ]
    for row_idx, (label, val) in enumerate(meta_data):
        row = meta_table.rows[row_idx]
        cell_lbl, cell_val = row.cells[0], row.cells[1]
        cell_lbl.width = Inches(2.0)
        cell_val.width = Inches(5.2)
        set_cell_background(cell_lbl, "EEF2FF")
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
        "O EventCampus é um ecossistema multiplataforma acadêmico destinado à gestão de eventos universitários, "
        "inscrições, chamada por QR Code e controle de certificados de horas complementares. Na 5ª Bateria de Testes, "
        "a avaliação concentrou-se no aplicativo mobile Android oficial (APK v1.0.2 - Build 3), auditando o fluxo de envio "
        "de certificados externos pelo aluno, a consistência de validação de formulários e a conformidade de semântica visual e UI/UX."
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
        set_cell_background(cell, "4338CA")
        set_cell_margins(cell, 60, 60, 80, 80)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(text)
        r.font.name = "Arial"
        r.font.size = Pt(8)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    cases_data = [
        ("CT-01", "RF-CERT-001\nRNF-005\nRNF-013", "Preencher campo obrigatório 'Instituição *' com apenas o caractere '1' no modal Novo certificado.", "Bloquear envio exigindo nome de instituição válido com tamanho mínimo (mín. 3 caracteres).", "Aplicativo aceitou o dígito isolado '1' e enviou a solicitação com sucesso para análise.", "Reprovado (EC5-DEF01)"),
        ("CT-02", "RF-CERT-002\nRNF-005", "Submeter novo certificado mantendo o campo de upload do arquivo totalmente vazio.", "Exigir anexo obrigatório de comprovante formal para validação de horas acadêmicas.", "Campo marcado como opcional; solicitação enviada sem comprovante anexo.", "Reprovado (EC5-DEF02)"),
        ("CT-03", "RNF-004\nHeurísticas\nNielsen #2 e #4", "Acessar detalhes de evento concluído ('Semana de Eng. de Software') no aplicativo.", "Utilizar semântica cromática positiva/neutra (verde/roxo) e rótulo único de status.", "Exibição de tarja e rótulos em vermelho chamativo ('CONCLUÍDO'), sugerindo cancelamento.", "Reprovado (EC5-DEF03)"),
        ("CT-04", "RF-EVT-003\nRNF-004", "Navegar na aba 'Eventos' e consultar cards de eventos com datas, horários e locais.", "Renderização fluida da listagem de eventos com informações acadêmicas completas.", "Lista de eventos renderizada perfeitamente com todas as informações essenciais.", "Aprovado"),
        ("CT-05", "RF-PRES-001\nRF-PRES-002", "Conferir componente de presença validada no rodapé da tela de detalhes do evento.", "Exibir confirmação de presença do aluno com indicação de horas computadas (+20h).", "Barra inferior exibe '✔ Presença confirmada · +20h' de forma nítida e integrada.", "Aprovado"),
        ("CT-06", "RF-NAV-001\nRNF-004", "Alternar entre as abas inferiores (Início, Eventos, Inscrições, Horas, Certificados, Perfil).", "Transições suaves e estáveis sem congelamento ou quebra visual no APK v1.0.2.", "Navegação inferior perfeitamente responsiva e fluida no dispositivo Android.", "Aprovado")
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
    r_d1 = p_d1.add_run("Defeito 01 (EC5-DEF01): Ausência de Validação Sintática e Tamanho Mínimo no Campo Instituição no Envio de Certificado")
    r_d1.font.name = "Arial"
    r_d1.font.size = Pt(11)
    r_d1.font.bold = True
    r_d1.font.color.rgb = COLOR_RED

    d1_items = [
        ("Caso de Teste Relacionado:", "CT-01"),
        ("Requisitos Violados:", "RNF-005 (Integridade de Dados Cadastrais), RNF-013 (Validação de Campos) e RF-CERT-001 (Cadastro de Certificados Externos)."),
        ("Ambiente de Ocorrência:", "Aplicativo Mobile Android (APK v1.0.2), Modal Novo Certificado."),
        ("Passos para Reprodução:", "1. Acessar a aba Certificados no menu inferior.\n2. Tocar no botão 'Enviar novo certificado'.\n3. Preencher 'Nome do curso *' com 'Curso teste'.\n4. No campo obrigatório 'Instituição *', digitar unicamente o dígito numérico '1'.\n5. Informar carga horária '1h' e tocar em 'Enviar para análise'."),
        ("Resultado Esperado:", "O formulário deve exigir nome de instituição textual válido com tamanho mínimo (ao menos 3 caracteres alfabéticos), rejeitando dígitos isolados ou strings espúrias."),
        ("Resultado Obtido:", "O sistema aceitou o dígito numérico isolado '1' sem emitir nenhum aviso de erro, submetendo o cadastro para a fila de análise da coordenação acadêmica."),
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
        doc.add_picture(IMG_DEF01, width=Inches(3.2))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(6)
        r_cap = p_cap.add_run("Figura 1: Evidência EC5-DEF01 — Formulário aceitando Instituição com apenas o dígito '1' e sem anexo.")
        r_cap.font.name = "Arial"
        r_cap.font.size = Pt(7.5)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(107, 114, 128)

    doc.add_page_break()

    # DEF-02
    p_d2 = doc.add_paragraph()
    p_d2.paragraph_format.space_before = Pt(4)
    p_d2.paragraph_format.space_after = Pt(4)
    r_d2 = p_d2.add_run("Defeito 02 (EC5-DEF02): Violação de Regra de Negócio Acadêmica: Submissão de Certificado Externo sem Anexo Comprobatório")
    r_d2.font.name = "Arial"
    r_d2.font.size = Pt(11)
    r_d2.font.bold = True
    r_d2.font.color.rgb = COLOR_RED

    d2_items = [
        ("Caso de Teste Relacionado:", "CT-02"),
        ("Requisitos Violados:", "RF-CERT-002 (Regra de Negócio de Validação de Certificados) e RNF-005 (Integridade e Auditoria de Registros Acadêmicos)."),
        ("Ambiente de Ocorrência:", "Aplicativo Mobile Android (APK v1.0.2), Aba 'Enviados' de Certificados."),
        ("Passos para Reprodução:", "1. Preencher os campos de texto do modal Novo Certificado.\n2. Deixar o campo 'Arquivo do certificado' vazio.\n3. Tocar em 'Enviar para análise'.\n4. Consultar a aba 'Enviados' na tela de Certificados Externos.\n5. Observar o card recém-criado na fila de validação."),
        ("Resultado Esperado:", "O envio de certificado externo deve exigir obrigatoriamente anexo em PDF ou imagem com chancela formal. Sem documento anexo, a submissão deve ser bloqueada."),
        ("Resultado Obtido:", "O formulário trata o anexo como '(opcional)' e envia a solicitação sem comprovante, criando um registro fantasma ('Curso teste · 1 · 1h · 17/11/2026') na fila de análise da coordenação."),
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
        doc.add_picture(IMG_DEF02, width=Inches(3.2))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(6)
        r_cap = p_cap.add_run("Figura 2: Evidência EC5-DEF02 — Certificado submetido para análise sem nenhum anexo comprobatório.")
        r_cap.font.name = "Arial"
        r_cap.font.size = Pt(7.5)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(107, 114, 128)

    doc.add_page_break()

    # DEF-03 + Resumo e Recomendações
    p_d3 = doc.add_paragraph()
    p_d3.paragraph_format.space_before = Pt(2)
    p_d3.paragraph_format.space_after = Pt(2)
    r_d3 = p_d3.add_run("Defeito 03 (EC5-DEF03): Quebra de Semântica Visual: Evento Concluído Renderizado com Tarja e Textos Vermelhos")
    r_d3.font.name = "Arial"
    r_d3.font.size = Pt(10.5)
    r_d3.font.bold = True
    r_d3.font.color.rgb = COLOR_RED

    d3_items = [
        ("Caso Relacionado / Requisitos:", "CT-03 | RNF-004 (Usabilidade) e Heurísticas de Nielsen #2 e #4."),
        ("Ambiente:", "Aplicativo Mobile Android (APK v1.0.2), Detalhes do Evento ('Semana de Eng. de Software')."),
        ("Passos para Reprodução:", "1. Abrir a aba Eventos e selecionar evento realizado (10/09/2026).\n2. Observar a tarja superior e os rótulos de status em vermelho."),
        ("Resultado Esperado:", "Utilizar paleta neutra ou verde indicando conclusão bem-sucedida, sem redundância conflitante de status."),
        ("Resultado Obtido:", "Tarja vermelha chamativa ('CONCLUÍDO') e texto em vermelho no campo vagas ('Evento concluído'), colidindo com a confirmação de presença em verde (+20h)."),
        ("Classificação Técnica:", "Severidade: MÉDIA | Prioridade: MÉDIA | Status: ABERTO")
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
        doc.add_picture(IMG_DEF03, width=Inches(2.5))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(4)
        r_cap = p_cap.add_run("Figura 3: Evidência EC5-DEF03 — Evento concluído exibido em vermelho e redundância de status.")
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
        ("Total de Casos Executados:", "6 cenários mapeados no APK v1.0.2"),
        ("Casos Aprovados / Reprovados:", "3 Aprovados (50,0%) | 3 Reprovados (50,0%)"),
        ("Casos Bloqueados:", "0 casos bloqueados (0%)"),
        ("Severidade dos Defeitos:", "1 Alta (33,3%) | 2 Médias (66,7%)"),
        ("Prioridade de Correção:", "2 Altas (66,7%) | 1 Média (33,3%)")
    ]
    for row_idx, (lbl, val) in enumerate(sum_data):
        row = sum_table.rows[row_idx]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(3.0)
        c1.width = Inches(4.2)
        set_cell_background(c0, "EEF2FF")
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
        "1. Validação Estrita de Certificados: Adicionar validação de tamanho mínimo (mín. 3 caracteres) no campo de Instituição e tornar o upload do comprovante estritamente obrigatório.\n"
        "2. Harmonização Visual: Reservar vermelho exclusivamente para eventos Cancelados e utilizar cores neutras ou verdes para eventos Concluídos."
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
    <title>Relatório de Testes de Software — 5ª Bateria — EventCampus</title>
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
                content: "EventCampus (APK v1.0.2) — 5ª Bateria de Testes | PDS UNIFAN";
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
            background: linear-gradient(135deg, #3730A3 0%, #4338CA 100%);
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
            color: #C7D2FE;
            margin-bottom: 2px;
        }}

        .main-title {{
            font-size: 13.5pt;
            font-weight: bold;
            margin: 0 0 2px 0;
        }}

        .sub-title {{
            font-size: 8.3pt;
            color: #E0E7FF;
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
            background-color: #EEF2FF;
            font-weight: bold;
            color: #4338CA;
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
            color: #4338CA;
            border-bottom: 1.5px solid #4338CA;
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
            background-color: #4338CA;
            color: #FFFFFF;
            padding: 4px 4px;
            font-weight: bold;
            text-align: left;
            border: 1px solid #4338CA;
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
            color: #4338CA;
        }}

        .evidence-img-container {{
            text-align: center;
            margin: 5px 0 3px 0;
        }}

        .evidence-img {{
            max-width: 44%;
            max-height: 240px;
            border: 1px solid #D1D5DB;
            border-radius: 5px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}

        .evidence-img-sm {{
            max-width: 38%;
            max-height: 175px;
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
            background-color: #EEF2FF;
            font-weight: bold;
            color: #4338CA;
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
            <div class="sub-title">Sistema Avaliado: EventCampus — Gestão de Eventos Acadêmicos, Presença e Certificados</div>
        </div>

        <table class="meta-table">
            <tr>
                <td class="meta-lbl">Ambiente de Teste:</td>
                <td class="meta-val">Dispositivo Móvel Android Físico / APK Oficial <code>com.eventcampus.app</code> (v1.0.2 - Build Expo 3)</td>
            </tr>
            <tr>
                <td class="meta-lbl">Autores do Sistema:</td>
                <td class="meta-val">Nathalia Lima e Equipe EventCampus</td>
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
            O <strong>EventCampus</strong> é um ecossistema acadêmico multiplataforma voltado ao controle de eventos universitários, inscrições e cômputo de certificados de horas complementares. A 5ª Bateria de Testes foi conduzida diretamente no aplicativo mobile oficial do aluno (APK v1.0.2), avaliando com rigor as regras de negócio de submissão de certificados externos, consistência cadastral em formulários e aderência às convenções de semântica visual e usabilidade (Heurísticas de Nielsen / RNF-004).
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
                    <td>RF-CERT-001<br>RNF-005<br>RNF-013</td>
                    <td>1. Acessar Certificados > Novo Certificado.<br>2. Preencher Instituição com o dígito "1".<br>3. Submeter formulário.</td>
                    <td>Rejeitar submissão exigindo nome válido de instituição (mín. 3 caracteres alfabéticos).</td>
                    <td>Aplicativo aceitou o dígito "1" e enviou a solicitação para análise com sucesso.</td>
                    <td><span class="badge-failed">Reprovado</span><br><small style="font-size:6.3pt; color:#B91C1C;">EC5-DEF01</small></td>
                </tr>
                <tr>
                    <td><strong>CT-02</strong></td>
                    <td>RF-CERT-002<br>RNF-005</td>
                    <td>1. Preencher campos do modal Novo Certificado.<br>2. Deixar campo de anexo vazio.<br>3. Submeter para análise.</td>
                    <td>Exigir anexo obrigatório de comprovante formal para validação de horas acadêmicas.</td>
                    <td>Campo tratado como opcional; solicitação enviada sem comprovante anexo.</td>
                    <td><span class="badge-failed">Reprovado</span><br><small style="font-size:6.3pt; color:#B91C1C;">EC5-DEF02</small></td>
                </tr>
                <tr>
                    <td><strong>CT-03</strong></td>
                    <td>RNF-004<br>Heurísticas<br>Nielsen #2 e #4</td>
                    <td>1. Acessar detalhes de evento concluído.<br>2. Inspecionar paleta de cores e rótulos de status.</td>
                    <td>Adotar semântica visual positiva/neutra (verde/roxo) para eventos finalizados com êxito.</td>
                    <td>Tarja e rótulos em vermelho ("CONCLUÍDO"), sugerindo evento cancelado ou falho.</td>
                    <td><span class="badge-failed">Reprovado</span><br><small style="font-size:6.3pt; color:#B91C1C;">EC5-DEF03</small></td>
                </tr>
                <tr>
                    <td><strong>CT-04</strong></td>
                    <td>RF-EVT-003<br>RNF-004</td>
                    <td>1. Acessar aba "Eventos" no menu inferior.<br>2. Rolar listagem de eventos disponíveis.</td>
                    <td>Exibir cards estruturados com título, data, horário, local e carga horária.</td>
                    <td>Lista de eventos renderizada perfeitamente com dados completos e ótima fluidez.</td>
                    <td><span class="badge-approved">Aprovado</span></td>
                </tr>
                <tr>
                    <td><strong>CT-05</strong></td>
                    <td>RF-PRES-001<br>RF-PRES-002</td>
                    <td>1. Acessar evento com chamada validada.<br>2. Verificar componente de presença no rodapé.</td>
                    <td>Exibir confirmação formal de presença do discente com horas computadas (+20h).</td>
                    <td>Barra inferior exibe "✔ Presença confirmada · +20h" de forma nítida e integrada.</td>
                    <td><span class="badge-approved">Aprovado</span></td>
                </tr>
                <tr>
                    <td><strong>CT-06</strong></td>
                    <td>RF-NAV-001<br>RNF-004</td>
                    <td>1. Alternar repetidamente entre as 5 abas da barra de navegação inferior no APK v1.0.2.</td>
                    <td>Transições fluidas sem travamento, quebra de layout ou perda de estado no Android.</td>
                    <td>Navegação inferior perfeitamente responsiva e coesa em todo o aplicativo mobile.</td>
                    <td><span class="badge-approved">Aprovado</span></td>
                </tr>
            </tbody>
        </table>
    </div>

    <!-- ==================== PÁGINA 2: DEFEITO 01 ==================== -->
    <div class="page">
        <h2>3. Bloco 4: Registro e Classificação de Defeitos</h2>

        <div class="defect-box">
            <div class="defect-title">🔴 Defeito 01 (EC5-DEF01): Ausência de Validação Sintática e Tamanho Mínimo no Campo Instituição no Envio de Certificado</div>
            <div class="defect-field"><strong>Caso de Teste Relacionado:</strong> CT-01</div>
            <div class="defect-field"><strong>Requisitos Violados:</strong> RNF-005 (Integridade de Dados Cadastrais), RNF-013 (Validação e Mensagens Claras para Campos Inválidos) e RF-CERT-001 (Cadastro de Certificados Externos).</div>
            <div class="defect-field"><strong>Ambiente de Ocorrência:</strong> Aplicativo Mobile Android (APK v1.0.2), Modal Novo Certificado.</div>
            <div class="defect-field"><strong>Passos para Reprodução:</strong><br>
                1. No aplicativo mobile EventCampus, tocar na aba <strong>Certificados</strong> no menu inferior.<br>
                2. Tocar no botão <strong>Enviar novo certificado</strong>.<br>
                3. Preencher o campo <strong>Nome do curso *</strong> com <code>Curso teste</code>.<br>
                4. No campo obrigatório <strong>Instituição *</strong>, digitar unicamente o dígito numérico <code>1</code>.<br>
                5. No campo <strong>Carga horária (h) *</strong>, preencher <code>1</code>.<br>
                6. Tocar em <strong>Enviar para análise</strong>.
            </div>
            <div class="defect-field"><strong>Resultado Esperado:</strong> O formulário deve validar a consistência cadastral: exigir no mínimo 3 caracteres alfabéticos para o nome da instituição emissora (ex.: <em>UNIFAN</em>, <em>Udemy</em>, <em>Alura</em>) e bloquear submissões contendo apenas dígitos isolados ou strings espúrias, exibindo alerta abaixo do campo.</div>
            <div class="defect-field"><strong>Resultado Obtido:</strong> O aplicativo aceitou o dígito isolado <code>"1"</code> como nome válido de instituição de ensino, submetendo o registro sem nenhum bloqueio ou aviso impeditivo.</div>
            <div class="defect-field"><strong>Classificação Técnica:</strong> Severidade: <span style="color:#B91C1C; font-weight:bold;">MÉDIA</span> | Prioridade: <span style="color:#B91C1C; font-weight:bold;">ALTA</span> | Status: <span style="color:#B91C1C; font-weight:bold;">ABERTO</span></div>
        </div>

        <div class="evidence-img-container">
            <img src="{img1_b64}" class="evidence-img" alt="Evidência do Defeito 01">
            <div class="evidence-caption">Figura 1: Evidência EC5-DEF01 — Modal Novo Certificado aceitando Instituição preenchida com apenas o dígito "1".</div>
        </div>
    </div>

    <!-- ==================== PÁGINA 3: DEFEITO 02 ==================== -->
    <div class="page">
        <h2>3. Bloco 4: Registro e Classificação de Defeitos (Continuação)</h2>

        <div class="defect-box">
            <div class="defect-title">🔴 Defeito 02 (EC5-DEF02): Violação de Regra de Negócio Acadêmica: Submissão de Certificado Externo sem Anexo Comprobatório</div>
            <div class="defect-field"><strong>Caso de Teste Relacionado:</strong> CT-02</div>
            <div class="defect-field"><strong>Requisitos Violados:</strong> RF-CERT-002 (Regra de Negócio de Validação de Certificados Externos) e RNF-005 (Integridade e Auditoria de Registros Acadêmicos).</div>
            <div class="defect-field"><strong>Ambiente de Ocorrência:</strong> Aplicativo Mobile Android (APK v1.0.2), Aba 'Enviados' de Certificados.</div>
            <div class="defect-field"><strong>Passos para Reprodução:</strong><br>
                1. Acessar a tela de envio de novo certificado no aplicativo mobile.<br>
                2. Preencher os campos de texto do curso e carga horária.<br>
                3. Manter o campo <strong>Arquivo do certificado (PDF ou foto, opcional)</strong> totalmente vazio.<br>
                4. Tocar em <strong>Enviar para análise</strong>.<br>
                5. Acessar a aba <strong>Enviados</strong> na listagem de Certificados Externos.<br>
                6. Observar o card recém-criado na fila de validação da coordenação.
            </div>
            <div class="defect-field"><strong>Resultado Esperado:</strong> A submissão de certificados externos para cômputo de horas complementares universitárias deve exigir <strong>obrigatoriamente</strong> o anexo do comprovante formal (PDF ou imagem com chancela da instituição). Sem o documento anexo, a submissão deve ser bloqueada.</div>
            <div class="defect-field"><strong>Resultado Obtido:</strong> O aplicativo define o upload de arquivo como <code>(opcional)</code> e permite a submissão sem anexo. Na aba "Enviados", o registro entra imediatamente no status <em>"Em análise"</em> (<code>Curso teste · 1 · 1h · 17/11/2026</code>), gerando um pedido fantasma na fila da coordenação sem documento comprobatório.</div>
            <div class="defect-field"><strong>Classificação Técnica:</strong> Severidade: <span style="color:#B91C1C; font-weight:bold;">ALTA</span> | Prioridade: <span style="color:#B91C1C; font-weight:bold;">ALTA</span> | Status: <span style="color:#B91C1C; font-weight:bold;">ABERTO</span></div>
        </div>

        <div class="evidence-img-container">
            <img src="{img2_b64}" class="evidence-img" alt="Evidência do Defeito 02">
            <div class="evidence-caption">Figura 2: Evidência EC5-DEF02 — Certificado sem anexo inserido na fila de análise ("Curso teste · 1 · 1h · 17/11/2026").</div>
        </div>
    </div>

    <!-- ==================== PÁGINA 4: DEFEITO 03, QUADRO RESUMO E RECOMENDAÇÕES ==================== -->
    <div class="page">
        <h2>3. Bloco 4: Registro e Classificação de Defeitos (Continuação)</h2>

        <div class="defect-box" style="margin-bottom: 4px; padding: 6px 10px;">
            <div class="defect-title" style="font-size: 8.8pt; margin-bottom: 3px;">🔴 Defeito 03 (EC5-DEF03): Quebra de Semântica Visual: Evento Concluído Renderizado com Tarja e Textos Vermelhos</div>
            <div class="defect-field" style="font-size: 7.6pt; margin-bottom: 2px;"><strong>Caso / Requisitos:</strong> CT-03 | RNF-004 (Usabilidade) e Heurísticas de Nielsen #2 e #4 (Padrões e Correspondência com o Mundo Real).</div>
            <div class="defect-field" style="font-size: 7.6pt; margin-bottom: 2px;"><strong>Passos:</strong> 1. Na aba Eventos, abrir detalhes de evento finalizado (ex: <code>Semana de Eng. de Software</code>). 2. Observar paleta de cores do cabeçalho.</div>
            <div class="defect-field" style="font-size: 7.6pt; margin-bottom: 2px;"><strong>Resultado Esperado:</strong> Adotar semântica cromática positiva/neutra (verde suave ou roxo institucional) para eventos concluídos com sucesso e rótulo único de status.</div>
            <div class="defect-field" style="font-size: 7.6pt; margin-bottom: 2px;"><strong>Resultado Obtido:</strong> Tarja vermelha chamativa (<code>CONCLUÍDO</code>) e texto em vermelho no campo vagas (<code>Evento concluído</code>), transmitindo sensação de evento cancelado, colidindo com a confirmação de presença em verde (<code>✔ Presença confirmada · +20h</code>).</div>
            <div class="defect-field" style="font-size: 7.6pt; margin-bottom: 1px;"><strong>Classificação:</strong> Severidade: <span style="color:#B91C1C; font-weight:bold;">MÉDIA</span> | Prioridade: <span style="color:#B91C1C; font-weight:bold;">MÉDIA</span> | Status: <span style="color:#B91C1C; font-weight:bold;">ABERTO</span></div>
        </div>

        <div class="evidence-img-container" style="margin: 3px 0 2px 0;">
            <img src="{img3_b64}" class="evidence-img-sm" alt="Evidência do Defeito 03">
            <div class="evidence-caption" style="font-size: 6.8pt; margin-top: 2px;">Figura 3: Evidência EC5-DEF03 — Tarja vermelha de evento concluído em conflito com presença confirmada em verde.</div>
        </div>

        <h2>4. Quadro Resumo e Métricas da 5ª Bateria</h2>
        <table class="summary-table">
            <tr>
                <td class="summary-label">Total de Casos de Teste Executados:</td>
                <td class="summary-val"><strong>6 cenários formais mapeados no APK v1.0.2</strong></td>
            </tr>
            <tr>
                <td class="summary-label">Casos Aprovados:</td>
                <td class="summary-val"><strong style="color:#4338CA;">3 casos homologados (50,0%)</strong></td>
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
                <td class="summary-val">1 Alta (33,3%) | 2 Médias (66,7%)</td>
            </tr>
            <tr>
                <td class="summary-label">Prioridade de Correção:</td>
                <td class="summary-val"><strong>2 Altas (66,7%) | 1 Média (33,3%)</strong></td>
            </tr>
        </table>

        <h2>5. Recomendações Técnicas de Engenharia de Software</h2>
        <div class="intro-text" style="font-size: 7.6pt; line-height: 1.18; margin-bottom: 0;">
            <strong>1. Validação Estrita de Formulários (Zod / Yup):</strong> No esquema do formulário de certificados, definir o campo <code>instituicao</code> com <code>.min(3, "Mínimo 3 caracteres")</code> e regex alfanumérico. Alterar o campo de upload para obrigatório (<code>.nonempty("Anexo do comprovante é obrigatório")</code>), eliminando pedidos vazios na coordenação.
            <br>
            <strong>2. Harmonização de Semântica Visual no Design System:</strong> Reservar vermelho exclusivamente para eventos Cancelados ou indeferidos. Para eventos Concluídos, aplicar badge neutra (cinza/roxa) ou verde suave e unificar os rótulos de status na interface.
        </div>
    </div>

</body>
</html>
"""
    weasyprint.HTML(string=html_content).write_pdf(PDF_PATH)
    print(f"PDF gerado com WeasyPrint: {PDF_PATH}")

if __name__ == "__main__":
    print("Iniciando compilação dos relatórios da 5ª Bateria de Testes — EventCampus...")
    generate_markdown()
    generate_docx()
    generate_pdf()
    
    # Validação do número de páginas
    reader = pypdf.PdfReader(PDF_PATH)
    print(f"Total de páginas no PDF: {len(reader.pages)}")
    print("Compilação concluída com sucesso!")
