# -*- coding: utf-8 -*-
"""
Script de Geração dos Relatórios da 4ª Bateria de Testes do Valora (v4.0)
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
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Valora.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Valora.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes Valora V4.pdf")

# Imagens de evidências
IMG_DEF01 = os.path.join(EVIDENCIAS_DIR, "DEF01_alertas_estouro_layout_persistente.png")
IMG_DEF02 = os.path.join(EVIDENCIAS_DIR, "DEF02_carteiras_duplicadas_mesmo_nome_e_cor.png")
IMG_DEF03 = os.path.join(EVIDENCIAS_DIR, "DEF03_lancamento_botao_salvar_ativo_qtd_zero_sem_bloqueio_data.png")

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

**Sistema Avaliado:** Valora: Ferramenta de Apoio a Investimentos  
**Versão Avaliada:** 4.0 (Quarta Bateria de Testes / Homologação Web e Registro de Defeitos)  
**Ambiente de Teste:** Produção Web ([https://investvalora.vercel.app/](https://investvalora.vercel.app/)) — Supabase / PostgreSQL  
**Data da Execução:** 11 de novembro de 2026  
**Autores do Sistema Avaliado:** Lucas Freitas Fé Silva, David Oliveira, Ricardo Gabriel e Maria Eduarda Viana  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos de Software (ERS Valora v1.0 - Minuta 09/10/2026) e Relatório de Testes do Valora (Semana 4)  

---

## 1. Caracterização do Sistema e Metodologia

O **Valora** é uma plataforma web voltada ao acompanhamento e apoio à decisão em investimentos mobiliários brasileiros (Ações B3, Fundos Imobiliários e Renda Fixa), oferecendo gestão de carteiras múltiplas, consolidação de posições, preço médio, cálculo de valuation/preço-teto (ex: Bazin), Score Valora e central de alertas financeiros, operando com autenticação via e-mail/OAuth2 e banco PostgreSQL (Supabase).

### Objetivos da 4ª Bateria:
1. **Reverificação dos Defeitos da 3ª Bateria:** Reavaliar os apontamentos críticos anteriores que não haviam sido cobertos pelo relatório de regressão dos autores (Semana 4), especificamente o estouro de texto em **Alertas** e a duplicidade de nomes na criação de **Carteiras**.
2. **Validação de Fluxos de Lançamento e Posições (`RF-020`, `RN-004`):** Conferir a exatidão dos cálculos de posição e preço médio para compras padrão na B3 (`PETR4`) e auditar as validações preventivas de entrada e usabilidade no modal **"Adicionar Lançamento"**.
3. **Conformidade de Interface (`ERS Seção 6.2`):** Verificar legibilidade, contenção de texto em cards, prevenção de estados inválidos nos botões de ação e clareza visual nos gráficos de aportes.

---

## 2. Bloco 3: Especificação e Execução dos Testes

Abaixo apresenta-se o quadro consolidado dos 6 casos de teste executados na versão 4.0:

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-006<br>RF-020<br>RN-004 | Lançamento manual de compra de `PETR4` (2 cotas a R$ 43,55 em 11/11/2026) e conferência nas abas `Ativos > Posições` e `Ativos > Lançamentos`. | Calcular Patrimônio Total (`R$ 87,10`), Valor Investido (`R$ 87,10`), Preço Médio (`R$ 43,55`) e listar a ordem na tabela de Renda Variável. | Cálculos patrimoniais, DY (`8,15%`), variação (`0,00%`) e histórico de lançamentos exibidos com exatidão matemática. | **Aprovado** | — |
| **CT-02** | RF-021<br>RN-003 | Verificação da consolidação patrimonial em `Minha Carteira` sem lançamentos anômalos acumulados (reteste de sanidade após V3). | Exibir métricas coerentes com as posições ativas da carteira selecionada (`R$ 87,10` para 2 unidades de `PETR4`). | Métricas de patrimônio e ganho de capital operam de forma coerente na carteira limpa, sem distorções numéricas. | **Aprovado** | — |
| **CT-03** | RF-017<br>RF-019<br>Seção 6.2 | Reteste de edição do alerta `"Oportunidade de compra: PETR4"` inserindo cadeia contínua longa sem espaços (`eeee...`) na descrição. | Impor `maxLength` no input e aplicar `overflow-wrap: anywhere` / `word-break: break-word` para manter o texto confinado ao card. | O texto contínuo vaza pela borda direita do card, ultrapassa a área da tela e gera barra de rolagem horizontal na página. | **Reprovado** | **DEF-01** *(Persistente)* |
| **CT-04** | RF-020<br>RN-010<br>UC-03 | Reteste de criação de novas carteiras na aba `Carteiras` informando nome idêntico (`Minha Carteira`) e a mesma cor amarela. | Bloquear o cadastro duplicado com mensagem de conflito para o mesmo usuário, garantindo identificação inequívoca. | Sistema permitiu criar múltiplas carteiras com o mesmo nome (`Minha Carteira`) e mesma cor, gerando 3 cards indistinguíveis. | **Reprovado** | **DEF-02** *(Persistente)* |
| **CT-05** | RF-020<br>UC-03<br>Seção 6.2 | Inspeção preventiva do modal `"Adicionar Lançamento"` com `Quantidade = 0`, `Valor total = R$ 0,00` e campo `Data da transação`. | Manter botão `Salvar` visualmente desabilitado (`disabled`) enquanto quantidade ou total forem zero e impor restrição visual `max` no calendário contra datas futuras. | Botão azul `Salvar` permanece ativo e clicável mesmo com `Quantidade 0` (`R$ 0,00`), e o campo de data não exibe restrição visual contra datas futuras. | **Reprovado** | **DEF-03** *(Novo)* |
| **CT-06** | RF-002<br>RF-005 | Autenticação de sessão (`Gustavo Sousa`) e navegação entre módulos (`Início`, `Ativos`, `Carteiras`, `Alertas`). | Manter sessão ativa entre navegações e carregar corretamente os módulos previstos no fluxo da ERS. | Navegação estável e preservação de sessão autenticada em todas as rotas testadas. | **Aprovado** | — |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (DEF-01 — Persistente da 3ª Bateria)
* **Título:** Ausência de limite de caracteres e quebra de linha na descrição de alertas provocando estouro de layout e barra de rolagem horizontal.
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RF-017 (Configuração de alertas financeiros), RF-019 (Histórico de alertas) e Seção 6.2 da ERS (Legibilidade e consistência de interface).
* **Ambiente de Ocorrência:** Painel Web (`/alertas` — `"Alertas e notificações"`), Carteira `"carteira teste"`.
* **Passos para Reprodução:**
  1. Acessar [https://investvalora.vercel.app](https://investvalora.vercel.app) com sessão autenticada.
  2. Selecionar a carteira `"carteira teste"` no seletor superior e abrir a tela de **Alertas** (ícone de sino).
  3. Localizar o card `"Oportunidade de compra: PETR4"` e clicar no botão **Editar**.
  4. Preencher ou manter uma sequência contínua de caracteres sem espaços (`eeeeeeee...`) no campo de descrição.
  5. Salvar as alterações e inspecionar o card exibido em `"Alertas e notificações"`.
* **Resultado Esperado:** O campo de edição deve limitar a quantidade de caracteres (`maxLength`) e o container do card deve possuir regra CSS de quebra de palavra (`overflow-wrap: anywhere` ou `word-break: break-all`), mantendo o texto dentro das margens do cartão.
* **Resultado Obtido:** O defeito registrado na 3ª Bateria não foi corrigido: o texto longo contínuo ultrapassa o limite direito do card, vaza por toda a lateral direita da interface e cria uma barra de rolagem horizontal indesejada na parte inferior da página.
* **Impacto no Sistema:** Quebra severa do alinhamento visual da página de alertas e degradação da experiência de uso em desktop e telas menores.
* **Evidência do Defeito:**
  * `evidencias/DEF01_alertas_estouro_layout_persistente.png`
* **Severidade:** **Média** (Defeito de usabilidade e quebra de layout persistente entre versões).
* **Prioridade:** **Média** (Correção simples de CSS e restrição de formulário).
* **Status:** **Aberto** *(Persistente desde V3.0)*

---

### 🔴 Defeito 02 (DEF-02 — Persistente da 3ª Bateria)
* **Título:** Sistema permite criar múltiplas carteiras duplicadas com mesmo nome e cor, gerando ambiguidade crítica na tela Carteiras e no seletor global.
* **Caso de Teste Relacionado:** CT-04
* **Requisitos Violados:** RF-020 (Gerenciamento da carteira), RN-010 (Associação da carteira ao usuário) e UC-03 (Gerenciar carteira).
* **Ambiente de Ocorrência:** Painel Web (`/carteiras` — `"Carteiras"` e barra de navegação superior).
* **Passos para Reprodução:**
  1. No menu lateral esquerdo, acessar a aba **Carteiras**.
  2. Clicar no botão **+ Nova carteira**.
  3. Informar exatamente o mesmo nome da carteira principal existente (**`Minha Carteira`**) e manter a mesma cor amarela.
  4. Salvar a nova carteira e repetir o processo mais uma vez com os mesmos dados.
  5. Observar os cartões exibidos na tela `"Carteiras"` e o menu suspenso no canto superior esquerdo.
* **Resultado Esperado:** O sistema deve validar a unicidade dos nomes de carteira por usuário (inclusive protegendo `"Minha Carteira"`), recusando duplicatas e exibindo mensagem explicativa (ex: *"Já existe uma carteira cadastrada com esse nome"*).
* **Resultado Obtido:** O defeito da 3ª Bateria persiste: foi possível cadastrar duas novas cópias idênticas da carteira `"Minha Carteira"` com a mesma cor amarela, exibindo 3 cartões idênticos lado a lado na grade e tornando impossível distingui-las no seletor suspenso superior.
* **Impacto no Sistema:** Elevado risco de erro operacional pelo investidor, que pode registrar compras e vendas na carteira errada por não conseguir diferenciá-las no seletor superior.
* **Evidência do Defeito:**
  * `evidencias/DEF02_carteiras_duplicadas_mesmo_nome_e_cor.png`
* **Severidade:** **Média** (Ambiguidade funcional que compromete a gestão multicarteira).
* **Prioridade:** **Alta** (Urgente para garantir integridade organizacional entre carteiras e lançamentos).
* **Status:** **Aberto** *(Persistente desde V3.0)*

---

### 🔴 Defeito 03 (DEF-03 — Novo na 4ª Bateria)
* **Título:** Modal "Adicionar Lançamento" mantém botão Salvar visualmente habilitado com Quantidade 0 e não apresenta bloqueio visual contra datas futuras.
* **Caso de Teste Relacionado:** CT-05
* **Requisitos Violados:** RF-020 (Cadastro de posições — critérios de validação de entrada), UC-03 (Fluxo alternativo de tratamento de entradas inválidas) e Seção 6.2 da ERS (Prevenção de erros e consistência de interface).
* **Ambiente de Ocorrência:** Painel Web — Modal `"Adicionar Lançamento"` (`+ Lançamento`).
* **Passos para Reprodução:**
  1. No cabeçalho superior direito de qualquer página autenticada, clicar em **+ Lançamento**.
  2. Manter a aba **Compra**, selecionar Tipo de ativo **Ações BR** e Ativo **PETR4**.
  3. Deixar o campo **Quantidade** zerado (`0`) com Preço `43,55` (observando `Valor total: R$ 0,00`).
  4. Inspecionar o estado do botão primário **Salvar** e os atributos restritivos do campo **Data da transação** (`11 / 11 / 2026`).
* **Resultado Esperado:** O botão de submissão **Salvar** deve permanecer visualmente desabilitado (`disabled`) enquanto a quantidade for ≤ 0 ou o valor total for R$ 0,00, evitando submissões indevidas; adicionalmente, o seletor de data deve impor limite superior visual (`max={dataAtual}`) no input de calendário para impedir a seleção de datas futuras.
* **Resultado Obtido:** Com `Quantidade = 0` e `Valor total = R$ 0,00`, o botão **Salvar** continua visualmente ativo em azul sólido; além disso, o campo `Data da transação` apresenta calendário padrão sem restrição visual aparente (`max`) bloqueando datas posteriores a `11/11/2026`.
* **Observação Complementar de Interface:** Na aba `Ativos > Lançamentos`, o gráfico `"Consolidação de aportes"` renderiza barra única com largura excessiva (~80% da área de plotagem) quando há apenas 1 mês lançado (`11/26`), carecendo de `maxBarSize`.
* **Impacto no Sistema:** Induz o usuário ao erro de tentar gravar operações sem quantidade financeira e deixa brecha visual no seletor de datas para lançamentos retroativos/futuros inconsistentes.
* **Evidência do Defeito:**
  * `evidencias/DEF03_lancamento_botao_salvar_ativo_qtd_zero_sem_bloqueio_data.png`
* **Severidade:** **Baixa** (Defeito de usabilidade preventiva e feedback de formulário).
* **Prioridade:** **Média** (Melhoria recomendada de validação reativa no frontend).
* **Status:** **Aberto**

---

## 4. Indicadores de Qualidade e Conformidade (ISTQB & ISO/IEC 25010)

### 4.1 Métricas de Execução da 4ª Bateria
* **Total de Casos de Teste Mapeados e Executados:** 6
* **Casos de Teste Aprovados:** 3 (50,0%)
* **Casos de Teste Reprovados:** 3 (50,0%)
* **Casos de Teste Bloqueados:** 0 (0,0%)
* **Total de Defeitos Registrados:** 3 (`DEF-01` e `DEF-02` persistentes da V3.0; `DEF-03` novo achado)

### 4.2 Análise Comparativa de Evolução (v3.0 vs v4.0)

| Aspecto Auditado | 3ª Bateria (v3.0) | 4ª Bateria (v4.0) | Parecer Evolutivo |
| :--- | :---: | :---: | :--- |
| **Cálculos de Posição Padrão (`PETR4`)** | Aprovado | **Aprovado** | Consolidação de Patrimônio Total, Preço Médio e DY operam com precisão. |
| **Estouro de Texto em Alertas (`DEF-01`)** | Reprovado | **Reprovado (DEF-01)** | **Não corrigido:** string contínua segue vazando para fora do card e gerando scroll horizontal. |
| **Unicidade de Carteiras (`DEF-02`)** | Reprovado | **Reprovado (DEF-02)** | **Não corrigido:** sistema permite duplicar até mesmo `"Minha Carteira"` com mesma cor. |
| **Validação Preventiva de Lançamento (`DEF-03`)** | Não auditado no estado `0` | **Reprovado (DEF-03)** | Botão `Salvar` ativo com `Qtd 0` (`R$ 0,00`) e input de data sem limite `max` visível. |

### 4.3 Parecer Técnico e Recomendações de Engenharia
O **Valora** mantém ótima precisão nos cálculos básicos de posições em renda variável (`PETR4`) e interface moderna. Entretanto, dois defeitos estruturais e visuais já documentados na 3ª Bateria (`DEF-01` e `DEF-02`) **permanecem sem correção** na versão em produção, somando-se à falta de validação preventiva no modal de lançamento (`DEF-03`).

Recomenda-se à equipe de desenvolvimento:
1. **Sanar imediatamente DEF-01 (CSS & Input em Alertas):** Adicionar `maxLength={200}` no campo de descrição e aplicar `break-all` / `overflow-wrap: anywhere` no container do texto dentro do card de alertas.
2. **Sanar imediatamente DEF-02 (Unicidade de Carteiras):** Criar constraint `UNIQUE (user_id, LOWER(TRIM(nome)))` no PostgreSQL/Supabase e validação explícita no modal `+ Nova carteira` para impedir homônimos.
3. **Aprimorar Validação Reativa em `+ Lançamento` (DEF-03):** Desabilitar o botão `Salvar` (`disabled={quantidade <= 0 || preco <= 0 || !ativo}`) e adicionar `max={hoje}` no `<input type="date">`, além de configurar `maxBarSize={64}` no gráfico `"Consolidação de aportes"`.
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

    # Título Principal
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_title = p_title.add_run("Relatório de Testes de Software — 4ª Bateria")
    run_title.font.size = Pt(20)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = p_sub.add_run("Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)\nSistema Valora — Versão 4.0 (Web / Vercel / Supabase)")
    run_sub.font.size = Pt(12)
    run_sub.font.bold = True
    run_sub.font.color.rgb = RGBColor(0x25, 0x63, 0xEB)

    # Metadados
    meta_table = doc.add_table(rows=6, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Sistema Avaliado:", "Valora: Ferramenta de Apoio a Investimentos"),
        ("Versão do Sistema:", "4.0 (Quarta Bateria de Testes / Web Produção investvalora.vercel.app)"),
        ("Data da Execução:", "11 de novembro de 2026"),
        ("Autores do Sistema:", "Lucas Freitas Fé Silva, David Oliveira, Ricardo Gabriel e Maria Eduarda Viana"),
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
        "Este laudo formaliza os resultados da 4ª Bateria de Testes do sistema Valora (Versão 4.0), executada em ambiente web de produção. A avaliação concentrou-se na reverificação dos defeitos críticos reportados na 3ª bateria (estouro de layout em alertas e duplicidade na criação de carteiras), na conferência matemática das posições de ativos (PETR4) e na auditoria das validações preventivas no modal de novos lançamentos."
    )

    # 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO
    h2 = doc.add_paragraph()
    r = h2.add_run("2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DOS TESTES")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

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
        set_cell_background(cell, "0F172A")
        set_cell_margins(cell, 60, 60, 80, 80)

    ct_data = [
        ("CT-01\n(RF-006, RN-004)", "Compra de 2 PETR4 a R$ 43,55 e conferência em Posições e Lançamentos.", "Exibir Patrimônio R$ 87,10, PM R$ 43,55 e histórico exato.", "Cálculos e tabela de lançamentos exibidos com exatidão.", "Aprovado"),
        ("CT-02\n(RF-021, RN-003)", "Consolidação patrimonial na carteira padrão sem registros absurdos.", "Valores consistentes com posições ativas sem distorção numérica.", "Métricas patrimoniais coerentes para a carteira selecionada.", "Aprovado"),
        ("CT-03\n(RF-017, Seção 6.2)", "Reteste de alerta editado com string contínua sem espaços ('eeee...').", "Conter texto no card com maxLength e quebra automática de linha.", "Texto vaza fora do card direito e gera barra de rolagem horizontal.", "Reprovado"),
        ("CT-04\n(RF-020, RN-010)", "Reteste de unicidade ao criar carteiras com mesmo nome ('Minha Carteira') e cor.", "Bloquear cadastro duplicado com mensagem de conflito.", "Permitiu criar 3 carteiras amarelas idênticas chamadas 'Minha Carteira'.", "Reprovado"),
        ("CT-05\n(RF-020, UC-03)", "Estado do botão Salvar com Quantidade 0 e restrição visual de data no modal.", "Manter Salvar desabilitado com Qtd 0 e impor max=hoje na data.", "Botão Salvar permanece azul ativo e data não exibe limite visual.", "Reprovado"),
        ("CT-06\n(RF-002, RF-005)", "Autenticação de usuário e navegação entre abas da plataforma.", "Manter sessão ativa entre páginas e carregar os módulos.", "Sessão preservada e módulos carregando com estabilidade.", "Aprovado"),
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
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    # DEF-01
    p_def1 = doc.add_paragraph()
    r = p_def1.add_run("🔴 Registro de Defeito: DEF-01 (Persistente da 3ª Bateria)")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    def1_details = [
        ("Título:", "Ausência de limite de caracteres e quebra de linha na descrição de alertas provocando estouro de layout e rolagem horizontal."),
        ("Passos para Reprodução:", "1. Selecionar a carteira 'carteira teste' e abrir Alertas.\n2. Editar o card 'Oportunidade de compra: PETR4'.\n3. Inserir ou manter texto contínuo sem espaços ('eeee...').\n4. Salvar e observar o card."),
        ("Resultado Esperado:", "O campo deve limitar caracteres (maxLength) e aplicar overflow-wrap: anywhere para manter o texto contido no card."),
        ("Resultado Obtido:", "O texto vaza pela borda direita do cartão, cruza o limite da tela e gera barra de rolagem horizontal na página."),
        ("Severidade:", "Média"),
        ("Prioridade:", "Média"),
        ("Status:", "Aberto (Persistente desde V3.0)")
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
        doc.add_picture(IMG_DEF01, width=Inches(5.2))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figura 1: Evidência do Defeito DEF-01 — Card de alertas em 'Alertas e notificações' com texto vazando fora da borda e barra de rolagem horizontal.")
        r_cap.font.size = Pt(9)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    doc.add_paragraph()

    # DEF-02
    p_def2 = doc.add_paragraph()
    r = p_def2.add_run("🔴 Registro de Defeito: DEF-02 (Persistente da 3ª Bateria)")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    def2_details = [
        ("Título:", "Sistema permite criar múltiplas carteiras duplicadas com mesmo nome e cor, gerando ambiguidade na tela Carteiras e no seletor global."),
        ("Passos para Reprodução:", "1. Acessar a aba 'Carteiras'.\n2. Clicar em '+ Nova carteira'.\n3. Criar carteiras repetindo o nome 'Minha Carteira' e mantendo a mesma cor amarela.\n4. Observar os cartões gerados e o seletor do topo."),
        ("Resultado Esperado:", "O sistema deve validar unicidade de nome por usuário e bloquear a criação de carteiras homônimas."),
        ("Resultado Obtido:", "Foram gerados 3 cards amarelos idênticos chamados 'Minha Carteira', impossibilitando distingui-los no seletor superior."),
        ("Severidade:", "Média"),
        ("Prioridade:", "Alta"),
        ("Status:", "Aberto (Persistente desde V3.0)")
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
        doc.add_picture(IMG_DEF02, width=Inches(5.2))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figura 2: Evidência do Defeito DEF-02 — Tela 'Carteiras' exibindo 3 cartões idênticos com nome 'Minha Carteira' e mesma cor amarela.")
        r_cap.font.size = Pt(9)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    doc.add_paragraph()

    # DEF-03
    p_def3 = doc.add_paragraph()
    r = p_def3.add_run("🔴 Registro de Defeito: DEF-03 (Novo)")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    def3_details = [
        ("Título:", "Modal 'Adicionar Lançamento' mantém botão Salvar visualmente habilitado com Quantidade 0 e não apresenta bloqueio visual contra datas futuras."),
        ("Passos para Reprodução:", "1. Clicar em '+ Lançamento' no topo da tela.\n2. Selecionar Compra, Ações BR e ativo PETR4.\n3. Manter Quantidade em '0' (Valor total 'R$ 0,00').\n4. Observar o estado ativo do botão 'Salvar' e a ausência de limite máximo no campo 'Data da transação'."),
        ("Resultado Esperado:", "O botão 'Salvar' deve permanecer desabilitado com quantidade zero e o input de data deve impor restrição visual max=hoje contra datas futuras."),
        ("Resultado Obtido:", "O botão azul 'Salvar' aparece habilitado com Quantidade 0 / R$ 0,00, e o campo de data não restringe visualmente datas posteriores à atual."),
        ("Severidade:", "Baixa"),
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
        doc.add_picture(IMG_DEF03, width=Inches(3.6))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figura 3: Evidência do Defeito DEF-03 — Modal 'Adicionar Lançamento' com botão Salvar habilitado para Quantidade 0 / R$ 0,00 e campo de data sem restrição visual.")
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
        "• Total de Casos de Teste Executados: 6\n"
        "• Casos Aprovados: 3 (50,0%)\n"
        "• Casos Reprovados: 3 (50,0%)\n"
        "• Total de Defeitos Registrados: 3 (DEF-01 e DEF-02 persistentes da V3.0; DEF-03 novo)\n\n"
        "Recomendações de Engenharia de Software:\n"
        "1. Contenção CSS e Limite em Alertas (DEF-01): Adicionar maxLength e aplicar overflow-wrap: anywhere / break-all no texto do card.\n"
        "2. Unicidade de Carteiras no Banco e UI (DEF-02): Criar índice único (user_id, LOWER(TRIM(nome))) e validar duplicidade antes do envio.\n"
        "3. Validação Reativa em '+ Lançamento' (DEF-03): Desabilitar o botão Salvar quando quantidade <= 0 e aplicar max={hoje} no campo de data, além de limitar a largura máxima da barra única no gráfico de aportes (maxBarSize)."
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
    <title>Relatório de Testes de Software — 4ª Bateria — Valora</title>
    <style>
        @page {{
            size: A4;
            margin: 18mm 15mm 20mm 15mm;
            @bottom-right {{
                content: "Página " counter(page) " de " counter(pages);
                font-size: 8pt;
                font-family: Arial, sans-serif;
                color: #64748B;
            }}
            @bottom-left {{
                content: "Valora v4.0 — 4ª Bateria de Testes (UNIFAN / PDS)";
                font-size: 8pt;
                font-family: Arial, sans-serif;
                color: #64748B;
            }}
        }}

        body {{
            font-family: Arial, Helvetica, sans-serif;
            color: #1E293B;
            line-height: 1.45;
            font-size: 9.5pt;
        }}

        .header-container {{
            text-align: center;
            border-bottom: 2.5px solid #2563EB;
            padding-bottom: 12px;
            margin-bottom: 16px;
        }}

        .main-title {{
            font-size: 17pt;
            font-weight: bold;
            color: #0F172A;
            margin: 0;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}

        .subtitle {{
            font-size: 11pt;
            color: #2563EB;
            margin: 4px 0 0 0;
            font-weight: bold;
        }}

        .meta-table {{
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 16px;
            font-size: 8.5pt;
        }}

        .meta-table td {{
            padding: 5px 8px;
            border: 1px solid #E2E8F0;
        }}

        .meta-label {{
            background-color: #EFF6FF;
            font-weight: bold;
            color: #1E40AF;
            width: 25%;
        }}

        .meta-val {{
            background-color: #F8FAFC;
            color: #334155;
        }}

        h2 {{
            font-size: 11.5pt;
            color: #0F172A;
            border-bottom: 1.5px solid #CBD5E1;
            padding-bottom: 4px;
            margin-top: 18px;
            margin-bottom: 8px;
            text-transform: uppercase;
        }}

        .cases-table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 8pt;
            margin-bottom: 16px;
        }}

        .cases-table th {{
            background-color: #0F172A;
            color: #FFFFFF;
            padding: 7px 6px;
            font-weight: bold;
            text-align: left;
            border: 1px solid #0F172A;
        }}

        .cases-table td {{
            padding: 6px;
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
            padding: 3px 6px;
            border-radius: 4px;
            display: inline-block;
            text-align: center;
        }}

        .badge-failed {{
            background-color: #FEE2E2;
            color: #991B1B;
            font-weight: bold;
            padding: 3px 6px;
            border-radius: 4px;
            display: inline-block;
            text-align: center;
        }}

        .defect-card {{
            border: 1.5px solid #F87171;
            border-radius: 6px;
            background-color: #FEF2F2;
            padding: 12px;
            margin-bottom: 16px;
            page-break-inside: avoid;
        }}

        .defect-header {{
            font-size: 10.5pt;
            font-weight: bold;
            color: #991B1B;
            margin-bottom: 8px;
            display: flex;
            align-items: center;
            gap: 6px;
        }}

        .defect-grid {{
            width: 100%;
            border-collapse: collapse;
            font-size: 8.5pt;
            background-color: #FFFFFF;
            border-radius: 4px;
            overflow: hidden;
            border: 1px solid #FCA5A5;
        }}

        .defect-grid td {{
            padding: 6px 10px;
            border: 1px solid #FEE2E2;
            vertical-align: top;
        }}

        .defect-label {{
            font-weight: bold;
            color: #7F1D1D;
            width: 25%;
            background-color: #FEF2F2;
        }}

        .evidence-box {{
            text-align: center;
            margin: 10px 0;
            background-color: #FFFFFF;
            padding: 8px;
            border-radius: 6px;
            border: 1px solid #E5E7EB;
        }}

        .evidence-img {{
            max-width: 85%;
            max-height: 245px;
            border-radius: 6px;
            border: 1px solid #D1D5DB;
        }}

        .evidence-img-modal {{
            max-width: 48%;
            max-height: 265px;
            border-radius: 6px;
            border: 1px solid #D1D5DB;
        }}

        .evidence-caption {{
            font-size: 8pt;
            color: #6B7280;
            font-style: italic;
            margin-top: 5px;
        }}

        .summary-box {{
            background-color: #F8FAFC;
            border: 1px solid #E2E8F0;
            border-left: 4px solid #2563EB;
            padding: 10px 14px;
            margin-top: 14px;
            font-size: 8.5pt;
        }}

        .compare-table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 8pt;
            margin-top: 8px;
        }}

        .compare-table th {{
            background-color: #1E293B;
            color: #FFFFFF;
            padding: 5px 8px;
            text-align: left;
        }}

        .compare-table td {{
            padding: 5px 8px;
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
            <td class="meta-val"><strong>Valora — Ferramenta de Apoio a Investimentos</strong></td>
            <td class="meta-label">Versão Avaliada:</td>
            <td class="meta-val">4.0 (Quarta Bateria — Produção Web / Vercel / Supabase)</td>
        </tr>
        <tr>
            <td class="meta-label">Data da Execução:</td>
            <td class="meta-val">11 de novembro de 2026</td>
            <td class="meta-label">Autores do Sistema:</td>
            <td class="meta-val">Lucas Freitas Fé Silva, David Oliveira, Ricardo Gabriel e Maria Eduarda Viana</td>
        </tr>
        <tr>
            <td class="meta-label">Avaliador / Laudo:</td>
            <td class="meta-val">Gustavo de Almeida Sousa (8º Período — Engenharia de Software)</td>
            <td class="meta-label">Orientadora / Curso:</td>
            <td class="meta-val">Profª. Dianne Dias Silva — Prática em Desenvolvimento de Software (UNIFAN)</td>
        </tr>
    </table>

    <h2>1. Caracterização do Sistema e Metodologia</h2>
    <p>
        O <strong>Valora</strong> é uma aplicação web desenvolvida para monitoramento de carteiras de investimento, consulta de cotações da B3, análise fundamentalista (Score Valora e valuation pelo método Bazin) e geração de alertas financeiros. A arquitetura combina frontend moderno hospedado na Vercel com backend e banco relacional PostgreSQL providos pelo Supabase.
    </p>
    <p>
        Na <strong>4ª Bateria de Testes</strong>, os ensaios concentraram-se na reverificação dos defeitos críticos reportados na 3ª bateria que não foram cobertos no relatório semanal anterior dos autores — especificamente o vazamento visual no módulo de <strong>Alertas</strong> e a duplicidade homônima em <strong>Carteiras</strong> —, aliados à conferência de operações padrão em <code>Ativos</code> e à auditoria preventiva do modal <strong>Adicionar Lançamento</strong>.
    </p>

    <h2>2. Bloco 3: Especificação e Execução dos Testes</h2>
    <table class="cases-table">
        <thead>
            <tr>
                <th style="width: 13%;">ID / Req.</th>
                <th style="width: 25%;">Cenário de Teste / Procedimento</th>
                <th style="width: 26%;">Resultado Esperado</th>
                <th style="width: 26%;">Resultado Obtido</th>
                <th style="width: 10%; text-align: center;">Status</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>CT-01</strong><br><span style="color:#64748B;">RF-006<br>RF-020<br>RN-004</span></td>
                <td><strong>Compra Padrão PETR4:</strong> Lançar compra de 2 unidades a R$ 43,55 e validar <code>Posições</code> e <code>Lançamentos</code>.</td>
                <td>Consolidar Patrimônio de R$ 87,10, Preço Médio de R$ 43,55 e registrar a ordem em Renda Variável.</td>
                <td>Cálculos financeiros, DY (8,15%) e histórico renderizados com precisão matemática.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-02</strong><br><span style="color:#64748B;">RF-021<br>RN-003</span></td>
                <td><strong>Sanidade Patrimonial:</strong> Conferir totalizadores na carteira limpa <code>Minha Carteira</code>.</td>
                <td>Exibir valores de patrimônio e ganho de capital coerentes com as posições válidas.</td>
                <td>Totalizadores coerentes com a posição ativa (R$ 87,10), sem distorções numéricas.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-03</strong><br><span style="color:#64748B;">RF-017<br>RF-019<br>Seção 6.2</span></td>
                <td><strong>Reteste de Estouro em Alertas:</strong> Editar descrição do alerta de PETR4 com texto contínuo sem espaços (<code>eeee...</code>).</td>
                <td>Limitar caracteres (<code>maxLength</code>) e aplicar quebra de linha para manter o conteúdo no card.</td>
                <td>Texto contínuo vaza pela borda direita do card e cria barra de rolagem horizontal na tela.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-04</strong><br><span style="color:#64748B;">RF-020<br>RN-010<br>UC-03</span></td>
                <td><strong>Reteste de Carteiras Duplicadas:</strong> Criar novas carteiras repetindo o nome <code>Minha Carteira</code> e a mesma cor.</td>
                <td>Validar unicidade por usuário e impedir o cadastro de carteiras homônimas.</td>
                <td>Sistema criou 3 cards amarelos idênticos chamados <code>Minha Carteira</code>, gerando ambiguidade.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-05</strong><br><span style="color:#64748B;">RF-020<br>UC-03<br>Seção 6.2</span></td>
                <td><strong>Validação Preventiva de Lançamento:</strong> Inspecionar botão <code>Salvar</code> com <code>Quantidade 0</code> e restrição do campo de data.</td>
                <td>Manter botão <code>Salvar</code> desabilitado para Qtd 0 / R$ 0,00 e impor restrição visual <code>max</code> contra datas futuras.</td>
                <td>Botão azul <code>Salvar</code> segue habilitado com Qtd 0 (R$ 0,00) e data não apresenta bloqueio visual.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-06</strong><br><span style="color:#64748B;">RF-002<br>RF-005</span></td>
                <td><strong>Sessão e Navegação:</strong> Alternar entre módulos do menu lateral com conta autenticada.</td>
                <td>Preservar sessão do investidor sem perda de estado ou erro de rota.</td>
                <td>Sessão ativa e navegação estável em todas as páginas testadas.</td>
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
                <td><strong>Ausência de limite de caracteres e quebra de linha na descrição de alertas provocando estouro de layout e barra de rolagem horizontal.</strong></td>
            </tr>
            <tr>
                <td class="defect-label">Caso de Teste Relacionado:</td>
                <td>CT-03 (Requisitos Violados: RF-017, RF-019 e ERS Seção 6.2)</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. Acessar o painel web e selecionar a carteira <code>carteira teste</code>.<br>
                    2. Abrir a tela <strong>Alertas e notificações</strong>.<br>
                    3. Clicar em <strong>Editar</strong> no card <code>Oportunidade de compra: PETR4</code>.<br>
                    4. Inserir uma sequência contínua de caracteres sem espaços (<code>eeee...</code>) e salvar.<br>
                    5. Observar o alinhamento do texto em relação às margens do card.
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>O input deve limitar caracteres (<code>maxLength</code>) e o card deve usar CSS <code>overflow-wrap: anywhere</code> / <code>word-break: break-all</code> para evitar vazamento.</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>O defeito da V3.0 persiste: o texto longo ultrapassa a borda direita do card, atravessa o limite da viewport e cria barra de rolagem horizontal no rodapé.</td>
            </tr>
            <tr>
                <td class="defect-label">Classificação Técnica:</td>
                <td><strong>Severidade:</strong> Média &nbsp;|&nbsp; <strong>Prioridade:</strong> Média &nbsp;|&nbsp; <strong>Status:</strong> Aberto (Persistente)</td>
            </tr>
        </table>
        <div class="evidence-box">
            <img class="evidence-img" src="{b64_def01}" alt="DEF-01 Evidência">
            <div class="evidence-caption">Figura 1: Evidência do Defeito DEF-01 — Card de alertas com texto contínuo vazando para fora da borda direita e gerando scroll horizontal.</div>
        </div>
    </div>

    <!-- DEF-02 -->
    <div class="defect-card">
        <div class="defect-header">🔴 Registro de Defeito: DEF-02 (Persistente da 3ª Bateria)</div>
        <table class="defect-grid">
            <tr>
                <td class="defect-label">Título:</td>
                <td><strong>Sistema permite criar múltiplas carteiras duplicadas com mesmo nome e cor, gerando ambiguidade na tela Carteiras e no seletor global.</strong></td>
            </tr>
            <tr>
                <td class="defect-label">Caso de Teste Relacionado:</td>
                <td>CT-04 (Requisitos Violados: RF-020, RN-010 e UC-03)</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. Acessar a aba <strong>Carteiras</strong> no menu lateral.<br>
                    2. Clicar em <strong>+ Nova carteira</strong>.<br>
                    3. Informar exatamente o mesmo nome <code>Minha Carteira</code> da carteira principal e manter a mesma cor amarela.<br>
                    4. Salvar e repetir a criação mais uma vez com os mesmos parâmetros.<br>
                    5. Observar a grade de carteiras e o dropdown seletor no canto superior esquerdo.
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>O sistema deve verificar a unicidade do nome por usuário e bloquear o cadastro de homônimos com aviso claro de conflito.</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>O sistema aceitou criar múltiplas cópias idênticas chamadas <code>Minha Carteira</code>, exibindo 3 cartões amarelos indistinguíveis lado a lado e gerando ambiguidade no seletor do topo.</td>
            </tr>
            <tr>
                <td class="defect-label">Classificação Técnica:</td>
                <td><strong>Severidade:</strong> Média &nbsp;|&nbsp; <strong>Prioridade:</strong> Alta &nbsp;|&nbsp; <strong>Status:</strong> Aberto (Persistente)</td>
            </tr>
        </table>
        <div class="evidence-box">
            <img class="evidence-img" src="{b64_def02}" alt="DEF-02 Evidência">
            <div class="evidence-caption">Figura 2: Evidência do Defeito DEF-02 — Tela "Carteiras" com três cartões amarelos idênticos intitulados "Minha Carteira".</div>
        </div>
    </div>

    <div style="page-break-before: always;"></div>

    <!-- DEF-03 -->
    <div class="defect-card">
        <div class="defect-header">🔴 Registro de Defeito: DEF-03 (Novo Achado na 4ª Bateria)</div>
        <table class="defect-grid">
            <tr>
                <td class="defect-label">Título:</td>
                <td><strong>Modal "Adicionar Lançamento" mantém botão Salvar visualmente habilitado com Quantidade 0 e não apresenta bloqueio visual contra datas futuras.</strong></td>
            </tr>
            <tr>
                <td class="defect-label">Caso de Teste Relacionado:</td>
                <td>CT-05 (Requisitos Violados: RF-020, UC-03 e ERS Seção 6.2)</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. Clicar no botão <strong>+ Lançamento</strong> no cabeçalho superior.<br>
                    2. Selecionar <strong>Compra</strong>, Tipo <strong>Ações BR</strong> e Ativo <strong>PETR4</strong>.<br>
                    3. Manter <strong>Quantidade</strong> em <code>0</code> (Valor total exibido em <code>R$ 0,00</code>).<br>
                    4. Inspecionar o estado do botão <strong>Salvar</strong> e a restrição visual do campo <strong>Data da transação</strong> (<code>11 / 11 / 2026</code>).
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>O botão <strong>Salvar</strong> deve ficar desabilitado (<code>disabled</code>) enquanto quantidade ou total forem zero, e o campo de data deve impor atributo visual <code>max={{hoje}}</code> no calendário contra datas futuras.</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>O botão azul <strong>Salvar</strong> permanece totalmente habilitado mesmo com Quantidade 0 / R$ 0,00, e o input de data não aplica restrição visual preventiva contra datas posteriores à atual. <em>(Nota de UI: em Lançamentos, o gráfico "Consolidação de aportes" também exibe barra única excessivamente larga para um mês isolado).</em></td>
            </tr>
            <tr>
                <td class="defect-label">Classificação Técnica:</td>
                <td><strong>Severidade:</strong> Baixa &nbsp;|&nbsp; <strong>Prioridade:</strong> Média &nbsp;|&nbsp; <strong>Status:</strong> Aberto (Novo)</td>
            </tr>
        </table>
        <div class="evidence-box">
            <img class="evidence-img-modal" src="{b64_def03}" alt="DEF-03 Evidência">
            <div class="evidence-caption">Figura 3: Evidência do Defeito DEF-03 — Modal "Adicionar Lançamento" mantendo botão Salvar ativo com Quantidade 0 (R$ 0,00) e sem restrição visual de data.</div>
        </div>
    </div>

    <h2>4. Indicadores de Qualidade e Parecer Técnico</h2>
    <div class="summary-box">
        <strong>Estatísticas da 4ª Bateria de Testes:</strong><br>
        • Total de Cenários Avaliados: <strong>6</strong><br>
        • Cenários Aprovados: <strong>3 (50,0%)</strong> &nbsp;|&nbsp; Cenários Reprovados: <strong>3 (50,0%)</strong><br>
        • Defeitos Registrados: <strong>3</strong> (DEF-01 e DEF-02 persistentes desde a V3.0; DEF-03 novo achado de validação preventiva).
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
                <td><strong>Posições e Preço Médio (PETR4)</strong></td>
                <td>Aprovado</td>
                <td><strong>Aprovado</strong></td>
                <td>Cálculos de patrimônio e rentabilidade consistentes para operações padrão.</td>
            </tr>
            <tr>
                <td><strong>Quebra de Layout em Alertas</strong></td>
                <td>Reprovado (DEF-01)</td>
                <td><strong>Reprovado (DEF-01)</strong></td>
                <td>Defeito não corrigido: texto longo continua vazando do card e gerando scroll.</td>
            </tr>
            <tr>
                <td><strong>Unicidade de Carteiras</strong></td>
                <td>Reprovado (DEF-03)</td>
                <td><strong>Reprovado (DEF-02)</strong></td>
                <td>Defeito não corrigido: sistema permite clonar inclusive "Minha Carteira".</td>
            </tr>
            <tr>
                <td><strong>Validação Preventiva de Lançamentos</strong></td>
                <td>Não auditada em Qtd 0</td>
                <td><strong>Reprovado (DEF-03)</strong></td>
                <td>Botão Salvar permanece ativo para Qtd 0 e data sem restrição <code>max</code> visível.</td>
            </tr>
        </tbody>
    </table>

    <h3 style="font-size: 10pt; color: #0F172A; margin-top: 14px;">Recomendações Técnicas de Engenharia:</h3>
    <ol style="font-size: 8.5pt; color: #334155; padding-left: 18px; line-height: 1.5;">
        <li><strong>Contenção CSS em Alertas (DEF-01):</strong> Definir <code>maxLength</code> na edição e aplicar <code>overflow-wrap: anywhere</code> / <code>break-all</code> no container textual do card.</li>
        <li><strong>Unicidade de Carteiras (DEF-02):</strong> Criar constraint <code>UNIQUE (user_id, LOWER(TRIM(nome)))</code> no PostgreSQL/Supabase e validar o nome no formulário antes da submissão.</li>
        <li><strong>Validação Reativa de Lançamentos (DEF-03):</strong> Desabilitar o botão <code>Salvar</code> enquanto <code>quantidade &le; 0</code> ou <code>valorTotal &le; 0</code>, adicionar <code>max={{dataAtual}}</code> no campo de data e definir <code>maxBarSize</code> no gráfico de consolidação de aportes.</li>
    </ol>

</body>
</html>
"""

    weasyprint.HTML(string=html_content).write_pdf(PDF_PATH)
    print(f"[OK] PDF gerado em: {PDF_PATH}")

if __name__ == "__main__":
    print("Iniciando geração dos relatórios da 4ª Bateria do Valora...")
    generate_markdown()
    generate_docx()
    generate_pdf()
    print("Todos os relatórios foram gerados com sucesso!")

