# -*- coding: utf-8 -*-
import os
import sys
import base64
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from PIL import Image
import weasyprint

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EVIDENCIAS_DIR = os.path.join(BASE_DIR, "evidencias")
MD_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Ivalid.md")
DOCX_PATH = os.path.join(BASE_DIR, "Bateria_Teste_Ivalid.docx")
PDF_PATH = os.path.join(BASE_DIR, "Bateria Testes Ivalid V3.pdf")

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

def img_to_b64(filename):
    p = os.path.join(EVIDENCIAS_DIR, filename)
    if not os.path.exists(p):
        return ""
    with open(p, "rb") as f:
        data = base64.b64encode(f.read()).decode("utf-8")
    return f"data:image/png;base64,{data}"

def generate_markdown():
    content = """# Bateria de Testes de Software — PDS

**Projeto Avaliado:** Ivalid: Um Aplicativo para Combate ao Desperdício de Alimentos  
**Versão Avaliada:** 3.0 (Terceira Bateria / Homologação de Requisitos e Registro de Defeitos)  
**Data de Execução:** 04 de novembro de 2026  
**Autores do Sistema Avaliado:** Maria Eduarda Silva Viana, Lucas Freitas, David Oliveira Silva e Ricardo Gabriel  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Orientadora Acadêmica:** Professora Dianne Dias Silva  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos de Software (ERS-IVALID v1.4) e Guia de Apoio aos Testes do Ivalid (Novembro/2026)  

---

## 1. APRESENTAÇÃO E OBJETIVOS

Este documento formaliza a execução e os resultados obtidos na **3ª Bateria de Testes de Software do sistema Ivalid (Versão 3.0)**, em estrita conformidade com as diretrizes pedagógicas e metodológicas estabelecidas para o **Bloco 3 (Especificação e Execução)** e **Bloco 4 (Registro de Defeitos)** da disciplina de Prática em Desenvolvimento de Software (PDS).

O objetivo principal desta rodada consistiu em avaliar o comportamento evolutivo do Ivalid após os apontamentos da 2ª bateria de testes, verificando:
1. **Homologação das Regras Atualizadas e Políticas de Acesso:** Validação da nova política de senhas fortes ($\ge 7$ caracteres alfanuméricos com letras maiúsculas e minúsculas) e verificação do comportamento da API hospedada no Render.
2. **Cobertura Abrangente dos Requisitos de Negócio:** Execução sistemática de cenários cobrindo o fluxo principal de navegação por abas (`IndexedStack`), catálogo dinâmico de produtos, aba Flash com itens críticos ($\le 10$ dias de validade), busca em tempo real, carrinho com algoritmo de desconto progressivo `(21 - dias) * 2%`, checkout em sandbox integrado ao Mercado Pago e suporte a múltiplos temas visuais (Claro, Escuro e Sistema).
3. **Registro Formal e Rastreabilidade de Falhas (Bloco 4):** Identificação, isolamento e documentação com evidências visuais de duas novas não conformidades críticas descobertas na versão mobile: o aceite de e-mail com domínio inválido no onboarding e o travamento do backend (erro de servidor) por ausência de máscara e restrição no campo de telefone.

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES

### 2.1 Resumo Consolidado dos Casos de Teste

Abaixo apresenta-se o quadro consolidado dos 12 casos de teste executados na versão 3.0:

| ID do Teste | Requisito / Regra | Título do Cenário de Teste | Status Final | Defeito Vinculado |
| :---: | :---: | :--- | :---: | :---: |
| **CT-01** | RNF-001, Guia §2 | Reteste de Política de Senhas Fortes no Cadastro Mobile ($\ge 7$ caracteres) | **Aprovado** | Resolvido |
| **CT-02** | RF-002, RN-013 | Autenticação via Supabase Auth e Persistência de Sessão do Usuário | **Aprovado** | — |
| **CT-03** | RF-005 | Navegação Principal por Abas sem Perda de Estado (`IndexedStack`) | **Aprovado** | — |
| **CT-04** | RF-006, RN-001 | Catálogo Dinâmico de Produtos com Cálculo Visual de Desconto | **Aprovado** | — |
| **CT-05** | RF-007 | Busca Textual e Filtragem de Produtos em Tempo Real | **Aprovado** | — |
| **CT-06** | RF-010, RN-003 | Seção Flash para Produtos Críticos com Vencimento $\le 10$ Dias | **Aprovado** | — |
| **CT-07** | RF-008, RN-001 | Adição ao Carrinho de Compras e Aplicação da Fórmula Progressiva de Desconto | **Aprovado** | — |
| **CT-08** | RF-011, Guia §5 | Simulação de Checkout Transparente com Cartão de Teste Mercado Pago | **Aprovado** | — |
| **CT-09** | RF-012, RN-007 | Consulta e Rastreamento de Histórico de Pedidos Realizados | **Aprovado** | — |
| **CT-10** | RF-015, Guia §2 | Suporte a Temas Visuais (Modo Claro, Escuro e Sincronização com o Sistema) | **Aprovado** | — |
| **CT-11** | RF-001, RNF-001 | Cadastro de Usuário com E-mail de Domínio Inexistente (`@gmaill.com`) | **Reprovado** | **DEF-01** |
| **CT-12** | RF-013, RNF-004 | Atualização de Telefone sem Máscara de Formatação e Erro 500 no Servidor | **Reprovado** | **DEF-02** |

---

### 2.2 Detalhamento dos Casos de Teste Executados

#### CT-01: Reteste de Política de Senhas Fortes no Cadastro Mobile
* **Requisitos Associados:** RNF-001 (Segurança de Acesso) e Guia de Testes (Seção 2 - Atualização de Requisito de Senha).
* **Objetivo:** Verificar se o aplicativo mobile agora impõe a regra de senha segura atualizada pelos autores (mínimo de 7 caracteres contendo letras maiúsculas, minúsculas e números), rejeitando credenciais fracas ou triviais ("123456").
* **Passos para Execução:**
  1. Acessar a tela "Crie sua conta" no app mobile.
  2. Preencher Nome completo e e-mail.
  3. No campo de senha, digitar `123456` e tentar avançar.
  4. Observar o bloqueio visual e os critérios expressos na tela ("Mínimo 7 caracteres, com letra maiúscula, minúscula e número").
  5. Preencher a senha forte `Teste1*` e confirmar.
* **Resultado Esperado:** O sistema deve impedir senhas curtas ou apenas numéricas e validar com sucesso apenas credenciais que satisfaçam todos os critérios alfanuméricos.
* **Resultado Obtido:** A interface mobile barrou senhas triviais e aceitou a senha `Teste1*`, confirmando o tratamento do apontamento anterior.
* **Status:** **Aprovado** (Defeito da V2.0 Sanado).

#### CT-02: Autenticação via Supabase Auth e Persistência de Sessão
* **Requisitos Associados:** RF-002 (Autenticação) e RN-013 (Sessão Obrigatória).
* **Objetivo:** Avaliar o login de usuários com credenciais válidas e a retenção do token de autenticação via Supabase Auth.
* **Passos para Execução:**
  1. Na tela de login, informar e-mail e senha cadastrados.
  2. Pressionar "Entrar".
  3. Fechar e reabrir o aplicativo móvel.
* **Resultado Esperado:** Autenticação autorizada com redirecionamento para a tela principal (Home) e preservação do estado de login sem necessidade de nova autenticação imediata.
* **Resultado Obtido:** Login processado com sucesso e sessão mantida ativamente pelo wrapper de segurança.
* **Status:** **Aprovado**.

#### CT-03: Navegação Principal por Abas sem Perda de Estado (`IndexedStack`)
* **Requisitos Associados:** RF-005 (Navegação Principal).
* **Objetivo:** Garantir que a alternância entre as abas inferiores (Início, Doação, Flash, Pedidos, Perfil) preserve a rolagem, seleções e estados internos.
* **Passos para Execução:**
  1. Na aba Início, rolar a lista de produtos até a metade.
  2. Alternar para a aba "Flash" e em seguida para "Perfil".
  3. Retornar à aba "Início".
* **Resultado Esperado:** A tela Início deve manter exatamente a posição da rolagem anterior, comprovando o uso de pilha indexada (`IndexedStack`).
* **Resultado Obtido:** Estado visual preservado integralmente sem reinicialização das listas.
* **Status:** **Aprovado**.

#### CT-04: Catálogo Dinâmico de Produtos com Cálculo Visual de Desconto
* **Requisitos Associados:** RF-006 (Listar Produtos) e RN-001 (Desconto Automático).
* **Objetivo:** Verificar se a Home carrega os produtos via API com identificação da loja, preço original riscado, preço promocional e percentual de desconto.
* **Passos para Execução:**
  1. Acessar a tela inicial do aplicativo com conexão estável.
  2. Verificar os cards de produtos renderizados.
  3. Conferir a presença de imagem, título, supermercado anunciante e badge de desconto.
* **Resultado Esperado:** Produtos carregados com formatação clara de preços e percentuais condizentes com a proximidade do vencimento.
* **Resultado Obtido:** O catálogo exibiu os itens com etiquetas promocionais precisas e carregamento visual adequado.
* **Status:** **Aprovado**.

#### CT-05: Busca Textual e Filtragem de Produtos em Tempo Real
* **Requisitos Associados:** RF-007 (Buscar Produtos).
* **Objetivo:** Verificar se o campo de pesquisa filtra os itens do catálogo instantaneamente conforme a digitação.
* **Passos para Execução:**
  1. Digitar o nome de um produto específico (ex: "Leite" ou "Queijo") na barra de pesquisa.
  2. Observar a atualização dinâmica da listagem.
  3. Apagar o texto e verificar a restauração do catálogo completo.
* **Resultado Esperado:** Filtragem em tempo real refletindo os termos digitados sem necessidade de recarregar a tela.
* **Resultado Obtido:** A busca respondeu de forma fluida e instantânea.
* **Status:** **Aprovado**.

#### CT-06: Seção Flash para Produtos Críticos com Vencimento $\le 10$ Dias
* **Requisitos Associados:** RF-010 (Aba Flash) e RN-003 (Produtos Flash).
* **Objetivo:** Validar a listagem dedicada a produtos com 10 dias ou menos para o vencimento, ordenados pela maior urgência.
* **Passos para Execução:**
  1. Tocar no ícone "Flash" na barra inferior de navegação.
  2. Verificar os itens listados e seus respectivos dias restantes para expiração.
* **Resultado Esperado:** Apenas produtos com validade $\le 10$ dias exibidos, com sinalização de destaque e priorização dos mais próximos do vencimento.
* **Resultado Obtido:** Aba funcional com apresentação fiel dos itens em faixa vermelha de vencimento.
* **Status:** **Aprovado**.

#### CT-07: Adição ao Carrinho de Compras e Aplicação da Fórmula Progressiva de Desconto
* **Requisitos Associados:** RF-008 (Carrinho de Compras) e RN-001 (Fórmula: `Percentual = (21 - dias) * 2%`).
* **Objetivo:** Verificar a persistência local do carrinho e o cálculo exato do valor total com base no desconto progressivo homologado no Guia de Testes.
* **Passos para Execução:**
  1. Selecionar um produto do catálogo e adicionar 1 unidade ao carrinho.
  2. Acessar o carrinho de compras.
  3. Verificar o percentual de desconto aplicado e o valor unitário final.
* **Resultado Esperado:** O subtotal do carrinho deve refletir rigorosamente a dedução do desconto calculada pela regra de negócio.
* **Resultado Obtido:** Valores calculados com exatidão matemática de acordo com os dias restantes de validade.
* **Status:** **Aprovado**.

#### CT-08: Simulação de Checkout Transparente com Cartão de Teste Mercado Pago
* **Requisitos Associados:** RF-011 (Finalizar Pedido) e Guia de Testes (Seções 4 e 5 - Credenciais de Teste).
* **Objetivo:** Avaliar a integração do checkout com o gateway Mercado Pago em ambiente sandbox utilizando os dados oficiais de teste.
* **Passos para Execução:**
  1. No carrinho de compras, clicar em "Finalizar compra".
  2. Selecionar "Cartão de Crédito".
  3. Informar o cartão Mastercard `5480 8328 0103 3311`, validade `11/30`, CVV `123`, titular `APRO` e CPF `12345678909`.
  4. Confirmar o pagamento.
* **Resultado Esperado:** O gateway deve aprovar a transação em sandbox e gerar o pedido confirmado com sucesso.
* **Resultado Obtido:** Transação aprovada e pedido registrado com código de confirmação.
* **Status:** **Aprovado**.

#### CT-09: Consulta e Rastreamento de Histórico de Pedidos Realizados
* **Requisitos Associados:** RF-012 (Acompanhar Pedidos) e RN-007 (Contador de Itens Únicos).
* **Objetivo:** Verificar a apresentação dos pedidos finalizados na aba "Pedidos", incluindo quantidade de produtos distintos e detalhes da reserva.
* **Passos para Execução:**
  1. Acessar a aba "Pedidos" no menu inferior.
  2. Visualizar a lista de pedidos recentes.
  3. Clicar em "Ver produtos do pedido".
* **Resultado Esperado:** Exibição clara dos itens adquiridos, código de retirada e status atual da compra.
* **Resultado Obtido:** Informações renderizadas de maneira precisa e transparente.
* **Status:** **Aprovado**.

#### CT-10: Suporte a Temas Visuais (Modo Claro, Escuro e Sincronização com o Sistema)
* **Requisitos Associados:** RF-015 (Configurações de Tema) e Guia de Testes (Seção 2 - Tema Sistema).
* **Objetivo:** Verificar se a opção "Sistema" segue dinamicamente as preferências do sistema operacional e se o modo escuro possui legibilidade adequada.
* **Passos para Execução:**
  1. Acessar Perfil > Configurações > Aparência.
  2. Alternar entre Modo Claro, Modo Escuro e Sistema.
* **Resultado Esperado:** Adaptação instantânea das cores de fundo, tipografia e ícones com contraste suficiente.
* **Resultado Obtido:** Transições visuais suaves e contraste consistente em todos os modos.
* **Status:** **Aprovado**.

#### CT-11: Cadastro de Usuário com E-mail de Domínio Inexistente (`@gmaill.com`)
* **Requisitos Associados:** RF-001 (Cadastro de Usuário), RNF-001 (Segurança Cadastral) e RN-010 (Validação de Acesso).
* **Objetivo:** Avaliar se o fluxo de onboarding mobile valida a integridade de sintaxe e domínio dos endereços de e-mail informados, prevenindo contas fantasmas.
* **Passos para Execução:**
  1. Abrir o app mobile na tela "Crie sua conta".
  2. Preencher Nome Completo (`Gustavo doze`), Senha forte (`Teste1*`) e aceitar os termos.
  3. No campo E-mail, digitar um endereço com domínio inválido/typo evidente: `jdhrhenenx@gmaill.com`.
  4. Tocar no botão "Criar conta".
  5. Observar a resposta e o fluxo subsequente.
* **Resultado Esperado:** O sistema deve acusar inconsistência no formato/domínio do e-mail digitado ou alertar para provável erro de digitação (`@gmaill.com` em vez de `@gmail.com`), impedindo a criação da conta e o envio inútil de códigos.
* **Resultado Obtido:** O sistema aceitou o cadastro normalmente e avançou para a tela "Confirme seu e-mail", informando ter enviado um código de 6 dígitos para `jdhrhenenx@gmaill.com`. O usuário ficou preso na tela sem possibilidade de confirmar a conta, consumindo disparos desnecessários na cota de e-mails transacionais.
* **Status:** **Reprovado** (Vinculado ao defeito **DEF-01**).

#### CT-12: Atualização de Telefone sem Máscara de Formatação e Erro 500 no Servidor
* **Requisitos Associados:** RF-013 (Atualizar Dados da Conta / Perfil), RNF-001 (Integridade de Dados) e RNF-004 (Resiliência da API).
* **Objetivo:** Avaliar o comportamento do formulário de perfil ao receber números de telefone sem máscara e com comprimento irregular.
* **Passos para Execução:**
  1. No app autenticado, abrir a aba "Perfil" e tocar em "Dados da conta".
  2. No campo "Telefone" em Informações Pessoais, digitar uma cadeia contínua de 18 dígitos: `629865542285588863`.
  3. Clicar no botão "Salvar alterações".
  4. Observar a resposta visual e a comunicação com o servidor.
* **Resultado Esperado:** O campo de telefone deve aplicar máscara brasileira `(XX) XXXXX-XXXX`, restringir a entrada a no máximo 11 dígitos numéricos e validar os dados antes do envio. Em caso de payload inesperado, o backend deve tratar a requisição de forma amigável com erro 400 (Bad Request).
* **Resultado Obtido:** O campo permitiu a inserção irrestrita de 18 caracteres sem máscara. Ao submeter, o backend sofreu falha interna/estouro de coluna no banco de dados e retornou o banner de erro vermelho: *"Não foi possível salvar: O servidor está indisponível no momento. Tente novamente."*
* **Status:** **Reprovado** (Vinculado ao defeito **DEF-02**).

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Em conformidade rigorosa com a Fase 2 da instrução oficial da 3ª Bateria de Testes, formalizam-se abaixo os defeitos detectados na versão 3.0 do Ivalid:

### Defeito Detectado: DEF-01

* **Título:** Aceite de e-mail com domínio incorreto/inexistente (`@gmaill.com`) no cadastro e bloqueio do usuário na tela de código
* **Caso de Teste Relacionado:** CT-11
* **Requisitos Violados:** RF-001, RNF-001 e RN-010
* **Passos para Reprodução:**
  1. No aplicativo mobile do Ivalid, abrir a tela "Crie sua conta".
  2. Preencher o campo Nome completo com `Gustavo doze`.
  3. No campo E-mail, inserir `jdhrhenenx@gmaill.com` (com dois "ll"s).
  4. Preencher os campos Senha e Confirmar senha com `Teste1*` e marcar o aceite dos Termos de Uso.
  5. Clicar no botão "Criar conta".
  6. Observar o avanço para a tela "Confirme seu e-mail".
* **Resultado Esperado:** O sistema deve validar estritamente o formato e o domínio do e-mail no cliente e no servidor, bloqueando a submissão e exibindo mensagem instrutiva (ex: *"Domínio de e-mail inválido. Você quis dizer @gmail.com?"*).
* **Resultado Obtido:** O aplicativo aceitou o endereço sintaticamente inconsistente e avançou para a tela de confirmação, disparando um código de 6 dígitos para uma caixa postal inexistente. O usuário ficou retido na tela sem ter como receber o código para ativar a conta, além de gerar consumo desnecessário de cota do serviço de e-mails transacionais (Supabase/SMTP).
* **Evidências do Defeito:**
  * `evidencias/DEF01_cadastro_email_invalido_dominio.png`: Formulário de criação de conta preenchido com o domínio `gmaill.com` aceito pelo validador.
  * `evidencias/DEF01_codigo_enviado_email_inexistente.png`: Tela "Confirme seu e-mail" exigindo token enviado para o endereço inexistente.
* **Severidade:** **Média** (Afeta o processo de onboarding e pode gerar registros órfãos ou custos desnecessários com serviços de disparo).
* **Prioridade:** **Alta** (Urgente para a integridade da base de usuários e prevenção de fraudes ou erros acidentais de digitação).
* **Status:** **Aberto**

---

### Defeito Detectado: DEF-02

* **Título:** Ausência de máscara e restrição no campo de telefone gerando erro interno 500 no servidor ao tentar salvar alterações
* **Caso de Teste Relacionado:** CT-12
* **Requisitos Violados:** RF-013, RNF-001 e RNF-004
* **Passos para Reprodução:**
  1. No aplicativo móvel, efetuar login e acessar a aba "Perfil".
  2. Clicar na opção "Dados da conta".
  3. No campo "Telefone" em Informações Pessoais, digitar 18 dígitos contínuos (`629865542285588863`).
  4. Tocar no botão vermelho "Salvar alterações".
  5. Observar o feedback visual no rodapé da aplicação.
* **Resultado Esperado:** O formulário deve formatar a entrada com máscara telefônica nacional `(XX) XXXXX-XXXX`, impedir a digitação de mais de 11 números e validar os dados antes do disparo HTTP. Caso receba dados anômalos, o backend deve tratá-los graciosamente sem causar interrupção do serviço ou mensagens genéricas de indisponibilidade.
* **Resultado Obtido:** O aplicativo permitiu a digitação livre de 18 caracteres sem máscara. Ao tentar persistir os dados, o servidor falhou internamente (erro 500 por estouro de tamanho de coluna ou ausência de sanitização) e exibiu o alerta de erro: *"Não foi possível salvar: O servidor está indisponível no momento. Tente novamente."*
* **Evidência do Defeito:**
  * `evidencias/DEF02_erro_servidor_atualizar_telefone.png`: Tela Dados da Conta com campo de telefone contendo 18 dígitos e banner de falha de comunicação do servidor.
* **Severidade:** **Alta** (Quebra de integridade na comunicação cliente-servidor que impede o usuário de manter seus dados atualizados).
* **Prioridade:** **Alta** (Requer implementação imediata de máscara no Flutter e sanitização/tratamento no endpoint de perfil da API).
* **Status:** **Aberto**

---

## 4. INDICADORES DE QUALIDADE E CONFORMIDADE (ISTQB & ISO/IEC 25010)

### 4.1 Métricas de Execução da 3ª Bateria
* **Total de Casos de Teste Mapeados e Executados:** 12
* **Casos de Teste Aprovados:** 10 (83,33%)
* **Casos de Teste Reprovados:** 2 (16,67%)
* **Casos de Teste Bloqueados:** 0 (0,00%)
* **Total de Defeitos Críticos Registrados:** 2 (DEF-01 e DEF-02)

### 4.2 Análise Comparativa de Evolução (v2.0 vs v3.0)
| Critério / Aspecto Avaliado | 2ª Bateria (v2.0) | 3ª Bateria (v3.0) | Variação / Parecer |
| :--- | :---: | :---: | :--- |
| **Taxa de Sucesso dos Testes** | 33,3% (1 de 3) | **83,3% (10 de 12)** | **Evolução de +50,0 pontos percentuais** |
| **Política de Senhas Fortes** | Reprovado (Senha "123456") | **Aprovado ($\ge 7$ chars)** | Resolvido conforme diretriz da ERS v1.4 |
| **Estabilidade da Navegação** | Parcial | **Total (`IndexedStack`)** | Preservação impecável de estados |
| **Fluxo Financeiro / Sandbox** | Básico | **Completo (Mercado Pago)** | Integração transparente homologada |
| **Validação Cadastral & Onboarding** | Vulnerável | **Reprovado (DEF-01 / DEF-02)** | Necessita de máscaras e filtros de domínio |

### 4.3 Parecer Técnico e Recomendações Finais
A versão 3.0 do sistema **Ivalid** demonstrou um salto expressivo de maturidade arquitetural e robustez operacional em relação às versões anteriores. Destacam-se positivamente a implementação da nova política de senhas fortes, o cálculo dinâmico e preciso dos descontos pelo algoritmo de validade `(21 - dias) * 2%`, a integração com o sandbox do Mercado Pago e o refinamento visual da interface com suporte a múltiplos temas.

Para que a solução alcance a certificação plena de prontidão para produção, recomenda-se à equipe de engenharia:
1. **Frontend Flutter:** Adicionar o pacote `mask_text_input_formatter` no campo de Telefone (formato `(##) #####-####`) com `maxLength: 15`, além de validador de domínio para e-mails comuns no formulário de cadastro.
2. **Backend / API:** Implementar middleware de validação de payload (ex: Zod, Joi ou express-validator) para garantir que campos com estouro de tamanho retornem `400 Bad Request` em vez de derrubarem a requisição com erro `500 Internal Server Error`.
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
    normal_style.font.size = Pt(10.5)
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
    run_sub = p_sub.add_run("3ª Bateria de Testes: Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)\nVersão 3.0 — Avaliação e Homologação do Sistema Ivalid")
    run_sub.font.size = Pt(12)
    run_sub.font.bold = True
    run_sub.font.color.rgb = RGBColor(0x05, 0x96, 0x69) # Emerald 600

    # Tabela de Metadados
    meta_table = doc.add_table(rows=6, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Sistema Avaliado:", "Ivalid — Um Aplicativo para Combate ao Desperdício de Alimentos"),
        ("Versão Homologada:", "3.0 (Aplicativo Mobile Flutter / Android e Painel Web)"),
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
        set_cell_margins(c0, 60, 60, 100, 100)
        set_cell_margins(c1, 60, 60, 100, 100)
    
    doc.add_paragraph()

    # 1. APRESENTAÇÃO E OBJETIVOS
    h1 = doc.add_paragraph()
    r = h1.add_run("1. APRESENTAÇÃO E OBJETIVOS")
    r.font.size = Pt(14)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x06, 0x5F, 0x46)

    doc.add_paragraph(
        "Este documento formaliza a execução e os resultados obtidos na 3ª Bateria de Testes de Software do sistema Ivalid (Versão 3.0), atendendo com rigor metodológico aos padrões estabelecidos para o Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos) da disciplina de PDS."
    )
    doc.add_paragraph(
        "O escopo desta rodada contemplou a verificação do reteste dos apontamentos da 2ª bateria (especialmente a nova política de senhas fortes atualizada na ERS v1.4 e no Guia de Testes), além da avaliação aprofundada dos requisitos funcionais (RF-001 a RF-018), requisitos não funcionais (RNF-001 a RNF-006) e regras contratuais de negócio (RN-001 a RN-018), incluindo o catálogo dinâmico, aba Flash de perecíveis críticos, algoritmo de desconto progressivo e integração do checkout em sandbox com o gateway Mercado Pago."
    )

    # 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO
    h2 = doc.add_paragraph()
    r = h2.add_run("2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES")
    r.font.size = Pt(14)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x06, 0x5F, 0x46)

    doc.add_paragraph("Abaixo apresenta-se o quadro consolidado dos 12 casos de teste executados na versão 3.0:")

    # Tabela Resumo do Bloco 3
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
        set_cell_background(cell, "065F46")
        set_cell_margins(cell, 80, 80, 80, 80)

    rows_data = [
        ("CT-01", "RNF-001", "Reteste de Política de Senhas Fortes no Cadastro Mobile (>= 7 chars)", "Aprovado", "Resolvido"),
        ("CT-02", "RF-002", "Autenticação via Supabase Auth e Persistência de Sessão", "Aprovado", "—"),
        ("CT-03", "RF-005", "Navegação Principal por Abas sem Perda de Estado (IndexedStack)", "Aprovado", "—"),
        ("CT-04", "RF-006", "Catálogo Dinâmico de Produtos com Cálculo Visual de Desconto", "Aprovado", "—"),
        ("CT-05", "RF-007", "Busca Textual e Filtragem de Produtos em Tempo Real", "Aprovado", "—"),
        ("CT-06", "RF-010", "Seção Flash para Produtos Críticos com Vencimento <= 10 Dias", "Aprovado", "—"),
        ("CT-07", "RF-008", "Adição ao Carrinho de Compras e Fórmula Progressiva de Desconto", "Aprovado", "—"),
        ("CT-08", "RF-011", "Simulação de Checkout Transparente com Cartão de Teste Mercado Pago", "Aprovado", "—"),
        ("CT-09", "RF-012", "Consulta e Rastreamento de Histórico de Pedidos Realizados", "Aprovado", "—"),
        ("CT-10", "RF-015", "Suporte a Temas Visuais (Modo Claro, Escuro e Sincronização Sistema)", "Aprovado", "—"),
        ("CT-11", "RF-001", "Cadastro de Usuário com E-mail de Domínio Inexistente (@gmaill.com)", "Reprovado", "DEF-01"),
        ("CT-12", "RF-013", "Atualização de Telefone sem Máscara de Formatação e Erro 500 no Servidor", "Reprovado", "DEF-02")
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
            elif j == 4 and val in ["DEF-01", "DEF-02"]:
                run.bold = True
                run.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)
            elif i % 2 == 1:
                set_cell_background(cell, "F9FAFB")
            set_cell_margins(cell, 60, 60, 80, 80)

    doc.add_paragraph()

    # 3. BLOCO 4: REGISTRO DE DEFEITOS
    h3 = doc.add_paragraph()
    r = h3.add_run("3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS")
    r.font.size = Pt(14)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x06, 0x5F, 0x46)

    defects = [
        {
            "id": "DEF-01",
            "title": "Aceite de e-mail com domínio inexistente (@gmaill.com) e bloqueio do usuário na confirmação",
            "ct": "CT-11",
            "req": "RF-001, RNF-001 e RN-010",
            "steps": [
                "No aplicativo mobile do Ivalid, abrir a tela 'Crie sua conta'.",
                "Preencher o campo Nome completo com 'Gustavo doze'.",
                "No campo E-mail, inserir 'jdhrhenenx@gmaill.com' (domínio com erro sintático/dois 'll').",
                "Preencher os campos Senha e Confirmar senha com 'Teste1*' e aceitar os Termos de Uso.",
                "Clicar no botão 'Criar conta'.",
                "Observar a transição de tela para 'Confirme seu e-mail'."
            ],
            "expected": "O sistema deve validar estritamente o formato e o domínio do e-mail no cliente e no backend, rejeitando domínios inexistentes ou sugerindo a correção (ex: '@gmail.com'), impedindo o cadastro indevido e o disparo de códigos para endereços fantasmas.",
            "obtained": "O sistema permitiu a submissão e avançou para a tela de confirmação de código de 6 dígitos ('Enviamos um código de 6 dígitos para jdhrhenenx@gmaill.com'). O usuário ficou impossibilitado de concluir o onboarding e o servidor disparou requisição inútil na cota de e-mails transacionais.",
            "severity": "Média",
            "priority": "Alta",
            "status": "Aberto",
            "evidences": [
                ("DEF01_cadastro_email_invalido_dominio.png", "Figura 1: Formulário mobile com domínio de e-mail inválido (@gmaill.com) aceito no cadastro."),
                ("DEF01_codigo_enviado_email_inexistente.png", "Figura 2: Tela de confirmação com código de 6 dígitos enviado para endereço inexistente.")
            ]
        },
        {
            "id": "DEF-02",
            "title": "Ausência de máscara e restrição no campo de telefone gerando erro 500 no servidor",
            "ct": "CT-12",
            "req": "RF-013, RNF-001 e RNF-004",
            "steps": [
                "Efetuar login no aplicativo e navegar até a aba 'Perfil'.",
                "Selecionar a opção 'Dados da conta'.",
                "No campo 'Telefone' em Informações Pessoais, digitar 18 dígitos contínuos ('629865542285588863').",
                "Tocar no botão vermelho 'Salvar alterações'.",
                "Observar a mensagem de erro retornada no rodapé."
            ],
            "expected": "O campo deve aplicar máscara de formatação brasileira '(XX) XXXXX-XXXX', restringir a entrada a 11 dígitos numéricos e validar antes do envio. Caso receba payload fora do padrão, a API deve tratar como erro 400 (Bad Request) com mensagem orientativa amigável.",
            "obtained": "O aplicativo permitiu a digitação livre de 18 números. Ao submeter, o backend sofreu falha interna/estouro de coluna no banco de dados e exibiu o alerta de erro: 'Não foi possível salvar: O servidor está indisponível no momento. Tente novamente.'",
            "severity": "Alta",
            "priority": "Alta",
            "status": "Aberto",
            "evidences": [
                ("DEF02_erro_servidor_atualizar_telefone.png", "Figura 3: Campo Telefone com 18 dígitos e banner de falha de comunicação do servidor.")
            ]
        }
    ]

    for d in defects:
        hd = doc.add_paragraph()
        run_d = hd.add_run(f"Defeito Detectado: {d['id']} — {d['title']}")
        run_d.font.size = Pt(12)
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
            set_cell_margins(c0, 50, 50, 80, 80)
            set_cell_margins(c1, 50, 50, 80, 80)

        p_steps = doc.add_paragraph()
        p_steps.add_run("Passos para Reprodução:").bold = True
        for idx_s, st in enumerate(d['steps'], 1):
            doc.add_paragraph(f"{idx_s}. {st}", style='List Number')

        for img_name, caption in d['evidences']:
            img_path = os.path.join(EVIDENCIAS_DIR, img_name)
            if os.path.exists(img_path):
                p_img = doc.add_paragraph()
                p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                doc.add_picture(img_path, width=Inches(3.2))
                p_cap = doc.add_paragraph()
                p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                rcap = p_cap.add_run(caption)
                rcap.font.size = Pt(9)
                rcap.font.italic = True
                rcap.font.color.rgb = RGBColor(0x4B, 0x55, 0x63)
        doc.add_paragraph()

    # 4. INDICADORES DE QUALIDADE
    h4 = doc.add_paragraph()
    r = h4.add_run("4. INDICADORES DE QUALIDADE E CONFORMIDADE (ISTQB & ISO/IEC 25010)")
    r.font.size = Pt(14)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x06, 0x5F, 0x46)

    doc.add_paragraph(
        "A 3ª Bateria de Testes do Ivalid totalizou 12 casos de teste formais, registrando 10 aprovações (83,33%) e 2 reprovações (16,67%). Constatou-se uma evolução substancial de qualidade em comparação com a 2ª bateria (que apresentara taxa de aprovação de 33,3%), destacando-se a resolução da política de senhas fortes e a fluidez do checkout integrado em sandbox."
    )
    doc.add_paragraph(
        "Recomenda-se para a versão 3.1 a introdução de máscara de entrada e limite de tamanho no campo de telefone no app Flutter, associada à sanitização de schemas e validação estrita de domínios no backend."
    )

    doc.save(DOCX_PATH)
    print(f"Generated {DOCX_PATH}")

def create_pdf():
    img_def1_1 = img_to_b64("DEF01_cadastro_email_invalido_dominio.png")
    img_def1_2 = img_to_b64("DEF01_codigo_enviado_email_inexistente.png")
    img_def2 = img_to_b64("DEF02_erro_servidor_atualizar_telefone.png")

    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>3ª Bateria de Testes — Ivalid v3.0</title>
    <style>
        @page {{
            size: A4;
            margin: 12mm 14mm 14mm 14mm;
            @top-right {{
                content: "3ª Bateria de Testes — Ivalid v3.0";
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
            line-height: 1.4;
            font-size: 9pt;
        }}

        .header-container {{
            text-align: center;
            border-bottom: 2.5px solid #059669;
            padding-bottom: 5px;
            margin-bottom: 8px;
        }}

        .main-title {{
            font-size: 16pt;
            font-weight: 800;
            color: #065f46;
            margin: 0 0 3px 0;
            letter-spacing: -0.5px;
        }}

        .sub-title {{
            font-size: 9.5pt;
            font-weight: 600;
            color: #059669;
            margin: 0;
            line-height: 1.3;
        }}

        .meta-table {{
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 8px;
            border: 1px solid #e2e8f0;
            border-radius: 4px;
            overflow: hidden;
        }}

        .meta-table td {{
            padding: 3px 8px;
            font-size: 8.2pt;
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
            font-size: 11.5pt;
            font-weight: 700;
            color: #065f46;
            border-left: 4px solid #059669;
            padding-left: 8px;
            margin-top: 8px;
            margin-bottom: 5px;
            page-break-after: avoid;
        }}

        h3 {{
            font-size: 10pt;
            font-weight: 700;
            color: #991b1b;
            margin-top: 6px;
            margin-bottom: 5px;
            page-break-after: avoid;
        }}

        p {{
            margin: 0 0 5px 0;
            text-align: justify;
        }}

        .data-table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 6px;
            margin-bottom: 8px;
            font-size: 8pt;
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
            padding: 4px 6px;
            border: 1px solid #065f46;
            font-size: 8pt;
        }}

        .data-table td {{
            padding: 3px 6px;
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
            padding: 1px 6px;
            border-radius: 4px;
            font-size: 7.5pt;
            text-align: center;
        }}

        .badge-reprovado {{
            display: inline-block;
            background-color: #fee2e2;
            color: #991b1b;
            font-weight: bold;
            padding: 1px 6px;
            border-radius: 4px;
            font-size: 7.5pt;
            text-align: center;
        }}

        .defect-box {{
            border: 1.5px solid #fca5a5;
            background-color: #fffafb;
            border-radius: 6px;
            padding: 8px 10px;
            margin-bottom: 10px;
            page-break-inside: avoid;
        }}

        .defect-meta-table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 4px;
            margin-bottom: 6px;
            font-size: 8.2pt;
        }}

        .defect-meta-table td {{
            padding: 3px 6px;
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
            margin: 3px 0 6px 14px;
            padding-left: 0;
            font-size: 8.2pt;
        }}

        li {{
            margin-bottom: 2px;
        }}

        .evidence-table {{
            width: 100%;
            border-collapse: collapse;
            border: none;
            margin-top: 6px;
            margin-bottom: 2px;
        }}

        .evidence-table td {{
            border: none;
            padding: 2px 6px;
            text-align: center;
            vertical-align: top;
        }}

        .evidence-img {{
            max-height: 240px;
            width: auto;
            border: 1px solid #cbd5e1;
            border-radius: 4px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.12);
        }}

        .evidence-img-large {{
            max-height: 250px;
            width: auto;
            border: 1px solid #cbd5e1;
            border-radius: 4px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.12);
        }}

        .caption {{
            font-size: 7.8pt;
            color: #475569;
            font-style: italic;
            margin-top: 3px;
            line-height: 1.25;
        }}

        .metrics-card {{
            display: flex;
            gap: 10px;
            margin: 10px 0 12px 0;
        }}

        .metric-item {{
            flex: 1;
            background-color: #f8fafc;
            border: 1px solid #e2e8f0;
            border-top: 3px solid #059669;
            border-radius: 4px;
            padding: 8px;
            text-align: center;
        }}

        .metric-num {{
            font-size: 15pt;
            font-weight: 800;
            color: #065f46;
            margin-bottom: 2px;
        }}

        .metric-label {{
            font-size: 7.5pt;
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
        <div class="sub-title">3ª Bateria de Testes: Bloco 3 (Especificação e Execução) e Bloco 4 (Registro de Defeitos)<br>Versão 3.0 — Avaliação e Homologação do Sistema Ivalid</div>
    </div>

    <table class="meta-table">
        <tr>
            <td class="meta-label">Sistema Avaliado:</td>
            <td class="meta-val"><strong>Ivalid</strong> — Um Aplicativo para Combate ao Desperdício de Alimentos</td>
        </tr>
        <tr>
            <td class="meta-label">Versão Homologada:</td>
            <td class="meta-val">3.0 (Aplicativo Mobile Flutter / Android e Painel Web)</td>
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
        Este documento formaliza a execução e os resultados da <strong>3ª Bateria de Testes de Software do sistema Ivalid (Versão 3.0)</strong>, em estrita conformidade com as orientações pedagógicas para o <strong>Bloco 3 (Especificação e Execução de Testes)</strong> e o <strong>Bloco 4 (Registro e Classificação de Defeitos)</strong> da disciplina de PDS.
    </p>
    <p>
        O objetivo desta avaliação consistiu em homologar as correções e atualizações normativas introduzidas pelos autores na <strong>ERS v1.4</strong> e no <strong>Guia de Apoio aos Testes</strong> (como a nova política de senhas com &ge; 7 caracteres alfanuméricos e o tratamento das limitações da API hospedada no Render), além de submeter a aplicação a testes rigorosos em seus fluxos vitais: catálogo de produtos, seção Flash com itens de vencimento iminente (&le; 10 dias), cálculo de desconto dinâmico `(21 - dias) * 2%`, checkout em ambiente sandbox integrado ao Mercado Pago e persistência de dados.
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
                <td style="text-align: center;">RNF-001</td>
                <td>Reteste de Política de Senhas Fortes no Cadastro Mobile (&ge; 7 caracteres)</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">Resolvido</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-02</strong></td>
                <td style="text-align: center;">RF-002</td>
                <td>Autenticação via Supabase Auth e Persistência de Sessão do Usuário</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-03</strong></td>
                <td style="text-align: center;">RF-005</td>
                <td>Navegação Principal por Abas sem Perda de Estado (IndexedStack)</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-04</strong></td>
                <td style="text-align: center;">RF-006</td>
                <td>Catálogo Dinâmico de Produtos com Cálculo Visual de Desconto</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-05</strong></td>
                <td style="text-align: center;">RF-007</td>
                <td>Busca Textual e Filtragem de Produtos em Tempo Real</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-06</strong></td>
                <td style="text-align: center;">RF-010</td>
                <td>Seção Flash para Produtos Críticos com Vencimento &le; 10 Dias</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-07</strong></td>
                <td style="text-align: center;">RF-008</td>
                <td>Adição ao Carrinho de Compras e Aplicação da Fórmula Progressiva de Desconto</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-08</strong></td>
                <td style="text-align: center;">RF-011</td>
                <td>Simulação de Checkout Transparente com Cartão de Teste Mercado Pago</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-09</strong></td>
                <td style="text-align: center;">RF-012</td>
                <td>Consulta e Rastreamento de Histórico de Pedidos Realizados</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-10</strong></td>
                <td style="text-align: center;">RF-015</td>
                <td>Suporte a Temas Visuais (Modo Claro, Escuro e Sincronização com o Sistema)</td>
                <td style="text-align: center;"><span class="badge-aprovado">Aprovado</span></td>
                <td style="text-align: center;">—</td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-11</strong></td>
                <td style="text-align: center;">RF-001</td>
                <td>Cadastro de Usuário com E-mail de Domínio Inexistente (@gmaill.com)</td>
                <td style="text-align: center;"><span class="badge-reprovado">Reprovado</span></td>
                <td style="text-align: center;"><strong>DEF-01</strong></td>
            </tr>
            <tr>
                <td style="text-align: center;"><strong>CT-12</strong></td>
                <td style="text-align: center;">RF-013</td>
                <td>Atualização de Telefone sem Máscara de Formatação e Erro 500 no Servidor</td>
                <td style="text-align: center;"><span class="badge-reprovado">Reprovado</span></td>
                <td style="text-align: center;"><strong>DEF-02</strong></td>
            </tr>
        </tbody>
    </table>

    <div class="page-break"></div>

    <h2>3. Bloco 4: Registro e Classificação de Defeitos</h2>
    <p>A seguir, formalizam-se os 2 defeitos detectados e comprovados visualmente na versão 3.0:</p>

    <!-- DEF-01 -->
    <div class="defect-box">
        <h3>Defeito Detectado: DEF-01 — Aceite de e-mail com domínio incorreto/inexistente (@gmaill.com) no cadastro e bloqueio do usuário na confirmação</h3>
        <table class="defect-meta-table">
            <tr>
                <td class="defect-meta-label">Caso de Teste:</td>
                <td class="defect-meta-val">CT-11 (Cadastro de Usuário com E-mail de Domínio Inexistente)</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Requisitos Violados:</td>
                <td class="defect-meta-val">RF-001 (Cadastro de usuário), RNF-001 (Segurança Cadastral) e RN-010 (Acesso Seguro)</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Severidade Técnica:</td>
                <td class="defect-meta-val"><strong style="color: #b45309;">Média</strong> — Bloqueia a conclusão do onboarding e gera poluição cadastral.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Prioridade de Correção:</td>
                <td class="defect-meta-val"><strong style="color: #b91c1c;">Alta</strong> — Risco de frustração no primeiro contato do usuário com a plataforma.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Status do Defeito:</td>
                <td class="defect-meta-val"><strong style="color: #b91c1c;">Aberto</strong></td>
            </tr>
            <tr>
                <td class="defect-meta-label">Resultado Esperado:</td>
                <td class="defect-meta-val">O formulário deve realizar validação estrita do formato e do domínio do e-mail, alertando o usuário sobre possíveis erros de digitação (ex: sugerir <em>@gmail.com</em> em vez de <em>@gmaill.com</em>) e impedindo o envio inútil de códigos de ativação para endereços inacessíveis.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Resultado Obtido:</td>
                <td class="defect-meta-val">O sistema permitiu submeter o e-mail sintaticamente inválido e avançou para a tela de confirmação de código de 6 dígitos. O usuário ficou retido sem receber o código e consumiu disparo na cota transacional do serviço de SMTP/Supabase Auth.</td>
            </tr>
        </table>

        <p style="font-weight: bold; margin-top: 5px; margin-bottom: 2px;">Passos para Reprodução:</p>
        <ol>
            <li>No aplicativo mobile do Ivalid, abrir a tela "Crie sua conta".</li>
            <li>Preencher o campo Nome completo com "Gustavo doze".</li>
            <li>No campo E-mail, inserir "jdhrhenenx@gmaill.com" (domínio com erro evidente de digitação).</li>
            <li>Preencher os campos Senha e Confirmar senha com "Teste1*" e marcar o aceite dos Termos de Uso.</li>
            <li>Clicar no botão "Criar conta".</li>
            <li>Observar a transição indevida para a tela "Confirme seu e-mail" aguardando código de 6 dígitos.</li>
        </ol>

        <table class="evidence-table">
            <tr>
                <td style="width: 50%;">
                    <img src="{img_def1_1}" class="evidence-img" alt="Cadastro aceitando gmaill.com">
                    <div class="caption">Figura 1: Formulário mobile com domínio inválido (@gmaill.com) aceito no cadastro.</div>
                </td>
                <td style="width: 50%;">
                    <img src="{img_def1_2}" class="evidence-img" alt="Tela de confirmação de código">
                    <div class="caption">Figura 2: Tela "Confirme seu e-mail" com código enviado para caixa postal inacessível.</div>
                </td>
            </tr>
        </table>
    </div>

    <div class="page-break"></div>

    <!-- DEF-02 -->
    <div class="defect-box">
        <h3>Defeito Detectado: DEF-02 — Ausência de máscara e restrição no campo de telefone gerando erro interno 500 no servidor</h3>
        <table class="defect-meta-table">
            <tr>
                <td class="defect-meta-label">Caso de Teste:</td>
                <td class="defect-meta-val">CT-12 (Atualização de Telefone sem Máscara e Erro no Servidor)</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Requisitos Violados:</td>
                <td class="defect-meta-val">RF-013 (Atualizar dados da conta / Perfil), RNF-001 (Integridade) e RNF-004 (Resiliência da API)</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Severidade Técnica:</td>
                <td class="defect-meta-val"><strong style="color: #b91c1c;">Alta</strong> — Quebra da comunicação cliente-servidor e falha não tratada de backend.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Prioridade de Correção:</td>
                <td class="defect-meta-val"><strong style="color: #b91c1c;">Alta</strong> — Impede a persistência e atualização correta do perfil do usuário.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Status do Defeito:</td>
                <td class="defect-meta-val"><strong style="color: #b91c1c;">Aberto</strong></td>
            </tr>
            <tr>
                <td class="defect-meta-label">Resultado Esperado:</td>
                <td class="defect-meta-val">O campo Telefone deve aplicar máscara nacional <em>(XX) XXXXX-XXXX</em>, limitar estritamente a entrada a 11 dígitos numéricos e validar antes do envio. Em caso de dados inconsistentes, o backend deve responder com HTTP 400 (Bad Request) orientando o usuário.</td>
            </tr>
            <tr>
                <td class="defect-meta-label">Resultado Obtido:</td>
                <td class="defect-meta-val">O aplicativo permitiu digitar 18 caracteres numéricos contínuos sem máscara. Ao submeter, o backend sofreu estouro de coluna/exceção interna e exibiu no rodapé: <em>"Não foi possível salvar: O servidor está indisponível no momento. Tente novamente."</em></td>
            </tr>
        </table>

        <p style="font-weight: bold; margin-top: 5px; margin-bottom: 2px;">Passos para Reprodução:</p>
        <ol>
            <li>Efetuar login no aplicativo e navegar até a aba "Perfil".</li>
            <li>Selecionar a opção "Dados da conta".</li>
            <li>No campo "Telefone" em Informações Pessoais, digitar 18 dígitos contínuos ("629865542285588863").</li>
            <li>Tocar no botão vermelho "Salvar alterações".</li>
            <li>Observar o banner de erro retornado no rodapé da interface.</li>
        </ol>

        <div style="text-align: center; margin: 8px 0 4px 0;">
            <img src="{img_def2}" class="evidence-img-large" alt="Erro 500 no telefone">
            <div class="caption">Figura 3: Campo Telefone preenchido com 18 dígitos e exibição do banner vermelho de erro no servidor.</div>
        </div>
    </div>

    <div class="page-break"></div>

    <h2>4. Indicadores de Qualidade e Conformidade (ISTQB & ISO/IEC 25010)</h2>

    <div class="metrics-card">
        <div class="metric-item">
            <div class="metric-num">12</div>
            <div class="metric-label">Cenários Executados</div>
        </div>
        <div class="metric-item">
            <div class="metric-num" style="color: #059669;">10</div>
            <div class="metric-label">Aprovados (83,3%)</div>
        </div>
        <div class="metric-item">
            <div class="metric-num" style="color: #dc2626;">2</div>
            <div class="metric-label">Reprovados (16,7%)</div>
        </div>
        <div class="metric-item">
            <div class="metric-num" style="color: #2563eb;">0</div>
            <div class="metric-label">Bloqueados (0%)</div>
        </div>
    </div>

    <p>
        A aplicação dos preceitos do modelo de qualidade <strong>ISO/IEC 25010</strong> permitiu mapear o grau de conformidade técnica do Ivalid em sua versão 3.0:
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
                <td style="text-align: center;"><span class="badge-aprovado">Excelente</span></td>
                <td>Catálogo dinâmico, seção Flash, cálculo matemático progressivo de descontos e fluxo de checkout em sandbox funcionam em perfeita consonância com a ERS v1.4.</td>
            </tr>
            <tr>
                <td><strong>Segurança & Integridade</strong></td>
                <td style="text-align: center;"><span class="badge-reprovado">Atenção</span></td>
                <td>A nova política de senhas fortes (&ge; 7 caracteres alfanuméricos) foi homologada com êxito. Entretanto, a aceitação de e-mails de domínio incorreto (DEF-01) fragiliza a proteção cadastral.</td>
            </tr>
            <tr>
                <td><strong>Robustez & Tolerância a Falhas</strong></td>
                <td style="text-align: center;"><span class="badge-reprovado">Atenção</span></td>
                <td>A API demonstrou vulnerabilidade a payloads anômalos no campo de telefone (DEF-02), retornando erro de servidor em vez de validação amigável de entrada.</td>
            </tr>
            <tr>
                <td><strong>Usabilidade & Estética</strong></td>
                <td style="text-align: center;"><span class="badge-aprovado">Excelente</span></td>
                <td>A interface mobile em Flutter oferece navegação suave sem perda de estado (`IndexedStack`), feedback visual imediato e suporte coerente aos temas Claro, Escuro e Sistema.</td>
            </tr>
        </tbody>
    </table>

    <h2>5. Conclusão e Parecer Técnico</h2>
    <p>
        A <strong>3ª Bateria de Testes de Software do sistema Ivalid</strong> comprovou um avanço expressivo de maturidade da equipe de desenvolvimento. A taxa de aprovação saltou de <strong>33,3% na versão 2.0</strong> para <strong>83,3% na versão 3.0</strong>, demonstrando zelo no tratamento das regras de negócio, na implementação do checkout transparente e na conformidade com os novos requisitos de segurança de senhas.
    </p>
    <p>
        Os dois defeitos documentados (DEF-01 e DEF-02) possuem natureza corretiva pontual e concentram-se no fechamento de brechas de validação na camada de apresentação (Flutter) e na sanitização de dados no backend. Uma vez implementadas as máscaras de entrada e os filtros de domínio, o Ivalid estará plenamente apto para homologação final e entrada em ambiente produtivo.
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
