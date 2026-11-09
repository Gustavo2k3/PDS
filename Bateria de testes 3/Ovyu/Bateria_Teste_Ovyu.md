# Bateria de Testes de Software — PDS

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
- Aplicar validação com expressão regular obrigando o uso de caracteres especiais no ViewModel de cadastro: `^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$`.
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
