# -*- coding: utf-8 -*-
"""
Script de Geração dos Relatórios da 4ª Bateria de Testes do NomadeRun (v4.0)
Gera os formatos Markdown (.md), Microsoft Word (.docx) e Adobe PDF (.pdf)
Atende com rigor metodológico às instruções da UNIFAN: Bloco 3 (Execução) e Bloco 4 (Defeitos).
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
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_NomadeRun.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_NomadeRun.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes NomadeRun V4.pdf")

# Imagens de evidências
IMG_DEF01 = os.path.join(EVIDENCIAS_DIR, "DEF01_cidade_natal_ficticia_sem_validacao.png")
IMG_DEF02 = os.path.join(EVIDENCIAS_DIR, "DEF02_contato_emergencia_numero_ficticio_19_digitos.png")
IMG_DEF03 = os.path.join(EVIDENCIAS_DIR, "DEF03_detalhe_zona_sem_botao_voltar_fechar.png")


def get_base64_image(image_path):
    if os.path.exists(image_path):
        with open(image_path, "rb") as f:
            encoded = base64.b64encode(f.read()).decode("utf-8")
            return f"data:image/png;base64,{encoded}"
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
    content = r"""# Relatório de Testes de Software — 4ª Bateria (v4.0)

**Sistema Avaliado:** NOMADE RUN — Um Projeto de Gestão e Gamificação de Corridas Urbanas  
**Versão Avaliada:** 4.0 (Quarta Bateria de Testes / Homologação Web & Mobile e Registro de Defeitos)  
**Ambiente de Teste:** Expo Web ([http://localhost:8081](http://localhost:8081)) e Modo Demonstração  
**Credenciais de Acesso Utilizadas:** Conta Demo (`voce.demo` / `corredor.demo@nomaderun.app`) — Facção Neon Striders  
**Data da Execução:** 12 de novembro de 2026  
**Autores do Sistema Avaliado:** Gabryel Gomes Bahmad Camapum e Mateus Augusto De Faria Brito  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos ERS NOMADE RUN v1.0, Relatório Oficial da 4ª Bateria (12/11/2026) e Instrução Normativa PDS Bloco 3 e Bloco 4  

---

## 1. Caracterização do Sistema e Metodologia

O **NOMADE RUN** é uma aplicação voltada à prática esportiva de corrida de rua combinada a uma mecânica gamificada de disputa de território urbano baseado no particionamento espacial hexagonal H3, integrando monitoramento métrico (GPS, ritmo, distância), progressão por níveis, sequências semanais (*streaks*) e recursos comunitários de segurança pessoal (Corrida Segura / SOS).

### Objetivos da 4ª Bateria:
1. **Reverificação de Defeitos Críticos da 3ª Bateria:** Reavaliar a persistência da entrada arbitrária no campo *"Cidade natal"* (`RF-002`, `RN-013`, antigo `DEF-01`) e da ausência de máscara/validação no cadastro de contatos de emergência SOS (`RF-024`, antigo `DEF-02`).
2. **Homologação da Navegabilidade e Usabilidade no Mapa Territorial (`RF-007`, `RNF-010`):** Avaliar a tela de detalhe e disputa de zona (*Parque Flamboyant*) e auditar a existência de controles in-app de fechamento e retorno ao mapa.
3. **Validação dos Fluxos Centrais de Perfil e Gamificação:** Conferir a alternância de unidades de distância (km/mi) e a estabilidade da navegação por abas em modo de demonstração.

---

## 2. Bloco 3: Especificação e Execução dos Testes

Abaixo apresenta-se o quadro consolidado dos **7 casos de teste** executados na versão 4.0:

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-002<br>RN-013 | **Reteste V3 DEF-01:** Na tela `Editar perfil`, preencher o campo `Cidade natal` com o termo fictício `teste` e salvar. | Rejeitar cidades fictícias, validar contra base oficial do IBGE e impedir queima indevida da única troca da temporada. | O sistema aceitou salvar `teste` normalmente sem crítica cadastral, corrompendo o agrupamento do placar entre cidades. | **Reprovado** | **DEF-01** *(Persistente)* |
| **CT-02** | RF-024<br>RNF-004 | **Reteste V3 DEF-02:** Em `Contatos de segurança`, cadastrar contato informando número de 19 dígitos (`1111111111111111111`). | Rejeitar sequências fora do padrão E.164 (máx. 15 dígitos), exigir DDD e aplicar máscara telefônica. | O sistema cadastrou o contato `teste` com `1111111111111111111` sem máscara nem validação de integridade. | **Reprovado** | **DEF-02** *(Persistente)* |
| **CT-03** | RF-007<br>RNF-010 | **Reteste DF01 S4:** No mapa, tocar na zona sob ataque *Parque Flamboyant* e tentar retornar à visualização do mapa. | Fornecer botão in-app explícito de retorno (seta de voltar ou "X" de fechar) para voltar ao mapa. | Tela não possui seta, botão de fechar nem barra inferior; o usuário fica preso, só conseguindo voltar pela seta do navegador. | **Reprovado** | **DEF-03** *(Persistente)* |
| **CT-04** | RF-004<br>RN-007 | Executar corrida simulada (10×) no Parque Flamboyant e acompanhar as métricas em tempo real no painel. | Incrementar tempo, distância e ritmo com fluidez e exibir o traçado no mapa. | Simulação executada com sucesso, calculando métricas e registrando parciais corretamente. | **Aprovado** | — |
| **CT-05** | RF-007 | Inspecionar a renderização de territórios hexagonais H3 e facções dominantes na aba `Mapa`. | Renderizar hexágonos coloridos com identificação de facções e alertas de zonas sob ataque. | Mapa exibe hexágonos H3, zonas ativas e barras de disputa (*Neon Striders* vs *Coyotes*) com precisão visual. | **Aprovado** | — |
| **CT-06** | RF-002 | Na tela `Editar perfil`, alternar a configuração de `Unidade de distância` entre km e milhas. | Salvar preferência de exibição métrica e refletir no perfil do corredor. | Alternância entre Quilômetros (km) e Milhas (mi) funcional e persistida no formulário. | **Aprovado** | — |
| **CT-07** | RF-001 | Navegação entre os módulos principais (`Mapa`, `Arena`, `Clube`, `Você`) em modo demonstração. | Preservar estado da sessão do usuário demo (`voce.demo`) sem erros de rota. | Navegação rápida e íntegra com estado local gerenciado no Zustand. | **Aprovado** | — |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (DEF-01 — Persistente da 3ª Bateria)
* **Título:** Entrada de texto livre sem validação geográfica no campo "Cidade natal" corrompendo o Placar entre Cidades da temporada.
* **Caso de Teste Relacionado:** CT-01
* **Requisitos Violados:** RF-002 (Gestão de Perfil), RN-013 (Placar entre Cidades) e RNF-005 (Integridade e Confiabilidade).
* **Ambiente de Ocorrência:** Painel Web / Mobile — Tela `Editar perfil` (Aba *Você*).
* **Passos para Reprodução:**
  1. Acessar o sistema com a conta demo (`voce.demo`).
  2. Navegar até a aba **Você** e acionar a opção **Editar perfil**.
  3. No campo **Cidade natal**, inserir uma cadeia de texto fictícia arbitrária (ex.: `teste`).
  4. Clicar no botão **Salvar alterações**.
* **Resultado Esperado:** O campo deve integrar componente com validação de municípios oficiais (ex.: base do IBGE com UF obrigatória), rejeitando termos fictícios e impedindo que o corredor queime sua única troca da temporada com um registro inválido.
* **Resultado Obtido:** O formulário aceitou salvar o valor `teste` normalmente. Corredores da mesma região que usem grafias divergentes ou termos inválidos são alocados em cidades separadas no banco, fragmentando o quórum mínimo de 20 corredores exigido pela `RN-013` para pontuar na temporada.
* **Impacto no Sistema:** Comprometimento da integridade do ranking competitivo entre cidades e desperdício irreversível da única troca permitida ao corredor na temporada.
* **Evidência do Defeito:**
  * `evidencias/DEF01_cidade_natal_ficticia_sem_validacao.png`
* **Severidade:** **Média** (Corrupção de regra de negócio em mecânica de gamificação territorial).
* **Prioridade:** **Alta** (Defeito persistente pendente de correção desde a 3ª bateria).
* **Status:** **Aberto** *(Persistente desde V3.0)*

---

### 🔴 Defeito 02 (DEF-02 — Persistente da 3ª Bateria)
* **Título:** Cadastro de contato de emergência (SOS) aceitando sequência arbitrária de 19 dígitos sem DDD, código de país e máscara telefônica.
* **Caso de Teste Relacionado:** CT-02
* **Requisitos Violados:** RF-024 (Módulo de Segurança e SOS), RNF-004 (Validação de Entrada) e RNF-005 (Confiabilidade e Segurança Pessoal).
* **Ambiente de Ocorrência:** Painel Web / Mobile — Módulo `Contatos de segurança` (Corrida Segura).
* **Passos para Reprodução:**
  1. Acessar a tela **Contatos de segurança** a partir do perfil do corredor.
  2. Clicar em **Adicionar contato**.
  3. Preencher o nome `teste` e no campo de telefone inserir uma sequência contínua de 19 dígitos (`1111111111111111111`).
  4. Confirmar a inclusão e inspecionar a listagem de contatos.
* **Resultado Esperado:** O formulário deve exigir formato internacional E.164 ou nacional brasileiro (DDD + 9 dígitos), aplicando máscara telefônica automática e rejeitando números fora dos limites e padrões aceitos pelas operadoras de telefonia.
* **Resultado Obtido:** O sistema persistiu o contato `teste` exibindo o número absurdo `1111111111111111111` sem formatação, ao lado dos contatos demo formatados (`+55 62 90000-0001`).
* **Impacto no Sistema:** Em caso de acionamento real do botão de pânico (SOS) durante a corrida noturna, os serviços de SMS e alerta de emergência falharão imediatamente, anulando a proposta de segurança do módulo Corrida Segura.
* **Evidência do Defeito:**
  * `evidencias/DEF02_contato_emergencia_numero_ficticio_19_digitos.png`
* **Severidade:** **Alta** (Falha funcional em funcionalidade crítica de segurança e integridade física).
* **Prioridade:** **Alta** (Correção urgente em rotinas de emergência).
* **Status:** **Aberto** *(Persistente desde V3.0)*

---

### 🔴 Defeito 03 (DEF-03 — Persistente da 4ª Bateria Oficial)
* **Título:** Tela de detalhe e disputa de zona não oferece controle in-app de navegação (voltar/fechar), retendo o usuário e exigindo o botão nativo do navegador.
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RF-007 (Visualização de Territórios) e RNF-010 (Usabilidade, Navegabilidade e Controle do Usuário).
* **Ambiente de Ocorrência:** Painel Web / Mobile — Tela de Detalhe de Zona (*Parque Flamboyant*).
* **Passos para Reprodução:**
  1. Acessar a aba **Mapa** na aplicação.
  2. Tocar sobre qualquer zona hexagonal em disputa (ex.: *Parque Flamboyant — Dos Neon Striders · sob ataque*).
  3. Observar a tela aberta com os botões `Defender esta zona` e `Ver histórico`.
  4. Procurar controles de navegação para fechar a tela e retornar à navegação livre do mapa.
* **Resultado Esperado:** A interface deve renderizar uma seta de retorno no canto superior esquerdo ou um botão "X" de fechar no canto superior direito, garantindo que o corredor possa regressar ao mapa em qualquer plataforma sem atrito.
* **Resultado Obtido:** A tela oculta o cabeçalho de navegação padrão e a barra inferior de abas. O usuário fica **preso** na tela, sendo forçado a utilizar a seta de voltar nativa do navegador para sair — comportamento inaceitável em um app móvel, onde não há botões de navegador (especialmente em iOS ou APKs em tela cheia).
* **Impacto no Sistema:** Quebra severa do fluxo de usabilidade e navegação básica (3ª Heurística de Nielsen — *Controle do Usuário e Liberdade*).
* **Evidência do Defeito:**
  * `evidencias/DEF03_detalhe_zona_sem_botao_voltar_fechar.png`
* **Severidade:** **Média** (Defeito de arquitetura de navegação móvel).
* **Prioridade:** **Média** (Necessária para garantir paridade e navegabilidade no ecossistema mobile).
* **Status:** **Aberto** *(Persistente desde a 1ª bateria oficial)*

---

## 4. Indicadores de Qualidade e Conformidade (ISTQB & ISO/IEC 25010)

### 4.1 Métricas de Execução da 4ª Bateria
* **Total de Casos de Teste Mapeados e Executados:** 7
* **Casos de Teste Aprovados:** 4 (57,1%) — `CT-04`, `CT-05`, `CT-06`, `CT-07`
* **Casos de Teste Reprovados:** 3 (42,9%) — `CT-01`, `CT-02`, `CT-03`
* **Casos de Teste Bloqueados:** 0 (0,0%)
* **Total de Defeitos Registrados:** 3 (`DEF-01` e `DEF-02` persistentes da V3.0; `DEF-03` confirmado a partir do relatório oficial da V4.0)

### 4.2 Análise Comparativa de Evolução (v3.0 vs v4.0)

| Aspecto Auditado | 3ª Bateria (v3.0) | 4ª Bateria (v4.0) | Parecer Evolutivo |
| :--- | :---: | :---: | :--- |
| **Simulação de Corrida e GPS (10×)** | Aprovado | **Aprovado (CT-04)** | Métricas fluidas e registro correto do percurso no Parque Flamboyant. |
| **Mapa e Territórios Hexagonais H3** | Aprovado | **Aprovado (CT-05)** | Camadas visuais por facção e status de disputa renderizados de forma estável. |
| **Configuração de Unidade (km/mi)** | Aprovado | **Aprovado (CT-06)** | Alternância entre quilômetros e milhas funcional no formulário de perfil. |
| **Validação da Cidade Natal (RN-013)** | Reprovado (DEF-01 V3) | **Reprovado (DEF-01)** | **Não corrigido:** campo segue aceitando texto fictício (`teste`) e queimando troca da temporada. |
| **Validação de Telefone no SOS (RF-024)** | Reprovado (DEF-02 V3) | **Reprovado (DEF-02)** | **Não corrigido:** aceitou contato de 19 dígitos (`1111...`) sem máscara nem validação. |
| **Navegação na Tela de Zona (RNF-010)** | Não auditado em campo | **Reprovado (DEF-03)** | **Confirmado:** tela não possui botão in-app de voltar/fechar, prendendo o usuário. |

### 4.3 Parecer Técnico e Recomendações de Engenharia
O **NOMADE RUN** consolida uma excelente proposta de gamificação esportiva e fluidez visual na simulação de corridas e na plotagem de territórios hexagonais H3. Entretanto, a persistência de defeitos cadastrais elementares (`DEF-01` e `DEF-02`) compromete regras centrais da temporada e a eficácia de segurança do botão SOS, aliando-se a uma deficiência estrutural de navegação na tela de zonas (`DEF-03`).

Recomenda-se à equipe de desenvolvimento:
1. **Sanar DEF-01 (Validação de Cidade Natal):** Substituir o input livre por um seletor *autocomplete* conectado à lista oficial de municípios do IBGE com UF obrigatória, exigindo confirmação explícita antes de travar a troca pela temporada.
2. **Sanar DEF-02 (Máscara e Validação de SOS):** Implementar máscara telefônica e validação estrita com `libphonenumber-js` no formulário de contatos de emergência, bloqueando números fictícios ou fora do padrão internacional.
3. **Sanar DEF-03 (Controles de Navegação em Zonas):** Inserir botão de retorno no cabeçalho da tela de detalhe de zona (`<Ionicons name="arrow-back" />` ou botão flutuante de fechar), garantindo autonomia de navegação in-app independente do navegador.
"""
    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"[OK] Markdown gerado em: {MD_PATH}")


def generate_docx():
    doc = docx.Document()

    for section in doc.sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)

    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Arial'
    normal_style.font.size = Pt(10)
    normal_style.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)

    # Título
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_title = p_title.add_run("Relatório de Testes de Software — 4ª Bateria")
    run_title.font.size = Pt(20)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = p_sub.add_run("Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)\nSistema NOMADE RUN — Versão 4.0")
    run_sub.font.size = Pt(12)
    run_sub.font.bold = True
    run_sub.font.color.rgb = RGBColor(0x25, 0x63, 0xEB)

    # Metadados
    meta_table = doc.add_table(rows=7, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Sistema Avaliado:", "NOMADE RUN — Gestão e Gamificação de Corridas Urbanas"),
        ("Versão / Ambiente:", "4.0 (Expo Web http://localhost:8081 / Modo Demonstração)"),
        ("Credenciais de Teste:", "Conta Demo — voce.demo (Facção Neon Striders)"),
        ("Data da Execução:", "12 de novembro de 2026"),
        ("Autores do Sistema:", "Gabryel Gomes Bahmad Camapum e Mateus Augusto De Faria Brito"),
        ("Avaliador / Autor do Laudo:", "Gustavo de Almeida Sousa (8º Período — Engenharia de Software)"),
        ("Instituição / Disciplina:", "UNIFAN — Prática em Desenvolvimento de Software (Profª. Dianne Dias Silva)")
    ]
    for i, (k, v) in enumerate(meta_data):
        row = meta_table.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.2)
        c1.width = Inches(4.6)
        c0.paragraphs[0].add_run(k).bold = True
        c1.paragraphs[0].add_run(v)
        set_cell_background(c0, "EFF6FF")
        set_cell_background(c1, "F8FAFC")
        set_cell_margins(c0, 50, 50, 100, 100)
        set_cell_margins(c1, 50, 50, 100, 100)

    doc.add_paragraph()

    # 1. INTRODUÇÃO
    h1 = doc.add_paragraph()
    r = h1.add_run("1. INTRODUÇÃO E ESCOPO DA AVALIAÇÃO")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    doc.add_paragraph(
        "Este laudo formaliza os resultados da 4ª Bateria de Testes do sistema NOMADE RUN (Versão 4.0), executada no ambiente web e modo demonstração. "
        "A avaliação concentrou-se na auditoria de retestes dos defeitos da 3ª bateria (validação de cidade natal e cadastro de contatos de emergência SOS), "
        "bem como na verificação dos controles de navegação in-app na tela de disputa de zonas hexagonais (RNF-010) e estabilidade de simulação de corridas."
    )

    # 2. BLOCO 3
    h2 = doc.add_paragraph()
    r = h2.add_run("2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DOS TESTES")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    table_ct = doc.add_table(rows=8, cols=5)
    table_ct.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["ID / Req.", "Cenário de Teste", "Resultado Esperado", "Resultado Obtido", "Status"]
    col_widths = [Inches(1.05), Inches(1.8), Inches(1.75), Inches(1.8), Inches(0.8)]

    for j, h in enumerate(headers):
        cell = table_ct.rows[0].cells[j]
        cell.width = col_widths[j]
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.bold = True
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        set_cell_background(cell, "0F172A")
        set_cell_margins(cell, 60, 60, 80, 80)

    ct_data = [
        ("CT-01\n(RF-002, RN-013)", "Reteste DEF-01: preencher campo 'Cidade natal' com texto fictício ('teste').", "Validar municípios oficiais (IBGE) e impedir queima indevida da troca da temporada.", "Sistema aceitou salvar 'teste' normalmente, fragmentando o placar entre cidades.", "Reprovado"),
        ("CT-02\n(RF-024, RNF-004)", "Reteste DEF-02: cadastrar contato de emergência com 19 dígitos ('1111...').", "Rejeitar números inválidos (E.164), exigir DDD e aplicar máscara telefônica.", "Sistema cadastrou número fictício sem formatação nem validação de integridade.", "Reprovado"),
        ("CT-03\n(RF-007, RNF-010)", "Reteste DF01 S4: navegar para zona 'Parque Flamboyant' e tentar voltar ao mapa.", "Fornecer botão in-app explícito de retorno (seta de voltar ou botão fechar).", "Tela não possui seta nem botão de fechar; usuário fica preso (só sai via browser).", "Reprovado"),
        ("CT-04\n(RF-004, RN-007)", "Execução de corrida simulada no Parque Flamboyant (velocidade 10x).", "Calcular tempo, ritmo e distância proporcionalmente e desenhar percurso.", "Simulação executada com sucesso e métricas sincronizadas em tempo real.", "Aprovado"),
        ("CT-05\n(RF-007)", "Renderização de mapa territorial e hexágonos H3 por facções.", "Exibir limites hexagonais, cores por facção e indicadores de zonas sob ataque.", "Mapa exibe hexágonos H3 e barras de disputa territoriais perfeitamente.", "Aprovado"),
        ("CT-06\n(RF-002)", "Configuração de Unidade de distância no perfil (km vs mi).", "Alternar unidade de exibição e refletir nas métricas do perfil.", "Opção de seleção entre km e mi funcional e persistida no formulário.", "Aprovado"),
        ("CT-07\n(RF-001)", "Navegação entre módulos principais (Mapa, Arena, Clube, Você) em modo demo.", "Preservar contexto do corredor demo (voce.demo) com estabilidade de rotas.", "Navegação fluida e estado gerenciado com estabilidade no Zustand.", "Aprovado"),
    ]

    for i, row_data in enumerate(ct_data):
        row = table_ct.rows[i + 1]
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

    # 3. BLOCO 4
    h3 = doc.add_paragraph()
    r = h3.add_run("3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS DETECTADOS")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    defects = [
        (
            "🔴 Registro de Defeito: DEF-01 (Persistente da 3ª Bateria)",
            [
                ("Título:", "Entrada de texto livre sem validação geográfica no campo 'Cidade natal' corrompendo o Placar entre Cidades da temporada."),
                ("Caso / Requisitos:", "CT-01 — RF-002, RN-013 e RNF-005"),
                ("Passos para Reprodução:", "1. Acessar a tela 'Editar perfil' na aba Você.\n2. No campo 'Cidade natal', digitar o texto fictício 'teste'.\n3. Salvar as alterações e verificar a persistência do valor."),
                ("Resultado Esperado:", "Exigir seleção de município homologado pelo IBGE com UF, bloqueando termos fictícios e protegendo a única troca da temporada."),
                ("Resultado Obtido:", "O formulário aceitou salvar 'teste' normalmente, gerando distorção no agrupamento de corredores da mesma cidade."),
                ("Severidade / Prioridade / Status:", "Severidade: Média | Prioridade: Alta | Status: Aberto (Persistente desde V3.0)")
            ],
            IMG_DEF01,
            "Figura 1: Evidência do Defeito DEF-01 — Tela 'Editar perfil' aceitando texto fictício ('teste') no campo Cidade natal com mensagem de troca única por temporada."
        ),
        (
            "🔴 Registro de Defeito: DEF-02 (Persistente da 3ª Bateria)",
            [
                ("Título:", "Cadastro de contato de emergência (SOS) aceitando sequência arbitrária de 19 dígitos sem DDD, código de país e máscara telefônica."),
                ("Caso / Requisitos:", "CT-02 — RF-024, RNF-004 e RNF-005"),
                ("Passos para Reprodução:", "1. Abrir a tela 'Contatos de segurança'.\n2. Clicar em 'Adicionar contato'.\n3. Inserir nome 'teste' e telefone com 19 dígitos contínuos ('1111111111111111111').\n4. Confirmar e inspecionar a lista de contatos salvos."),
                ("Resultado Esperado:", "Validar formato telefônico estrito (E.164 nacional/internacional), exigir DDD e aplicar máscara automática."),
                ("Resultado Obtido:", "O contato foi salvo com o número absurdo '1111111111111111111' sem validação, inviabilizando disparos reais de socorro."),
                ("Severidade / Prioridade / Status:", "Severidade: Alta | Prioridade: Alta | Status: Aberto (Persistente desde V3.0)")
            ],
            IMG_DEF02,
            "Figura 2: Evidência do Defeito DEF-02 — Lista de contatos de segurança exibindo contato 'teste' cadastrado com número fictício de 19 dígitos sem máscara ou DDD."
        ),
        (
            "🔴 Registro de Defeito: DEF-03 (Persistente da 4ª Bateria Oficial)",
            [
                ("Título:", "Tela de detalhe e disputa de zona não oferece controle in-app de navegação (voltar/fechar), retendo o usuário e exigindo o botão nativo do navegador."),
                ("Caso / Requisitos:", "CT-03 — RF-007 e RNF-010"),
                ("Passos para Reprodução:", "1. Na aba Mapa, tocar na zona 'Parque Flamboyant'.\n2. Observar a tela aberta com os botões 'Defender esta zona' e 'Ver histórico'.\n3. Procurar botões in-app para fechar a tela e voltar ao mapa."),
                ("Resultado Esperado:", "Exibir seta de voltar ou botão 'X' de fechar no topo, garantindo que o corredor regresse ao mapa em qualquer plataforma móvel ou web."),
                ("Resultado Obtido:", "A tela oculta barra de navegação e cabeçalho; não há seta nem 'X'. O usuário fica preso na tela e só consegue retornar usando a seta do navegador (o que quebra em apps móveis/APKs)."),
                ("Severidade / Prioridade / Status:", "Severidade: Média | Prioridade: Média | Status: Aberto (Persistente desde a 1ª bateria oficial)")
            ],
            IMG_DEF03,
            "Figura 3: Evidência do Defeito DEF-03 — Tela de disputa da zona Parque Flamboyant sem botão in-app de retorno ou fechamento, forçando o uso do botão nativo do navegador."
        )
    ]

    for heading, details, img_path, caption in defects:
        p_def = doc.add_paragraph()
        r = p_def.add_run(heading)
        r.bold = True
        r.font.size = Pt(11.5)
        r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

        for label, val in details:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.2)
            p.add_run(label + " ").bold = True
            p.add_run(val)

        if os.path.exists(img_path):
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.add_run().add_picture(img_path, width=Inches(5.8))
            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r_cap = p_cap.add_run(caption)
            r_cap.font.size = Pt(9)
            r_cap.font.italic = True
            r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)
        doc.add_paragraph()

    # 4. MÉTRICAS E RECOMENDAÇÕES
    h4 = doc.add_paragraph()
    r = h4.add_run("4. INDICADORES DE QUALIDADE E PARECER TÉCNICO")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    doc.add_paragraph(
        "Métricas da 4ª Bateria:\n"
        "• Total de Casos de Teste Executados: 7\n"
        "• Casos Aprovados: 4 (57,1%) — CT-04, CT-05, CT-06 e CT-07\n"
        "• Casos Reprovados: 3 (42,9%) — CT-01 (DEF-01), CT-02 (DEF-02) e CT-03 (DEF-03)\n"
        "• Total de Defeitos Registrados: 3 (DEF-01 e DEF-02 persistentes da V3.0; DEF-03 confirmado a partir da V4.0)\n\n"
        "Recomendações de Engenharia de Software:\n"
        "1. Validação de Cidade Natal (DEF-01): Substituir input livre por seletor com municípios oficiais do IBGE e confirmação antes de queimar a troca da temporada.\n"
        "2. Máscara e Validação de SOS (DEF-02): Aplicar máscara telefônica e validação rigorosa (padrão E.164) nos contatos de emergência.\n"
        "3. Controles In-App de Navegação (DEF-03): Adicionar botão explícito de retorno (seta ou 'X') na tela de detalhes de zona, eliminando a dependência do botão do navegador."
    )

    doc.save(DOCX_PATH)
    print(f"[OK] DOCX gerado em: {DOCX_PATH}")


def generate_pdf():
    b64_def01 = get_base64_image(IMG_DEF01)
    b64_def02 = get_base64_image(IMG_DEF02)
    b64_def03 = get_base64_image(IMG_DEF03)

    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Relatório de Testes de Software — 4ª Bateria — NomadeRun</title>
    <style>
        @page {{
            size: A4;
            margin: 12mm 13mm 14mm 13mm;
            @bottom-right {{
                content: "Página " counter(page) " de " counter(pages);
                font-size: 8pt;
                font-family: Arial, sans-serif;
                color: #64748B;
            }}
            @bottom-left {{
                content: "NOMADE RUN v4.0 — 4ª Bateria de Testes (UNIFAN / PDS)";
                font-size: 8pt;
                font-family: Arial, sans-serif;
                color: #64748B;
            }}
        }}

        body {{
            font-family: Arial, Helvetica, sans-serif;
            color: #1E293B;
            line-height: 1.34;
            font-size: 8.6pt;
        }}

        .header-container {{
            text-align: center;
            border-bottom: 2.5px solid #2563EB;
            padding-bottom: 7px;
            margin-bottom: 10px;
        }}

        .main-title {{
            font-size: 15.5pt;
            font-weight: bold;
            color: #0F172A;
            margin: 0;
            text-transform: uppercase;
            letter-spacing: 0.4px;
        }}

        .subtitle {{
            font-size: 10pt;
            color: #2563EB;
            margin: 2px 0 0 0;
            font-weight: bold;
        }}

        .meta-table {{
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 9px;
            font-size: 7.8pt;
        }}

        .meta-table td {{
            padding: 3.5px 6px;
            border: 1px solid #E2E8F0;
        }}

        .meta-label {{
            background-color: #EFF6FF;
            font-weight: bold;
            color: #1E40AF;
            width: 22%;
        }}

        .meta-val {{
            background-color: #F8FAFC;
            color: #334155;
            width: 28%;
        }}

        h2 {{
            font-size: 10.5pt;
            color: #0F172A;
            border-bottom: 1.5px solid #CBD5E1;
            padding-bottom: 2.5px;
            margin-top: 10px;
            margin-bottom: 5px;
            text-transform: uppercase;
        }}

        .cases-table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 7.4pt;
            margin-bottom: 8px;
        }}

        .cases-table th {{
            background-color: #0F172A;
            color: #FFFFFF;
            padding: 5px 5px;
            font-weight: bold;
            text-align: left;
            border: 1px solid #0F172A;
        }}

        .cases-table td {{
            padding: 4px 5px;
            border: 1px solid #E5E7EB;
            vertical-align: top;
        }}

        .cases-table tr:nth-child(even) td {{
            background-color: #F8FAFC;
        }}

        .badge-approved {{
            background-color: #D1FAE5;
            color: #065F46;
            font-weight: bold;
            padding: 2px 6px;
            border-radius: 4px;
            display: inline-block;
            text-align: center;
        }}

        .badge-failed {{
            background-color: #FEE2E2;
            color: #991B1B;
            font-weight: bold;
            padding: 2px 6px;
            border-radius: 4px;
            display: inline-block;
            text-align: center;
        }}

        .defect-card {{
            border: 1.5px solid #F87171;
            border-radius: 6px;
            background-color: #FEF2F2;
            padding: 10px;
            margin-bottom: 12px;
            page-break-inside: avoid;
        }}

        .defect-header {{
            font-size: 10pt;
            font-weight: bold;
            color: #991B1B;
            margin-bottom: 6px;
        }}

        .defect-grid {{
            width: 100%;
            border-collapse: collapse;
            font-size: 8pt;
            background-color: #FFFFFF;
            border: 1px solid #FCA5A5;
        }}

        .defect-grid td {{
            padding: 5px 8px;
            border: 1px solid #FEE2E2;
            vertical-align: top;
        }}

        .defect-label {{
            font-weight: bold;
            color: #7F1D1D;
            width: 24%;
            background-color: #FEF2F2;
        }}

        .evidence-box {{
            text-align: center;
            margin: 8px 0 2px 0;
            background-color: #FFFFFF;
            padding: 6px;
            border-radius: 6px;
            border: 1px solid #E5E7EB;
        }}

        .evidence-img {{
            max-width: 98%;
            max-height: 255px;
            border-radius: 4px;
            border: 1px solid #CBD5E1;
        }}

        .evidence-caption {{
            font-size: 7.5pt;
            color: #475569;
            font-style: italic;
            margin-top: 4px;
        }}

        .summary-box {{
            background-color: #F8FAFC;
            border: 1px solid #E2E8F0;
            border-left: 4px solid #2563EB;
            padding: 8px 12px;
            margin-top: 8px;
            font-size: 8.3pt;
        }}

        .compare-table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 7.8pt;
            margin-top: 8px;
        }}

        .compare-table th {{
            background-color: #1E293B;
            color: #FFFFFF;
            padding: 5px 7px;
            text-align: left;
        }}

        .compare-table td {{
            padding: 4.5px 7px;
            border: 1px solid #E2E8F0;
        }}

        .compare-table tr:nth-child(even) td {{
            background-color: #F8FAFC;
        }}
    </style>
</head>
<body>

    <div class="header-container">
        <h1 class="main-title">Relatório de Testes de Software — 4ª Bateria</h1>
        <div class="subtitle">Bloco 3 (Especificação e Execução) e Bloco 4 (Registro e Classificação de Defeitos)</div>
    </div>

    <table class="meta-table">
        <tr>
            <td class="meta-label">Sistema Avaliado:</td>
            <td class="meta-val"><strong>NOMADE RUN — Gestão e Gamificação</strong></td>
            <td class="meta-label">Versão / Ambiente:</td>
            <td class="meta-val">4.0 (Expo Web http://localhost:8081 / Modo Demo)</td>
        </tr>
        <tr>
            <td class="meta-label">Credenciais Testadas:</td>
            <td class="meta-val"><code>voce.demo</code> (Neon Striders)</td>
            <td class="meta-label">Data da Execução:</td>
            <td class="meta-val">12 de novembro de 2026</td>
        </tr>
        <tr>
            <td class="meta-label">Autores do Sistema:</td>
            <td class="meta-val">Gabryel Gomes Bahmad Camapum e Mateus Augusto De Faria Brito</td>
            <td class="meta-label">Avaliador / Curso:</td>
            <td class="meta-val">Gustavo de Almeida Sousa — PDS / UNIFAN (Profª. Dianne Dias Silva)</td>
        </tr>
    </table>

    <h2>1. Caracterização do Sistema e Metodologia</h2>
    <p>
        O <strong>NOMADE RUN</strong> é uma aplicação de monitoramento de corrida de rua associada a um jogo de conquista e defesa de territórios urbanos divididos em hexágonos espaciais H3, integrando métricas em tempo real, disputas entre facções e ferramentas de segurança pessoal (Corrida Segura / SOS).
    </p>
    <p>
        Na <strong>4ª Bateria de Testes (v4.0)</strong>, os testes executados no modo de demonstração verificaram o saneamento dos apontamentos da 3ª bateria (validação de cidade natal e máscara em contatos de emergência SOS) e auditaram os controles de navegação e retorno na tela de disputa de zonas hexagonais (<code>RNF-010</code>).
    </p>

    <h2>2. Bloco 3: Especificação e Execução dos Testes</h2>
    <table class="cases-table">
        <thead>
            <tr>
                <th style="width: 14%;">ID / Req.</th>
                <th style="width: 24%;">Cenário de Teste / Procedimento</th>
                <th style="width: 26%;">Resultado Esperado</th>
                <th style="width: 26%;">Resultado Obtido</th>
                <th style="width: 10%; text-align: center;">Status</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>CT-01</strong><br><span style="color:#64748B;">RF-002, RN-013</span></td>
                <td><strong>Reteste V3 DEF-01:</strong> Informar termo fictício (<code>teste</code>) no campo <code>Cidade natal</code> e salvar alterações.</td>
                <td>Validar municípios oficiais (IBGE) e impedir perda da única troca permitida na temporada.</td>
                <td>Sistema aceitou salvar <code>teste</code> normalmente sem validação, corrompendo o placar de cidades.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-02</strong><br><span style="color:#64748B;">RF-024, RNF-004</span></td>
                <td><strong>Reteste V3 DEF-02:</strong> Cadastrar contato de emergência informando sequência de 19 dígitos (<code>1111...</code>).</td>
                <td>Rejeitar sequências fora do padrão E.164, exigir DDD e aplicar máscara telefônica.</td>
                <td>Sistema aceitou cadastrar o contato com 19 dígitos sem máscara nem validação.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-03</strong><br><span style="color:#64748B;">RF-007, RNF-010</span></td>
                <td><strong>Reteste DF01 S4:</strong> Tocar na zona <em>Parque Flamboyant</em> e tentar retornar à navegação livre do mapa.</td>
                <td>Disponibilizar botão in-app explícito de retorno (seta de voltar ou botão fechar).</td>
                <td>Tela não possui seta nem botão de fechar; usuário fica preso, saindo apenas via navegador.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-04</strong><br><span style="color:#64748B;">RF-004, RN-007</span></td>
                <td>Executar simulação de corrida (10×) no Parque Flamboyant e conferir métricas de painel.</td>
                <td>Calcular tempo, ritmo e distância proporcionalmente e traçar rota no mapa.</td>
                <td>Simulação fluida e métricas de corrida perfeitamente sincronizadas em tempo real.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-05</strong><br><span style="color:#64748B;">RF-007</span></td>
                <td>Inspecionar renderização territorial em hexágonos H3 e status de zonas na aba <code>Mapa</code>.</td>
                <td>Renderizar limites hexagonais, cores por facção e status de disputa territorial.</td>
                <td>Hexágonos H3 e barras de disputa renderizados com exatidão visual no mapa.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-06</strong><br><span style="color:#64748B;">RF-002</span></td>
                <td>Configurar unidade de distância no formulário de edição de perfil (km vs milhas).</td>
                <td>Alternar entre unidades métricas e persistir a escolha no perfil do corredor.</td>
                <td>Seleção entre Quilômetros (km) e Milhas (mi) funcional e persistida com sucesso.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-07</strong><br><span style="color:#64748B;">RF-001</span></td>
                <td>Navegação entre módulos principais (<code>Mapa</code>, <code>Arena</code>, <code>Clube</code>, <code>Você</code>) em modo demo.</td>
                <td>Preservar estado e perfil do usuário demo (<code>voce.demo</code>) sem quebra de rota.</td>
                <td>Navegação estável e estado local gerenciado com fluidez no Zustand.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
        </tbody>
    </table>

    <div style="page-break-before: always;"></div>

    <h2>3. Bloco 4: Registro e Classificação de Defeitos</h2>

    <!-- DEF-01 -->
    <div class="defect-card">
        <div class="defect-header">🔴 Registro de Defeito: DEF-01 (Persistente da 3ª Bateria)</div>
        <table class="defect-grid">
            <tr>
                <td class="defect-label">Título:</td>
                <td><strong>Entrada de texto livre sem validação geográfica no campo 'Cidade natal' corrompendo o Placar entre Cidades da temporada.</strong></td>
            </tr>
            <tr>
                <td class="defect-label">Caso / Requisitos:</td>
                <td>CT-01 — Requisitos Violados: RF-002, RN-013 e RNF-005</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. Acessar a aplicação com a conta demo (<code>voce.demo</code>).<br>
                    2. Abrir a aba <strong>Você</strong> e clicar em <strong>Editar perfil</strong>.<br>
                    3. No campo <strong>Cidade natal</strong>, digitar a string arbitrária <code>teste</code>.<br>
                    4. Clicar em <strong>Salvar alterações</strong> e observar a persistência do valor.
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>O campo deve dispor de validação ou seletor de municípios oficiais do IBGE com UF, impedindo o salvamento de nomes fictícios para garantir o agrupamento de pontuação da temporada (quórum de 20 corredores).</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>O formulário aceitou salvar <code>teste</code> normalmente. Como a troca só pode ser feita uma vez por temporada, o corredor tem sua pontuação invalidada e perde o direito de pontuar para sua cidade real durante todo o período.</td>
            </tr>
            <tr>
                <td class="defect-label">Classificação Técnica:</td>
                <td><strong>Severidade:</strong> Média &nbsp;|&nbsp; <strong>Prioridade:</strong> Alta &nbsp;|&nbsp; <strong>Status:</strong> Aberto (Persistente)</td>
            </tr>
        </table>
        <div class="evidence-box">
            <img class="evidence-img" src="{b64_def01}" alt="DEF-01 Evidência">
            <div class="evidence-caption">Figura 1: Evidência do Defeito DEF-01 — Tela 'Editar perfil' aceitando texto fictício ('teste') no campo Cidade natal com aviso de troca única por temporada.</div>
        </div>
    </div>

    <div style="page-break-before: always;"></div>

    <!-- DEF-02 -->
    <div class="defect-card">
        <div class="defect-header">🔴 Registro de Defeito: DEF-02 (Persistente da 3ª Bateria)</div>
        <table class="defect-grid">
            <tr>
                <td class="defect-label">Título:</td>
                <td><strong>Cadastro de contato de emergência (SOS) aceitando sequência arbitrária de 19 dígitos sem DDD, código de país e máscara telefônica.</strong></td>
            </tr>
            <tr>
                <td class="defect-label">Caso / Requisitos:</td>
                <td>CT-02 — Requisitos Violados: RF-024, RNF-004 e RNF-005</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. Acessar a tela <strong>Contatos de segurança</strong> no perfil do corredor.<br>
                    2. Acionar a opção <strong>Adicionar contato</strong>.<br>
                    3. Preencher o nome <code>teste</code> e no campo de telefone inserir 19 dígitos (<code>1111111111111111111</code>).<br>
                    4. Salvar e conferir a listagem de contatos.
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>Exigir formato telefônico válido (padrão internacional E.164 ou nacional com DDD), aplicando máscara automática e bloqueando sequências numéricas arbitrárias.</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>O sistema aceitou o número fictício <code>1111111111111111111</code> sem qualquer crítica ou máscara, inviabilizando disparos automáticos de SMS e geolocalização no acionamento do SOS de segurança.</td>
            </tr>
            <tr>
                <td class="defect-label">Classificação Técnica:</td>
                <td><strong>Severidade:</strong> Alta &nbsp;|&nbsp; <strong>Prioridade:</strong> Alta &nbsp;|&nbsp; <strong>Status:</strong> Aberto (Persistente)</td>
            </tr>
        </table>
        <div class="evidence-box">
            <img class="evidence-img" src="{b64_def02}" alt="DEF-02 Evidência">
            <div class="evidence-caption">Figura 2: Evidência do Defeito DEF-02 — Módulo Contatos de segurança exibindo contato 'teste' cadastrado com número fictício de 19 dígitos sem DDD.</div>
        </div>
    </div>

    <div style="page-break-before: always;"></div>

    <!-- DEF-03 -->
    <div class="defect-card">
        <div class="defect-header">🔴 Registro de Defeito: DEF-03 (Persistente da 4ª Bateria Oficial)</div>
        <table class="defect-grid">
            <tr>
                <td class="defect-label">Título:</td>
                <td><strong>Tela de detalhe e disputa de zona não oferece controle in-app de navegação (voltar/fechar), retendo o usuário e exigindo o botão nativo do navegador.</strong></td>
            </tr>
            <tr>
                <td class="defect-label">Caso / Requisitos:</td>
                <td>CT-03 — Requisitos Violados: RF-007 e RNF-010 (Usabilidade, Navegabilidade e Controle do Usuário)</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. Na aba <strong>Mapa</strong>, tocar sobre qualquer zona territorial em disputa (ex.: <em>Parque Flamboyant — Dos Neon Striders · sob ataque</em>).<br>
                    2. Observar a tela aberta contendo os botões <code>Defender esta zona</code> e <code>Ver histórico</code>.<br>
                    3. Procurar botões in-app para fechar a tela e retornar à exploração livre do mapa.
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>A interface deve exibir seta de retorno ou botão "X" de fechar no cabeçalho superior, garantindo autonomia de navegação e paridade mobile sem depender de botões de navegador externo.</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>A tela oculta controles de navegação e a barra inferior de abas. O usuário fica <strong>completamente preso</strong> na tela, conseguindo retornar ao mapa <strong>exclusivamente pela seta de voltar nativa do navegador</strong> — falha crítica para distribuição mobile/APK onde não há barra de navegador.</td>
            </tr>
            <tr>
                <td class="defect-label">Classificação Técnica:</td>
                <td><strong>Severidade:</strong> Média &nbsp;|&nbsp; <strong>Prioridade:</strong> Média &nbsp;|&nbsp; <strong>Status:</strong> Aberto (Persistente)</td>
            </tr>
        </table>
        <div class="evidence-box">
            <img class="evidence-img" src="{b64_def03}" alt="DEF-03 Evidência">
            <div class="evidence-caption">Figura 3: Evidência do Defeito DEF-03 — Tela de disputa da zona Parque Flamboyant sem botão in-app de retorno ou fechamento, forçando o uso do botão nativo do navegador.</div>
        </div>
    </div>

    <div style="page-break-before: always;"></div>

    <h2>4. Indicadores de Qualidade e Parecer Técnico</h2>
    <div class="summary-box">
        <strong>Estatísticas da 4ª Bateria de Testes:</strong><br>
        • Total de Cenários Avaliados: <strong>7</strong> &nbsp;|&nbsp; Aprovados: <strong>4 (57,1%)</strong> &nbsp;|&nbsp; Reprovados: <strong>3 (42,9%)</strong><br>
        • Defeitos Registrados: <strong>3</strong> (DEF-01 e DEF-02 persistentes da V3.0; DEF-03 confirmado a partir da V4.0).
    </div>

    <table class="compare-table">
        <thead>
            <tr>
                <th>Aspecto Auditado</th>
                <th>Versão 3.0</th>
                <th>Versão 4.0</th>
                <th>Parecer Evolutivo</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>Simulação de Corrida e GPS (10×)</strong></td>
                <td>Aprovado</td>
                <td><strong>Aprovado (CT-04)</strong></td>
                <td>Métricas fluidas e registro correto do percurso no Parque Flamboyant.</td>
            </tr>
            <tr>
                <td><strong>Mapa e Territórios Hexagonais H3</strong></td>
                <td>Aprovado</td>
                <td><strong>Aprovado (CT-05)</strong></td>
                <td>Camadas visuais por facção e status de disputa renderizados de forma estável.</td>
            </tr>
            <tr>
                <td><strong>Configuração de Unidade (km/mi)</strong></td>
                <td>Aprovado</td>
                <td><strong>Aprovado (CT-06)</strong></td>
                <td>Alternância entre quilômetros e milhas funcional no formulário de perfil.</td>
            </tr>
            <tr>
                <td><strong>Validação da Cidade Natal (RN-013)</strong></td>
                <td>Reprovado (DEF-01 V3)</td>
                <td><strong>Reprovado (DEF-01)</strong></td>
                <td><strong>Não corrigido:</strong> campo segue aceitando texto fictício (<code>teste</code>) e queimando troca da temporada.</td>
            </tr>
            <tr>
                <td><strong>Validação de Telefone no SOS (RF-024)</strong></td>
                <td>Reprovado (DEF-02 V3)</td>
                <td><strong>Reprovado (DEF-02)</strong></td>
                <td><strong>Não corrigido:</strong> aceitou contato de 19 dígitos (<code>1111...</code>) sem máscara nem validação.</td>
            </tr>
            <tr>
                <td><strong>Navegação na Tela de Zona (RNF-010)</strong></td>
                <td>Não auditado em campo</td>
                <td><strong>Reprovado (DEF-03)</strong></td>
                <td><strong>Confirmado:</strong> tela não possui botão in-app de voltar/fechar, prendendo o usuário.</td>
            </tr>
        </tbody>
    </table>

    <h3 style="font-size: 9.5pt; color: #0F172A; margin-top: 14px;">Recomendações Técnicas de Engenharia:</h3>
    <ol style="font-size: 8pt; color: #334155; padding-left: 18px; line-height: 1.45;">
        <li><strong>Sanar DEF-01 (Validação de Cidade Natal):</strong> Substituir o input livre por um seletor *autocomplete* conectado à lista oficial de municípios do IBGE com UF obrigatória, exigindo confirmação explícita antes de travar a troca pela temporada.</li>
        <li><strong>Sanar DEF-02 (Máscara e Validação de SOS):</strong> Implementar máscara telefônica e validação estrita com <code>libphonenumber-js</code> no formulário de contatos de emergência, bloqueando números fictícios ou fora do padrão internacional.</li>
        <li><strong>Sanar DEF-03 (Controles In-App de Navegação em Zonas):</strong> Inserir botão explícito de retorno no cabeçalho da tela de detalhe de zona (seta de voltar ou botão flutuante de fechar), eliminando a dependência de botões do navegador.</li>
    </ol>

</body>
</html>
"""

    weasyprint.HTML(string=html_content).write_pdf(PDF_PATH)
    print(f"[OK] PDF gerado em: {PDF_PATH}")


if __name__ == "__main__":
    print("Iniciando geração dos relatórios da 4ª Bateria do NomadeRun...")
    generate_markdown()
    generate_docx()
    generate_pdf()
    print("Todos os relatórios foram gerados com sucesso!")

