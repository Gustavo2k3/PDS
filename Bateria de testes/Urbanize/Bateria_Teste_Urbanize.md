# Bateria de Testes de Software - PDS

**Projeto Avaliado:** Urbanize: Sistema de Gestão Urbana  
**Versão:** 1.0  
**Data de Execução:** 23/10/2026  
**Autores do Sistema Avaliado:** Alexandry Vieira Garcia, Phelipe Vieira Guimarães, Iury Rodrigues Correia de Siqueira e Letícia Rezende Souza  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Documento de Requisitos de Referência:** [1.0 - Urbanize - Especificação de Requisitos.pdf](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Urbanize/1.0%20-%20Urbanize%20-%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf)  

---

## 1. APRESENTAÇÃO E OBJETIVO

Este documento formaliza a execução da **1ª Bateria de Testes de Software do sistema Urbanize (PDS de Terceiros)**, realizada na aplicação web oficial publicada em nuvem na Vercel (`https://urbanize-painelweb.vercel.app`), em conformidade com as diretrizes do arquivo [instrução.md](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/instru%C3%A7%C3%A3o.md).

O objetivo dos ensaios consistiu em avaliar o comportamento do painel web administrativo quanto à validação client-side de formulários de autenticação, acessibilidade e alternância dinâmica de temas visuais, bem como a efetividade do fluxo de login e comunicação com a API RESTful de produção.

Os casos de teste executados encontram-se especificados no Bloco 3 e a anomalia crítica identificada foi catalogada no Bloco 4 sob o registro formal de defeito **DEF-01**.

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES

### 2.1 Resumo Geral da Execução

| ID do Teste | Requisito / Regra | Título do Cenário | Status Final |
| :--- | :--- | :--- | :---: |
| **CT-01** | RF-001, RNF-005, RNF-013 | Validação Client-Side de Formato de E-mail e Tamanho Mínimo de Senha | **Aprovado** |
| **CT-02** | RNF-014, RNF-016 | Alternância Dinâmica de Tema (Claro / Escuro) e Acessibilidade Visual | **Aprovado** |
| **CT-03** | RF-003, RF-064, RNF-003 | Autenticação de Administrador no Painel Web com Bloqueio de Origem (CORS/CSRF) | **Reprovado** |

---

### 2.2 Detalhamento dos Casos de Teste

#### Caso de Teste 01: Validação Client-Side de Formato de E-mail e Tamanho Mínimo de Senha

**Identificador:** CT-01  
**Requisitos Associados:** [RF-001](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Urbanize/1.0%20-%20Urbanize%20-%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Cadastro e validações de dados de acesso), [RNF-005](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Urbanize/1.0%20-%20Urbanize%20-%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Validação de entrada no front-end) e [RNF-013](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Urbanize/1.0%20-%20Urbanize%20-%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Apresentação de mensagens claras para campos inválidos)  
**Objetivo:** Verificar se o formulário de login do painel web intercepta e valida dados de entrada incorretos diretamente no front-end antes da submissão ao servidor, fornecendo alertas visuais imediatos ao usuário.  

**Pré-condições:**  
1. Aplicação web do Urbanize aberta na tela de login (`https://urbanize-painelweb.vercel.app/login`).  

**Dados de Entrada:**  
- E-mail: `admin` (formato inválido, sem `@` e sem domínio)  
- Senha: `••••` (apenas 4 caracteres, inferior ao limite mínimo)  

**Passos para Execução:**  
1. Acessar a página de autenticação do Urbanize em `https://urbanize-painelweb.vercel.app/login`.  
2. No campo "E-mail", digitar o valor incorreto `admin`.  
3. No campo "Senha", digitar uma senha com apenas 4 caracteres.  
4. Clicar no botão **"Entrar ->"**.  
5. Observar as mensagens de retorno exibidas abaixo de cada campo.  

**Resultado Esperado:**  
- O sistema não deve submeter a requisição ao servidor.  
- Deve exibir mensagens de erro contextuais e destacadas: *"E-mail inválido"* logo abaixo do campo de e-mail e *"A senha precisa ter pelo menos 6 caracteres"* abaixo do campo de senha.  

**Resultado Obtido:**  
- O esquema de validação client-side (Zod / React Hook Form) operou com total precisão, bloqueando o envio e renderizando as mensagens textuais em vermelho nos locais esperados.  

**Evidências de Execução:**  
- Formulário de login com mensagens de validação ativas: [evidencias/CT01_validacao_campos_login.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Urbanize/evidencias/CT01_validacao_campos_login.png)  
  ![Validação de Campos Urbanize](evidencias/CT01_validacao_campos_login.png)  

**Status:** Aprovado  

---

#### Caso de Teste 02: Alternância Dinâmica de Tema (Claro / Escuro) e Acessibilidade Visual

**Identificador:** CT-02  
**Requisitos Associados:** [RNF-014](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Urbanize/1.0%20-%20Urbanize%20-%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Usabilidade e adaptação do painel web) e [RNF-016](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Urbanize/1.0%20-%20Urbanize%20-%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Acessibilidade visual, identificação de controles, contraste adequado e feedback de estado)  
**Objetivo:** Avaliar a capacidade do painel web de alternar dinamicamente entre os temas escuro (*Dark Mode*) e claro (*Light Mode*), garantindo a integridade dos contrastes, legibilidade dos textos e preservação da identidade visual do sistema.  

**Pré-condições:**  
1. Aplicação web do Urbanize aberta no navegador (`https://urbanize-painelweb.vercel.app/login`).  

**Dados de Entrada:**  
- Ação de clique no componente de chaveamento de tema (*Theme Toggle Switch*).  

**Passos para Execução:**  
1. Acessar a tela do painel web e observar a renderização inicial no tema escuro (*Dark Mode*).  
2. Localizar o controle deslizante de alternância de tema posicionado no topo da interface.  
3. Clicar no interruptor para alternar para o tema claro (*Light Mode*).  
4. Avaliar a transição dos elementos visuais, legibilidade dos textos, contrastes dos campos de entrada, ilustrações gráficas e cartões informativos.  

**Resultado Esperado:**  
- A aplicação deve realizar a transição imediata para o tema claro sem quebras de layout.  
- O fundo deve assumir gradientes esbranquiçados/esmeralda suaves, com textos em preto/cinza escuro de alto contraste, mantendo botões, sombras e bordas consistentes e legíveis.  

**Resultado Obtido:**  
- A alternância operou de forma fluida e instantânea. Todas as superfícies, tipografias e ícones adaptaram-se com excelente nível de contraste e harmonia cromática.  

**Evidências de Execução:**  
- Interface convertida para tema claro com alta usabilidade: [evidencias/CT02_alternancia_tema_claro.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Urbanize/evidencias/CT02_alternancia_tema_claro.png)  
  ![Tema Claro Urbanize](evidencias/CT02_alternancia_tema_claro.png)  

**Status:** Aprovado  

---

#### Caso de Teste 03: Autenticação de Administrador no Painel Web com Bloqueio de Origem (CORS/CSRF)

**Identificador:** CT-03  
**Requisitos Associados:** [RF-003](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Urbanize/1.0%20-%20Urbanize%20-%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Autenticação e acesso por credenciais), [RF-064](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Urbanize/1.0%20-%20Urbanize%20-%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Interfaces especializadas por perfil de acesso) e [RNF-003](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Urbanize/1.0%20-%20Urbanize%20-%20Especifica%C3%A7%C3%A3o%20de%20Requisitos.pdf) (Segurança de autorização e verificação de perfil)  
**Objetivo:** Verificar se um usuário com perfil de Administrador (`ADMIN`) consegue autenticar-se na aplicação oficial em produção utilizando as credenciais fornecidas pela equipe e acessar o dashboard de controle operacional.  

**Pré-condições:**  
1. Aplicação web ativa no endereço `https://urbanize-painelweb.vercel.app/login`.  
2. Credenciais oficiais de Administrador fornecidas pela equipe do projeto.  

**Dados de Entrada:**  
- E-mail: `admin@email.com`  
- Senha: `Admin1706@Urbanize`  

**Passos para Execução:**  
1. Acessar a tela de login em `https://urbanize-painelweb.vercel.app/login`.  
2. Preencher o campo E-mail com `admin@email.com`.  
3. Preencher o campo Senha com `Admin1706@Urbanize`.  
4. Clicar no botão **"Entrar ->"**.  
5. Observar o comportamento da aplicação e a resposta da API do backend.  

**Resultado Esperado:**  
- O sistema deve processar a requisição de autenticação via endpoint `/api/auth/login`, validar o hash criptográfico da credencial, emitir o token de sessão e redirecionar o usuário para a área restrita do painel administrativo (`/dashboard`).  

**Resultado Obtido:**  
- Ao clicar em "Entrar ->", o backend na Vercel rejeitou a requisição HTTP POST com código **403 Forbidden** e corpo `{"message":"Origem inválida"}`.  
- A tela de login exibiu uma caixa de alerta em vermelho com a mensagem **"Origem inválida"**, impedindo a conclusão da autenticação e impossibilitando o acesso ao painel. O defeito bloqueia o login de todos os perfis (Administrador, Gestor, Secretário e Executor) no ambiente publicado.  

**Evidências de Execução:**  
- Erro de bloqueio "Origem inválida" exibido no login: [evidencias/DEF01_origem_invalida_login.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Urbanize/evidencias/DEF01_origem_invalida_login.png)  
  ![Origem Inválida Urbanize](evidencias/DEF01_origem_invalida_login.png)  

**Status:** Reprovado  

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Conforme preconizado na Fase 2 da instrução oficial, abre-se formalmente o seguinte registro de defeito:

### Defeito Detectado: DEF-01

**Título:** Bloqueio geral de autenticação por rejeição de origem (CORS/CSRF) no Painel Web em ambiente de produção  
**Caso de Teste Relacionado:** CT-03  

**Passos para Reprodução:**  
1. Acessar a aplicação web em `https://urbanize-painelweb.vercel.app/login`.  
2. Inserir o e-mail de Administrador: `admin@email.com`.  
3. Inserir a senha oficial cadastrada: `Admin1706@Urbanize`.  
4. Clicar no botão **"Entrar ->"**.  
5. Notar que a página não avança e renderiza a mensagem de erro no formulário.  

**Resultado Esperado:**  
- A requisição disparada pelo front-end hospedado em `https://urbanize-painelweb.vercel.app` para a sua própria API interna deve ser reconhecida como legítima e autenticar o usuário, redirecionando-o para `/dashboard`.  

**Resultado Obtido:**  
- A rota `/api/auth/login` retorna status HTTP 403 Forbidden com a resposta `{"message":"Origem inválida"}`. A interface captura o erro e renderiza a caixa de texto vermelha com o aviso **"Origem inválida"**, impossibilitando qualquer acesso administrativo.  

**Causa Raiz Técnica Provável:**  
- O middleware de segurança do Next.js / API route valida o cabeçalho `Origin` contra uma lista estrita de domínios autorizados (variável de ambiente `ALLOWED_ORIGIN` ou equivalente). Durante o deploy em produção na Vercel, a URL oficial `https://urbanize-painelweb.vercel.app` não foi incluída na lista de origens permitidas (permanecendo com `http://localhost:3000` ou ausente), fazendo com que as próprias requisições de produção sejam rejeitadas como se fossem requisições forjadas (*CSRF*).  

**Evidência do Defeito:**  
- Arquivo: [evidencias/DEF01_origem_invalida_login.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Urbanize/evidencias/DEF01_origem_invalida_login.png)  
- *Descrição da evidência:* Captura de tela do formulário oficial de login preenchido com as credenciais administrativas e o banner de erro vermelho com o texto "Origem inválida" bloqueando o avanço para o painel.  
![Evidência DEF-01 Urbanize](evidencias/DEF01_origem_invalida_login.png)  

**Severidade:** Alta (Bloqueante - impede 100% dos usuários administrativos, operacionais e executores de acessarem o sistema web publicado).  
**Prioridade:** Alta (Impede a homologação e operação de todos os módulos administrativos do produto; correção de baixo esforço mediante ajuste de variável de ambiente ou cabeçalhos de CORS no backend).  
**Status:** Aberto  

---

## 4. CONCLUSÃO DA BATERIA DO URBANIZE

- **Total de Casos de Teste Executados:** 3  
- **Casos Aprovados:** 2 (66,7%)  
- **Casos Reprovados:** 1 (33,3%)  
- **Casos Bloqueados:** 0 (0%)  
- **Total de Defeitos Registrados:** 1 (DEF-01)  
- **Parecer Técnico:** O projeto Urbanize apresenta um design refinado, identidade visual moderna com glassmorphism, suporte completo e funcional à alternância de temas claro/escuro (CT-02) e uma excelente validação de formulários client-side via Zod (CT-01). No entanto, a falha de configuração de validação de origem no backend da Vercel (DEF-01) bloqueia completamente a entrada de qualquer usuário no painel web em produção. A resolução requer apenas a atualização da variável de ambiente com o domínio oficial da Vercel ou a liberação da origem correspondente na API, permitindo a continuidade plena do ciclo de vida das solicitações urbanas.
