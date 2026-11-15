# Relatório de Testes de Software — 4ª Bateria (v4.0)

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
