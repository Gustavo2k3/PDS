# Bateria de Testes de Software — PDS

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
