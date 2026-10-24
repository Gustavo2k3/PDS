# Bateria de Testes de Software - PDS

**Projeto Avaliado:** NOMADE RUN – Um Projeto de Gestão e Gamificação de Corridas Urbanas  
**Versão:** 1.0  
**Data de Execução:** 23/10/2026  
**Autores do Sistema Avaliado:** Gabryel Gomes Bahmad Camapum e Mateus Augusto De Faria Brito  
**Responsável Técnico / Avaliador:** Gustavo de Almeida Sousa  
**Documento de Requisitos de Referência:** [NOMADE RUN - Um Projeto de Gestão e Gamificação de Corridas Urbanas.pdf](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/NomadeRun/NOMADE%20RUN%20-%20Um%20Projeto%20de%20Gest%C3%A3o%20e%20Gamifica%C3%A7%C3%A3o%20de%20Corridas%20Urbanas.pdf)  

---

## 1. APRESENTAÇÃO E OBJETIVO

Este documento formaliza a execução da **1ª Bateria de Testes de Software do sistema NOMADE RUN (PDS de Terceiros)**, realizada no protótipo funcional oficial construído em React Native com Expo SDK (`apps/mobile`), executado em ambiente web local via MapLibre GL e OpenFreeMap (`http://localhost:8081`), em estrita conformidade com as diretrizes do arquivo [instrução.md](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/instru%C3%A7%C3%A3o.md).

O objetivo dos ensaios consistiu em avaliar o fluxo de entrada e escolha de facção, os mecanismos de consentimento prévio de geolocalização e privacidade, a renderização do mapa geográfico territorial com divisão em hexágonos espaciais H3 e alertas de invasão, bem como a conformidade do fluxo de cadastro em relação às exigências de idade mínima e termos legais estipuladas na Especificação de Requisitos de Software (ERS).

Os casos de teste executados encontram-se especificados no Bloco 3 e a inconformidade identificada foi catalogada no Bloco 4 sob o registro formal de defeito **DEF-01**.

---

## 2. BLOCO 3: ESPECIFICAÇÃO E EXECUÇÃO DE TESTES

### 2.1 Resumo Geral da Execução

| ID do Teste | Requisito / Regra | Título do Cenário | Status Final |
| :--- | :--- | :--- | :---: |
| **CT-01** | RF-003, RNF-013 | Escolha de Facção no Primeiro Acesso e Termo de Consentimento de Localização | **Aprovado** |
| **CT-02** | RF-007, RF-009, RN-003 | Mapa de Território em Hexágonos H3 com Cores de Facções e Alerta de Invasão | **Aprovado** |
| **CT-03** | RF-001, RNF-013, Restrição 2.4 | Ausência de Validação de Idade Mínima de 16 Anos e Aceite de Termos de Uso no Cadastro | **Reprovado** |

---

### 2.2 Detalhamento dos Casos de Teste

#### Caso de Teste 01: Escolha de Facção no Primeiro Acesso e Termo de Consentimento de Localização

**Identificador:** CT-01  
**Requisitos Associados:** [RF-003](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/NomadeRun/NOMADE%20RUN%20-%20Um%20Projeto%20de%20Gest%C3%A3o%20e%20Gamifica%C3%A7%C3%A3o%20de%20Corridas%20Urbanas.pdf) (Escolha de Facção no Primeiro Acesso) e [RNF-013](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/NomadeRun/NOMADE%20RUN%20-%20Um%20Projeto%20de%20Gest%C3%A3o%20e%20Gamifica%C3%A7%C3%A3o%20de%20Corridas%20Urbanas.pdf) (Privacidade, consentimento separado e explícito para localização)  
**Objetivo:** Verificar se no primeiro acesso o aplicativo apresenta as quatro facções globais do jogo com seus respectivos padrões gráficos e cores acessíveis para daltônicos, permite a seleção da equipe e exibe a justificativa transparente do uso do GPS antes de solicitar permissão de localização ao usuário.  

**Pré-condições:**  
1. Aplicativo NOMADE RUN iniciado em primeiro acesso (`http://localhost:8081`).  
2. Estado do jogo sem facção definida (onboarding ativo).  

**Dados de Entrada:**  
- Nome informado: `Gustavo`  
- Seleção de Facção: `Neon Striders` (cor azul com padrão de hachura em listras)  

**Passos para Execução:**  
1. Acessar a tela inicial de boas-vindas do NOMADE RUN.  
2. Digitar o nome no campo "Como você quer ser chamado?" e clicar em **"Escolher meu time"**.  
3. Na tela "Escolha seu time", examinar a apresentação das 4 facções: *Neon Striders* (Ritmo e precisão), *Urban Coyotes* (Correm em matilha), *Night Owls* (Donos da madrugada) e *Volt Runners* (Resistência sem fim).  
4. Selecionar a facção *Neon Striders* e clicar em **"Continuar"**.  
5. Observar a tela "Para desenhar seu percurso" que esclarece o uso do GPS e a proteção de privacidade dos pontos residenciais.  

**Resultado Esperado:**  
- A aplicação deve exibir claramente os cartões das 4 facções com seus lemas, cores e símbolos hexagonais diferenciados por hachuras (garantindo acessibilidade a daltônicos conforme especificado no documento).  
- A escolha da facção deve ser persistida e o sistema deve apresentar a tela de aviso de privacidade e consentimento de localização antes de liberar o mapa principal.  

**Resultado Obtido:**  
- A tela de seleção de facção operou com perfeita resposta visual, permitindo selecionar a equipe desejada e avançando para a explicação transparente de privacidade do GPS com o botão de confirmação ativo.  

**Evidências de Execução:**  
- Tela de escolha de time com as 4 facções: [evidencias/CT01_escolha_faccao.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/NomadeRun/evidencias/CT01_escolha_faccao.png)  
  ![Escolha de Facção Nomade Run](evidencias/CT01_escolha_faccao.png)  
- Tela de consentimento de localização e privacidade: [evidencias/CT01_permissao_localizacao_privacidade.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/NomadeRun/evidencias/CT01_permissao_localizacao_privacidade.png)  
  ![Consentimento GPS Nomade Run](evidencias/CT01_permissao_localizacao_privacidade.png)  

**Status:** Aprovado  

---

#### Caso de Teste 02: Mapa de Território em Hexágonos H3 com Cores de Facções e Alerta de Invasão

**Identificador:** CT-02  
**Requisitos Associados:** [RF-007](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/NomadeRun/NOMADE%20RUN%20-%20Um%20Projeto%20de%20Gest%C3%A3o%20e%20Gamifica%C3%A7%C3%A3o%20de%20Corridas%20Urbanas.pdf) (Mapa de Território com hexágonos semitransparentes), [RF-009](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/NomadeRun/NOMADE%20RUN%20-%20Um%20Projeto%20de%20Gest%C3%A3o%20e%20Gamifica%C3%A7%C3%A3o%20de%20Corridas%20Urbanas.pdf) (Alerta de Invasão em território atacado) e [RN-003](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/NomadeRun/NOMADE%20RUN%20-%20Um%20Projeto%20de%20Gest%C3%A3o%20e%20Gamifica%C3%A7%C3%A3o%20de%20Corridas%20Urbanas.pdf) (Zona Sob Ataque)  
**Objetivo:** Verificar se a tela principal do aplicativo renderiza o mapa vetorial com a malha territorial de hexágonos espaciais H3 sobreposta, identificando os territórios de cada facção por cor/hachura, destacando zonas sob ataque e disponibilizando o botão de início de corrida e a barra de navegação com as 5 abas do sistema.  

**Pré-condições:**  
1. Onboarding de primeiro acesso concluído com sucesso.  
2. Navegador exibindo a tela principal do mapa de Goiânia (`http://localhost:8081`).  

**Dados de Entrada:**  
- Visualização da tela inicial do mapa pós-onboarding.  

**Passos para Execução:**  
1. Avançar da tela de permissão de localização para a tela principal do mapa.  
2. Observar a camada de hexágonos H3 projetada sobre os bairros de Goiânia (Setor Bueno, Marista, Jardim Goiás, Parque Flamboyant, etc.).  
3. Verificar a coloração e hachura de cada facção no mapa: azul (*Neon Striders*), verde (*Volt Runners*), laranja (*Urban Coyotes*) e rosa (*Night Owls*).  
4. Localizar a zona em disputa marcada com contorno hachurado em amarelo e asfalto.  
5. Observar o card de alerta de invasão no rodapé e o botão de ação principal.  
6. Avaliar a barra de navegação inferior contendo as cinco abas nativas (*Mapa, Arena, Atividades, Clube, Perfil*).  

**Resultado Esperado:**  
- O mapa deve exibir as zonas sem esconder os nomes das vias e pontos de referência.  
- Deve indicar no topo a facção ativa e o número de zonas dominadas.  
- A zona do Parque Flamboyant deve exibir contorno de alerta e o banner informativo inferior: *"Parque Flamboyant está sob ataque. Urban Coyotes avançando. Corra lá e ganhe pontos em dobro."*  
- O botão em destaque amarelo **"> Correr"** deve estar visível e funcional.  

**Resultado Obtido:**  
- O mapa foi renderizado com perfeição gráfica, alta fidelidade ao design system *Asfalto & Giz*, exibição nítida das malhas hexagonais de todas as 4 facções e apresentação exata do alerta de invasão com o botão de início de corrida em evidência.  

**Evidências de Execução:**  
- Mapa de território com hexágonos e alerta de invasão: [evidencias/CT02_mapa_territorio_zonas_ataque.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/NomadeRun/evidencias/CT02_mapa_territorio_zonas_ataque.png)  
  ![Mapa de Território Nomade Run](evidencias/CT02_mapa_territorio_zonas_ataque.png)  

**Status:** Aprovado  

---

#### Caso de Teste 03: Ausência de Validação de Idade Mínima de 16 Anos e Aceite de Termos de Uso no Cadastro

**Identificador:** CT-03  
**Requisitos Associados:** [RF-001](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/NomadeRun/NOMADE%20RUN%20-%20Um%20Projeto%20de%20Gest%C3%A3o%20e%20Gamifica%C3%A7%C3%A3o%20de%20Corridas%20Urbanas.pdf) (Autenticação e Cadastro com idade mínima de 16 anos e aceite legal), [RNF-013](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/NomadeRun/NOMADE%20RUN%20-%20Um%20Projeto%20de%20Gest%C3%A3o%20e%20Gamifica%C3%A7%C3%A3o%20de%20Corridas%20Urbanas.pdf) (Privacidade e conformidade com LGPD) e [Restrição Geral 2.4](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/NomadeRun/NOMADE%20RUN%20-%20Um%20Projeto%20de%20Gest%C3%A3o%20e%20Gamifica%C3%A7%C3%A3o%20de%20Corridas%20Urbanas.pdf) (Legislação e idade mínima de uso)  
**Objetivo:** Avaliar se o fluxo inicial de cadastro cumpre a exigência mandatória estipulada no RF-001 da ERS, que determina expressamente exigir a confirmação de idade mínima de 16 anos e o aceite explícito dos termos de uso e da política de privacidade antes de permitir o ingresso do usuário no sistema.  

**Pré-condições:**  
1. Aplicativo aberto na tela inicial de onboarding.  

**Dados de Entrada:**  
- Nome digitado no campo de identificação ou avanço direto no formulário.  

**Passos para Execução:**  
1. Acessar a tela inicial de primeiro acesso do aplicativo.  
2. Analisar os campos disponíveis no formulário de boas-vindas.  
3. Notar a presença unicamente do campo de texto "Como você quer ser chamado?" (`Seu nome`).  
4. Clicar no botão **"Escolher meu time"**.  
5. Constatar o avanço direto para as telas subsequentes sem qualquer questionamento de idade ou aceite de termos.  

**Resultado Esperado:**  
- Em estrita conformidade com o **RF-001** e com a **Restrição 2.4**, o sistema deve possuir campo para inserção/confirmação de data de nascimento ou checkbox explícito de declaração de idade igual ou superior a 16 anos, além de caixas de seleção obrigatórias para leitura e aceite dos Termos de Uso e da Política de Privacidade (LGPD). Usuários menores de 16 anos ou que não marquem os termos devem ser impedidos de ingressar na plataforma de rastreamento geográfico.  

**Resultado Obtido:**  
- A aplicação omitiu integralmente os controles de verificação de idade e consentimento legal. Qualquer usuário, inclusive crianças e menores desacompanhados, consegue avançar e ativar o rastreamento de localização sem jamais ter visualizado ou aceitado os termos de uso e sem confirmação etária, violando o requisito funcional **RF-001** e as diretrizes regulatórias descritas na especificação.  

**Evidências de Execução:**  
- Formulário de entrada sem idade mínima e sem termos de privacidade: [evidencias/DEF01_cadastro_sem_idade_termos.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/NomadeRun/evidencias/DEF01_cadastro_sem_idade_termos.png)  
  ![Omissão de Idade e Termos](evidencias/DEF01_cadastro_sem_idade_termos.png)  

**Status:** Reprovado  

---

## 3. BLOCO 4: REGISTRO E CLASSIFICAÇÃO DE DEFEITOS

Conforme preconizado na Fase 2 da instrução oficial, abre-se formalmente o seguinte registro de defeito:

### Defeito Detectado: DEF-01

**Título:** Omissão de validação de idade mínima (16 anos) e ausência de aceite obrigatório de Termos de Uso e Política de Privacidade no onboarding  
**Caso de Teste Relacionado:** CT-03  

**Passos para Reprodução:**  
1. Iniciar o aplicativo NOMADE RUN em estado limpo (`http://localhost:8081`).  
2. Na tela de boas-vindas, verificar as opções de entrada de dados.  
3. Preencher qualquer nome no campo "Como você quer ser chamado?" ou submeter sem preenchimento.  
4. Clicar no botão "Escolher meu time".  
5. Observar que o aplicativo transiciona imediatamente para a escolha de facção e posterior mapa de localização, sem solicitar data de nascimento, confirmação de 16 anos ou aceite de termos legais.  

**Resultado Esperado:**  
- O formulário de cadastro deve implementar a verificação mandatória descrita no **RF-001**: *"exigir, no cadastro, a confirmação de idade mínima de 16 anos e o aceite dos termos de uso e da política de privacidade"*, bloqueando o avanço de usuários menores de 16 anos para garantir conformidade legal com a LGPD e termos do serviço de geolocalização.  

**Resultado Obtido:**  
- A tela de entrada não contém campo de data de nascimento, declaração de maioridade e nenhum componente de aceite contratual/privacidade, liberando o acesso integral à plataforma para qualquer faixa etária sem registro de consentimento formal.  

**Causa Raiz Técnica:**  
- No arquivo `src/features/screens/onboarding-screen.tsx`, o estado inicial `boas-vindas` contempla unicamente um componente `TextInput` para captura do nome e um botão disparando `setStep('faccao')`, inexistindo validações de schema etário ou integração com caixas de consentimento de termos legais antes da invocação de `complete(name, faction)`.  

**Evidência do Defeito:**  
- Arquivo: [evidencias/DEF01_cadastro_sem_idade_termos.png](file:///c:/Users/guga2/PDS/StudyTrack/Bateria%20de%20testes/NomadeRun/evidencias/DEF01_cadastro_sem_idade_termos.png)  
- *Descrição da evidência:* Captura de tela do fluxo de entrada comprovando a ausência de campos de idade e de caixas de seleção de Termos de Uso e Política de Privacidade.  
![Evidência DEF-01 Nomade Run](evidencias/DEF01_cadastro_sem_idade_termos.png)  

**Severidade:** Média (Inconformidade regulatória e não atendimento a requisito funcional explícito do RF-001, sem provocar travamento de software).  
**Prioridade:** Média (Pode ser sanada com a adição de campos de data de nascimento e checkboxes obrigatórios no componente de onboarding).  
**Status:** Aberto  

---

## 4. CONCLUSÃO DA BATERIA DO NOMADE RUN

- **Total de Casos de Teste Executados:** 3  
- **Casos Aprovados:** 2 (66,7%)  
- **Casos Reprovados:** 1 (33,3%)  
- **Casos Bloqueados:** 0 (0%)  
- **Total de Defeitos Registrados:** 1 (DEF-01)  
- **Parecer Técnico:** O projeto NOMADE RUN demonstrou excepcional maturidade arquitetural e inovação conceitual. A identidade visual "Asfalto & Giz", o sistema de hexágonos espaciais H3, a renderização fluida no MapLibre GL com paleta adaptada para daltônicos (CT-01) e o ecossistema de disputa de territórios com alertas de invasão no mapa real de Goiânia (CT-02) comprovam elevado padrão de engenharia de software e gamificação. O apontamento catalogado no Bloco 4 (DEF-01) orienta a equipe a implementar os mecanismos obrigatórios de controle de idade e termos legais exigidos no RF-001, assegurando conformidade jurídica plena para além da excelência técnica já alcançada.
