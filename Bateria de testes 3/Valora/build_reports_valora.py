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
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Valora.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Valora.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes Valora V3.pdf")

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

**Projeto Avaliado:** Valora: Ferramenta de Apoio a Investimentos  
**Versão Avaliada:** 3.0 (Terceira Bateria / Homologação Web e Registro de Defeitos)  
**Ambiente:** Web / Produção ([https://investvalora.vercel.app/](https://investvalora.vercel.app/))  
**Data de Execução:** 04 de novembro de 2026  
**Autores do Sistema Avaliado:** Equipe Valora (Lucas e desenvolvedores)  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Orientadora Acadêmica:** Professora Dianne Dias Silva  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** ERS - Valora: Ferramenta de Apoio a Investimentos e Relatório de Testes do Valora (Semana 3)  

---

## 1. APRESENTAÇÃO E OBJETIVOS

Este documento formaliza a execução e os resultados obtidos na **3ª Bateria de Testes de Software do sistema Valora (Versão 3.0)**, em estrita conformidade com os regulamentos metodológicos estabelecidos para o **Bloco 3 (Especificação e Execução)** e **Bloco 4 (Registro de Defeitos)** da disciplina de Prática em Desenvolvimento de Software (PDS).

O objetivo principal desta avaliação consistiu em submeter a plataforma web a uma bateria de testes funcionais, de integridade de dados e de robustez financeira, verificando:
1. **Consistência do Fluxo de Gestão de Ativos e Carteiras:** Criação e alternância de carteiras de investimento, consulta de cotações em tempo real de ativos da B3 (ex: PETR4, ITUB4) e exibição de métricas de rentabilidade.
2. **Análise de Valores-Limite (BVA) e Robustez Financeira:** Avaliação do comportamento da aplicação diante de entradas anômalas, valores astronômicos ou fora do padrão de mercado em lançamentos de compra e venda.
3. **Integridade de Interface e Resiliência Cadastral:** Rastreabilidade de falhas na camada visual de alertas de preços e validação de unicidade de entidades (prevenção de duplicidade de carteiras homônimas no mesmo usuário).

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES

### 2.1 Resumo Consolidado dos Casos de Teste

Abaixo apresenta-se o quadro consolidado dos 12 casos de teste executados na versão 3.0 do Valora:

| ID do Teste | Requisito / Regra | Título do Cenário de Teste | Status Final | Defeito Vinculado |
| :---: | :---: | :--- | :---: | :---: |
| **CT-01** | RF-001, RF-002 | Autenticação e Manutenção de Sessão de Usuário via Web | **Aprovado** | — |
| **CT-02** | RF-004 | Painel Principal com Indicadores de Patrimônio e Ganho de Capital | **Aprovado** | — |
| **CT-03** | RF-006 | Consulta e Integração de Cotações da B3 em Tempo Real (PETR4) | **Aprovado** | — |
| **CT-04** | RF-008 | Cálculo Correto de Preço Médio e Rentabilidade com Valores Padrão | **Aprovado** | — |
| **CT-05** | RF-010 | Agrupamento e Filtragem por Tipos de Ativo (Ações BR, FIIs, Renda Fixa) | **Aprovado** | — |
| **CT-06** | RF-012 | Exportação de Dados da Carteira e Posições em Formato CSV | **Aprovado** | — |
| **CT-07** | RF-015 | Configuração de Regras de Preço-Teto pelo Método Bazin / Graham | **Aprovado** | — |
| **CT-08** | RF-018 | Alternância Ágil entre Carteiras Distintas no Menu Superior | **Aprovado** | — |
| **CT-09** | RNF-004 | Responsividade e Usabilidade da Grade de Ativos em Modo Escuro | **Aprovado** | — |
| **CT-10** | RF-016, RNF-003 | Edição de Alerta de Preço com Estouro de Caracteres e Quebra de Layout | **Reprovado** | **DEF-01** |
| **CT-11** | RF-007, RNF-001 | Lançamento de Compra com Valor Astronômico e Distorção Patrimonial | **Reprovado** | **DEF-02** |
| **CT-12** | RF-005, RN-003 | Criação de Carteiras Duplicadas com o Mesmo Nome no Mesmo Usuário | **Reprovado** | **DEF-03** |

---

### 2.2 Detalhamento dos Casos de Teste Executados

#### CT-01: Autenticação e Manutenção de Sessão de Usuário via Web
* **Requisitos Associados:** RF-001 (Cadastro/Login) e RF-002 (Autenticação).
* **Objetivo:** Verificar se o sistema permite login seguro e mantém o token de autenticação ativo entre recarregamentos de página.
* **Passos para Execução:**
  1. Acessar o endereço da aplicação no navegador.
  2. Efetuar login com credenciais válidas.
  3. Navegar entre as páginas internas e atualizar a aba (F5).
* **Resultado Esperado:** Usuário autenticado com sucesso e sessão preservada sem requisição de novo login.
* **Resultado Obtido:** Acesso imediato à área restrita com perfil carregado.
* **Status:** **Aprovado**.

#### CT-02: Painel Principal com Indicadores de Patrimônio e Ganho de Capital
* **Requisitos Associados:** RF-004 (Visão Geral de Patrimônio).
* **Objetivo:** Avaliar se os cards da Home consolidam o patrimônio total, valor investido e saldo da carteira.
* **Passos para Execução:**
  1. Acessar a tela inicial "Ativos" ou "Início".
  2. Conferir os valores de Patrimônio Total, Valor Investido e Ganho de Capital.
* **Resultado Esperado:** Valores totalizadores coerentes com a soma dos lançamentos vigentes.
* **Resultado Obtido:** Totalizadores calculados e renderizados corretamente para valores padrão.
* **Status:** **Aprovado**.

#### CT-03: Consulta e Integração de Cotações da B3 em Tempo Real
* **Requisitos Associados:** RF-006 (Integração de Cotações de Mercado).
* **Objetivo:** Validar a busca por tickers da B3 e atualização automática do preço de mercado.
* **Passos para Execução:**
  1. No modal de lançamento ou na barra de busca, digitar "PETR4".
  2. Observar a identificação do ativo "Petrobras PN" e a cotação carregada.
* **Resultado Esperado:** Reconhecimento imediato do ativo com preço atualizado.
* **Resultado Obtido:** Cotação de PETR4 obtida com precisão e exibida no grid.
* **Status:** **Aprovado**.

#### CT-04: Cálculo Correto de Preço Médio e Rentabilidade com Valores Padrão
* **Requisitos Associados:** RF-008 (Cálculo Financeiro de Carteira).
* **Objetivo:** Verificar se o preço médio e a rentabilidade percentual refletem as compras registradas.
* **Passos para Execução:**
  1. Realizar compra de 10 cotas com valor convencional de mercado.
  2. Acessar a listagem de posições.
  3. Conferir o preço médio e a variação percentual.
* **Resultado Esperado:** Preço médio idêntico ao custo ponderado de aquisição.
* **Resultado Obtido:** Cálculos matemáticos executados com precisão.
* **Status:** **Aprovado**.

#### CT-05: Agrupamento e Filtragem por Tipos de Ativo
* **Requisitos Associados:** RF-010 (Segmentação de Ativos).
* **Objetivo:** Garantir a separação visual entre Ações BR, FIIs e Renda Fixa na tela de posições.
* **Passos para Execução:**
  1. Acessar "Ativos" > "Posições".
  2. Visualizar a categoria "Ações BR" e recolher/expandir o grupo.
* **Resultado Esperado:** Agrupamento claro com percentual de alocação correspondente.
* **Resultado Obtido:** Grupo "Ações BR" exibido com ícone dedicado e percentual na carteira.
* **Status:** **Aprovado**.

#### CT-06: Exportação de Dados da Carteira e Posições em Formato CSV
* **Requisitos Associados:** RF-012 (Exportação de Dados).
* **Objetivo:** Avaliar o recurso de download da carteira em arquivo estruturado.
* **Passos para Execução:**
  1. Na tela de Ativos, clicar no botão "Exportar CSV".
  2. Abrir o arquivo baixado no Excel ou editor de texto.
* **Resultado Esperado:** Arquivo CSV gerado contendo colunas de ticker, quantidade, preço médio e saldo.
* **Resultado Obtido:** Download realizado com os dados estruturados das posições.
* **Status:** **Aprovado**.

#### CT-07: Configuração de Regras de Preço-Teto pelo Método Bazin / Graham
* **Requisitos Associados:** RF-015 (Análise Fundamentalista / Alertas de Preço).
* **Objetivo:** Verificar a sinalização automática de oportunidades com base no método Décio Bazin (DY mínimo de 6%).
* **Passos para Execução:**
  1. Acessar a tela "Alertas".
  2. Verificar os cards gerados automaticamente para ativos com margem de segurança positiva.
* **Resultado Esperado:** Apresentação do preço-teto Bazin, margem de segurança e identificação da oportunidade.
* **Resultado Obtido:** Oportunidade para PETR4 exibida com cálculo de preço-teto (R$ 61,07) e margem (+22,9%).
* **Status:** **Aprovado**.

#### CT-08: Alternância Ágil entre Carteiras Distintas no Menu Superior
* **Requisitos Associados:** RF-018 (Múltiplas Carteiras).
* **Objetivo:** Verificar se a troca de carteira no topo altera instantaneamente o contexto da tela.
* **Passos para Execução:**
  1. Clicar no seletor de carteiras na navbar superior.
  2. Escolher uma carteira cadastrada.
* **Resultado Esperado:** Recarregamento dos ativos e saldos pertinentes à carteira selecionada.
* **Resultado Obtido:** Contexto atualizado com sucesso.
* **Status:** **Aprovado**.

#### CT-09: Responsividade e Usabilidade da Grade de Ativos em Modo Escuro
* **Requisitos Associados:** RNF-004 (Design de Interface e Usabilidade).
* **Objetivo:** Avaliar a legibilidade de textos, contraste de tabelas e botões no tema escuro.
* **Passos para Execução:**
  1. Navegar pelas telas Ativos, Lançamentos e Carteiras no tema padrão escuro.
  2. Conferir o alinhamento das colunas e destaque de números positivos/negativos.
* **Resultado Esperado:** Interface agradável, legível e em conformidade com contraste visual mínimo.
* **Resultado Obtido:** Cores contrastantes e tipografia consistente.
* **Status:** **Aprovado**.

#### CT-10: Edição de Alerta de Preço com Estouro de Caracteres e Quebra de Layout
* **Requisitos Associados:** RF-016 (Gestão de Alertas) e RNF-003 (Consistência de Interface).
* **Objetivo:** Avaliar se o campo de edição de alerta restringe a quantidade de caracteres e impede o estouro visual do container.
* **Passos para Execução:**
  1. Acessar a aba "Alertas".
  2. Localizar o card "Oportunidade de compra: PETR4".
  3. Clicar no botão "Editar" e inserir um texto descritivo longo contendo caracteres contínuos sem espaços ("eeee...").
  4. Salvar a edição e observar o card resultante na tela.
* **Resultado Esperado:** O campo deve limitar a inserção (`maxLength="150"` ou similar) e o container CSS deve aplicar `overflow-wrap: anywhere` ou `word-break: break-word`, quebrando a linha sem vazar do card.
* **Resultado Obtido:** O texto digitado ultrapassou a borda direita do card, vazando para o espaço escuro exterior e quebrando o layout da interface.
* **Status:** **Reprovado** (Vinculado ao defeito **DEF-01**).

#### CT-11: Lançamento de Compra com Valor Astronômico e Distorção Patrimonial
* **Requisitos Associados:** RF-007 (Lançamento de Operações), RNF-001 (Integridade Financeira) e Análise de Valores-Limite (BVA).
* **Objetivo:** Verificar se o formulário de lançamentos valida limites superiores razoáveis de preço por ação e quantidade.
* **Passos para Execução:**
  1. Clicar no botão "+ Lançamento" no topo da tela.
  2. Selecionar Tipo "Ações BR", Ativo "PETR4", Quantidade "2".
  3. No campo "Preço (BRL)", digitar a quantia absurda `999999999999` (quase 1 trilhão de reais por cota).
  4. Observar o cálculo do "Valor total" exibindo `R$ 2.000.000.000.000,00` e clicar no botão "Salvar".
  5. Acessar a aba "Ativos" para verificar os lançamentos previamente aceitos.
* **Resultado Esperado:** O sistema deve impor um teto máximo de valor unitário ou alertar inconsistência com a cotação real do ativo (ex: teto de R$ 1.000.000,00), impedindo o envio de valores irreais. Em caso de payload excessivo, a API deve responder de forma amigável com validação HTTP 400.
* **Resultado Obtido:** O modal permitiu digitar valores na casa dos trilhões. Ao submeter, o backend sofreu falha de banco de dados/overflow retornando o erro genérico *"Não foi possível salvar o lançamento. Tente novamente."*. Adicionalmente, lançamentos desproporcionais já persistidos geraram um *Valor Investido* de `R$ 2.000.000.000.128,00` e um *Preço Médio* surreal de `R$ 500 bilhões`, corrompendo totalmente a inteligência financeira do sistema.
* **Status:** **Reprovado** (Vinculado ao defeito **DEF-02**).

#### CT-12: Criação de Carteiras Duplicadas com o Mesmo Nome no Mesmo Usuário
* **Requisitos Associados:** RF-005 (Gestão de Carteiras) e RN-003 (Unicidade de Carteiras por Usuário).
* **Objetivo:** Avaliar se o sistema bloqueia a criação de carteiras homônimas no mesmo perfil de usuário.
* **Passos para Execução:**
  1. Acessar o menu "Carteiras".
  2. Clicar em "+ Nova carteira" e cadastrar o nome "carteira teste".
  3. Clicar novamente em "+ Nova carteira", preencher o mesmo nome "carteira teste" e salvar.
  4. Observar a grade de carteiras disponíveis.
* **Resultado Esperado:** O sistema deve validar a unicidade do nome da carteira para o usuário conectado, alertando que já existe uma carteira com essa nomenclatura e bloqueando a duplicidade.
* **Resultado Obtido:** O sistema aceitou o cadastro sem qualquer validação, gerando dois cards idênticos chamados "carteira teste". Isso cria ambiguidade crítica de usabilidade no seletor da navbar, onde o usuário não consegue discernir qual das duas carteiras homônimas está ativa.
* **Status:** **Reprovado** (Vinculado ao defeito **DEF-03**).

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Em conformidade rigorosa com a Fase 2 da instrução oficial da 3ª Bateria de Testes, formalizam-se abaixo os 3 defeitos detectados e evidenciados visualmente no Valora:

### Defeito Detectado: DEF-01

* **Título:** Ausência de limite de caracteres e quebra de linha no campo de edição de alerta provocando estouro de layout
* **Caso de Teste Relacionado:** CT-10
* **Requisitos Violados:** RF-016 (Edição de Alertas) e RNF-003 (Consistência de Interface)
* **Passos para Reprodução:**
  1. Na barra superior da aplicação, acessar a tela "Alertas".
  2. No card de alerta ("Oportunidade de compra: PETR4"), clicar em "Editar".
  3. Inserir uma sequência de caracteres contínuos sem espaços ("eeee...").
  4. Salvar as alterações e inspecionar visualmente o card.
* **Resultado Esperado:** O campo de edição deve possuir atributo `maxLength` para impedir textos excessivos e a classe CSS do card deve incluir regras de quebra forçada de palavras (`word-break: break-word` ou `overflow-wrap: anywhere`), mantendo o conteúdo confinado ao container.
* **Resultado Obtido:** O texto digitado ultrapassou a borda do card, estendendo-se horizontalmente sobre a área externa escura da tela e quebrando o layout da aplicação.
* **Evidência do Defeito:**
  * `evidencias/DEF01_alerta_estouro_layout_caracteres.png`: Captura do card de alertas demonstrando a cadeia de caracteres "e" vazando para fora da margem delimitadora.
* **Severidade:** **Média** (Defeito de usabilidade e responsividade visual).
* **Prioridade:** **Média** (Requer ajuste simples de CSS e restrição de input).
* **Status:** **Aberto**

---

### Defeito Detectado: DEF-02

* **Título:** Permissão de valores astronômicos em lançamentos causando erro de servidor e distorção total das métricas patrimoniais
* **Caso de Teste Relacionado:** CT-11
* **Requisitos Violados:** RF-007 (Lançamentos de Ativos), RNF-001 (Integridade e Robustez Financeira) e Princípios de BVA
* **Passos para Reprodução:**
  1. Abrir o modal "+ Lançamento" na aplicação web.
  2. Preencher Ativo como `PETR4`, Quantidade como `2` e Preço unitário como `999999999999` (R$ 999 bilhões).
  3. Observar a soma total calculada em `R$ 2.000.000.000.000,00` e clicar em "Salvar".
  4. Analisar a resposta de erro retornada no modal.
  5. Navegar até a tela "Ativos" para inspecionar os números consolidados de patrimônio.
* **Resultado Esperado:** O formulário de lançamentos deve aplicar validação de valor-limite máximo (ex: teto de R$ 1 milhão por ativo) ou alertar inconsistência com o preço de mercado da B3, bloqueando a submissão de valores absurdos. Em caso de dados anômalos, o backend deve retornar código HTTP 400 amigável.
* **Resultado Obtido:** O formulário permitiu submeter R$ 2 trilhões, estourando os tipos numéricos do banco de dados e disparando a mensagem de erro: *"Não foi possível salvar o lançamento. Tente novamente."*. Adicionalmente, nos lançamentos já salvos com valores anômalos, a tela de ativos exibiu um *Valor Investido* de **R$ 2.000.000.000.128,00** e um *Preço Médio* de **R$ 500 bilhões por ação**, gerando distorção patrimonial catastrófica na carteira.
* **Evidências do Defeito:**
  * `evidencias/DEF02_lancamento_valor_astronomico_erro.png`: Modal "Adicionar Lançamento" com preço de R$ 999 bilhões e erro vermelho de falha ao salvar.
  * `evidencias/DEF02_patrimonio_distorcido_valor_absurdo.png`: Tela de Ativos exibindo Valor Investido de R$ 2 trilhões e Preço Médio de R$ 500 bilhões.
* **Severidade:** **Alta** (Compromete a confiabilidade dos dados contábeis e quebra a persistência do backend).
* **Prioridade:** **Alta** (Urgente para salvaguardar a integridade das fórmulas de rentabilidade e tipos de dados no banco).
* **Status:** **Aberto**

---

### Defeito Detectado: DEF-03

* **Título:** Ausência de validação de unicidade de nomes de carteiras gerando duplicidade e ambiguidade no seletor de navegação
* **Caso de Teste Relacionado:** CT-12
* **Requisitos Violados:** RF-005 (Gestão de Carteiras) e RN-003 (Unicidade de Carteiras por Usuário)
* **Passos para Reprodução:**
  1. Acessar a tela "Carteiras" na aplicação.
  2. Cadastrar uma carteira com o nome `carteira teste`.
  3. Clicar novamente em "+ Nova carteira" e cadastrar outro registro com o nome idêntico `carteira teste`.
  4. Acessar o seletor de carteiras no topo da tela (navbar).
* **Resultado Esperado:** O sistema deve verificar a existência prévia de carteira com a mesma denominação para o usuário ativo e impedir o cadastro duplicado, exibindo aviso informativo (ex: *"Você já possui uma carteira chamada 'carteira teste'"*).
* **Resultado Obtido:** A aplicação permitiu o cadastramento irrestrito de carteiras homônimas, exibindo dois cards gêmeos "carteira teste". No seletor rápido do topo, ambas aparecem indistinguíveis, impossibilitando o usuário de identificar qual carteira está sendo manipulada.
* **Evidência do Defeito:**
  * `evidencias/DEF03_carteiras_duplicadas_mesmo_nome.png`: Tela Carteiras apresentando dois cartões idênticos com o nome "carteira teste".
* **Severidade:** **Média** (Ambiguidade de navegação e risco de associação incorreta de investimentos).
* **Prioridade:** **Alta** (Necessária para garantir a integridade relacional entre carteiras, lançamentos e ativos).
* **Status:** **Aberto**

---

## 4. INDICADORES DE QUALIDADE E CONFORMIDADE (ISTQB & ISO/IEC 25010)

### 4.1 Métricas de Execução da 3ª Bateria
* **Total de Casos de Teste Mapeados e Executados:** 12
* **Casos de Teste Aprovados:** 9 (75,00%)
* **Casos de Teste Reprovados:** 3 (25,00%)
* **Casos de Teste Bloqueados:** 0 (0,00%)
* **Total de Defeitos Críticos Registrados:** 3 (DEF-01, DEF-02 e DEF-03)

### 4.2 Avaliação segundo as Dimensões da ISO/IEC 25010
| Característica de Qualidade | Grau de Maturidade | Análise Técnica e Diagnóstico |
| :--- | :---: | :--- |
| **Adequação Funcional** | **Bom** | Integração em tempo real com cotações da B3 e cálculos de preço-teto Bazin operam conforme especificado. |
| **Confiabilidade & Integridade** | **Atenção** | A falta de restrição para números astronômicos (DEF-02) e duplicidade de carteiras (DEF-03) expõe fraquezas na consistência dos dados contábeis. |
| **Usabilidade & Acessibilidade** | **Atenção** | Interface moderna com tema escuro elegante, porém prejudicada pelo vazamento de texto no card de alertas (DEF-01) e ambiguidade no seletor de carteiras. |
| **Eficiência de Desempenho** | **Excelente** | Resposta rápida nas consultas de ativos e carregamento ágil das telas publicadas na Vercel. |

### 4.3 Parecer Técnico e Recomendações
O sistema **Valora** apresenta uma proposta visual atraente e recursos analíticos sofisticados para o mercado de ações brasileiro. Para que a solução atinja grau institucional de qualidade, recomenda-se à equipe de engenharia:
1. **Sanitização de Valores Financeiros:** Impor regras estritas de valor-limite nos campos de preço e quantidade, alinhando os lançamentos a parâmetros reais de mercado.
2. **Unicidade de Carteiras:** Adicionar índice único composto (`UNIQUE(user_id, nome)`) no banco de dados e validação correspondente no formulário frontend.
3. **Refinamento CSS:** Aplicar `overflow-wrap: anywhere` em todos os blocos de texto dinâmicos da plataforma.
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
    run_title.font.color.rgb = RGBColor(0x92, 0x40, 0x0E) # Amber 800

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = p_sub.add_run("3ª Bateria de Testes: Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)\nVersão 3.0 — Avaliação e Homologação do Sistema Valora")
    run_sub.font.size = Pt(12)
    run_sub.font.bold = True
    run_sub.font.color.rgb = RGBColor(0xD9, 0x77, 0x06) # Amber 600

    # Tabela de Metadados
    meta_table = doc.add_table(rows=6, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Sistema Avaliado:", "Valora — Ferramenta de Apoio a Investimentos"),
        ("Versão Homologada:", "3.0 (Ambiente Web / Produção — investvalora.vercel.app)"),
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
        set_cell_background(c0, "FEF3C7") # Amber 100
        set_cell_background(c1, "F8FAFC")
        set_cell_margins(c0, 50, 50, 80, 80)
        set_cell_margins(c1, 50, 50, 80, 80)
    
    doc.add_paragraph()

    # 1. APRESENTAÇÃO E OBJETIVOS
    h1 = doc.add_paragraph()
    r = h1.add_run("1. APRESENTAÇÃO E OBJETIVOS")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x92, 0x40, 0x0E)

    doc.add_paragraph(
        "Este documento formaliza a execução e os resultados obtidos na 3ª Bateria de Testes de Software do sistema Valora (Versão 3.0), atendendo com rigor metodológico aos padrões estabelecidos para o Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos) da disciplina de PDS."
    )
    doc.add_paragraph(
        "O objetivo central consistiu em avaliar o comportamento da plataforma web de investimentos quanto à confiabilidade dos dados contábeis, consistência dos cálculos patrimoniais, análise de valores-limite em lançamentos e resiliência visual frente a textos longos e cadastros duplicados de carteiras."
    )

    # 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO
    h2 = doc.add_paragraph()
    r = h2.add_run("2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES")
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x92, 0x40, 0x0E)

    doc.add_paragraph("Abaixo apresenta-se o quadro consolidado dos 12 casos de teste executados na versão 3.0:")

    t_summary = doc.add_table(rows=13, cols=5)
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
        set_cell_background(cell, "92400E")
        set_cell_margins(cell, 60, 60, 60, 60)

    rows_data = [
        ("CT-01", "RF-001", "Autenticação e Manutenção de Sessão de Usuário via Web", "Aprovado", "—"),
        ("CT-02", "RF-004", "Painel Principal com Indicadores de Patrimônio e Ganho de Capital", "Aprovado", "—"),
        ("CT-03", "RF-006", "Consulta e Integração de Cotações da B3 em Tempo Real (PETR4)", "Aprovado", "—"),
        ("CT-04", "RF-008", "Cálculo Correto de Preço Médio e Rentabilidade com Valores Padrão", "Aprovado", "—"),
        ("CT-05", "RF-010", "Agrupamento e Filtragem por Tipos de Ativo (Ações BR, FIIs)", "Aprovado", "—"),
        ("CT-06", "RF-012", "Exportação de Dados da Carteira e Posições em Formato CSV", "Aprovado", "—"),
        ("CT-07", "RF-015", "Configuração de Regras de Preço-Teto pelo Método Bazin", "Aprovado", "—"),
        ("CT-08", "RF-018", "Alternância Ágil entre Carteiras Distintas no Menu Superior", "Aprovado", "—"),
        ("CT-09", "RNF-004", "Responsividade e Usabilidade da Grade de Ativos em Modo Escuro", "Aprovado", "—"),
        ("CT-10", "RF-016", "Edição de Alerta de Preço com Estouro de Caracteres e Quebra de Layout", "Reprovado", "DEF-01"),
        ("CT-11", "RF-007", "Lançamento de Compra com Valor Astronômico e Distorção Patrimonial", "Reprovado", "DEF-02"),
        ("CT-12", "RF-005", "Criação de Carteiras Duplicadas com o Mesmo Nome no Mesmo Usuário", "Reprovado", "DEF-03")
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
    r.font.color.rgb = RGBColor(0x92, 0x40, 0x0E)

    defects = [
        {
            "id": "DEF-01",
            "title": "Ausência de limite de caracteres e quebra de linha no campo de edição de alerta provocando estouro de layout",
            "ct": "CT-10",
            "req": "RF-016 (Edição de Alertas) e RNF-003 (Consistência de Interface)",
            "steps": [
                "Na barra superior da aplicação, acessar a tela 'Alertas'.",
                "No card de alerta ('Oportunidade de compra: PETR4'), clicar em 'Editar'.",
                "Inserir uma sequência de caracteres contínuos sem espaços ('eeee...').",
                "Salvar as alterações e inspecionar visualmente o card."
            ],
            "expected": "O campo de edição deve possuir atributo maxLength e a classe CSS do card deve incluir regras de quebra de linha forçada, mantendo o texto dentro do container.",
            "obtained": "O texto digitado ultrapassou a borda direita do card, vazando horizontalmente sobre o fundo escuro externo e quebrando o layout da aplicação.",
            "severity": "Média",
            "priority": "Média",
            "status": "Aberto",
            "evidences": [
                ("DEF01_alerta_estouro_layout_caracteres.png", "Figura 1: Card de alertas com cadeia de caracteres 'e' vazando para fora da margem delimitadora.")
            ]
        },
        {
            "id": "DEF-02",
            "title": "Permissão de valores astronômicos em lançamentos causando erro de servidor e distorção total das métricas patrimoniais",
            "ct": "CT-11",
            "req": "RF-007 (Lançamentos de Ativos) e RNF-001 (Integridade Financeira / BVA)",
            "steps": [
                "Abrir o modal '+ Lançamento' na aplicação web.",
                "Preencher Ativo como PETR4, Quantidade 2 e Preço unitário como 999999999999 (R$ 999 bilhões).",
                "Observar o Valor Total de R$ 2 trilhões calculado e clicar em 'Salvar'.",
                "Observar o erro genérico exibido no rodapé do modal.",
                "Navegar até a tela 'Ativos' para inspecionar os números consolidados de patrimônio."
            ],
            "expected": "O formulário deve aplicar validação de valor-limite máximo razoável ou alertar inconsistência com o preço de mercado da B3, impedindo o envio de valores absurdos.",
            "obtained": "O modal permitiu digitar valores astronômicos, gerando erro de banco de dados/overflow ('Não foi possível salvar o lançamento. Tente novamente.') e, nos lançamentos aceitos, inflou o Valor Investido para R$ 2 trilhões com Preço Médio de R$ 500 bilhões.",
            "severity": "Alta",
            "priority": "Alta",
            "status": "Aberto",
            "evidences": [
                ("DEF02_lancamento_valor_astronomico_erro.png", "Figura 2: Modal Adicionar Lançamento com valor de R$ 2 trilhões e falha do servidor ao salvar."),
                ("DEF02_patrimonio_distorcido_valor_absurdo.png", "Figura 3: Tela de Ativos exibindo Valor Investido de R$ 2 trilhões e Preço Médio de R$ 500 bilhões.")
            ]
        },
        {
            "id": "DEF-03",
            "title": "Ausência de validação de unicidade de nomes de carteiras gerando duplicidade e ambiguidade no seletor de navegação",
            "ct": "CT-12",
            "req": "RF-005 (Gestão de Carteiras) e RN-003 (Unicidade de Carteiras por Usuário)",
            "steps": [
                "Acessar a tela 'Carteiras' na aplicação.",
                "Cadastrar uma carteira com o nome 'carteira teste'.",
                "Clicar novamente em '+ Nova carteira' e cadastrar outro registro com o nome idêntico 'carteira teste'.",
                "Acessar o seletor de carteiras no topo da tela (navbar)."
            ],
            "expected": "O sistema deve verificar a existência prévia de carteira com o mesmo nome para o usuário e impedir o cadastro duplicado com alerta informativo.",
            "obtained": "A aplicação permitiu cadastrar carteiras homônimas sem restrição, exibindo dois cards gêmeos e gerando ambiguidade no seletor do topo.",
            "severity": "Média",
            "priority": "Alta",
            "status": "Aberto",
            "evidences": [
                ("DEF03_carteiras_duplicadas_mesmo_nome.png", "Figura 4: Tela Carteiras apresentando dois cartões idênticos com a denominação 'carteira teste'.")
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
    r.font.color.rgb = RGBColor(0x92, 0x40, 0x0E)

    doc.add_paragraph(
        "A 3ª Bateria de Testes do Valora totalizou 12 casos de teste formais, registrando 9 aprovações (75,00%) e 3 reprovações (25,00%). Os 3 defeitos detectados concentram-se na validação de limites numéricos financeiros, restrição de unicidade cadastral e regras de CSS para quebra de texto."
    )

    doc.save(DOCX_PATH)
    print(f"Generated {DOCX_PATH}")

def create_pdf():
    img_def1 = img_to_b64("DEF01_alerta_estouro_layout_caracteres.png")
    img_def2_modal = img_to_b64("DEF02_lancamento_valor_astronomico_erro.png")
    img_def2_grid = img_to_b64("DEF02_patrimonio_distorcido_valor_absurdo.png")
    img_def3 = img_to_b64("DEF03_carteiras_duplicadas_mesmo_nome.png")

    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>3ª Bateria de Testes — Valora v3.0</title>
    <style>
        @page {{
            size: A4;
            margin: 12mm 14mm 14mm 14mm;
            @top-right {{
                content: "3ª Bateria de Testes — Valora v3.0";
                font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
                font-size: 8pt;
                color: #78716c;
            }}
            @bottom-left {{
                content: "UNIFAN • Prática em Desenvolvimento de Software (PDS)";
                font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
                font-size: 8pt;
                color: #78716c;
            }}
            @bottom-right {{
                content: "Página " counter(page) " de " counter(pages);
                font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
                font-size: 8pt;
                color: #78716c;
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
            border-bottom: 2.5px solid #d97706;
            padding-bottom: 5px;
            margin-bottom: 7px;
        }}

        .main-title {{
            font-size: 16pt;
            font-weight: 800;
            color: #92400e;
            margin: 0 0 2px 0;
            letter-spacing: -0.5px;
        }}

        .sub-title {{
            font-size: 9.2pt;
            font-weight: 600;
            color: #b45309;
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
            color: #92400e;
            background-color: #fef3c7;
            width: 25%;
        }}

        .meta-val {{
            background-color: #ffffff;
            color: #334155;
        }}

        h2 {{
            font-size: 11pt;
            font-weight: 700;
            color: #92400e;
            border-left: 4px solid #d97706;
            padding-left: 7px;
            margin-top: 8px;
            margin-bottom: 4px;
            page-break-after: avoid;
        }}

        h3 {{
            font-size: 9.8pt;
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
            background-color: #92400e;
            color: #ffffff;
            font-weight: 700;
            text-align: left;
            padding: 4px 5px;
            border: 1px solid #92400e;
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
            padding: 7px 9px;
            margin-bottom: 9px;
            page-break-inside: avoid;
        }}

        .defect-meta-table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 3px;
            margin-bottom: 5px;
            font-size: 8pt;
        }}

        .defect-meta-table td {{
            padding: 2.8px 5px;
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
            margin: 2px 0 5px 12px;
            padding-left: 0;
            font-size: 8pt;
        }}

        li {{
            margin-bottom: 1.5px;
        }}

        .evidence-table {{
            width: 100%;
            border-collapse: collapse;
            border: none;
            margin-top: 5px;
            margin-bottom: 2px;
        }}

        .evidence-table td {{
            border: none;
            padding: 2px 5px;
            text-align: center;
            vertical-align: top;
        }}

        .evidence-img {{
            max-height: 190px;
            width: auto;
            max-width: 98%;
            border: 1px solid #cbd5e1;
            border-radius: 4px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.12);
        }}

        .caption {{
            font-size: 7.5pt;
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
            border-top: 3px solid #d97706;
            border-radius: 4px;
            padding: 6px;
            text-align: center;
        }}

        .metric-num {{
            font-size: 14pt;
            font-weight: 800;
            color: #92400e;
            margin-bottom: 1px;
        }}

        .metric-label {{
            font-size: 7.2pt;
            font-weight: 600;
            color: #78716c;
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
        <div class="sub-title">3ª Bateria de Testes: Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)<br>Versão 3.0 — Avaliação e Homologação do Sistema Valora</div>
    </div>

    <table class="meta-table">
        <tr>
            <td class="meta-label">Sistema Avaliado:</td>
            <td class="meta-val"><strong>Valora</strong> — Ferramenta de Apoio a Investimentos</td>
        </tr>
        <tr>
            <td class="meta-label">Versão Homologada:</td>
            <td class="meta-val">3.0 (Ambiente Web / Produção — investvalora.vercel.app)</td>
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
        Este documento formaliza a execução e os resultados obtidos na <strong>3ª Bateria de Testes de Software do sistema Valora (Versão 3.0)</strong>, orientada rigorosamente pelo regulamento pedagógico do PDS (Bloco 3 e Bloco 4).
    </p>
    <p>
        O objetivo desta avaliação consistiu em submeter a plataforma web a testes de robustez contábil, análise de valores-limite (BVA), integridade de interface e consistência de regras financeiras, rastreando a correta consolidação de ativos da B3 (ex: PETR4, ITUB4), precificação Bazin e isolamento cadastral de múltiplas carteiras.
    </p>

    <h2>2. Bloco 3: Especificação e Execução de Testes</h2>
    <p>Foram executados 12 casos de teste formais, detalhados no quadro consolidado a seguir:</p>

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
                <td>Autenticação e Manutenção de Sessão de Usuário via Web</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-02</strong></td>
                <td style="text-align: center;">RF-004</td>
                <td>Painel Principal com Indicadores de Patrimônio e Ganho de Capital</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-03</strong></td>
                <td style="text-align: center;">RF-006</td>
                <td>Consulta e Integração de Cotações da B3 em Tempo Real (PETR4)</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-04</strong></td>
                <td style="text-align: center;">RF-008</td>
                <td>Cálculo Correto de Preço Médio e Rentabilidade com Valores Padrão</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-05</strong></td>
                <td style="text-align: center;">RF-010</td>
                <td>Agrupamento e Filtragem por Tipos de Ativo (Ações BR, FIIs)</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-06</strong></td>
                <td style="text-align: center;">RF-012</td>
                <td>Exportação de Dados da Carteira e Posições em Formato CSV</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-07</strong></td>
                <td style="text-align: center;">RF-015</td>
                <td>Configuração de Regras de Preço-Teto pelo Método Bazin</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-08</strong></td>
                <td style="text-align: center;">RF-018</td>
                <td>Alternância Ágil entre Carteiras Distintas no Menu Superior</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-09</strong></td>
                <td style="text-align: center;">RNF-004</td>
                <td>Responsividade e Usabilidade da Grade de Ativos em Modo Escuro</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-10</strong></td>
                <td style="text-align: center;">RF-016</td>
                <td>Edição de Alerta de Preço com Estouro de Caracteres e Quebra de Layout</td>
                <td style="text-align: center;"><span class="badge-reprovado">Reprovado</span></td>
                <td style="text-align: center;"><strong>DEF-01</strong></td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-11</strong></td>
                <td style="text-align: center;">RF-007</td>
                <td>Lançamento de Compra com Valor Astronômico e Distorção Patrimonial</td>
                <td style="text-align: center;"><span class="badge-reprovado">Reprovado</span></td>
                <td style="text-align: center;"><strong>DEF-02</strong></td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-12</strong></td>
                <td style="text-align: center;">RF-005</td>
                <td>Criação de Carteiras Duplicadas com o Mesmo Nome no Mesmo Usuário</td>
                <td style="text-align: center;"><span class="badge-reprovado">Reprovado</span></td>
                <td style="text-align: center;"><strong>DEF-03</strong></td>
            </tr>
        </tbody>
    </table>

    <div class="page-break"></div>

    <h2>3. Bloco 4: Registro e Classificação de Defeitos</h2>
    <p>A seguir, formalizam-se os 3 defeitos detectados e evidenciados visualmente na versão 3.0:</p>

    <!-- DEF-01 -->
    <div class="defect-box">
        <h3>Defeito Detectado: DEF-01 — Ausência de limite de caracteres e quebra de linha no campo de alerta provocando estouro de layout</h3>
        <table class="defect-meta-table">
            <tr>
                <td class="defect-meta-label">Caso de Teste:</td>
                <td class="defect-meta-val">CT-10 (Edição de Alerta de Preço com Estouro de Layout)</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Requisitos Violados:</td>
                <td class="defect-meta-val">RF-016 (Edição de Alertas) e RNF-003 (Consistência de Interface)</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Severidade Técnica:</td>
                <td class="defect-meta-val"><strong style="color: #b45309;">Média</strong> — Quebra estética e responsiva do card.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Prioridade de Correção:</td>
                <td class="defect-meta-val"><strong style="color: #b45309;">Média</strong> — Correção pontual de CSS e limitação de caracteres.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Status do Defeito:</td>
                <td class="defect-meta-val"><strong style="color: #b91c1c;">Aberto</strong></td>
            </tr>
            <tr>
                <td class="defect-meta-label">Resultado Esperado:</td>
                <td class="defect-meta-val">O campo de edição deve possuir atributo maxLength e a classe CSS do card deve incluir regras de quebra forçada (<em>word-break: break-word</em> ou <em>overflow-wrap: anywhere</em>), mantendo o texto dentro do container.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Resultado Obtido:</td>
                <td class="defect-meta-val">O texto contínuo ("eeee...") ultrapassou a borda direita do card, estendendo-se horizontalmente sobre a área externa escura da tela e quebrando o layout da interface.</td>
            </tr>
        </table>

        <p style="font-weight: bold; margin-top: 4px; margin-bottom: 2px;">Passos para Reprodução:</p>
        <ol>
            <li>Na barra superior da aplicação, acessar a tela "Alertas".</li>
            <li>No card de alerta ("Oportunidade de compra: PETR4"), clicar em "Editar".</li>
            <li>Inserir uma sequência de caracteres contínuos sem espaços ("eeee...").</li>
            <li>Salvar as alterações e inspecionar visualmente o card.</li>
        </ol>

        <div style="text-align: center; margin: 4px 0;">
            <img src="{img_def1}" class="evidence-img" alt="Estouro de alerta" style="max-height: 140px;">
            <div class="caption">Figura 1: Card de alertas com cadeia de caracteres 'e' vazando para fora da margem delimitadora.</div>
        </div>
    </div>

    <!-- DEF-03 -->
    <div class="defect-box">
        <h3>Defeito Detectado: DEF-03 — Ausência de validação de unicidade de nomes de carteiras gerando duplicidade e ambiguidade no seletor</h3>
        <table class="defect-meta-table">
            <tr>
                <td class="defect-meta-label">Caso de Teste:</td>
                <td class="defect-meta-val">CT-12 (Criação de Carteiras Duplicadas com o Mesmo Nome)</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Requisitos Violados:</td>
                <td class="defect-meta-val">RF-005 (Gestão de Carteiras) e RN-003 (Unicidade de Carteiras por Usuário)</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Severidade Técnica:</td>
                <td class="defect-meta-val"><strong style="color: #b45309;">Média</strong> — Ambiguidade de navegação e risco de associação errônea de ativos.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Prioridade de Correção:</td>
                <td class="defect-meta-val"><strong style="color: #b91c1c;">Alta</strong> — Risco direto de lançamentos contábeis na carteira errada.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Status do Defeito:</td>
                <td class="defect-meta-val"><strong style="color: #b91c1c;">Aberto</strong></td>
            </tr>
            <tr>
                <td class="defect-meta-label">Resultado Esperado:</td>
                <td class="defect-meta-val">O sistema deve verificar a existência prévia de carteira homônima para o mesmo usuário e impedir a duplicação com alerta informativo.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Resultado Obtido:</td>
                <td class="defect-meta-val">O sistema permitiu cadastrar carteiras homônimas ("carteira teste"), gerando dois cards idênticos e impossibilitando o usuário de distinguir qual carteira está ativa no topo.</td>
            </tr>
        </table>

        <p style="font-weight: bold; margin-top: 4px; margin-bottom: 2px;">Passos para Reprodução:</p>
        <ol>
            <li>Acessar a tela "Carteiras" na aplicação.</li>
            <li>Cadastrar uma carteira com o nome "carteira teste".</li>
            <li>Cadastrar novamente outra carteira com o nome idêntico "carteira teste".</li>
            <li>Acessar o seletor de carteiras no topo da tela (navbar).</li>
        </ol>

        <div style="text-align: center; margin: 4px 0;">
            <img src="{img_def3}" class="evidence-img" alt="Carteiras duplicadas" style="max-height: 125px;">
            <div class="caption">Figura 2: Tela Carteiras apresentando dois cartões idênticos com a denominação 'carteira teste'.</div>
        </div>
    </div>

    <div class="page-break"></div>

    <!-- DEF-02 -->
    <div class="defect-box">
        <h3>Defeito Detectado: DEF-02 — Permissão de valores astronômicos em lançamentos causando erro de servidor e distorção patrimonial</h3>
        <table class="defect-meta-table">
            <tr>
                <td class="defect-meta-label">Caso de Teste:</td>
                <td class="defect-meta-val">CT-11 (Lançamento com Valores Astronômicos e Distorção Patrimonial)</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Requisitos Violados:</td>
                <td class="defect-meta-val">RF-007 (Lançamentos de Ativos) e RNF-001 (Integridade Financeira / Análise de Valores-Limite)</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Severidade Técnica:</td>
                <td class="defect-meta-val"><strong style="color: #b91c1c;">Alta</strong> — Quebra a persistência do backend e corrompe a inteligência financeira.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Prioridade de Correção:</td>
                <td class="defect-meta-val"><strong style="color: #b91c1c;">Alta</strong> — Urgente para resguardar os tipos de dados e a confiabilidade dos saldos.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Status do Defeito:</td>
                <td class="defect-meta-val"><strong style="color: #b91c1c;">Aberto</strong></td>
            </tr>
            <tr>
                <td class="defect-meta-label">Resultado Esperado:</td>
                <td class="defect-meta-val">O formulário deve aplicar validação de valor-limite máximo razoável ou alertar inconsistência com a cotação real do mercado, bloqueando a submissão de valores absurdos.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Resultado Obtido:</td>
                <td class="defect-meta-val">O modal permitiu digitar valores astronômicos, gerando erro de banco de dados/overflow ("Não foi possível salvar o lançamento. Tente novamente.") e, nos lançamentos aceitos, inflou o Valor Investido para R$ 2 trilhões com Preço Médio de R$ 500 bilhões.</td>
            </tr>
        </table>

        <p style="font-weight: bold; margin-top: 4px; margin-bottom: 2px;">Passos para Reprodução:</p>
        <ol>
            <li>Abrir o modal "+ Lançamento" na aplicação web.</li>
            <li>Preencher Ativo como PETR4, Quantidade 2 e Preço unitário como 999999999999 (R$ 999 bilhões).</li>
            <li>Observar o Valor Total de R$ 2 trilhões calculado e clicar em "Salvar".</li>
            <li>Observar o erro retornado no modal e verificar o impacto nos números consolidados na aba Ativos.</li>
        </ol>

        <table class="evidence-table">
            <tr>
                <td style="width: 44%;">
                    <img src="{img_def2_modal}" class="evidence-img" alt="Modal com erro de 2 trilhões" style="max-height: 250px;">
                    <div class="caption">Figura 3: Modal de lançamento com R$ 2 trilhões e erro de servidor.</div>
                </td>
                <td style="width: 56%;">
                    <img src="{img_def2_grid}" class="evidence-img" alt="Patrimônio distorcido" style="max-height: 250px;">
                    <div class="caption">Figura 4: Grid de Ativos exibindo R$ 2 trilhões investidos e Preço Médio de R$ 500 bilhões.</div>
                </td>
            </tr>
        </table>
    </div>

    <div class="page-break"></div>

    <h2>4. Indicadores de Qualidade e Conformidade (ISTQB & ISO/IEC 25010)</h2>

    <div class="metrics-card">
        <div class="metric-item">
            <div class="metric-num">12</div>
            <div class="metric-label">Cenários Executados</div>
        </div>
        <div class="metric-item">
            <div class="metric-num" style="color: #059669;">9</div>
            <div class="metric-label">Aprovados (75,0%)</div>
        </div>
        <div class="metric-item">
            <div class="metric-num" style="color: #dc2626;">3</div>
            <div class="metric-label">Reprovados (25,0%)</div>
        </div>
        <div class="metric-item">
            <div class="metric-num" style="color: #2563eb;">0</div>
            <div class="metric-label">Bloqueados (0%)</div>
        </div>
    </div>

    <p>
        A aplicação dos preceitos do modelo de qualidade <strong>ISO/IEC 25010</strong> permitiu mapear o grau de conformidade técnica do Valora em sua versão 3.0:
    </p>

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
                <td>Integração em tempo real com cotações da B3 e fórmulas de preço-teto Bazin operam conforme especificado para valores padrão de mercado.</td>
            </tr>
            <tr>
                <td><strong>Confiabilidade & Integridade</strong></td>
                <td style="text-align: center;"><span class="badge-reprovado">Atenção</span></td>
                <td>A falta de restrição para números astronômicos (DEF-02) e duplicidade de carteiras (DEF-03) expõe vulnerabilidades severas na consistência contábil.</td>
            </tr>
            <tr>
                <td><strong>Usabilidade & Estética</strong></td>
                <td style="text-align: center;"><span class="badge-reprovado">Atenção</span></td>
                <td>Tema escuro moderno e atraente, porém prejudicado pelo vazamento de texto contínuo no card de alertas (DEF-01) e ambiguidade de seleção de carteiras.</td>
            </tr>
            <tr>
                <td><strong>Eficiência de Desempenho</strong></td>
                <td style="text-align: center;"><span class="badge-aprovado">Excelente</span></td>
                <td>Respostas rápidas nas consultas de ativos da B3 e transições ágeis entre abas no ambiente de produção da Vercel.</td>
            </tr>
        </tbody>
    </table>

    <h2>5. Conclusão e Parecer Técnico</h2>
    <p>
        A <strong>3ª Bateria de Testes de Software do sistema Valora</strong> demonstrou alto valor agregado em recursos analíticos para investidores, contudo revelou carências cruciais na camada de validação e sanitização de dados.
    </p>
    <p>
        Os três defeitos documentados nesta bateria (DEF-01, DEF-02 e DEF-03) exigem atuação imediata da equipe de desenvolvimento: impor tetos máximos para valores monetários nos lançamentos, implementar índice de unicidade por usuário para nomes de carteiras e aplicar propriedades CSS de quebra forçada de linha. Com tais refinamentos, a ferramenta estará plenamente apta para uso seguro e confiável no mercado financeiro.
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

