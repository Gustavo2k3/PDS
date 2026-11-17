# Relatório de Testes de Software — 5ª Bateria (v5.0)

**Sistema Avaliado:** Ivalid: Um Aplicativo para Combate ao Desperdício de Alimentos  
**Versão Avaliada:** 5.0 (Quinta Bateria de Testes / Homologação Mobile e Auditoria de Segurança)  
**Ambiente de Teste:** Aplicativo Móvel Android (Flutter/Dart) — Supabase Auth / PostgreSQL / Render  
**Data da Execução:** 16 de novembro de 2026  
**Autores do Sistema Avaliado:** Lucas Freitas Fé Silva, David Oliveira, Ricardo Gabriel e Maria Eduarda Viana  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos de Software (ERS-IVALID v1.6) e Instrução da 5ª Bateria (Instrução.md)  

---

## 1. Caracterização do Sistema e Metodologia

O **Ivalid** é uma plataforma móvel e web desenvolvida para combater o desperdício de alimentos, intermediando a comercialização de produtos próximos ao vencimento com descontos atrativos entre estabelecimentos comerciais e consumidores finais, além de canais para doação e entrega.

### Objetivos da 5ª Bateria de Testes:
1. **Auditoria de Internacionalização e Tratamento de Exceções (`RNF-004`, `Seção 6.2`):** Verificar se as mensagens de erro e bloqueio de segurança emitidas pelo backend de autenticação estão devidamente localizadas em Língua Portuguesa (pt-BR).
2. **Validação de Unicidade Cadastral (`RF-001`, `RN-003`, `RNF-001`):** Avaliar a consistência do formulário de criação de conta frente à inserção de endereços de e-mail já registrados no banco de dados.
3. **Avaliação da Resiliência do Mecanismo de Bloqueio por Força Bruta (`RNF-001`, `RF-002`):** Investigar se um dispositivo ou usuário com credenciais retidas temporariamente por atividade incomum consegue burlar as restrições de acesso através de rotas alternativas de cadastro com login automático.
4. **Verificação da Experiência do Usuário no Catálogo de Ofertas:** Aferir a renderização dos itens em desconto e a integridade visual da interface em modo escuro.

---

## 2. Bloco 3: Especificação e Execução dos Testes

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RNF-004<br>Seção 6.2<br>Heurística #2 | Na tela de login, submeter repetidas senhas incorretas com e-mail cadastrado (`yutobravo@gmail.com`) até ativar o bloqueio de segurança. | Exibir mensagem em português: *"Bloqueamos temporariamente as tentativas de login deste dispositivo por segurança. Tente novamente mais tarde."*. | O sistema exibiu texto cru em inglês do backend: *"We have blocked all requests from this device due to unusual activity. Try again later."*. | **Reprovado** | **IV5-DEF01** |
| **CT-02** | RF-001<br>RN-003<br>RNF-001 | Acessar tela de cadastro (`/register`) e tentar criar nova conta informando exatamente o mesmo e-mail bloqueado (`yutobravo@gmail.com`). | O sistema deve barrar a submissão e emitir aviso de conflito: *"Este e-mail já está cadastrado. Por favor, faça login ou recupere sua senha."*. | O sistema não validou a duplicidade, não exibiu *"E-mail já cadastrado"* e aceitou submeter o formulário de cadastro. | **Reprovado** | **IV5-DEF02** |
| **CT-03** | RNF-001<br>RF-002<br>Segurança | Submeter cadastro com e-mail bloqueado e verificar se a sessão do usuário consegue acessar o app durante o período de cooldown. | O bloqueio por força bruta/atividade suspeita deve ser mantido, impedindo criação de conta ou autologin até a expiração do prazo. | O sistema concluiu o cadastro e realizou login automático imediato (*"Olá, Teste"*), contornando 100% o bloqueio de segurança. | **Reprovado** | **IV5-DEF03** |
| **CT-04** | RF-006<br>RF-010 | Navegar pela tela Inicial (Home) e inspecionar a listagem de ofertas próximas da validade. | Exibir produtos com preço original, preço promocional, dias restantes para vencimento e distância do comércio. | Produtos renderizados com êxito (*"Requeijão Cremoso 200g - R$ 8,90 - Vence em 23d"* a 7,2 km). | **Aprovado** | — |
| **CT-05** | RF-012<br>RN-008 | Adicionar itens ao carrinho respeitando o limite físico de estoque da loja parceira. | Bloquear adições excedentes ao estoque disponível, somando unidades de compra e doação. | Sistema bloqueia adições com aviso de limite atingido com precisão. | **Aprovado** | — |
| **CT-06** | RNF-004<br>Seção 6.2 | Inspecionar tipografia, ícones de navegação inferior e contraste cromático no tema escuro (*Dark Mode*). | Interface escura coesa com elementos legíveis e navegação inferior ergonômica. | Excelente contraste visual, ícones intuitivos e transições fluidas entre abas. | **Aprovado** | — |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (IV5-DEF01)
* **Título:** Notificação de bloqueio temporário por tentativas excessivas no login exibida em idioma inglês (*"We have blocked all requests from this device..."*), quebrando a localização pt-BR.
* **Caso de Teste Relacionado:** CT-01
* **Requisitos Violados:** RNF-004 (Usabilidade e Acessibilidade), Heurística de Nielsen #2 (Correspondência entre o sistema e o mundo real) e Seção 6.2 da ERS (Interface padronizada em Português).
* **Ambiente de Ocorrência:** Aplicativo Móvel Android — Tela de Login (`Bem-vindo de volta`).
* **Passos para Reprodução:**
  1. Abrir o aplicativo móvel Ivalid.
  2. Na tela de login, informar o e-mail cadastrado `yutobravo@gmail.com`.
  3. Preencher propositalmente uma senha incorreta no campo Senha.
  4. Pressionar o botão vermelho **Entrar** sucessivas vezes até disparar o mecanismo de proteção contra força bruta do backend.
  5. Observar o alerta vermelho exibido entre os campos de credenciais e o botão Entrar.
* **Resultado Esperado:** O aplicativo deve tratar e localizar a mensagem de retenção de segurança em língua portuguesa: *"Bloqueamos temporariamente as tentativas de login deste dispositivo por atividade incomum. Tente novamente mais tarde."*, mantendo a consistência do sistema.
* **Resultado Obtido:** O aplicativo exibe uma caixa vermelha com mensagem crua em inglês retornada pelo provedor de autenticação: *"We have blocked all requests from this device due to unusual activity. Try again later."*, destoando completamente de todo o restante da interface.
* **Impacto no Sistema:** Prejudica a usabilidade e gera estranheza no usuário brasileiro, que pode não compreender o motivo do bloqueio nem o tempo de espera necessário.
* **Evidência do Defeito:**
  * `evidencias/DEF01_bloqueio_login_mensagem_em_ingles.png`
* **Severidade:** **Média** (Quebra de consistência linguística e internacionalização em mensagem de segurança).
* **Prioridade:** **Média** (Tratamento simples de exceção no frontend com tradução do código de erro).
* **Status:** **Aberto**

---

### 🔴 Defeito 02 (IV5-DEF02)
* **Título:** Formulário de cadastro de conta aceita endereço de e-mail já existente na base de dados (`yutobravo@gmail.com`) sem emitir alerta impeditivo de e-mail duplicado.
* **Caso de Teste Relacionado:** CT-02
* **Requisitos Violados:** RF-001 (Cadastro de Usuário Consumidor), RN-003 (Unicidade de Identificação de Usuário por E-mail) e RNF-001 (Integridade do Banco de Dados).
* **Ambiente de Ocorrência:** Aplicativo Móvel Android — Tela de Registro (`Crie sua conta`).
* **Passos para Reprodução:**
  1. Na tela de login bloqueada, tocar no link inferior **Cadastre-se**.
  2. Na tela "Crie sua conta", preencher o campo Nome completo com `Teste`.
  3. No campo E-mail, inserir o endereço já cadastrado no sistema: `yutobravo@gmail.com`.
  4. Preencher os campos Senha e Confirmar senha com `Teste10*`.
  5. Marcar o aceite dos Termos de Uso e Política de Privacidade.
  6. Tocar no botão vermelho **Criar conta**.
* **Resultado Esperado:** O sistema deve verificar a existência prévia do e-mail no Supabase/banco de dados e barrar imediatamente a criação, exibindo notificação explicativa em vermelho: *"Este e-mail já está em uso. Por favor, entre com sua senha ou recupere seu acesso."*.
* **Resultado Obtido:** O sistema não executou a validação de duplicidade, não informou que o e-mail já pertencia a uma conta existente e processou o envio do formulário sem restrições.
* **Impacto no Sistema:** Permite a sobrescrita indevida de contas, corrupção da integridade de identidade dos usuários e criação de contas fantasmas duplicadas.
* **Evidência do Defeito:**
  * `evidencias/DEF02_cadastro_com_mesmo_email_sem_bloqueio.png`
* **Severidade:** **Alta** (Violação da regra de unicidade cadastral e integridade do banco).
* **Prioridade:** **Alta** (Urgente para evitar anomalias de autenticação e contas sobrepostas).
* **Status:** **Aberto**

---

### 🔴 Defeito 03 (IV5-DEF03)
* **Título:** Bypass crítico do bloqueio de segurança contra força bruta através do fluxo de cadastro com login automático imediato.
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RNF-001 (Segurança da Informação e Controle de Acesso) e RF-002 (Autenticação de Sessão).
* **Ambiente de Ocorrência:** Fluxo integrado Cadastro $\rightarrow$ Tela Inicial (`/home`).
* **Passos para Reprodução:**
  1. Com o dispositivo e a conta bloqueados na tela de login por tentativas sucessivas de senha incorreta (*"We have blocked all requests from this device..."*).
  2. Tocar em "Cadastre-se" e submeter o formulário de registro com o mesmo e-mail bloqueado (`yutobravo@gmail.com`).
  3. Observar a resposta imediata da aplicação após o clique no botão Criar conta.
* **Resultado Esperado:** O bloqueio temporário imposto pelo mecanismo de segurança deve ser consistente em todo o ecossistema de autenticação. Mesmo que um atacante tente cadastrar a conta bloqueada, o sistema deve manter o dispositivo restrito até a expiração do período de cooldown, impedindo o login automático.
* **Resultado Obtido:** Ao submeter o formulário de cadastro, o aplicativo ignorou completamente a retenção de segurança ativa, gerou token de sessão e redirecionou o usuário de imediato para a tela Home com o cabeçalho *"Olá, Teste"*, concedendo acesso irrestrito ao catálogo, carrinho e pedidos sem qualquer bloqueio.
* **Impacto no Sistema:** Falha grave de segurança (*Security Bypass*). Qualquer usuário ou agente malicioso cujo acesso seja bloqueado por força bruta pode burlar a restrição instantaneamente através da tela de cadastro, tornando ineficaz o controle de retenção de ataques.
* **Evidência do Defeito:**
  * `evidencias/DEF03_bypass_login_sucesso_apos_bloqueio.png`
* **Severidade:** **Alta** (Vulnerabilidade de contorno de política de segurança de autenticação).
* **Prioridade:** **Alta** (Correção urgente na cadeia de interceptação e autenticação).
* **Status:** **Aberto**

---

## 4. Quadro Resumo da 5ª Bateria

* **Total de Casos de Teste Executados:** 6 cenários formais mapeados
* **Casos Aprovados:** 3 (50,0% de conformidade)
* **Casos Reprovados:** 3 (50,0% de taxa de falhas)
* **Casos Bloqueados:** 0 (0,0%)
* **Total de Defeitos Registrados (Bloco 4):** 3 defeitos formais (IV5-DEF01, IV5-DEF02 e IV5-DEF03)
* **Parecer Técnico do Avaliador:** A plataforma móvel Ivalid demonstrou boa fluidez no catálogo e navegação, contudo revelou brechas severas na integridade do fluxo de autenticação e cadastro, exigindo a tradução de mensagens de erro para pt-BR, validação rigorosa de e-mails duplicados e blindagem contra bypass de bloqueio por força bruta.
