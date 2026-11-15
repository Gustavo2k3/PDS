# -*- coding: utf-8 -*-
"""
Script de Geração dos Relatórios da 4ª Bateria de Testes do Ivalid (v4.0)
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
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Ivalid.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Ivalid.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes Ivalid V4.pdf")

# Imagens de evidências
IMG_DEF01 = os.path.join(EVIDENCIAS_DIR, "DEF01_telefone_ficticio_13_digitos_sem_validacao.png")
IMG_DEF02A = os.path.join(EVIDENCIAS_DIR, "DEF02_checkout_endereco_ficticio_incompleto.png")
IMG_DEF02B = os.path.join(EVIDENCIAS_DIR, "DEF02_pedido_realizado_sucesso_endereco_invalido.png")
IMG_DEF03 = os.path.join(EVIDENCIAS_DIR, "DEF03_acompanhar_pedido_mapa_sem_destino_endereco_incompleto.png")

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

**Sistema Avaliado:** Ivalid: Um Aplicativo para Combate ao Desperdício de Alimentos  
**Versão Avaliada:** 4.0 (Quarta Bateria de Testes / Homologação de Requisitos e Registro de Defeitos)  
**Data da Execução:** 09 de novembro de 2026  
**Autores do Sistema Avaliado:** Maria Eduarda Silva Viana, Lucas Freitas, David Oliveira Silva e Ricardo Gabriel  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos de Software (ERS-IVALID v1.6) e Guia de Testes do Ivalid (Novembro/2026)  

---

## 1. Caracterização do Sistema e Metodologia

O **Ivalid** é uma plataforma inovadora com aplicativo móvel (Flutter/Dart) e backend integrado (Supabase Auth / PostgreSQL / Render) voltada ao combate ao desperdício de alimentos. O sistema conecta estabelecimentos comerciais (supermercados, hortifrutis, padarias) a consumidores finais, comercializando produtos próximos à data de validade com descontos progressivos e viabilizando modalidades de doação social, retirada na loja e entrega em domicílio.

### Objetivos da 4ª Bateria:
1. **Auditoria Cadastral e Integridade do Perfil (RF-019 / RNF-004):** Avaliar o comportamento do formulário de atualização de dados da conta frente à inserção de números telefônicos fictícios, sem formatação e com sequências arbitrárias.
2. **Homologação do Fluxo de Checkout com Entrega em Domicílio (RF-020, RF-027, RN-018):** Testar os mecanismos de consistência, validação de formato e conferência de completude dos dados de endereço fornecidos pelo usuário no momento da compra.
3. **Avaliação da Logística e Rastreamento de Pedidos (RF-017, RF-027 / RNF-004):** Verificar a qualidade das informações apresentadas na tela de acompanhamento e geolocalização do pedido de entrega frente a logradouros inconsistentes.
4. **Verificação de Regressão e Retestes Anteriores:** Confirmar a estabilidade da política de senhas fortes ($\ge 7$ caracteres) e a robustez dos cálculos de descontos do catálogo.

---

## 2. Bloco 3: Especificação e Execução dos Testes

Abaixo apresenta-se o quadro consolidado com os 6 casos de teste executados na versão 4.0:

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RN-010<br>RNF-001 | Reteste da política de senhas fortes ($\ge 7$ caracteres alfanuméricos com maiúsculas, minúsculas e números) na tela de cadastro. | O sistema deve rejeitar senhas fracas ("123456") e aceitar apenas senhas que atendam rigorosamente à política de segurança. | O cadastro mobile barrou com êxito senhas triviais e aceitou apenas senhas fortes com feedback visual correto. | **Aprovado** | *Reteste Homologado com Sucesso* |
| **CT-02** | RF-019<br>RNF-001<br>RNF-004 | Atualização de número de telefone no perfil com sequência fictícia repetitiva de 13 dígitos (`1111111111111`). | Aplicar máscara telefônica `(XX) XXXXX-XXXX`, exigir DDD válido e rejeitar números com dígitos repetidos ou tamanho fora do padrão brasileiro (10 ou 11 dígitos). | O sistema aceitou e salvou com sucesso a sequência `1111111111111` sem máscara e sem validação de formato/DDD. | **Reprovado** | **DEF-01** |
| **CT-03** | RF-020<br>RF-027<br>RN-018 | Finalização de pedido na modalidade "Entrega" informando endereço fictício e incompleto (`Rua 10000099`), sem número, bairro ou CEP. | O checkout deve validar a integridade do endereço, exigir obrigatoriamente número, bairro e CEP válido (via ViaCEP) antes de permitir a conclusão da compra. | O sistema permitiu confirmar o pedido com sucesso ("Pedido Realizado!"), gerando um pedido inentregável com endereço incompleto. | **Reprovado** | **DEF-02** |
| **CT-04** | RF-017<br>RF-027<br>RNF-004 | Acompanhamento em tempo real de pedido de entrega no mapa com endereço fictício e incompleto. | A tela deve traçar rota e exibir os pontos de origem (loja) e destino (residência do cliente), exibindo endereço detalhado com referências. | O mapa plota apenas o ícone da loja física sem destino, rota ou geolocalização do cliente, exibindo apenas o texto cru `Rua 10000099`. | **Reprovado** | **DEF-03** |
| **CT-05** | RF-027<br>RF-028 | Alternância dinâmica entre as modalidades "Retirar na loja" e "Entrega" no checkout. | Exibir campo de endereço apenas na opção Entrega e ocultá-lo na Retirada, exibindo código de retirada na confirmação conforme RN-015. | A alternância funciona fluidamente, alternando as regras de recebimento conforme a modalidade escolhida. | **Aprovado** | — |
| **CT-06** | RF-006<br>RF-010<br>RN-001 | Consulta de produtos no catálogo com cálculo progressivo de desconto por validade `(21 - dias) * 2%`. | Exibir produtos com preço original, preço com desconto e percentual de economia condizente com a data de vencimento. | Catálogo renderiza os itens com cálculos de desconto precisos e badges promocionais claras. | **Aprovado** | — |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (DEF-01)
* **Título:** Aceite de número de telefone fictício de 13 dígitos (`1111111111111`) sem máscara e sem validação de DDD/dígitos repetidos no perfil.
* **Caso de Teste Relacionado:** CT-02
* **Requisitos Violados:** RF-019 (Dados da conta), RNF-001 (Segurança e Integridade Cadastral) e RNF-004 (Robustez e Validação de Dados).
* **Passos para Reprodução:**
  1. Acessar o aplicativo móvel do Ivalid com usuário autenticado.
  2. Tocar no ícone da aba **Perfil** na barra inferior de navegação.
  3. Clicar na opção **Dados da conta**.
  4. No campo de formulário **Telefone** (sob a seção Informações Pessoais), digitar uma sequência fictícia contínua de 13 dígitos: `1111111111111`.
  5. Tocar no botão vermelho **Salvar alterações**.
  6. Observar a resposta e persistência dos dados no perfil.
* **Resultado Esperado:** O campo de telefone deve aplicar máscara dinâmica no padrão nacional `(XX) XXXXX-XXXX`, restringir a entrada a exatamente 10 ou 11 dígitos, validar a lista oficial de DDDs brasileiros e rejeitar números com todos os dígitos repetidos (ex: `11111111111`), emitindo mensagem de erro impeditiva: *"Informe um número de telefone celular válido com DDD"*.
* **Resultado Obtido:** O aplicativo permitiu a digitação de 13 dígitos sem máscara visual, não executou validação sintática ou de sanitização e salvou os dados com sucesso no banco de dados, mantendo a string `1111111111111` ativa como contato do usuário.
* **Impacto no Sistema:** Invalidação do canal primordial de comunicação entre a loja/entregador e o cliente (essencial para avisos de entrega, ocorrências com pedidos perecíveis ou autenticação via 2FA).
* **Evidência do Defeito:**
  * `evidencias/DEF01_telefone_ficticio_13_digitos_sem_validacao.png`
* **Severidade:** **Média** (Compromete a integridade cadastral e canais de contato).
* **Prioridade:** **Média** (Necessita de máscara e validação no frontend e backend).
* **Status:** **Aberto**

---

### 🔴 Defeito 02 (DEF-02)
* **Título:** Checkout de entrega conclui pedido com endereço fictício e incompleto ("Rua 10000099") sem exigir número, bairro, cidade ou validação via CEP.
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RF-020 (Gestão de Endereço via ViaCEP), RF-027 (Escolha entre retirada e entrega — endereço obrigatório e consistente) e RN-018 (Pedido de Entrega).
* **Passos para Reprodução:**
  1. Navegar pelo catálogo de ofertas e adicionar ao carrinho o item *"Peito de Frango 1kg"* (R$ 11,34).
  2. Acessar o carrinho e avançar para a tela **Finalizar Pedido**.
  3. Na seção "Como receber?", selecionar a opção **Entrega (Receba no seu endereço)**.
  4. No campo aberto "Endereço de entrega" (com contador 12/200), inserir o texto fictício: `Rua 10000099`.
  5. Não preencher número da residência, complemento, bairro, cidade ou CEP.
  6. Pressionar o botão vermelho **Confirmar pedido** (Total a pagar: R$ 11,34).
  7. Observar a resposta do sistema.
* **Resultado Esperado:** Conforme estipulado no RF-020 e RF-027, o endereço para entrega deve ser estritamente completo e validado (logradouro, número, bairro e CEP verificado via serviço ViaCEP/geocodificação). Caso o usuário informe dados incompletos ou rua inexistente, o sistema deve impedir a finalização do pedido e exibir alerta: *"Por favor, informe seu endereço completo com número, bairro e CEP para prosseguir com a entrega."*
* **Resultado Obtido:** O sistema processou a solicitação sem qualquer barreira ou validação de completude, confirmando a compra com sucesso e abrindo o modal de sucesso com ícone verde: *"Pedido Realizado! Seu pedido foi confirmado e já está sendo preparado. Você ajudou a salvar 1 item do desperdício."*
* **Impacto no Sistema:** Falha gravíssima de logística comercial. O estabelecimento prepara um item perecível com data de validade crítica, mas o entregador parceiro não possui número predial, bairro ou localização física real para efetuar o transporte, acarretando prejuízo financeiro e descarte do alimento.
* **Evidências do Defeito:**
  * `evidencias/DEF02_checkout_endereco_ficticio_incompleto.png`: Tela do checkout preenchida com rua inexistente e sem número.
  * `evidencias/DEF02_pedido_realizado_sucesso_endereco_invalido.png`: Confirmação de pedido realizado com sucesso para endereço inentregável.
* **Severidade:** **Alta** (Impossibilita o cumprimento da entrega e gera prejuízo operacional direto).
* **Prioridade:** **Alta** (Urgente para a operação real de delivery do aplicativo).
* **Status:** **Aberto**

---

### 🔴 Defeito 03 (DEF-03)
* **Título:** Tela de acompanhamento do pedido de entrega renderiza mapa sem ponto de destino e exibe endereço truncado sem referências.
* **Caso de Teste Relacionado:** CT-04
* **Requisitos Violados:** RF-017 (Status e Acompanhamento do Pedido), RF-027 (Entrega em Domicílio) e RNF-004 (Usabilidade, Rastreabilidade e Confiabilidade).
* **Passos para Reprodução:**
  1. Concluir o pedido de entrega com o endereço truncado e fictício (`Rua 10000099`).
  2. Na tela de sucesso, tocar no botão vermelho **Acompanhar pedido**.
  3. Visualizar a tela de rastreamento com mapa e status do pedido.
  4. Analisar as marcações geográficas e os dados de entrega no rodapé.
* **Resultado Esperado:** O mapa de rastreamento deve exibir com clareza o trajeto entre a loja parceira e o local de entrega do comprador, contendo os dois marcadores (origem e destino) e apresentando os detalhes completos do endereço (Logradouro, Número, Bairro, CEP e referências de entrega).
* **Resultado Obtido:** O mapa exibe unicamente o ícone verde do estabelecimento parceiro (localizado na região do Residencial Alvaluz / Parque Veiga Jardim), sem qualquer marcador de destino, sem estimativa de rota e apresentando no rodapé apenas a string crua `Rua 10000099`.
* **Impacto no Sistema:** O comprador e o estabelecimento não possuem visibilidade do destino do pacote, criando a ilusão de acompanhamento enquanto o sistema opera às cegas por ausência de coordenadas geográficas válidas.
* **Evidência do Defeito:**
  * `evidencias/DEF03_acompanhar_pedido_mapa_sem_destino_endereco_incompleto.png`
* **Severidade:** **Média** (Subproduto da falha de validação do checkout que desorienta o usuário na etapa de rastreamento).
* **Prioridade:** **Alta** (Necessário para a consistência da experiência do usuário no acompanhamento em tempo real).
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

| Critério / Aspecto Avaliado | 3ª Bateria (v3.0) | 4ª Bateria (v4.0) | Variação / Parecer Técnico |
| :--- | :---: | :---: | :--- |
| **Política de Senhas Fortes** | Aprovado ($\ge 7$ chars) | **Aprovado ($\ge 7$ chars)** | Mantido com excelência e estabilidade |
| **Tratamento de Telefone no Perfil** | Reprovado (Erro 500 com 18 dígitos) | **Reprovado (DEF-01)** | O erro 500 cessou, mas agora aceita strings fictícias arbitrárias sem máscara |
| **Módulo de Checkout com Entrega** | Apenas Retirada testada | **Reprovado (DEF-02)** | Nova funcionalidade de entrega aceita ruas inexistentes sem número ou CEP |
| **Rastreamento e Geolocalização** | Não avaliado com entrega | **Reprovado (DEF-03)** | Mapa sem marcador de destino devido ao endereço inconsistente |
| **Cálculo Progressivo de Descontos** | Aprovado (21 - dias) * 2% | **Aprovado** | Algoritmo segue sólido e preciso no carrinho |

### 4.3 Parecer Técnico e Recomendações de Engenharia
A versão 4.0 do **Ivalid** expandiu as fronteiras operacionais da solução ao introduzir a modalidade de entrega em domicílio e a integração visual de acompanhamento por mapa. Todavia, a ausência de regras estritas de integridade de dados (*Sanitization & Business Rules Validation*) nos novos fluxos compromete severamente a viabilidade operacional de um serviço comercial de delivery.

Recomenda-se à equipe de desenvolvimento:
1. **Padronização e Máscara no Telefone (Flutter & Backend):** Implementar o componente `MaskTextInputFormatter` com formato `(##) #####-####` e validação de DDD oficial no Flutter. No backend (Supabase/Node.js), adicionar regex impeditiva para descartar sequências com dígitos repetidos.
2. **Integração Obrigatória com ViaCEP e Campos Estruturados no Checkout:** Em vez de um campo de texto livre e único de 200 caracteres para o endereço, utilizar formulário estruturado com: CEP (com busca automática via ViaCEP), Logradouro, Número (obrigatório), Complemento, Bairro e Cidade.
3. **Geocodificação e Bloqueio de Pedidos Incompletos:** Integrar serviço de geocodificação (Google Maps Geocoding API ou Nominatim/OSM) para validar a existência física do endereço antes de confirmar o pedido, garantindo coordenadas de latitude e longitude para renderizar corretamente a rota na tela de acompanhamento.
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
    run_sub = p_sub.add_run("Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)\nSistema Ivalid — Versão 4.0 (Mobile Flutter / Supabase / Render)")
    run_sub.font.size = Pt(12)
    run_sub.font.bold = True
    run_sub.font.color.rgb = RGBColor(0xDC, 0x26, 0x26) # Red 600

    # Metadados
    meta_table = doc.add_table(rows=6, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Sistema Avaliado:", "Ivalid: Um Aplicativo para Combate ao Desperdício de Alimentos"),
        ("Versão do Sistema:", "4.0 (Quarta Bateria de Testes / Versão Mobile Flutter / API Render)"),
        ("Data da Execução:", "09 de novembro de 2026"),
        ("Autores do Sistema:", "Maria Eduarda Silva Viana, Lucas Freitas, David Oliveira Silva e Ricardo Gabriel"),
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
        set_cell_background(c0, "FEF2F2")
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
        "Este laudo formaliza os resultados da 4ª Bateria de Testes do sistema Ivalid (Versão 4.0), conduzida sob as normas da disciplina de Prática em Desenvolvimento de Software (PDS) da UNIFAN. O escopo concentrou-se na homologação do novo módulo de entrega em domicílio (checkout e regras de frete/endereçamento), no teste de consistência e integridade do formulário de perfil cadastral, na experiência visual de acompanhamento em mapa logístico e na verificação de estabilidade das correções de segurança aplicadas em baterias anteriores."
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
        ("CT-01\n(RN-010, RNF-001)", "Reteste de senha forte (>= 7 caracteres alfanuméricos com maiúsculas).", "Bloquear senhas fracas e validar apenas credenciais seguras.", "Sistema barrou credenciais triviais com feedback visual correto.", "Aprovado"),
        ("CT-02\n(RF-019, RNF-004)", "Inserção de telefone fictício de 13 dígitos ('1111111111111') no perfil.", "Aplicar máscara nacional, validar DDD e rejeitar repetições arbitrárias.", "Sistema aceitou e salvou a sequência fictícia sem máscara nem validação.", "Reprovado"),
        ("CT-03\n(RF-020, RF-027)", "Finalizar pedido com entrega informando rua inexistente ('Rua 10000099') sem número ou bairro.", "Exigir endereço completo com número, bairro e validação de CEP via ViaCEP.", "Confirmou o pedido de R$ 11,34 com sucesso gerando pedido inentregável.", "Reprovado"),
        ("CT-04\n(RF-017, RF-027)", "Acompanhar pedido de entrega no mapa com endereço truncado.", "Renderizar trajeto entre a loja e o destino do cliente com dados completos.", "Mapa exibe apenas a loja e texto cru 'Rua 10000099', sem destino.", "Reprovado"),
        ("CT-05\n(RF-027, RF-028)", "Alternância entre modalidades Retirar na loja vs Entrega no checkout.", "Exibir endereço somente na entrega e ocultá-lo na retirada física.", "Alternância dinâmica e regras de campo operando perfeitamente.", "Aprovado"),
        ("CT-06\n(RF-006, RN-001)", "Consulta de itens no catálogo com fórmula (21 - dias) * 2%.", "Exibir preços originais e descontos calculados matematicamente.", "Catálogo e carrinho calcularam descontos com exatidão matemática.", "Aprovado"),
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
        ("Título:", "Aceite de número de telefone fictício de 13 dígitos ('1111111111111') sem máscara e sem validação de DDD no perfil."),
        ("Passos para Reprodução:", "1. Acessar Perfil > Dados da conta no aplicativo Ivalid.\n2. No campo 'Telefone', digitar a sequência fictícia contínua '1111111111111'.\n3. Tocar em 'Salvar alterações'.\n4. Observar persistência dos dados."),
        ("Resultado Esperado:", "O aplicativo deve aplicar máscara nacional (XX) XXXXX-XXXX, conferir DDD válido e recusar sequências com dígitos repetidos."),
        ("Resultado Obtido:", "O sistema aceitou e salvou a sequência '1111111111111' sem máscara e sem qualquer filtro sintático."),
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
        doc.add_paragraph()
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        doc.add_picture(IMG_DEF01, width=Inches(3.0))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figura 1: Evidência do Defeito DEF-01 — Tela 'Dados da conta' aceitando telefone fictício '1111111111111' sem máscara.")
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
        ("Título:", "Checkout de entrega conclui pedido com endereço fictício e incompleto ('Rua 10000099') sem exigir número, bairro ou validação via CEP."),
        ("Passos para Reprodução:", "1. Adicionar produto ao carrinho e ir para 'Finalizar Pedido'.\n2. Marcar a modalidade 'Entrega'.\n3. No campo 'Endereço de entrega', digitar 'Rua 10000099' sem número ou bairro.\n4. Clicar em 'Confirmar pedido'."),
        ("Resultado Esperado:", "O checkout deve exigir obrigatoriamente número predial, bairro e validação de CEP via ViaCEP (RF-020 e RF-027), bloqueando a compra."),
        ("Resultado Obtido:", "O sistema concluiu o pedido de R$ 11,34 com sucesso ('Pedido Realizado!'), gerando um pedido com entrega fisicamente inviável."),
        ("Severidade:", "Alta"),
        ("Prioridade:", "Alta"),
        ("Status:", "Aberto")
    ]
    for label, val in def2_details:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.2)
        p.add_run(label + " ").bold = True
        p.add_run(val)

    if os.path.exists(IMG_DEF02A):
        doc.add_paragraph()
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        doc.add_picture(IMG_DEF02A, width=Inches(3.0))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figura 2A: Evidência do Defeito DEF-02 — Checkout com modalidade Entrega e endereço fictício 'Rua 10000099' sem número.")
        r_cap.font.size = Pt(9)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    if os.path.exists(IMG_DEF02B):
        doc.add_paragraph()
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        doc.add_picture(IMG_DEF02B, width=Inches(3.0))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figura 2B: Evidência do Defeito DEF-02 — Pedido confirmado com sucesso mesmo com endereço inexistente e truncado.")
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
        ("Título:", "Tela de acompanhamento do pedido de entrega renderiza mapa sem ponto de destino e exibe endereço truncado sem referências."),
        ("Passos para Reprodução:", "1. Concluir pedido com endereço incompleto ('Rua 10000099').\n2. Clicar em 'Acompanhar pedido'.\n3. Analisar o mapa de geolocalização e as informações de entrega no rodapé."),
        ("Resultado Esperado:", "O mapa deve traçar rota e exibir marcadores de origem (loja) e destino (cliente), apresentando dados de entrega detalhados."),
        ("Resultado Obtido:", "O mapa plota apenas o ícone da loja parceira, sem destino ou rota, e o rodapé exibe apenas o texto cru 'Rua 10000099'."),
        ("Severidade:", "Média"),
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
        doc.add_picture(IMG_DEF03, width=Inches(3.0))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figura 3: Evidência do Defeito DEF-03 — Tela de rastreamento com mapa sem destino e rodapé com endereço incompleto.")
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
        "1. Máscara e Validação de Telefone: Utilizar MaskTextInputFormatter '(##) #####-####' no Flutter e bloqueio de sequências repetidas no Supabase.\n"
        "2. Formulário Estruturado de Endereço: Substituir o campo de texto livre de 200 caracteres no checkout por campos individuais para CEP, Logradouro, Número (obrigatório), Bairro e Cidade, com busca via ViaCEP.\n"
        "3. Geocodificação e Rota no Rastreamento: Integrar geocodificação para obter latitude/longitude do destino e renderizar rota legítima no mapa de acompanhamento."
    )

    doc.save(DOCX_PATH)
    print(f"[OK] DOCX gerado em: {DOCX_PATH}")

def generate_pdf():
    b64_def01 = get_base64_image(IMG_DEF01)
    b64_def02a = get_base64_image(IMG_DEF02A)
    b64_def02b = get_base64_image(IMG_DEF02B)
    b64_def03 = get_base64_image(IMG_DEF03)

    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Relatório de Testes de Software — 4ª Bateria — Ivalid</title>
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
                content: "Ivalid v4.0 — 4ª Bateria de Testes (UNIFAN / PDS)";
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
            border-bottom: 2.5px solid #EF4444;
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
            color: #DC2626;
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
            background-color: #FEF2F2;
            font-weight: bold;
            color: #991B1B;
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
            max-width: 48%;
            max-height: 270px;
            border-radius: 6px;
            border: 1px solid #D1D5DB;
        }}

        .evidence-flex {{
            display: flex;
            justify-content: center;
            gap: 12px;
        }}

        .evidence-flex img {{
            max-width: 45%;
            max-height: 250px;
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
            border-left: 4px solid #0F172A;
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
            <td class="meta-val"><strong>Ivalid: Um Aplicativo para Combate ao Desperdício de Alimentos</strong></td>
            <td class="meta-label">Versão Avaliada:</td>
            <td class="meta-val">4.0 (Quarta Bateria — Mobile Flutter / API Render / Supabase)</td>
        </tr>
        <tr>
            <td class="meta-label">Data da Execução:</td>
            <td class="meta-val">09 de novembro de 2026</td>
            <td class="meta-label">Autores do Sistema:</td>
            <td class="meta-val">Maria Eduarda Silva Viana, Lucas Freitas, David Oliveira Silva e Ricardo Gabriel</td>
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
        O <strong>Ivalid</strong> é uma plataforma acadêmica e comercial voltada à sustentabilidade e redução do desperdício de alimentos perecíveis. A aplicação móvel conecta supermercados e pequenos comerciantes a clientes finais, viabilizando a comercialização de produtos próximos à validade com desconto progressivo calculado automaticamente por fórmula temporal, além de opções de doação, retirada física e entrega em domicílio.
    </p>
    <p>
        Na <strong>4ª Bateria de Testes</strong>, os ensaios técnicos focaram na validação do fluxo completo de <strong>Checkout com Entrega em Domicílio</strong> (RF-020, RF-027), na sanitização de dados de contato do <strong>Perfil Cadastral</strong> (RF-019), na robustez da tela de <strong>Rastreamento em Tempo Real</strong> (RF-017) e na estabilidade das políticas de senha forte auditadas em rodadas anteriores.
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
                <td><strong>CT-01</strong><br><span style="color:#64748B;">RN-010<br>RNF-001</span></td>
                <td><strong>Reteste de Senhas Fortes:</strong> Inserir senhas fracas e validar obrigatoriedade de &ge; 7 caracteres alfanuméricos com maiúsculas no cadastro mobile.</td>
                <td>O sistema deve rejeitar credenciais triviais ("123456") e aceitar apenas senhas fortes com feedback visual instantâneo.</td>
                <td>Cadastro móvel barrou com precisão credenciais fracas e aceitou a senha forte informada.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-02</strong><br><span style="color:#64748B;">RF-019<br>RNF-004</span></td>
                <td><strong>Sanitização de Telefone no Perfil:</strong> Digitar sequência fictícia repetitiva de 13 dígitos (<code>1111111111111</code>) e salvar alterações.</td>
                <td>Aplicar máscara <code>(XX) XXXXX-XXXX</code>, conferir DDD nacional e recusar sequências arbitrárias ou repetidas.</td>
                <td>O sistema aceitou e gravou a sequência <code>1111111111111</code> sem máscara e sem qualquer validação.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-03</strong><br><span style="color:#64748B;">RF-020<br>RF-027<br>RN-018</span></td>
                <td><strong>Checkout com Entrega e Endereço Fictício:</strong> Concluir pedido na modalidade entrega informando apenas <code>Rua 10000099</code>, sem número ou bairro.</td>
                <td>Exigir endereço completo com número predial, bairro e validação de CEP via ViaCEP antes de confirmar compra.</td>
                <td>O sistema processou o pedido com sucesso ("Pedido Realizado!"), gerando pedido com entrega inexecutável.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-04</strong><br><span style="color:#64748B;">RF-017<br>RF-027</span></td>
                <td><strong>Acompanhamento de Entrega no Mapa:</strong> Abrir tela de acompanhamento de pedido de entrega com endereço truncado.</td>
                <td>Exibir mapa com trajeto, marcadores de origem (loja) e destino (cliente) e dados detalhados de entrega.</td>
                <td>O mapa renderiza apenas o ícone da loja sem ponto de destino, e o rodapé exibe apenas o texto <code>Rua 10000099</code>.</td>
                <td style="text-align: center;"><span class="badge-failed">Reprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-05</strong><br><span style="color:#64748B;">RF-027<br>RF-028</span></td>
                <td><strong>Alternância Retirada vs Entrega:</strong> Alternar opções de recebimento na tela de checkout.</td>
                <td>Exibir formulário de endereço apenas na entrega; na retirada, gerar código de 5 dígitos (RN-015).</td>
                <td>Campos alternam perfeitamente conforme a modalidade de entrega selecionada.</td>
                <td style="text-align: center;"><span class="badge-approved">Aprovado</span></td>
            </tr>
            <tr>
                <td><strong>CT-06</strong><br><span style="color:#64748B;">RF-006<br>RN-001</span></td>
                <td><strong>Cálculo Progressivo de Descontos:</strong> Verificar cálculo automático pela fórmula <code>(21 - dias) * 2%</code>.</td>
                <td>Exibir valor original riscado e valor final deduzido no catálogo e no carrinho.</td>
                <td>Descontos calculados com precisão matemática em conformidade com as regras de negócio.</td>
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
                <td><strong>Aceite de número de telefone fictício de 13 dígitos (<code>1111111111111</code>) sem máscara e sem validação de DDD/repetição no perfil.</strong></td>
            </tr>
            <tr>
                <td class="defect-label">Caso de Teste Relacionado:</td>
                <td>CT-02 (Requisitos Violados: RF-019, RNF-001, RNF-004)</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. Acessar o aplicativo móvel do Ivalid autenticado.<br>
                    2. Abrir a aba <strong>Perfil</strong> e tocar em <strong>Dados da conta</strong>.<br>
                    3. No campo <strong>Telefone</strong>, digitar a sequência de 13 dígitos: <code>1111111111111</code>.<br>
                    4. Tocar no botão vermelho <strong>Salvar alterações</strong>.<br>
                    5. Observar a confirmação de atualização do perfil.
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>O formulário deve aplicar máscara <code>(XX) XXXXX-XXXX</code>, validar DDD e impedir sequências arbitrárias ou repetitivas.</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>O sistema aceitou e gravou a sequência <code>1111111111111</code> sem máscara nem validação, invalidando o canal de contato do usuário.</td>
            </tr>
            <tr>
                <td class="defect-label">Classificação Técnica:</td>
                <td><strong>Severidade:</strong> Média &nbsp;|&nbsp; <strong>Prioridade:</strong> Média &nbsp;|&nbsp; <strong>Status:</strong> Aberto</td>
            </tr>
        </table>
        <div class="evidence-box">
            <img class="evidence-img" src="{b64_def01}" alt="DEF-01 Evidência">
            <div class="evidence-caption">Figura 1: Evidência do Defeito DEF-01 — Tela "Dados da conta" persistindo telefone fictício "1111111111111" sem formatação.</div>
        </div>
    </div>

    <!-- DEF-02 -->
    <div class="defect-card">
        <div class="defect-header">🔴 Registro de Defeito: DEF-02</div>
        <table class="defect-grid">
            <tr>
                <td class="defect-label">Título:</td>
                <td><strong>Checkout de entrega conclui pedido com endereço fictício e incompleto ("Rua 10000099") sem exigir número, bairro, cidade ou CEP.</strong></td>
            </tr>
            <tr>
                <td class="defect-label">Caso de Teste Relacionado:</td>
                <td>CT-03 (Requisitos Violados: RF-020, RF-027, RN-018)</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. Adicionar um produto ao carrinho ("Peito de Frango 1kg" - R$ 11,34) e avançar para <strong>Finalizar Pedido</strong>.<br>
                    2. Marcar a opção <strong>Entrega (Receba no seu endereço)</strong>.<br>
                    3. No campo "Endereço de entrega", digitar o texto fictício: <code>Rua 10000099</code>.<br>
                    4. Omitir número da residência, complemento, bairro, cidade ou CEP.<br>
                    5. Tocar no botão vermelho <strong>Confirmar pedido</strong> (Total: R$ 11,34).<br>
                    6. Observar o processamento da compra.
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>Conforme RF-020 e RF-027, o checkout deve exigir endereço completo com número predial, bairro e validação de CEP via ViaCEP, bloqueando a compra se incompleto.</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>O pedido foi concluído com sucesso ("Pedido Realizado!"), gerando um pedido inentregável com descarte eminente de produto perecível.</td>
            </tr>
            <tr>
                <td class="defect-label">Classificação Técnica:</td>
                <td><strong>Severidade:</strong> Alta &nbsp;|&nbsp; <strong>Prioridade:</strong> Alta &nbsp;|&nbsp; <strong>Status:</strong> Aberto</td>
            </tr>
        </table>
        <div class="evidence-box">
            <div class="evidence-flex">
                <img src="{b64_def02a}" alt="DEF-02 Checkout">
                <img src="{b64_def02b}" alt="DEF-02 Sucesso">
            </div>
            <div class="evidence-caption">Figura 2: Evidências do Defeito DEF-02 — À esquerda: checkout aceitando endereço fictício sem número; À direita: pedido de entrega concluído com êxito.</div>
        </div>
    </div>

    <div style="page-break-before: always;"></div>

    <!-- DEF-03 -->
    <div class="defect-card">
        <div class="defect-header">🔴 Registro de Defeito: DEF-03</div>
        <table class="defect-grid">
            <tr>
                <td class="defect-label">Título:</td>
                <td><strong>Tela de acompanhamento do pedido de entrega renderiza mapa sem ponto de destino e exibe endereço truncado sem referências.</strong></td>
            </tr>
            <tr>
                <td class="defect-label">Caso de Teste Relacionado:</td>
                <td>CT-04 (Requisitos Violados: RF-017, RF-027, RNF-004)</td>
            </tr>
            <tr>
                <td class="defect-label">Passos para Reprodução:</td>
                <td>
                    1. Após finalizar o pedido de entrega com endereço truncado (<code>Rua 10000099</code>), clicar em <strong>Acompanhar pedido</strong>.<br>
                    2. Analisar o mapa de geolocalização e os dados exibidos no rodapé do rastreamento.
                </td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Esperado:</td>
                <td>O mapa deve renderizar rota entre a loja (origem) e a residência do comprador (destino), exibindo endereço detalhado com número e bairro.</td>
            </tr>
            <tr>
                <td class="defect-label">Resultado Obtido:</td>
                <td>O mapa exibe unicamente a loja de origem sem ponto de destino ou rota, e o rodapé apresenta apenas a string crua <code>Rua 10000099</code>.</td>
            </tr>
            <tr>
                <td class="defect-label">Classificação Técnica:</td>
                <td><strong>Severidade:</strong> Média &nbsp;|&nbsp; <strong>Prioridade:</strong> Alta &nbsp;|&nbsp; <strong>Status:</strong> Aberto</td>
            </tr>
        </table>
        <div class="evidence-box">
            <img class="evidence-img" src="{b64_def03}" alt="DEF-03 Mapa">
            <div class="evidence-caption">Figura 3: Evidência do Defeito DEF-03 — Rastreamento com mapa exibindo apenas o ponto de origem e endereço incompleto.</div>
        </div>
    </div>

    <h2>4. Indicadores de Qualidade e Parecer Técnico</h2>
    <div class="summary-box">
        <strong>Estatísticas da 4ª Bateria de Testes:</strong><br>
        • Total de Cenários Avaliados: <strong>6</strong><br>
        • Cenários Aprovados: <strong>3 (50,0%)</strong> &nbsp;|&nbsp; Cenários Reprovados: <strong>3 (50,0%)</strong><br>
        • Defeitos Identificados: <strong>3</strong> (DEF-01: Sanitização de Telefone; DEF-02: Checkout de Entrega Incompleto; DEF-03: Mapa sem Destino).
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
                <td><strong>Política de Senha Forte</strong></td>
                <td>Aprovado (&ge; 7 chars)</td>
                <td><strong>Aprovado (&ge; 7 chars)</strong></td>
                <td>Estabilidade confirmada no fluxo de cadastro.</td>
            </tr>
            <tr>
                <td><strong>Atualização de Telefone</strong></td>
                <td>Reprovado (Erro 500)</td>
                <td><strong>Reprovado (DEF-01)</strong></td>
                <td>Erro 500 foi contornado, mas gerou aceite de strings arbitrárias sem máscara.</td>
            </tr>
            <tr>
                <td><strong>Checkout com Entrega</strong></td>
                <td>Não auditado</td>
                <td><strong>Reprovado (DEF-02)</strong></td>
                <td>Módulo implementado sem validação estruturada de CEP/ViaCEP e número predial.</td>
            </tr>
            <tr>
                <td><strong>Rastreamento em Tempo Real</strong></td>
                <td>Não auditado com rota</td>
                <td><strong>Reprovado (DEF-03)</strong></td>
                <td>Ausência de coordenadas do cliente impede plotagem do destino no mapa.</td>
            </tr>
        </tbody>
    </table>

    <h3 style="font-size: 10pt; color: #0F172A; margin-top: 14px;">Recomendações Técnicas de Engenharia:</h3>
    <ol style="font-size: 8.5pt; color: #334155; padding-left: 18px; line-height: 1.5;">
        <li><strong>Frontend Mobile (Flutter):</strong> Adicionar o pacote <code>mask_text_input_formatter</code> no campo de telefone (formato <code>(##) #####-####</code>) e validar DDD. Substituir o campo livre de endereço no checkout por formulário com campos individuais de CEP, Logradouro, Número (obrigatório), Complemento e Bairro.</li>
        <li><strong>Backend (Supabase / API Node):</strong> Implementar validação com Zod ou Joi para rejeitar payloads de pedidos de entrega desprovidos de número e CEP válido, impedindo a geração de transações inentregáveis.</li>
        <li><strong>Logística e Geocodificação:</strong> Integrar a API de Geocoding (Google Maps ou Nominatim) no momento da confirmação do endereço para capturar a latitude/longitude do destino, viabilizando o traçado de rotas legítimas na tela de acompanhamento.</li>
    </ol>

</body>
</html>
"""

    weasyprint.HTML(string=html_content).write_pdf(PDF_PATH)
    print(f"[OK] PDF gerado em: {PDF_PATH}")

if __name__ == "__main__":
    print("Iniciando geração dos relatórios da 4ª Bateria do Ivalid...")
    generate_markdown()
    generate_docx()
    generate_pdf()
    print("Todos os relatórios foram gerados com sucesso!")

