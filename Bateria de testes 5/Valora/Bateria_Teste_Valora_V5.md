# Relatório de Testes de Software — 5ª Bateria (v5.0)

**Sistema Avaliado:** Valora: Ferramenta de Apoio a Investimentos  
**Versão Avaliada:** 5.0 (Quinta Bateria de Testes / Homologação Web e Registro de Defeitos)  
**Ambiente de Teste:** Produção Web ([https://investvalora.vercel.app/](https://investvalora.vercel.app/)) — Supabase / PostgreSQL  
**Data da Execução:** 16 de novembro de 2026  
**Autores do Sistema Avaliado:** Lucas Freitas Fé Silva, David Oliveira, Ricardo Gabriel e Maria Eduarda Viana  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa (8º Período — Engenharia de Software)  
**Orientadora Acadêmica:** Profª. Dianne Dias Silva  
**Disciplina:** Prática em Desenvolvimento de Software (PDS) / Teste de Software  
**Instituição:** Centro Universitário Alfredo Nasser (UNIFAN)  
**Documentos de Referência:** Especificação de Requisitos de Software (ERS Valora v1.0), Relatório da 4ª Bateria e Instruções da 5ª Bateria do PDS (Instrução.md)  

---

## 1. Caracterização do Sistema e Metodologia

O **Valora** é uma plataforma web voltada ao controle financeiro e suporte à tomada de decisões em ativos mobiliários brasileiros (Ações B3, Fundos Imobiliários e Renda Fixa). O ecossistema disponibiliza recursos de gestão multicarteiras, cálculo de preço médio e valuation (método Décio Bazin), consolidação de posições, acompanhamento de rentabilidade comparada a índices de mercado (CDI, IBOV, IFIX) e exportação analítica de relatórios.

### Objetivos da 5ª Bateria de Testes:
1. **Auditoria de Validação Cadastral e Integridade de Dados (`RF-002`, `RNF-001`):** Inspecionar o módulo de perfil do investidor quanto à consistência e regras de validação sintática no preenchimento de campos de contato telefônico.
2. **Reverificação de Restrições Estruturais e Unicidade em Carteiras (`RF-020`, `RN-010`):** Avaliar se a regra impeditiva contra a criação de carteiras homônimas (duplicadas com o mesmo nome) foi sanada na plataforma.
3. **Tratamento de Estados Vazios (*Empty States*) e Controle de Ações (`RF-023`, `RNF-004`):** Verificar se as rotinas de geração e exportação de dados analíticos (CSV de rentabilidade) tratam adequadamente contas sem histórico financeiro computado no período.
4. **Verificação de Regressão de Módulos Operacionais:** Aferir a estabilidade da autenticação de sessão, navegação entre abas e renderização do tema escuro.

---

## 2. Bloco 3: Especificação e Execução dos Testes

| ID | Requisito / Regra | Cenário de Teste / Procedimento | Resultado Esperado | Resultado Obtido | Status | Defeito Associado |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **CT-01** | RF-002<br>RNF-001<br>Seção 6.2 | Acessar `Perfil e conta > Meus dados`, informar número fictício `1111111111` no campo `Telefone (opcional)` e salvar. | O sistema deve rejeitar números inválidos, exigir máscara/formato válido (DDD + 8 ou 9 dígitos) ou padrão internacional E.164. | O sistema aceitou o número fictício `1111111111`, salvou com sucesso e exibiu *"Dados pessoais atualizados."*. | **Reprovado** | **VAL5-DEF01** |
| **CT-02** | RF-020<br>RN-010<br>UC-03 | Acessar aba `Carteiras`, clicar em `+ Nova carteira` e criar nova carteira com o nome idêntico à existente (`Minha Carteira`). | Bloquear o cadastro com mensagem de duplicidade impeditiva, impedindo duas carteiras com o mesmo nome sob o mesmo usuário. | Sistema permitiu cadastrar uma segunda carteira homônima, exibindo dois cards com o mesmo título `Minha Carteira`. | **Reprovado** | **VAL5-DEF02** *(Persistente)* |
| **CT-03** | RF-023<br>RNF-004<br>Seção 6.2 | Acessar `Desempenho > Rentabilidade` em conta sem lançamentos nem estatísticas e inspecionar o botão `Exportar CSV`. | Em estado vazio (*empty state*), o botão `Exportar CSV` deve estar desabilitado (`disabled`) com estilo atenuado e tooltip informativo. | O botão `Exportar CSV` permanece ativo e clicável, permitindo o download de um arquivo CSV inútil e sem dados estatísticos. | **Reprovado** | **VAL5-DEF03** |
| **CT-04** | RF-002<br>RF-005 | Autenticação de sessão de usuário (`Gustavo Sousa`) e navegação contínua entre abas (`Início`, `Ativos`, `Carteiras`, `Desempenho`). | Manter token JWT de autenticação íntegro entre rotas sem desconexões involuntárias. | Sessão preservada e navegação estável entre todos os módulos principais da plataforma. | **Aprovado** | — |
| **CT-05** | RF-006<br>RF-020 | Lançamento manual de aquisição de ativo na B3 e conferência na tabela de posições consolidadas. | Registro da operação na carteira ativa e atualização do patrimônio total e preço médio. | Ordem processada com êxito e posições exibidas com integridade matemática. | **Aprovado** | — |
| **CT-06** | RNF-004<br>Seção 6.2 | Verificação visual de contraste, tipografia e expansão/recolhimento do menu lateral no tema escuro (*Dark Mode*). | Interface consistente com legibilidade adequada e controles responsivos na viewport. | Layout escuro coeso, ícones bem alinhados e transições suaves da barra lateral. | **Aprovado** | — |

---

## 3. Bloco 4: Registro e Classificação de Defeitos

### 🔴 Defeito 01 (VAL5-DEF01)
* **Título:** Ausência de validação sintática e semântica no campo de telefone de perfil, permitindo o cadastro de números inexistentes e fora de padrão (`1111111111`).
* **Caso de Teste Relacionado:** CT-01
* **Requisitos Violados:** RF-002 (Cadastro e edição de perfil de investidor), RNF-001 (Integridade e consistência de dados cadastrais) e Seção 6.2 da ERS (Prevenção e validação de erros de preenchimento).
* **Ambiente de Ocorrência:** Painel Web (`https://investvalora.vercel.app/`) — Seção `Perfil e conta` $\rightarrow$ `Meus dados`.
* **Passos para Reprodução:**
  1. Acessar a plataforma Valora com sessão de usuário autenticada.
  2. No menu lateral, selecionar a opção **Perfil e conta**.
  3. No painel **Meus dados**, localizar o campo **Telefone (opcional)** com o texto explicativo *"DDD + número, ou +DDI para outro país. Deixe vazio para remover."*.
  4. Preencher o campo com uma sequência repetida de dez dígitos iguais: `1111111111`.
  5. Clicar no botão roxo **Salvar dados**.
  6. Observar a mensagem de resposta do sistema.
* **Resultado Esperado:** O sistema deve aplicar máscara dinâmica e validar a formatação do número antes da persistência (recusar dígitos repetidos inválidos, validar DDD nacional entre 11 e 99 com 8 ou 9 dígitos para fixo/móvel, ou validar padrão internacional com código de país `+DDI`), alertando o investidor com mensagem impeditiva em caso de inconsistência.
* **Resultado Obtido:** O sistema aceita a entrada inválida `1111111111`, salva a informação no banco de dados e exibe notificação de sucesso em verde: *"Dados pessoais atualizados."*, mantendo um número fictício nos registros da conta.
* **Impacto no Sistema:** Compromete a qualidade cadastral do banco de dados, prejudica eventuais integrações futuras de verificação em duas etapas (2FA via SMS) ou notificações financeiras via WhatsApp.
* **Evidência do Defeito:** `evidencias/DEF01_telefone_invalido_sem_validacao.png`
* **Severidade:** **Média** (Falha de validação de dados em formulário essencial).
* **Prioridade:** **Média** (Correção por expressão regular e máscara no front-end).
* **Status:** **Aberto**

---

### 🔴 Defeito 02 (VAL5-DEF02 — Persistente da 3ª e 4ª Bateria)
* **Título:** Sistema permite a criação de múltiplas carteiras com o mesmo nome (`Minha Carteira`), gerando duplicidade crítica e ambiguidade no seletor global.
* **Caso de Teste Relacionado:** CT-02
* **Requisitos Violados:** RF-020 (Gerenciamento da carteira de investimentos), RN-010 (Associação e identificação unívoca de carteiras por usuário) e UC-03 (Gerenciar carteira).
* **Ambiente de Ocorrência:** Painel Web — Módulo `Carteiras` (`/carteiras`) e seletor suspenso no cabeçalho superior.
* **Passos para Reprodução:**
  1. Acessar a aplicação Valora e navegar até a aba **Carteiras**.
  2. Observar a presença da carteira existente denominada `"Minha Carteira"` (marcada como Carteira principal).
  3. Clicar no botão superior direito **+ Nova carteira**.
  4. Digitar exatamente o mesmo nome já cadastrado: `"Minha Carteira"`.
  5. Salvar a nova carteira e analisar os cards renderizados na página.
* **Resultado Esperado:** O sistema deve verificar a unicidade de nomes de carteiras vinculadas ao mesmo usuário (`WHERE user_id = ? AND lower(trim(nome)) = ?`), impedindo o cadastro de duplicatas e alertando o investidor: *"Já existe uma carteira cadastrada com este nome. Por favor, escolha outro nome."*.
* **Resultado Obtido:** O defeito registrado nas baterias 3 e 4 permanece sem tratamento: o sistema permitiu cadastrar uma segunda carteira com o mesmo título `"Minha Carteira"`, gerando dois cartões idênticos lado a lado e impossibilitando distinguir com segurança qual carteira está sendo manipulada no seletor do topo.
* **Impacto no Sistema:** Elevado risco de lançamentos acidentais na carteira equivocada, corrompendo métricas patrimoniais, preços médios e histórico de rentabilidade.
* **Evidência do Defeito:** `evidencias/DEF02_carteiras_duplicadas_mesmo_nome.png`
* **Severidade:** **Alta** (Defeito persistente que quebra a integridade operacional da arquitetura multicarteira).
* **Prioridade:** **Alta** (Urgente para evitar inconsistências contábeis entre ativos do investidor).
* **Status:** **Aberto** *(Persistente desde a 3ª Bateria)*

---

### 🔴 Defeito 03 (VAL5-DEF03)
* **Título:** Botão "Exportar CSV" habilitado e funcional no módulo de Rentabilidade em carteiras sem dados estatísticos ou movimentações no período.
* **Caso de Teste Relacionado:** CT-03
* **Requisitos Violados:** RF-023 (Geração e exportação de relatórios analíticos de desempenho), RNF-004 (Usabilidade e tratamento de estados vazios — *empty states*) e Seção 6.2 da ERS (Prevenção de ações inconsistentes na interface).
* **Ambiente de Ocorrência:** Painel Web — Módulo `Desempenho` $\rightarrow$ Aba `Rentabilidade`.
* **Passos para Reprodução:**
  1. No menu principal, clicar na aba **Desempenho**.
  2. Selecionar o submenu **Rentabilidade**.
  3. Observar que a carteira selecionada não possui dados nem estatísticas calculadas no período, exibindo os alertas de estado vazio: *"Sem dados no período"* e *"Sem dados suficientes para a tabela mensal"*.
  4. Localizar no canto superior direito do bloco de rentabilidade o botão **Exportar CSV**.
  5. Notar que o botão está em estado ativo (cor cinza, ícone de download e cursor pointer) e clicar sobre ele.
* **Resultado Esperado:** Em conformidade com boas práticas de usabilidade e tratamento de estados vazios (*empty states*), quando não houver histórico de rentabilidade gerado no período, o botão **Exportar CSV** deve permanecer desabilitado (`disabled`), estilizado com opacidade reduzida e cursor `not-allowed`, ou exibir um aviso amigável explicando que não há registros a exportar.
* **Resultado Obtido:** O botão **Exportar CSV** permanece plenamente habilitado e interativo. Ao ser acionado, dispara a rotina de download e gera um arquivo CSV vazio ou desprovido de métricas patrimoniais reais, induzindo o usuário ao erro.
* **Impacto no Sistema:** Degradação da usabilidade e desperdício de tempo do investidor com arquivos CSV vazios no computador local.
* **Evidência do Defeito:** `evidencias/DEF03_exportar_csv_ativo_sem_dados_ou_estatisticas.png`
* **Severidade:** **Média** (Tratamento ausente de estado vazio em funcionalidade de exportação).
* **Prioridade:** **Média** (Ajuste de condição de desativação do botão no componente React).
* **Status:** **Aberto**

---

## 4. Quadro Resumo da 5ª Bateria

* **Total de Casos de Teste Executados:** 6 cenários formais
* **Casos Aprovados:** 3 (50,0%)
* **Casos Reprovados:** 3 (50,0%)
* **Casos Bloqueados:** 0 (0,0%)
* **Total de Defeitos Registrados (Bloco 4):** 3 defeitos formais (VAL5-DEF01, VAL5-DEF02 e VAL5-DEF03)
* **Status Geral da Avaliação:** O sistema Valora apresenta estabilidade nos módulos centrais de autenticação e lançamento de ativos, porém requer atenção urgente à validação de campos cadastrais, bloqueio de carteiras homônimas (defeito reincidente) e controle visual de ações em telas sem dados.
