# -*- coding: utf-8 -*-
"""
Script de Geração dos Relatórios da 4ª Bateria de Testes do Urbanize (v4.0)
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
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Urbanize.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Urbanize.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes Urbanize V4.pdf")

# Imagens de evidências
IMG_DEF01 = os.path.join(EVIDENCIAS_DIR, "DEF01_solicitacoes_status_dropdown_texto_desaparece_tema_claro.png")
IMG_DEF02 = os.path.join(EVIDENCIAS_DIR, "DEF02_atendimento_suporte_status_dropdown_escuro_incompativel_ilegivel.png")
IMG_DEF03 = os.path.join(EVIDENCIAS_DIR, "DEF03_editar_usuario_data_nascimento_futura_telefone_ficticio.png")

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
    content = """# Relatório de Testes de Software — 4ª Bateria (v4.0)

**Sistema Avaliado:** Urbanize — Sistema de Gestão Urbana e Solicitações de Serviços Públicos  
**Versão Avaliada:** 4.0 (Quarta Bateria de Testes / Homologação Web e Registro de Defeitos)  
**Ambiente de Teste:** Produção Web ([https://urbanize-pds-painelweb.vercel.app/](https://urbanize-pds-painelweb.vercel.app/))  
**Data da Execução:** 09 de novembro de 2026  
**Autores do Sistema Avaliado:** Alexandry Vieira Garcia, Phelipe Vieira Guimarães, Iury Rodrigues Correia de Siqueira e Letícia Rezende Souza (Equipe Urbanize)  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos de Software (ERS Urbanize v1.0) e Relatório da 3ª Bateria de Testes (Novembro/2026)  

---

## 1. Caracterização do Sistema e Metodologia

O **Urbanize** é uma plataforma distribuída multi-tenant de gestão urbana voltada a prefeituras e órgãos públicos municipais. A solução integra cidadãos a gestores e equipes operacionais de campo para triagem, despacho, execução e acompanhamento de ordens de serviços urbanos (limpeza de lotes baldios, remoção de entulhos, reparo de iluminação pública, controle de vetores). A arquitetura é composta por módulo mobile cidadão (Flutter/React Native), API backend (Node.js/TypeScript/PostgreSQL) e painel web administrativo responsivo com controle de acesso baseado em papéis (RBAC: ADMIN, MANAGER, DEPARTMENT_MANAGER e EXECUTOR).

### Objetivos da 4ª Bateria:
1. **Auditoria de Usabilidade e Acessibilidade Visual (WCAG 2.1 AA / RNF-004 e RNF-016):** Inspecionar o comportamento das interfaces no **Modo Claro**, avaliando quebras de contraste tipográfico em controles interativos e menus suspensos de filtragem.
2. **Consistência de Design System e Padrões de Tema:** Verificar se componentes dinâmicos (menus dropdowns) herdam adequadamente as classes e variáveis de cores do tema ativo, evitando misturas desordenadas de estilos claros e escuros.
3. **Integridade Cadastral e Validação Temporal em Formulários Administrativos (RF-062 / RNF-005):** Avaliar a robustez do modal de edição de usuários frente a dados anômalos, como datas de nascimento futuras e números de telefone com DDDs inexistentes (`00`).
4. **Verificação de Regressão e Retestes Anteriores:** Confirmar a manutenção da integridade na gestão de municípios e controle de autenticação do perfil ADMIN.

---

## 2. Bloco 3: Especificação e Execução dos Testes

Abaixo apresenta-se o quadro consolidado dos 6 casos de teste executados na versão 4.0:

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-023<br>RNF-005 | Reteste de Gestão Municipal: Verificar seletor fechado de 27 UFs federativas e fluxo de inativação/ativação com modal de confirmação. | Manter restrição estrita às 27 UFs válidas brasileiras e permitir inativar/ativar municípios com consistência de estado. | Gestão de municípios segue operando perfeitamente com as 27 UFs e confirmações seguras. | **Aprovado** | *Reteste Homologado com Sucesso* |
| **CT-02** | RNF-004<br>RNF-016<br>RF-064 | Seleção de filtros de Status na tela "Solicitações" com o Tema Claro ativado no painel administrativo. | As opções do menu suspenso devem apresentar contraste legível em todos os estados (repouso, hover e selecionado), sem sumiço de textos. | No tema claro, as palavras somem ao selecionar os status devido a texto branco renderizado sobre fundo branco. | **Reprovado** | **DEF-01** |
| **CT-03** | RNF-004<br>RNF-016<br>RF-064 | Abertura do menu suspenso de filtro de Status na tela "Atendimento e Suporte" no Tema Claro. | O dropdown deve renderizar container com tema claro compatível e tipografia escura de alto contraste (&ge; 4.5:1). | O menu abre com fundo escuro/preto dissonante do tema claro e opções em cinza escuro praticamente ilegíveis. | **Reprovado** | **DEF-02** |
| **CT-04** | RF-062<br>RNF-005<br>RNF-013 | Edição de usuário na aba "Usuários" informando data de nascimento futura (`26/11/2026`) e telefone com DDD `00` (`(00) 00002-0000`). | O formulário deve bloquear a submissão, impedindo datas futuras para nascimento e exigindo DDD brasileiro válido (11 a 99). | O sistema aceitou a data futura (17 dias à frente) e o telefone fictício com DDD 00, salvando com êxito no banco de dados. | **Reprovado** | **DEF-03** |
| **CT-05** | RF-001<br>RF-064 | Autenticação do perfil ADMIN com credenciais oficiais (`admin@email.com` / `Admin1706@Urbanize`). | Acesso liberado ao painel administrativo com token JWT armazenado e proteção de rotas privadas. | Login efetuado com sucesso e rotas administrativas liberadas com perfil ADMIN. | **Aprovado** | — |
| **CT-06** | RF-035<br>RNF-014 | Navegação e interação com chamados georreferenciados na tela "Mapa". | Renderizar mapa interativo com marcadores de solicitações urbanas nos respectivos bairros. | Mapa carregou fluidamente com marcadores clicáveis exibindo os dados das ordens de serviço. | **Aprovado** | — |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (DEF-01)
* **Título:** Desaparecimento de palavras e opções de filtro no tema claro na tela de Solicitações devido à quebra de contraste tipográfico (texto branco sobre fundo branco).
* **Caso de Teste Relacionado:** CT-02
* **Requisitos Violados:** RNF-004 (Design de Interface e Usabilidade), RNF-016 (Acessibilidade Visual / WCAG 2.1 AA - Critério 1.4.3 Contraste Mínimo 4.5:1) e RF-064 (Painel Web do Administrador).
* **Ambiente de Ocorrência:** Painel Web Administrativo (`/solicitacoes`), Perfil ADMIN, Tema Claro ativo.
* **Passos para Reprodução:**
  1. Acessar o painel web do Urbanize e efetuar login com o perfil ADMIN (`admin@email.com`).
  2. Certificar-se de que o interruptor de modo escuro no menu lateral esquerdo está desligado (**Tema Claro** ativo).
  3. Navegar até a aba **Solicitações** no menu lateral.
  4. Clicar no seletor suspenso de **Status** (ao lado do campo de busca textual).
  5. Mover o cursor do mouse ou tentar selecionar os status disponíveis na lista ("Recebida", "Em análise", "Em andamento", etc.).
  6. Observar o comportamento dos textos e das opções renderizadas.
* **Resultado Esperado:** O componente deve manter contraste visual adequado em todos os estados de interação: fundo branco com tipografia grafite escura em repouso, e plano de fundo contrastante (verde/cinza escuro) com texto de alta legibilidade no foco/seleção, em conformidade com as diretrizes de acessibilidade WCAG 2.1 AA (contraste $\ge 4.5:1$).
* **Resultado Obtido:** Ao tentar selecionar os status no tema claro, as palavras somem ou tornam-se completamente invisíveis, pois a cor da tipografia é forçada para branco (`#ffffff`) sobre o plano de fundo também branco do dropdown. No tema escuro, a visualização opera normalmente porque o fundo é escuro, comprovando a ausência de tratamento condicional das classes de estilo para o tema claro.
* **Impacto no Sistema:** Prejudica diretamente a rotina de triagem do administrador e gestor municipal, que não conseguem discernir qual filtro de status está sendo acionado para filtrar as ordens de serviço da cidade.
* **Evidência do Defeito:**
  * `evidencias/DEF01_solicitacoes_status_dropdown_texto_desaparece_tema_claro.png`
* **Severidade:** **Média** (Defeito visual e de acessibilidade que compromete a usabilidade do filtro operacional principal).
* **Prioridade:** **Alta** (Urgente para a navegabilidade do painel web administrativo).
* **Status:** **Aberto**

---

### 🔴 Defeito 02 (DEF-02)
* **Título:** Seletor de status da tela de Atendimento e Suporte renderiza container escuro incompatível com o tema claro e opções com tipografia em cinza escuro ilegível.
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RNF-004 (Consistência Visual e Padrões de Design), RNF-016 (Acessibilidade WCAG 2.1 AA - Legibilidade e Contraste) e RF-064 (Interface Web de Atendimento ao Cidadão).
* **Ambiente de Ocorrência:** Painel Web Administrativo (`/atendimento`), Perfil ADMIN, Tema Claro ativo.
* **Passos para Reprodução:**
  1. No painel web com o **Tema Claro** ativo, clicar na aba **Atendimento e Suporte** no menu lateral.
  2. Localizar a barra de filtros superiores ("Buscar por protocolo ou conteúdo...", "Todos os status", "Todos os tipos", "Todas as categorias").
  3. Clicar sobre o filtro suspenso **Todos os status**.
  4. Analisar a paleta de cores aplicada ao menu aberto e a legibilidade das opções de atendimento.
* **Resultado Esperado:** Estando a aplicação configurada no Tema Claro, o menu suspenso deve manter coerência visual com o restante da página (fundo branco/gelo com bordas suaves e tipografia escura legível), assegurando harmonia estética e legibilidade imediata das opções.
* **Resultado Obtido:** O container do menu suspenso abre com coloração preta/antracite escura (`#1f2937` / `#111827`), criando uma quebra estética grosseira com a página clara. Além disso, as opções internas ("Novo", "Em atendimento", "Aguardando cidadão", "Resolvido", "Encerrado", "Cancelado") utilizam tipografia cinza escuro sobre fundo preto (`#374151` sobre `#111827`), resultando em taxa de contraste inferior a 1.5:1, tornando as opções extremamente difíceis de ler e discernir.
* **Impacto no Sistema:** Viola gravemente as diretrizes de design system da aplicação, gerando estranheza visual e dificultando a localização rápida de protocolos de atendimento abertos pelos munícipes.
* **Evidência do Defeito:**
  * `evidencias/DEF02_atendimento_suporte_status_dropdown_escuro_incompativel_ilegivel.png`
* **Severidade:** **Média** (Quebra de consistência entre temas e severa violação de acessibilidade visual).
* **Prioridade:** **Alta** (Necessária para unificar a experiência do usuário nos módulos de atendimento).
* **Status:** **Aberto**

---

### 🔴 Defeito 03 (DEF-03)
* **Título:** Modal de edição de usuário aceita e persiste data de nascimento futura e telefone fictício com DDD inexistente (`00`).
* **Caso de Teste Relacionado:** CT-04
* **Requisitos Violados:** RF-062 (Gestão de Perfis e Usuários no Painel Administrativo), RNF-005 (Integridade de Dados e Validação Cadastral) e RNF-013 (Mensagens Claras para Campos Inválidos).
* **Ambiente de Ocorrência:** Painel Web Administrativo (`/usuarios`), Modal "Editar usuário", Perfil ADMIN.
* **Passos para Reprodução:**
  1. Acessar a aba **Usuários** no menu lateral esquerdo.
  2. Localizar qualquer usuário cadastrado e clicar na ação de edição (**Editar**).
  3. No modal "Editar usuário", alterar o campo **Nome** para `fsdafasfasf` (11/80 caracteres).
  4. No campo **Telefone**, digitar uma sequência fictícia com DDD nulo: `(00) 00002-0000`.
  5. No campo **Data de nascimento**, selecionar ou digitar a data futura `26/11/2026` (sendo a data do teste `09/11/2026`).
  6. Observar que o botão **Salvar alterações** permanece ativo e clicável em verde.
  7. Clicar em **Salvar alterações** e inspecionar o retorno do sistema.
* **Resultado Esperado:** O formulário deve validar estritamente as regras de negócio cadastrais no frontend e backend:
  - Data de nascimento: impor restrição `max={hoje}` e bloquear datas futuras, exibindo alerta: *"A data de nascimento não pode ser posterior à data atual"*.
  - Telefone: exigir DDD nacional válido (11 a 99, recusando `00` ou prefixos inexistentes) e rejeitar sequências genéricas (`00000-0000`).
  - O botão "Salvar alterações" deve ser desabilitado enquanto houver campos inválidos.
* **Resultado Obtido:** O sistema aceitou todas as entradas inconsistentes sem emitir qualquer advertência ou bloqueio, permitindo a gravação com sucesso de um usuário nascido no futuro e com telefone fictício no banco de dados governamental.
* **Impacto no Sistema:** Corrupção da base de dados com informações flagrantemente ilegítimas, gerando inconsistências jurídicas em cadastros municipais e inviabilizando canais de notificação por SMS/WhatsApp.
* **Evidência do Defeito:**
  * `evidencias/DEF03_editar_usuario_data_nascimento_futura_telefone_ficticio.png`
* **Severidade:** **Alta** (Compromete a integridade referencial e confiabilidade do cadastro de usuários).
* **Prioridade:** **Alta** (Urgente para saneamento de regras de validação no frontend e na API).
* **Status:** **Aberto**

---

## 4. Indicadores de Qualidade e Conformidade (ISTQB & ISO/IEC 25010)

### 4.1 Métricas de Execução da 4ª Bateria
* **Total de Casos de Teste Mapeados e Executados:** 6
* **Casos de Teste Aprovados:** 3 (50,0%)
* **Casos de Teste Reprovados:** 3 (50,0%)
* **Casos de Teste Bloqueados:** 0 (0,0%)
* **Total de Defeitos Críticos Registrados:** 3 (DEF-01, DEF-02 e DEF-03)

### 4.2 Análise Comparativa de Evolução (v3.0 vs v4.0)

| Aspecto Auditado | 3ª Bateria (v3.0) | 4ª Bateria (v4.0) | Parecer Técnico Evolutivo |
| :--- | :---: | :---: | :--- |
| **Gestão Municipal (27 UFs)** | Aprovado | **Aprovado** | Estabilidade mantida com integridade de UFs. |
| **Filtro de Status (Solicitações)** | Reprovado (Hover) | **Reprovado (DEF-01)** | O problema de texto branco sobre fundo branco persiste no tema claro. |
| **Filtro de Atendimento e Suporte** | Não auditado em detalhe | **Reprovado (DEF-02)** | Dropdown com estilo escuro e texto quase invisível no tema claro. |
| **Validação de Edição de Usuários** | Não auditada com data futura | **Reprovado (DEF-03)** | Aceite de data futura (26/11/2026) e telefone com DDD 00. |
| **Autenticação e Sessão ADMIN** | Aprovado | **Aprovado** | Sessão JWT e rotas administrativas protegidas com sucesso. |

### 4.3 Parecer Técnico e Recomendações de Engenharia
A plataforma **Urbanize** apresenta excelente robustez em suas regras territoriais e no controle de sessões administrativas. No entanto, os testes da 4ª bateria evidenciam que a transição entre temas (Claro/Escuro) sofre com acoplamento incorreto de classes de estilização CSS/Tailwind nos menus suspensos (`select` customizados), além da ausência de validações defensivas no formulário de edição de usuários.

Recomenda-se à equipe técnica do Urbanize:
1. **Refatoração dos Menus Suspensos no Tailwind CSS:** Utilizar classes contextuais baseadas em `dark:` (ex: `bg-white text-gray-900 border-gray-200 dark:bg-gray-800 dark:text-gray-100 dark:border-gray-700`) tanto no dropdown de Solicitações quanto no de Atendimento e Suporte, eliminando fundos pretos estáticos e garantindo contraste WCAG AA superior a 4.5:1.
2. **Validação Temporal e Sanitização Cadastral:** Adicionar no frontend React a restrição `max={new Date().toISOString().split('T')[0]}` no input de data de nascimento e máscara com validação de DDD oficial no campo de telefone.
3. **Validação Estrita no Backend (API REST):** No schema do Zod/Joi da rota `PUT /users/:id`, rejeitar qualquer data de nascimento no futuro (`date.max(new Date())`) e validar o padrão de telefone com regex oficial brasileira (`/^\([1-9]{2}\)\s[0-9]{4,5}-[0-9]{4}$/`), retornando código HTTP `400 Bad Request` em caso de dados inválidos.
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
    run_title.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A) # Slate 900

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = p_sub.add_run("Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)\nSistema Urbanize — Versão 4.0 (Painel Web Administrativo)")
    run_sub.font.size = Pt(12)
    run_sub.font.bold = True
    run_sub.font.color.rgb = RGBColor(0x16, 0xA3, 0x4A) # Green 600

    # Metadados
    meta_table = doc.add_table(rows=6, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Sistema Avaliado:", "Urbanize — Sistema de Gestão Urbana e Solicitações Públicas"),
        ("Versão do Sistema:", "4.0 (Quarta Bateria de Testes / Painel Web Administrativo)"),
        ("Data da Execução:", "09 de novembro de 2026"),
        ("Autores do Sistema:", "Alexandry Vieira Garcia, Phelipe Vieira Guimarães, Iury Rodrigues Correia de Siqueira e Letícia Rezende Souza"),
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
        set_cell_background(c0, "F0FDF4") # Emerald 50
        set_cell_background(c1, "F8FAFC") # Slate 50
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
        "Este relatório formaliza a 4ª Bateria de Testes do sistema Urbanize (Versão 4.0), conduzida no ambiente web administrativo de produção sob as credenciais de Administrador (ADMIN). A bateria focou na auditoria de acessibilidade visual e contraste no Modo Claro, na consistência de design system de componentes dinâmicos (menus dropdowns de status) e na integridade cadastral de formulários de edição de usuários (validação temporal e de formato de telefone)."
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
        ("CT-01\n(RF-023, RNF-005)", "Reteste de Municípios: Seletor fechado de 27 UFs e modal de inativação.", "Manter as 27 UFs legítimas e alternância segura de status municipal.", "Gestão de municípios operando com integridade e estabilidade.", "Aprovado"),
        ("CT-02\n(RNF-004, RNF-016)", "Seleção de filtros de status na aba 'Solicitações' no Modo Claro.", "Opções visíveis com contraste adequado sem sumiço de textos.", "Palavras somem ao selecionar opções devido a texto branco em fundo branco.", "Reprovado"),
        ("CT-03\n(RNF-004, RNF-016)", "Abertura de filtro de status em 'Atendimento e Suporte' no Modo Claro.", "Menu com fundo claro compatível e tipografia escura de alto contraste.", "Menu abre com fundo preto dissonante e opções em cinza escuro ilegíveis.", "Reprovado"),
        ("CT-04\n(RF-062, RNF-005)", "Edição de usuário com data futura ('26/11/2026') e telefone com DDD 00.", "Impor limite temporal max=hoje e exigir DDD brasileiro válido.", "Sistema permitiu salvar data futura e telefone com DDD 00.", "Reprovado"),
        ("CT-05\n(RF-001, RF-064)", "Autenticação com credenciais ADMIN e proteção de rotas via JWT.", "Acesso ao painel administrativo com rotas privadas liberadas.", "Login efetuado com sucesso e rotas administrativas protegidas.", "Aprovado"),
        ("CT-06\n(RF-035, RNF-014)", "Navegação por chamados georreferenciados na tela 'Mapa'.", "Renderizar mapa interativo com marcadores de ocorrências urbanas.", "Mapa carregou perfeitamente com marcadores nos setores cadastrados.", "Aprovado"),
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
    r = p_def1.add_run("🔴 Registro de Defeito: DEF-01")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    def1_details = [
        ("Título:", "Desaparecimento de palavras e opções de filtro no tema claro na tela de Solicitações devido à quebra de contraste tipográfico (texto branco sobre fundo branco)."),
        ("Passos para Reprodução:", "1. Acessar o painel web como ADMIN com o Modo Claro ativo.\n2. Ir para a aba 'Solicitações'.\n3. Clicar no filtro 'Status'.\n4. Mover o cursor ou tentar selecionar as opções.\n5. Observar o sumiço dos textos."),
        ("Resultado Esperado:", "O menu suspenso deve manter alto contraste (fundo claro com texto escuro), sem texto branco camuflado sobre fundo branco."),
        ("Resultado Obtido:", "As palavras somem ao selecionar os status por estarem com tipografia branca sobre o fundo branco do menu."),
        ("Severidade:", "Média"),
        ("Prioridade:", "Alta"),
        ("Status:", "Aberto")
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
        doc.add_picture(IMG_DEF01, width=Inches(5.0))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figura 1: Evidência do Defeito DEF-01 — Tela 'Solicitações' no Modo Claro com opções de status desaparecendo por quebra de contraste.")
        r_cap.font.size = Pt(9)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    doc.add_paragraph()

    # DEF-02
    p_def2 = doc.add_paragraph()
    r = p_def2.add_run("🔴 Registro de Defeito: DEF-02")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    def2_details = [
        ("Título:", "Seletor de status da tela de Atendimento e Suporte renderiza container escuro incompatível com o tema claro e opções com tipografia em cinza escuro ilegível."),
        ("Passos para Reprodução:", "1. No painel web com o Modo Claro ativo, abrir 'Atendimento e Suporte'.\n2. Clicar no menu suspenso 'Todos os status'.\n3. Inspecionar as cores do container e dos textos das opções."),
        ("Resultado Esperado:", "O menu deve harmonizar com o tema claro (fundo claro e tipografia escura com contraste >= 4.5:1)."),
        ("Resultado Obtido:", "O dropdown abre com fundo preto e opções em cinza escuro, tornando o texto quase invisível e quebrando o layout claro."),
        ("Severidade:", "Média"),
        ("Prioridade:", "Alta"),
        ("Status:", "Aberto")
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
        doc.add_picture(IMG_DEF02, width=Inches(5.0))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figura 2: Evidência do Defeito DEF-02 — Tela 'Atendimento e Suporte' com dropdown preto destoante e tipografia ilegível no tema claro.")
        r_cap.font.size = Pt(9)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    doc.add_paragraph()

    # DEF-03
    p_def3 = doc.add_paragraph()
    r = p_def3.add_run("🔴 Registro de Defeito: DEF-03")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    def3_details = [
        ("Título:", "Modal de edição de usuário aceita e persiste data de nascimento futura e telefone fictício com DDD inexistente ('00')."),
        ("Passos para Reprodução:", "1. Ir para a aba 'Usuários' e clicar em [Editar] em um usuário.\n2. No campo 'Telefone', inserir '(00) 00002-0000'.\n3. No campo 'Data de nascimento', selecionar a data futura '26/11/2026'.\n4. Clicar em 'Salvar alterações'."),
        ("Resultado Esperado:", "O sistema deve bloquear a gravação, rejeitar datas de nascimento futuras e exigir DDD válido brasileiro (11 a 99)."),
        ("Resultado Obtido:", "O sistema aceitou e salvou com sucesso a data futura e o telefone fictício com DDD 00 sem qualquer barreira."),
        ("Severidade:", "Alta"),
        ("Prioridade:", "Alta"),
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
        doc.add_picture(IMG_DEF03, width=Inches(3.8))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figura 3: Evidência do Defeito DEF-03 — Modal 'Editar usuário' permitindo salvar data de nascimento futura (26/11/2026) e telefone com DDD 00.")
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
        "• Total de Defeitos Críticos Registrados: 3 (DEF-01, DEF-02 e DEF-03)\n\n"
        "Recomendações de Engenharia de Software:\n"
        "1. Classes Contextuais no Tailwind: Empregar variantes 'dark:' nos dropdowns de Solicitações e Atendimento para garantir alto contraste nos temas Claro e Escuro.\n"
        "2. Validação Temporal de Nascimento: Impor max={hoje} no input date e validação no schema da API rejeitando datas futuras.\n"
        "3. Validação de DDD Nacional: Restringir o campo de telefone a DDDs oficiais (11 a 99) e rejeitar '00' ou sequências fictícias."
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
    <title>Relatório de Testes de Software — 4ª Bateria — Urbanize</title>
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
                content: "Urbanize v4.0 — 4ª Bateria de Testes (UNIFAN / PDS)";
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
            border-bottom: 2.5px solid #16A34A;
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
            color: #16A34A;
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
            background-color: #F0FDF4;
            font-weight: bold;
            color: #15803D;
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
            max-width: 82%;
            max-height: 250px;
            border-radius: 6px;
            border: 1px solid #D1D5DB;
        }}

        .evidence-img-modal {{
            max-width: 50%;
            max-height: 260px;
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
            border-left: 4px solid #16A34A;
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
            <td class="meta-val"><strong>Urbanize — Sistema de Gestão Urbana e Solicitações Públicas</strong></td>
            <td class="meta-label">Versão Avaliada:</td>
            <td class="meta-val">4.0 (Quarta Bateria — Painel Web Administrativo / RBAC)</td>
        </tr>
        <tr>
            <td class="meta-label">Data da Execução:</td>
            <td class="meta-val">09 de novembro de 2026</td>
            <td class="meta-label">Autores do Sistema:</td>
            <td class="meta-val">Alexandry Vieira Garcia, Phelipe Vieira Guimarães, Iury Rodrigues Correia de Siqueira e Letícia Rezende Souza</td>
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
        O <strong>Urbanize</strong> é uma plataforma governamental multi-tenant concebida para aproximar munícipes do poder público local, viabilizando o registro, triagem e execução de demandas de zeladoria urbana. Composto por aplicativo mobile e retaguarda web administrativa em nuvem, o sistema suporta fluxos com controle estrito de privilégios para Administradores, Gestores Municipais, Secretários de Obras e Executores de Campo.
    </p>
    <p>
        Na <strong>4ª Bateria de Testes</strong>, a auditoria concentrou-se na inspeção de usabilidade sob o perfil <strong>ADMIN</strong> no <strong>Tema Claro</strong> (WCAG 2.1 AA / RNF-016), na avaliação da consistência de design system dos menus de filtro e na higienização de dados em formulários de edição cadastral (RF-062).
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
                <td><strong>CT-01</strong><br><span style="color:#64748B;">RF-023<br>RNF-005</span></td>
                <td><strong>Reteste de Municípios:</strong> Verificar seletor fechado com as 27 UFs brasileiras e modal de inativação/ativação.</td>
                <td>Manter exclusivamente UFs legítimas e alternar status com diálogo de confirmação seguro.</td>
                <td>Gestão de municípios opera com integridade nas 27 UFs e confirmação eficaz.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-02</strong><br><span style="color:#64748B;">RNF-004<br>RNF-016</span></td>
                <td><strong>Filtro de Status em Solicitações:</strong> Abrir e selecionar status no menu suspenso com Tema Claro ativo.</td>
                <td>Apresentar opções com alto contraste (fundo claro com texto escuro), sem texto branco camuflado.</td>
                <td>As palavras somem ao selecionar os status devido a texto branco renderizado sobre fundo branco.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-03</strong><br><span style="color:#64748B;">RNF-004<br>RNF-016</span></td>
                <td><strong>Filtro de Atendimento e Suporte:</strong> Abrir o menu de status na tela de Atendimento no Tema Claro.</td>
                <td>Exibir container harmonizado com o tema claro e opções legíveis com contraste &ge; 4.5:1.</td>
                <td>Dropdown abre com fundo preto dissonante e opções em cinza escuro quase invisíveis.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-04</strong><br><span style="color:#64748B;">RF-062<br>RNF-005</span></td>
                <td><strong>Edição de Usuário:</strong> Salvar data de nascimento futura (<code>26/11/2026</code>) e telefone com DDD 00 (<code>(00) 00002-0000</code>).</td>
                <td>Impor restrição temporal <code>max=hoje</code> e validar lista de DDDs oficiais, bloqueando a submissão.</td>
                <td>Sistema aceitou e persistiu a data futura e o telefone fictício com DDD 00 no banco de dados.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-05</strong><br><span style="color:#64748B;">RF-001<br>RF-064</span></td>
                <td><strong>Autenticação ADMIN:</strong> Login com credenciais oficiais (<code>admin@email.com</code> / <code>Admin1706@Urbanize</code>).</td>
                <td>Autenticar e redirecionar ao dashboard com token JWT e permissões de Administrador.</td>
                <td>Login realizado com sucesso e rotas administrativas protegidas liberadas.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-06</strong><br><span style="color:#64748B;">RF-035<br>RNF-014</span></td>
                <td><strong>Mapa Georreferenciado:</strong> Navegar e visualizar ocorrências urbanas nos setores municipais.</td>
                <td>Renderizar mapa com marcadores interativos e dados dos chamados nos setores.</td>
                <td>Mapa carregou fluidamente com exibição adequada dos pontos mapeados.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
        </tbody>
    </table>

    <div style="page-break-before: always;"></div>

    <h2>3. Bloco 4: Registro e Classificação de Defeitos</h2>

    <!-- DEF-01 -->
    <div class="defect-card">
        <div class="defect-header">🔴 Registro de Defeito: DEF-01</div>
        <table class="defect-grid">
            <tr>
                <td class="defect-label">Título:</td>
                <td><strong>Desaparecimento de palavras e opções de filtro no tema claro na tela de Solicitações devido à quebra de contraste tipográfico (texto branco sobre fundo branco).</strong></td>
            </tr>
            <tr>
                <td class="defect-label">Caso de Teste Relacionado:</td>
                <td>CT-02 (Requisitos Violados: RNF-004, RNF-016, RF-064)</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. Acessar o painel web como ADMIN com o <strong>Tema Claro</strong> ativado.<br>
                    2. Abrir a aba <strong>Solicitações</strong> no menu lateral.<br>
                    3. Clicar no seletor suspenso <strong>Status</strong>.<br>
                    4. Mover o cursor e tentar selecionar os status disponíveis.<br>
                    5. Observar o comportamento dos textos no menu suspenso.
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>O dropdown deve manter alto contraste com tipografia escura sobre fundo claro (WCAG AA &ge; 4.5:1), garantindo leitura plena em todos os estados.</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>As palavras somem ao selecionar os status devido ao texto branco renderizado sobre o fundo branco do menu, operando normalmente apenas no tema escuro.</td>
            </tr>
            <tr>
                <td class="defect-label">Classificação Técnica:</td>
                <td><strong>Severidade:</strong> Média &nbsp;|&nbsp; <strong>Prioridade:</strong> Alta &nbsp;|&nbsp; <strong>Status:</strong> Aberto</td>
            </tr>
        </table>
        <div class="evidence-box">
            <img class="evidence-img" src="{b64_def01}" alt="DEF-01 Evidência">
            <div class="evidence-caption">Figura 1: Evidência do Defeito DEF-01 — Tela "Solicitações" no Modo Claro com opções de status desaparecendo por quebra de contraste.</div>
        </div>
    </div>

    <!-- DEF-02 -->
    <div class="defect-card">
        <div class="defect-header">🔴 Registro de Defeito: DEF-02</div>
        <table class="defect-grid">
            <tr>
                <td class="defect-label">Título:</td>
                <td><strong>Seletor de status da tela de Atendimento e Suporte renderiza container escuro incompatível com o tema claro e opções com tipografia em cinza escuro ilegível.</strong></td>
            </tr>
            <tr>
                <td class="defect-label">Caso de Teste Relacionado:</td>
                <td>CT-03 (Requisitos Violados: RNF-004, RNF-016, RF-064)</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. No painel web com o <strong>Modo Claro</strong> ativo, clicar em <strong>Atendimento e Suporte</strong>.<br>
                    2. Clicar sobre o filtro suspenso <strong>Todos os status</strong>.<br>
                    3. Analisar a paleta de cores do menu suspenso e a legibilidade das opções.
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>O menu suspenso deve seguir a paleta do Tema Claro (fundo claro com tipografia escura de alto contraste), preservando a harmonia estética do painel.</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>O dropdown abre com fundo preto/antracite dissonante e texto em cinza escuro sobre fundo preto, gerando contraste inferior a 1.5:1 e tornando as opções quase invisíveis.</td>
            </tr>
            <tr>
                <td class="defect-label">Classificação Técnica:</td>
                <td><strong>Severidade:</strong> Média &nbsp;|&nbsp; <strong>Prioridade:</strong> Alta &nbsp;|&nbsp; <strong>Status:</strong> Aberto</td>
            </tr>
        </table>
        <div class="evidence-box">
            <img class="evidence-img" src="{b64_def02}" alt="DEF-02 Evidência">
            <div class="evidence-caption">Figura 2: Evidência do Defeito DEF-02 — Tela "Atendimento e Suporte" com dropdown preto dissonante e texto ilegível no tema claro.</div>
        </div>
    </div>

    <div style="page-break-before: always;"></div>

    <!-- DEF-03 -->
    <div class="defect-card">
        <div class="defect-header">🔴 Registro de Defeito: DEF-03</div>
        <table class="defect-grid">
            <tr>
                <td class="defect-label">Título:</td>
                <td><strong>Modal de edição de usuário aceita e persiste data de nascimento futura e telefone fictício com DDD inexistente (<code>00</code>).</strong></td>
            </tr>
            <tr>
                <td class="defect-label">Caso de Teste Relacionado:</td>
                <td>CT-04 (Requisitos Violados: RF-062, RNF-005, RNF-013)</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. Acessar a aba <strong>Usuários</strong> e clicar em <strong>Editar</strong> em um usuário.<br>
                    2. No campo <strong>Telefone</strong>, inserir o valor fictício: <code>(00) 00002-0000</code>.<br>
                    3. No campo <strong>Data de nascimento</strong>, digitar a data futura: <code>26/11/2026</code>.<br>
                    4. Observar que o botão <strong>Salvar alterações</strong> permanece habilitado.<br>
                    5. Clicar em <strong>Salvar alterações</strong> e inspecionar a resposta.
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>O formulário deve barrar datas de nascimento futuras (<code>max=hoje</code>) e exigir DDD brasileiro oficial (11 a 99), bloqueando a submissão.</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>O sistema permitiu gravar com sucesso um usuário com nascimento no futuro e telefone fictício com DDD 00 sem qualquer barreira ou validação.</td>
            </tr>
            <tr>
                <td class="defect-label">Classificação Técnica:</td>
                <td><strong>Severidade:</strong> Alta &nbsp;|&nbsp; <strong>Prioridade:</strong> Alta &nbsp;|&nbsp; <strong>Status:</strong> Aberto</td>
            </tr>
        </table>
        <div class="evidence-box">
            <img class="evidence-img-modal" src="{b64_def03}" alt="DEF-03 Evidência">
            <div class="evidence-caption">Figura 3: Evidência do Defeito DEF-03 — Modal "Editar usuário" permitindo salvar data de nascimento futura (26/11/2026) e telefone com DDD 00.</div>
        </div>
    </div>

    <h2>4. Indicadores de Qualidade e Parecer Técnico</h2>
    <div class="summary-box">
        <strong>Estatísticas da 4ª Bateria de Testes:</strong><br>
        • Total de Cenários Avaliados: <strong>6</strong><br>
        • Cenários Aprovados: <strong>3 (50,0%)</strong> &nbsp;|&nbsp; Cenários Reprovados: <strong>3 (50,0%)</strong><br>
        • Defeitos Identificados: <strong>3</strong> (DEF-01: Texto Invisível em Solicitações; DEF-02: Dropdown Escuro e Ilegível em Atendimento; DEF-03: Data Futura e DDD 00 em Edição de Usuário).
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
                <td><strong>Gestão Municipal (27 UFs)</strong></td>
                <td>Aprovado</td>
                <td><strong>Aprovado</strong></td>
                <td>Estabilidade confirmada com seletor estrito e inativação segura.</td>
            </tr>
            <tr>
                <td><strong>Filtro de Solicitações (Tema Claro)</strong></td>
                <td>Reprovado (Hover)</td>
                <td><strong>Reprovado (DEF-01)</strong></td>
                <td>Persiste o sumiço de opções ao selecionar devido a texto branco sobre fundo branco.</td>
            </tr>
            <tr>
                <td><strong>Filtro de Atendimento e Suporte</strong></td>
                <td>Não auditado em detalhe</td>
                <td><strong>Reprovado (DEF-02)</strong></td>
                <td>Container com estilo preto fixo e tipografia cinza de contraste nulo no tema claro.</td>
            </tr>
            <tr>
                <td><strong>Edição de Usuários</strong></td>
                <td>Não auditado com data futura</td>
                <td><strong>Reprovado (DEF-03)</strong></td>
                <td>Ausência de validação permitindo data de nascimento futura e DDD 00.</td>
            </tr>
        </tbody>
    </table>

    <h3 style="font-size: 10pt; color: #0F172A; margin-top: 14px;">Recomendações Técnicas de Engenharia:</h3>
    <ol style="font-size: 8.5pt; color: #334155; padding-left: 18px; line-height: 1.5;">
        <li><strong>Harmonização de Temas no Tailwind CSS:</strong> Aplicar classes contextuais <code>dark:</code> em todos os dropdowns de filtro, garantindo que no Modo Claro o container use fundo branco com tipografia escura (#1F2937) e contraste superior a 4.5:1 (WCAG AA).</li>
        <li><strong>Validação Temporal no Frontend e API:</strong> Adicionar <code>max={{new Date().toISOString().split('T')[0]}}</code> no campo de data de nascimento e bloqueio estrito no schema do backend rejeitando datas futuras.</li>
        <li><strong>Validação de DDD Oficial:</strong> Validar o campo de telefone com regex estruturada impedindo prefixos fictícios como <code>00</code> e garantindo formato oficial brasileiro da Anatel.</li>
    </ol>

</body>
</html>
"""

    weasyprint.HTML(string=html_content).write_pdf(PDF_PATH)
    print(f"[OK] PDF gerado em: {PDF_PATH}")

if __name__ == "__main__":
    print("Iniciando geração dos relatórios da 4ª Bateria do Urbanize...")
    generate_markdown()
    generate_docx()
    generate_pdf()
    print("Todos os relatórios foram gerados com sucesso!")

