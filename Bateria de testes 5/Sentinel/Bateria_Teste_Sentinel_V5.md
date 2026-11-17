# Relatório de Testes de Software — 5ª Bateria (v5.0)

**Sistema Avaliado:** Sentinel: ITAM + RMM (Gestão de Ativos de TI e Monitoramento Remoto)  
**Versão Avaliada:** 5.0 (Quinta Bateria de Testes / Homologação Web e Registro de Defeitos)  
**Ambiente de Teste:** Web Local / Produção (`SentinelWeb` — React 19 / Vite / Node.js)  
**Credenciais de Acesso Utilizadas:** E-mail: `admin@sentinel.com` | Senha: `admin` *(Perfil Administrador)*  
**Data da Execução:** 17 de novembro de 2026  
**Autores do Sistema Avaliado:** Paulo Eduardo Almeida da Silva e João Pedro Azevedo  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos de Software Sentinel v1.1, Relatório da 4ª Bateria e Instrução Normativa PDS Bloco 3 e Bloco 4  

---

## 1. Caracterização do Sistema e Metodologia da 5ª Bateria

O **Sentinel** é uma plataforma corporativa integrada para Gestão de Ativos de TI (*ITAM*) e Monitoramento e Gerenciamento Remoto (*RMM*), abrangendo controle de ciclo de vida de computadores, postos de trabalho, estoque, licenças de software, gestão de colaboradores e governança de usuários administradores e técnicos.

### Objetivos da 5ª Bateria de Testes:
1. **Auditoria de Integridade Cadastral em Gestão de Acessos (`RF-004` / `RNF-006`):** Inspecionar o modal `+ Novo usuário`, avaliando a consistência do campo de nome completo frente a entradas unicaracteres e puramente numéricas.
2. **Avaliação da Governança de Pessoas e Custódia Patrimonial (`RF-008` / `RNF-006`):** Auditar o cadastro de colaboradores corporativos, verificando a validação de identificação para custódia de equipamentos de informática.
3. **Reverificação de Typosquatting em E-mails (Persistente de V3 e V4):** Testar se os formulários cadastrais da aplicação continuam aceitando domínios tipográficos fictícios (`@gmailll.com`) com concessão de senhas temporárias ativas.
4. **Homologação e Reteste de Regras de Integridade Referencial:** Confirmar o bloqueio de exclusão/desativação de colaboradores que possuem ativos sob sua responsabilidade patrimonial (`RN-026`).

---

## 2. Bloco 3: Especificação e Execução dos Testes

Abaixo apresenta-se o quadro consolidado dos **6 casos de teste** executados na versão 5.0:

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-004<br>RNF-006<br>RNF-013 | 1. Acessar Gestão > Usuários > Novo usuário.<br>2. Preencher Nome completo com o dígito "1".<br>3. Atribuir cargo "Técnico" e salvar. | Rejeitar a submissão, exigindo nome próprio válido com tamanho mínimo (mín. 3 caracteres alfabéticos). | Sistema aceitou o número "1" sem aviso de erro, cadastrando o usuário com avatar "1" e status Ativo. | **Reprovado** | **SEN5-DEF01** |
| **CT-02** | RF-008<br>RNF-006 | 1. Acessar Pessoas > Colaboradores > Novo colaborador.<br>2. Preencher Nome com o dígito "1" e salvar. | Bloquear o cadastro, exigindo nome corporativo válido para permitir custódia auditável de patrimônio. | Sistema cadastrou o colaborador "1", gerando inconsistência referencial para vínculo de ativos de TI. | **Reprovado** | **SEN5-DEF02** |
| **CT-03** | RF-004<br>RF-005<br>RNF-006 | 1. Em Usuários e Colaboradores, cadastrar contas com domínio "teste@gmailll.com".<br>2. Salvar registros. | Validar sintaxe e domínio do e-mail, rejeitando erros evidentes de digitação antes de ativar contas. | Sistema aceitou o e-mail em ambos os módulos, gerando contas ativas com "Senha temporária" inacessível. | **Reprovado** | **SEN5-DEF03** |
| **CT-04** | RF-001<br>RF-006 | 1. Autenticar com admin@sentinel.com / admin.<br>2. Navegar entre os módulos da barra lateral. | Sessão autenticada estável com acesso completo a Computadores, Postos, Estoque e Licenças. | Sessão mantida com fluidez e carregamento instantâneo de rotas e contadores. | **Aprovado** | *Cenário Íntegro* |
| **CT-05** | RF-018<br>RF-020 | 1. Acessar Postos de trabalho.<br>2. Verificar tabela e contadores de ocupação (Total, Ocupados, Sem uso). | Renderização precisa de postos físicos com status de ocupação e indicadores sincronizados. | Indicadores de postos operando com integridade e atualização em tempo real. | **Aprovado** | *Reteste Homologado* |
| **CT-06** | RN-026<br>RN-001 | 1. Em Colaboradores, tentar desativar/excluir colaborador que possui computador vinculado. | Bloquear desativação/exclusão enquanto houver equipamento sob responsabilidade do colaborador. | Sistema bloqueia com sucesso a exclusão com alerta impeditivo, garantindo integridade patrimonial. | **Aprovado** | *Reteste Homologado* |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (SEN5-DEF01)
* **Título:** Ausência de validação de tamanho mínimo e consistência alfabética no campo obrigatório "Nome completo \*" no cadastro de Usuários do Sistema (aceita entrada unicaractere numérica `"1"`).
* **Caso de Teste Relacionado:** CT-01
* **Requisitos Violados:** RF-004 (Gestão de Usuários), RNF-006 (Segurança e Integridade Cadastral) e RNF-013 (Validação de Formulários).
* **Ambiente de Ocorrência:** Painel Web — Módulo `Gestão > Usuários` (`Modal Novo Usuário`).
* **Passos para Reprodução:**
  1. No menu lateral, navegar até **Gestão > Usuários**.
  2. Clicar no botão azul **+ Novo usuário**.
  3. No campo obrigatório **Nome completo \***, digitar apenas o caractere numérico `1`.
  4. Preencher e-mail e selecionar o cargo **Técnico** (permissão para cadastrar, editar, entregar e devolver ativos).
  5. Clicar no botão **Salvar**.
  6. Observar a nova linha inserida na tabela de usuários.
* **Resultado Esperado:** O formulário deve exigir nome próprio de identificação consistente com políticas corporativas (ao menos 3 caracteres alfabéticos, ex.: `^[A-Za-zÀ-ÖØ-öø-ÿ\s]{3,}$`), bloqueando entradas compostas unicamente por dígitos e exibindo mensagem de erro impeditiva.
* **Resultado Obtido:** O sistema aceitou o número `1` sem nenhuma crítica cadastral, gravou o registro com sucesso e exibiu o usuário na tabela com o avatar circular azul contendo o número `1`, cargo de Técnico e status `● Ativo`.
* **Evidência do Defeito:**
  * `evidencias/DEF01_usuario_nome_1_salvo.png`
* **Severidade:** **Média** (Permite cadastro de operadores com identificadores espúrios no sistema de gestão de ativos).
* **Prioridade:** **Alta** (Ajuste indispensável na governança de acessos).
* **Status:** **Aberto**

---

### 🔴 Defeito 02 (SEN5-DEF02)
* **Título:** Cadastro de Colaborador corporativo aceita nome unicaractere numérico `"1"`, comprometendo a rastreabilidade patrimonial e custódia de ativos de TI (`ITAM`).
* **Caso de Teste Relacionado:** CT-02
* **Requisitos Violados:** RF-008 (Gestão de Colaboradores), RN-007 (Custódia Patrimonial de Equipamentos) e RNF-006 (Integridade de Dados).
* **Ambiente de Ocorrência:** Painel Web — Módulo `Pessoas > Colaboradores` (`Modal Novo Colaborador`).
* **Passos para Reprodução:**
  1. Acessar o módulo **Pessoas > Colaboradores** no menu lateral.
  2. Clicar no botão **+ Novo colaborador**.
  3. No campo obrigatório **Nome completo \***, informar unicamente o número `1`.
  4. Inserir e-mail e clicar no botão **Salvar**.
  5. Consultar a listagem principal de colaboradores ativos.
* **Resultado Esperado:** Em um sistema de inventário corporativo onde computadores e licenças de alto valor são entregues sob custódia de colaboradores, o formulário deve exigir nome completo formal válido, bloqueando entradas numéricas arbitrárias.
* **Resultado Obtido:** O aplicativo cadastrou com sucesso o colaborador `1`, elevando o contador de colaboradores ativos para 6 e disponibilizando um registro fantasma para receber custódia de equipamentos de informática (`ITAM`), sem qualquer rastreabilidade sobre a identidade real do responsável.
* **Evidência do Defeito:**
  * `evidencias/DEF02_colaborador_nome_1_salvo.png`
* **Severidade:** **Alta** (Compromete o controle de custódia e auditoria patrimonial de ativos corporativos).
* **Prioridade:** **Alta** (Correção prioritária no módulo de governança de pessoal).
* **Status:** **Aberto**

---

### 🔴 Defeito 03 (SEN5-DEF03 — Persistente de V3 e V4)
* **Título:** Sistema continua aceitando e persistindo e-mails fictícios com domínio tipográfico inexistente (`@gmailll.com`) em múltiplos formulários cadastrais sem validação ou bloqueio.
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RF-004 (Gestão de Usuários), RF-005 (Definição e Envio de Senha via E-mail) e RNF-006 (Segurança e Integridade Cadastral).
* **Ambiente de Ocorrência:** Módulos `Gestão > Usuários` e `Pessoas > Colaboradores`.
* **Passos para Reprodução:**
  1. No modal de criação de usuário, preencher o campo E-mail com `teste@gmailll.com` (variante com erro evidente de digitação em `gmail.com`).
  2. Salvar o usuário e observar a tag `Senha temporária` vinculada à conta com status `● Ativo`.
  3. No modal de colaborador, repetir o preenchimento com `teste@gmailll.com` e salvar.
  4. Observar a aceitação de ambas as contas na base do Sentinel.
* **Resultado Esperado:** O sistema deve validar rigorosamente o formato e a sintaxe de e-mails corporativos, rejeitando domínios tipográficos inexistentes (*typosquatting*) e impedindo a criação de contas operacionais ativas com credenciais vinculadas a caixas postais inacessíveis.
* **Resultado Obtido:** O defeito registrado nas rodadas 3 e 4 persiste na versão 5.0: o sistema aceita `@gmailll.com` sem qualquer crítica, mantendo usuários técnicos e colaboradores operacionais com endereços fictícios que jamais receberão senhas temporárias ou notificações do inventário.
* **Evidência do Defeito:**
  * `evidencias/DEF03_email_gmailll_persistente_usuarios_colaboradores.png`
* **Severidade:** **Alta** (Risco de credenciais temporárias zumbis e vulnerabilidade contra erros tipográficos em contas operacionais).
* **Prioridade:** **Urgente** (Defeito reincidente em 3 baterias consecutivas de teste).
* **Status:** **Aberto**

---

## 4. Quadro Resumo e Métricas da 5ª Bateria

* **Total de Casos de Teste Executados:** 6 cenários formais mapeados
* **Casos Aprovados:** 3 casos homologados (50,0%)
* **Casos Reprovados:** 3 defeitos formais registrados (50,0%)
* **Casos Bloqueados:** 0 casos bloqueados (0%)
* **Severidade dos Defeitos:** 2 Altas (66,7%) | 1 Média (33,3%)
* **Prioridade de Correção:** 2 Altas (66,7%) | 1 Urgente (33,3%)

---

## 5. Recomendações Técnicas de Engenharia de Software

1. **Validação de Nomes Próprios nos Formulários de Usuários e Colaboradores:**
   * Adicionar validação no esquema Zod/Yup exigindo no mínimo 3 caracteres alfabéticos no campo `nomeCompleto` (`.regex(/^[A-Za-zÀ-ÖØ-öø-ÿ\s]{3,}$/, "Nome deve conter apenas letras e no mínimo 3 caracteres")`).
2. **Saneamento e Bloqueio de Typosquatting em E-mails:**
   * Implementar validação sintática avançada com lista de bloqueio de domínios tipográficos frequentes (ex.: `gmaill`, `gmailll`, `hotmaill`) e exigir verificação de formato antes de atribuir o status de "Senha temporária".
