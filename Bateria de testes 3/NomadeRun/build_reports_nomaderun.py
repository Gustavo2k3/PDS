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
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_NomadeRun.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_NomadeRun.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes NomadeRun V3.pdf")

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

**Projeto Avaliado:** NOMADE RUN – Gestão e Gamificação de Corridas Urbanas  
**Versão Avaliada:** 3.0 (Terceira Bateria / Homologação Web & Mobile e Registro de Defeitos)  
**Ambiente:** Web Local ([http://localhost:8081](http://localhost:8081)) e App Android (Expo Go / Emulador)  
**Data de Execução:** 06 de novembro de 2026  
**Autores do Sistema Avaliado:** Gabryel Gomes Bahmad Camapum e Mateus Augusto De Faria Brito  
**Equipe de Avaliação / Retestes (Semana 2):** Ricardo Gabriel e Lucas Freitas Fé Silva  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Orientadora Acadêmica:** Professora Dianne Dias Silva  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** ERS NOMADE RUN v1.0, Relatório de Testes NomadeRun (Semana 2) e Instrução Normativa PDS Bloco 3 e Bloco 4  

---

## 1. APRESENTAÇÃO E OBJETIVOS

Este documento formaliza a execução e os resultados obtidos na **3ª Bateria de Testes de Software do sistema NOMADE RUN (Versão 3.0)**, em estrita observância às diretrizes do **Bloco 3 (Especificação e Execução)** e **Bloco 4 (Registro de Defeitos)** da disciplina de Prática em Desenvolvimento de Software (PDS / UNIFAN).

O **NOMADE RUN** é uma plataforma que integra o monitoramento esportivo de atividades físicas a uma mecânica gamificada de disputa territorial por facções (*Volt Runners*), progressão por níveis, sequências semanais de corrida e recursos de segurança comunitária (SOS e Escolta).

O escopo desta 3ª bateria contemplou:
1. **Auditoria de Retestes de Regressão:** Verificação das correções aplicadas aos defeitos DF01 (persistência de sessão/histórico), DF02 (restrição de nome de usuário entre 3 e 20 caracteres) e DF03 (bloqueio de corrida com GPS negado).
2. **Integridade de Dados e Mecânicas de Gamificação:** Avaliação da consistência do cadastro de *"Cidade natal"* e seu impacto direto no Placar entre Cidades da temporada (`RN-013`).
3. **Módulo de Segurança e Emergência Pessoal:** Testes de validação cadastral e formatação de números telefônicos no módulo de Contatos de Segurança (SOS) (`RF-024`).
4. **Usabilidade e Gestão de Atividades:** Análise das ferramentas de filtragem do histórico de corridas, avaliando a capacidade de segregação entre corridas reais e simuladas (`RF-006`).

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DOS CASOS DE TESTE

A matriz a seguir consolida os **12 casos de teste** planejados e executados nesta 3ª Bateria:

| ID | Cenário de Teste | Requisito | Procedimento de Teste | Resultado Esperado | Resultado Obtido | Status |
| :---: | :--- | :---: | :--- | :--- | :--- | :---: |
| **CT-01** | Persistência de Sessão e Histórico (Reteste DF01) | RF-002 / RF-006 | Concluir corrida, recarregar página web e reabrir app mobile sem limpar dados. | Manter sessão ativa, perfil e histórico salvos entre acessos. | Sessão, corridas salvas e perfil preservados integralmente. | **APROVADO** |
| **CT-02** | Validação de Tamanho do Nome de Usuário (Reteste DF02) | RF-002 | Tentar salvar perfil com nome de apenas 1 caractere ("A"). | Rejeitar nomes fora do intervalo de 3 a 20 caracteres com mensagem de erro. | Formulário bloqueia e exibe alerta: *"O nome de usuário precisa ter de 3 a 20 caracteres"*. | **APROVADO** |
| **CT-03** | Bloqueio de Corrida sem Permissão de GPS (Reteste DF03) | RF-004 | Iniciar corrida GPS real com permissão de localização negada no sistema. | Bloquear início da corrida, orientar concessão de permissão e não gerar registro nulo. | Sistema bloqueia início e exibe instrução para ativar GPS. | **APROVADO** |
| **CT-04** | Validação de Entrada da "Cidade Natal" | RF-002 / RN-013 | No perfil, preencher o campo *"Cidade natal"* com termo fictício ("CIDADE TESTE") e salvar. | Exigir seleção de município oficial homologado (IBGE/UF) para alimentar o placar de cidades. | Campo de texto livre aceita qualquer string arbitrária e queima a única troca permitida da temporada. | **REPROVADO** |
| **CT-05** | Validação de Telefone nos Contatos de Segurança (SOS) | RF-024 / RNF-004 | Adicionar contato de emergência inserindo string de 18 dígitos ("111111111111111111"). | Rejeitar números fora do padrão nacional/internacional (E.164, máx 15 dígitos) e exigir DDD. | Sistema aceita e cadastra número fictício de 18 dígitos sem máscara ou crítica de integridade. | **REPROVADO** |
| **CT-06** | Filtragem de Corridas por Modalidade no Histórico | RF-006 / RNF-004 | Consultar a aba "Atividades" buscando segregar corridas simuladas de corridas GPS reais. | Disponibilizar filtro por modalidade/origem (Todas, Reais/GPS, Simuladas). | Histórico mistura simulações e corridas reais com filtros restritos a períodos de tempo. | **REPROVADO** |
| **CT-07** | Cálculo Dinâmico de Ritmo e Distância em Simulação | RF-004 / RN-007 | Executar corrida no modo simulado e acompanhar métricas no painel. | Incrementar distância, tempo decorrido e pace proporcional ao ritmo programado. | Métricas calculadas dinamicamente e exibidas com fluidez. | **APROVADO** |
| **CT-08** | Renderização de Mapa Territorial por Facção | RF-007 | Abrir aba "Mapa" e inspecionar territórios hexagonais sob domínio da facção *Volt Runners*. | Exibir hexágonos com camadas de status de domínio e zonas ativas. | Mapa renderiza limites territoriais e zonas urbanas corretamente. | **APROVADO** |
| **CT-09** | Descarte de Atividades Espúrias com Distância Zero | RF-006 / RN-007 | Finalizar corrida imediatamente após o início com 0,00 km e 0:00 de tempo. | Descartar corrida ou assinalar 0 RP sem pontuação no ranking e nas zonas territoriais. | Atividade de 0 km registrada com +0 RP sem impacto em territórios. | **APROVADO** |
| **CT-10** | Contabilização de Sequências Semanais (Streak) | RF-016 / RN-014 | Consultar indicador de sequência de semanas ativas e proteção de congelamento. | Exibir semanas seguidas e disponibilidade de congelamento mensal. | Indicador funcional (*"0 semanas seguidas - Semana garantida"*). | **APROVADO** |
| **CT-11** | Análise de Contraste em Botões Primários (DF10) | RNF-011 / WCAG 2.1 | Inspecionar contraste visual de botões de ação laranja com texto branco (ex.: "Salvar alterações"). | Cumprir razão mínima de contraste de 4,5:1 para conformidade com acessibilidade. | Contraste medido em 2,86:1 (texto branco sobre botão laranja), abaixo do padrão normativo. | **APROVADO c/ Ressalva** |
| **CT-12** | Autenticação e Proteção de Rotas com Conta Demo | RF-001 | Acessar plataforma com credenciais `corredor.demo@nomaderun.app` e navegar pelas abas. | Carregar contexto exclusivo do usuário e restringir telas sem sessão autenticada. | Autenticação estável e rotas protegidas devidamente sincronizadas. | **APROVADO** |

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Abaixo, formalizam-se os **3 defeitos detectados e comprovados visualmente** na versão 3.0:

```
================================================================================
REGISTRO DE DEFEITO: DEF-01
================================================================================
Título: Entrada de texto livre sem validação geográfica no campo "Cidade natal" corrompendo o Placar entre Cidades (RN-013)
Caso de Teste Relacionado: CT-04
Requisitos Violados: RF-002 (Gestão de Usuários), RN-013 (Placar entre Cidades) e RNF-005 (Integridade e Confiabilidade)
Severidade Técnica: Média
Prioridade de Correção: Alta
Status: Aberto
Módulo: Perfil / Preferências de Usuário e Gamificação de Cidades

Passos para Reprodução:
1. Acessar o sistema web (http://localhost:8081) com a conta de demonstração.
2. Navegar até a aba "Perfil" e acionar a edição de dados.
3. No campo "Cidade natal", digitar uma string arbitrária/fictícia (ex.: "CIDADE TESTE", "Wakanda", "XPTO").
4. Clicar no botão "Salvar alterações".
5. Observar o salvamento e a mensagem de apoio que informa: "Conta pontos para a sua cidade no placar entre cidades. Pode ser trocada uma vez por temporada."

Resultado Esperado:
O campo deve dispor de validação ou seletor de municípios oficiais (ex.: base do IBGE com UF obrigatória), impedindo o cadastro de nomes fictícios e padronizando a grafia para que a pontuação da cidade seja agrupada corretamente conforme estipula a RN-013 (exigência de 20 corredores ativos).

Resultado Obtido:
O formulário aceita qualquer cadeia de texto livre sem crítica cadastral. Como consequência:
1. Corredores da mesma localidade que digitem variações ("Goiania", "Goiânia", "Goiânia - GO") são alocados em cidades distintas no banco, fragmentando a pontuação e impedindo a formação do quórum de 20 corredores para competir.
2. Como a troca de cidade natal só é permitida uma vez por temporada, o usuário que cadastra uma cidade fictícia por engano perde o direito de pontuar para sua cidade real durante todo o mês.

Evidência do Defeito:
- Campo "Cidade natal" aceitando "CIDADE TESTE": evidencias/DEF01_cidade_natal_ficticia_sem_validacao.png

Ação Corretiva Exigida:
- Substituir o input de texto puro por um componente autocomplete integrado à lista oficial de municípios do IBGE (ou base homologada de cidades suportadas).
- Bloquear a submissão de cidades não reconhecidas e exigir confirmação explícita antes de travar a troca pela temporada.
================================================================================
```

```
================================================================================
REGISTRO DE DEFEITO: DEF-02
================================================================================
Título: Cadastro de contato de emergência (SOS) aceitando número fictício de 18 dígitos sem DDD e sem máscara telefônica
Caso de Teste Relacionado: CT-05
Requisitos Violados: RF-024 (Módulo de Segurança e SOS), RNF-004 (Validação de Entrada) e RNF-005 (Confiabilidade e Integridade)
Severidade Técnica: Alta
Prioridade de Correção: Alta
Status: Aberto
Módulo: Perfil / Contatos de Segurança (SOS e Escolta)

Passos para Reprodução:
1. No menu de Perfil, acessar a opção "Contatos de segurança".
2. Acionar a opção "Adicionar contato".
3. Inserir um nome de contato e, no campo de telefone, digitar uma cadeia contínua de 18 caracteres numéricos repetitivos: "111111111111111111".
4. Confirmar o salvamento do contato.
5. Inspecionar a listagem "Seus contatos".

Resultado Esperado:
O formulário deve aplicar máscara de telefone obrigatória ((99) 99999-9999 no Brasil ou formato internacional E.164 com código de país), impor limite máximo de caracteres (máx. 15 dígitos) e rejeitar sequências inválidas ou números sem DDD antes de cadastrar a pessoa como contato de emergência.

Resultado Obtido:
O sistema aceitou e persistiu sem qualquer validação o número fictício de 18 dígitos ("111111111111111111"). Como o recurso de SOS tem a finalidade crítica de despachar a geolocalização do usuário em caso de agressão física, perseguição ou imobilidade de 10 minutos, o envio para esse destinatário resultará em falha irreversível no gateway de mensagens (SMS/Push), deixando o corredor totalmente desprotegido.

Evidência do Defeito:
- Contato de segurança cadastrado com número de 18 dígitos: evidencias/DEF02_contato_sos_telefone_ficticio_18_digitos.png

Ação Corretiva Exigida:
- Implementar máscara de telefone dinâmica no input React/React Native com limite máximo de 11 dígitos para o Brasil ou formato internacional E.164.
- Validar no frontend e na Edge Function de backend com expressão regular estrita de números telefônicos válidos, impedindo valores com dígitos repetidos ("11111111111").
================================================================================
```

```
================================================================================
REGISTRO DE DEFEITO: DEF-03
================================================================================
Título: Ausência de filtro por modalidade no histórico de atividades, inviabilizando a segregação entre corridas reais de GPS e corridas simuladas
Caso de Teste Relacionado: CT-06
Requisitos Violados: RF-006 (Resumo e Histórico de Atividades) e RNF-004 (Usabilidade e Interface)
Severidade Técnica: Média
Prioridade de Correção: Média
Status: Aberto
Módulo: Atividades / Histórico de Corridas

Passos para Reprodução:
1. Realizar ao menos uma corrida simulada e uma corrida com rastreamento GPS real.
2. Acessar a tela principal de "Atividades" (Histórico).
3. Analisar a lista de atividades exibida e as opções de filtragem disponíveis na barra superior.

Resultado Esperado:
O histórico deve permitir ao usuário filtrar suas atividades tanto por intervalo de tempo quanto por modalidade ou origem da corrida (ex.: abas ou botões seletores: "Todas", "Corridas Reais (GPS)" e "Simulações"), visto que simulações são voltadas para testes e não pontuam em conquistas territoriais ou rankings competitivos oficiais.

Resultado Obtido:
A interface dispõe unicamente de filtros por período temporal ("7 dias", "30 dias", "Este ano", "Tudo"). Corridas simuladas são exibidas misturadas diretamente com treinos de rua, sem qualquer mecanismo que permita ao atleta isolar seu desempenho esportivo real, gerando poluição visual e confusão no acompanhamento de métricas pessoais.

Evidência do Defeito:
- Tela de Atividades misturando corridas com filtros restritos a períodos: evidencias/DEF03_historico_sem_filtro_corridas_simuladas.png

Ação Corretiva Exigida:
- Acrescentar um controle de filtro por tipo de atividade ("Todas", "GPS Real", "Simulada") junto à barra de filtros de período.
- Permitir ao usuário ocultar atividades simuladas do resumo de volume total acumulado.
================================================================================
```

---

## 4. MÉTRICAS DE QUALIDADE E CONFORMIDADE (ISO/IEC 25010)

| Característica | Avaliação | Parecer Técnico Consolidado |
| :--- | :---: | :--- |
| **Adequação Funcional** | **Regular / Boa** | Os retestes da equipe foram bem-sucedidos (persistência de sessão, nomes de usuário e bloqueio sem GPS). Contudo, a ausência de validação na Cidade Natal (DEF-01) e nos Contatos de SOS (DEF-02) compromete a integridade do sistema. |
| **Confiabilidade e Segurança** | **Crítica no Módulo SOS** | O aceite de números inválidos no SOS (DEF-02) representa risco grave à finalidade primordial de salvaguarda do corredor em situações de risco. |
| **Usabilidade e Interface** | **Regular** | A tela de histórico carece de filtros por modalidade (DEF-03), gerando poluição entre simulações e treinos reais. O contraste de botões (DF10) requer ajuste de acessibilidade. |
| **Eficiência de Desempenho** | **Excelente** | Resposta ágil no carregamento do mapa, renderização rápida de zonas territoriais e cálculo fluido de métricas durante as corridas. |

### Monitoramento dos Defeitos Mapeados pela Equipe (DF04 a DF10)
- **DF04 (Milhas não convertidas):** Permanece aberto na versão avaliada.
- **DF05 (Telefone SOS sem validação):** Corroborado e ampliado pelo DEF-02 (aceitou 18 dígitos contínuos).
- **DF06 (Perda de selo de simulação):** Permanece aberto na versão avaliada.
- **DF07 (Limite de 200 corridas):** Permanece aberto na versão avaliada.
- **DF08 (Truncamento de percurso GPS após 2.000 pontos):** Permanece aberto na versão avaliada.
- **DF09 (Tempo de pausa somado ao ritmo oficial):** Permanece aberto na versão avaliada.
- **DF10 (Contraste 2,86:1 em botão primário):** Permanece aberto como ressalva de acessibilidade (RNF-011).

---

## 5. CONCLUSÃO E PARECER TÉCNICO

A **3ª Bateria de Testes de Software do sistema NOMADE RUN (Versão 3.0)** comprovou que o núcleo do aplicativo evoluiu de forma expressiva, eliminando as inconsistências críticas de perda de dados entre sessões e bloqueando execuções sem geolocalização ativa.

Para a homologação definitiva da solução, é mandatório sanar os 3 defeitos registrados:
1. **DEF-01:** Implementação de seletor e validação oficial de municípios para preservar o Placar entre Cidades (`RN-013`).
2. **DEF-02:** Aplicação de máscara telefônica estrita e validação de formato nos contatos de emergência do módulo SOS (`RF-024`).
3. **DEF-03:** Adição de filtro por modalidade de corrida (GPS Real vs. Simulada) no histórico de atividades (`RF-006`).

Com essas correções implementadas, a plataforma assegurará a integridade de sua dinâmica gamificada e fornecerá a confiabilidade indispensável para a proteção de seus corredores urbanos.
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

    COLOR_PRIMARY = RGBColor(194, 65, 12)    # Orange 700 #C2410C
    COLOR_SECONDARY = RGBColor(234, 88, 12)  # Orange 600 #EA580C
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
    run_sub = p_sub.add_run("3ª Bateria de Testes: Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)\nVersão 3.0 — Avaliação e Homologação do Sistema NOMADE RUN")
    run_sub.font.name = 'Calibri'
    run_sub.font.size = Pt(11)
    run_sub.font.bold = True
    run_sub.font.color.rgb = COLOR_SECONDARY

    # Metadata Table
    meta_table = doc.add_table(rows=5, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False

    meta_data = [
        ("Projeto Avaliado:", "NOMADE RUN – Gestão e Gamificação de Corridas Urbanas"),
        ("Ambiente Avaliado:", "Web Local (http://localhost:8081) e App Android (Expo Go / Emulador)"),
        ("Autores do Sistema:", "Gabryel Gomes Bahmad Camapum e Mateus Augusto De Faria Brito"),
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

        set_cell_background(cell_lbl, "FFFBEB")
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
        "Este documento formaliza a execução e os resultados obtidos na 3ª Bateria de Testes de Software do sistema NOMADE RUN (Versão 3.0), "
        "em conformidade com as diretrizes do Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos) da disciplina de PDS da UNIFAN. "
        "A avaliação abordou a auditoria de retestes dos defeitos prévios da equipe (DF01 a DF03), testes de integridade de dados na gamificação territorial "
        "(Cidade Natal e Placar de Cidades), validação cadastral do módulo de segurança e emergência (SOS) e usabilidade no histórico de atividades."
    )

    # 2. Casos de Teste (Bloco 3)
    h2 = doc.add_heading(level=1)
    r_h2 = h2.add_run("2. Bloco 3: Especificação e Execução dos Casos de Teste")
    r_h2.font.color.rgb = COLOR_PRIMARY
    r_h2.font.bold = True

    test_cases = [
        ("CT-01", "Persistência de Sessão e Histórico (Reteste DF01)", "RF-002", "Preservar dados após recarga e reabertura", "Sessão e corridas salvas intactas", "APROVADO"),
        ("CT-02", "Nome de Usuário Curto (Reteste DF02)", "RF-002", "Rejeitar nome com 1 caractere ('A')", "Bloqueia e exige entre 3 e 20 chars", "APROVADO"),
        ("CT-03", "Bloqueio de GPS Negado (Reteste DF03)", "RF-004", "Impedir início de corrida sem GPS", "Bloqueia início e orienta permissão", "APROVADO"),
        ("CT-04", "Validação de Entrada da 'Cidade Natal'", "RN-013", "Exigir município oficial para o ranking", "Aceita 'CIDADE TESTE' e trava troca", "REPROVADO"),
        ("CT-05", "Telefone no Contato de SOS", "RF-024", "Exigir máscara e formato telefônico válido", "Aceita 18 dígitos contínuos ('111...')", "REPROVADO"),
        ("CT-06", "Filtro de Modalidade no Histórico", "RF-006", "Segregar corridas reais de simuladas", "Mistura sem filtro por tipo de corrida", "REPROVADO"),
        ("CT-07", "Cálculo de Métricas em Simulação", "RF-004", "Calcular ritmo e distância proporcional", "Métricas calculadas dinamicamente", "APROVADO"),
        ("CT-08", "Renderização do Mapa Territorial", "RF-007", "Exibir hexágonos e zonas de facção", "Mapa renderiza camadas e zonas", "APROVADO"),
        ("CT-09", "Descarte de Corrida Nula (0 km)", "RN-007", "Não computar pontos para corrida 0 km", "Registra 0 km com +0 RP sem pontos", "APROVADO"),
        ("CT-10", "Sequência Semanal de Corridas", "RF-016", "Exibir semanas consecutivas e congelamento", "Contadores e proteção ativos", "APROVADO"),
        ("CT-11", "Contraste em Botões Primários (DF10)", "RNF-011", "Garantir contraste mínimo de 4,5:1", "Contraste 2,86:1 (texto branco/laranja)", "APROVADO c/ Ressalva"),
        ("CT-12", "Autenticação com Conta de Demonstração", "RF-001", "Acesso restrito e sessão segura", "Login funcional e rotas protegidas", "APROVADO")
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
        set_cell_background(cell, "C2410C")
        set_cell_margins(cell, 60, 60, 60, 60)

    for r_idx, row_data in enumerate(test_cases):
        row = ct_table.rows[r_idx + 1]
        bg_col = "FFFFFF" if r_idx % 2 == 0 else "FFFBEB"
        if "APROVADO" in row_data[5]:
            status_color = RGBColor(16, 185, 129)
        else:
            status_color = RGBColor(239, 68, 68)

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
    r_def1_t = p_def1.add_run("Defeito Detectado: DEF-01 — Entrada de texto livre sem validação geográfica no campo 'Cidade natal' corrompendo o Placar entre Cidades (RN-013)")
    r_def1_t.font.bold = True
    r_def1_t.font.size = Pt(11)
    r_def1_t.font.color.rgb = RGBColor(220, 38, 38)

    def1_details = [
        ("Caso de Teste:", "CT-04 (Validação de Entrada da 'Cidade Natal')"),
        ("Requisitos Violados:", "RF-002 (Gestão de Usuários), RN-013 (Placar entre Cidades) e RNF-005 (Integridade e Confiabilidade)"),
        ("Severidade Técnica:", "Média | Prioridade: Alta | Status: Aberto"),
        ("Descrição do Problema:", "O campo de Cidade Natal permite digitação arbitrária ('CIDADE TESTE'), corrompendo o cálculo de pontuação por município (RN-013) e bloqueando o corredor por toda a temporada devido à trava de troca única mensal."),
        ("Ação Corretiva Exigida:", "Implementar busca/autocomplete vinculada à base oficial do IBGE com UF obrigatória e bloqueio de municípios não reconhecidos.")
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

    img1_path = os.path.join(EVIDENCIAS_DIR, "DEF01_cidade_natal_ficticia_sem_validacao.png")
    if os.path.exists(img1_path):
        doc.add_picture(img1_path, width=Inches(5.5))
        p_cap1 = doc.add_paragraph()
        p_cap1.paragraph_format.left_indent = Inches(0.2)
        p_cap1.paragraph_format.space_after = Pt(8)
        r_cap1 = p_cap1.add_run("Figura 1: Campo 'Cidade natal' aceitando cidade fictícia e aplicando bloqueio de troca por temporada.")
        r_cap1.font.italic = True
        r_cap1.font.size = Pt(8)
        r_cap1.font.color.rgb = COLOR_MUTED

    # DEF-02
    p_def2 = doc.add_paragraph()
    r_def2_t = p_def2.add_run("Defeito Detectado: DEF-02 — Cadastro de contato de emergência (SOS) aceitando número fictício de 18 dígitos sem DDD e sem máscara telefônica")
    r_def2_t.font.bold = True
    r_def2_t.font.size = Pt(11)
    r_def2_t.font.color.rgb = RGBColor(220, 38, 38)

    def2_details = [
        ("Caso de Teste:", "CT-05 (Telefone no Contato de SOS)"),
        ("Requisitos Violados:", "RF-024 (Módulo de Segurança e SOS), RNF-004 (Validação de Entrada) e RNF-005 (Confiabilidade e Integridade)"),
        ("Severidade Técnica:", "Alta (Risco operacional em salvaguarda de vida) | Prioridade: Alta | Status: Aberto"),
        ("Descrição do Problema:", "O formulário de SOS aceita número fictício com 18 dígitos ('111111111111111111'), sem máscara ou validação de DDD, violando o padrão ITU-T E.164 (máx. 15 dígitos) e causando falha de envio de emergência."),
        ("Ação Corretiva Exigida:", "Implementar máscara telefônica com validação de 11 dígitos nacionais com DDD e expressão regular estrita de números válidos.")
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

    img2_path = os.path.join(EVIDENCIAS_DIR, "DEF02_contato_sos_telefone_ficticio_18_digitos.png")
    if os.path.exists(img2_path):
        doc.add_picture(img2_path, width=Inches(5.5))
        p_cap2 = doc.add_paragraph()
        p_cap2.paragraph_format.left_indent = Inches(0.2)
        p_cap2.paragraph_format.space_after = Pt(8)
        r_cap2 = p_cap2.add_run("Figura 2: Contato de emergência cadastrado com número fictício contínuo de 18 dígitos.")
        r_cap2.font.italic = True
        r_cap2.font.size = Pt(8)
        r_cap2.font.color.rgb = COLOR_MUTED

    # DEF-03
    p_def3 = doc.add_paragraph()
    r_def3_t = p_def3.add_run("Defeito Detectado: DEF-03 — Ausência de filtro por modalidade no histórico de atividades, inviabilizando a segregação entre corridas reais de GPS e corridas simuladas")
    r_def3_t.font.bold = True
    r_def3_t.font.size = Pt(11)
    r_def3_t.font.color.rgb = RGBColor(220, 38, 38)

    def3_details = [
        ("Caso de Teste:", "CT-06 (Filtro de Modalidade no Histórico)"),
        ("Requisitos Violados:", "RF-006 (Resumo e Histórico de Atividades) e RNF-004 (Usabilidade e Interface)"),
        ("Severidade Técnica:", "Média | Prioridade: Média | Status: Aberto"),
        ("Descrição do Problema:", "A tela de Atividades agrupa simulações e treinos reais no mesmo feed com filtros restritos a períodos de tempo, sem opção de isolar corridas reais de GPS, gerando confusão no acompanhamento do corredor."),
        ("Ação Corretiva Exigida:", "Acrescentar seletor de modalidade ('Todas', 'GPS Real', 'Simuladas') junto aos filtros de período do histórico.")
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

    img3_path = os.path.join(EVIDENCIAS_DIR, "DEF03_historico_sem_filtro_corridas_simuladas.png")
    if os.path.exists(img3_path):
        doc.add_picture(img3_path, width=Inches(5.5))
        p_cap3 = doc.add_paragraph()
        p_cap3.paragraph_format.left_indent = Inches(0.2)
        p_cap3.paragraph_format.space_after = Pt(8)
        r_cap3 = p_cap3.add_run("Figura 3: Histórico de atividades misturando simulações e treinos reais com filtros apenas temporais.")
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
        "Parecer Técnico: O sistema NOMADE RUN v3.0 comprovou evolução significativa na persistência de sessões e integridade de GPS. "
        "A homologação requer a validação geográfica de municípios (DEF-01), o saneamento urgente do módulo de emergência SOS com máscara telefônica (DEF-02) "
        "e o enriquecimento dos filtros do histórico (DEF-03), assegurando confiabilidade técnica e segurança física aos corredores."
    )

    doc.save(DOCX_PATH)
    print(f"Generated {DOCX_PATH}")

def create_pdf():
    img_def1_cidade = img_to_b64("DEF01_cidade_natal_ficticia_sem_validacao.png")
    img_def2_sos = img_to_b64("DEF02_contato_sos_telefone_ficticio_18_digitos.png")
    img_def3_historico = img_to_b64("DEF03_historico_sem_filtro_corridas_simuladas.png")

    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>3ª Bateria de Testes — NOMADE RUN v3.0</title>
    <style>
        @page {{
            size: A4;
            margin: 12mm 14mm 14mm 14mm;
            @top-right {{
                content: "3ª Bateria de Testes — NOMADE RUN v3.0";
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
            border-bottom: 2.5px solid #ea580c;
            padding-bottom: 4px;
            margin-bottom: 7px;
        }}

        .main-title {{
            font-size: 16pt;
            font-weight: 800;
            color: #c2410c;
            margin: 0 0 2px 0;
            letter-spacing: -0.5px;
        }}

        .sub-title {{
            font-size: 9.2pt;
            font-weight: 600;
            color: #ea580c;
            margin: 0;
            line-height: 1.3;
        }}

        .meta-table {{
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 7px;
            border: 1px solid #fed7aa;
            border-radius: 4px;
            overflow: hidden;
        }}

        .meta-table td {{
            padding: 3px 7px;
            font-size: 8pt;
            border-bottom: 1px solid #ffedd5;
        }}

        .meta-label {{
            font-weight: bold;
            color: #c2410c;
            width: 25%;
            background-color: #fff7ed;
            border-right: 1px solid #fed7aa;
        }}

        .meta-val {{
            color: #334155;
            background-color: #ffffff;
        }}

        h2 {{
            color: #c2410c;
            font-size: 10.3pt;
            border-left: 3.5px solid #ea580c;
            padding-left: 6px;
            margin: 7px 0 4px 0;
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
            border: 1px solid #fed7aa;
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
            margin-bottom: 7px;
            page-break-inside: auto;
        }}

        .table-data th {{
            background-color: #c2410c;
            color: #ffffff;
            font-weight: bold;
            padding: 4px 5px;
            text-align: left;
            border: 1px solid #9a3412;
        }}

        .table-data td {{
            padding: 3.2px 5px;
            border: 1px solid #e2e8f0;
            vertical-align: middle;
        }}

        .table-data tr:nth-child(even) {{
            background-color: #fff7ed;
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

        .badge-warning {{
            background-color: #fef3c7;
            color: #92400e;
            border: 1px solid #fde68a;
        }}

        .defect-box {{
            border: 1.5px solid #fed7aa;
            border-left: 4px solid #ea580c;
            background-color: #fffaf0;
            padding: 5px 8px;
            border-radius: 4px;
            margin-bottom: 7px;
            page-break-inside: avoid;
        }}

        .defect-title {{
            font-size: 9.1pt;
            font-weight: bold;
            color: #9a3412;
            margin-bottom: 3px;
        }}

        .defect-meta {{
            font-size: 7.7pt;
            color: #7c2d12;
            margin-bottom: 3px;
            background-color: #ffedd5;
            padding: 2.5px 5px;
            border-radius: 3px;
            border: 1px solid #fed7aa;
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

    <!-- PÁGINA 1: Cabeçalho, Metadados, Apresentação e Matriz de Testes (Bloco 3) -->
    <div class="header-container">
        <h1 class="main-title">Bateria de Testes de Software — PDS</h1>
        <div class="sub-title">3ª Bateria de Testes: Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)<br>Versão 3.0 — Avaliação e Homologação do Sistema NOMADE RUN</div>
    </div>

    <table class="meta-table">
        <tr>
            <td class="meta-label">Projeto Avaliado:</td>
            <td class="meta-val"><strong>NOMADE RUN</strong> – Gestão e Gamificação de Corridas Urbanas</td>
        </tr>
        <tr>
            <td class="meta-label">Ambiente Avaliado:</td>
            <td class="meta-val">Web Local (<code>http://localhost:8081</code>) e App Mobile Android (Expo Go / Emulador)</td>
        </tr>
        <tr>
            <td class="meta-label">Autores do Sistema:</td>
            <td class="meta-val">Gabryel Gomes Bahmad Camapum e Mateus Augusto De Faria Brito (Retestes: Ricardo Gabriel e Lucas Freitas Fé Silva)</td>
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
        Este documento formaliza a execução e os resultados obtidos na <strong>3ª Bateria de Testes de Software do sistema NOMADE RUN (Versão 3.0)</strong>, em estrito cumprimento às diretrizes do <strong>Bloco 3</strong> e <strong>Bloco 4</strong> da disciplina de PDS (UNIFAN / Profª Dianne Dias Silva).
        A homologação cobriu a auditoria dos retestes executados pelos desenvolvedores (DF01 a DF03), testes de integridade de dados na gamificação territorial (Cidade Natal e Placar de Cidades), validação cadastral no módulo de salvaguarda de vida (SOS) e usabilidade de filtros no histórico de corridas.
    </p>

    <table class="stats-grid">
        <tr>
            <td width="25%" style="padding-right: 4px;">
                <div class="stats-box" style="background-color: #fff7ed; border-color: #fed7aa;">
                    <div class="stat-num" style="color: #c2410c;">12</div>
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
                <div class="stats-box" style="background-color: #fffbeb; border-color: #fde68a;">
                    <div class="stat-num" style="color: #92400e;">75,0%</div>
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
                <td>Persistência de Sessão (Reteste DF01)</td>
                <td>RF-002</td>
                <td>Preservar sessão e histórico entre recargas/reaberturas.</td>
                <td>Sessão e corridas salvas mantidas com integridade.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-02</strong></td>
                <td>Nome de Usuário Curto (Reteste DF02)</td>
                <td>RF-002</td>
                <td>Rejeitar nome com 1 caractere ("A") e exigir 3 a 20.</td>
                <td>Bloqueia e exibe alerta de 3 a 20 caracteres.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-03</strong></td>
                <td>Bloqueio de GPS Negado (Reteste DF03)</td>
                <td>RF-004</td>
                <td>Impedir início de corrida com localização desativada.</td>
                <td>Bloqueia corrida e instrui ativação do GPS.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-04</strong></td>
                <td>Validação da "Cidade Natal"</td>
                <td>RN-013</td>
                <td>Exigir município oficial para pontuação da temporada.</td>
                <td>Aceita texto livre ("CIDADE TESTE") e queima cota.</td>
                <td style="text-align: center;"><span class="badge badge-reproved">REPROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-05</strong></td>
                <td>Telefone no Contato de SOS</td>
                <td>RF-024</td>
                <td>Exigir máscara e formato telefônico válido com DDD.</td>
                <td>Aceita 18 dígitos ("111...") sem máscara ou DDD.</td>
                <td style="text-align: center;"><span class="badge badge-reproved">REPROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-06</strong></td>
                <td>Filtro de Modalidade no Histórico</td>
                <td>RF-006</td>
                <td>Segregar corridas reais de corridas simuladas.</td>
                <td>Mistura simulações e treinos reais sem filtro por tipo.</td>
                <td style="text-align: center;"><span class="badge badge-reproved">REPROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-07</strong></td>
                <td>Cálculo de Métricas em Simulação</td>
                <td>RF-004</td>
                <td>Calcular ritmo e distância proporcionalmente.</td>
                <td>Métricas calculadas dinamicamente com fluidez.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-08</strong></td>
                <td>Renderização do Mapa Territorial</td>
                <td>RF-007</td>
                <td>Exibir hexágonos e zonas urbanas por facção.</td>
                <td>Mapa renderiza zonas de disputa territorial.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-09</strong></td>
                <td>Descarte de Corrida Nula (0 km)</td>
                <td>RN-007</td>
                <td>Não conceder pontos territoriais para corrida 0 km.</td>
                <td>Atividade nula registrada com +0 RP sem pontos.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-10</strong></td>
                <td>Sequência Semanal de Corridas</td>
                <td>RF-016</td>
                <td>Exibir semanas consecutivas e proteção de congelamento.</td>
                <td>Indicador semanal e congelamento ativos.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-11</strong></td>
                <td>Contraste em Botões Primários (DF10)</td>
                <td>RNF-011</td>
                <td>Garantir contraste visual mínimo de 4,5:1 (WCAG).</td>
                <td>Razão medida em 2,86:1 (texto branco/laranja).</td>
                <td style="text-align: center;"><span class="badge badge-warning">RESSALVA</span></td>
            </tr>
            <tr>
                <td><strong>CT-12</strong></td>
                <td>Autenticação com Conta de Demonstração</td>
                <td>RF-001</td>
                <td>Acesso seguro e sincronização da conta demo.</td>
                <td>Login ágil e rotas protegidas devidamente operantes.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
        </tbody>
    </table>

    <div class="page-break"></div>

    <!-- PÁGINA 2: Bloco 4: Registro e Classificação de Defeitos com Evidências -->
    <h2>3. Bloco 4: Registro e Classificação de Defeitos</h2>
    <p>A seguir, formalizam-se os <strong>3 defeitos detectados e comprovados visualmente</strong> na versão 3.0:</p>

    <!-- DEF-01 -->
    <div class="defect-box">
        <div class="defect-title">Defeito Detectado: DEF-01 — Entrada de texto livre sem validação geográfica no campo "Cidade natal" corrompendo o Placar entre Cidades (RN-013)</div>
        <div class="defect-meta">
            <strong>Caso de Teste:</strong> CT-04 | 
            <strong>Requisitos Violados:</strong> RF-002, RN-013 e RNF-005 | 
            <strong>Severidade:</strong> Média | 
            <strong>Prioridade:</strong> Alta | 
            <strong>Status:</strong> Aberto
        </div>
        <p style="font-size: 7.8pt; margin-bottom: 3px;">
            <strong>Passos para Reprodução:</strong> Acessar Perfil &gt; Editar dados. No campo "Cidade natal", digitar texto fictício ("CIDADE TESTE"). Clicar em "Salvar alterações".<br>
            <strong>Resultado Esperado:</strong> Exigir seleção de município oficial homologado (IBGE com UF), impedindo nomes fictícios e unificando a pontuação da temporada (mínimo de 20 corredores).<br>
            <strong>Resultado Obtido:</strong> Aceita cadeia arbitrária sem validação. Corredores da mesma cidade com grafias distintas têm pontos divididos, e o usuário perde a única troca permitida da temporada.
        </p>
        <table class="evidence-table">
            <tr>
                <td>
                    <img src="{img_def1_cidade}" class="evidence-img" style="max-height: 105px; max-width: 95%;">
                    <div class="evidence-caption">Figura 1: Campo "Cidade natal" aceitando cidade fictícia e bloqueando nova alteração na temporada.</div>
                </td>
            </tr>
        </table>
        <p style="font-size: 7.5pt; margin: 2px 0 0 0; color: #c2410c;">
            <strong>Ação Corretiva:</strong> Substituir input por autocomplete integrado à base do IBGE com UF obrigatória e confirmação de troca sazonal.
        </p>
    </div>

    <!-- DEF-02 -->
    <div class="defect-box" style="border-left-color: #dc2626; background-color: #fef2f2; border-color: #fecaca;">
        <div class="defect-title" style="color: #991b1b;">Defeito Detectado: DEF-02 — Cadastro de contato de emergência (SOS) aceitando número fictício de 18 dígitos sem DDD e sem máscara telefônica</div>
        <div class="defect-meta" style="color: #7f1d1d; background-color: #fee2e2; border-color: #fca5a5;">
            <strong>Caso de Teste:</strong> CT-05 | 
            <strong>Requisitos Violados:</strong> RF-024, RNF-004 e RNF-005 | 
            <strong>Severidade:</strong> Alta | 
            <strong>Prioridade:</strong> Alta | 
            <strong>Status:</strong> Aberto
        </div>
        <p style="font-size: 7.8pt; margin-bottom: 3px;">
            <strong>Passos para Reprodução:</strong> Acessar Perfil &gt; Contatos de segurança &gt; Adicionar contato. Inserir nome e digitar no telefone 18 dígitos repetitivos: "111111111111111111". Salvar.<br>
            <strong>Resultado Esperado:</strong> Aplicar máscara compulsória, exigir DDD (11 dígitos) ou padrão E.164 (máx. 15 dígitos) e rejeitar sequências inválidas antes de cadastrar contato de socorro.<br>
            <strong>Resultado Obtido:</strong> O sistema cadastrou o número de 18 dígitos. Em caso de perigo real ou parada por 10 min, o envio de socorro falhará no gateway, desprotegendo o atleta.
        </p>
        <table class="evidence-table">
            <tr>
                <td>
                    <img src="{img_def2_sos}" class="evidence-img" style="max-height: 52px; max-width: 95%;">
                    <div class="evidence-caption">Figura 2: Contato de emergência cadastrado com telefone fictício de 18 dígitos contínuos.</div>
                </td>
            </tr>
        </table>
        <p style="font-size: 7.5pt; margin: 2px 0 0 0; color: #c2410c;">
            <strong>Ação Corretiva:</strong> Implementar máscara de telefone (DD) 9XXXX-XXXX, limitar maxLength=11 e validar com regex no frontend e na Edge Function.
        </p>
    </div>

    <!-- DEF-03 -->
    <div class="defect-box" style="border-left-color: #d97706; background-color: #fffbeb; border-color: #fde68a;">
        <div class="defect-title" style="color: #92400e;">Defeito Detectado: DEF-03 — Ausência de filtro por modalidade no histórico de atividades, inviabilizando a segregação entre corridas reais e simuladas</div>
        <div class="defect-meta" style="color: #78350f; background-color: #fef3c7; border-color: #fde68a;">
            <strong>Caso de Teste:</strong> CT-06 | 
            <strong>Requisitos Violados:</strong> RF-006 e RNF-004 | 
            <strong>Severidade:</strong> Média | 
            <strong>Prioridade:</strong> Média | 
            <strong>Status:</strong> Aberto
        </div>
        <p style="font-size: 7.8pt; margin-bottom: 3px;">
            <strong>Passos para Reprodução:</strong> Realizar corrida simulada e corrida GPS real. Acessar tela "Atividades". Tentar filtrar para visualizar apenas os treinos reais de rua.<br>
            <strong>Resultado Esperado:</strong> Oferecer filtro por modalidade/origem ("Todas", "GPS Real", "Simuladas") para que simulações de teste não poluam o histórico esportivo.<br>
            <strong>Resultado Obtido:</strong> O sistema disponibiliza unicamente filtros por períodos de tempo ("7 dias", "30 dias"), exibindo simulações e treinos juntos sem distinção filtrável.
        </p>
        <table class="evidence-table">
            <tr>
                <td>
                    <img src="{img_def3_historico}" class="evidence-img" style="max-height: 90px; max-width: 95%;">
                    <div class="evidence-caption">Figura 3: Histórico de atividades misturando simulações e treinos reais com filtros apenas temporais.</div>
                </td>
            </tr>
        </table>
        <p style="font-size: 7.5pt; margin: 2px 0 0 0; color: #c2410c;">
            <strong>Ação Corretiva:</strong> Incluir botões seletores de tipo de atividade na barra de filtros do histórico e permitir segregação de totais.
        </p>
    </div>

    <div class="page-break"></div>

    <!-- PÁGINA 3: Métricas ISO 25010, Monitoramento de Defeitos dos Devs e Conclusão -->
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
                <td>Retestes da equipe validados com sucesso. A entrada livre de Cidade Natal (DEF-01) e o histórico misto (DEF-03) exigem correções funcionais.</td>
            </tr>
            <tr>
                <td><strong>Segurança e Integridade</strong></td>
                <td><span class="badge badge-reproved">Crítica</span></td>
                <td>O aceite de 18 dígitos no SOS (DEF-02) compromete a salvaguarda física do corredor em ocorrências de pânico ou imobilidade.</td>
            </tr>
            <tr>
                <td><strong>Usabilidade e Acessibilidade</strong></td>
                <td><span class="badge badge-warning">Regular</span></td>
                <td>Falta de filtros por modalidade no histórico (DEF-03) e contraste visual de 2,86:1 em botões primários (DF10) requerem refinamento de UI/UX.</td>
            </tr>
            <tr>
                <td><strong>Eficiência de Desempenho</strong></td>
                <td><span class="badge badge-approved">Excelente</span></td>
                <td>Resposta imediata na renderização das zonas territoriais no mapa e cálculo fluido das parciais durante corridas.</td>
            </tr>
        </tbody>
    </table>

    <h2>Monitoramento dos Defeitos Identificados pela Equipe (DF04 a DF10)</h2>
    <table class="table-data" style="margin-bottom: 8px;">
        <thead>
            <tr>
                <th width="11%">ID Equipe</th>
                <th width="33%">Descrição do Defeito Documentado</th>
                <th width="14%">Severidade</th>
                <th width="42%">Impacto Técnico e Status Nesta Homologação</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>DF04</strong></td>
                <td>Preferência por milhas não reflete nas telas</td>
                <td>Média</td>
                <td>Aberto. Conversão de unidades pendente em Atividades e Resumo.</td>
            </tr>
            <tr>
                <td><strong>DF05</strong></td>
                <td>Contato SOS aceita telefone inválido sem DDD</td>
                <td>Média / Alta</td>
                <td>Corroborado pelo DEF-02 (aceitou 18 dígitos). Requer correção imediata.</td>
            </tr>
            <tr>
                <td><strong>DF06</strong></td>
                <td>Corrida simulada perde selo em outro dispositivo</td>
                <td>Média</td>
                <td>Aberto. Metadado de simulação não propaga entre dispositivos.</td>
            </tr>
            <tr>
                <td><strong>DF07</strong></td>
                <td>Histórico omite corridas após 200 registros</td>
                <td>Alta</td>
                <td>Aberto. Paginação no repositório de atividades omite histórico antigo.</td>
            </tr>
            <tr>
                <td><strong>DF08</strong></td>
                <td>Percurso GPS truncado após 2.000 pontos</td>
                <td>Alta</td>
                <td>Aberto. getPath trunca rotas longas. Demanda paginação de coordenadas.</td>
            </tr>
            <tr>
                <td><strong>DF09</strong></td>
                <td>Resultado oficial soma tempo de pausa ao ritmo</td>
                <td>Alta</td>
                <td>Aberto. Distorção do pace oficial ao computar tempo de parada.</td>
            </tr>
            <tr>
                <td><strong>DF10</strong></td>
                <td>Contraste insuficiente em botão primário (laranja)</td>
                <td>Média</td>
                <td>Aberto. Razão de contraste 2,86:1 (WCAG 2.1 AA exige mín. 4,5:1).</td>
            </tr>
        </tbody>
    </table>

    <h2>5. Conclusão e Parecer Técnico</h2>
    <p>
        A <strong>3ª Bateria de Testes de Software do sistema NOMADE RUN</strong> atesta que a aplicação alcançou estabilidade crucial no salvamento de sessões e controle de geolocalização. No entanto, a homologação para produção plena depende da correção prioritária dos 3 defeitos formais registrados nesta avaliação independente: a validação oficial de municípios para a integridade da gamificação territorial (DEF-01), a implantação de máscara telefônica indispensável para a confiabilidade do SOS (DEF-02) e a inclusão de filtros por modalidade no histórico (DEF-03).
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
