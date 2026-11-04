
================================================================================
# ARQUIVO: Relatorio de Testes do StudyTrack - 2a Bateria.pdf
================================================================================

**Total de páginas:** 12

### Página 1

Relatório de Testes do StudyTrack: segunda 
bateria 
28 de outubro de 2026 
1. Introdução e objetivos 
Este relatório registra o reteste dos quatro defeitos da primeira bateria do StudyTrack e os defeitos 
novos encontrados na versão corrigida publicada em https://studytrack-pds.vercel.app. O que passou a 
funcionar fica como resolvido. O que continua falhando permanece aberto. Os casos novos desta 
semana são o comprovante em PDF, o tamanho do nome da matéria, a meta semanal e a duração da 
sessão manual. 
Item Informação 
Alunos Lucas Freitas Fé Silva, David Oliveira, Ricardo 
Gabriel, Maria Eduarda Viana 
Curso Engenharia de Software, 8º período, UNIFAN 
Disciplina Teste de Software 
Professora Dianne Dias 
Sistema avaliado StudyTrack, versão corrigida do painel publicado 
Ambiente https://studytrack-pds.vercel.app, conta de teste da 
ERS 
Data da execução 28 de outubro de 2026 
Oráculo ERS v1.0, de 10/10/2026, de Gustavo de Almeida 
Sousa 
 
Objetivo geral. Conferir se a correção fechou os defeitos da primeira bateria e registrar o que a versão 
nova ainda faz de errado. 
2. Metodologia e ambiente 
O teste foi feito pela interface do painel publicado, em 28/10/2026. Cada defeito antigo foi repetido com 
o mesmo oráculo da primeira bateria. Caso aprova do nesta semana fecha o defeito. Caso reprovado 
deixa o defeito aberto. Não foi criada sessão enorme de propósito: o histórico da conta já guardava 
duas sessões de 600000 minutos, e o campo foi lido para ver se havia teto. 
O que esta bateria cobre.  Reteste de F06 (lista de revisões), F02 (editar e arquivar) e F09 (modo 
escuro). Casos novos de F08 (PDF), do tamanho do nome, da meta semanal e da duração manual. A 
senha da conta de teste não é reproduzida aqui. Está na ERS. 
ID Funcionalidade nesta 
bateria 
Requisito Situação 
F02 Editar a matéria e 
arquivar a que tem 
sessão 
RF-002, RN-003 Reteste 
F06 Lista só do que já venceu RF-007 Reteste 
F08 Comprovante de horas 
em PDF 
RF-009 Novo 
F09 Modo escuro legível RNF-004 Reteste 
F10 Nome da matéria cabe na 
tela 
RNF-004, RF-002 Novo 

### Página 2

F11 Meta semanal de fato 
semanal 
RF-008 Novo 
F12 Duração manual com teto RF-005 Novo 
 
3. Especificação e execução dos testes 
O status de execução diz se o caso rodou. O status do teste diz se o obtido bateu com o esperado. 
Verde é aprovado. Vermelho é reprovado. 
Tabela 1. Casos da segunda bateria. 

### Página 3

Tabela 1, em continuação. 
ID Entrada Procedimentos Resultado 
Obtido 
Resultado 
Esperado 
Status de 
Execução 
Status do Teste Defeitos 
Identificados 
Observações 
CT01 F06, RF-007. 
Reteste do DF01. 
Lista Revisões 
Pendentes, em 
28/10/2026. 
1. Entrar. 2. Abrir 
Sessões. 3. Ler a 
data de cada item 
pendente. 4. 
Gravar uma 
sessão de 2 
minutos e reler a 
lista. 
As 11 datas vão 
de 23/10 a 28/10. 
Não há 29/10, 
20/11 nem 21/11. 
A sessão nova 
não colocou data 
futura na lista. 
Mostrar só revisão 
com data menor 
ou igual à de hoje. 
Executado Aprovado DF01 resolvido O item de 23/10 
ainda diz Revisão 
automátida. Os de 
27/10 já dizem 
Revisão 
automática. 
CT02 F02, RF-002. 
Reteste do DF02. 
Cartão da 
matéria. 
1. Criar QA 
Bateria2 2810. 2. 
Abrir Editar. 3. 
Trocar o nome 
para QA Bateria2 
editada. 4. Salvar. 
O lápis está no 
cartão. O nome 
gravado passou a 
QA Bateria2 
editada, id 43. 
A matéria pode 
ser editada. 
Executado Aprovado DF02 resolvido Criar, editar e 
arquivar estão no 
cartão. 
CT03 F02, RN-003. 
Reteste do DF03. 
Matéria id 43 com 
sessão de 2 
minutos. 
1. Gravar 2 
minutos na 
matéria. 2. 
Acionar Excluir. 3. 
Confirmar. 4. Abrir 
Arquivadas e a 
lista de sessões. 
O aviso diz que, 
se houver sessão, 
a matéria será 
arquivada. A 
matéria some. A 
sessão some. 
Arquivadas não 
lista QA Bateria2. 
Matéria com 
sessão não é 
apagada. O 
sistema arquiva e 
guarda o histórico. 
Executado Reprovado DF03 QA Valora 23-10 
aparece como 
Arquivada. O 
caminho de 
arquivar existe. O 
Excluir desta 
matéria não o 
usou. 
CT04 F09, RNF-004. 
Reteste do DF04. 
Botão Modo 
Escuro. 
1. Acionar Modo 
Escuro. 2. Ler o 
título Suas 
Matérias, o fundo 
e o menu. 
O botão passa a 
Modo Claro. O 
título fica branco 
no fundo escuro. 
O menu também 
escurece. 
O modo escuro 
deixa a tela 
legível. 
Executado Aprovado DF04 resolvido O modo foi 
desligado ao final. 
CT08 F08, RF-009. 
Botão Gerar 
Comprovante 
(PDF). 
1. No painel, 
acionar Gerar 
Comprovante 
(PDF). 
Nasce um PDF. O 
título é 
Declaração de 
Horas 
Complementares. 
O texto cita 20000 
horas e 23 
minutos. 
Gerar um 
comprovante em 
PDF com as 
horas por matéria. 
Executado Aprovado Nenhum O arquivo sai. O 
número alto é o 
defeito da meta e 
da duração, não 
da exportação. 
CT09 F10, RNF-004 e 
RF-002. Nome da 
matéria, sem 
limite no campo. 
1. Abrir Nova 
Matéria. 2. Ver o 
tamanho máximo 
do campo. 3. 
Salvar um nome 
de 139 
caracteres. 4. 
Medir o cartão do 
nome já existente, 
de 2508 
caracteres. 
O campo não tem 
máximo. O nome 
de 139 caracteres 
foi gravado (id 44) 
e depois excluído, 
porque não tinha 
sessão. O cartão 
do nome de 2508 
caracteres mede 
33763 px de 
largura numa área 
de 500 px. 
O nome cabe no 
cartão, no gráfico 
e na lista. 
Executado Reprovado DF05 A descrição desse 
cartão tem 4749 
caracteres. 
CT10 F11, RF-008. 
Meta semanal, 
campo Ajustar. 
1. Abrir Ajustar. 2. 
Informar 400 
horas. 3. Salvar. 
A meta vai para 
400 h. O cartão 
mostra 20000h 
A meta é da 
semana corrente 
e não passa das 
Executado Reprovado DF06 Depois do print a 
meta foi devolvida 
a 250 h, o valor 

### Página 4

4. Ler o cartão e a 
data de início da 
semana. 
23min / 400h e 
Batida (5000%). A 
semana continua 
começando em 
22/05/2026. O 
percentual usa o 
tempo total da 
conta. 
horas que uma 
semana tem. 
que estava na 
conta. 
CT11 F12, RF-005. 
Duração manual, 
campo sem teto. 
Histórico de 
26/10/2026. 
1. Abrir Sessões. 
2. Ler o máximo 
do campo de 
minutos. 3. Ler o 
histórico. 
O campo só 
recusa duração 
menor que 1 
minuto. O 
histórico mostra 
duas linhas de 
600000 min, em 
26 de out, 20:17. 
Uma sessão 
manual não grava 
uma duração de 
centenas de 
milhares de 
minutos. 
Executado Reprovado DF07 Estas duas linhas 
já estavam na 
conta. Esta 
bateria não as 
criou. A tela as 
exibe. 
 
Fonte: elaborado pelos autores (2026). 

### Página 5

4. Reteste dos defeitos da primeira bateria 
Três defeitos fecharam. Um continua aberto. O status Resolvido vale para esta versão, em 28/10/2026. 
ID Defeito da 1ª bateria Caso Resultado do reteste Status 
DF01 Revisões futuras 
aparecem como 
pendentes 
CT01 A lista ficou entre 
23/10 e 28/10 
Resolvido 
DF02 A matéria não pode 
ser editada 
CT02 O nome foi alterado e 
gravado 
Resolvido 
DF03 Matéria com sessão é 
apagada em vez de 
arquivada 
CT03 A matéria e a sessão 
sumiram 
Aberto 
DF04 O modo escuro deixa 
o título ilegível 
CT04 Título branco em 
fundo escuro 
Resolvido 
 
4.1 DF01. Resolvido. A lista não mostra revisão futura 
Campo Descrição 
Caso de teste CT01 
Funcionalidade F06 
Status Resolvido 
Requisitos impactados RF-007 
 
Resultado obtido. Em 28/10/2026 a lista pendente tem 11 itens, com datas 23/10, 24/10, 27/10 e 28/10 
(Figura 1). Não aparecem 29/10, 20/11 nem 21/11, que na primeira bateria entravam como pendentes. 
Uma sessão de 2 minutos gravada nesta semana não acrescentou data futura à lista. 
Observação. O item antigo de 23/10 ainda carrega o texto Revisão automátida. Os itens de 27/10 já 
saem como Revisão automática. O texto velho ficou no registro. Não foi aberto defeito novo por isso. 
 
Figura 1. CT01. Revisão pendente agendada para 28/10, a data de hoje. 
4.2 DF02. Resolvido. A matéria pode ser editada 
Campo Descrição 
Caso de teste CT02 
Funcionalidade F02 
Status Resolvido 
Requisitos impactados RF-002 
 
Resultado obtido. O cartão tem o lápis com o título Editar Matéria (RF -002). A matéria foi criada como 
QA Bateria2 2810 e salva de novo como QA Bateria2 editada, id 43 (Figura 2). 


### Página 6

 
Figura 2. CT02. Matéria id 43 com o nome editado. 
4.3 DF03. Aberto. Excluir ainda apaga a matéria que tem sessão 
Campo Descrição 
Caso de teste CT03 
Funcionalidade F02 
Severidade e prioridade Alta e Alta 
Status Aberto 
Requisitos impactados RN-003 
 
Passos para reproduzir.  1. Criar uma matéria. 2. Registrar 2 minutos nela. 3. Acionar Excluir. 4. 
Confirmar. 5. Abrir Arquivadas e o histórico de sessões. 
Resultado esperado.  Pela RN-003, matéria com sessão não é excluída de forma física. O sistema 
aplica is_archived = 1 e preserva o histórico. 
Resultado obtido.  O aviso agora diz: "Tem certeza que deseja excluir esta matéria? Caso possua 
sessões registradas, ela será arquivada para preservar o histórico acadêmico (RN -003)." Depois de 
confirmar, a matéria QA Bateria2 editada (id 4 3) sai da lista. A sessão de 2 minutos, id 57, também sai. 
Arquivadas não mostra essa matéria (Figura 3). Outras matérias da conta aparecem com a tarja 
Arquivada (Histórico preservado). O arquivamento existe. O Excluir desta matéria com sessão não o 
aplicou. 
Severidade Alta,  porque o histórico de estudo some, apesar do texto do aviso prometer o contrário. 
Prioridade Alta, porque a regra existe para guardar a sessão. 
Correção sugerida. Se a matéria tiver sessão, o Excluir grava is_archived = 1 e mantém a ses são. O 
aviso e o efeito precisam ser o mesmo. Refazer o CT03. 


### Página 7

 
Figura 3. CT03. Arquivadas guarda outras matérias. QA Bateria2 editada não está entre elas.  
4.4 DF04. Resolvido. O modo escuro deixa o título legível 
Campo Descrição 
Caso de teste CT04 
Funcionalidade F09 
Status Resolvido 
Requisitos impactados RNF-004 
 
Resultado obtido.  O botão muda para Modo Claro. O fundo da página fica escuro, o título Suas 
Matérias fica branco e o menu acompanha (Figura 4). Na primeira bateria o título ficava branco no fundo 
branco e só o miolo escurecia. 


### Página 8

 
Figura 4. CT04. Modo escuro ligado. O título é legível. O cartão de cima estoura a largura, e isso é o DF05.  
5. Defeitos novos 
ID Defeito Caso Severidade Prioridade Status 
DF05 O nome da 
matéria não tem 
limite e estoura a 
tela 
CT09 Alta Alta Aberto 
DF06 A meta semanal 
aceita 400 horas e 
usa o tempo total 
da conta 
CT10 Alta Alta Aberto 
DF07 A sessão manual 
aceita 600000 
minutos 
CT11 Alta Alta Aberto 
 
5.1 DF05. O nome da matéria não tem limite e estoura a tela 
Campo Descrição 
Caso de teste CT09 
Funcionalidade F10 


### Página 9

Técnica Valor limite 
Severidade e prioridade Alta e Alta 
Status Aberto 
Requisitos impactados RNF-004, RF-002, RF-008, RF-009 
 
Passos para reproduzir.  1. Abrir Nova Matéria. 2. Observar que o campo Nome não tem tamanho 
máximo. 3. Salvar um nome longo. 4. Abrir o cartão, o gráfico do painel e a lista de sessão. 
Resultado esperado. O nome cabe no cartão, na legenda do gráfico e na lista, sem invadir o res tante 
da tela. 
Resultado obtido. O campo aceita qualquer tamanho. Um nome de 139 caracteres foi gravado (id 44) 
e, como não tinha sessão, foi excluído em seguida. Na conta já existe a matéria id 32, com nome de 
2508 caracteres e descrição de 4749. O cartão dessa matéria tem área visível de 500 px e conteúdo de 
33763 px (Figura 5). O mesmo nome entra na legenda do painel, na lista de Registrar Sessão e no PDF. 
Severidade Alta, porque o painel, a lista e o comprovante deixam de ser lidos. Prioridade Alta, por que 
um único nome quebra várias telas. 
Correção sugerida. Limitar o nome e a descrição, e cortar o texto do cartão com reticências. Refazer o 
CT09. 
 
Figura 5. CT09. O nome da matéria id 32 não cabe no cartão. 
5.2 DF06. A meta semanal aceita 400 horas e usa o tempo total da conta 
Campo Descrição 
Caso de teste CT10 
Funcionalidade F11 
Técnica Valor limite 
Severidade e prioridade Alta e Alta 
Status Aberto 
Requisitos impactados RF-008 
 
Passos para reproduzir. 1. No painel, abrir Ajustar. 2. Informar 400 no campo de horas por semana. 3. 
Salvar. 4. Ler o cartão Meta Semanal. 
Resultado esperado. Pela RF-008, o painel mostra o progresso da meta semanal. Uma semana tem 
no máximo 168 horas. A conta usa só os minutos desta semana. 
Resultado obtido.  O campo não tem máximo. 400 foi gravado, o que dá 24000 minutos. O cartão 
passou a 20000h 23min / 400h, com o texto Batida (5000%) (Figura 6). A data de início da semana 
permaneceu 22/05/2026. O percentual divide o tempo to tal da conta pela meta. Entram sessões de 


### Página 10

21/10, 22/10 e 23/10, anteriores a esta semana, e as duas sessões de 600000 minutos. Depois do print 
a meta foi devolvida a 250 horas, valor que a conta já tinha. 
Severidade Alta,  porque o painel declara a meta bat ida com um número que não é da semana. 
Prioridade Alta, porque o cartão é a leitura principal do progresso. 
Correção sugerida. Recusar meta acima de 168 horas. Somar só as sessões da semana corrente e 
avançar a data de início quando a semana vira. Refazer o CT10. 
 
Figura 6. CT10. Meta de 400 horas marcada como batida em 5000%. 
5.3 DF07. A sessão manual aceita 600000 minutos 
Campo Descrição 
Caso de teste CT11 
Funcionalidade F12 
Técnica Valor limite 
Severidade e prioridade Alta e Alta 
Status Aberto 
Requisitos impactados RF-005, RF-008 
 
Passos para reproduzir.  1. Abrir Sessões. 2. Ver o campo Duração (minutos). 3. Descer ao Histórico 
Recente. 
Resultado esperado.  A duração manual tem um teto compatível com uma sessão de estudo. O 
histórico não exibe centenas de milhares de minutos numa linha. 
Resultado obtido.  O campo não tem máximo. A única trava é a RN -004, que recusa menos de 1 
minuto. O histórico mostra duas linhas de 600000 min em 26 de out, 20:17 (Figura 7). Essas linhas já 
estavam na con ta compartilhada. Esta bateria não as criou, para não piorar o painel. A tela corrigida 
continua a exibi-las, e a soma delas é o que leva o tempo total a 20000h 23min. 
Severidade Alta, porque duas linhas dominam o tempo total, a meta e o PDF. Prioridade Alta, porque o 
número do painel deixa de servir. 
Correção sugerida.  Recusar duração manual acima de um teto, por exemplo 12 horas. Refazer o 
CT11. A lista de matéria do mesmo formulário também oferece matérias já arquivadas, como 
Algoritmos. Isso ficou anotado e não virou defeito separado nesta bateria. 


### Página 11

 
Figura 7. CT11. Histórico com duas sessões de 2 minutos e uma linha de 600000 min.  
6. Análise dos resultados 
Métricas desta bateria. Foram executados 8 casos. 4 foram aprovados (CT01, CT02, CT04 e CT08) e 
4 foram reprovados (CT03, CT09, CT10 e CT11). A taxa de aprovação desta amostra é 4 em 8, 50%. 
Métrica Valor 
Casos de teste executados 8 
Casos aprovados 4 (CT01, CT02, CT04, CT08) 
Casos reprovados 4 (CT03, CT09, CT10, CT11) 
Defeitos da 1ª bateria resolvidos 3 (DF01, DF02, DF04) 
Defeitos da 1ª bateria ainda abertos 1 (DF03) 
Defeitos novos 3 (DF05, DF06, DF07) 
Taxa de aprovação nesta bateria 50% (4/8) 
 
Leitura. A lista de revisões, a edição da matéria e o modo escuro foram corrigidos. A exclusão da 
matéria com sessão mudou o texto do aviso e continuou apagando o histórico. Os três defeitos novos 
se encontram no mesmo lugar: um nome sem tamanho e uma duração sem teto fazem o painel, a meta 
e o PDF mostrarem 20000 horas. 


### Página 12

Ordem sugerida de correção.  Primeiro o DF03, porque apaga histórico. Depois o DF07, porque a 
duração de 600000 minutos alimenta o número do painel. Em seguida o DF06 e o DF05. 
7. Limitações, conclusão e referências 
Limitações. Oito casos, no painel publicado, em 28/10/2026, na conta de teste da ERS. Essa conta é 
compartilhada: o nome de 2508 caracteres e as sessões de 600000 minutos já estavam nela. A matéria 
criada para o reteste, e a sessão de 2 m inutos ligada a ela, foram apagadas pelo próprio DF03. A 
matéria de 139 caracteres, sem sessão, foi excluída de propósito ao final do CT09. A meta foi devolvida 
a 250 horas depois do print. Não houve teste de celular, de tempo de resposta, de BCrypt nem de  
isolamento entre contas. 
Conclusão. Dos quatro defeitos da primeira bateria, três estão resolvidos e um permanece aberto. A 
segunda bateria acrescenta três defeitos, todos com print. A próxima rodada pode refazer o CT03, o 
CT09, o CT10 e o CT11. 
ISTQB. Certified Tester Foundation Level Syllabus, versão 4.0.1. 
ISO/IEC 25010. Modelo de qualidade do produto. 
Sousa, Gustavo de Almeida. Especificação de Requisitos de Software do StudyTrack, versão 1.0, de 
10/10/2026 (RF-002, RF-005, RF-007, RF-008, RF-009, RN-003 e RNF-004). 
Roteiro de avaliação da disciplina de Teste de Software, UNIFAN. 


================================================================================
# ARQUIVO: StudyTrack - 2º Bateria de testes.pdf
================================================================================

**Total de páginas:** 9

### Página 1

Alunos:
 
Alexandry
 
Vieira
 
Garcia,
 
Phelipe
 
Vieira
 
Guimarães,
 
Iury
 
Rodrigues
 
Correia
 
de
 
Siqueira,
 
Letícia
 
Rezende
 
Souza
 
 
2ª
 
Bateria
 
de
 
Testes
 
do
 
PDS
 
-
 
StudyTrack
 
 
Bloco
 
1
 
—
 
Caracterização
 
do
 
Sistema
 
 
1.
 
Nome
 
do
 
sistema
 
StudyTrack
 
—
 
Sistema
 
de
 
Gestão
 
de
 
Acompanhamento
 
de
 
Estudos
 
 
2.
 
Objetivo
 
do
 
sistema
 
Aplicação
 
web
 
para
 
estudantes
 
de
 
ensino
 
superior,
 
vestibulandos
 
e
 
concurseiros
 
gerenciarem
 
suas
 
rotinas
 
de
 
estudo.
 
Permite
 
planejar
 
matérias
 
e
 
tarefas,
 
cronometrar
 
sessões
 
de
 
estudo,
 
aplicar
 
automaticamente
 
o
 
método
 
científico
 
de
 
repetição
 
espaçada
 
(revisões
 
em
 
1,
 
7
 
e
 
30
 
dias),
 
visualizar
 
o
 
desempenho
 
em
 
dashboard
 
analítico
 
e
 
exportar
 
comprovantes
 
de
 
horas
 
em
 
PDF.
 
 
3.
 
Principais
 
funcionalidades
 
-
 
Autenticação
 
segura
 
por
 
e-mail/senha
 
com
 
token
 
JWT.
 
-
 
CRUD
 
de
 
matérias
 
(nome,
 
cor,
 
arquivamento).
 
-
 
CRUD
 
de
 
tarefas
 
vinculadas
 
às
 
matérias,
 
com
 
prazo
 
e
 
carga
 
horária.
 
-
 
Cronômetro
 
interativo
 
de
 
sessões
 
de
 
estudo.
 
-
 
Agendamento
 
automático
 
de
 
revisões
 
(1,
 
7
 
e
 
30
 
dias
 
após
 
a
 
sessão).
 
-
 
Listagem
 
de
 
revisões
 
diárias
 
com
 
marcação
 
de
 
concluídas.
 
-
 
Dashboard
 
analítico
 
(meta
 
semanal,
 
gráfico
 
pizza
 
por
 
matéria).
 
-
 
Exportação
 
de
 
comprovante
 
acadêmico
 
em
 
PDF.
 
 
Informações
 
técnicas
 
(contexto
 
para
 
teste)
 
-
 
URL
 
de
 
produção:
 
https://studytrack-pds.vercel.app/login
 
-
 
Credencial
 
de
 
teste
 
fornecida
 
pelo
 
autor:
 
usuarioteste@gmail.com
 
/
 
teste123
 
-
 
Autor
 
do
 
PDS:
 
Gustavo
 
de
 
Almeida
 
Sousa
 
-
 
Stack:
 
React
 
(SPA)
 
+
 
Node.js
 
(API
 
REST)
 
+
 
PostgreSQL
 
+
 
JWT
 
+
 
BCrypt
 
+
 
Tailwind
 
CSS,
 
hospedado
 
em
 
Vercel
 
(serverless).
 
-
 
Versão
 
da
 
ERS:
 
1.0
 
—
 
10/10/2026.
 
 
 
Bloco
 
3:
 
Especificação
 
e
 
Execução
 
dos
 
Testes
 

### Página 2

 
 
 
 
Bloco
 
4
 
–
 
Registro
 
de
 
Defeitos
 
 
Defeito
 
01
 
 
Título:
 
Cronômetro
 
de
 
sessão
 
descarta
 
os
 
segundos
 
ao
 
salvar
 
—
 
duração
 
persistida
 
com
 
precisão
 
em
 
minutos
 
inteiros
 
apenas.
 
Passos
 
para
 
Reprodução:
 
1.
 
Autenticar
 
no
 
sistema
 
(`usuarioteste@gmail.com`).
 
2.
 
Acessar
 
a
 
aba
 
"Sessões".
 
3.
 
Selecionar
 
a
 
matéria
 
"Algoritmos
 
e
 
Estruturas
 
de
 
Dados".
 
4.
 
Iniciar
 
o
 
cronômetro
 
(botão
 
Play).
 
5.
 
Aguardar
 
aproximadamente
 
2
 
minutos
 
e
 
5
 
segundos.
 
6.
 
Encerrar
 
a
 
sessão
 
(botão
 
Stop)
 
e
 
confirmar
 
o
 
salvamento.
 
7.
 
Observar
 
o
 
registro
 
criado
 
no
 
"Histórico
 
Recente".
 


### Página 3

Resultado
 
Esperado:
 
Conforme
 
o
 
RF-005
 
da
 
ERS,
 
o
 
sistema
 
deve
 
registrar
 
a
 
sessão
 
com
 
a
 
duração
 
correta
 
(±1
 
s)
 
na
 
tabela
 
de
 
estudos,
 
associada
 
à
 
matéria
 
e
 
ao
 
usuário
 
logado.
 
Resultado
 
Obtido:
 
O
 
cronômetro
 
exibe
 
`00:02:06`
 
no
 
momento
 
do
 
encerramento,
 
mas
 
o
 
registro
 
gravado
 
no
 
histórico
 
recente
 
mostra
 
apenas
 
"2
 
min",
 
descartando
 
os
 
6
 
segundos.
 
A
 
granularidade
 
do
 
dado
 
persistido
 
é
 
de
 
minutos
 
inteiros,
 
violando
 
a
 
precisão
 
exigida.
 
Evidência
 
do
 
Defeito
:
 
 
 
 
Severidade:
 
Média
 
—
 
o
 
sistema
 
não
 
cumpre
 
a
 
precisão
 
especificada;
 
afeta
 
a
 
confiabilidade
 
do
 
RF-007
 
(painel
 
analítico)
 
e
 
das
 
métricas
 
agregadas.
 
Prioridade:
 
Média
 
—
 
não
 
bloqueia
 
o
 
uso,
 
mas
 
distorce
 
todas
 
as
 
agregações
 
de
 
tempo.
 
Status:
 
Aberto.
 
Casos
 
de
 
teste
 
relacionados
:
 
CT03.
 
Requisitos
 
impactados:
 
RF-005
 
(Cronômetro
 
de
 
Sessão),
 
RF-007
 
(Painel
 
analítico
 
—
 
métricas
 
derivadas).
 
 
Defeito
 
02
 
 
Título:
 
Revisões
 
espaçadas
 
são
 
criadas
 
de
 
forma
 
desorganizada
 
e
 
sem
 
orientação
 
ao
 
usuário.
 
Passos
 
para
 
Reprodução:
 
1.
 
Autenticar
 
no
 
sistema.
 
2.
 
Gravar
 
uma
 
sessão
 
válida
 
(duração
 
≥
 
1
 
min)
 
em
 
uma
 
matéria.
 
3.
 
Acessar
 
a
 
tela
 
"Sessões"
 
/
 
"Revisões"
 
logo
 
em
 
seguida.
 
4.
 
Observar
 
a
 
lista
 
"Revisões
 
Pendentes".
 


### Página 4

Resultado
 
Esperado:
 
Conforme
 
o
 
RF-006
 
da
 
ERS,
 
o
 
sistema
 
deve
 
agendar
 
automaticamente
 
3
 
revisões
 
(data
 
da
 
sessão
 
+
 
1
 
dia,
 
+
 
7
 
dias
 
e
 
+
 
30
 
dias),
 
associadas
 
à
 
matéria
 
da
 
sessão,
 
organizadas
 
em
 
ordem
 
cronológica
 
e
 
com
 
indicação
 
clara
 
de
 
qual
 
revisão
 
o
 
usuário
 
deve
 
executar.
 
Resultado
 
Obtido
:
 
O
 
sistema
 
cria
 
revisões
 
automaticamente,
 
porém
 
elas
 
aparecem
 
**desorganizadas**
 
na
 
agenda
 
(sem
 
respeitar
 
a
 
ordem
 
+1d
 
/
 
+7d
 
/
 
+30d)
 
e
 
**sem
 
qualquer
 
orientação**
 
ao
 
usuário
 
sobre
 
quando
 
ou
 
como
 
executar
 
cada
 
revisão.
 
Os
 
cartões
 
se
 
misturam
 
a
 
revisões
 
manuais
 
e
 
exibem
 
rótulos
 
inconsistentes,
 
dificultando
 
a
 
identificação
 
do
 
que
 
é
 
"próxima
 
revisão"
 
vs.
 
"pendente
 
antiga".
 
Evidência
 
do
 
Defeito
:
 
 
 
 
Severidade:
 
Média
 
—
 
compromete
 
a
 
usabilidade
 
do
 
núcleo
 
pedagógico
 
do
 
produto
 
(repetição
 
espaçada).
 
Prioridade:
 
Média
 
—
 
RF-006
 
é
 
uma
 
funcionalidade
 
central;
 
a
 
organização
 
adequada
 
da
 
agenda
 
é
 
essencial
 
para
 
o
 
valor
 
do
 
produto.
 
Status:
 
Aberto.
 
Casos
 
de
 
teste
 
relacionados
:
 
CT05.
 
Requisitos
 
impactados
:
 
RF-006
 
(Repetição
 
espaçada),
 
RNF-005
 
(Usabilidade
 
—
 
orientação
 
ao
 
usuário).
 
 
Defeito
 
03
 
 
Título:
 
Dashboard
 
exibe
 
totais
 
em
 
formato
 
corrompido
 
e
 
gráfico
 
de
 
pizza
 
em
 
cor
 
única,
 
sem
 
tooltip
 
de
 
porcentagem.
 
Passos
 
para
 
Reprodução:
 


### Página 5

1.
 
Autenticar
 
com
 
um
 
usuário
 
que
 
já
 
tenha
 
sessões
 
gravadas
 
em
 
múltiplas
 
matérias.
 
2.
 
Acessar
 
a
 
tela
 
"Painel"
 
(Dashboard).
 
3.
 
Observar
 
os
 
indicadores
 
"Tempo
 
Total"
 
e
 
"Meta
 
Semanal".
 
4.
 
Observar
 
o
 
gráfico
 
"Distribuição
 
de
 
Estudos"
 
(formato
 
pizza).
 
5.
 
Passar
 
o
 
cursor
 
sobre
 
o
 
gráfico
 
tentando
 
ver
 
a
 
porcentagem
 
por
 
fatia.
 
Resultado
 
Esperado:
 
Conforme
 
o
 
RF-008
 
da
 
ERS,
 
o
 
Dashboard
 
deve
 
apresentar:
 
(a)
 
tempo
 
total
 
agregado
 
em
 
formato
 
legível
 
de
 
horas/minutos;
 
(b)
 
percentual
 
de
 
progresso
 
coerente
 
da
 
meta
 
semanal;
 
(c)
 
gráfico
 
de
 
pizza
 
com
 
uma
 
cor
 
distinta
 
por
 
matéria
 
e
 
tooltip
 
exibindo
 
a
 
proporção
 
percentual
 
de
 
tempo
 
dedicado.
 
Resultado
 
Obtido:
 
O
 
"Tempo
 
Total"
 
é
 
renderizado
 
como
 
"20000h
 
27min"
 
(texto
 
corrompido
 
pela
 
injeção
 
de
 
dados
 
de
 
teste,
 
mas
 
sem
 
truncamento
 
ou
 
saneamento
 
por
 
parte
 
do
 
frontend).
 
A
 
"Meta
 
Semanal"
 
exibe
 
"20000h
 
27min
 
/
 
250h"
 
com
 
o
 
indicador
 
"Batida!
 
(8000%)",
 
confirmando
 
ausência
 
de
 
limite
 
ou
 
formatação
 
defensiva.
 
O
 
gráfico
 
de
 
pizza
 
aparece
 
monocromático
 
(uma
 
cor
 
única)
 
mesmo
 
havendo
 
matérias
 
distintas,
 
e
 
passar
 
o
 
cursor
 
sobre
 
o
 
gráfico
 
não
 
exibe
 
tooltip
 
de
 
porcentagem.
 
Evidência
 
do
 
Defeito:
 
 
 
Severidade:
 
Alta
 
—
 
a
 
tela
 
central
 
do
 
produto
 
fica
 
ilegível
 
quando
 
o
 
dado
 
tem
 
alta
 
magnitude
 
e
 
as
 
diferenças
 
entre
 
matérias
 
ficam
 
invisíveis.
 
Prioridade:
 
Alta
 
—
 
RF-008
 
é
 
prioridade
 
Alta
 
na
 
ERS;
 
afeta
 
a
 
entrega
 
de
 
valor
 
principal.
 
Status:
 
Aberto.
 
Casos
 
de
 
teste
 
relacionados:
 
CT07.
 
Requisitos
 
impactados:
 
RF-008
 
(Painel
 
analítico),
 
RNF-005
 
(Usabilidade
 
—
 
legibilidade
 
de
 
dados).
 
 
Defeito
 
04
 
 


### Página 6

Título:
 
Exportação
 
em
 
PDF
 
gera
 
arquivo
 
desconfigurado
 
—
 
cabeçalho
 
de
 
colunas
 
quebrado
 
em
 
vertical
 
e
 
formatação
 
de
 
horas
 
incorreta.
 
Passos
 
para
 
Reprodução:
 
1.
 
Autenticar
 
no
 
sistema.
 
2.
 
Acessar
 
o
 
Dashboard.
 
3.
 
Clicar
 
em
 
"Gerar
 
Comprovante
 
(PDF)"
 
(ou
 
equivalente).
 
4.
 
Abrir
 
o
 
PDF
 
gerado.
 
5.
 
Observar
 
o
 
cabeçalho
 
das
 
colunas
 
de
 
dados
 
e
 
os
 
valores
 
de
 
minutos/horas.
 
Resultado
 
Esperado:
 
Conforme
 
o
 
RF-009
 
da
 
ERS,
 
o
 
sistema
 
deve
 
gerar
 
um
 
PDF
 
formatado
 
contendo
 
o
 
extrato
 
de
 
horas
 
dedicadas
 
por
 
matéria,
 
com
 
cabeçalho
 
legível
 
identificando
 
o
 
usuário
 
e
 
colunas
 
de
 
minutos
 
cursados
 
/
 
equivalente
 
em
 
horas
 
em
 
layout
 
tabular
 
adequado.
 
Resultado
 
Obtido:
 
O
 
PDF
 
é
 
gerado
 
e
 
o
 
download
 
é
 
disparado
 
corretamente,
 
porém
 
o
 
cabeçalho
 
das
 
colunas
 
"Minutos
 
Cursados"
 
e
 
"Equivalente
 
em
 
Horas"
 
aparece
 
quebrado
 
letra
 
por
 
letra
 
em
 
vertical
 
(uma
 
letra
 
por
 
linha),
 
tornando-o
 
ilegível.
 
A
 
coluna
 
"Equivalente
 
em
 
Horas"
 
exibe
 
os
 
valores
 
no
 
formato
 
4
 
minutos,
 
não
 
em
 
horas.
 
A
 
primeira
 
linha
 
da
 
tabela
 
—
 
ocupada
 
por
 
um
 
registro
 
de
 
teste
 
com
 
nome
 
muito
 
longo
 
—
 
não
 
sofre
 
truncamento,
 
estourando
 
o
 
layout.
 
Evidência
 
do
 
Defeito:
 
 
 
 
Severidade:
 
Alta
 
—
 
o
 
entregável
 
final
 
(comprovante
 
de
 
horas)
 
fica
 
inutilizável
 
para
 
o
 
propósito
 
previsto
 
na
 
ERS.
 


### Página 7

Prioridade:
 
Alta
 
—
 
RF-009
 
é
 
a
 
materialização
 
externa
 
dos
 
dados
 
do
 
sistema;
 
afeta
 
a
 
credibilidade
 
do
 
produto.
 
Status:
 
Aberto.
 
Casos
 
de
 
teste
 
relacionados:
 
CT08.
 
Requisitos
 
impactados:
 
RF-009
 
(Exportação
 
PDF),
 
RNF-005
 
(Usabilidade).
 
 
Defeito
 
05
 
 
Título:
 
Rota
 
protegida
 
renderiza
 
página
 
em
 
branco
 
quando
 
acessada
 
sem
 
autenticação,
 
em
 
vez
 
de
 
redirecionar
 
para
 
/login
 
ou
 
devolver
 
401.
 
Passos
 
para
 
Reprodução:
 
1.
 
Encerrar
 
a
 
sessão
 
(logout)
 
ou
 
abrir
 
uma
 
guia
 
anônima
 
no
 
navegador.
 
2.
 
Colar
 
manualmente
 
a
 
URL
 
`https://studytrack-pds.vercel.app/dashboard`
 
na
 
barra
 
de
 
endereços
 
e
 
pressionar
 
Enter.
 
3.
 
Observar
 
a
 
resposta.
 
Resultado
 
Esperado:
 
Conforme
 
o
 
RNF-002
 
e
 
o
 
RN-001
 
da
 
ERS,
 
o
 
sistema
 
deve
 
**impedir
 
o
 
acesso**
 
à
 
rota
 
protegida
 
—
 
redirecionando
 
para
 
`/login`
 
ou
 
devolvendo
 
erro
 
401.
 
Em
 
nenhuma
 
hipótese
 
dados
 
protegidos
 
devem
 
ser
 
exibidos.
 
Resultado
 
Obtido:
 
O
 
sistema
 
**não
 
redireciona
 
nem
 
retorna
 
erro**
 
—
 
a
 
página
 
carrega
 
como
 
uma
 
tela
 
totalmente
 
em
 
branco,
 
sem
 
qualquer
 
mensagem,
 
redirecionamento
 
ou
 
tratamento
 
visual
 
de
 
"acesso
 
negado".
 
O
 
usuário
 
fica
 
preso
 
num
 
estado
 
silencioso
 
que
 
não
 
indica
 
se
 
o
 
problema
 
é
 
falta
 
de
 
permissão,
 
erro
 
de
 
carregamento
 
ou
 
URL
 
inválida.
 
Evidência
 
do
 
Defeito:
 
 
 
Severidade:
 
Média
 
—
 
o
 
acesso
 
não
 
é
 
concedido
 
(não
 
há
 
vazamento
 
de
 
dado
 
protegido),
 
mas
 
a
 
UX
 
falha
 
ao
 
não
 
informar
 
o
 
usuário.
 
Prioridade:
 
Média
 
—
 
risco
 
de
 
usuário
 
acreditar
 
que
 
o
 
produto
 
está
 
quebrado
 
quando,
 
na
 
verdade,
 
está
 
apenas
 
desautenticado.
 
Status:
 
Aberto.
 
Casos
 
de
 
teste
 
relacionados:
 
CT09.
 
Requisitos
 
impactados:
 
RNF-002
 
(Proteção
 
de
 
rotas),
 
RN-001
 
(Controle
 
de
 
acesso),
 
RNF-005
 
(Usabilidade
 
—
 
feedback
 
de
 
erros).
 


### Página 8

Defeito
 
06
 
 
Título:Menu
 
de
 
ações
 
da
 
matéria
 
fica
 
oculto
 
/
 
inacessível
 
quando
 
o
 
nome
 
da
 
matéria
 
é
 
longo.
 
Passos
 
para
 
Reprodução:
 
1.
 
Autenticar
 
no
 
sistema.
 
2.
 
Acessar
 
a
 
tela
 
"Matérias".
 
3.
 
Criar
 
(ou
 
localizar)
 
uma
 
matéria
 
com
 
nome
 
extenso
 
(>50
 
caracteres).
 
4.
 
Observar
 
o
 
card
 
da
 
matéria
 
na
 
listagem.
 
5.
 
Tentar
 
acionar
 
o
 
menu
 
de
 
ações
 
(editar
 
/
 
arquivar
 
/
 
excluir)
 
do
 
card.
 
Resultado
 
Esperado:
 
Conforme
 
o
 
RF-002
 
da
 
ERS,
 
toda
 
matéria
 
ativa
 
deve
 
expor
 
ações
 
de
 
**editar,
 
arquivar
 
e
 
excluir**.
 
O
 
menu
 
dessas
 
ações
 
deve
 
estar
 
sempre
 
acessível,
 
independentemente
 
do
 
comprimento
 
do
 
nome
 
da
 
matéria.
 
Resultado
 
Obtido:
 
Quando
 
o
 
nome
 
da
 
matéria
 
excede
 
o
 
espaço
 
do
 
card,
 
o
 
layout
 
empurra
 
o
 
menu
 
de
 
ações
 
para
 
fora
 
da
 
área
 
visível
 
(ou
 
o
 
oculta
 
completamente),
 
**impedindo
 
o
 
acesso**
 
aos
 
botões
 
de
 
editar,
 
arquivar
 
e
 
excluir
 
pela
 
UI.
 
A
 
única
 
forma
 
de
 
operar
 
essa
 
matéria
 
passa
 
a
 
ser
 
acessar
 
seu
 
detalhe
 
ou
 
recriá-la
 
com
 
nome
 
menor.
 
Evidência
 
do
 
Defeito:
 
 
 
Severidade:
 
Média
 
—
 
a
 
funcionalidade
 
existe
 
no
 
sistema,
 
mas
 
se
 
torna
 
inacessível
 
para
 
uma
 
categoria
 
de
 
dados
 
válida.
 
Prioridade:
 
Média
 
—
 
pode
 
ser
 
contornado
 
reduzindo
 
o
 
nome,
 
mas
 
quebra
 
a
 
RNF-005.
 
Status:
 
Aberto.
 
Casos
 
de
 
teste
 
relacionados:
 
CT10.
 
Requisitos
 
impactados:
 
RF-002
 
(Gestão
 
de
 
matérias),
 
RNF-005
 
(Usabilidade
 
—
 
ações
 
sempre
 
acessíveis)..
 
 
Bloco
 
5
 
–
 
Métricas
 
de
 
Qualidade
 
 
Resumo
 
da
 
bateria
 
(Semana
 
1)
 
Métrica
  
 
Valor
 
Casos
 
de
 
teste
 
executados
 
 
10
 
Casos
 
Aprovados
 
 
4
 
(CT01,
 
CT02,
 
CT04,
 
CT06)
 


### Página 9

Casos
 
Reprovados
 
6
 
(CT03,
 
CT05,
 
CT07,
 
CT08,
 
CT09,
 
CT10)
 
Defeitos
 
documentados
 
 
6
 
(DF01,
 
DF02,
 
DF03,
 
DF04,
 
DF05,
 
DF06)
 
Taxa
 
de
 
aprovação
 
(nesta
 
bateria)
 
40%
 
(4/10)
 
 
 


================================================================================
# ARQUIVO: StudyTrack — Bateria de Teste v2.pdf
================================================================================

**Total de páginas:** 3

### Página 1

StudyTrack — Bateria de Teste V.2
29 de Outubro de 2026 · Paulo Eduardo Almeida e João Pedro Azevedo
Foram executados 5 casos de teste exploratórios na versão web do StudyTrack: 3 aprovados e 2 
reprovados, gerando 2 defeitos (1 de severidade Alta e 1 Média). Os erros encontrados afetam o fluxo de 
produtividade: tarefas criadas aparecem em duplicidade, inflacionando o esforço pendente, e o 
cronômetro impede o registro de sessões válidas ao acusar erroneamente que a duração foi inferior a um 
minuto.
Ambiente e massa de teste
Os testes foram conduzidos na interface web (browser), de forma manual, seguindo os fluxos críticos de 
uso.
Massa de teste utilizada: Conta de usuário autenticada (iloveada@gmail.com). Foram criadas matérias 
(“Biologia” e “Matematica”) e uma nova tarefa intitulada “Ler Capitulo 4” (Matemática, prazo 31/10/2026, 2 
horas estimadas).
Resumo da execução
Módulo Casos Aprovado Reprovado Bloqueado
Autenticação e Painel 1 1 0 0
Matérias 2 2 0 0
Tarefas 1 0 1 0
Sessões (Cronômetro) 1 0 1 0
Total 5 3 2 0
Execução dos casos de teste
Status conforme o padrão: Aprovado (comportamento esperado), Reprovado (comportamento divergente).
CT Cenário executado Resultado esperado Resultado obtido Status Defeito
CT-01 Login e validação do dashboard inicial Acesso liberado, exibindo resumo de progresso Acesso ocorreu corretamente (Olá, Leon!) Aprovado —
CT-02 Criação e listagem de nova matéria Matéria criada (Biologia, tags: Bimestre 3) Listagem exibe a matéria ativa corretamente Aprovado —
CT-03 Arquivamento da matéria Aparecer na aba Arquivadas sem apagar os dados Biologia exibida em “Arquivadas (Histórico preservado)” Aprovado —
CT-04
Adição de Tarefa (Ler 
Capitulo 4, 2h, 
Matemática)
Tarefa criada e somar 
+2h no esforço total
Tarefa foi duplicada; de 
17h saltou para 21h Reprovado DEF-01
CT-05
Uso do cronômetro 
decrescente para 
registrar sessão
Após >1 minuto, a 
sessão deve ser salva 
com sucesso
Após 2 minutos, o 
sistema bloqueia e emite 
alerta RN-004
Reprovado DEF-02
Defeitos Detectados
ID Título Severidade Prioridade Status
DEF-01 Tarefa salva em duplicidade ao ser criada Média Alta Aberto

### Página 2

ID Título Severidade Prioridade Status
DEF-02 Bloqueio indevido ao encerrar sessão pelo cronômetro (Erro RN-004) Alta Alta Aberto
DEF-01 — Tarefa salva em duplicidade ao ser criada
• Título: Ao adicionar uma nova tarefa, o sistema a registra duas vezes na agenda, inflando o 
cálculo de esforço total.
• Passos para Reprodução:
a. Acessar a página “Tarefas”.
b. Observar o esforço total pendente (ex: 17.0 horas).
c. Clicar em “+ Nova Tarefa” e preencher os dados (Ler Capitulo 4, Matemática, 2h 
estimadas).
d. Clicar em “Adicionar Tarefa” e voltar à agenda.
• Resultado Esperado: A tarefa deve aparecer uma única vez na lista e o esforço total deve 
atualizar para 19.0 horas (17 + 2).
• Resultado Obtido: A mesma tarefa aparece duplicada na lista e o total pendente subiu para 21.0 
horas (duas vezes a carga estimada).
• Evidência do Defeito: Figura 1 (estado após salvar).
• Severidade: Média
• Prioridade: Alta
• Status: Aberto
DEF-02 — Bloqueio indevido ao encerrar sessão pelo cronômetro (Erro RN-004)
• Título: O sistema impede o salvamento de uma sessão vinda do cronômetro alegando “duração 
inferior a 1 minuto”, mesmo que o tempo decorrido seja superior.
• Passos para Reprodução:
a. Iniciar o cronômetro para uma tarefa com horas estimadas (iniciando em 02:00:00).
b. Aguardar cerca de 2 minutos (cronômetro em 01:57:59).
c. Interromper e tentar salvar a sessão.
• Resultado Esperado: O sistema calcula que 2 minutos e 1 segundo se passaram e permite 
salvar a sessão, inserindo o registro no histórico.
• Resultado Obtido: O alerta “Atenção (RN-004): Sessões com duração inferior a 1 minuto são 
desconsideradas e não podem ser registradas” é exibido na tela, impedindo a ação.
• Evidência do Defeito: Figura 2.
• Severidade: Alta
• Prioridade: Alta
• Status: Aberto

### Página 3

Anexo — Evidências (capturas de tela)
Figura 1. Agenda listando “Ler Capitulo 4” duas vezes e totalizando 21 horas.
Figura 2. Alerta de bloqueio indevido disparado quando o relógio marcava 01:57:59 (decorridos ~2min).


================================================================================
# ARQUIVO: StudyTrack — Execução de Testes e Defeitos Detectados.pdf
================================================================================

**Total de páginas:** 10

### Página 1

StudyTrack — Execução de Testes e Defeitos
Detectados
 Oct 29, 2026  ·  @Gabriel
Identificação e resumo
O StudyTrack não atende integralmente aos requisitos: dos 21 casos executados, 17 foram
Aprovados, 3 Reprovados e 1 Bloqueado. Foram registrados 3 defeitos (RF-009, RF-
007/RF-008 e RNF-004). Os outros 15 casos não foram executados nesta bateria.
Observação: a conta de teste é compartilhada e já continha dados de outros testadores
(ex.: matéria com nome de ~5.000 caracteres e 20.000 h registradas). Os casos de login
inválido, logout e cadastro não foram executados porque exigem digitar senhas ou criar
contas.
Item Valor
Sistema (PDS) StudyTrack — Sistema de Gestão de
Acompanhamento de Estudos
Documento de referência ERS v1.0, 10/10/2026, Gustavo de Almeida Sousa
Ambiente studytrack-pds.vercel.app
Usuário de teste usuarioteste@gmail.com
Navegador Chromium (navegador do app Claude), janela de
618 px de largura
Data da execução 29/10/2026, 23h37–23h49
Dados criados no teste Matéria "QA Claude Fisica II" (ID 51), tarefas "QA
Claude Lista 1" (3 h) e "QA Claude Lista 2" (2 h),
sessão de 2 min
Grupo Casos Aprovado Reprovado Bloqueado Não executado
Requisitos Funcionais 24 16 2 1 5
Requisitos Não Funcionais 8 0 1 0 7
Regras de Negócio 4 1 0 0 3
Total 36 17 3 1 15
StudyTrack — Execução de Testes e Defeitos Detectados
Page 1 of 10

### Página 2

Casos de teste — Requisitos Funcionais
ID Requisito Cenário Passos Resultado
esperado
Resultado
obtido
Status
CT-01 RF-001 Login com
credenciais
válidas
1) Acessar /login; 2)
Informar e-mail e
senha do usuário de
teste; 3) Entrar
Autentica e
abre o Painel
Login efetuado
e Painel
exibido
(/home)
 Aprovado
CT-
02
RF-001 Login com
senha
incorreta
1) Acessar /login; 2)
E-mail válido e
senha errada; 3)
Entrar
Acesso
negado com
mensagem
— Não
executado
CT-
03
RF-001 Login com e-
mail não
cadastrado
1) Acessar /login; 2)
E-mail inexistente;
3) Entrar
Acesso
negado com
mensagem
— Não
executado
CT-
04
RF-001 Campos
vazios ou e-
mail inválido
1) Acessar /login; 2)
Campos vazios; 3)
Entrar
Formulário
não é enviado
— Não
executado
CT-
05
RF-001 Logout
encerra a
sessão
1) Clicar em Sair; 2)
Voltar no navegador
Telas internas
exigem novo
login
— Não
executado
CT-
06
RF-002 Criar matéria
com nome e
cor
1) Matérias > Nova
Matéria; 2) Nome
"QA Claude Fisica",
cor vermelha; 3)
Salvar
Cartão com
nome e cor
Cartão criado
(ID 51) com
faixa vermelha
 Aprovado
CT-
07
RF-002 Matéria sem
nome
1) Nova Matéria; 2)
Nome vazio (e só
espaços); 3) Salvar
Cadastro
impedido
Bloqueado
com
"Preencha
este campo";
só espaços
também não
salva
 Aprovado
CT-
08
RF-002 Editar matéria 1) Ícone de lápis; 2)
Nome "QA Claude
Fisica II", cor verde;
3) Salvar; 4)
Recarregar
Alterações
persistem
Nome e cor
alterados e
mantidos após
recarregar
 Aprovado
CT-
09
RF-002 Arquivar
matéria
1) Ícone Arquivar; 2)
Ver abas
Ativas/Arquivadas
Sai das ativas
e vai para
arquivadas
— Não
executado
StudyTrack — Execução de Testes e Defeitos Detectados
Page 2 of 10

### Página 3

ID Requisito Cenário Passos Resultado
esperado
Resultado
obtido
Status
CT-10 RF-003 Criar tarefa
vinculada a
matéria
1) Tarefas > Nova
Tarefa; 2) Título,
matéria, prazo 05/11,
3 h; 3) Adicionar
Tarefa listada
com os dados
Tarefa "QA
Claude Lista 1"
listada com
matéria, 05/11
e 3h
 Aprovado
CT-11 RF-003 /
UC02
Soma da carga
pendente
1) Criar tarefas de 3
h e 2 h; 2) Ver
indicador
Indicador = 5
h
"Esforço Total
Pendente"
mostrou 3.0 h
e depois 5.0 h
 Aprovado
CT-12 RF-003 Horas
negativas
1) Nova Tarefa com
-2 h; 2) Adicionar
Rejeita o
valor
Bloqueado: "O
valor deve ser
maior ou igual
a 0"
 Aprovado
CT-13 RF-004 Concluir
tarefa
1) Marcar a tarefa
de 3 h
Riscada e
soma cai para
2 h
Tarefa riscada;
indicador 2.0 h
 Aprovado
CT-14 RF-004 Reabrir tarefa 1) Desmarcar a
tarefa concluída
Volta a
pendente;
soma 5 h
Indicador
voltou a 5.0 h
 Aprovado
CT-15 RF-005 Controles do
cronômetro
1) Sessões; 2) Play;
3) Pausar aos 25 s;
4) Aguardar 5 s; 5)
Retomar
Conta,
congela e
continua
Parou em
00:00:25
durante a
pausa e
continuou até
00:00:33
 Aprovado
CT-16 RF-005 /
UC01
Registro da
sessão
1) Matéria QA
Claude Fisica II; 2)
Play; 3) Parar em
02:13; 4) Salvar
Sessão
Sessão
gravada com
2 min
Duração "2"
preenchida
sozinha; após
salvar,
histórico
mostrou "QA
Claude Fisica
II – 2 min"
 Aprovado
CT-17 RF-006 Revisões D+1,
D+7, D+30
1) Concluir sessão
válida; 2) Procurar
as revisões futuras
3 revisões
agendadas
Nenhuma tela
exibe revisões
futuras; só
verificável em
30/10
 Bloqueado
CT-18 RF-007 Lista só com
revisões
vencidas
1) Após a sessão,
ver "Revisões
Pendentes"
Só datas ≤
hoje
Lista com
datas de 24/10
a 29/10; nada
de 30/10 em
diante
 Aprovado
StudyTrack — Execução de Testes e Defeitos Detectados
Page 3 of 10

### Página 4

Casos de teste — Requisitos Não Funcionais e Regras de Negócio
ID Requisito Cenário Passos Resultado
esperado
Resultado
obtido
Status
CT-19 RF-007 Concluir
revisão
1) Clicar no ✓  de
uma revisão
Sai da lista Lista passou
de 11 para 10
revisões
 Aprovado
CT-
20
RF-008 Tempo total 1) Registrar sessão
de 2 min; 2) Abrir
Painel
Total soma a
sessão
Passou de
20000h 29min
para 20000h
31min
 Aprovado
CT-21 RF-008 Progresso da
meta semanal
1) Abrir Painel; 2)
Conferir %
% = tempo /
meta
20000h 31min /
250h = 8000%
exibido
 Aprovado
CT-
22
RF-008 Gráfico
proporcional
1) Abrir Painel; 2)
Ver "Distribuição de
Estudos"
Gráfico
proporcional
por matéria
Gráfico de
rosca com
legenda por
matéria,
proporcional
 Aprovado
CT-
23
RF-009 Comprovante
em PDF
1) Painel; 2) Gerar
Comprovante
(PDF); 3) Abrir o
arquivo
Extrato
legível de
horas por
matéria
Colunas de
minutos e
horas ilegíveis
(DEF-01)
 Reprovado
CT-
36
RF-007 /
RF-008
Contador de
revisões no
Painel
1) Contar revisões
na aba Sessões; 2)
Comparar com o
card do Painel
Mesmo
número
Painel 16 × lista
10 (DEF-02)
 Reprovado
ID Requisito Cenário Passos Resultado
esperado
Resultado
obtido
Status
CT-
24
RNF-001 Senha não
exposta
1) Login com
DevTools >
Network; 2)
Inspecionar
respostas
Nenhuma
resposta traz a
senha
— Não
executado
CT-
25
RNF-002 Telas internas
sem login
1) Sem login,
abrir /home
Redireciona
para /login
— Não
executado
CT-
26
RNF-002 Sessão inválida 1) Apagar token
do Local
Storage; 2)
Navegar
Volta para
/login
— Não
executado
StudyTrack — Execução de Testes e Defeitos Detectados
Page 4 of 10

### Página 5

ID Requisito Cenário Passos Resultado
esperado
Resultado
obtido
Status
CT-
27
RNF-003 Tempo de
resposta ≤ 2 s
1) DevTools >
Network; 2)
Navegar pelas
telas
Consultas em
até 2 s
— Não
executado
CT-
28
RNF-004 Layout
responsivo
1) Janela de 618
px; 2) Percorrer
Matérias e
Sessões
Nada cortado
ou com
rolagem
horizontal
Nome longo
corta o cartão,
esconde os
botões e gera
rolagem
horizontal (DEF-
03)
 Reprovado
CT-
29
RNF-004 Modo escuro 1) Menu > Modo
Escuro; 2)
Percorrer telas
Telas escuras e
legíveis
— Não
executado
CT-
30
RNF-005
/ 2.4
Navegadores
suportados
1) Acessar em
Chrome, Firefox
e Edge
Funciona em
todos
— Não
executado
CT-31 RNF-006 Exclusão em
cascata
1) Excluir
matéria sem
sessões com 1
tarefa; 2) Ver
Tarefas
Tarefa também
some
— Não
executado
CT-
32
RN-001 Isolamento
entre usuários
1) Criar dado
com 2ª conta; 2)
Logar com
usuário de teste
Não vê dados
de terceiros
— Não
executado
CT-
33
RN-002 E-mail
duplicado
1) Cadastrar
com e-mail
existente
Cadastro
recusado
— Não
executado
CT-
34
RN-003 Matéria com
sessões não é
apagada
1) Tentar excluir
matéria com
sessões
Fica arquivada;
histórico
mantido
— Não
executado
CT-
35
RN-004 Sessão menor
que 1 minuto
1) Matéria QA
Claude Fisica II;
2) Play; 3) Parar
em ~35 s; 4) Ver
histórico
Sessão
descartada
Cronômetro
zerou, duração
não foi
preenchida e
nada entrou no
histórico
 Aprovado
StudyTrack — Execução de Testes e Defeitos Detectados
Page 5 of 10

### Página 6

Relatório de Defeitos Detectados
DEF-01 — Comprovante em PDF com colunas de minutos e horas ilegíveis
Campo Preenchimento
Caso de teste / Requisito CT-23 / RF-009
Título Comprovante em PDF com colunas de minutos e
horas ilegíveis
Passos para Reprodução 1) Fazer login com usuarioteste@gmail.com; 2)
Abrir o Painel; 3) Clicar em "Gerar Comprovante
(PDF)"; 4) Abrir o PDF gerado e ver a tabela
"Matéria / Disciplina"
Resultado Esperado PDF formatado com o extrato de horas dedicadas
por matéria, legível e com os mesmos valores do
Painel
Resultado Obtido As colunas "Minutos Cursados" e "Equivalente em
Horas" ficam com ~10 pt de largura. Os cabeçalhos
e os valores saem uma letra por linha (ex.: "1 2 0 0 0
0 2"), e a tabela se estende por 2 páginas. Não é
possível ler as horas por matéria
Evidência do Defeito DEF-01.png (abaixo)
Severidade Média
Prioridade Média
Status Aberto
StudyTrack — Execução de Testes e Defeitos Detectados
Page 6 of 10

### Página 7

DEF-02 — Painel informa mais revisões pendentes do que a lista da aba Sessões
Campo Preenchimento
Caso de teste / Requisito CT-36 / RF-007 e RF-008
Título Painel informa mais revisões pendentes do que a
lista da aba Sessões
StudyTrack — Execução de Testes e Defeitos Detectados
Page 7 of 10

### Página 8

Campo Preenchimento
Passos para Reprodução 1) Fazer login com usuarioteste@gmail.com; 2)
Abrir Sessões e contar os cartões em "Revisões
Pendentes" (11); 3) Concluir uma revisão (lista
passa a 10); 4) Abrir o Painel e ver o card "Revisões
Pendentes"
Resultado Esperado O Painel mostra a mesma quantidade de revisões
pendentes da lista (10), já que a mensagem manda
o usuário concluir as pendências na aba
Sessões/Revisões
Resultado Obtido O Painel mostra 16 (antes 17), sempre 6 a mais que a
lista. A mensagem "Você tem 16 revisões
pendentes" não corresponde ao que pode ser
concluído na aba Sessões
Evidência do Defeito DEF-02.png (abaixo) — à esquerda o Painel com 16;
à direita o início da lista na aba Sessões (10 cartões
contados na tela)
Severidade Média
Prioridade Média
Status Aberto
StudyTrack — Execução de Testes e Defeitos Detectados
Page 8 of 10

### Página 9

DEF-03 — Nome de matéria longo quebra o layout e esconde as ações do cartão
Campo Preenchimento
Caso de teste / Requisito CT-28 / RNF-004
Título Nome de matéria longo quebra o layout e esconde
as ações do cartão
Passos para Reprodução 1) Fazer login com usuarioteste@gmail.com, em
janela de ~618 px de largura; 2) Abrir Matérias e ver
o cartão da matéria ID 32 (nome muito longo); 3)
Abrir Sessões e rolar até "Histórico Recente"
Resultado Esperado Interface responsiva: o texto quebra ou é abreviado
dentro do cartão, os botões Editar/Arquivar/Excluir
continuam visíveis e não há rolagem horizontal
Resultado Obtido Em Matérias, o nome passa da borda do cartão e os
botões Editar/Arquivar/Excluir somem da matéria
ID 32. Na aba Sessões, o nome no histórico empurra
a página para os lados e corta o conteúdo à
esquerda
Evidência do Defeito DEF-03.png (abaixo) — à esquerda Matérias, à
direita Sessões com rolagem horizontal
Severidade Baixa
Prioridade Média
Status Aberto
StudyTrack — Execução de Testes e Defeitos Detectados
Page 9 of 10

### Página 10

StudyTrack — Execução de Testes e Defeitos Detectados
Page 10 of 10


================================================================================
# ARQUIVO: Teste de STUDYTRACK.pdf
================================================================================

**Total de páginas:** 4

### Página 1

 
 
Segurança da Informação 
Teste de Software 
Acadêmicos:Marcos Paulo Oliveira Veloso, Lucas Henrique de Oliveira Queiroz, 
Gideao Siqueira Santana Martins, Thiago Henrique Ferreira de Sousa Silva, Guilherme 
Estolano 
 
2 Bateria de Teste 
Studytrack 
Contexto: Seguindo com as analises de teste do programa “Studytrack”, após correção 
da primeira bateria de teste, foi iniciado o segundo levantamento de teste sobre o sistema, 
avaliando e descobrindo novos defeitos após a correção. 
Defeitos 
Sob o sistema já avaliado foram identificados o total de 3 inconformidades dentro do 
sistema final, avaliado sob a observação de um usuário final. Seguindo a tabela abaixo: 
ID CT Funcionalidade / 
Requisito 
Técnica / 
Critério 
Procedimento de 
Teste 
Resultado Esperado Status 
DEF01 Visibilidade do 
Campo de Senha 
(Login) 
Funcional / 
Usabilidade 
1. Acessar /login 
2. Digitar credencial 
no campo 'Senha' 
3. Verificar presença 
de botão alternador de 
visibilidade 
O campo deve conter 
ícone para 
exibir/ocultar senha, 
permitindo 
verificação da 
digitação. 
Reprov
ado 
DEF02 Validação 
Sintática de E-
mail no Login 
Funcional / 
Caixa-Preta 
1. Acessar /login 
2. Digitar e-mail (ex: 
'usuarioteste123') 
3. Clicar em 'Entrar' 
Sistema abordar um 
texto informativo e 
não uma informação 
direto do banco de 
dados. 
Reprov
ado 
DEF03 Falha na edição 
de cadastro “Meta 
semanal” 
Funcional / 
Requisitos 
1. Clicar em Painel?' 
2. Clicar em “Meta 
Semanal” 
3. preencher “horas 
semanais” 
Após atualizar o 
sistema manter a 
alteração do usuário 
ativo, e não voltando 
a dados anteriores ou 
dados numéricos 
negativos 
Reprov
ado 


### Página 2

Registros 
DEF01 
 
 
 
 
 
 
 
 
 
 
 
 
Ao entrar no sistema de login o campo de senha exibe estritamente os caracteres de forma 
mascarada sem fornecer nenhum mecanismo visual para alternar a visibilidade da senha 
digitada. 
Resultado Esperado: O sistema deve conter um icone de abrir e ocultar a senha, podendo 
o usuário visualizar. 
Resultado Obtido: Campo sem opção de visualização, deixando o usuário confuso. 
Classificação de Impacto: Baixo 
Status do Defeito: Aberto 
DEF02 
 
 
 
 
 
 
 
 


### Página 3

 
 
 
 
Na aba de criar a conta se colocarmos o mesmo Email de cadastro o sistema informa a 
seguinte mensagem vindo direto do sistema,”duplicate key value violates unique constrait 
“users_email_key”, ao usuário, onde pode gerar duvidas do que realmente se trata a 
mensagem. 
Resultado Esperado: Mandar uma mensagem como “Este Email já está cadastrado”. 
Resultado Obtido: Mensagem direta do sistema ao usuário final, podendo gerar duvidas 
e vulnerabilidades que pode vir a comprometer o sistema. 
Classificação de Impacto: Medio 
Status do Defeito: Aberto 
DEF03 
 
 
 
 
 
 
 
 
 
 
 
 
Ao entrar na aba principal do site e editar a aba “Media Semanal”, onde o usuário pode 
colocar a hora estimada de estudo e salvando essas alterações, ao voltar a tela inicial 
novamente, o mesmo campo trava em valores aleatórios ou anteriores do que foram 
colocados antes, proporcionando ao usuário medias inconsistentes. 
Resultado Esperado: Manter a alteração ao qual o usuário inseriu os dados. 
Resultado Obtido: Ao voltar a tela principal o campo fica alternando dados aleatórios 
ou dados que foram utilizados antes como exemplo “Cadastro 3h, ao voltar a tela ele 


### Página 4

altera para dados aleatórios como -103, 5 e caracteres específicos toda vez que reloga na 
página”. 
Classificação de Impacto: Alto 
Status do Defeito: Aberto 
 

