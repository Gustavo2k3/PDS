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
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Urbanize.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Urbanize.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes Urbanize V3.pdf")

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

**Projeto Avaliado:** Urbanize: Sistema de Gestão Urbana e Solicitações de Serviços Públicos  
**Versão Avaliada:** 3.0 (Terceira Bateria / Homologação Web e Registro de Defeitos)  
**Ambiente:** Web / Produção ([https://urbanize-pds-painelweb.vercel.app/](https://urbanize-pds-painelweb.vercel.app/))  
**Data de Execução:** 04 de novembro de 2026  
**Autores do Sistema Avaliado:** Equipe Urbanize (Samuel Moraes, Kauê Felipe e Köhler Nunes)  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Orientadora Acadêmica:** Professora Dianne Dias Silva  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos de Software (ERS Urbanize v1.0) e Relatório de Testes dos Desenvolvedores (Semana 3)  

---

## 1. APRESENTAÇÃO E OBJETIVOS

Este documento formaliza a execução e os resultados obtidos na **3ª Bateria de Testes de Software do sistema Urbanize (Versão 3.0)**, em estrita conformidade com os regulamentos pedagógicos estabelecidos para o **Bloco 3 (Especificação e Execução)** e **Bloco 4 (Registro de Defeitos)** da disciplina de Prática em Desenvolvimento de Software (PDS).

O objetivo principal desta avaliação consistiu em auditar a aplicação web administrativa do Urbanize sob a perspectiva do perfil de **Administrador**, verificando:
1. **Homologação das Correções da 2ª Bateria:** Avaliação da eficácia dos retestes de cadastro municipal (fechamento de seletor com as 27 UFs válidas brasileiras) e visualização de prioridades na fila operacional.
2. **Avaliação da Usabilidade e Acessibilidade (WCAG 2.1 AA):** Inspeção minuciosa da alternância entre o Modo Claro e o Modo Escuro, investigando problemas de contraste de fontes sobre cartões e comportamento dinâmico de filtros no estado de seleção/hover.
3. **Completude Funcional de CRUD e Integridade Cadastral:** Rastreamento do ciclo de vida das entidades municipais, identificando limitações operacionais na gestão de prefeituras sem vínculos.

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES

### 2.1 Resumo Consolidado dos Casos de Teste

Abaixo apresenta-se o quadro consolidado dos 13 casos de teste executados na versão 3.0 do Urbanize:

| ID do Teste | Requisito / Regra | Título do Cenário de Teste | Status Final | Defeito Vinculado |
| :---: | :---: | :--- | :---: | :---: |
| **CT-01** | RF-001, RF-064 | Autenticação do Administrador e Bloqueio de Campos Vazios | **Aprovado** | — |
| **CT-02** | RF-023, RNF-005 | Reteste de UF Válida: Seletor Fechado com 27 Estados no Cadastro Municipal | **Aprovado** | Resolvido (D-01) |
| **CT-03** | RF-023 | Cadastro Municipal Obrigatório com Preenchimento Integral | **Aprovado** | — |
| **CT-04** | RF-067 | Busca Textual de Municípios por Nome e Estado | **Aprovado** | — |
| **CT-05** | RF-023, RF-067 | Filtro de Prefeituras por Status (Ativos e Inativos) | **Aprovado** | — |
| **CT-06** | RF-023 | Inativação e Reativação de Prefeituras com Modal de Confirmação | **Aprovado** | — |
| **CT-07** | RF-035 | Visualização Georreferenciada de Ocorrências na Tela de Mapa | **Aprovado** | — |
| **CT-08** | RF-028, RF-031 | Atribuição de Executores Responsáveis e Gestão de Secretarias | **Aprovado** | — |
| **CT-09** | RF-028 | Reteste da Prioridade de Execução (Prioridade "Normal" Visível) | **Aprovado** | Resolvido (D-02) |
| **CT-10** | RF-064 | Encerramento Seguro de Sessão Administrativa (Logout) | **Aprovado** | — |
| **CT-11** | RNF-004, RNF-016 | Contraste de Cores em Modo Escuro no Card de Executores Responsáveis | **Reprovado** | **DEF-01** |
| **CT-12** | RNF-004, RNF-016 | Desaparecimento de Texto no Estado Hover do Dropdown de Status (Modo Claro) | **Reprovado** | **DEF-02** |
| **CT-13** | RF-023 | Ausência de Funcionalidade para Excluir Município (CRUD Incompleto) | **Reprovado** | **DEF-03** |

---

### 2.2 Detalhamento dos Casos de Teste Executados

#### CT-01: Autenticação do Administrador e Bloqueio de Campos Vazios
* **Requisitos Associados:** RF-001 (Login) e RF-064 (Autenticação Administrativa).
* **Objetivo:** Verificar a validação de campos obrigatórios no formulário de autenticação e o redirecionamento ao dashboard.
* **Passos para Execução:**
  1. Acessar a tela inicial de login do Urbanize.
  2. Tentar submeter o formulário sem preencher e-mail e senha.
  3. Preencher credenciais de Administrador válidas e entrar.
* **Resultado Esperado:** Bloqueio inicial com mensagens de alerta e posterior autenticação com acesso ao painel de administração.
* **Resultado Obtido:** Bloqueio eficaz para inputs vazios e login realizado com sucesso.
* **Status:** **Aprovado**.

#### CT-02: Reteste de UF Válida: Seletor Fechado com 27 Estados no Cadastro Municipal
* **Requisitos Associados:** RF-023 (Gestão de Municípios) e RNF-005 (Integridade Cadastral).
* **Objetivo:** Homologar a correção do defeito D-01/DEF-04 da 2ª bateria, verificando se o sistema impede a inserção de UFs fictícias (ex: XX ou QQ).
* **Passos para Execução:**
  1. No menu lateral, acessar "Municípios" e clicar em "Cadastrar município".
  2. Inspecionar as opções do campo Estado/UF.
  3. Repetir o procedimento na modalidade de edição de município existente.
* **Resultado Esperado:** O sistema deve oferecer um menu suspenso fechado contendo estritamente as 27 UFs federativas legítimas do Brasil.
* **Resultado Obtido:** Ambas as telas usam seletor fechado com as 27 UFs, sem possibilidade de digitação livre de siglas inexistentes.
* **Status:** **Aprovado** (Defeito da V2.0 Resolvido).

#### CT-03: Cadastro Municipal Obrigatório com Preenchimento Integral
* **Requisitos Associados:** RF-023 (Cadastro de Municípios).
* **Objetivo:** Verificar a persistência de um novo município no banco de dados.
* **Passos para Execução:**
  1. Abrir o modal de cadastro de município.
  2. Informar nome de município válido e selecionar o estado correspondente.
  3. Salvar o registro.
* **Resultado Esperado:** Município gravado com sucesso e exibido na listagem com contadores zerados.
* **Resultado Obtido:** Novo município salvo e listado na grade com sucesso.
* **Status:** **Aprovado**.

#### CT-04: Busca Textual de Municípios por Nome e Estado
* **Requisitos Associados:** RF-067 (Busca e Filtragem).
* **Objetivo:** Validar o mecanismo de pesquisa na listagem de prefeituras.
* **Passos para Execução:**
  1. Digitar o nome de um município na barra de busca (ex: "Goiânia").
  2. Clicar em "Pesquisar".
* **Resultado Esperado:** Listagem filtrada contendo apenas os municípios correspondentes ao termo digitado.
* **Resultado Obtido:** Filtragem precisa exibindo apenas os registros pertinentes.
* **Status:** **Aprovado**.

#### CT-05: Filtro de Prefeituras por Status (Ativos e Inativos)
* **Requisitos Associados:** RF-023 e RF-067.
* **Objetivo:** Verificar a segmentação entre prefeituras ativas e inativadas.
* **Passos para Execução:**
  1. Selecionar o filtro "Inativo" no seletor da listagem.
  2. Observar a atualização da tabela.
* **Resultado Esperado:** Apresentação exclusiva de municípios com tag vermelha "Inativo".
* **Resultado Obtido:** Tabela exibiu apenas os municípios inativos, ocultando os ativos.
* **Status:** **Aprovado**.

#### CT-06: Inativação e Reativação de Prefeituras com Modal de Confirmação
* **Requisitos Associados:** RF-023 (Inativação de Municípios).
* **Objetivo:** Avaliar a alternância de status de operação municipal.
* **Passos para Execução:**
  1. Localizar um município ativo e clicar em "Inativar".
  2. Confirmar a operação no diálogo de confirmação.
  3. Em seguida, clicar no botão verde "Ativar".
* **Resultado Esperado:** Mudança de estado registrada no backend com atualização do badge visual.
* **Resultado Obtido:** Alternância de status realizada com consistência operacional.
* **Status:** **Aprovado**.

#### CT-07: Visualização Georreferenciada de Ocorrências na Tela de Mapa
* **Requisitos Associados:** RF-035 (Mapeamento Georreferenciado).
* **Objetivo:** Avaliar a renderização dos marcadores de chamados no mapa interativo.
* **Passos para Execução:**
  1. Acessar a opção "Mapa" no menu lateral.
  2. Navegar pelo mapa urbano e verificar a dispersão dos pontos de ocorrência.
* **Resultado Esperado:** Carregamento fluido do mapa com marcadores clicáveis indicando a localização dos problemas urbanos.
* **Resultado Obtido:** Mapa interativo carregado com marcadores nos setores mapeados.
* **Status:** **Aprovado**.

#### CT-08: Atribuição de Executores Responsáveis e Gestão de Secretarias
* **Requisitos Associados:** RF-028 (Atribuição de Ordens de Serviço) e RF-031 (Secretarias).
* **Objetivo:** Verificar o detalhamento da solicitação e os dados do executor designado.
* **Passos para Execução:**
  1. Acessar "Solicitações" e abrir o detalhe de um chamado em andamento.
  2. Verificar as seções "Secretaria Responsável" e "Executores responsáveis".
* **Resultado Esperado:** Exibição da secretaria de destino, nome do profissional, e-mail e data de atribuição.
* **Resultado Obtido:** Dados carregados com identificação do executor atribuído pela secretaria de obras.
* **Status:** **Aprovado**.

#### CT-09: Reteste da Prioridade de Execução (Prioridade "Normal" Visível)
* **Requisitos Associados:** RF-028 (Prioridade de Solicitação).
* **Objetivo:** Homologar a resolução do apontamento D-02 da bateria anterior quanto à visualização de prioridades.
* **Passos para Execução:**
  1. Abrir a fila de tarefas do executor.
  2. Verificar a presença e formatação da coluna de prioridade.
* **Resultado Esperado:** Indicação clara do nível de urgência/prioridade (ex: Baixa, Normal, Alta).
* **Resultado Obtido:** Tag "Normal" perfeitamente visível nos chamados.
* **Status:** **Aprovado** (Defeito da V2.0 Resolvido).

#### CT-10: Encerramento Seguro de Sessão Administrativa (Logout)
* **Requisitos Associados:** RF-064 (Gestão de Sessão).
* **Objetivo:** Verificar se a ação de sair expira o token JWT e bloqueia acesso a rotas protegidas.
* **Passos para Execução:**
  1. Clicar no perfil no canto inferior esquerdo e selecionar "Sair".
  2. Tentar retornar à página anterior usando o histórico do navegador.
* **Resultado Esperado:** Redirecionamento compulsório para a tela de login.
* **Resultado Obtido:** Sessão destruída e rotas bloqueadas.
* **Status:** **Aprovado**.

#### CT-11: Contraste de Cores em Modo Escuro no Card de Executores Responsáveis
* **Requisitos Associados:** RNF-004 (Design de Interface) e RNF-016 (Acessibilidade WCAG 2.1 AA).
* **Objetivo:** Avaliar a legibilidade de textos ao alternar para o tema escuro.
* **Passos para Execução:**
  1. Na barra lateral esquerda, acionar o interruptor de Modo Escuro.
  2. Navegar até a tela de detalhe de uma solicitação atribuída a um executor.
  3. Observar a legibilidade dos títulos no card "Executores responsáveis".
* **Resultado Esperado:** As cores de fundo e tipografia devem manter contraste adequado (mínimo de 4,5:1), garantindo que os títulos permaneçam perfeitamente legíveis.
* **Resultado Obtido:** O container do card manteve um fundo gradiente claro/metálico, mas o texto do título ("Executores responsáveis") e do subtítulo foi forçado para a cor branca (`#ffffff`). Isso causou o erro clássico de texto branco sobre fundo claro, tornando a seção praticamente invisível e ilegível.
* **Status:** **Reprovado** (Vinculado ao defeito **DEF-01**).

#### CT-12: Desaparecimento de Texto no Estado Hover do Dropdown de Status (Modo Claro)
* **Requisitos Associados:** RNF-004 (Usabilidade) e RNF-016 (Acessibilidade de Controles).
* **Objetivo:** Avaliar o comportamento dinâmico de foco e seleção no filtro suspenso de Status no tema claro.
* **Passos para Execução:**
  1. Com o sistema no Modo Claro, acessar a tela "Mapa" (ou qualquer tela com filtros superiores).
  2. Clicar no menu suspenso "STATUS" para abrir as opções.
  3. Mover o cursor do mouse sobre as opções da lista ("Recebida", "Em análise", etc.).
  4. Observar o estado hover de cada linha.
* **Resultado Esperado:** Ao passar o mouse sobre a opção, o elemento deve receber destaque com fundo contrastante e tipografia legível.
* **Resultado Obtido:** A opção sob o cursor do mouse altera a cor da fonte para branco sem aplicar um plano de fundo escuro correspondente (o fundo permanece branco). Como consequência, o texto da opção selecionada "desaparece" completamente aos olhos do usuário durante a navegação.
* **Status:** **Reprovado** (Vinculado ao defeito **DEF-02**).

#### CT-13: Ausência de Funcionalidade para Excluir Município (CRUD Incompleto)
* **Requisitos Associados:** RF-023 (Gestão Completa de Municípios).
* **Objetivo:** Avaliar se o Administrador possui controle total do ciclo de vida das prefeituras, incluindo a capacidade de exclusão definitiva de registros de teste ou cadastrados por engano.
* **Passos para Execução:**
  1. Acessar o módulo "Municípios" no menu lateral.
  2. Localizar um município de teste recém-cadastrado, contendo 0 gestores e 0 solicitações vinculadas (ex: `Teste` ou `Qa Urbanize B3 04-11-2026`).
  3. Inspecionar a coluna "Ações" da tabela.
* **Resultado Esperado:** O sistema deve oferecer um botão de exclusão (`[Excluir]`) para prefeituras sem vínculos ativos, permitindo a limpeza da base de dados com confirmação prévia.
* **Resultado Obtido:** A interface disponibiliza apenas as opções `[Editar]` e `[Ativar/Inativar]`. Não existe qualquer mecanismo para remover ou excluir o município, forçando o acúmulo irreversível de prefeituras de teste e lixo cadastral no sistema.
* **Status:** **Reprovado** (Vinculado ao defeito **DEF-03**).

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Em conformidade rigorosa com a Fase 2 da instrução oficial da 3ª Bateria de Testes, formalizam-se abaixo os 3 defeitos detectados e evidenciados visualmente no Urbanize:

### Defeito Detectado: DEF-01

* **Título:** Quebra severa de contraste no Modo Escuro no card de Executores Responsáveis gerando texto branco sobre fundo claro
* **Caso de Teste Relacionado:** CT-11
* **Requisitos Violados:** RNF-004 (Design de Interface) e RNF-016 (Acessibilidade Visual / WCAG 2.1 AA)
* **Passos para Reprodução:**
  1. No painel web do Urbanize, ativar o interruptor de Modo Escuro no menu lateral esquerdo.
  2. Clicar em "Solicitações" e abrir o detalhe de uma solicitação com executor atribuído.
  3. Inspecionar o card central "Executores responsáveis".
* **Resultado Esperado:** No tema escuro, os componentes de card devem adotar fundo escuro com tipografia clara, ou manter fundo claro com tipografia escura, garantindo contraste mínimo de 4,5:1 (WCAG AA).
* **Resultado Obtido:** O card manteve o gradiente metálico esbranquiçado, enquanto a classe de texto forçou a cor branca (`#ffffff`), tornando o título "Executores responsáveis" e o texto de orientação completamente ilegíveis.
* **Evidências do Defeito:**
  * `evidencias/DEF01_modo_escuro_texto_branco_fundo_branco.png`: Card de executores no modo escuro apresentando texto branco camuflado sobre fundo claro.
  * `evidencias/DEF01_modo_claro_referencia_normal.png`: Mesma tela no modo claro servindo de contraprova de legibilidade normal.
* **Severidade:** **Média** (Defeito visual e de acessibilidade que prejudica a experiência do usuário).
* **Prioridade:** **Alta** (Urgente para adequação às normas de acessibilidade e consistência de temas).
* **Status:** **Aberto**

---

### Defeito Detectado: DEF-02

* **Título:** Desaparecimento do texto das opções de filtro no estado hover no Modo Claro por ausência de contraste
* **Caso de Teste Relacionado:** CT-12
* **Requisitos Violados:** RNF-004 (Usabilidade) e RNF-016 (Acessibilidade de Controles Interativos)
* **Passos para Reprodução:**
  1. Com o sistema configurado no Modo Claro, acessar a tela "Mapa" na barra lateral.
  2. Clicar sobre o dropdown de seleção "STATUS".
  3. Passar o ponteiro do mouse sobre as opções da lista suspensa.
  4. Observar a opção sob o cursor do mouse.
* **Resultado Esperado:** A opção em hover deve manter alto contraste com o fundo (ex: fundo verde com letras brancas, ou fundo cinza claro com letras escuras), permitindo a leitura contínua.
* **Resultado Obtido:** O texto da opção sob hover assume a cor branca sobre o fundo que permanece branco, criando um "vazio" na lista e fazendo com que a opção selecionada desapareça visualmente para o operador.
* **Evidência do Defeito:**
  * `evidencias/DEF02_hover_filtro_status_texto_some.png`: Dropdown de Status exibindo uma lacuna vazia no ponto em que o mouse passa sobre a opção.
* **Severidade:** **Média** (Falha de usabilidade em componente central de navegação e filtragem).
* **Prioridade:** **Média** (Ajuste em regras de pseudo-classes CSS `:hover` / `:focus`).
* **Status:** **Aberto**

---

### Defeito Detectado: DEF-03

* **Título:** Ausência de funcionalidade de exclusão de prefeituras gerando incompletude de CRUD e acúmulo de lixo cadastral
* **Caso de Teste Relacionado:** CT-13
* **Requisitos Violados:** RF-023 (Gestão de Municípios) e RNF-005 (Integridade da Base de Dados)
* **Passos para Reprodução:**
  1. Acessar o módulo "Municípios" no menu administrativo.
  2. Localizar um município cadastrado para fins de teste ou homologação (ex: `Teste` ou `Qa Urbanize B3 04-11-2026`).
  3. Verificar as ações disponíveis na última coluna da tabela.
* **Resultado Esperado:** Para municípios que não possuem gestores ou chamados vinculados (contadores zerados), o sistema deve oferecer um botão de exclusão (`[Excluir]`) para permitir a limpeza da base cadastral.
* **Resultado Obtido:** A tabela oferece exclusivamente os botões `[Editar]` e `[Ativar/Inativar]`. É impossível apagar um município cadastrado incorretamente, mesmo sem dados operacionais vinculados.
* **Evidência do Defeito:**
  * `evidencias/DEF03_ausencia_exclusao_municipio_crud_incompleto.png`: Listagem de municípios comprovando a inexistência do botão Excluir na coluna Ações.
* **Severidade:** **Média** (Incompletude funcional no ciclo de vida de entidades administrativas).
* **Prioridade:** **Média** (Requer implementação de endpoint de remoção com validação de dependências).
* **Status:** **Aberto**

---

## 4. INDICADORES DE QUALIDADE E CONFORMIDADE (ISTQB & ISO/IEC 25010)

### 4.1 Métricas de Execução da 3ª Bateria
* **Total de Casos de Teste Mapeados e Executados:** 13
* **Casos de Teste Aprovados:** 10 (76,92%)
* **Casos de Teste Reprovados:** 3 (23,08%)
* **Casos de Teste Bloqueados:** 0 (0,00%)
* **Total de Defeitos Críticos Registrados:** 3 (DEF-01, DEF-02 e DEF-03)

### 4.2 Avaliação segundo as Dimensões da ISO/IEC 25010
| Característica de Qualidade | Grau de Maturidade | Análise Técnica e Diagnóstico |
| :--- | :---: | :--- |
| **Adequação Funcional** | **Bom** | O reteste de UF válida (D-01) foi homologado com sucesso; contudo, a falta da operação de exclusão em municípios (DEF-03) deixa o CRUD incompleto. |
| **Usabilidade & Acessibilidade** | **Atenção** | A interface possui design moderno, mas viola preceitos fundamentais de contraste da WCAG 2.1 AA tanto no tema escuro (DEF-01) quanto no tema claro (DEF-02). |
| **Confiabilidade & Integridade** | **Bom** | A gestão de sessões, rotas geográficas e vinculação de secretarias e executores operam com boa estabilidade e rapidez. |
| **Eficiência de Desempenho** | **Excelente** | O painel web publicado na Vercel apresenta tempos de carregamento ágeis e transições rápidas no mapa interativo. |

### 4.3 Parecer Técnico e Recomendações Finais
O sistema **Urbanize** demonstrou evolução perceptível em relação à bateria anterior, com destaque para a resolução definitiva da inconsistência de UFs no cadastro municipal.

Para a próxima rodada evolutiva (v3.1), recomenda-se prioritariamente:
1. **Padronização de Folhas de Estilo (CSS):** Auditar todos os componentes nos dois temas, garantindo que o Modo Escuro utilize fundos escuros sob tipografias claras e que o estado `:hover` dos dropdowns mantenha contraste adequado.
2. **Ciclo Completo de Municípios:** Adicionar o botão e o endpoint de exclusão de prefeituras sem vínculos ativos.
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

    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Arial'
    normal_style.font.size = Pt(10)
    normal_style.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)

    # Título Principal
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_title = p_title.add_run("Bateria de Testes de Software — PDS")
    run_title.font.size = Pt(22)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(0x06, 0x5F, 0x46) # Emerald 900

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = p_sub.add_run("3ª Bateria de Testes: Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)\nVersão 3.0 — Avaliação e Homologação do Sistema Urbanize")
    run_sub.font.size = Pt(12)
    run_sub.font.bold = True
    run_sub.font.color.rgb = RGBColor(0x05, 0x96, 0x69) # Emerald 600

    # Tabela de Metadados
    meta_table = doc.add_table(rows=6, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Sistema Avaliado:", "Urbanize — Gestão Urbana e Solicitações de Serviços Públicos"),
        ("Versão Homologada:", "3.0 (Ambiente Web / Produção — urbanize-pds-painelweb.vercel.app)"),
        ("Data da Execução:", "04 de novembro de 2026"),
        ("Avaliador / Responsável:", "Gustavo de Almeida Sousa"),
        ("Orientadora / Disciplina:", "Profª. Dianne Dias Silva — Prática em Desenvolvimento de Software"),
        ("Instituição:", "Centro Universitário Alfredo Nasser (UNIFAN)")
    ]
    for i, (k, v) in enumerate(meta_data):
        row = meta_table.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.2)
        c1.width = Inches(4.6)
        c0.paragraphs[0].add_run(k).bold = True
        c1.paragraphs[0].add_run(v)
        set_cell_background(c0, "ECFDF5")
        set_cell_background(c1, "F8FAFC")
        set_cell_margins(c0, 50, 50, 80, 80)
        set_cell_margins(c1, 50, 50, 80, 80)
    
    doc.add_paragraph()

    # 1. APRESENTAÇÃO E OBJETIVOS
    h1 = doc.add_paragraph()
    r = h1.add_run("1. APRESENTAÇÃO E OBJETIVOS")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x06, 0x5F, 0x46)

    doc.add_paragraph(
        "Este documento formaliza a execução e os resultados obtidos na 3ª Bateria de Testes de Software do sistema Urbanize (Versão 3.0), atendendo com rigor metodológico aos padrões estabelecidos para o Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos) da disciplina de PDS."
    )
    doc.add_paragraph(
        "O escopo avaliado envolveu a auditoria dos fluxos administrativos municipais, contemplando o reteste do seletor fechado de 27 UFs no cadastro de prefeituras (D-01/DEF-04), a visualização de prioridades operacionais, a acessibilidade de contraste visual nos modos Claro e Escuro (WCAG 2.1 AA) e a completude do ciclo de vida das entidades municipais."
    )

    # 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO
    h2 = doc.add_paragraph()
    r = h2.add_run("2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x06, 0x5F, 0x46)

    doc.add_paragraph("Abaixo apresenta-se o quadro consolidado dos 13 casos de teste executados na versão 3.0:")

    t_summary = doc.add_table(rows=14, cols=5)
    t_summary.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["ID", "Requisito", "Título do Cenário de Teste", "Status Final", "Defeito"]
    col_widths = [Inches(0.8), Inches(1.2), Inches(3.1), Inches(1.1), Inches(0.8)]
    for j, h in enumerate(headers):
        cell = t_summary.rows[0].cells[j]
        cell.width = col_widths[j]
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(h)
        run.bold = True
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        set_cell_background(cell, "065F46")
        set_cell_margins(cell, 60, 60, 60, 60)

    rows_data = [
        ("CT-01", "RF-001", "Autenticação do Administrador e Bloqueio de Campos Vazios", "Aprovado", "—"),
        ("CT-02", "RF-023", "Reteste de UF Válida: Seletor Fechado com 27 Estados no Cadastro", "Aprovado", "Resolvido"),
        ("CT-03", "RF-023", "Cadastro Municipal Obrigatório com Preenchimento Integral", "Aprovado", "—"),
        ("CT-04", "RF-067", "Busca Textual de Municípios por Nome e Estado", "Aprovado", "—"),
        ("CT-05", "RF-023", "Filtro de Prefeituras por Status (Ativos e Inativos)", "Aprovado", "—"),
        ("CT-06", "RF-023", "Inativação e Reativação de Prefeituras com Modal de Confirmação", "Aprovado", "—"),
        ("CT-07", "RF-035", "Visualização Georreferenciada de Ocorrências na Tela de Mapa", "Aprovado", "—"),
        ("CT-08", "RF-028", "Atribuição de Executores Responsáveis e Gestão de Secretarias", "Aprovado", "—"),
        ("CT-09", "RF-028", "Reteste da Prioridade de Execução (Prioridade Normal Visível)", "Aprovado", "Resolvido"),
        ("CT-10", "RF-064", "Encerramento Seguro de Sessão Administrativa (Logout)", "Aprovado", "—"),
        ("CT-11", "RNF-004", "Contraste de Cores em Modo Escuro no Card de Executores", "Reprovado", "DEF-01"),
        ("CT-12", "RNF-004", "Desaparecimento de Texto no Estado Hover do Dropdown de Status", "Reprovado", "DEF-02"),
        ("CT-13", "RF-023", "Ausência de Funcionalidade para Excluir Município (CRUD Incompleto)", "Reprovado", "DEF-03")
    ]

    for i, row_data in enumerate(rows_data):
        row = t_summary.rows[i+1]
        for j, val in enumerate(row_data):
            cell = row.cells[j]
            cell.width = col_widths[j]
            p = cell.paragraphs[0]
            if j in [0, 1, 3, 4]:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(val)
            if j == 3:
                run.bold = True
                if val == "Aprovado":
                    run.font.color.rgb = RGBColor(0x05, 0x96, 0x69)
                    set_cell_background(cell, "ECFDF5")
                else:
                    run.font.color.rgb = RGBColor(0xDC, 0x26, 0x26)
                    set_cell_background(cell, "FEF2F2")
            elif j == 4 and val in ["DEF-01", "DEF-02", "DEF-03"]:
                run.bold = True
                run.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)
            elif i % 2 == 1:
                set_cell_background(cell, "F9FAFB")
            set_cell_margins(cell, 50, 50, 60, 60)

    doc.add_paragraph()

    # 3. BLOCO 4: REGISTRO DE DEFEITOS
    h3 = doc.add_paragraph()
    r = h3.add_run("3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x06, 0x5F, 0x46)

    defects = [
        {
            "id": "DEF-01",
            "title": "Quebra severa de contraste no Modo Escuro no card de Executores Responsáveis gerando texto branco sobre fundo claro",
            "ct": "CT-11",
            "req": "RNF-004 (Design de Interface) e RNF-016 (Acessibilidade Visual / WCAG 2.1 AA)",
            "steps": [
                "No painel web do Urbanize, ativar o interruptor de Modo Escuro no menu lateral esquerdo.",
                "Clicar em 'Solicitações' e abrir o detalhe de uma solicitação com executor atribuído.",
                "Inspecionar o card central 'Executores responsáveis'."
            ],
            "expected": "No tema escuro, os componentes de card devem adotar fundo escuro com tipografia clara, ou manter fundo claro com tipografia escura, garantindo contraste mínimo de 4,5:1 (WCAG AA).",
            "obtained": "O card manteve o gradiente metálico esbranquiçado, enquanto a classe de texto forçou a cor branca (#ffffff), tornando o título 'Executores responsáveis' e o texto de orientação completamente ilegíveis.",
            "severity": "Média",
            "priority": "Alta",
            "status": "Aberto",
            "evidences": [
                ("DEF01_modo_escuro_texto_branco_fundo_branco.png", "Figura 1: Card de executores no modo escuro apresentando texto branco camuflado sobre fundo claro."),
                ("DEF01_modo_claro_referencia_normal.png", "Figura 2: Mesma tela no modo claro servindo de contraprova de legibilidade normal.")
            ]
        },
        {
            "id": "DEF-02",
            "title": "Desaparecimento do texto das opções de filtro no estado hover no Modo Claro por ausência de contraste",
            "ct": "CT-12",
            "req": "RNF-004 (Usabilidade) e RNF-016 (Acessibilidade de Controles Interativos)",
            "steps": [
                "Com o sistema configurado no Modo Claro, acessar a tela 'Mapa' na barra lateral.",
                "Clicar sobre o dropdown de seleção 'STATUS'.",
                "Passar o ponteiro do mouse sobre as opções da lista suspensa.",
                "Observar a opção sob o cursor do mouse."
            ],
            "expected": "A opção em hover deve manter alto contraste com o fundo (ex: fundo verde com letras brancas ou fundo cinza com letras escuras), permitindo a leitura contínua.",
            "obtained": "O texto da opção sob hover assume a cor branca sobre o fundo que permanece branco, criando um 'vazio' na lista e fazendo com que a opção selecionada desapareça visualmente para o operador.",
            "severity": "Média",
            "priority": "Média",
            "status": "Aberto",
            "evidences": [
                ("DEF02_hover_filtro_status_texto_some.png", "Figura 3: Dropdown de Status exibindo uma lacuna vazia no ponto em que o mouse passa sobre a opção.")
            ]
        },
        {
            "id": "DEF-03",
            "title": "Ausência de funcionalidade de exclusão de prefeituras gerando incompletude de CRUD e acúmulo de lixo cadastral",
            "ct": "CT-13",
            "req": "RF-023 (Gestão de Municípios) e RNF-005 (Integridade da Base de Dados)",
            "steps": [
                "Acessar o módulo 'Municípios' no menu administrativo.",
                "Localizar um município cadastrado para fins de teste ou homologação com contadores zerados.",
                "Verificar as ações disponíveis na última coluna da tabela."
            ],
            "expected": "Para municípios sem gestores ou chamados vinculados, o sistema deve oferecer um botão de exclusão ([Excluir]) para permitir a limpeza da base cadastral.",
            "obtained": "A tabela oferece exclusivamente os botões [Editar] e [Ativar/Inativar]. É impossível apagar um município cadastrado incorretamente, mesmo sem dados operacionais vinculados.",
            "severity": "Média",
            "priority": "Média",
            "status": "Aberto",
            "evidences": [
                ("DEF03_ausencia_exclusao_municipio_crud_incompleto.png", "Figura 4: Listagem de municípios comprovando a inexistência do botão Excluir na coluna Ações.")
            ]
        }
    ]

    for d in defects:
        hd = doc.add_paragraph()
        run_d = hd.add_run(f"Defeito Detectado: {d['id']} — {d['title']}")
        run_d.font.size = Pt(11)
        run_d.font.bold = True
        run_d.font.color.rgb = RGBColor(0x99, 0x1B, 0x1B)

        dt = doc.add_table(rows=7, cols=2)
        dt.alignment = WD_TABLE_ALIGNMENT.CENTER
        d_meta = [
            ("Caso de Teste:", d['ct']),
            ("Requisitos Violados:", d['req']),
            ("Severidade Técnica:", d['severity']),
            ("Prioridade de Correção:", d['priority']),
            ("Status do Defeito:", d['status']),
            ("Resultado Esperado:", d['expected']),
            ("Resultado Obtido:", d['obtained'])
        ]
        for row_idx, (lbl, val) in enumerate(d_meta):
            r = dt.rows[row_idx]
            c0, c1 = r.cells[0], r.cells[1]
            c0.width = Inches(2.0)
            c1.width = Inches(4.8)
            c0.paragraphs[0].add_run(lbl).bold = True
            c1.paragraphs[0].add_run(val)
            set_cell_background(c0, "FEF2F2")
            set_cell_background(c1, "FFFFFF")
            set_cell_margins(c0, 40, 40, 60, 60)
            set_cell_margins(c1, 40, 40, 60, 60)

        p_steps = doc.add_paragraph()
        p_steps.add_run("Passos para Reprodução:").bold = True
        for idx_s, st in enumerate(d['steps'], 1):
            doc.add_paragraph(f"{idx_s}. {st}", style='List Number')

        for img_name, caption in d['evidences']:
            img_path = os.path.join(EVIDENCIAS_DIR, img_name)
            if os.path.exists(img_path):
                p_img = doc.add_paragraph()
                p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                doc.add_picture(img_path, width=Inches(4.2))
                p_cap = doc.add_paragraph()
                p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                rcap = p_cap.add_run(caption)
                rcap.font.size = Pt(8.5)
                rcap.font.italic = True
                rcap.font.color.rgb = RGBColor(0x4B, 0x55, 0x63)
        doc.add_paragraph()

    # 4. INDICADORES DE QUALIDADE
    h4 = doc.add_paragraph()
    r = h4.add_run("4. INDICADORES DE QUALIDADE E CONFORMIDADE (ISTQB & ISO/IEC 25010)")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x06, 0x5F, 0x46)

    doc.add_paragraph(
        "A 3ª Bateria de Testes do Urbanize totalizou 13 casos de teste formais, registrando 10 aprovações (76,92%) e 3 reprovações (23,08%). Destaca-se positivamente a resolução da inconsistência de UFs da 2ª bateria, enquanto as reprovações sinalizam a necessidade de ajustes nas regras de contraste CSS e a adição da operação de exclusão no CRUD de municípios."
    )

    doc.save(DOCX_PATH)
    print(f"Generated {DOCX_PATH}")

def create_pdf():
    img_def1_escuro = img_to_b64("DEF01_modo_escuro_texto_branco_fundo_branco.png")
    img_def1_claro = img_to_b64("DEF01_modo_claro_referencia_normal.png")
    img_def2_hover = img_to_b64("DEF02_hover_filtro_status_texto_some.png")
    img_def3_crud = img_to_b64("DEF03_ausencia_exclusao_municipio_crud_incompleto.png")

    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>3ª Bateria de Testes — Urbanize v3.0</title>
    <style>
        @page {{
            size: A4;
            margin: 12mm 14mm 14mm 14mm;
            @top-right {{
                content: "3ª Bateria de Testes — Urbanize v3.0";
                font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
                font-size: 8pt;
                color: #64748b;
            }}
            @bottom-left {{
                content: "UNIFAN • Prática em Desenvolvimento de Software (PDS)";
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
            border-bottom: 2.5px solid #059669;
            padding-bottom: 5px;
            margin-bottom: 7px;
        }}

        .main-title {{
            font-size: 16pt;
            font-weight: 800;
            color: #065f46;
            margin: 0 0 2px 0;
            letter-spacing: -0.5px;
        }}

        .sub-title {{
            font-size: 9.2pt;
            font-weight: 600;
            color: #059669;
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
            color: #065f46;
            background-color: #ecfdf5;
            width: 25%;
        }}

        .meta-val {{
            background-color: #ffffff;
            color: #334155;
        }}

        h2 {{
            font-size: 11pt;
            font-weight: 700;
            color: #065f46;
            border-left: 4px solid #059669;
            padding-left: 7px;
            margin-top: 8px;
            margin-bottom: 4px;
            page-break-after: avoid;
        }}

        h3 {{
            font-size: 9.6pt;
            font-weight: 700;
            color: #991b1b;
            margin-top: 5px;
            margin-bottom: 4px;
            page-break-after: avoid;
        }}

        p {{
            margin: 0 0 4px 0;
            text-align: justify;
        }}

        .data-table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 5px;
            margin-bottom: 7px;
            font-size: 7.8pt;
            page-break-inside: auto;
        }}

        .data-table tr {{
            page-break-inside: avoid;
            page-break-after: auto;
        }}

        .data-table th {{
            background-color: #065f46;
            color: #ffffff;
            font-weight: 700;
            text-align: left;
            padding: 4px 5px;
            border: 1px solid #065f46;
            font-size: 7.8pt;
        }}

        .data-table td {{
            padding: 2.8px 5px;
            border: 1px solid #cbd5e1;
            vertical-align: middle;
        }}

        .data-table tbody tr:nth-child(even) {{
            background-color: #f8fafc;
        }}

        .badge-aprovado {{
            display: inline-block;
            background-color: #d1fae5;
            color: #065f46;
            font-weight: bold;
            padding: 1px 5px;
            border-radius: 3px;
            font-size: 7.2pt;
            text-align: center;
        }}

        .badge-reprovado {{
            display: inline-block;
            background-color: #fee2e2;
            color: #991b1b;
            font-weight: bold;
            padding: 1px 5px;
            border-radius: 3px;
            font-size: 7.2pt;
            text-align: center;
        }}

        .defect-box {{
            border: 1.5px solid #fca5a5;
            background-color: #fffafb;
            border-radius: 5px;
            padding: 6px 8px;
            margin-bottom: 8px;
            page-break-inside: avoid;
        }}

        .defect-meta-table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 3px;
            margin-bottom: 4px;
            font-size: 7.8pt;
        }}

        .defect-meta-table td {{
            padding: 2.5px 5px;
            border: 1px solid #fecaca;
        }}

        .defect-meta-label {{
            font-weight: bold;
            color: #7f1d1d;
            background-color: #fef2f2;
            width: 24%;
        }}

        .defect-meta-val {{
            background-color: #ffffff;
        }}

        ol {{
            margin: 2px 0 4px 12px;
            padding-left: 0;
            font-size: 7.8pt;
        }}

        li {{
            margin-bottom: 1.5px;
        }}

        .evidence-table {{
            width: 100%;
            border-collapse: collapse;
            border: none;
            margin-top: 4px;
            margin-bottom: 2px;
        }}

        .evidence-table td {{
            border: none;
            padding: 2px 4px;
            text-align: center;
            vertical-align: top;
        }}

        .evidence-img {{
            max-height: 155px;
            width: auto;
            max-width: 98%;
            border: 1px solid #cbd5e1;
            border-radius: 4px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.12);
        }}

        .caption {{
            font-size: 7.3pt;
            color: #475569;
            font-style: italic;
            margin-top: 2px;
            line-height: 1.2;
        }}

        .metrics-card {{
            display: flex;
            gap: 8px;
            margin: 8px 0 10px 0;
        }}

        .metric-item {{
            flex: 1;
            background-color: #f8fafc;
            border: 1px solid #e2e8f0;
            border-top: 3px solid #059669;
            border-radius: 4px;
            padding: 6px;
            text-align: center;
        }}

        .metric-num {{
            font-size: 14pt;
            font-weight: 800;
            color: #065f46;
            margin-bottom: 1px;
        }}

        .metric-label {{
            font-size: 7.2pt;
            font-weight: 600;
            color: #64748b;
            text-transform: uppercase;
        }}

        .page-break {{
            page-break-before: always;
        }}
    </style>
</head>
<body>

    <div class="header-container">
        <div class="main-title">Bateria de Testes de Software — PDS</div>
        <div class="sub-title">3ª Bateria de Testes: Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)<br>Versão 3.0 — Avaliação e Homologação do Sistema Urbanize</div>
    </div>

    <table class="meta-table">
        <tr>
            <td class="meta-label">Sistema Avaliado:</td>
            <td class="meta-val"><strong>Urbanize</strong> — Gestão Urbana e Solicitações de Serviços Públicos</td>
        </tr>
        <tr>
            <td class="meta-label">Versão Homologada:</td>
            <td class="meta-val">3.0 (Ambiente Web / Produção — urbanize-pds-painelweb.vercel.app)</td>
        </tr>
        <tr>
            <td class="meta-label">Data da Execução:</td>
            <td class="meta-val">04 de novembro de 2026</td>
        </tr>
        <tr>
            <td class="meta-label">Avaliador / Responsável:</td>
            <td class="meta-val">Gustavo de Almeida Sousa</td>
        </tr>
        <tr>
            <td class="meta-label">Orientadora / Disciplina:</td>
            <td class="meta-val">Profª. Dianne Dias Silva — Prática em Desenvolvimento de Software</td>
        </tr>
        <tr>
            <td class="meta-label">Instituição:</td>
            <td class="meta-val">Centro Universitário Alfredo Nasser (UNIFAN)</td>
        </tr>
    </table>

    <h2>1. Apresentação e Objetivos</h2>
    <p>
        Este documento formaliza a execução e os resultados obtidos na <strong>3ª Bateria de Testes de Software do sistema Urbanize (Versão 3.0)</strong>, em estrita conformidade com as diretrizes do PDS (Bloco 3 e Bloco 4).
    </p>
    <p>
        O escopo desta rodada envolveu a auditoria dos módulos administrativos sob o perfil de Administrador, contemplando o reteste do seletor fechado de 27 UFs no cadastro municipal (D-01/DEF-04), a inspeção de conformidade de contraste visual nos modos Claro e Escuro (WCAG 2.1 AA) e a completude do ciclo de vida das prefeituras cadastradas.
    </p>

    <h2>2. Bloco 3: Especificação e Execução de Testes</h2>
    <p>Foram executados 13 casos de teste formais, detalhados no quadro consolidado a seguir:</p>

    <table class="data-table">
        <thead>
            <tr>
                <th style="width: 7%; text-align: center;">ID</th>
                <th style="width: 14%; text-align: center;">Requisito</th>
                <th>Título do Cenário de Teste</th>
                <th style="width: 13%; text-align: center;">Status</th>
                <th style="width: 12%; text-align: center;">Defeito</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="text-align: center;"><strong>CT-01</strong></td>
                <td style="text-align: center;">RF-001</td>
                <td>Autenticação do Administrador e Bloqueio de Campos Vazios</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-02</strong></td>
                <td style="text-align: center;">RF-023</td>
                <td>Reteste de UF Válida: Seletor Fechado com 27 Estados no Cadastro</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">Resolvido</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-03</strong></td>
                <td style="text-align: center;">RF-023</td>
                <td>Cadastro Municipal Obrigatório com Preenchimento Integral</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-04</strong></td>
                <td style="text-align: center;">RF-067</td>
                <td>Busca Textual de Municípios por Nome e Estado</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-05</strong></td>
                <td style="text-align: center;">RF-023</td>
                <td>Filtro de Prefeituras por Status (Ativos e Inativos)</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-06</strong></td>
                <td style="text-align: center;">RF-023</td>
                <td>Inativação e Reativação de Prefeituras com Modal de Confirmação</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-07</strong></td>
                <td style="text-align: center;">RF-035</td>
                <td>Visualização Georreferenciada de Ocorrências na Tela de Mapa</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-08</strong></td>
                <td style="text-align: center;">RF-028</td>
                <td>Atribuição de Executores Responsáveis e Gestão de Secretarias</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-09</strong></td>
                <td style="text-align: center;">RF-028</td>
                <td>Reteste da Prioridade de Execução (Prioridade Normal Visível)</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">Resolvido</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-10</strong></td>
                <td style="text-align: center;">RF-064</td>
                <td>Encerramento Seguro de Sessão Administrativa (Logout)</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-11</strong></td>
                <td style="text-align: center;">RNF-004</td>
                <td>Contraste de Cores em Modo Escuro no Card de Executores</td>
                <td style="text-align: center;"><span class="badge-reprovado">Reprovado</span></td>
                <td style="text-align: center;"><strong>DEF-01</strong></td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-12</strong></td>
                <td style="text-align: center;">RNF-004</td>
                <td>Desaparecimento de Texto no Estado Hover do Dropdown de Status</td>
                <td style="text-align: center;"><span class="badge-reprovado">Reprovado</span></td>
                <td style="text-align: center;"><strong>DEF-02</strong></td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-13</strong></td>
                <td style="text-align: center;">RF-023</td>
                <td>Ausência de Funcionalidade para Excluir Município (CRUD Incompleto)</td>
                <td style="text-align: center;"><span class="badge-reprovado">Reprovado</span></td>
                <td style="text-align: center;"><strong>DEF-03</strong></td>
            </tr>
        </tbody>
    </table>

    <div class="page-break"></div>

    <h2>3. Bloco 4: Registro e Classificação de Defeitos</h2>
    <p>A seguir, formalizam-se os 3 defeitos detectados e comprovados visualmente na versão 3.0:</p>

    <!-- DEF-01 -->
    <div class="defect-box">
        <h3>Defeito Detectado: DEF-01 — Quebra severa de contraste no Modo Escuro no card de Executores (texto branco sobre fundo claro)</h3>
        <table class="defect-meta-table">
            <tr>
                <td class="defect-meta-label">Caso de Teste:</td>
                <td class="defect-meta-val">CT-11 (Contraste de Cores em Modo Escuro no Card de Executores)</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Requisitos Violados:</td>
                <td class="defect-meta-val">RNF-004 (Design de Interface) e RNF-016 (Acessibilidade Visual / WCAG 2.1 AA)</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Severidade Técnica:</td>
                <td class="defect-meta-val"><strong style="color: #b45309;">Média</strong> — Ilegibilidade visual em componente de detalhe de ordem de serviço.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Prioridade de Correção:</td>
                <td class="defect-meta-val"><strong style="color: #b91c1c;">Alta</strong> — Violação direta de critérios internacionais de acessibilidade (WCAG AA).</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Status do Defeito:</td>
                <td class="defect-meta-val"><strong style="color: #b91c1c;">Aberto</strong></td>
            </tr>
            <tr>
                <td class="defect-meta-label">Resultado Esperado:</td>
                <td class="defect-meta-val">No tema escuro, os cards devem apresentar fundo escuro sob tipografia clara, mantendo contraste mínimo de 4,5:1.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Resultado Obtido:</td>
                <td class="defect-meta-val">O container manteve fundo gradiente metálico esbranquiçado e o texto assumiu a cor branca (#ffffff), tornando o título 'Executores responsáveis' e subtítulos completamente camuflados e ilegíveis.</td>
            </tr>
        </table>

        <p style="font-weight: bold; margin-top: 3px; margin-bottom: 2px;">Passos para Reprodução:</p>
        <ol>
            <li>No painel web, ativar o Modo Escuro no menu lateral esquerdo.</li>
            <li>Acessar "Solicitações" e abrir o detalhe de um chamado com executor atribuído.</li>
            <li>Inspecionar visualmente o card "Executores responsáveis".</li>
        </ol>

        <table class="evidence-table">
            <tr>
                <td style="width: 50%;">
                    <img src="{img_def1_escuro}" class="evidence-img" alt="Modo escuro com texto branco no card claro">
                    <div class="caption">Figura 1: Card de executores no modo escuro com texto branco camuflado no fundo claro.</div>
                </td>
                <td style="width: 50%;">
                    <img src="{img_def1_claro}" class="evidence-img" alt="Modo claro normal">
                    <div class="caption">Figura 2: Mesma tela no modo claro servindo de contraprova de legibilidade normal.</div>
                </td>
            </tr>
        </table>
    </div>

    <!-- DEF-02 -->
    <div class="defect-box">
        <h3>Defeito Detectado: DEF-02 — Desaparecimento do texto das opções de filtro no estado hover no Modo Claro</h3>
        <table class="defect-meta-table">
            <tr>
                <td class="defect-meta-label">Caso de Teste:</td>
                <td class="defect-meta-val">CT-12 (Desaparecimento de Texto no Estado Hover do Dropdown)</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Requisitos Violados:</td>
                <td class="defect-meta-val">RNF-004 (Usabilidade) e RNF-016 (Acessibilidade de Controles Interativos)</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Severidade Técnica:</td>
                <td class="defect-meta-val"><strong style="color: #b45309;">Média</strong> — Falha interativa que oculta o texto no momento da seleção.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Prioridade de Correção:</td>
                <td class="defect-meta-val"><strong style="color: #b45309;">Média</strong> — Ajuste em classes de pseudo-classes CSS :hover / :focus.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Status do Defeito:</td>
                <td class="defect-meta-val"><strong style="color: #b91c1c;">Aberto</strong></td>
            </tr>
            <tr>
                <td class="defect-meta-label">Resultado Esperado:</td>
                <td class="defect-meta-val">A opção em foco/hover deve manter alto contraste com o fundo, preservando a leitura contínua.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Resultado Obtido:</td>
                <td class="defect-meta-val">Ao passar o mouse, a fonte assume a cor branca sobre o fundo que permanece branco, criando uma lacuna invisível e fazendo a opção desaparecer para o usuário.</td>
            </tr>
        </table>

        <p style="font-weight: bold; margin-top: 3px; margin-bottom: 2px;">Passos para Reprodução:</p>
        <ol>
            <li>No Modo Claro, acessar a tela "Mapa" na barra lateral.</li>
            <li>Clicar no dropdown "STATUS" para abrir a lista suspensa.</li>
            <li>Passar o mouse sobre as opções e observar o sumiço do texto selecionado.</li>
        </ol>

        <div style="text-align: center; margin: 3px 0;">
            <img src="{img_def2_hover}" class="evidence-img" alt="Dropdown com texto sumindo no hover" style="max-height: 140px;">
            <div class="caption">Figura 3: Dropdown de Status exibindo lacuna vazia no ponto em que o cursor passa sobre a opção.</div>
        </div>
    </div>

    <div class="page-break"></div>

    <!-- DEF-03 -->
    <div class="defect-box">
        <h3>Defeito Detectado: DEF-03 — Ausência de funcionalidade de exclusão de prefeituras gerando incompletude de CRUD</h3>
        <table class="defect-meta-table">
            <tr>
                <td class="defect-meta-label">Caso de Teste:</td>
                <td class="defect-meta-val">CT-13 (Ausência de Funcionalidade para Excluir Município)</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Requisitos Violados:</td>
                <td class="defect-meta-val">RF-023 (Gestão de Municípios) e RNF-005 (Integridade da Base de Dados)</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Severidade Técnica:</td>
                <td class="defect-meta-val"><strong style="color: #b45309;">Média</strong> — Incompletude de ciclo de vida de entidades administrativas.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Prioridade de Correção:</td>
                <td class="defect-meta-val"><strong style="color: #b45309;">Média</strong> — Necessário para evitar acúmulo irreversível de prefeituras órfãs.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Status do Defeito:</td>
                <td class="defect-meta-val"><strong style="color: #b91c1c;">Aberto</strong></td>
            </tr>
            <tr>
                <td class="defect-meta-label">Resultado Esperado:</td>
                <td class="defect-meta-val">Para municípios sem gestores ou chamados vinculados (contadores zerados), o sistema deve oferecer o botão [Excluir] para remoção definitiva.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Resultado Obtido:</td>
                <td class="defect-meta-val">A tabela disponibiliza apenas [Editar] e [Ativar/Inativar]. É impossível excluir prefeituras de teste ou criadas por engano, acumulando lixo na base.</td>
            </tr>
        </table>

        <p style="font-weight: bold; margin-top: 3px; margin-bottom: 2px;">Passos para Reprodução:</p>
        <ol>
            <li>Acessar o módulo "Municípios" no menu administrativo.</li>
            <li>Localizar um município de teste contendo 0 gestores e 0 solicitações (ex: Teste ou Qa Urbanize).</li>
            <li>Inspecionar a coluna Ações da tabela.</li>
        </ol>

        <div style="text-align: center; margin: 4px 0;">
            <img src="{img_def3_crud}" class="evidence-img" alt="Sem botão de excluir" style="max-height: 180px;">
            <div class="caption">Figura 4: Listagem de municípios comprovando a inexistência da ação de Excluir para registros sem dependências.</div>
        </div>
    </div>

    <h2>4. Indicadores de Qualidade e Conformidade (ISTQB & ISO/IEC 25010)</h2>

    <div class="metrics-card">
        <div class="metric-item">
            <div class="metric-num">13</div>
            <div class="metric-label">Cenários Executados</div>
        </div>
        <div class="metric-item">
            <div class="metric-num" style="color: #059669;">10</div>
            <div class="metric-label">Aprovados (76,9%)</div>
        </div>
        <div class="metric-item">
            <div class="metric-num" style="color: #dc2626;">3</div>
            <div class="metric-label">Reprovados (23,1%)</div>
        </div>
        <div class="metric-item">
            <div class="metric-num" style="color: #2563eb;">0</div>
            <div class="metric-label">Bloqueados (0%)</div>
        </div>
    </div>

    <table class="data-table">
        <thead>
            <tr>
                <th style="width: 25%;">Característica ISO 25010</th>
                <th style="width: 15%; text-align: center;">Grau de Maturidade</th>
                <th>Diagnóstico e Evidências Técnicas</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>Adequação Funcional</strong></td>
                <td style="text-align: center;"><span class="badge-aprovado">Bom</span></td>
                <td>O reteste de UF válida (D-01) foi homologado com sucesso; contudo, a falta da operação de exclusão em municípios (DEF-03) deixa o CRUD incompleto.</td>
            </tr>
            <tr>
                <td><strong>Usabilidade & Acessibilidade</strong></td>
                <td style="text-align: center;"><span class="badge-reprovado">Atenção</span></td>
                <td>A interface possui design moderno, mas viola preceitos fundamentais de contraste da WCAG 2.1 AA tanto no tema escuro (DEF-01) quanto no tema claro (DEF-02).</td>
            </tr>
            <tr>
                <td><strong>Confiabilidade & Integridade</strong></td>
                <td style="text-align: center;"><span class="badge-aprovado">Bom</span></td>
                <td>A gestão de sessões, rotas geográficas e vinculação de secretarias e executores operam com boa estabilidade e rapidez.</td>
            </tr>
            <tr>
                <td><strong>Eficiência de Desempenho</strong></td>
                <td style="text-align: center;"><span class="badge-aprovado">Excelente</span></td>
                <td>O painel web publicado na Vercel apresenta tempos de carregamento ágeis e transições rápidas no mapa interativo.</td>
            </tr>
        </tbody>
    </table>

    <h2>5. Conclusão e Parecer Técnico</h2>
    <p>
        A <strong>3ª Bateria de Testes de Software do sistema Urbanize</strong> comprovou maturidade nos fluxos geográficos e no cadastro de municípios com estados válidos. As três reprovações registradas concentram-se em refinamentos estéticos de alto impacto na experiência do usuário (contraste e hover) e na adição do botão de exclusão de prefeituras, garantindo a prontidão para produção da solução.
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

