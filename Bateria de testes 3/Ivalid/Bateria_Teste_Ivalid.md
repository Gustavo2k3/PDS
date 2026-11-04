# Bateria de Testes de Software — PDS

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
