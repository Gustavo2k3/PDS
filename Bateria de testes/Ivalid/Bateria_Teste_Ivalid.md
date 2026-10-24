# Bateria de Testes de Software - PDS

**Projeto Avaliado:** Ivalid: Um Aplicativo para Combate ao Desperdício de Alimentos  
**Versão:** 1.0  
**Data de Execução:** 22/10/2026  
**Autores do Sistema Avaliado:** Maria Eduarda Silva Viana, Lucas Freitas, David Oliveira Silva e Ricardo Gabriel  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Documento de Requisitos de Referência:** [Ivalid_Um_Aplicativo_para_Combate_ao_Desperdicio_de_Alimentos_ERS.pdf](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Ivalid/Ivalid_Um_Aplicativo_para_Combate_ao_Desperdicio_de_Alimentos_ERS.pdf)  

---

## 1. APRESENTAÇÃO E OBJETIVO

Este documento formaliza a execução da **1ª Bateria de Testes de Software do sistema Ivalid (PDS de Terceiros)**, realizada no aplicativo móvel oficial Android (`app-debug.apk`), em conformidade com as orientações do arquivo [instrução.md](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/instru%C3%A7%C3%A3o.md).

A avaliação contemplou a verificação do fluxo essencial de autenticação/catálogo e a averiguação técnica de segurança e de arquitetura de navegação de interface, com os defeitos encontrados devidamente catalogados no Bloco 4.

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES

### 2.1 Resumo Geral da Execução

| ID do Teste | Requisito / Regra | Título do Cenário | Status Final |
| :--- | :--- | :--- | :---: |
| **CT-01** | RF-001, RF-002, RF-006 | Cadastro, Autenticação e Carga do Catálogo na Tela Inicial | **Aprovado** |
| **CT-02** | RF-001, RNF-001, RN-010 | Política de Complexidade de Senhas no Formulário de Cadastro | **Reprovado** |
| **CT-03** | RF-005, RF-013, RF-014 | Conformidade da Barra de Navegação Inferior com os Módulos do Sistema | **Reprovado** |

---

### 2.2 Detalhamento dos Casos de Teste

#### Caso de Teste 01: Cadastro, Autenticação e Carga do Catálogo na Tela Inicial

**Identificador:** CT-01  
**Requisitos Associados:** [RF-001](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Ivalid/Ivalid_Um_Aplicativo_para_Combate_ao_Desperdicio_de_Alimentos_ERS.pdf) (Cadastro de usuário), [RF-002](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Ivalid/Ivalid_Um_Aplicativo_para_Combate_ao_Desperdicio_de_Alimentos_ERS.pdf) (Autenticação) e [RF-006](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Ivalid/Ivalid_Um_Aplicativo_para_Combate_ao_Desperdicio_de_Alimentos_ERS.pdf) (Listar produtos no Início)  
**Objetivo:** Verificar se o aplicativo permite o registro de um novo consumidor com dados válidos, efetua a autenticação pelo Firebase Auth e carrega com sucesso a tela Home com o catálogo de ofertas e categorias.  

**Pré-condições:**  
1. Aplicativo Ivalid instalado e em execução no dispositivo Android.  
2. Dispositivo com conexão estável à internet para acesso aos serviços do Firebase.  
3. Usuário na tela inicial deslogado.  

**Dados de Entrada:**  
- Nome completo: `Gustavo Sousa`  
- E-mail: `gustavosousa@gmail.com`  
- Senha: `123456`  
- Confirmar senha: `123456`  
- Termos de Uso e Privacidade: Marcado (Aceite confirmado)  

**Passos para Execução:**  
1. Abrir o aplicativo Ivalid no celular.  
2. Na tela de login, tocar na opção para criar uma nova conta ("Crie sua conta").  
3. Preencher os campos Nome completo, E-mail, Senha e Confirmação de senha com os dados acima.  
4. Marcar a caixa de seleção de aceite dos Termos de Uso e Política de Privacidade.  
5. Tocar no botão vermelho "Criar conta".  
6. Observar o processamento da criação e a transição para a tela principal (Início).  

**Resultado Esperado:**  
- A conta deve ser criada no Firebase Authentication e os dados do usuário gravados no Firestore.  
- O aplicativo deve redirecionar o usuário automaticamente para a tela "Início".  
- A tela Início deve saudar o usuário pelo nome ("Gustavo"), exibir a barra de busca, os chips de categorias (Tudo, Enlatados, Padaria, Frios) e os cards de produtos com desconto e tempo de validade (ex: Pão Francês 500g e Milho Cozido 200g).  

**Resultado Obtido:**  
- O cadastro foi executado com sucesso e a área logada carregou instantaneamente, exibindo no cabeçalho a saudação "Gustavo - Ofertas perto de você" e os produtos com seus respectivos descontos e prazos de vencimento.  

**Evidências de Execução:**  
- Formulário de cadastro preenchido: [evidencias/CT01_cadastro_sucesso.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Ivalid/evidencias/CT01_cadastro_sucesso.png)  
  ![Cadastro Ivalid](evidencias/CT01_cadastro_sucesso.png)  
- Tela Início carregada após autenticação: [evidencias/CT01_home_logado.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Ivalid/evidencias/CT01_home_logado.png)  
  ![Home Ivalid](evidencias/CT01_home_logado.png)  

**Status:** Aprovado  

---

#### Caso de Teste 02: Política de Complexidade de Senhas no Formulário de Cadastro

**Identificador:** CT-02  
**Requisitos Associados:** [RF-001](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Ivalid/Ivalid_Um_Aplicativo_para_Combate_ao_Desperdicio_de_Alimentos_ERS.pdf) (Cadastro de usuário), [RNF-001](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Ivalid/Ivalid_Um_Aplicativo_para_Combate_ao_Desperdicio_de_Alimentos_ERS.pdf) (Segurança de credenciais) e [RN-010](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Ivalid/Ivalid_Um_Aplicativo_para_Combate_ao_Desperdicio_de_Alimentos_ERS.pdf) (Política de senha)  
**Objetivo:** Verificar se o sistema aplica critérios mínimos de robustez e complexidade na criação de senhas de acesso, impedindo o cadastramento de senhas fracas, triviais e previsíveis.  

**Pré-condições:**  
1. Aplicativo aberto na tela "Crie sua conta".  

**Dados de Entrada:**  
- Nome completo: `Gustavo Sousa`  
- E-mail: `gustavosousa@gmail.com`  
- Senha: `123456` (Sequência numérica fraca, sem letras, sem símbolos)  
- Confirmar senha: `123456`  

**Passos para Execução:**  
1. Acessar o formulário "Crie sua conta".  
2. Inserir dados de nome e e-mail válidos.  
3. Inserir no campo Senha uma combinação trivial puramente numérica: `"123456"`.  
4. Repetir `"123456"` na confirmação de senha.  
5. Tocar no botão "Criar conta".  

**Resultado Esperado:**  
- Em atendimento ao requisito de segurança **RNF-001**, o sistema deve possuir uma política de segurança para senhas fracas, recusando senhas sequenciais ou exclusivamente numéricas fáceis de adivinhar por força bruta, solicitando ao menos uma letra ou caractere especial.  

**Resultado Obtido:**  
- O aplicativo limitou-se a verificar se o tamanho era maior ou igual a 6 dígitos (`length >= 6`) e aceitou prontamente a senha trivial `"123456"`, registrando o usuário no Firebase Authentication sem qualquer barreira de complexidade ou força de senha.  

**Evidências de Execução:**  
- Tela de cadastro aceitando a senha 123456: [evidencias/CT01_cadastro_sucesso.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Ivalid/evidencias/CT01_cadastro_sucesso.png)  
  ![Evidência Senha Trivial](evidencias/CT01_cadastro_sucesso.png)  

**Status:** Reprovado  

---

#### Caso de Teste 03: Conformidade da Barra de Navegação Inferior com os Módulos do Sistema

**Identificador:** CT-03  
**Requisitos Associados:** [RF-005](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Ivalid/Ivalid_Um_Aplicativo_para_Combate_ao_Desperdicio_de_Alimentos_ERS.pdf) (Navegação principal), [RF-013](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Ivalid/Ivalid_Um_Aplicativo_para_Combate_ao_Desperdicio_de_Alimentos_ERS.pdf) (Compra no contexto de doação) e [RF-014](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Ivalid/Ivalid_Um_Aplicativo_para_Combate_ao_Desperdicio_de_Alimentos_ERS.pdf) (Ofertas Flash)  
**Objetivo:** Verificar se a interface do aplicativo implementa a barra de navegação inferior contendo os 5 destinos obrigatórios especificados na ERS para acesso direto às funcionalidades centrais do produto.  

**Pré-condições:**  
1. Usuário autenticado e com acesso à tela inicial do aplicativo.  

**Dados de Entrada:**  
- Sessão ativa do usuário Gustavo.  

**Passos para Execução:**  
1. Realizar login no aplicativo Ivalid.  
2. Observar atentamente os ícones e rótulos da barra de navegação fixa inferior (*BottomNavigationBar*).  
3. Verificar a presença dos destinos de navegação descritos no requisito RF-005.  

**Resultado Esperado:**  
- Conforme estipulado expressamente no requisito **RF-005 (Prioridade Alta)**: *"A área logada deve apresentar barra inferior com cinco destinos: Início, Doação, Flash, Pedidos e Perfil"*, garantindo acesso imediato aos módulos centrais de Doação a ONGs (RF-013) e Ofertas Flash com vencimento crítico (RF-014).  

**Resultado Obtido:**  
- A barra inferior foi implementada com apenas **4 destinos**: `Início`, `Pedidos`, `Perfil` e `Config.`. As abas de alta relevância de negócio **"Doação"** e **"Flash"** foram completamente suprimidas da navegação primária da aplicação, contrariando diretamente a especificação formal do projeto.  

**Evidências de Execução:**  
- Detalhe em zoom da barra de navegação inferior incompleta: [evidencias/DEF02_barra_incompleta_zoom.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Ivalid/evidencias/DEF02_barra_incompleta_zoom.png)  
  ![Barra de Navegação Incompleta Zoom](evidencias/DEF02_barra_incompleta_zoom.png)  

**Status:** Reprovado  

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Conforme preconizado na Fase 2 da instrução oficial, abrem-se formalmente os registros dos defeitos identificados:

### Defeito Detectado: DEF-01

**Título:** Ausência de política de complexidade de senhas permitindo credenciais triviais puramente numéricas  
**Caso de Teste Relacionado:** CT-02  

**Passos para Reprodução:**  
1. Abrir o aplicativo Ivalid e tocar em "Crie sua conta".  
2. Inserir nome e e-mail válidos.  
3. No campo Senha, digitar a sequência numérica trivial `"123456"`.  
4. Repetir `"123456"` na confirmação e aceitar os termos.  
5. Tocar no botão "Criar conta".  

**Resultado Esperado:**  
- O aplicativo deve validar a robustez da senha contra ataques de força bruta, exigindo complexidade mínima (letras maiúsculas/minúsculas e/ou símbolos) ou ao menos alertando o usuário sobre a fraqueza da senha.  

**Resultado Obtido:**  
- O sistema aceitou prontamente a senha fraca `"123456"`, efetuou o cadastro e autenticou o usuário na aplicação sem qualquer impedimento.  

**Evidência do Defeito:**  
- Arquivo: [DEF01_senha_fraca.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Ivalid/evidencias/CT01_cadastro_sucesso.png)  
- *Descrição da evidência:* Captura da tela de cadastro com a confirmação preenchida com o valor numérico trivial 123456 sendo aceito para criação de conta.  
![Evidência DEF-01](evidencias/CT01_cadastro_sucesso.png)  

**Severidade:** Média (Vulnerabilidade de segurança em credenciais que facilita ataques de força bruta em contas de usuários).  
**Prioridade:** Média (Correção simples com aplicação de expressão regular Regex no validador do campo do formulário Flutter).  
**Status:** Aberto  

---

### Defeito Detectado: DEF-02

**Título:** Omissão das abas essenciais "Doação" e "Flash" na barra de navegação inferior principal  
**Caso de Teste Relacionado:** CT-03  

**Passos para Reprodução:**  
1. Efetuar login no aplicativo Ivalid.  
2. Acessar a tela principal (Início).  
3. Inspecionar visualmente os itens da barra de navegação inferior do app.  

**Resultado Esperado:**  
- A barra inferior deve apresentar estritamente os **5 destinos** contratuais definidos no requisito **RF-005**: `Início`, `Doação`, `Flash`, `Pedidos` e `Perfil`.  

**Resultado Obtido:**  
- A barra apresenta apenas 4 itens: `Início`, `Pedidos`, `Perfil` e `Config.`. Os módulos centrais de combate ao desperdício ("Doação" para ONGs e "Flash" para itens urgentes) estão ausentes da barra de acesso rápido.  

**Evidência do Defeito:**  
- Arquivo: [DEF02_barra_incompleta_zoom.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Ivalid/evidencias/DEF02_barra_incompleta_zoom.png)  
- *Descrição da evidência:* Captura em zoom com detalhe na barra de navegação inferior do aplicativo, comprovando a existência de apenas 4 destinos (Início, Pedidos, Perfil, Config.) e a ausência das abas Doação e Flash.  
![Evidência DEF-02 Zoom](evidencias/DEF02_barra_incompleta_zoom.png)  

**Severidade:** Alta (Descumprimento direto de requisito funcional de alta prioridade que compromete a usabilidade e a proposta de valor do aplicativo).  
**Prioridade:** Alta (Requer inclusão das telas Doação e Flash no `BottomNavigationBar` e no `IndexedStack` da Home).  
**Status:** Aberto  

---

## 4. CONCLUSÃO DA BATERIA DO IVALID

- **Total de Casos de Teste Executados:** 3  
- **Casos Aprovados:** 1 (33,3%)  
- **Casos Reprovados:** 2 (66,7%)  
- **Casos Bloqueados:** 0 (0%)  
- **Total de Defeitos Registrados:** 2 (DEF-01 e DEF-02)  
- **Parecer Técnico:** O aplicativo Ivalid possui uma interface visual limpa, fluida e com boa integração ao Firebase Authentication e Firestore. Entretanto, foram identificadas duas não conformidades relevantes: uma fragilidade na política de complexidade de senhas (DEF-01) e uma divergência estrutural crítica na barra de navegação inferior (DEF-02), que deixou de fora duas das principais funcionalidades do sistema (Doação e Ofertas Flash). Ambas as constatações fornecem insumos valiosos para o processo de garantia da qualidade da equipe de desenvolvimento.
