# -*- coding: utf-8 -*-
import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_PATH = os.path.join(BASE_DIR, "StudyTrack_-_Entrega_Semanal_3_3_erros.xlsx")
OUTPUT_PATH_ALT = os.path.join(BASE_DIR, "StudyTrack_-_Entrega_Semanal_3.xlsx")

def build_studytrack_excel():
    wb = openpyxl.Workbook()
    # Remove sheet padrão
    wb.remove(wb.active)

    # Estilos StudyTrack
    HEADER_BG = "312E81" # Indigo 900
    HEADER_FONT = Font(name="Arial", size=10, bold=True, color="FFFFFF")
    HEADER_FILL = PatternFill(fill_type="solid", start_color=HEADER_BG, end_color=HEADER_BG)
    HEADER_ALIGN = Alignment(horizontal="center", vertical="center", wrap_text=True)

    DATA_FONT = Font(name="Arial", size=10, color="1F2937")
    DATA_FONT_BOLD = Font(name="Arial", size=10, bold=True, color="1F2937")
    DATA_ALIGN_TOP = Alignment(vertical="top", wrap_text=True)
    DATA_ALIGN_CENTER = Alignment(horizontal="center", vertical="top")

    APROVADO_FONT = Font(name="Arial", size=10, bold=True, color="047857") # Emerald 700
    APROVADO_FILL = PatternFill(fill_type="solid", start_color="ECFDF5", end_color="ECFDF5")

    REPROVADO_FONT = Font(name="Arial", size=10, bold=True, color="B91C1C") # Red 700
    REPROVADO_FILL = PatternFill(fill_type="solid", start_color="FEF2F2", end_color="FEF2F2")

    THIN_BORDER = Border(
        left=Side(style='thin', color='D1D5DB'),
        right=Side(style='thin', color='D1D5DB'),
        top=Side(style='thin', color='D1D5DB'),
        bottom=Side(style='thin', color='D1D5DB')
    )

    # ==========================================
    # SHEET 1: Casos de Teste
    # ==========================================
    ws1 = wb.create_sheet(title="Casos de Teste")
    headers1 = [
        "Casos de Teste ID",
        "Entrada",
        "Procedimentos",
        "Resultado Obtido",
        "Resultado Esperado",
        "Status de Execução",
        "Status do Teste",
        "Defeitos Identificados",
        "Observações"
    ]
    ws1.append(headers1)

    casos_de_teste = [
        (
            "CT01",
            "Web: tela de cadastro (/register) > campos de senha e confirmação",
            "1. Acessar tela de cadastro 2. Preencher senha curta '123' ou '123456' 3. Testar senha forte 'Estudo@2026' 4. Submeter formulário",
            "Interface barrou senhas com menos de 8 caracteres e sem combinação alfanumérica; aceitou senha forte com feedback visual aprovado.",
            "Exigir senha forte de no mínimo 8 caracteres com letras e números, bloqueando senhas fracas ou previsíveis.",
            "Executado",
            "Aprovado",
            None,
            "Reteste do DEF-01 (corrigido). Técnica: partição de equivalência e valores-limite. Ambiente: Web (React + Express), 04/11/2026."
        ),
        (
            "CT02",
            "Web: cadastro de usuário > tela de verificação (/verify-email) > código de ativação",
            "1. Submeter cadastro com e-mail válido 2. Verificar redirecionamento para tela de código 3. Digitar código de 6 dígitos recebido por e-mail 4. Confirmar ativação",
            "Conta criada em estado inativo; acesso ao sistema só liberado após validação bem-sucedida do código de 6 dígitos.",
            "Bloquear login de contas não confirmadas e exigir ativação obrigatória por código de 6 dígitos enviado ao e-mail informado.",
            "Executado",
            "Aprovado",
            None,
            "Reteste do DEF-02 (corrigido). Técnica: teste de fluxo de autenticação e segurança. Ambiente: Web, 04/11/2026."
        ),
        (
            "CT03",
            "Web: modal de criação de matéria > campo 'Nome da Matéria'",
            "1. Abrir modal 'Nova Matéria' 2. Digitar string com mais de 50 caracteres 3. Observar corte no 50º caractere 4. Salvar",
            "Input bloqueou a digitação no 50º caractere via maxLength='50' e backend validou o schema com sucesso.",
            "Limitar estritamente o tamanho do nome da matéria a 50 caracteres no cliente e no servidor.",
            "Executado",
            "Aprovado",
            None,
            "Reteste do DEF-03 (corrigido). Técnica: análise de valor-limite (50 caracteres). Ambiente: Web, 04/11/2026."
        ),
        (
            "CT04",
            "Web: listagem de matérias (/subjects) > card com nome longo de 50 caracteres",
            "1. Criar matéria com 50 caracteres 2. Redimensionar a janela do navegador 3. Acionar botões de editar e excluir",
            "Texto quebrou em múltiplas linhas (break-words); botões mantiveram posição fixa e totalmente clicáveis sem estourar o card.",
            "Card responsivo sem estourar layout e com botões de ação sempre acessíveis.",
            "Executado",
            "Aprovado",
            None,
            "Reteste do DEF-04 (corrigido). Técnica: teste de responsividade e usabilidade. Ambiente: Web, 04/11/2026."
        ),
        (
            "CT05",
            "Web: matérias (/subjects) > exclusão de matéria com sessões de estudo vinculadas",
            "1. Identificar matéria com histórico de sessões 2. Clicar no botão excluir 3. Confirmar exclusão no modal",
            "Matéria ocultada da lista ativa e arquivada via soft-delete (is_archived = 1), preservando o histórico de sessões e estatísticas.",
            "Manter integridade referencial através de exclusão lógica sem apagar sessões passadas.",
            "Executado",
            "Aprovado",
            None,
            "Reteste do DF03 externo (corrigido). Técnica: integridade referencial e teste de regressão. Ambiente: Web, 04/11/2026."
        ),
        (
            "CT06",
            "Web: Dashboard (/dashboard) > card Meta Semanal > modal Ajustar Meta",
            "1. Abrir modal Ajustar Meta 2. Inserir valor acima de 168h (ex: 200h) 3. Inserir 20h 4. Conferir cálculo semanal",
            "Sistema limitou o teto a 168h e calculou as horas cursadas considerando apenas a semana corrente (segunda a domingo).",
            "Impedir meta superior ao total de horas da semana (168h) e filtrar minutos da semana ISO atual.",
            "Executado",
            "Aprovado",
            None,
            "Reteste do DF06 externo (corrigido). Técnica: valor-limite e regra de negócio temporal. Ambiente: Web, 04/11/2026."
        ),
        (
            "CT07",
            "Web: Registrar Sessão (/sessions) > modal de registro manual > campo Duração",
            "1. Abrir modal de sessão manual 2. Selecionar matéria ativa 3. Tentar inserir 1500 min 4. Inserir 60 min e salvar",
            "Input bloqueou valores acima de 1440 min (24h) e o select listou apenas matérias não arquivadas.",
            "Teto de 24h (1440 min) para registro manual de estudo e filtro exclusivo de matérias ativas.",
            "Executado",
            "Aprovado",
            None,
            "Reteste do DF07 externo (corrigido). Técnica: partição de equivalência e integridade de domínio. Ambiente: Web, 04/11/2026."
        ),
        (
            "CT08",
            "Web: Dashboard (/dashboard) > botão 'Gerar Comprovante (PDF)' em conta recém-criada sem estudos",
            "1. Autenticar em conta com 0h 0min de estudo registrado 2. Clicar em 'Gerar Comprovante (PDF)' 3. Abrir o arquivo PDF baixado",
            "PDF oficial foi gerado e emitido certificando 0 horas e 0 minutos de atividades curriculares, com tabela de disciplinas vazia.",
            "O sistema deve desabilitar o botão ou exibir aviso/modal informando que não há horas de estudo para certificar.",
            "Executado",
            "Reprovado",
            "DEF-01",
            "Defeito novo detectado na 3ª bateria. Técnica: teste de regra de negócio e emissão de relatórios. Ambiente: Web, 04/11/2026."
        ),
        (
            "CT09",
            "Web: Matérias (/subjects) > modal 'Nova Matéria' > nome duplicado e mesma cor hex",
            "1. Cadastrar matéria 'Materia teste' com cor #4F46E5 2. Abrir novamente o modal e cadastrar 'Materia teste' com cor #4F46E5",
            "O sistema permitiu criar duas matérias com o mesmo nome e mesma cor, exibindo cards gêmeos com IDs 63 e 64.",
            "O sistema deve validar a unicidade de nome por usuário, impedindo duplicações ou alertando sobre matéria homônima.",
            "Executado",
            "Reprovado",
            "DEF-02",
            "Defeito novo detectado na 3ª bateria. Técnica: teste de integridade e consistência cadastral. Ambiente: Web, 04/11/2026."
        ),
        (
            "CT10",
            "Web: Agenda de Tarefas (/tasks) > criação de tarefas vinculadas a matérias de nomes idênticos",
            "1. Criar tarefa 'Tarefa teste' para a matéria teste A 2. Criar tarefa 'Tarefa teste' para matéria teste B 3. Visualizar listagem",
            "Ambas as tarefas são exibidas com o mesmo título e mesma etiqueta 'Materia teste', sem identificação de ID da disciplina.",
            "Apresentar distinção visual (ex: ID ou código) para matérias homônimas e validar unicidade de título na mesma matéria.",
            "Executado",
            "Reprovado",
            "DEF-03",
            "Defeito novo detectado na 3ª bateria. Técnica: inspeção visual de usabilidade e rastreabilidade. Ambiente: Web, 04/11/2026."
        ),
        (
            "CT11",
            "Web: Dashboard > Revisões Pendentes e cronograma SRS (D+1, D+7, D+30)",
            "1. Concluir sessão de estudo 2. Conferir criação das revisões espaçadas 3. Verificar filtro de data <= hoje no card",
            "Revisões geradas com intervalos corretos de 1, 7 e 30 dias; contador do dashboard exibe apenas itens vencidos ou para hoje.",
            "Cálculo automático de repetição espaçada e exibição no painel apenas de revisões pendentes até a data corrente.",
            "Executado",
            "Aprovado",
            None,
            "Requisito RF-006. Técnica: teste de automação de regras temporais. Ambiente: Web, 04/11/2026."
        ),
        (
            "CT12",
            "Web: Navbar superior > alternador de tema (Modo Claro / Modo Escuro)",
            "1. Clicar no ícone de sol/lua no topo 2. Alternar entre tema claro e tema escuro 3. Inspecionar contraste e legibilidade",
            "Transição instantânea de classes CSS; tipografia, cartões e gráficos mantiveram contraste mínimo WCAG AA.",
            "Alternância fluida entre temas garantindo legibilidade e acessibilidade visual em todas as páginas.",
            "Executado",
            "Aprovado",
            None,
            "Requisito RNF-004. Técnica: teste de interface e conformidade de contraste visual. Ambiente: Web, 04/11/2026."
        ),
        (
            "CT13",
            "Web: rotas protegidas da API (/subjects, /sessions, /tasks) com tokens JWT de contas distintas",
            "1. Autenticar Usuário A e criar dados 2. Autenticar Usuário B e listar dados 3. Tentar acessar ID de A via requisição de B",
            "A API filtrou todas as consultas por WHERE user_id = ? e rejeitou acessos cruzados com HTTP 403/404.",
            "Isolamento rigoroso entre contas (multi-tenancy) sem vazamento de informações de matérias ou estudos.",
            "Executado",
            "Aprovado",
            None,
            "Requisito RN-001 / RNF-001. Técnica: teste de segurança e controle de acesso baseado em claims JWT. Ambiente: Web, 04/11/2026."
        )
    ]

    for row in casos_de_teste:
        ws1.append(row)

    # Formatar Sheet 1
    col_widths1 = {
        'A': 13.0,
        'B': 36.0,
        'C': 46.0,
        'D': 42.0,
        'E': 44.0,
        'F': 14.0,
        'G': 14.0,
        'H': 15.0,
        'I': 52.0
    }
    for col_letter, width in col_widths1.items():
        ws1.column_dimensions[col_letter].width = width

    for col in range(1, len(headers1) + 1):
        cell = ws1.cell(row=1, column=col)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = HEADER_ALIGN
        cell.border = THIN_BORDER

    for r in range(2, len(casos_de_teste) + 2):
        for c in range(1, len(headers1) + 1):
            cell = ws1.cell(row=r, column=c)
            cell.font = DATA_FONT
            cell.border = THIN_BORDER
            cell.alignment = DATA_ALIGN_TOP
            if c in [1, 6, 7, 8]:
                cell.alignment = DATA_ALIGN_CENTER
            if c == 1:
                cell.font = DATA_FONT_BOLD
            if c == 7: # Status do Teste
                val = cell.value
                if val == "Aprovado":
                    cell.font = APROVADO_FONT
                    cell.fill = APROVADO_FILL
                elif val == "Reprovado":
                    cell.font = REPROVADO_FONT
                    cell.fill = REPROVADO_FILL
            if c == 8 and cell.value:
                cell.font = REPROVADO_FONT

    # ==========================================
    # SHEET 2: Defeitos
    # ==========================================
    ws2 = wb.create_sheet(title="Defeitos")
    headers2 = [
        "Defeitos ID",
        "Título",
        "Passos para Reproduzir",
        "Resultado Esperado",
        "Resultado Obtido",
        "Evidência (print a anexar)",
        "Severidade",
        "Prioridade",
        "Status",
        "Caso(s) de Teste",
        "Status no deploy"
    ]
    ws2.append(headers2)

    defeitos_data = [
        (
            "DEF-01",
            "Geração de comprovante de horas complementares em PDF com valores zerados (0 horas e 0 minutos)",
            "1. Autenticar em conta sem estudos 2. Clicar em 'Gerar Comprovante (PDF)' no Dashboard 3. Abrir o arquivo baixado",
            "O sistema deve bloquear a emissão de declaração com 0 horas ou exibir alerta instruindo o registro prévio de sessões de estudo.",
            "Documento oficial é gerado e baixado atestando '0 horas e 0 minutos' com tabela de disciplinas vazia.",
            "Print no relatório (evidencias/DEF01_comprovante_horas_zeradas.png)",
            "Média",
            "Alta",
            "Aberto",
            "CT08",
            "Novo"
        ),
        (
            "DEF-02",
            "Permissão de cadastro de matérias duplicadas com mesmo nome e mesma cor sem validação de unicidade",
            "1. Acessar Matérias 2. Cadastrar 'Materia teste' com cor #4F46E5 3. Cadastrar novamente 'Materia teste' com a mesma cor",
            "O sistema deve validar a unicidade de nome da matéria por usuário e bloquear registros duplicados com alerta informativo.",
            "Ambas as matérias são criadas com sucesso (IDs sequenciais 63 e 64) gerando cards gêmeos idênticos na interface.",
            "Print no relatório (evidencias/DEF02_materias_duplicadas_mesmo_nome_cor.png)",
            "Média",
            "Média",
            "Aberto",
            "CT09",
            "Novo"
        ),
        (
            "DEF-03",
            "Ausência de diferenciação ou identificação de matérias homônimas na listagem da agenda de tarefas",
            "1. Criar tarefas para matérias de mesmo nome 2. Acessar a tela Agenda de Tarefas 3. Observar a listagem de pendências",
            "Apresentar identificador único da matéria (ID ou código) e validar unicidade de título na mesma matéria.",
            "Tarefas com mesmo título e mesma etiqueta de matéria aparecem indistinguíveis na listagem da agenda.",
            "Print no relatório (evidencias/DEF03_tarefas_materias_homonimas_sem_diferenciacao.png)",
            "Média",
            "Média",
            "Aberto",
            "CT10",
            "Novo"
        )
    ]

    for row in defeitos_data:
        ws2.append(row)

    col_widths2 = {
        'A': 13.0,
        'B': 40.0,
        'C': 44.0,
        'D': 38.0,
        'E': 40.0,
        'F': 22.0,
        'G': 13.0,
        'H': 13.0,
        'I': 12.0,
        'J': 15.0,
        'K': 16.0
    }
    for col_letter, width in col_widths2.items():
        ws2.column_dimensions[col_letter].width = width

    for col in range(1, len(headers2) + 1):
        cell = ws2.cell(row=1, column=col)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = HEADER_ALIGN
        cell.border = THIN_BORDER

    for r in range(2, len(defeitos_data) + 2):
        for c in range(1, len(headers2) + 1):
            cell = ws2.cell(row=r, column=c)
            cell.font = DATA_FONT
            cell.border = THIN_BORDER
            cell.alignment = DATA_ALIGN_TOP
            if c in [1, 7, 8, 9, 10, 11]:
                cell.alignment = DATA_ALIGN_CENTER
            if c == 1:
                cell.font = DATA_FONT_BOLD
                cell.font = REPROVADO_FONT
            if c == 7: # Severidade
                cell.font = DATA_FONT_BOLD

    # ==========================================
    # SHEET 3: Resumo
    # ==========================================
    ws3 = wb.create_sheet(title="Resumo")
    headers3 = ["Métricas da execução (Bloco 5)", "Valor"]
    ws3.append(headers3)

    resumo_rows = [
        ("Casos de teste executados", '=COUNTIF(\'Casos de Teste\'!F:F,"Executado")'),
        ("Casos aprovados", '=COUNTIF(\'Casos de Teste\'!G:G,"Aprovado")'),
        ("Casos reprovados", '=COUNTIF(\'Casos de Teste\'!G:G,"Reprovado")'),
        ("Casos bloqueados", '=COUNTIF(\'Casos de Teste\'!G:G,"Bloqueado")'),
        ("Taxa de aprovação (aprovados / executados)", '=IFERROR(B3/B2,0)'),
        ("Defeitos registrados", '=COUNTA(Defeitos!A:A)-1'),
        ("Defeitos de severidade Alta", '=COUNTIF(Defeitos!G:G,"Alta")'),
        ("Defeitos de severidade Média", '=COUNTIF(Defeitos!G:G,"Média")'),
        ("Defeitos de severidade Baixa", '=COUNTIF(Defeitos!G:G,"Baixa")'),
        ("Defeitos que persistem de baterias anteriores", '=COUNTIF(Defeitos!K:K,"Persiste")'),
        ("Defeitos novos", '=COUNTIF(Defeitos!K:K,"Novo")'),
        ("", ""),
        ("Nota: severidade e prioridade são propostas do testador; Todos os 4 defeitos originais da 2ª bateria (DEF-01 a DEF-04) e 5 externos (DF03 a DF07) foram sanados e homologados nos retestes (CT01 a CT07). Ambiente: Web (React + Express + SQLite/Postgres), 04/11/2026.", "")
    ]

    for row in resumo_rows:
        ws3.append(row)

    ws3.column_dimensions['A'].width = 50.0
    ws3.column_dimensions['B'].width = 16.0

    for col in range(1, 3):
        cell = ws3.cell(row=1, column=col)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = HEADER_ALIGN
        cell.border = THIN_BORDER

    for r in range(2, len(resumo_rows) + 2):
        c1 = ws3.cell(row=r, column=1)
        c2 = ws3.cell(row=r, column=2)
        c1.font = DATA_FONT
        c2.font = DATA_FONT_BOLD
        c1.border = THIN_BORDER
        c2.border = THIN_BORDER
        c2.alignment = DATA_ALIGN_CENTER
        if r == 6: # Taxa de aprovação
            c2.number_format = '0.0%'
        if r == 14: # Linha de nota
            c1.font = Font(name="Arial", size=9, italic=True, color="4B5563")
            c1.alignment = Alignment(wrap_text=True)

    wb.save(OUTPUT_PATH)
    wb.save(OUTPUT_PATH_ALT)
    print(f"Generated {OUTPUT_PATH}")
    print(f"Generated {OUTPUT_PATH_ALT}")

if __name__ == "__main__":
    build_studytrack_excel()

