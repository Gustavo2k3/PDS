# Bateria de Testes de Software - PDS

**Projeto Avaliado:** Sentinel: ITAM + RMM (Gestão de Ativos de TI e Monitoramento Remoto)  
**Versão:** 1.0  
**Data de Execução:** 21/10/2026  
**Autores do Sistema Avaliado:** Paulo Eduardo Almeida da Silva e João Pedro Azevedo  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Documento de Requisitos de Referência:** [Sentinel_Requisitos_Extraido.txt](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Sentinel/Sentinel_Requisitos_Extraido.txt)  

---

## 1. APRESENTAÇÃO E OBJETIVO

Este documento formaliza a execução da **1ª Bateria de Testes de Software do sistema Sentinel (PDS de Terceiros)**, em conformidade com as orientações do arquivo [instrução.md](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/instru%C3%A7%C3%A3o.md).

Em estrito cumprimento ao escopo acordado para a avaliação de PDS externo, a bateria é composta por **dois testes direcionados**:
1. **1 Caso de Teste de Aprovação** (comprovando o funcionamento correto de fluxo essencial);
2. **1 Caso de Teste de Reprovação** (identificando falha de validação e gerando o registro no Bloco 4).

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES

### 2.1 Resumo Geral da Execução

| ID do Teste | Requisito / Regra | Título do Cenário | Status Final |
| :--- | :--- | :--- | :---: |
| **CT-01** | RF-006, RF-007 | Cadastro e Listagem de Ativo de TI (Notebook) no Inventário | **Aprovado** |
| **CT-02** | RF-006, RN-003, RN-004 | Validação Temporal de Data da Compra Futura e Inconsistência de Posse Manual | **Reprovado** |

---

### 2.2 Detalhamento dos Casos de Teste

#### Caso de Teste 01: Cadastro e Listagem de Ativo de TI (Notebook) no Inventário

**Identificador:** CT-01  
**Requisitos Associados:** [RF-006](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Sentinel/Sentinel_Requisitos_Extraido.txt#L168) (Cadastro de ativos) e [RF-007](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Sentinel/Sentinel_Requisitos_Extraido.txt#L172) (Listagem e busca de ativos)  
**Objetivo:** Verificar se a aplicação SentinelWeb permite cadastrar um ativo informando número de série, modelo, localização, data da compra e valor, e se o equipamento é listado com status "Disponível" na grade principal.  

**Pré-condições:**  
1. Servidor Sentinel (Fastify) e Frontend (React) em execução.  
2. Usuário autenticado com perfil com permissão de gestão (Administrador ou Técnico).  
3. Catálogos de Modelos (ex: MacBook Air) e Localizações (ex: Home office) previamente cadastrados.  

**Dados de Entrada:**  
- Etiqueta gerada: `ATV-00001` (automática)  
- Número de Série: `SN-DELL-9081`  
- Nome / Apelido: `Notebook Suporte TI`  
- Modelo: `MacBook Air` (Fabricante: Apple, Categoria: Notebook)  
- Status: `Disponivel`  
- Localização: `Home office`  
- Data da Compra: `21/10/2026`  
- Valor (R$): `6700`  
- Notas: `Comprar Urgente`  

**Passos para Execução:**  
1. Acessar o sistema SentinelWeb e navegar até o menu lateral **OPERAÇÃO > ATIVOS**.  
2. Clicar no botão **"+ NOVO ATIVO"**.  
3. No modal "NOVO ATIVO", preencher os dados de entrada especificados acima.  
4. Clicar no botão **"Salvar Ativo"**.  
5. Observar o fechamento do modal e inspecionar a tabela de listagem de ativos.  

**Resultado Esperado:**  
- O ativo deve ser criado com sucesso no banco de dados com a chave de patrimônio `ATV-00001`.  
- O modal deve ser fechado e a tabela de ativos deve exibir a linha com o ativo recém-criado com status `DISPONÍVEL`, exibindo modelo, categoria, localização e valor de compra (`R$ 6.700,00`).  
- O totalizador do topo deve ser incrementado para: `1 ativo | Disponível 1 | Em uso 0`.  

**Resultado Obtido:**  
- O ativo foi cadastrado com sucesso. A tabela listou perfeitamente o registro `ATV-00001` com todas as colunas correspondentes e o contador geral indicou 1 ativo disponível.  

**Evidências de Execução:**  
- Formulário preenchido: [evidencias/CT01_formulario_preenchido.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Sentinel/evidencias/CT01_formulario_preenchido.png)  
  ![Formulário Preenchido](evidencias/CT01_formulario_preenchido.png)  
- Tabela com ativo cadastrado: [evidencias/CT01_lista_ativos_cadastrado.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Sentinel/evidencias/CT01_lista_ativos_cadastrado.png)  
  ![Tabela com Ativo](evidencias/CT01_lista_ativos_cadastrado.png)  

**Status:** Aprovado  

---

#### Caso de Teste 02: Validação Temporal de Data da Compra Futura e Inconsistência de Posse Manual

**Identificador:** CT-02  
**Requisitos Associados:** [RF-006](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Sentinel/Sentinel_Requisitos_Extraido.txt#L168) (Cadastro de ativos), [RN-003](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Sentinel/Sentinel_Requisitos_Extraido.txt#L353) (Status automático de posse) e [RN-004](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Sentinel/Sentinel_Requisitos_Extraido.txt#L356) (Responsável calculado)  
**Objetivo:** Verificar se o sistema valida a consistência cronológica da Data da Compra (impedindo datas futuras inexistentes) e se garante a integridade do ciclo de posse (impedindo que um ativo seja marcado como "Em uso" sem passar pela operação de entrega e sem possuir responsável).  

**Pré-condições:**  
1. Usuário logado na interface web do Sentinel.  
2. Acesso à tela de cadastro de ativos.  

**Dados de Entrada:**  
- Etiqueta gerada: `AVT-0002`  
- Número de Série: `45UP-FER`  
- Nome / Apelido: `TESTE`  
- Modelo: `Aspire 5` (Acer)  
- Status: `Em uso`  
- Localização: `- nenhum -`  
- Data da Compra: `21/05/2037` (Data no futuro, 11 anos à frente da data atual)  
- Valor (R$): `3200`  

**Passos para Execução:**  
1. Na tela de Ativos, clicar no botão **"+ NOVO ATIVO"**.  
2. Preencher o campo Número de Série com `"45UP-FER"`.  
3. No campo Status, selecionar manualmente `"Em uso"`.  
4. No campo Data da Compra, inserir a data futura `"21/05/2037"`.  
5. Clicar no botão **"Salvar Ativo"**.  
6. Observar o comportamento do sistema e o resultado na grade de ativos.  

**Resultado Esperado:**  
- O sistema deve realizar a validação temporal no frontend e backend, rejeitando o salvamento de um ativo com data de aquisição posterior à data corrente (`data_compra <= data_atual`).  
- Adicionalmente, conforme a regra **RN-003**, o status "Em uso" não deveria ser atribuível sem a operação formal de entrega (checkout) para uma pessoa ou posto (que calcula o responsável conforme **RN-004**).  

**Resultado Obtido:**  
- O sistema não aplicou nenhuma validação de limite temporal máximo, salvou o ativo com a data futura **21/05/2037** e gravou o status como **"EM USO"** na base de dados.  
- Na listagem, o ativo `AVT-0002` passou a constar ativo com compra em 2037 e marcado como "EM USO", porém com as colunas Localização e Responsável completamente vazias (`-`), violando a consistência temporal e de rastreabilidade de posse.  

**Evidências de Execução:**  
- Modal com data futura: [evidencias/DEF01_data_futura_modal.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Sentinel/evidencias/DEF01_data_futura_modal.png)  
  ![Data Futura Modal](evidencias/DEF01_data_futura_modal.png)  
- Tabela com ativo persistido: [evidencias/DEF01_data_futura_tabela.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Sentinel/evidencias/DEF01_data_futura_tabela.png)  
  ![Data Futura Tabela](evidencias/DEF01_data_futura_tabela.png)  

**Status:** Reprovado  

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Conforme preconizado na Fase 2 da instrução oficial, para o caso reprovado (**CT-02**), abre-se formalmente o seguinte registro de defeito:

### Defeito Detectado: DEF-01

**Título:** Ausência de validação temporal em Data da Compra permitindo datas futuras (ano 2037) e inconsistência de status "Em uso" desprovido de responsável  
**Caso de Teste Relacionado:** CT-02  

**Passos para Reprodução:**  
1. Acessar a tela de Ativos (`/ativos`) no SentinelWeb.  
2. Clicar no botão `+ NOVO ATIVO`.  
3. Preencher Número de Série (`45UP-FER`), Modelo (`Aspire 5`) e Valor (`3200`).  
4. No seletor de Status, escolher `"Em uso"`.  
5. No campo Data da Compra, informar uma data futura: `"21/05/2037"`.  
6. Clicar em `"Salvar Ativo"`.  
7. Inspecionar a linha gerada para o ativo `AVT-0002` na tabela principal de Ativos.  

**Resultado Esperado:**  
- O sistema deve emitir bloqueio impeditivo informando que *"A data de compra não pode ser superior à data atual"*.  
- O status do ativo recém-cadastrado deve iniciar compulsoriamente como "Disponível" (ou exigir operação de entrega para definição de posse, conforme as regras RN-003 e RN-004).  

**Resultado Obtido:**  
- O sistema gravou o ativo sem erros, consolidando no inventário corporativo uma aquisição com data em 21/05/2037 (11 anos no futuro) e com status "EM USO" sem nenhum responsável ou posto atribuído.  

**Evidência do Defeito:**  
- Arquivo: [DEF01_data_futura_tabela.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/Sentinel/evidencias/DEF01_data_futura_tabela.png)  
- *Descrição da evidência:* Captura de tela com destaque em retângulo vermelho comprovando o registro `AVT-0002` listado com status "EM USO", sem responsável e com a data de compra persistida em `21/05/2037`.  
![Evidência do Defeito DEF-01](evidencias/DEF01_data_futura_tabela.png)  

**Severidade:** Baixa (Falha de validação de dados de entrada que não derruba o sistema, mas compromete a integridade e auditoria contábil do inventário de TI).  
**Prioridade:** Baixa (Pode ser solucionado adicionando uma restrição `max={hoje}` no input HTML do formulário e validação de schema `z.date().max(new Date())` no backend).  
**Status:** Aberto  

---

## 4. CONCLUSÃO DA BATERIA DO SENTINEL

- **Total de Casos de Teste Executados:** 2  
- **Casos Aprovados:** 1 (50%)  
- **Casos Reprovados:** 1 (50%)  
- **Casos Bloqueados:** 0 (0%)  
- **Total de Defeitos Registrados:** 1 (DEF-01)  
- **Parecer Técnico:** O sistema Sentinel apresentou robustez e usabilidade intuitiva em seu tema escuro, com validação de unicidade de número de série funcional. O defeito identificado (DEF-01) representa uma oportunidade de melhoria simples na camada de validação de formulários (validação defensiva de datas futuras), atendendo de maneira completa aos objetivos pedagógicos e formais dos Blocos 3 e 4 da disciplina de Processo de Desenvolvimento de Software.
