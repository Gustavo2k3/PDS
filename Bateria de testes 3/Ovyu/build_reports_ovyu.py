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
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Ovyu.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Ovyu.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes Ovyu V3.pdf")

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

**Projeto Avaliado:** Ovyu — O futuro das suas informações de saúde em um só lugar  
**Versão Avaliada:** 3.0 (Terceira Bateria / Homologação Mobile Android v1.1 e Registro de Defeitos)  
**Ambiente:** Aplicativo Android Nativo (Jetpack Compose / Kotlin / Room SQLite)  
**Data de Execução:** 06 de novembro de 2026  
**Autor do Sistema Avaliado:** Gabriel Ribeiro Miranda Fagundes  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Orientadora Acadêmica:** Professora Dianne Dias Silva  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** ERS Ovyu v1.0, Relatório de Testes do Ovyu (3ª Bateria - Versão 1.1) e Instrução Normativa PDS Bloco 3 e Bloco 4  

---

## 1. APRESENTAÇÃO E OBJETIVOS

Este documento formaliza a execução e os resultados obtidos na **3ª Bateria de Testes de Software do sistema Ovyu (Versão 3.0 / App v1.1)**, em estrita observância às diretrizes do **Bloco 3 (Especificação e Execução)** e **Bloco 4 (Registro de Defeitos)** da disciplina de Prática em Desenvolvimento de Software (PDS / UNIFAN).

O **Ovyu** é um aplicativo móvel voltado ao paciente para organização, centralização e acompanhamento pessoal de saúde, gerenciando agendamentos de consultas médicas, resultados de exames laboratoriais, receitas/medicamentos e registros diários de sintomas, com persistência local segura via Room (SQLite) e DataStore.

O escopo desta 3ª bateria contemplou:
1. **Auditoria de Retestes de Regressão da Versão 1.1:** Verificação das correções aplicadas ao formulário de cadastro com campos vazios (CT04), bloqueio de agendamento de consultas com datas retroativas no passado (CT05 - nosso DEF-01 da Bateria 2) e bloqueio de datas futuras no registro de sintomas (CT06).
2. **Segurança de Acesso e Sanitização Cadastral:** Avaliação da política de senhas e validação de formato e tipografia de e-mails corporativos/públicos no fluxo de criação de conta (`RF-001`, `RN-001`).
3. **Usabilidade e Integridade de Interface Mobile:** Testes de limites de caracteres (`maxLength`) e responsividade em tela de dispositivos móveis na edição de perfil do paciente (`RF-001`, `RNF-004`).
4. **Governança de Dados Sensíveis de Saúde:** Verificação da conformidade com a proteção de dados médicos frente a cadastros com credenciais vulneráveis ou inexistentes.

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DOS CASOS DE TESTE

A matriz a seguir consolida os **12 casos de teste** planejados e executados nesta 3ª Bateria:

| ID | Cenário de Teste | Requisito | Procedimento de Teste | Resultado Esperado | Resultado Obtido | Status |
| :---: | :--- | :---: | :--- | :--- | :--- | :---: |
| **CT-01** | Bloqueio de Consulta Agendada no Passado (Reteste DEF-01) | RF-006 / RNF-004 | Tentar agendar nova consulta selecionando data anterior à data atual (*sysdate*). | Bloquear agendamento retroativo ou exigir status de consulta já realizada. | Sistema bloqueia com sucesso e recusa consulta agendada no passado. | **APROVADO** |
| **CT-02** | Validação de Campos Obrigatórios Vazios (Reteste CT04) | RF-001 | Tentar submeter formulário de cadastro com campos em branco. | Exibir mensagens de validação específicas destacando cada campo não preenchido. | Mensagens de validação claras exibidas individualmente por campo. | **APROVADO** |
| **CT-03** | Bloqueio de Dias Futuros em Sintomas (Reteste CT06) | RF-012 | Abrir calendário de registro de sintomas e tentar selecionar datas futuras. | Desativar dias futuros impedindo registro prematuro de sintomas. | Calendário desabilita dias posteriores à data atual com sucesso. | **APROVADO** |
| **CT-04** | Validação de E-mail com Erro Tipográfico | RF-001 / RNF-004 | Cadastrar conta com e-mail contendo domínio tipográfico ("gustavo121@gmaill.com"). | Rejeitar domínios tipográficos óbvios e exigir confirmação ou formato estrito. | Sistema aceita e cadastra a conta com e-mail incorreto sem bloqueio ou aviso. | **REPROVADO** |
| **CT-05** | Política de Complexidade de Senhas | RN-001 / RNF-003 | Cadastrar paciente utilizando senha alfanumérica fraca ("teste123") sem caracteres especiais. | Exigir complexidade mínima (mín. 8 caracteres, maiúsculas, minúsculas e símbolos especiais). | Sistema aceita senha fraca sem símbolos especiais ou medidor de força. | **REPROVADO** |
| **CT-06** | Limite de Caracteres no Nome do Perfil | RF-001 / RNF-004 | Editar nome no perfil inserindo sequência contínua de centenas de caracteres. | Impor maxLength (ex.: máx 60 caracteres) contendo o nome na área de cabeçalho. | Texto não é limitado, gerando bloco de 15 linhas que toma a tela inteira do celular. | **REPROVADO** |
| **CT-07** | Consistência de Status ao Alterar Data para o Futuro | RF-006 / UC-04 | Criar consulta no passado (status Realizada) e alterar a data para o futuro. | Reverter situação para "Agendada" ou impedir consulta realizada futura. | Consulta futura permanece gravada como "Realizada" em Anteriores (DF01 Devs). | **APROVADO c/ Ressalva** |
| **CT-08** | Validação de Data em Exame Agendado | RF-008 / RNF-004 | Cadastrar exame com situação "Agendado" informando data retroativa no passado. | Bloquear agendamento retroativo aplicando regra similar à de consultas. | Permite agendar exame no passado e o lista como pendente (DF02 Devs). | **APROVADO c/ Ressalva** |
| **CT-09** | Validação de Resultado em Exame com Data Futura | RF-008 / UC-04 | Cadastrar exame com situação "Realizado" informando data futura e resultado. | Impedir resultado e laudo de exame que ainda não ocorreu. | Permite salvar exame futuro com resultado "Sem alterações" (DF03 Devs). | **APROVADO c/ Ressalva** |
| **CT-10** | Navegação por Atalhos de Acesso Rápido | RF-002 | Clicar nos cards da Home (Sintomas, Medicamentos, Consultas, Exames). | Redirecionar instantaneamente para as telas específicas de cada módulo. | Navegação ágil e abertura correta dos módulos correspondentes. | **APROVADO** |
| **CT-11** | Persistência Local e Integridade do SQLite (Room) | RF-014 | Fechar aplicativo, encerrar processo no Android e reabrir. | Preservar dados de paciente, consultas e exames armazenados localmente. | Dados locais recuperados com integridade sem perda de estado. | **APROVADO** |
| **CT-12** | Encerramento de Sessão (Logout) e Alternância de Contas | RF-001 | Acessar Perfil, acionar logout da conta e testar novo login. | Encerrar sessão, limpar credenciais ativas e exibir tela inicial de boas-vindas. | Logout seguro executado com sucesso e redirecionamento correto. | **APROVADO** |

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Abaixo, formalizam-se os **3 defeitos detectados e comprovados visualmente** na versão 3.0:

```
================================================================================
REGISTRO DE DEFEITO: DEF-01
================================================================================
Título: Aceite de e-mail com domínio tipográfico inexistente (gustavo121@gmaill.com) no cadastro de paciente sem validação ou confirmação
Caso de Teste Relacionado: CT-04
Requisitos Violados: RF-001 (Cadastro de Usuário) e RNF-004 (Prevenção de Erros de Entrada)
Severidade Técnica: Média
Prioridade de Correção: Alta
Status: Aberto
Módulo: Autenticação / Tela "Crie sua conta!"

Passos para Reprodução:
1. Abrir o aplicativo Ovyu na tela inicial de boas-vindas.
2. Tocar na opção "Crie sua conta!".
3. Preencher o campo Nome com "teste Gustavo".
4. No campo E-mail, digitar um endereço com erro óbvio de digitação de provedor público: "gustavo121@gmaill.com" (com dois 'l').
5. Informar senha e confirmação de senha ("teste123").
6. Marcar o aceite dos Termos de Uso e Política de Privacidade e tocar em "Cadastrar".
7. Observar o resultado da criação da conta.

Resultado Esperado:
O aplicativo deve aplicar validação rigorosa de formato de e-mail e detecção de erros de digitação em provedores públicos conhecidos (impedindo typosquatting como @gmaill.com), ou deve exigir confirmação compulsória de e-mail antes de autenticar a conta.

Resultado Obtido:
O sistema aceitou e cadastrou o usuário com o e-mail incorreto, redirecionando-o imediatamente para a tela principal ("Olá, teste! Como você está se sentindo hoje?"). Como o Ovyu centraliza informações pessoais de saúde de alta criticidade, registrar um e-mail inacessível impede que o usuário recupere sua conta ou restaure seu histórico médico caso troque de aparelho ou saia do aplicativo.

Evidências do Defeito:
- Formulário preenchido com "gustavo121@gmaill.com": evidencias/DEF01_DEF02_cadastro_email_gmaill_senha_fraca.png
- Tela inicial carregada comprovando cadastro bem-sucedido sem validação: evidencias/DEF01_DEF02_cadastro_sucesso_sem_validacao.png

Ação Corretiva Exigida:
- Implementar biblioteca de verificação de domínios públicos comuns no Jetpack Compose (detectando @gmaill.com e sugerindo @gmail.com).
- Exigir fluxo de confirmação por código ou link enviado à caixa postal antes de persistir o status ativo da conta.
================================================================================
```

```
================================================================================
REGISTRO DE DEFEITO: DEF-02
================================================================================
Título: Ausência de política de complexidade de senhas permitindo senha alfanumérica simples (teste123) sem caracteres especiais
Caso de Teste Relacionado: CT-05
Requisitos Violados: RN-001 (Segurança e Autenticação) e RNF-003 (Segurança da Informação e LGPD)
Severidade Técnica: Média
Prioridade de Correção: Alta
Status: Aberto
Módulo: Autenticação / Tela "Crie sua conta!"

Passos para Reprodução:
1. Na tela "Crie sua conta!", preencher Nome e E-mail.
2. No campo Senha e Confirmar senha, digitar a combinação trivial "teste123" (8 caracteres, apenas letras minúsculas e números, sem caracteres especiais).
3. Marcar os termos e tocar em "Cadastrar".
4. Analisar se o aplicativo impõe restrição ou exibe feedback visual de força de senha.

Resultado Esperado:
Por armazenar dados pessoais e sensíveis de saúde protegidos pela LGPD (diagnósticos, exames, medicamentos de uso contínuo), o sistema deve impor política rigorosa de senhas (mínimo de 8 caracteres contendo ao menos uma letra maiúscula, uma minúscula, um número e um caractere especial como !@#$%&*), rejeitando senhas previsíveis e exibindo indicador visual de robustez.

Resultado Obtido:
O aplicativo aceitou a senha "teste123" sem qualquer aviso ou exigência de caracteres especiais, permitindo que contas com prontuários médicos pessoais permaneçam vulneráveis a ataques de adivinhação e força bruta.

Evidência do Defeito:
- Campo de senha aceitando "teste123" sem símbolos especiais: evidencias/DEF01_DEF02_cadastro_email_gmaill_senha_fraca.png

Ação Corretiva Exigida:
- Aplicar validação com expressão regular obrigando o uso de caracteres especiais no ViewModel de cadastro: `^(?=.*[a-z])(?=.*[A-Z])(?=.*\\d)(?=.*[@$!%*?&])[A-Za-z\\d@$!%*?&]{8,}$`.
- Incluir barra visual de força de senha orientando o paciente durante a digitação.
================================================================================
```

```
================================================================================
REGISTRO DE DEFEITO: DEF-03
================================================================================
Título: Ausência de limite de caracteres (maxLength) no campo de nome na edição de perfil ocupando a tela inteira do aparelho
Caso de Teste Relacionado: CT-06
Requisitos Violados: RF-001 (Gestão de Perfil de Usuário) e RNF-004 (Usabilidade, Responsividade e Integridade Visual Mobile)
Severidade Técnica: Alta
Prioridade de Correção: Alta
Status: Aberto
Módulo: Perfil / "Sua conta neste aparelho"

Passos para Reprodução:
1. No menu inferior do aplicativo, acessar a aba "Perfil".
2. Acionar a edição de dados pessoais e selecionar o campo de Nome.
3. Inserir ou colar uma cadeia contínua e extensa de caracteres sem restrição ("Gustavooooooooooooo...").
4. Salvar as alterações e inspecionar a tela principal de Perfil.

Resultado Esperado:
O campo de nome deve aplicar limite máximo de caracteres (ex.: maxLength="60" ou "80"), e o componente de texto no cabeçalho do perfil deve aplicar limite de linhas (maxLines=2 com TextOverflow.Ellipsis), garantindo que o nome permaneça esteticamente contido e não sobrecarregue a visualização do usuário.

Resultado Obtido:
O aplicativo aceita centenas de caracteres e exibe o nome como um bloco massivo de mais de 15 linhas contínuas de texto, engolindo quase toda a tela útil do smartphone, empurrando configurações e quebrando severamente a ergonomia e usabilidade do app móvel.

Evidência do Defeito:
- Tela de Perfil tomada pelo bloco de texto extenso do nome: evidencias/DEF03_perfil_nome_sem_limite_caracteres_tela_cheia.png

Ação Corretiva Exigida:
- Definir `maxLength = 60` no TextField do Jetpack Compose.
- No componente de visualização do Perfil, limitar o texto a `maxLines = 2` com `overflow = TextOverflow.Ellipsis`.
================================================================================
```

---

## 4. MÉTRICAS DE QUALIDADE E CONFORMIDADE (ISO/IEC 25010)

| Característica | Avaliação | Parecer Técnico Consolidado |
| :--- | :---: | :--- |
| **Adequação Funcional** | **Boa** | A versão 1.1 corrigiu com sucesso a validação de campos vazios e bloqueou consultas no passado (CT04 e CT05). As falhas de validação de e-mail (DEF-01) e sincronização de datas nos exames (DF01-DF03) exigem refinamento. |
| **Segurança e Privacidade** | **Regular** | A ausência de caracteres especiais nas senhas (DEF-02) e o aceite de e-mails inválidos (DEF-01) representam fragilidades na proteção de dados sensíveis de saúde (LGPD). |
| **Usabilidade e Ergonomia** | **Regular** | A desconfiguração da tela de Perfil gerada pelo nome ilimitado (DEF-03) afeta gravemente a experiência do usuário em smartphones, exigindo contenção de linhas no Compose. |
| **Eficiência de Desempenho** | **Excelente** | Interface fluida construída em Jetpack Compose, tempo de inicialização rápido e persistência local eficiente com Room SQLite e DataStore. |

---

## 5. CONCLUSÃO E PARECER TÉCNICO

A **3ª Bateria de Testes de Software do sistema Ovyu (Versão 3.0 / App v1.1)** comprovou que a equipe de desenvolvimento sanou com êxito as falhas de entrada com campos vazios e restrições temporais em consultas apontadas na bateria anterior.

Para a homologação definitiva e prontidão do produto para lançamento, é indispensável a resolução dos 3 defeitos formais registrados:
1. **DEF-01:** Implementação de validação de domínios públicos e confirmação de e-mail no cadastro (`RF-001`).
2. **DEF-02:** Imposição de política de senhas com caracteres especiais e medidor de força para conformidade com a LGPD (`RN-001`).
3. **DEF-03:** Limitação de caracteres (`maxLength=60`) e contenção de linhas no componente de nome no Perfil (`RF-001`, `RNF-004`).

Com esses ajustes aplicados, o Ovyu oferecerá a confiabilidade e o acabamento visual necessários para ser utilizado com segurança pelos pacientes no gerenciamento de suas informações de saúde.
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

    # Palette Ovyu: Royal Blue / Navy
    COLOR_PRIMARY = RGBColor(30, 64, 175)    # Blue 800 #1E40AF
    COLOR_SECONDARY = RGBColor(37, 99, 235)  # Blue 600 #2563EB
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
    run_sub = p_sub.add_run("3ª Bateria de Testes: Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)\nVersão 3.0 — Avaliação e Homologação do Sistema Ovyu (App Móvel de Saúde)")
    run_sub.font.name = 'Calibri'
    run_sub.font.size = Pt(11)
    run_sub.font.bold = True
    run_sub.font.color.rgb = COLOR_SECONDARY

    # Metadata Table
    meta_table = doc.add_table(rows=5, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False

    meta_data = [
        ("Projeto Avaliado:", "Ovyu — O futuro das suas informações de saúde em um só lugar"),
        ("Ambiente Avaliado:", "Aplicativo Android Nativo (Jetpack Compose / Room SQLite / DataStore)"),
        ("Autor do Sistema:", "Gabriel Ribeiro Miranda Fagundes"),
        ("Responsável Técnico / Avaliador:", "Gustavo de Almeida Sousa — PDS / UNIFAN"),
        ("Data de Execução & Versão:", "06 de novembro de 2026 — Versão 3.0 (App v1.1)")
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

        set_cell_background(cell_lbl, "EFF6FF")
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
        "Este documento formaliza a execução e os resultados da 3ª Bateria de Testes de Software do aplicativo Ovyu (Versão 3.0 / App v1.1), "
        "em conformidade com as diretrizes do Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos) da disciplina de PDS da UNIFAN. "
        "A avaliação abordou a auditoria de retestes dos defeitos prévios da versão 1.1 (bloqueio de consultas retroativas, validação de campos vazios e sintomas futuros), "
        "a governança de dados cadastrais e política de senhas sob a ótica da LGPD e a responsividade de layout na edição de perfil do paciente."
    )

    # 2. Casos de Teste (Bloco 3)
    h2 = doc.add_heading(level=1)
    r_h2 = h2.add_run("2. Bloco 3: Especificação e Execução dos Casos de Teste")
    r_h2.font.color.rgb = COLOR_PRIMARY
    r_h2.font.bold = True

    test_cases = [
        ("CT-01", "Bloqueio de Consulta Passada (Reteste DEF-01)", "RF-006", "Recusar agendamento com data < sysdate", "Bloqueio temporal executado com sucesso", "APROVADO"),
        ("CT-02", "Validação de Campos Vazios (Reteste CT04)", "RF-001", "Exibir mensagens individuais por campo", "Validação individual por campo opera bem", "APROVADO"),
        ("CT-03", "Bloqueio de Sintomas Futuros (Reteste CT06)", "RF-012", "Desativar dias futuros no calendário", "Dias futuros desabilitados no calendário", "APROVADO"),
        ("CT-04", "Validação de E-mail com Erro Tipográfico", "RF-001", "Rejeitar domínios tipográficos fictícios", "Aceita 'gustavo121@gmaill.com' sem bloqueio", "REPROVADO"),
        ("CT-05", "Complexidade de Senha no Cadastro", "RN-001", "Exigir caracteres especiais e maiúsculas", "Aceita senha simples 'teste123' sem símbolos", "REPROVADO"),
        ("CT-06", "Limite de Caracteres no Nome do Perfil", "RF-001", "Impor maxLength e conter texto no cabeçalho", "Nome longo toma quase a tela inteira do app", "REPROVADO"),
        ("CT-07", "Consistência de Status em Consulta Futura", "RF-006", "Reverter situação ao mudar data para o futuro", "Permanece como Realizada (DF01 Devs)", "APROVADO c/ Ressalva"),
        ("CT-08", "Validação de Data em Exame Agendado", "RF-008", "Impedir exame agendado com data passada", "Aceita exame agendado passado (DF02 Devs)", "APROVADO c/ Ressalva"),
        ("CT-09", "Resultado em Exame com Data Futura", "RF-008", "Impedir laudo de exame que não aconteceu", "Aceita resultado em exame futuro (DF03 Devs)", "APROVADO c/ Ressalva"),
        ("CT-10", "Navegação por Atalhos de Acesso Rápido", "RF-002", "Redirecionar para Sintomas, Exames, etc.", "Abertura ágil e fluida dos módulos de saúde", "APROVADO"),
        ("CT-11", "Persistência Local com Room SQLite", "RF-014", "Preservar dados após fechar e reabrir app", "Dados do paciente mantidos com integridade", "APROVADO"),
        ("CT-12", "Encerramento de Sessão (Logout)", "RF-001", "Destruir sessão local e retornar ao login", "Logout funcional e retorno às boas-vindas", "APROVADO")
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
        set_cell_background(cell, "1E40AF")
        set_cell_margins(cell, 60, 60, 60, 60)

    for r_idx, row_data in enumerate(test_cases):
        row = ct_table.rows[r_idx + 1]
        bg_col = "FFFFFF" if r_idx % 2 == 0 else "EFF6FF"
        status_color = RGBColor(16, 185, 129) if "APROVADO" in row_data[5] else RGBColor(239, 68, 68)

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
    r_def1_t = p_def1.add_run("Defeito Detectado: DEF-01 — Aceite de e-mail com domínio tipográfico inexistente (gustavo121@gmaill.com) no cadastro de paciente sem validação ou confirmação")
    r_def1_t.font.bold = True
    r_def1_t.font.size = Pt(11)
    r_def1_t.font.color.rgb = RGBColor(220, 38, 38)

    def1_details = [
        ("Caso de Teste:", "CT-04 (Validação de E-mail com Erro Tipográfico)"),
        ("Requisitos Violados:", "RF-001 (Cadastro de Usuário) e RNF-004 (Prevenção de Erros de Entrada)"),
        ("Severidade Técnica:", "Média | Prioridade: Alta | Status: Aberto"),
        ("Descrição do Problema:", "O cadastro de novos pacientes aceita e-mails com domínios inexistentes (@gmaill.com), impossibilitando a recuperação de senhas e a restauração de dados médicos confidenciais caso o paciente troque de smartphone."),
        ("Ação Corretiva Exigida:", "Implementar checagem de erros de digitação em provedores públicos e exigir confirmação prévia de e-mail.")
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

    img1_path = os.path.join(EVIDENCIAS_DIR, "DEF01_DEF02_cadastro_email_gmaill_senha_fraca.png")
    img2_path = os.path.join(EVIDENCIAS_DIR, "DEF01_DEF02_cadastro_sucesso_sem_validacao.png")
    if os.path.exists(img1_path) and os.path.exists(img2_path):
        doc.add_picture(img1_path, width=Inches(2.5))
        p_cap1 = doc.add_paragraph()
        p_cap1.paragraph_format.left_indent = Inches(0.2)
        p_cap1.paragraph_format.space_after = Pt(4)
        r_cap1 = p_cap1.add_run("Figura 1: Tela de cadastro aceitando e-mail @gmaill.com e senha simples teste123.")
        r_cap1.font.italic = True
        r_cap1.font.size = Pt(8)
        r_cap1.font.color.rgb = COLOR_MUTED

        doc.add_picture(img2_path, width=Inches(2.5))
        p_cap2 = doc.add_paragraph()
        p_cap2.paragraph_format.left_indent = Inches(0.2)
        p_cap2.paragraph_format.space_after = Pt(8)
        r_cap2 = p_cap2.add_run("Figura 2: Tela inicial carregada comprovando criação de conta com dados vulneráveis.")
        r_cap2.font.italic = True
        r_cap2.font.size = Pt(8)
        r_cap2.font.color.rgb = COLOR_MUTED

    # DEF-02
    p_def2 = doc.add_paragraph()
    r_def2_t = p_def2.add_run("Defeito Detectado: DEF-02 — Ausência de política de complexidade de senhas permitindo senha alfanumérica simples (teste123) sem caracteres especiais")
    r_def2_t.font.bold = True
    r_def2_t.font.size = Pt(11)
    r_def2_t.font.color.rgb = RGBColor(220, 38, 38)

    def2_details = [
        ("Caso de Teste:", "CT-05 (Complexidade de Senha no Cadastro)"),
        ("Requisitos Violados:", "RN-001 (Segurança e Autenticação) e RNF-003 (Segurança e LGPD)"),
        ("Severidade Técnica:", "Média | Prioridade: Alta | Status: Aberto"),
        ("Descrição do Problema:", "O aplicativo aceita senhas alfanuméricas triviais ('teste123') sem exigir caracteres especiais ou maiúsculas, expondo dados pessoais sensíveis de saúde a ataques de força bruta."),
        ("Ação Corretiva Exigida:", "Exigir regex de complexidade mínima com caracteres especiais e medidor visual de força da senha.")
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

    # DEF-03
    p_def3 = doc.add_paragraph()
    r_def3_t = p_def3.add_run("Defeito Detectado: DEF-03 — Ausência de limite de caracteres (maxLength) no campo de nome na edição de perfil ocupando a tela inteira do aparelho")
    r_def3_t.font.bold = True
    r_def3_t.font.size = Pt(11)
    r_def3_t.font.color.rgb = RGBColor(220, 38, 38)

    def3_details = [
        ("Caso de Teste:", "CT-06 (Limite de Caracteres no Nome do Perfil)"),
        ("Requisitos Violados:", "RF-001 (Gestão de Perfil) e RNF-004 (Usabilidade e Interface Mobile)"),
        ("Severidade Técnica:", "Alta (Desconfiguração severa da tela do perfil) | Prioridade: Alta | Status: Aberto"),
        ("Descrição do Problema:", "O campo de nome aceita centenas de caracteres e exibe um bloco massivo de mais de 15 linhas que engole a tela do celular, quebrando a usabilidade."),
        ("Ação Corretiva Exigida:", "Aplicar maxLength=60 no input e maxLines=2 com TextOverflow.Ellipsis no componente do Perfil.")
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

    img3_path = os.path.join(EVIDENCIAS_DIR, "DEF03_perfil_nome_sem_limite_caracteres_tela_cheia.png")
    if os.path.exists(img3_path):
        doc.add_picture(img3_path, width=Inches(2.5))
        p_cap3 = doc.add_paragraph()
        p_cap3.paragraph_format.left_indent = Inches(0.2)
        p_cap3.paragraph_format.space_after = Pt(8)
        r_cap3 = p_cap3.add_run("Figura 3: Tela de Perfil desfigurada por nome extenso ocupando o espaço útil do aparelho.")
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
        "Parecer Técnico: O aplicativo Ovyu demonstrou progresso nas validações temporais de consultas e campos em branco. "
        "A homologação requer a validação de e-mails (DEF-01), política rigorosa de senhas para conformidade com a LGPD (DEF-02) "
        "e contenção visual do campo de nome no Perfil (DEF-03), assegurando segurança e excelente usabilidade aos pacientes."
    )

    doc.save(DOCX_PATH)
    print(f"Generated {DOCX_PATH}")

def create_pdf():
    img_def1_cadastro = img_to_b64("DEF01_DEF02_cadastro_email_gmaill_senha_fraca.png")
    img_def1_home = img_to_b64("DEF01_DEF02_cadastro_sucesso_sem_validacao.png")
    img_def3_perfil = img_to_b64("DEF03_perfil_nome_sem_limite_caracteres_tela_cheia.png")

    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>3ª Bateria de Testes — Ovyu v3.0</title>
    <style>
        @page {{
            size: A4;
            margin: 11mm 13mm 11mm 13mm;
            @top-right {{
                content: "3ª Bateria de Testes — Ovyu v3.0 (App Móvel de Saúde)";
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
            line-height: 1.36;
            font-size: 8.7pt;
        }}

        .header-container {{
            text-align: center;
            border-bottom: 2.5px solid #2563eb;
            padding-bottom: 4px;
            margin-bottom: 6px;
        }}

        .main-title {{
            font-size: 16pt;
            font-weight: 800;
            color: #1e40af;
            margin: 0 0 2px 0;
            letter-spacing: -0.5px;
        }}

        .sub-title {{
            font-size: 9.2pt;
            font-weight: 600;
            color: #2563eb;
            margin: 0;
            line-height: 1.3;
        }}

        .meta-table {{
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 6px;
            border: 1px solid #bfdbfe;
            border-radius: 4px;
            overflow: hidden;
        }}

        .meta-table td {{
            padding: 2.5px 6px;
            font-size: 7.9pt;
            border-bottom: 1px solid #dbeafe;
        }}

        .meta-label {{
            font-weight: bold;
            color: #1e40af;
            width: 25%;
            background-color: #eff6ff;
            border-right: 1px solid #bfdbfe;
        }}

        .meta-val {{
            color: #334155;
            background-color: #ffffff;
        }}

        h2 {{
            color: #1e40af;
            font-size: 10.3pt;
            border-left: 3.5px solid #2563eb;
            padding-left: 6px;
            margin: 6px 0 4px 0;
            text-transform: uppercase;
            letter-spacing: 0.3px;
        }}

        p {{
            margin: 0 0 4px 0;
            text-align: justify;
        }}

        .stats-grid {{
            width: 100%;
            border-collapse: collapse;
            margin: 5px 0 7px 0;
        }}

        .stats-box {{
            text-align: center;
            padding: 4px 3px;
            border-radius: 5px;
            border: 1px solid #bfdbfe;
        }}

        .stat-num {{
            font-size: 12.5pt;
            font-weight: 800;
            line-height: 1.1;
        }}

        .stat-desc {{
            font-size: 7pt;
            text-transform: uppercase;
            font-weight: bold;
            color: #64748b;
        }}

        .table-data {{
            width: 100%;
            border-collapse: collapse;
            font-size: 7.6pt;
            margin-bottom: 6px;
            page-break-inside: auto;
        }}

        .table-data th {{
            background-color: #1e40af;
            color: #ffffff;
            font-weight: bold;
            padding: 3.5px 5px;
            text-align: left;
            border: 1px solid #1e3a8a;
        }}

        .table-data td {{
            padding: 2.8px 5px;
            border: 1px solid #e2e8f0;
            vertical-align: middle;
        }}

        .table-data tr:nth-child(even) {{
            background-color: #f8fafc;
        }}

        .badge {{
            display: inline-block;
            padding: 1.5px 4.5px;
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
            border: 1.5px solid #bfdbfe;
            border-left: 4px solid #2563eb;
            background-color: #f8fafc;
            padding: 4px 7px;
            border-radius: 4px;
            margin-bottom: 6px;
            page-break-inside: avoid;
        }}

        .defect-title {{
            font-size: 8.9pt;
            font-weight: bold;
            color: #1e40af;
            margin-bottom: 2px;
        }}

        .defect-meta {{
            font-size: 7.5pt;
            color: #1e3a8a;
            margin-bottom: 3px;
            background-color: #eff6ff;
            padding: 2px 5px;
            border-radius: 3px;
            border: 1px solid #bfdbfe;
        }}

        .evidence-table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 3px;
        }}

        .evidence-table td {{
            padding: 2px 4px;
            vertical-align: top;
            text-align: center;
            border: none;
        }}

        .evidence-img {{
            border: 1px solid #cbd5e1;
            border-radius: 4px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.06);
            display: block;
            margin: 0 auto;
        }}

        .evidence-caption {{
            font-size: 6.7pt;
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
        <div class="sub-title">3ª Bateria de Testes: Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)<br>Versão 3.0 — Avaliação e Homologação do Sistema Ovyu (App Móvel de Saúde)</div>
    </div>

    <table class="meta-table">
        <tr>
            <td class="meta-label">Projeto Avaliado:</td>
            <td class="meta-val"><strong>Ovyu</strong> — O futuro das suas informações de saúde em um só lugar</td>
        </tr>
        <tr>
            <td class="meta-label">Ambiente Avaliado:</td>
            <td class="meta-val">Aplicativo Android Nativo (Jetpack Compose / Kotlin / Room SQLite / DataStore)</td>
        </tr>
        <tr>
            <td class="meta-label">Autor do Sistema:</td>
            <td class="meta-val">Gabriel Ribeiro Miranda Fagundes</td>
        </tr>
        <tr>
            <td class="meta-label">Responsável Técnico:</td>
            <td class="meta-val"><strong>Gustavo de Almeida Sousa</strong> — Prática em Desenvolvimento de Software (UNIFAN)</td>
        </tr>
        <tr>
            <td class="meta-label">Data de Execução & Versão:</td>
            <td class="meta-val">06 de novembro de 2026 — <strong>Versão 3.0 (App v1.1)</strong></td>
        </tr>
    </table>

    <h2>1. Apresentação e Objetivos</h2>
    <p>
        Este documento formaliza a execução e os resultados obtidos na <strong>3ª Bateria de Testes de Software do sistema Ovyu (Versão 3.0 / App v1.1)</strong>, em estrito cumprimento às instruções normativas do <strong>Bloco 3</strong> e <strong>Bloco 4</strong> da disciplina de PDS (UNIFAN / Profª Dianne Dias Silva).
        A homologação cobriu os retestes da versão 1.1 (bloqueio de consultas agendadas no passado, validação de campos vazios e sintomas futuros), a segurança de senhas e dados sensíveis de saúde protegidos pela LGPD, e a ergonomia de layout mobile na edição do perfil.
    </p>

    <table class="stats-grid">
        <tr>
            <td width="25%" style="padding-right: 4px;">
                <div class="stats-box" style="background-color: #eff6ff; border-color: #bfdbfe;">
                    <div class="stat-num" style="color: #1e40af;">12</div>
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
                <div class="stats-box" style="background-color: #f0fdf4; border-color: #bbf7d0;">
                    <div class="stat-num" style="color: #15803d;">75,0%</div>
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
                <td>Consulta Retroativa (Reteste DEF-01)</td>
                <td>RF-006</td>
                <td>Recusar agendamento de consulta com data no passado.</td>
                <td>Bloqueio temporal validado recusando consulta passada.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-02</strong></td>
                <td>Validação de Campos Vazios (Reteste CT04)</td>
                <td>RF-001</td>
                <td>Exibir mensagens de erro individuais por campo vazio.</td>
                <td>Validação destacada individualmente por campo.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-03</strong></td>
                <td>Sintomas Futuros (Reteste CT06)</td>
                <td>RF-012</td>
                <td>Desativar dias futuros no calendário de sintomas.</td>
                <td>Dias futuros desabilitados impedindo seleção.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-04</strong></td>
                <td>Validação de E-mail Tipográfico</td>
                <td>RF-001</td>
                <td>Rejeitar domínio inexistente ("gustavo121@gmaill.com").</td>
                <td>Aceita domínio tipográfico sem confirmação de conta.</td>
                <td style="text-align: center;"><span class="badge badge-reproved">REPROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-05</strong></td>
                <td>Complexidade de Senhas (LGPD)</td>
                <td>RN-001</td>
                <td>Exigir caracteres especiais, maiúsculas e força mínima.</td>
                <td>Aceita senha simples "teste123" sem símbolos.</td>
                <td style="text-align: center;"><span class="badge badge-reproved">REPROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-06</strong></td>
                <td>Limite de Caracteres no Nome do Perfil</td>
                <td>RF-001</td>
                <td>Impor maxLength e conter texto no topo da tela.</td>
                <td>Nome longo toma 15 linhas e engole a tela do app.</td>
                <td style="text-align: center;"><span class="badge badge-reproved">REPROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-07</strong></td>
                <td>Consistência ao Mudar Data p/ o Futuro</td>
                <td>RF-006</td>
                <td>Reverter situação p/ Agendada ao escolher data futura.</td>
                <td>Permanece como Realizada em Anteriores (DF01 Devs).</td>
                <td style="text-align: center;"><span class="badge badge-warning">RESSALVA</span></td>
            </tr>
            <tr>
                <td><strong>CT-08</strong></td>
                <td>Validação de Data em Exame Agendado</td>
                <td>RF-008</td>
                <td>Impedir exame agendado com data passada.</td>
                <td>Aceita exame agendado passado como pendente (DF02).</td>
                <td style="text-align: center;"><span class="badge badge-warning">RESSALVA</span></td>
            </tr>
            <tr>
                <td><strong>CT-09</strong></td>
                <td>Resultado em Exame Futuro</td>
                <td>RF-008</td>
                <td>Impedir laudo de exame que ainda não aconteceu.</td>
                <td>Aceita laudo "Sem alterações" no futuro (DF03 Devs).</td>
                <td style="text-align: center;"><span class="badge badge-warning">RESSALVA</span></td>
            </tr>
            <tr>
                <td><strong>CT-10</strong></td>
                <td>Navegação por Atalhos de Acesso Rápido</td>
                <td>RF-002</td>
                <td>Redirecionar para Sintomas, Medicamentos e Exames.</td>
                <td>Abertura ágil e navegação fluida dos módulos de saúde.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-11</strong></td>
                <td>Persistência Local com Room SQLite</td>
                <td>RF-014</td>
                <td>Preservar registros após encerramento do processo.</td>
                <td>Dados do paciente recuperados com fidelidade.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
            <tr>
                <td><strong>CT-12</strong></td>
                <td>Encerramento de Sessão (Logout)</td>
                <td>RF-001</td>
                <td>Limpar credenciais locais e exibir tela de boas-vindas.</td>
                <td>Logout executado com sucesso e retorno ao login.</td>
                <td style="text-align: center;"><span class="badge badge-approved">APROVADO</span></td>
            </tr>
        </tbody>
    </table>

    <div class="page-break"></div>

    <!-- PÁGINA 2: Bloco 4: Registro e Classificação de Defeitos com Evidências -->
    <h2>3. Bloco 4: Registro e Classificação de Defeitos</h2>
    <p>A seguir, formalizam-se os <strong>3 defeitos detectados e comprovados visualmente</strong> na versão 3.0:</p>

    <!-- DEF-01 e DEF-02 -->
    <div class="defect-box" style="border-left-color: #d97706; background-color: #fffbeb; border-color: #fde68a;">
        <div class="defect-title" style="color: #92400e;">Defeito Detectado: DEF-01 — Aceite de e-mail com domínio inexistente / erro tipográfico (gustavo121@gmaill.com)</div>
        <div class="defect-meta" style="color: #78350f; background-color: #fef3c7; border-color: #fde68a;">
            <strong>Caso de Teste:</strong> CT-04 | 
            <strong>Requisitos Violados:</strong> RF-001 e RNF-004 | 
            <strong>Severidade:</strong> Média | 
            <strong>Prioridade:</strong> Alta | 
            <strong>Status:</strong> Aberto
        </div>
        <p style="font-size: 7.8pt; margin-bottom: 2px;">
            <strong>Passos para Reprodução:</strong> Na tela "Crie sua conta!", preencher Nome, e-mail "gustavo121@gmaill.com" (com dois 'l'), senha "teste123" e tocar em "Cadastrar".<br>
            <strong>Resultado Esperado:</strong> Rejeitar domínios tipográficos e exigir confirmação prévia de e-mail antes de ativar a conta.<br>
            <strong>Resultado Obtido:</strong> O sistema aceitou e ativou a conta com e-mail incorreto, impedindo recuperação futura de senha e acesso a prontuários médicos.
        </p>
    </div>

    <div class="defect-box" style="border-left-color: #dc2626; background-color: #fef2f2; border-color: #fecaca;">
        <div class="defect-title" style="color: #991b1b;">Defeito Detectado: DEF-02 — Ausência de política de complexidade de senhas permitindo senha alfanumérica fraca (teste123)</div>
        <div class="defect-meta" style="color: #7f1d1d; background-color: #fee2e2; border-color: #fca5a5;">
            <strong>Caso de Teste:</strong> CT-05 | 
            <strong>Requisitos Violados:</strong> RN-001 e RNF-003 (LGPD) | 
            <strong>Severidade:</strong> Média | 
            <strong>Prioridade:</strong> Alta | 
            <strong>Status:</strong> Aberto
        </div>
        <p style="font-size: 7.8pt; margin-bottom: 2px;">
            <strong>Passos para Reprodução:</strong> Informar senha "teste123" no cadastro de paciente sem símbolos especiais.<br>
            <strong>Resultado Esperado:</strong> Exigir caracteres especiais, maiúsculas e exibir medidor de força da senha.<br>
            <strong>Resultado Obtido:</strong> Aceitou senha simples sem símbolos, expondo prontuários de saúde a ataques de força bruta.
        </p>
    </div>

    <div class="defect-box">
        <div class="defect-title">Defeito Detectado: DEF-03 — Ausência de limite de caracteres (maxLength) no nome do perfil ocupando a tela quase inteira do aparelho</div>
        <div class="defect-meta">
            <strong>Caso de Teste:</strong> CT-06 | 
            <strong>Requisitos Violados:</strong> RF-001 e RNF-004 | 
            <strong>Severidade:</strong> Alta | 
            <strong>Prioridade:</strong> Alta | 
            <strong>Status:</strong> Aberto
        </div>
        <p style="font-size: 7.8pt; margin-bottom: 2px;">
            <strong>Passos para Reprodução:</strong> No Perfil, editar nome colando texto longo contínuo ("Gustavooooooooooooo..."). Salvar.<br>
            <strong>Resultado Esperado:</strong> Impor maxLength=60 e conter o nome em no máximo 2 linhas com elipse (overflow = TextOverflow.Ellipsis).<br>
            <strong>Resultado Obtido:</strong> O texto gerou um bloco de 15 linhas que engoliu a tela do celular, empurrando as opções de configuração.
        </p>
    </div>

    <!-- Tabela de Evidências Fotográficas do Bloco 4 -->
    <table class="evidence-table" style="margin-top: 5px;">
        <tr>
            <td width="33%">
                <img src="{img_def1_cadastro}" class="evidence-img" style="max-height: 125px; max-width: 95%;">
                <div class="evidence-caption">Figura 1: Cadastro aceitando @gmaill.com e senha teste123 (DEF-01 e DEF-02).</div>
            </td>
            <td width="33%">
                <img src="{img_def1_home}" class="evidence-img" style="max-height: 125px; max-width: 95%;">
                <div class="evidence-caption">Figura 2: Tela inicial liberada após cadastro com e-mail inválido.</div>
            </td>
            <td width="34%">
                <img src="{img_def3_perfil}" class="evidence-img" style="max-height: 125px; max-width: 95%;">
                <div class="evidence-caption">Figura 3: Perfil tomado por bloco de texto do nome extenso (DEF-03).</div>
            </td>
        </tr>
    </table>

    <div class="page-break"></div>

    <!-- PÁGINA 3: Métricas ISO 25010, Acompanhamento do Relatório dos Devs e Conclusão -->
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
                <td>Retestes da v1.1 validados com sucesso (bloqueio de consultas passadas e sintomas futuros). A validação de e-mail (DEF-01) deve ser aprimorada.</td>
            </tr>
            <tr>
                <td><strong>Segurança e Privacidade</strong></td>
                <td><span class="badge badge-reproved">Regular</span></td>
                <td>A tolerância a senhas simples sem caracteres especiais (DEF-02) demanda correção imediata para resguardar dados de saúde sensíveis (LGPD).</td>
            </tr>
            <tr>
                <td><strong>Usabilidade e Ergonomia</strong></td>
                <td><span class="badge badge-reproved">Regular</span></td>
                <td>A desfiguração da tela de Perfil por nome ilimitado (DEF-03) quebra a ergonomia mobile, exigindo contenção de linhas no Compose.</td>
            </tr>
            <tr>
                <td><strong>Eficiência de Desempenho</strong></td>
                <td><span class="badge badge-approved">Excelente</span></td>
                <td>Navegação fluida construída em Jetpack Compose, tempo de inicialização rápido e persistência local eficiente com Room SQLite e DataStore.</td>
            </tr>
        </tbody>
    </table>

    <h2>Acompanhamento dos Defeitos Mapeados pela Equipe (DF01 a DF03)</h2>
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
                <td><strong>DF01</strong></td>
                <td>Consulta permanece Realizada ao trocar data p/ futuro</td>
                <td>Média</td>
                <td>Aberto. Regra não reverte situação para Agendada ao selecionar data posterior.</td>
            </tr>
            <tr>
                <td><strong>DF02</strong></td>
                <td>Exame Agendado aceito com data no passado</td>
                <td>Média</td>
                <td>Aberto. Exame passado é computado indevidamente como pendente na Home.</td>
            </tr>
            <tr>
                <td><strong>DF03</strong></td>
                <td>Exame Realizado aceito no futuro já com laudo/resultado</td>
                <td>Média</td>
                <td>Aberto. Permite anexar resultado de exame antes da data real de execução.</td>
            </tr>
        </tbody>
    </table>

    <h2>5. Conclusão e Parecer Técnico</h2>
    <p>
        A <strong>3ª Bateria de Testes de Software do sistema Ovyu (Versão 3.0 / App v1.1)</strong> comprovou que o aplicativo evoluiu positivamente ao sanar as falhas temporais de agendamento e campos em branco registradas na bateria anterior. Para a homologação final de produção, é mandatório sanar os 3 defeitos registrados nesta avaliação: a validação de domínios públicos de e-mail (DEF-01), o fortalecimento da política de senhas com caracteres especiais para proteção de dados sensíveis de saúde (DEF-02) e a contenção de tamanho e linhas no campo de nome no Perfil (DEF-03).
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
