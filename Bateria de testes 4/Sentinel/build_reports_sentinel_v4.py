# -*- coding: utf-8 -*-
"""
Script de Geração dos Relatórios da 4ª Bateria de Testes do Sentinel (v4.0)
Gera os formatos Markdown (.md), Microsoft Word (.docx) e Adobe PDF (.pdf)
Atende às instruções da UNIFAN: Bloco 3 (Execução) e Bloco 4 (Registro de Defeitos).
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
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Sentinel.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Sentinel.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes Sentinel V4.pdf")

# Imagens de evidências
IMG_DEF01 = os.path.join(EVIDENCIAS_DIR, "DEF01_usuarios_email_ficticio_gmailll_persistente.png")
IMG_DEF02 = os.path.join(EVIDENCIAS_DIR, "DEF02_responsaveis_estouro_notas_entrega_persistente.png")
IMG_DEF03 = os.path.join(EVIDENCIAS_DIR, "DEF03_entregar_computador_status_inutilizavel.png")
IMG_OK_WRAP = os.path.join(EVIDENCIAS_DIR, "OK_ficha_mac0001_detalhes_wrap.png")
IMG_OK_POSTOS = os.path.join(EVIDENCIAS_DIR, "OK_postos_ocupado_pessoa2.png")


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

**Sistema Avaliado:** Sentinel: ITAM + RMM (Gestão de Ativos de TI e Monitoramento Remoto)  
**Versão Avaliada:** 4.0 (Quarta Bateria de Testes / Homologação Web e Registro de Defeitos)  
**Ambiente de Teste:** Web Local / Produção (SentinelWeb — React 19 / Vite / Node.js)  
**Credenciais de Acesso Utilizadas:** E-mail: `admin@sentinel.com` | Senha: `admin` *(Perfil Administrador)*  
**Data da Execução:** 11 de novembro de 2026  
**Autores do Sistema Avaliado:** Paulo Eduardo Almeida da Silva e João Pedro Azevedo  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos de Software (ERS Sentinel v1.1 - 02/11/2026), Relatório da 3ª Bateria (v3.0 - 06/11/2026) e Instrução Normativa PDS Bloco 3 e Bloco 4  

---

## 1. Caracterização do Sistema e Metodologia

O **Sentinel** é uma plataforma corporativa integrada para Gestão de Ativos de TI (*ITAM*) e Monitoramento e Gerenciamento Remoto (*RMM*), abrangendo controle de ciclo de vida de computadores, postos de trabalho, estoque, licenças de software, gestão de colaboradores e governança de usuários administradores e técnicos.

### Objetivos da 4ª Bateria:
1. **Reverificação dos Defeitos da 3ª Bateria:** Reavaliar o cadastro de usuários com domínios tipográficos (`RF-004`, antigo `DEF-01`), o tratamento de strings extensas na ficha de ativos (`RF-010`/`RF-015`, antigo `DEF-02`) e a contenção visual de notas na entrega de computadores (`RF-012`/`RF-015`, antigo `DEF-03`, agora na aba `Responsáveis`).
2. **Validação de Regras de Custódia e Ciclo de Vida (`RF-012`, `RN-007`, `RN-026`):** Testar a entrega de computador (`MAC 0001`) verificando a coerência do `Status após a entrega` e validar o bloqueio de desativação/exclusão de colaborador que possui equipamento vinculado.
3. **Homologação do Módulo de Postos de Trabalho (`RF-018`, `RF-020`):** Validar o cadastro de novo posto (`N`) e a atribuição de ocupante (`PESSOA2`) com atualização dos indicadores de ocupação.

---

## 2. Bloco 3: Especificação e Execução dos Testes

Abaixo apresenta-se o quadro consolidado dos **7 casos de teste** executados na versão 4.0 pelo perfil Administrador (`admin@sentinel.com`):

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-001<br>RF-006 | Autenticação com `admin@sentinel.com` / `admin` e navegação entre `Computadores`, `Postos`, `Colaboradores` e `Usuários`. | Manter sessão administrativa autenticada e carregar rotas e totalizadores sem erros. | Sessão ativa com acesso completo e renderização estável dos módulos avaliados. | **Aprovado** | — |
| **CT-02** | RF-010<br>RNF-004 | Cadastro do computador `MAC 0001` (`MacBook Air`, série `49856934857`, `Número do pedido` com sequência extensa de dígitos `1`, `Valor: R$ 0,10`) e abertura da ficha. | Persistir o computador e aplicar quebra automática de linha na grade de detalhes sem estouro lateral. | Ativo cadastrado e exibido com quebra limpa em 2 linhas no campo `Número do pedido` *(form ainda sem máscara/limite de dígitos)*. Evidência: `OK_ficha_mac0001_detalhes_wrap.png`. | **Aprovado** | — |
| **CT-03** | RF-012<br>RN-007 | Em `MAC 0001` → `Entregar computador`, selecionar `Colaborador: PESSOA2`, definir `Status após a entrega = Inutilizável` e confirmar entrega (`11/11/2026`). | Impedir entrega vinculada ao status `Inutilizável`, restringindo a custódia ativa a estados operacionais válidos. | Sistema permitiu concluir a entrega marcando o computador como `● Inutilizável` enquanto exibe `Responsáveis: PESSOA2`. | **Reprovado** | **DEF-03** *(Novo)* |
| **CT-04** | RF-012<br>RF-015<br>RNF-004 | **Reteste V3 DEF-03:** Inserir sequência contínua sem espaços (`sssss...`) no campo `Notas` de `Entregar computador` (`MAC 0001`) e verificar aba `Responsáveis`. | Limitar caracteres e aplicar quebra de palavra CSS mantendo o texto contido dentro do card de `PESSOA2`. | Embora a aba `Posse` tenha sido renomeada para `Responsáveis`, a nota contínua ainda rompe a borda direita do card e vaza fora da tela. | **Reprovado** | **DEF-02** *(Persistente)* |
| **CT-05** | RN-026<br>RN-001 | Em `Colaboradores`, tentar desativar e/ou excluir o colaborador que possui computador vinculado sob sua responsabilidade. | Bloquear desativação e exclusão enquanto houver ativo vinculado em posse do colaborador. | O sistema bloqueou corretamente a desativação/exclusão do colaborador vinculado ao computador, garantindo integridade referencial. | **Aprovado** | — |
| **CT-06** | RF-018<br>RF-020 | Em `Postos`, cadastrar o posto `N` (`Depósito de TI`) via `Novo posto` e vincular `PESSOA2` (`Turno: S`, `Data: 11/11/2026`) via `Adicionar ao posto`. | Criar o posto (`Sem uso`), atualizar para `Ocupado` com `PESSOA2` e recalcular os KPIs (`Ocupados: 1`, `Sem uso: 0`). | Fluxo concluído com atualização imediata da tabela e KPIs (`Turno` em texto livre conforme `RF-020`; obs.: `Nome` aceitou 1 caractere `"N"`). Evidência: `OK_postos_ocupado_pessoa2.png`. | **Aprovado** | — |
| **CT-07** | RF-004<br>RF-005<br>RNF-006 | **Reteste V3 DEF-01:** Em `Gestão > Usuários`, cadastrar novo usuário (`teste teste`, cargo `Técnico`) com e-mail fictício/tipográfico contendo múltiplas letras `"l"` (`teste@gmaillll.com`, análogo a `gmailll`). | Rejeitar domínios tipográficos/inexistentes ou exigir ativação prévia por e-mail antes de ativar a conta. | Sistema aceitou o cadastro sem bloqueio, mantendo 4 usuários ativos — `TESTE` (`teste@gmailll.com`) e o novo `teste teste` (`@gmaillll.com`, `Senha temporária`). | **Reprovado** | **DEF-01** *(Persistente)* |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (DEF-01 — Persistente da 3ª Bateria)
* **Título:** Cadastro de usuários continua aceitando e-mails fictícios com domínio tipográfico inválido (`@gmailll` / `@gmaillll.com`) sem validação rigorosa nem confirmação.
* **Caso de Teste Relacionado:** CT-07
* **Requisitos Violados:** RF-004 (Gestão de usuários), RF-005 (Definição e envio de senha via e-mail) e RNF-006 (Segurança e integridade cadastral).
* **Ambiente de Ocorrência:** Módulo `Gestão > Usuários` (`+ Novo usuário`).
* **Passos para Reprodução:**
  1. Autenticar-se com a conta administradora (`admin@sentinel.com` / `admin`).
  2. Acessar **Gestão > Usuários** no menu lateral esquerdo.
  3. Clicar no botão **+ Novo usuário**, informar Nome `teste teste`, Cargo `Técnico` e inserir e-mail com erro tipográfico evidente em domínio (`teste@gmaillll.com`, variante de `gmailll`).
  4. Salvar o formulário e consultar a tabela de usuários.
* **Resultado Esperado:** O sistema deve validar o domínio do e-mail (rejeitando typosquatting evidente ou domínios sem registro MX válido) e exigir confirmação/ativação antes de tornar a conta operacional.
* **Resultado Obtido:** O defeito registrado na 3ª bateria (`TESTE` — `teste@gmailll.com`) persiste na versão 4.0: foi possível cadastrar um novo usuário (`teste teste`, badge `Senha temporária`, status `● Ativo`), elevando a listagem para 4 contas ativas com endereços tipográficos inexistentes.
* **Impacto no Sistema:** Criação de contas operacionais inacessíveis para envio de senha temporária/recuperação (`RF-005`) e risco de envio de credenciais para domínios maliciosos semelhantes (*typosquatting*).
* **Evidência do Defeito:**
  * `evidencias/DEF01_usuarios_email_ficticio_gmailll_persistente.png`
* **Severidade:** **Média** (Vulnerabilidade cadastral e perda de entregabilidade de credenciais, persistente entre versões).
* **Prioridade:** **Alta** (Risco de integridade de acesso administrativo e técnico).
* **Status:** **Aberto** *(Persistente desde V3.0)*

---

### 🔴 Defeito 02 (DEF-02 — Persistente da 3ª Bateria)
* **Título:** Observação contínua sem espaços no campo `Notas` da entrega de computador rompe o card de custódia e vaza horizontalmente na aba `Responsáveis`.
* **Caso de Teste Relacionado:** CT-04
* **Requisitos Violados:** RF-012 (Entrega de ativo), RF-015 (Ficha do ativo — aba de posse/responsáveis) e RNF-004 (Usabilidade, responsividade e integridade visual).
* **Ambiente de Ocorrência:** Ficha do Computador (`MAC 0001`) → Aba **`Responsáveis`** (antiga aba `Posse`).
* **Passos para Reprodução:**
  1. Abrir a ficha do computador `MAC 0001` e clicar em **Entregar**.
  2. Selecionar o colaborador `PESSOA2` e informar datas de entrega/devolução (`11/11/2026`).
  3. No campo **Notas**, inserir sequência contínua de letras sem espaços (`ssssssss...`).
  4. Confirmar a entrega e acessar a aba **Responsáveis 1** na ficha do ativo.
* **Resultado Esperado:** Limitar o tamanho de entrada no formulário (`maxLength`) e aplicar quebra forçada de linha via CSS (`overflow-wrap: anywhere` / `break-all`) dentro do card de `PESSOA2`, preservando a largura do container.
* **Resultado Obtido:** Embora a aba `Posse` da V3 tenha sido renomeada para `Responsáveis`, o defeito de layout permanece sem correção: a linha `desde 11/11/2026 · devolução prevista para 11/11/2026 · ssssssss...` ultrapassa a borda direita do card e transborda para fora dos limites visíveis da tela.
* **Impacto no Sistema:** Quebra visual severa da aba de rastreabilidade de posse do ativo e surgimento de rolagem horizontal indesejada na ficha do equipamento.
* **Evidência do Defeito:**
  * `evidencias/DEF02_responsaveis_estouro_notas_entrega_persistente.png`
* **Severidade:** **Média** (Quebra de layout persistente que degrada a visualização da custódia do ativo).
* **Prioridade:** **Alta** (Correção recorrente pendente desde a bateria anterior).
* **Status:** **Aberto** *(Persistente desde V3.0)*

---

### 🔴 Defeito 03 (DEF-03 — Novo na 4ª Bateria)
* **Título:** Sistema permite entregar computador a colaborador atribuindo `Status após a entrega = Inutilizável`, gerando estado operacional contraditório de custódia ativa.
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RF-012 (Entrega de ativo) e RN-007 (Status na posse — coerência de ciclo de vida do ativo entregue).
* **Ambiente de Ocorrência:** Ficha do Computador (`MAC 0001`) → Drawer **`Entregar computador`** e cabeçalho da ficha do ativo.
* **Passos para Reprodução:**
  1. Cadastrar ou selecionar o computador disponível `MAC 0001` (`Apple MacBook Air`, série `49856934857`).
  2. Clicar no botão **Entregar** na ficha do ativo.
  3. Selecionar `Colaborador: PESSOA2`, alterar o seletor **Status após a entrega** para **`Inutilizável`**, informar `Devolução prevista: 11/11/2026` e `Data da entrega: 11/11/2026`.
  4. Confirmar a entrega e inspecionar o cabeçalho e a aba **Responsáveis** da ficha de `MAC 0001`.
* **Resultado Esperado:** Embora a `RN-007` permita escolha de status na entrega (vedando explicitamente status de estoque), a operação de entregar equipamento em custódia/empréstimo a colaborador não deve permitir definir o status pós-entrega como `Inutilizável`, restringindo a lista a estados compatíveis com uso ativo ou exigindo fluxo específico de manutenção/baixa antes de qualquer vínculo de posse.
* **Resultado Obtido:** O formulário aceitou a combinação `Colaborador: PESSOA2` com `Status após a entrega: Inutilizável` e prazo de devolução prevista. Na ficha resultante (`MAC 0001`), o equipamento passa a exibir simultaneamente **`Status: ● Inutilizável`** e **`Responsáveis: PESSOA2`**, com posse aberta ativa e botão `Devolver`.
* **Observação Complementar:** No modal `Novo computador`, o campo `Número do pedido` aceitou dezenas de dígitos contínuos (`1111...`) sem limite/máscara e `Valor da compra: R$ 0,10`, embora a grade da ficha já contenha a string com quebra em 2 linhas.
* **Evidência do Defeito:**
  * `evidencias/DEF03_entregar_computador_status_inutilizavel.png` *(Seleção no drawer de entrega)*
  * Estado resultante visível na Figura 2 (`evidencias/DEF02_responsaveis_estouro_notas_entrega_persistente.png`, cabeçalho `Status: ● Inutilizável` + `Responsáveis: PESSOA2`)
* **Severidade:** **Alta** (Inconsistência de regra de negócio e corrupção semântica do ciclo de vida do patrimônio).
* **Prioridade:** **Alta** (Impede integridade confiável entre métricas de ativos inutilizáveis e ativos em uso).
* **Status:** **Aberto** *(Novo achado na V4.0)*

---

## 4. Indicadores de Qualidade e Conformidade (ISTQB & ISO/IEC 25010)

### 4.1 Métricas de Execução da 4ª Bateria
* **Total de Casos de Teste Mapeados e Executados:** 7
* **Casos de Teste Aprovados:** 4 (57,1%) — `CT-01`, `CT-02`, `CT-05`, `CT-06`
* **Casos de Teste Reprovados:** 3 (42,9%) — `CT-03`, `CT-04`, `CT-07`
* **Casos de Teste Bloqueados:** 0 (0,0%)
* **Total de Defeitos Registrados:** 3 (`DEF-01` e `DEF-02` persistentes da V3.0; `DEF-03` novo achado da V4.0)

### 4.2 Análise Comparativa de Evolução (v3.0 vs v4.0)

| Aspecto Auditado | 3ª Bateria (v3.0) | 4ª Bateria (v4.0) | Parecer Evolutivo |
| :--- | :---: | :---: | :--- |
| **Bloqueio de Colaborador com Ativo (`RN-026`)** | Não testado diretamente | **Aprovado (`CT-05`)** | Sistema barrou corretamente a desativação e exclusão de colaborador com computador vinculado. |
| **Postos de Trabalho e Ocupantes (`RF-018`/`RF-020`)** | Não auditado em campo | **Aprovado (`CT-06`)** | Cadastro do posto `N` e vinculação de `PESSOA2` atualizaram KPIs e tabela corretamente. |
| **Quebra de Texto na Ficha Detalhes (`DEF-02` V3)** | Reprovado (`Notas` V3) | **Mitigado na Grade (`CT-02`)** | Campo `Notas` em Detalhes não foi retestado diretamente; porém, `Número do pedido` longo aplicou quebra em 2 linhas com sucesso. |
| **Validação de E-mail em Usuários (`RF-004`)** | Reprovado (`DEF-01` V3) | **Reprovado (`DEF-01` V4)** | **Não corrigido:** aceitou novo cadastro `teste teste` com domínio tipográfico (`@gmaillll.com`), ao lado de `TESTE` (`teste@gmailll.com`). |
| **Estouro de Notas na Entrega (`Posse` → `Responsáveis`)** | Reprovado (`DEF-03` V3) | **Reprovado (`DEF-02` V4)** | **Não corrigido:** aba foi renomeada para `Responsáveis`, mas cadeia contínua (`ssss...`) segue rompendo o card lateralmente. |
| **Coerência de Status na Entrega (`RF-012`/`RN-007`)** | Entrega padrão `EM USO` | **Reprovado (`DEF-03` V4)** | **Novo achado:** entrega aceitou `Status após a entrega = Inutilizável`, mantendo ativo inutilizável com responsável ativo. |

### 4.3 Parecer Técnico e Recomendações de Engenharia
O **Sentinel** demonstrou evolução positiva na proteção referencial de colaboradores com ativos vinculados (`RN-026` aprovado), na operação do módulo de `Postos` (`RF-018`/`RF-020`) e na contenção visual da grade principal da ficha de computadores. Contudo, dois defeitos da 3ª bateria permanecem sem correção (`DEF-01` em Usuários e `DEF-02` na aba `Responsáveis`), acompanhados de uma brecha crítica de regra de negócio na transição de status durante a entrega (`DEF-03`).

Recomenda-se à equipe de desenvolvimento:
1. **Sanar imediatamente DEF-01 (Validação de E-mail e Ativação):** Bloquear domínios tipográficos ou inexistentes no cadastro de usuários (verificação MX no backend + confirmação obrigatória ou alerta no frontend antes de ativar `Senha temporária`).
2. **Sanar imediatamente DEF-02 (Contenção CSS em `Responsáveis`):** Limitar o input `Notas` da entrega (`maxLength={255}`) e aplicar `break-all` / `overflow-wrap: anywhere` + `min-w-0` no container flex/card da aba `Responsáveis`.
3. **Corrigir DEF-03 (Restrição de Status em `Entregar computador`):** Filtrar as opções de `Status após a entrega` no backend e na UI para permitir apenas estados compatíveis com custódia ativa (vedando tanto status de estoque/`Disponível` quanto `Inutilizável`).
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

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_title = p_title.add_run("Relatório de Testes de Software — 4ª Bateria")
    run_title.font.size = Pt(20)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = p_sub.add_run("Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)\nSistema Sentinel: ITAM + RMM — Versão 4.0")
    run_sub.font.size = Pt(12)
    run_sub.font.bold = True
    run_sub.font.color.rgb = RGBColor(0x25, 0x63, 0xEB)

    meta_table = doc.add_table(rows=7, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Sistema Avaliado:", "Sentinel: ITAM + RMM (Gestão de Ativos de TI e Monitoramento Remoto)"),
        ("Versão / Ambiente:", "4.0 (Quarta Bateria — SentinelWeb React 19 / Vite / Node.js)"),
        ("Credenciais de Teste:", "Administrador — E-mail: admin@sentinel.com | Senha: admin"),
        ("Data da Execução:", "11 de novembro de 2026"),
        ("Autores do Sistema:", "Paulo Eduardo Almeida da Silva e João Pedro Azevedo"),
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

    h1 = doc.add_paragraph()
    r = h1.add_run("1. INTRODUÇÃO E ESCOPO DA AVALIAÇÃO")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    doc.add_paragraph(
        "Este laudo formaliza os resultados da 4ª Bateria de Testes do sistema Sentinel: ITAM + RMM (Versão 4.0), executada com perfil Administrador (admin@sentinel.com). "
        "A bateria concentrou-se no reteste dos defeitos pendentes da 3ª bateria (cadastro de usuários com domínio tipográfico e estouro horizontal na aba de posse/responsáveis), "
        "na validação de regras de custódia e integridade referencial (RN-007, RN-026) e na homologação do módulo de Postos de Trabalho (RF-018, RF-020)."
    )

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
        ("CT-01\n(RF-001, RF-006)", "Autenticação com admin@sentinel.com / admin e navegação entre módulos.", "Manter sessão administrativa ativa e carregar módulos sem erros.", "Login e navegação entre Computadores, Postos, Colaboradores e Usuários estáveis.", "Aprovado"),
        ("CT-02\n(RF-010, RNF-004)", "Cadastro de MAC 0001 com Número do pedido longo e conferência na ficha.", "Persistir ativo e aplicar quebra automática de linha na grade Detalhes.", "Cadastrado com quebra em 2 linhas no Número do pedido (input ainda sem limite/máscara).", "Aprovado"),
        ("CT-03\n(RF-012, RN-007)", "Entrega de MAC 0001 para PESSOA2 selecionando Status após a entrega = Inutilizável.", "Restringir opções de entrega impedindo vínculo de custódia com status Inutilizável.", "Sistema concluiu entrega deixando MAC 0001 como Inutilizável com Responsáveis: PESSOA2.", "Reprovado"),
        ("CT-04\n(RF-012, RF-015)", "Reteste V3 DEF-03: entrega de MAC 0001 com Notas contínuas ('sssss...') em Responsáveis.", "Limitar caracteres e quebrar linha mantendo o texto dentro do card de custódia.", "Aba renomeada para Responsáveis, mas texto contínuo ainda rompe o card para fora da tela.", "Reprovado"),
        ("CT-05\n(RN-026, RN-001)", "Tentativa de desativar/excluir colaborador que possui computador vinculado.", "Bloquear desativação e exclusão enquanto houver equipamento sob posse.", "Sistema barrou corretamente a desativação/exclusão do colaborador com computador.", "Aprovado"),
        ("CT-06\n(RF-018, RF-020)", "Criação do posto N (Depósito de TI) e vínculo de PESSOA2 (Turno S, 11/11/2026).", "Cadastrar posto Sem uso, vincular ocupante e atualizar KPIs para Ocupado.", "Posto criado e ocupado (Total 1, Ocupados 1, Sem uso 0); Turno livre conforme RF-020.", "Aprovado"),
        ("CT-07\n(RF-004, RNF-006)", "Reteste V3 DEF-01: criar usuário 'teste teste' com domínio tipográfico '@gmaillll.com'.", "Bloquear e-mail com domínio tipográfico inválido ou exigir verificação prévia.", "Sistema criou a conta 'teste teste' ativa ao lado de 'TESTE' (teste@gmailll.com).", "Reprovado"),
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

    h3 = doc.add_paragraph()
    r = h3.add_run("3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS DETECTADOS")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    defects = [
        (
            "🔴 Registro de Defeito: DEF-01 (Persistente da 3ª Bateria)",
            [
                ("Título:", "Cadastro de usuários continua aceitando e-mails fictícios com domínio tipográfico inválido (@gmailll / @gmaillll.com) sem validação rigorosa nem confirmação."),
                ("Caso de Teste / Requisitos:", "CT-07 — RF-004, RF-005 e RNF-006"),
                ("Passos para Reprodução:", "1. Acessar Gestão > Usuários com o perfil admin@sentinel.com.\n2. Clicar em '+ Novo usuário'.\n3. Cadastrar 'teste teste' (Técnico) com domínio tipográfico '@gmaillll.com' (variante de gmailll).\n4. Salvar e verificar a listagem de usuários."),
                ("Resultado Esperado:", "Rejeitar domínios inválidos/tipográficos e exigir ativação antes de efetivar a conta."),
                ("Resultado Obtido:", "O defeito persiste desde a V3.0: conta 'teste teste' criada como Ativa (Senha temporária) ao lado do registro anterior TESTE (teste@gmailll.com)."),
                ("Severidade / Prioridade / Status:", "Severidade: Média | Prioridade: Alta | Status: Aberto (Persistente desde V3.0)")
            ],
            IMG_DEF01,
            "Figura 1: Evidência do Defeito DEF-01 — Listagem de Usuários exibindo a conta anterior TESTE (teste@gmailll.com) e o novo usuário 'teste teste' aceito com domínio tipográfico inválido."
        ),
        (
            "🔴 Registro de Defeito: DEF-02 (Persistente da 3ª Bateria)",
            [
                ("Título:", "Observação contínua sem espaços no campo Notas da entrega de computador rompe o card de custódia e vaza horizontalmente na aba Responsáveis."),
                ("Caso de Teste / Requisitos:", "CT-04 — RF-012, RF-015 e RNF-004"),
                ("Passos para Reprodução:", "1. Abrir a ficha de MAC 0001 e clicar em 'Entregar'.\n2. Selecionar PESSOA2 e preencher o campo 'Notas' com cadeia contínua sem espaços ('ssssssss...').\n3. Salvar e abrir a aba 'Responsáveis'."),
                ("Resultado Esperado:", "Limitar o input (maxLength) e aplicar overflow-wrap: anywhere / break-all para conter o texto dentro do card de PESSOA2."),
                ("Resultado Obtido:", "A aba Posse foi renomeada para Responsáveis, mas o texto contínuo ainda rompe a borda direita do card e transborda para fora da área visível."),
                ("Severidade / Prioridade / Status:", "Severidade: Média | Prioridade: Alta | Status: Aberto (Persistente desde V3.0)")
            ],
            IMG_DEF02,
            "Figura 2: Evidência do Defeito DEF-02 (e estado resultante de DEF-03) — Card de PESSOA2 na aba Responsáveis rompido pelo texto contínuo, além do cabeçalho marcando Status Inutilizável simultâneo à custódia ativa."
        ),
        (
            "🔴 Registro de Defeito: DEF-03 (Novo Achado na 4ª Bateria)",
            [
                ("Título:", "Sistema permite entregar computador a colaborador atribuindo 'Status após a entrega = Inutilizável', gerando estado operacional contraditório."),
                ("Caso de Teste / Requisitos:", "CT-03 — RF-012 e RN-007"),
                ("Passos para Reprodução:", "1. Na ficha de MAC 0001 (Disponível), clicar em 'Entregar'.\n2. Selecionar Colaborador 'PESSOA2' e definir 'Status após a entrega' como 'Inutilizável'.\n3. Informar Data da entrega e Devolução prevista (11/11/2026) e confirmar."),
                ("Resultado Esperado:", "Restringir os status válidos no ato da entrega a estados compatíveis com custódia ativa, impedindo entregar equipamento marcado como Inutilizável."),
                ("Resultado Obtido:", "Entrega aceita normalmente, resultando na ficha com Status '● Inutilizável' simultâneo a 'Responsáveis: PESSOA2' e vínculo aberto com prazo de devolução."),
                ("Severidade / Prioridade / Status:", "Severidade: Alta | Prioridade: Alta | Status: Aberto (Novo)")
            ],
            IMG_DEF03,
            "Figura 3: Evidência do Defeito DEF-03 — Drawer 'Entregar computador' permitindo selecionar Status após a entrega = Inutilizável para entrega a PESSOA2 (estado resultante exibido na Figura 2)."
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

    # Evidências Complementares de Casos Aprovados
    h_ok = doc.add_paragraph()
    r = h_ok.add_run("EVIDÊNCIAS COMPLEMENTARES DE CASOS APROVADOS (BLOCO 3)")
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x06, 0x5F, 0x46)

    for img_path, cap in [
        (IMG_OK_WRAP, "Figura 4 (CT-02 Aprovado): Ficha do computador MAC 0001 demonstrando quebra automática em 2 linhas no campo 'Número do pedido' na grade Detalhes."),
        (IMG_OK_POSTOS, "Figura 5 (CT-06 Aprovado): Módulo Postos após criação de 'N' e vinculação de 'PESSOA2', exibindo Status '● Ocupado' e KPIs atualizados.")
    ]:
        if os.path.exists(img_path):
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.add_run().add_picture(img_path, width=Inches(5.6))
            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r_cap = p_cap.add_run(cap)
            r_cap.font.size = Pt(9)
            r_cap.font.italic = True
            r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    h4 = doc.add_paragraph()
    r = h4.add_run("4. INDICADORES DE QUALIDADE E PARECER TÉCNICO")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    doc.add_paragraph(
        "Métricas da 4ª Bateria:\n"
        "• Total de Casos de Teste Executados: 7\n"
        "• Casos Aprovados: 4 (57,1%) — CT-01, CT-02, CT-05 (RN-026) e CT-06 (Postos)\n"
        "• Casos Reprovados: 3 (42,9%) — CT-03 (DEF-03), CT-04 (DEF-02) e CT-07 (DEF-01)\n"
        "• Total de Defeitos Registrados: 3 (DEF-01 e DEF-02 persistentes da V3.0; DEF-03 novo)\n\n"
        "Recomendações de Engenharia de Software:\n"
        "1. Validação de Domínio e Ativação em Usuários (DEF-01): Implementar checagem DNS/MX de domínios no backend e bloqueio preventivo contra typosquatting comum no frontend.\n"
        "2. Contenção CSS e maxLength em Responsáveis (DEF-02): Limitar caracteres nas notas de entrega e aplicar break-all / overflow-wrap: anywhere com min-w-0 nos cards.\n"
        "3. Restrição de Status em Entregar computador (DEF-03): Impedir no backend e UI que entregas a colaboradores/postos recebam status 'Inutilizável' ou de estoque."
    )

    doc.save(DOCX_PATH)
    print(f"[OK] DOCX gerado em: {DOCX_PATH}")


def generate_pdf():
    b64_def01 = get_base64_image(IMG_DEF01)
    b64_def02 = get_base64_image(IMG_DEF02)
    b64_def03 = get_base64_image(IMG_DEF03)
    b64_ok_wrap = get_base64_image(IMG_OK_WRAP)
    b64_ok_postos = get_base64_image(IMG_OK_POSTOS)

    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Relatório de Testes de Software — 4ª Bateria — Sentinel</title>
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
                content: "Sentinel: ITAM + RMM v4.0 — 4ª Bateria de Testes (UNIFAN / PDS)";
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
            max-height: 260px;
            border-radius: 4px;
            border: 1px solid #CBD5E1;
        }}

        .evidence-caption {{
            font-size: 7.5pt;
            color: #475569;
            font-style: italic;
            margin-top: 4px;
        }}

        .ok-grid {{
            display: table;
            width: 100%;
            table-layout: fixed;
            border-spacing: 8px 0;
            margin: 6px 0 10px 0;
        }}

        .ok-col {{
            display: table-cell;
            width: 50%;
            background-color: #F0FDF4;
            border: 1px solid #86EFAC;
            border-radius: 6px;
            padding: 6px;
            text-align: center;
            vertical-align: top;
        }}

        .ok-img {{
            max-width: 98%;
            max-height: 155px;
            border-radius: 4px;
            border: 1px solid #CBD5E1;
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
            <td class="meta-val"><strong>Sentinel: ITAM + RMM</strong></td>
            <td class="meta-label">Versão / Ambiente:</td>
            <td class="meta-val">4.0 (SentinelWeb — React 19 / Vite / Node.js)</td>
        </tr>
        <tr>
            <td class="meta-label">Credenciais Testadas:</td>
            <td class="meta-val"><code>admin@sentinel.com</code> / <code>admin</code> (Admin)</td>
            <td class="meta-label">Data da Execução:</td>
            <td class="meta-val">11 de novembro de 2026</td>
        </tr>
        <tr>
            <td class="meta-label">Autores do Sistema:</td>
            <td class="meta-val">Paulo Eduardo Almeida da Silva e João Pedro Azevedo</td>
            <td class="meta-label">Avaliador / Curso:</td>
            <td class="meta-val">Gustavo de Almeida Sousa — PDS / UNIFAN (Profª. Dianne Dias Silva)</td>
        </tr>
    </table>

    <h2>1. Caracterização do Sistema e Metodologia</h2>
    <p>
        O <strong>Sentinel: ITAM + RMM</strong> é uma plataforma corporativa integrada de Gestão de Ativos de TI e Monitoramento Remoto destinada ao controle de computadores, postos de trabalho, estoque de periféricos, licenças de software, colaboradores e contas administrativas.
    </p>
    <p>
        Na <strong>4ª Bateria de Testes (v4.0)</strong>, os testes executados com o usuário administrador (<code>admin@sentinel.com</code>) auditaram a persistência dos defeitos reportados na 3ª bateria (cadastro de usuários com domínio tipográfico e estouro horizontal na aba de custódia), validaram regras críticas de vínculo e integridade (<code>RN-007</code> e <code>RN-026</code>) e homologaram o fluxo de <code>Postos</code> (<code>RF-018</code> e <code>RF-020</code>).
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
                <td><strong>CT-01</strong><br><span style="color:#64748B;">RF-001, RF-006</span></td>
                <td>Autenticar com <code>admin@sentinel.com</code> / <code>admin</code> e navegar pelos módulos principais.</td>
                <td>Preservar sessão administrativa com carregamento íntegro de tabelas e KPIs.</td>
                <td>Sessão autenticada estável e navegação funcional entre todas as telas auditadas.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-02</strong><br><span style="color:#64748B;">RF-010, RNF-004</span></td>
                <td>Cadastrar computador <code>MAC 0001</code> (MacBook Air) informando <code>Número do pedido</code> contínuo longo e valor <code>R$ 0,10</code>.</td>
                <td>Persistir o computador e quebrar strings extensas na grade de Detalhes sem overflow.</td>
                <td>Ficha exibiu <code>Número do pedido</code> quebrado em 2 linhas corretamente <em>(form ainda aceita dígitos sem limite)</em>.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-03</strong><br><span style="color:#64748B;">RF-012, RN-007</span></td>
                <td>Em <code>Entregar computador</code> (<code>MAC 0001</code>), selecionar <code>PESSOA2</code> com <code>Status após a entrega = Inutilizável</code>.</td>
                <td>Restringir estados da entrega para impedir posse ativa com status <code>Inutilizável</code>.</td>
                <td>Entrega concluída mantendo <code>Status: ● Inutilizável</code> ao lado de <code>Responsáveis: PESSOA2</code>.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-04</strong><br><span style="color:#64748B;">RF-012, RF-015, RNF-004</span></td>
                <td><strong>Reteste V3 DEF-03:</strong> Inserir cadeia contínua (<code>sssss...</code>) nas <code>Notas</code> de entrega e abrir aba <code>Responsáveis</code>.</td>
                <td>Limitar caracteres e quebrar linha CSS mantendo texto contido dentro do card de posse.</td>
                <td>Aba <code>Posse</code> foi renomeada para <code>Responsáveis</code>, mas o texto ainda rompe o card lateralmente.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-05</strong><br><span style="color:#64748B;">RN-026, RN-001</span></td>
                <td>Tentar desativar e/ou excluir colaborador que possui computador vinculado em custódia.</td>
                <td>Bloquear desativação e exclusão enquanto houver equipamento sob posse ativa.</td>
                <td>Sistema barrou corretamente a desativação/exclusão de colaborador com computador.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-06</strong><br><span style="color:#64748B;">RF-018, RF-020</span></td>
                <td>Criar posto <code>N</code> (<code>Depósito de TI</code>) e vincular ocupante <code>PESSOA2</code> com <code>Turno: S</code> em <code>11/11/2026</code>.</td>
                <td>Cadastrar posto (<code>Sem uso</code>), vincular ocupante e atualizar KPIs para <code>Ocupado</code>.</td>
                <td>Posto criado e ocupado (<code>Total: 1</code>, <code>Ocupados: 1</code>); <code>Turno</code> livre conforme <code>RF-020</code>.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-07</strong><br><span style="color:#64748B;">RF-004, RF-005, RNF-006</span></td>
                <td><strong>Reteste V3 DEF-01:</strong> Cadastrar usuário <code>teste teste</code> (Técnico) com domínio tipográfico (<code>@gmaillll.com</code>).</td>
                <td>Rejeitar domínio tipográfico inválido e exigir verificação antes da ativação da conta.</td>
                <td>Sistema aceitou o cadastro ativo ao lado de <code>TESTE</code> (<code>teste@gmailll.com</code>).</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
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
                <td><strong>Cadastro de usuários continua aceitando e-mails fictícios com domínio tipográfico inválido (<code>@gmailll</code> / <code>@gmaillll.com</code>) sem validação nem confirmação.</strong></td>
            </tr>
            <tr>
                <td class="defect-label">Caso / Requisitos:</td>
                <td>CT-07 — Requisitos Violados: RF-004, RF-005 e RNF-006</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. Acessar <strong>Gestão &gt; Usuários</strong> autenticado com <code>admin@sentinel.com</code>.<br>
                    2. Clicar em <strong>+ Novo usuário</strong>, preencher Nome <code>teste teste</code> e Cargo <code>Técnico</code>.<br>
                    3. Informar e-mail com erro tipográfico em domínio (<code>teste@gmaillll.com</code>, variante de <code>gmailll</code>) e salvar.
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>Rejeitar domínios tipográficos/inexistentes (checagem MX/sanitização) e exigir ativação prévia por e-mail antes de habilitar o acesso.</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>O defeito da V3.0 persiste: o sistema criou a nova conta <code>teste teste</code> como <code>Ativo</code> (tag <code>Senha temporária</code>), somando 4 usuários ativos junto à conta anterior <code>TESTE</code> (<code>teste@gmailll.com</code>).</td>
            </tr>
            <tr>
                <td class="defect-label">Classificação Técnica:</td>
                <td><strong>Severidade:</strong> Média &nbsp;|&nbsp; <strong>Prioridade:</strong> Alta &nbsp;|&nbsp; <strong>Status:</strong> Aberto (Persistente)</td>
            </tr>
        </table>
        <div class="evidence-box">
            <img class="evidence-img" src="{b64_def01}" alt="DEF-01 Evidência">
            <div class="evidence-caption">Figura 1: Evidência do Defeito DEF-01 — Listagem de Usuários exibindo TESTE (teste@gmailll.com) e o novo cadastro teste teste aceito com domínio tipográfico inválido.</div>
        </div>
    </div>

    <div style="page-break-before: always;"></div>

    <!-- DEF-02 -->
    <div class="defect-card">
        <div class="defect-header">🔴 Registro de Defeito: DEF-02 (Persistente da 3ª Bateria)</div>
        <table class="defect-grid">
            <tr>
                <td class="defect-label">Título:</td>
                <td><strong>Observação contínua sem espaços no campo <code>Notas</code> da entrega rompe o card de custódia e vaza horizontalmente na aba <code>Responsáveis</code>.</strong></td>
            </tr>
            <tr>
                <td class="defect-label">Caso / Requisitos:</td>
                <td>CT-04 — Requisitos Violados: RF-012, RF-015 e RNF-004</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. Abrir a ficha de <code>MAC 0001</code> e clicar em <strong>Entregar</strong>.<br>
                    2. Selecionar <code>PESSOA2</code>, preencher datas (<code>11/11/2026</code>) e inserir sequência contínua (<code>sssss...</code>) em <strong>Notas</strong>.<br>
                    3. Confirmar entrega e inspecionar o cartão na aba <strong>Responsáveis</strong>.
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>Impor <code>maxLength</code> no campo de notas e aplicar CSS <code>overflow-wrap: anywhere</code> / <code>break-all</code> mantendo o conteúdo dentro do card.</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>A antiga aba <code>Posse</code> foi renomeada para <code>Responsáveis</code>, porém o texto contínuo ainda rompe a largura do card de <code>PESSOA2</code> e transborda para fora da tela.</td>
            </tr>
            <tr>
                <td class="defect-label">Classificação Técnica:</td>
                <td><strong>Severidade:</strong> Média &nbsp;|&nbsp; <strong>Prioridade:</strong> Alta &nbsp;|&nbsp; <strong>Status:</strong> Aberto (Persistente)</td>
            </tr>
        </table>
        <div class="evidence-box">
            <img class="evidence-img" src="{b64_def02}" alt="DEF-02 Evidência">
            <div class="evidence-caption">Figura 2: Evidência do Defeito DEF-02 (e estado resultante de DEF-03) — Card de PESSOA2 rompido horizontalmente pela nota contínua, exibindo simultaneamente Status: ● Inutilizável e Responsáveis: PESSOA2.</div>
        </div>
    </div>

    <div style="page-break-before: always;"></div>

    <!-- DEF-03 -->
    <div class="defect-card">
        <div class="defect-header">🔴 Registro de Defeito: DEF-03 (Novo Achado na 4ª Bateria)</div>
        <table class="defect-grid">
            <tr>
                <td class="defect-label">Título:</td>
                <td><strong>Sistema permite entregar computador a colaborador atribuindo <code>Status após a entrega = Inutilizável</code>, gerando estado operacional contraditório.</strong></td>
            </tr>
            <tr>
                <td class="defect-label">Caso / Requisitos:</td>
                <td>CT-03 — Requisitos Violados: RF-012 e RN-007</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. Na ficha de <code>MAC 0001</code> (status <code>Disponível</code>), clicar em <strong>Entregar</strong>.<br>
                    2. Selecionar Colaborador <code>PESSOA2</code> e definir <strong>Status após a entrega</strong> como <code>Inutilizável</code>.<br>
                    3. Preencher <code>Data da entrega</code> e <code>Devolução prevista</code> (<code>11/11/2026</code>), confirmar e revisar a ficha do ativo.
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>Bloquear a seleção de <code>Inutilizável</code> no fluxo de entrega de ativo em custódia (assim como status de estoque), permitindo apenas estados válidos de posse operacional ativa.</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>O sistema aceitou entregar o equipamento como <code>Inutilizável</code>; a ficha de <code>MAC 0001</code> passa a exibir simultaneamente <code>Status: ● Inutilizável</code> e <code>Responsáveis: PESSOA2</code> com posse aberta (Figura 2).</td>
            </tr>
            <tr>
                <td class="defect-label">Classificação Técnica:</td>
                <td><strong>Severidade:</strong> Alta &nbsp;|&nbsp; <strong>Prioridade:</strong> Alta &nbsp;|&nbsp; <strong>Status:</strong> Aberto (Novo)</td>
            </tr>
        </table>
        <div class="evidence-box">
            <img class="evidence-img" src="{b64_def03}" alt="DEF-03 Evidência">
            <div class="evidence-caption">Figura 3: Evidência do Defeito DEF-03 — Drawer 'Entregar computador' aceitando Status após a entrega = Inutilizável (estado resultante registrado na Figura 2).</div>
        </div>
    </div>

    <div style="page-break-before: always;"></div>

    <h2>4. Evidências Complementares (Bloco 3) e Indicadores de Qualidade</h2>
    <div class="ok-grid">
        <div class="ok-col">
            <img class="ok-img" src="{b64_ok_wrap}" alt="CT-02 Evidência">
            <div class="evidence-caption">Figura 4 (CT-02 Aprovado): Grade de Detalhes quebrando corretamente string longa em <code>Número do pedido</code> em 2 linhas.</div>
        </div>
        <div class="ok-col">
            <img class="ok-img" src="{b64_ok_postos}" alt="CT-06 Evidência">
            <div class="evidence-caption">Figura 5 (CT-06 Aprovado): Módulo Postos após criação do posto <code>N</code> e atribuição de <code>PESSOA2</code> (<code>● Ocupado</code>).</div>
        </div>
    </div>

    <div class="summary-box">
        <strong>Estatísticas da 4ª Bateria de Testes:</strong><br>
        • Total de Cenários Avaliados: <strong>7</strong> &nbsp;|&nbsp; Aprovados: <strong>4 (57,1%)</strong> — inclui bloqueio <code>RN-026</code> e fluxo de <code>Postos</code> &nbsp;|&nbsp; Reprovados: <strong>3 (42,9%)</strong><br>
        • Defeitos Registrados: <strong>3</strong> (<code>DEF-01</code> e <code>DEF-02</code> persistentes da V3.0; <code>DEF-03</code> novo achado de regra de negócio na entrega).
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
                <td><strong>Bloqueio de Colaborador em Uso (RN-026)</strong></td>
                <td>Não testado isolado</td>
                <td><strong>Aprovado (CT-05)</strong></td>
                <td>Desativação e exclusão devidamente bloqueadas enquanto há computador vinculado.</td>
            </tr>
            <tr>
                <td><strong>Gestão de Postos e Ocupação (RF-018/RF-020)</strong></td>
                <td>Não testado</td>
                <td><strong>Aprovado (CT-06)</strong></td>
                <td>Cadastro do posto <code>N</code> e vinculação de <code>PESSOA2</code> refletidos nos KPIs.</td>
            </tr>
            <tr>
                <td><strong>Quebra de Texto na Grade de Detalhes</strong></td>
                <td>Reprovado (DEF-02 V3)</td>
                <td><strong>Mitigado na Grade</strong></td>
                <td><code>Número do pedido</code> longo quebrou em 2 linhas; campo <code>Notas</code> de Detalhes não retestado isoladamente.</td>
            </tr>
            <tr>
                <td><strong>E-mail Tipográfico em Usuários (RF-004)</strong></td>
                <td>Reprovado (DEF-01 V3)</td>
                <td><strong>Reprovado (DEF-01)</strong></td>
                <td><strong>Não corrigido:</strong> novo usuário <code>teste teste</code> cadastrado com domínio <code>@gmaillll.com</code>.</td>
            </tr>
            <tr>
                <td><strong>Notas Contínuas na Aba Responsáveis</strong></td>
                <td>Reprovado (DEF-03 V3)</td>
                <td><strong>Reprovado (DEF-02)</strong></td>
                <td><strong>Não corrigido:</strong> aba renomeada para <code>Responsáveis</code>, mas card segue quebrando com texto contínuo.</td>
            </tr>
            <tr>
                <td><strong>Status após a Entrega = Inutilizável</strong></td>
                <td>Entrega padrão</td>
                <td><strong>Reprovado (DEF-03)</strong></td>
                <td><strong>Novo achado:</strong> sistema permitiu entregar ativo inutilizável a colaborador com prazo de devolução.</td>
            </tr>
        </tbody>
    </table>

    <h3 style="font-size: 9.5pt; color: #0F172A; margin-top: 10px;">Recomendações Técnicas de Engenharia:</h3>
    <ol style="font-size: 8pt; color: #334155; padding-left: 18px; line-height: 1.4;">
        <li><strong>Validação Estrita de E-mail (DEF-01):</strong> Verificar existência de domínio (MX) no backend e bloquear erros tipográficos comuns antes de ativar contas temporárias.</li>
        <li><strong>Contenção CSS e maxLength em Responsáveis (DEF-02):</strong> Aplicar <code>maxLength</code> no campo Notas da entrega e <code>overflow-wrap: anywhere</code> / <code>break-all</code> com <code>min-w-0</code> no card de custódia.</li>
        <li><strong>Regra de Transição de Status na Entrega (DEF-03):</strong> Bloquear no backend e no seletor de entrega os status <code>Inutilizável</code> e de estoque quando o ativo estiver sendo entregue a colaborador ou posto.</li>
    </ol>

</body>
</html>
"""

    weasyprint.HTML(string=html_content).write_pdf(PDF_PATH)
    print(f"[OK] PDF gerado em: {PDF_PATH}")


if __name__ == "__main__":
    print("Iniciando geração dos relatórios da 4ª Bateria do Sentinel...")
    generate_markdown()
    generate_docx()
    generate_pdf()
    print("Todos os relatórios foram gerados com sucesso!")

