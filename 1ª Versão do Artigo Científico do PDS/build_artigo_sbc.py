import os
import shutil
import base64
from PIL import Image, ImageDraw, ImageFont
import docx
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import weasyprint
import pypdf

BASE_DIR = r"c:\Users\guga2\PDS\StudyTrack\1ª Versão do Artigo Científico do PDS"
FIG_DIR = os.path.join(BASE_DIR, "figuras")
os.makedirs(FIG_DIR, exist_ok=True)

USER_UPLOAD_DIR = r"C:\Users\guga2\.gemini\antigravity\brain\646d2234-2a30-4d46-bb22-89f63304caf0\.user_uploaded"
SCREENSHOT_MAP = {
    "fig2_dashboard.png": os.path.join(USER_UPLOAD_DIR, "media_1794873379543_6ecb994b.png"),
    "fig3_materias.png": os.path.join(USER_UPLOAD_DIR, "media_1794873395898_3844e69d.png"),
    "fig4_tarefas.png": os.path.join(USER_UPLOAD_DIR, "media_1794873419851_420f043d.png"),
    "fig5_sessoes.jpg": os.path.join(USER_UPLOAD_DIR, "media_1794873143818_4ab3e2bc.jpg"),
}

for dst_name, src_path in SCREENSHOT_MAP.items():
    dst_path = os.path.join(FIG_DIR, dst_name)
    shutil.copy2(src_path, dst_path)

img_sess = Image.open(os.path.join(FIG_DIR, "fig5_sessoes.jpg")).convert("RGB")
img_sess.save(os.path.join(FIG_DIR, "fig5_sessoes.png"), "PNG")


def create_architecture_diagram(output_path):
    """Generates a clean, high-resolution academic architecture diagram (Figura 1)."""
    W, H = 1600, 680
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    try:
        font_title = ImageFont.truetype("C:/Windows/Fonts/timesbd.ttf", 26)
        font_sub = ImageFont.truetype("C:/Windows/Fonts/times.ttf", 21)
        font_small = ImageFont.truetype("C:/Windows/Fonts/timesi.ttf", 19)
        font_badge = ImageFont.truetype("C:/Windows/Fonts/courbd.ttf", 17)
    except Exception:
        font_title = ImageFont.load_default()
        font_sub = ImageFont.load_default()
        font_small = ImageFont.load_default()
        font_badge = ImageFont.load_default()

    draw.rounded_rectangle([15, 15, W - 15, H - 15], radius=14, outline=(180, 190, 210), width=2, fill=(252, 253, 255))

    def draw_centered(y, text, font, fill=(20, 25, 40), x_center=W // 2):
        bbox = draw.textbbox((0, 0), text, font=font)
        tw = bbox[2] - bbox[0]
        draw.text((x_center - tw // 2, y), text, font=font, fill=fill)

    # Layer 1: Presentation Layer
    box1 = [120, 40, W - 120, 175]
    draw.rounded_rectangle(box1, radius=12, fill=(238, 242, 255), outline=(79, 70, 229), width=3)
    draw_centered(54, "Camada de Apresentação (Cliente Web / Mobile SPA)", font_title, (49, 46, 129))
    draw_centered(92, "React.js 19 + Vite + Tailwind CSS + Recharts + jsPDF (Vercel Edge Network)", font_sub, (30, 41, 59))
    draw_centered(128, "Módulos UI: AuthContext  |  TimerContext (Cronômetro)  |  Painel Analítico  |  Matérias & Tarefas", font_small, (71, 85, 105))

    # Arrow 1 <-> 2
    ax = W // 2
    draw.line([(ax, 175), (ax, 255)], fill=(79, 70, 229), width=4)
    draw.polygon([(ax - 10, 243), (ax + 10, 243), (ax, 257)], fill=(79, 70, 229))
    draw.polygon([(ax - 10, 187), (ax + 10, 187), (ax, 175)], fill=(79, 70, 229))
    lbl1 = "HTTPS / REST JSON + Header Authorization: Bearer <JWT>"
    b_lbl1 = draw.textbbox((0, 0), lbl1, font=font_badge)
    w_lbl1 = b_lbl1[2] - b_lbl1[0]
    draw.rounded_rectangle([ax + 22, 193, ax + 46 + w_lbl1, 237], radius=6, fill=(255, 255, 255), outline=(180, 190, 210), width=2)
    draw.text((ax + 34, 205), lbl1, font=font_badge, fill=(51, 65, 85))

    # Layer 2: Application / Service Layer
    box2 = [120, 258, W - 120, 415]
    draw.rounded_rectangle(box2, radius=12, fill=(240, 253, 244), outline=(22, 163, 74), width=3)
    draw_centered(272, "Camada de Serviços e Regras de Negócio (API RESTful)", font_title, (20, 83, 45))
    draw_centered(310, "Node.js + Express.js  |  Autenticação JWT + BCrypt + Rate Limiting  |  Nodemailer SMTP", font_sub, (30, 41, 59))
    draw_centered(348, "Controllers MVC: userController  |  subjectController (RN-003)  |  taskController  |  studyController (SRS D+1, D+7, D+30)", font_small, (71, 85, 105))

    # Arrow 2 <-> 3
    draw.line([(ax, 415), (ax, 495)], fill=(22, 163, 74), width=4)
    draw.polygon([(ax - 10, 483), (ax + 10, 483), (ax, 497)], fill=(22, 163, 74))
    draw.polygon([(ax - 10, 427), (ax + 10, 427), (ax, 415)], fill=(22, 163, 74))
    lbl2 = "Conexão Segura TLS / Pool SQL Parametrizado (user_id)"
    b_lbl2 = draw.textbbox((0, 0), lbl2, font=font_badge)
    w_lbl2 = b_lbl2[2] - b_lbl2[0]
    draw.rounded_rectangle([ax + 22, 433, ax + 46 + w_lbl2, 477], radius=6, fill=(255, 255, 255), outline=(180, 190, 210), width=2)
    draw.text((ax + 34, 445), lbl2, font=font_badge, fill=(51, 65, 85))

    # Layer 3: Persistence Layer
    box3 = [120, 498, W - 120, 640]
    draw.rounded_rectangle(box3, radius=12, fill=(254, 249, 195), outline=(202, 138, 4), width=3)
    draw_centered(512, "Camada de Persistência Relacional (SGBD em Nuvem)", font_title, (113, 63, 18))
    draw_centered(550, "PostgreSQL Serverless (NeonDB / AWS) + Integridade Referencial (ON DELETE CASCADE)", font_sub, (30, 41, 59))
    draw_centered(588, "Tabelas:  USERS   |   SUBJECTS   |   TASKS   |   STUDY_SESSIONS   |   GOALS   |   REVISIONS", font_badge, (51, 65, 85))

    img.save(output_path, "PNG")


def create_combined_interface_figure(img_left_path, label_left, img_right_path, label_right, output_path):
    im1 = Image.open(img_left_path).convert("RGB")
    im2 = Image.open(img_right_path).convert("RGB")

    target_h = 460
    w1 = int(im1.width * (target_h / im1.height))
    w2 = int(im2.width * (target_h / im2.height))
    im1 = im1.resize((w1, target_h), Image.Resampling.LANCZOS)
    im2 = im2.resize((w2, target_h), Image.Resampling.LANCZOS)

    pad = 24
    bottom_label_h = 46
    total_w = w1 + w2 + pad * 3
    total_h = target_h + pad * 2 + bottom_label_h

    canvas = Image.new("RGB", (total_w, total_h), (255, 255, 255))
    draw = ImageDraw.Draw(canvas)

    try:
        font_lbl = ImageFont.truetype("C:/Windows/Fonts/timesbd.ttf", 24)
    except Exception:
        font_lbl = ImageFont.load_default()

    x1, y1 = pad, pad
    x2, y2 = pad * 2 + w1, pad
    draw.rectangle([x1 - 2, y1 - 2, x1 + w1 + 2, y1 + target_h + 2], outline=(200, 205, 215), width=2)
    draw.rectangle([x2 - 2, y2 - 2, x2 + w2 + 2, y2 + target_h + 2], outline=(200, 205, 215), width=2)

    canvas.paste(im1, (x1, y1))
    canvas.paste(im2, (x2, y2))

    b1 = draw.textbbox((0, 0), label_left, font=font_lbl)
    draw.text((x1 + (w1 - (b1[2] - b1[0])) // 2, y1 + target_h + 12), label_left, font=font_lbl, fill=(20, 20, 20))

    b2 = draw.textbbox((0, 0), label_right, font=font_lbl)
    draw.text((x2 + (w2 - (b2[2] - b2[0])) // 2, y2 + target_h + 12), label_right, font=font_lbl, fill=(20, 20, 20))

    canvas.save(output_path, "PNG")


fig1_path = os.path.join(FIG_DIR, "fig1_arquitetura.png")
create_architecture_diagram(fig1_path)

fig2_combined_path = os.path.join(FIG_DIR, "fig2_painel_materias.png")
create_combined_interface_figure(
    os.path.join(FIG_DIR, "fig2_dashboard.png"),
    "(a) Painel Analítico e Gráfico de Distribuição",
    os.path.join(FIG_DIR, "fig3_materias.png"),
    "(b) Gestão Curricular de Matérias Ativas",
    fig2_combined_path
)

fig3_combined_path = os.path.join(FIG_DIR, "fig3_tarefas_sessoes.png")
create_combined_interface_figure(
    os.path.join(FIG_DIR, "fig4_tarefas.png"),
    "(a) Agenda de Tarefas e Esforço Pendente",
    os.path.join(FIG_DIR, "fig5_sessoes.png"),
    "(b) Cronômetro de Estudo, Revisões e Histórico",
    fig3_combined_path
)


def img_to_b64(path):
    with open(path, "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode("ascii")


# ==============================================================================
# STRUCTURED CONTENT OF THE SCIENTIFIC PAPER (SBC STANDARD)
# ==============================================================================

TITLE_PT = "StudyTrack: Engenharia e Desenvolvimento de uma Solução Web para Gestão Inteligente de Estudos e Automação de Revisões Espaçadas"
AUTHORS = "Gustavo de Almeida Sousa¹, Dianne Dias Silva¹"
AFFILIATION_LINES = [
    "¹Curso de Engenharia de Software – Centro Universitário Alfredo Nasser (UNIFAN)",
    "Aparecida de Goiânia – GO – Brasil"
]
EMAILS = "guga2k3@gmail.com, diannesilva@unifan.edu.br"

ABSTRACT_TEXT = (
    "This paper presents the conception, development, and validation of StudyTrack, a web-based system "
    "engineered to optimize academic time management and mitigate knowledge retention loss in higher education. "
    "Grounded in the Ebbinghaus Forgetting Curve and Spaced Repetition methodology, the platform centralizes "
    "curriculum tracking, task effort estimation, real-time focus study timers, algorithmic revision scheduling "
    "(D+1, D+7, and D+30), and analytical dashboards with PDF certification. Conducted under the Software "
    "Development Process (SDP) framework, the project employed an evolutionary agile methodology and a decoupled "
    "three-tier architecture (React.js, Node.js, and PostgreSQL). Quality assurance encompassed an internal test "
    "suite followed by an extensive cross-peer testing campaign executed by independent evaluation teams across "
    "five testing batteries. All reported non-conformities were systematically resolved during homologation. "
    "Results demonstrated 100% contractual requirement compliance, average API response times under 180 ms, "
    "and a responsive interface with dark mode support, establishing a practical, scientifically grounded "
    "solution for student success."
)

RESUMO_TEXT = (
    "Este artigo apresenta a concepção, o desenvolvimento e a validação do StudyTrack, um sistema web projetado "
    "para otimizar o gerenciamento do tempo acadêmico e mitigar o declínio de retenção de conhecimento no ensino "
    "superior. Fundamentada na Curva do Esquecimento e na técnica de Repetição Espaçada, a plataforma centraliza "
    "o acompanhamento curricular, a estimativa de esforço de tarefas, sessões de foco com cronômetro em tempo real, "
    "automação algorítmica de revisões periódicas (D+1, D+7 e D+30) e painéis analíticos com emissão de comprovantes "
    "em PDF. O projeto foi conduzido sob as diretrizes do Processo de Desenvolvimento de Software (PDS), adotando "
    "metodologia ágil evolucionária e arquitetura cliente-servidor desacoplada em três camadas (React.js, Node.js e "
    "PostgreSQL). A verificação e a validação abrangeram uma suíte interna de testes automatizados e auditorias "
    "cruzadas por pares (peer testing) conduzidas por equipes avaliadoras independentes ao longo de baterias "
    "sucessivas. As não-conformidades identificadas foram integralmente saneadas na fase de homologação. Os "
    "resultados atestaram 100% de conformidade com os requisitos contratuais, tempo médio de resposta inferior "
    "a 180 ms e interface responsiva com suporte a modo escuro, consolidando uma ferramenta prática e "
    "cientificamente embasada para o sucesso discente."
)

TABLE1_HEADERS = ["Funcionalidade / Característica", "StudyTrack", "Anki", "Notion", "Forest"]
TABLE1_ROWS = [
    ["Acesso Web Direto sem Instalação", "Sim (SPA)", "Não (App Local)", "Sim", "Parcial"],
    ["Gestão Curricular de Disciplinas", "Sim", "Não", "Manual", "Não"],
    ["Estimativa e Cômputo de Carga de Tarefas", "Sim", "Não", "Parcial", "Não"],
    ["Temporizador de Estudo em Tempo Real", "Sim", "Não", "Não", "Sim"],
    ["Automação Algorítmica de Revisão (SRS)", "Sim (D+1, 7, 30)", "Sim (SM-2)", "Não", "Não"],
    ["Painel com Acompanhamento de Meta", "Sim", "Não", "Manual", "Parcial"],
    ["Emissão de Comprovante de Horas em PDF", "Sim", "Não", "Não", "Não"],
    ["Isolamento Multi-inquilino Transacional", "Sim", "Parcial", "Sim", "Não"],
]

TABLE2_HEADERS = ["ID", "Categoria", "Descrição Sintética e Critério de Aceite"]
TABLE2_ROWS = [
    ["RF-001", "Funcional", "Autenticação com e-mail/senha, ativação por código, emissão de JWT e proteção anti-enumeração."],
    ["RF-002", "Funcional", "CRUD de matérias com limite de tamanho, personalização de cor, edição e arquivamento lógico."],
    ["RF-003", "Funcional", "Cadastro de tarefas vinculadas às matérias com prazo, prioridade e soma de carga pendente."],
    ["RF-004", "Funcional", "Baixa de tarefas concluídas com recálculo imediato do saldo de esforço acadêmico pendente."],
    ["RF-005", "Funcional", "Temporizador interativo e registro manual (máx. 1.440 min) com persistência em banco."],
    ["RF-006", "Funcional", "Agendamento algorítmico compulsório de revisões para 1, 7 e 30 dias após sessão de estudo."],
    ["RF-007", "Funcional", "Listagem estrita das revisões vencidas ou agendadas para o dia corrente, com baixa de conclusão."],
    ["RF-008", "Funcional", "Painel analítico com tempo total, matérias ativas, gráfico de distribuição e meta semanal (máx. 168h)."],
    ["RF-009", "Funcional", "Emissão automática de comprovante acadêmico de horas estudadas em formato PDF."],
    ["RNF-001", "Não Funcional", "Criptografia BCrypt, proteção Bearer JWT e bloqueio temporário (cooldown) contra força bruta."],
    ["RNF-002", "Não Funcional", "Interface responsiva componentizada em Tailwind CSS com suporte pleno a modo escuro."],
    ["RNF-003", "Não Funcional", "Execução fluida em navegadores desktop e móveis (viewport 390px com menu gaveta retrátil)."],
    ["RN-001", "Regra de Negócio", "Isolamento multi-inquilino compulsório filtrado por user_id em todas as consultas SQL."],
    ["RN-003", "Regra de Negócio", "Soft Delete: disciplinas com sessões vinculadas não sofrem exclusão física; aplica-se is_archived = 1."],
    ["RN-004", "Regra de Negócio", "Descarte compulsório de sessões de estudo inferiores a 1 minuto (60 segundos)."],
]

TABLE3_HEADERS = ["ID", "Requisito Impactado", "Defeito Detectado na Auditoria", "Ação Corretiva de Engenharia Implementada"]
TABLE3_ROWS = [
    ["DF-01", "RF-002 (Matérias)", "Cartão de matéria sem edição e campos livres sem teto de caracteres.", "Rota PUT /subjects/:id criada; limites de 50 (nome), 300 (descrição) e 100 (tags) com truncamento visual."],
    ["DF-02", "RF-007 (Revisões)", "Revisões de datas futuras (+7 e +30 dias) exibidas antecipadamente.", "Filtro SQL e client-side estrito (scheduled_date <= hoje) exibindo apenas revisões vencidas ou do dia."],
    ["DF-03", "RF-008 (Dashboard)", "Indicador de matérias ativas e meta semanal aceitando valores acima de 168h.", "Contagem real (is_archived = 0), teto de 168h (10.080 min) na meta e validação em português na UI."],
    ["DF-04", "RF-001 / RNF-001", "Mensagens distintas no login (enumeração) e ausência de bloqueio por tentativas.", "Mensagem única genérica ('E-mail ou senha incorretos') e cooldown HTTP 429 de 60s após 5 falhas."],
    ["DF-05", "RN-003 (Soft Delete)", "Exclusão física de matéria apagando sessões de estudo vinculadas.", "Interceptação no backend: matérias com sessões recebem arquivamento automático (is_archived = 1)."],
    ["DF-06", "RF-005 / RN-004", "Sessões < 1 min aceitas, duração manual sem teto e matéria incorreta via tarefa.", "Descarte < 60s, teto manual de 1.440 min (24h) e sincronização de subject_id da tarefa vinculada."],
    ["DF-07", "RNF-002 / RF-009", "Barra de rolagem horizontal de 256px e coluna PDF sem conversão < 60 min.", "Ajuste flex-1 sem overflow-x no Layout, menu drawer mobile e formatação PDF padronizada ('0h Xmin')."],
]

REFERENCES = [
    ("Beck, K. et al. (2001). ", "Manifesto para o Desenvolvimento Ágil de Software", ". Disponível em: https://agilemanifesto.org/iso/ptbr/."),
    ("Chacon, S. e Straub, B. (2014). ", "Pro Git: Everything you need to know about Git", ". 2ª edição, Apress."),
    ("Ebbinghaus, H. (1885). ", "Memory: A Contribution to Experimental Psychology", ". Teachers College, Columbia University, New York."),
    ("Fowler, M. (2018). ", "Refactoring: Improving the Design of Existing Code", ". 2ª edição, Addison-Wesley Professional."),
    ("International Organization for Standardization - ISO (2011). ", "ISO/IEC 25010: Systems and software Quality Requirements and Evaluation (SQuaRE)", ". ISO, Geneva."),
    ("International Software Testing Qualifications Board - ISTQB (2023). ", "Certified Tester Foundation Level (CTFL) Syllabus v4.0.1", ". ISTQB."),
    ("Kapp, K. M. (2012). ", "The Gamification of Learning and Instruction: Game-based Methods and Strategies for Training and Education", ". Pfeiffer, San Francisco."),
    ("Pressman, R. S. e Maxim, B. R. (2021). ", "Engenharia de Software: Uma Abordagem Profissional", ". 9ª edição, McGraw-Hill Brasil, Porto Alegre."),
    ("Schwaber, K. e Sutherland, J. (2020). ", "The Scrum Guide: The Rules of the Game", ". Scrum.org."),
    ("Sociedade Brasileira de Computação - SBC (2024). ", "Manual de Formatação de Artigos da SBC", ". SBC, Porto Alegre."),
    ("Sommerville, I. (2019). ", "Engenharia de Software", ". 10ª edição, Pearson Education do Brasil, São Paulo."),
    ("Sousa, G. A. (2026). ", "Especificação de Requisitos de Software do StudyTrack v1.0", ". UNIFAN, Aparecida de Goiânia."),
    ("Wozniak, P. (1990). ", "Optimization of Learning: Spaced repetition algorithms", ". Dissertação de Mestrado, University of Technology in Poznan, Polônia."),
]

# ==============================================================================
# 1. GENERATE MARKDOWN (.md)
# ==============================================================================
md_content = f"""# {TITLE_PT}

**{AUTHORS}**  
{AFFILIATION_LINES[0]}  
{AFFILIATION_LINES[1]}  
`{EMAILS}`

---

***Abstract.*** *{ABSTRACT_TEXT}*

***Resumo.*** *{RESUMO_TEXT}*

---

## 1. Introdução

A expansão das demandas acadêmicas no ensino superior impõe aos estudantes desafios críticos quanto à gestão autônoma do tempo e à retenção duradoura de conteúdos programáticos densos. Historicamente, grande parte do corpo discente recorre a mecanismos empíricos e desestruturados — como anotações avulsas, agendas físicas ou planilhas genéricas. Essa abordagem rudimentar frequentemente desencadeia a procrastinação invisível, caracterizada pela falsa percepção de produtividade decorrente da ausência de métricas objetivas de dedicação real [Sommerville 2019].

Aliada à desorganização temporal, constata-se a rápida degradação mnemônica descrita pela Curva do Esquecimento: sem recapitulações ativas programadas, perde-se até 70% das informações recém-adquiridas em menos de 48 horas [Ebbinghaus 1885]. As soluções comerciais vigentes falham em suprir essa demanda de forma integrada: ferramentas de *flashcards* demandam parametrizações atômicas exaustivas sem conexão com a grade curricular, enquanto gerenciadores corporativos de tarefas ignoram os intervalos biológicos de consolidação da memória [Wozniak 1990].

Nesse cenário, este artigo apresenta a engenharia, o desenvolvimento e a homologação do **StudyTrack**, plataforma concebida no âmbito da disciplina de Prática em Desenvolvimento de Software (PDS) do Centro Universitário Alfredo Nasser (UNIFAN). A solução unifica, em uma interface *Single Page Application* (SPA) acessível diretamente via navegador web sem dependência de instalação, o controle curricular de disciplinas, o cômputo cumulativo de esforço para entregas, a cronometragem interativa de estudos, o agendamento automatizado de revisões e a extração de relatórios analíticos em PDF para comprovação institucional de horas [Sousa 2026].

O restante deste artigo está organizado da seguinte forma: a Seção 2 apresenta a fundamentação teórica e discute trabalhos correlatos; a Seção 3 detalha a metodologia da pesquisa e o Processo de Desenvolvimento de Software (PDS) aplicado, abrangendo requisitos, arquitetura, auditoria cruzada por pares e saneamento de defeitos; a Seção 4 demonstra os resultados operacionais, as interfaces do sistema homologado e as limitações técnicas identificadas; e a Seção 5 expõe as conclusões e trabalhos futuros.

---

## 2. Fundamentação Teórica e Trabalhos Relacionados

Esta seção apresenta os fundamentos cognitivos e computacionais que embasam a concepção do StudyTrack. Inicialmente, discute-se o modelo psicobiológico da retenção de memória e os algoritmos de repetição espaçada; em seguida, abordam-se os padrões arquiteturais de aplicações web modernas e mecanismos de segurança da informação; por fim, realiza-se uma análise comparativa entre a plataforma proposta e soluções correlatas consolidadas no mercado.

### 2.1. Curva do Esquecimento e Sistema de Repetição Espaçada (SRS)

A retenção do aprendizado humano é regida por dinâmicas biológicas documentadas experimentalmente. A Curva do Esquecimento demonstra que a retenção mnemônica declina exponencialmente após o contato inicial com uma nova informação [Ebbinghaus 1885]. O método mais eficaz para contrapor esse declínio é a Técnica de Repetição Espaçada (*Spaced Repetition System* – SRS), sistematizada por Sebastian Leitner e formalizada algoritmicamente por Wozniak [1990].

O SRS estabelece intervenções de recordação ativa em intervalos progressivamente espaçados (1 dia, 7 dias e 30 dias após o estudo inicial), além de incorporar elementos de engajamento contínuo e *feedback* visual de progresso que estimulam a regularidade discente [Kapp 2012]. Cada revisão concluída reativa as sinapses neurais, reduzindo a inclinação da curva de esquecimento e promovendo a consolidação do conteúdo na memória de longo prazo. No StudyTrack, esse processo é automatizado transacionalmente no servidor a cada sessão de estudo registrada.

### 2.2. Arquiteturas Web Modernas e Segurança da Informação

Interfaces dedicadas à produtividade acadêmica demandam respostas rápidas e portabilidade entre dispositivos. A arquitetura de *Single Page Application* (SPA) em React.js cumpre esse papel ao desacoplar a camada de apresentação da lógica de negócios, comunicando-se via requisições assíncronas JSON sobre HTTPS [Pressman e Maxim 2021]. Na camada de serviços, o ambiente Node.js com Express.js oferece processamento não bloqueante orientado a eventos (*Event Loop*).

A camada de persistência adota o Sistema Gerenciador de Banco de Dados (SGBD) relacional PostgreSQL, assegurando propriedades ACID, integridade referencial (`ON DELETE CASCADE`) e isolamento entre contas. A segurança incorpora autenticação *stateless* com *JSON Web Tokens* (JWT), hashing criptográfico irreversível de senhas via algoritmo BCrypt, mensagens anti-enumeração e controle de taxa de tentativas (*rate limiting*), prevenindo ataques de força bruta e garantindo proteção aos dados dos estudantes [Sommerville 2019].

### 2.3. Análise Comparativa de Trabalhos Relacionados

Para demonstrar as contribuições do StudyTrack, realizou-se uma análise comparativa frente a quatro ferramentas amplamente utilizadas por estudantes: Anki (foco exclusivo em cartões de memorização atômicos, sem visão curricular de disciplinas ou horas), Notion e Trello (ambientes genéricos que exigem configuração manual complexa e carecem de motor nativo de repetição espaçada) e Forest (focado em sessões pontuais de foco baseadas em gamificação [Kapp 2012], mas sem gestão de tarefas, prazos ou agendamento de revisões). A Tabela 1 sintetiza a matriz comparativa das soluções analisadas.

**Tabela 1. Matriz comparativa entre o StudyTrack e soluções correlatas**

| Funcionalidade / Característica | StudyTrack | Anki | Notion | Forest |
| :--- | :---: | :---: | :---: | :---: |
| Acesso Web Direto sem Instalação | Sim (SPA) | Não (App Local) | Sim | Parcial |
| Gestão Curricular de Disciplinas | Sim | Não | Manual | Não |
| Estimativa e Cômputo de Carga de Tarefas | Sim | Não | Parcial | Não |
| Temporizador de Estudo em Tempo Real | Sim | Não | Não | Sim |
| Automação Algorítmica de Revisão (SRS) | Sim (D+1, 7, 30) | Sim (SM-2) | Não | Não |
| Painel com Acompanhamento de Meta | Sim | Não | Manual | Parcial |
| Emissão de Comprovante de Horas em PDF | Sim | Não | Não | Não |
| Isolamento Multi-inquilino Transacional | Sim | Parcial | Sim | Não |

Observa-se na Tabela 1 que o diferencial do StudyTrack reside na integração direta entre o planejamento de disciplinas e tarefas, a execução cronometrada de sessões e a automação algorítmica da revisão espaçada com geração de comprovante acadêmico.

---

## 3. Metodologia e Processo de Desenvolvimento de Software (PDS)

Esta seção descreve o percurso metodológico adotado na pesquisa e as etapas de engenharia de software aplicadas na construção do StudyTrack, contemplando a classificação científica do estudo, o ciclo de vida iterativo, a especificação de requisitos, a arquitetura em camadas e o processo de verificação e validação por pares.

### 3.1. Metodologia da Pesquisa e Ciclo de Vida do Software

Quanto à natureza, este trabalho classifica-se como uma pesquisa aplicada de abordagem quanti-qualitativa e caráter tecnológico-experimental, cujo objetivo consiste em conceber, implementar e avaliar empiricamente um artefato de software voltado à organização discente [Pressman e Maxim 2021]. O processo de engenharia foi conduzido sob os princípios do Manifesto Ágil [Beck et al. 2001], combinando ciclos iterativos inspirados no *Scrum* e gerenciamento visual de tarefas via *Kanban* [Schwaber e Sutherland 2020]. O controle de versão distribuído, o rastreamento de alterações e a integração contínua em nuvem foram gerenciados por meio do Git e GitHub [Chacon e Straub 2014]. O procedimento metodológico estruturou-se em cinco etapas sequenciais:

1. **Concepção e Definição do Problema:** Mapeamento das principais falhas de planejamento semanal e perda de retenção teórica enfrentadas por estudantes universitários.
2. **Engenharia de Requisitos:** Elicitação, análise e formalização contratual na Especificação de Requisitos de Software (ERS) [Sousa 2026], estabelecendo critérios verificáveis de aceite.
3. **Modelagem e Projeto Arquitetural:** Definição do esquema relacional normalizado, da arquitetura cliente-servidor em três camadas e do algoritmo de agendamento D+1, D+7 e D+30.
4. **Implementação Incremental e Refatoração:** Construção do *frontend* em React.js e da API REST em Node.js/PostgreSQL, aplicando técnicas sistemáticas de refatoração estrutural e desenvolvimento orientado a testes (TDD) [Fowler 2018].
5. **Verificação, Validação Cruzada por Pares e Homologação:** Execução de suíte automatizada de testes de API e realização de baterias sucessivas de avaliação cruzada por pares (*peer testing*), fundamentadas nas características de qualidade da norma ISO/IEC 25010 [ISO 2011] e nas técnicas de particionamento de equivalência e análise de valor-limite do syllabus ISTQB CTFL [ISTQB 2023].

### 3.2. Engenharia de Requisitos e Regras de Negócio

O levantamento formal documentado na ERS [Sousa 2026] consolidou 9 Requisitos Funcionais (RF), 3 Requisitos Não Funcionais (RNF) e 3 Regras de Negócio (RN) essenciais, apresentados na Tabela 2.

**Tabela 2. Especificação Consolidada de Requisitos e Regras de Negócio do StudyTrack**

| ID | Categoria | Descrição Sintética e Critério de Aceite |
| :--- | :--- | :--- |
| **RF-001** | Funcional | Autenticação com e-mail/senha, ativação por código, emissão de JWT e proteção anti-enumeração. |
| **RF-002** | Funcional | CRUD de matérias com limite de tamanho, personalização de cor, edição e arquivamento lógico. |
| **RF-003** | Funcional | Cadastro de tarefas vinculadas às matérias com prazo, prioridade e soma de carga pendente. |
| **RF-004** | Funcional | Baixa de tarefas concluídas com recálculo imediato do saldo de esforço acadêmico pendente. |
| **RF-005** | Funcional | Temporizador interativo e registro manual (máx. 1.440 min) com persistência em banco. |
| **RF-006** | Funcional | Agendamento algorítmico compulsório de revisões para 1, 7 e 30 dias após sessão de estudo. |
| **RF-007** | Funcional | Listagem estrita das revisões vencidas ou agendadas para o dia corrente, com baixa de conclusão. |
| **RF-008** | Funcional | Painel analítico com tempo total, matérias ativas, gráfico de distribuição e meta semanal (máx. 168h). |
| **RF-009** | Funcional | Emissão automática de comprovante acadêmico de horas estudadas em formato PDF. |
| **RNF-001** | Não Funcional | Criptografia BCrypt, proteção Bearer JWT e bloqueio temporário (cooldown) contra força bruta. |
| **RNF-002** | Não Funcional | Interface responsiva componentizada em Tailwind CSS com suporte pleno a modo escuro. |
| **RNF-003** | Não Funcional | Execução fluida em navegadores desktop e móveis (viewport 390px com menu gaveta retrátil). |
| **RN-001** | Regra de Negócio | Isolamento multi-inquilino compulsório filtrado por `user_id` em todas as consultas SQL. |
| **RN-003** | Regra de Negócio | Soft Delete: disciplinas com sessões vinculadas não sofrem exclusão física; aplica-se `is_archived = 1`. |
| **RN-004** | Regra de Negócio | Descarte compulsório de sessões de estudo inferiores a 1 minuto (60 segundos). |

### 3.3. Arquitetura e Modelagem do Sistema

A solução adota o padrão arquitetural Cliente-Servidor em três camadas desacopladas, composto por: (i) Camada de Apresentação em React.js com Vite e Tailwind CSS hospedada na rede de borda da Vercel; (ii) Camada de Serviços e Regras de Negócio em Node.js/Express hospedada em nuvem; e (iii) Camada de Persistência Relacional em PostgreSQL Serverless (NeonDB). A Figura 1 ilustra a topologia arquitetural implementada.

![Figura 1. Topologia da Arquitetura em Camadas do StudyTrack](figuras/fig1_arquitetura.png)

O fluxo de agendamento mnemônico opera por meio de uma máquina de estados determinística: ao encerrar uma sessão de estudo, o controlador valida se a duração é igual ou superior a 1 minuto (RN-004) e não excede 1.440 minutos (24 horas). Confirmada a validade, o sistema persiste a sessão na tabela `STUDY_SESSIONS` e dispara três inserções automáticas na tabela `REVISIONS`, projetando as datas de revisão para D+1, D+7 e D+30 dias. Nas consultas ao painel e à tela de revisões, aplica-se o predicado restritivo `scheduled_date <= data_atual AND completed = false`, assegurando que o estudante visualize apenas revisões vencidas ou programadas para o próprio dia (RF-007).

### 3.4. Garantia da Qualidade, Auditoria por Pares e Saneamento de Defeitos

A verificação e validação do software combinaram uma suíte automatizada de testes de integração no backend (26 asserções cobrindo autenticação, limites de campos, metas e regras de negócio) e baterias sucessivas de avaliação cruzada por pares (*peer testing*) conduzidas de forma cega e independente por equipes externas sobre o ambiente produtivo (`https://studytrack-pds.vercel.app`), seguindo os critérios de qualidade da ISO/IEC 25010 [ISO 2011] e técnicas de caixa-preta e valor-limite do ISTQB [2023].

Os apontamentos coletados ao longo das baterias de auditoria foram analisados, agrupados por módulo arquitetural e integralmente saneados na base de código mediante refatoração orientada a testes [Fowler 2018], conforme consolidado na Tabela 3.

**Tabela 3. Matriz de Defeitos Identificados na Auditoria e Ações Corretivas de Engenharia**

| ID | Requisito Impactado | Defeito Detectado na Auditoria | Ação Corretiva de Engenharia Implementada |
| :--- | :--- | :--- | :--- |
| **DF-01** | RF-002 (Matérias) | Cartão de matéria sem edição e campos livres sem teto de caracteres. | Rota `PUT /subjects/:id` criada; limites de 50 (nome), 300 (descrição) e 100 (tags) com truncamento visual. |
| **DF-02** | RF-007 (Revisões) | Revisões de datas futuras (+7 e +30 dias) exibidas antecipadamente. | Filtro SQL e client-side estrito (`scheduled_date <= hoje`) exibindo apenas revisões vencidas ou do dia. |
| **DF-03** | RF-008 (Dashboard) | Indicador de matérias ativas e meta semanal aceitando valores acima de 168h. | Contagem real (`is_archived = 0`), teto de 168h (10.080 min) na meta e validação em português na UI. |
| **DF-04** | RF-001 / RNF-001 | Mensagens distintas no login (enumeração) e ausência de bloqueio por tentativas. | Mensagem única genérica ('E-mail ou senha incorretos') e cooldown HTTP 429 de 60s após 5 falhas. |
| **DF-05** | RN-003 (Soft Delete) | Exclusão física de matéria apagando sessões de estudo vinculadas. | Interceptação no backend: matérias com sessões recebem arquivamento automático (`is_archived = 1`). |
| **DF-06** | RF-005 / RN-004 | Sessões < 1 min aceitas, duração manual sem teto e matéria incorreta via tarefa. | Descarte < 60s, teto manual de 1.440 min (24h) e sincronização de `subject_id` da tarefa vinculada. |
| **DF-07** | RNF-002 / RF-009 | Barra de rolagem horizontal de 256px e coluna PDF sem conversão < 60 min. | Ajuste `flex-1` sem `overflow-x` no Layout, menu *drawer* mobile e formatação PDF padronizada ('0h Xmin'). |

---

## 4. Resultados, Demonstração do Sistema e Limitações

Esta seção apresenta as interfaces funcionais homologadas do StudyTrack em operação no ambiente produtivo e discute as limitações técnicas mapeadas durante a avaliação experimental.

### 4.1. Demonstração das Interfaces Homologadas

A versão homologada do StudyTrack entrega uma experiência fluida e integrada aos estudantes. A Figura 2(a) apresenta o **Painel Analítico Central (Dashboard)**, no qual o estudante acompanha o Tempo Total acumulado (`0h 45min`), o progresso percentual da Meta Semanal (`0h 45min / 4h – 19%`), o indicador de Revisões Pendentes para a data corrente (`0`), o total de Matérias Ativas (`2`), o botão de exportação de comprovante em PDF e o gráfico proporcional de rosca (*Donut Chart*) gerado pela biblioteca Recharts, distinguindo visualmente a dedicação entre *Engenharia de Software* e *Banco de Dados*. Ao lado, a Figura 2(b) exibe a tela **Suas Matérias**, estruturada em cartões responsivos com faixa lateral cromática personalizada, *badges* de categoria/período (`2 Periodo`) e barra de ações rápidas para edição cadastral (RF-002), arquivamento manual e exclusão protegida por *soft delete* (RN-003).

![Figura 2. Interfaces principais do StudyTrack: (a) Painel Analítico e (b) Gestão de Matérias](figuras/fig2_painel_materias.png)

A Figura 3(a) ilustra a **Agenda de Tarefas**, destacando no topo o banner de **Esforço Total Pendente** (`1.0 horas` estimadas para limpar a agenda atual) e a listagem de entregas com identificação da disciplina (*Banco de Dados*), data limite (`16 de novembro`), carga estimada (`1h`) e criticidade (`Alta`), além do acionador direto do cronômetro vinculado. Por sua vez, a Figura 3(b) demonstra o módulo de **Sessões de Estudo**, composto pelo **Cronômetro de Estudo** em tempo real, pelo formulário lateral de registro manual com limite de 1.440 minutos, pelo quadro de **Revisões Pendentes** (que oculta agendamentos futuros até a chegada da data programada D+1, D+7 e D+30, conforme RF-007) e pelo **Histórico Recente** detalhando as sessões concluídas (`30 min` em *Engenharia de Software* e `15 min` em *Banco de Dados*).

![Figura 3. Módulos operacionais do StudyTrack: (a) Agenda de Tarefas e (b) Cronômetro e Sessões de Estudo](figuras/fig3_tarefas_sessoes.png)

### 4.2. Limitações Técnicas e Operacionais

A análise crítica do artefato desenvolvido permitiu identificar três limitações técnicas na arquitetura atual que orientam sua evolução:

1. **Mecanismo de Persistência do Cronômetro em Segundo Plano (*Background Tab Throttling*):** Na implementação atual do contexto global (`TimerContext`), o incremento e o decremento de segundos utilizam a função nativa `setInterval` executada na *thread* principal (*main thread*) do navegador. Conforme as políticas modernas de economia de recursos de navegadores baseados em Chromium, Gecko e WebKit, quando o usuário minimiza a janela ou alterna para outra aba por períodos prolongados, o navegador aplica restrição de frequência (*timer throttling*), reduzindo a cadência de disparos de `1000 ms` ou suspendendo temporariamente a aba em dispositivos móveis. Além disso, o fechamento acidental da aba interrompe o estado em memória. A mitigação definitiva dessa limitação requer a migração do contador para uma *thread* dedicada em segundo plano via **Web Workers API**, aliada à persistência do instante exato de início (`startTimestamp = Date.now()`) no `localStorage`, calculando o tempo decorrido por diferença matemática de *timestamps* independentemente de *throttling* visual.
2. **Ausência de Notificações *Web Push* Nativas:** Na versão atual, os alertas de revisões pendentes ocorrem de forma passiva na interface da aplicação (*in-app*) e a comunicação ativa por e-mail restringe-se ao envio de códigos de confirmação e recuperação de senha via SMTP. A plataforma ainda não dispõe de um *Service Worker* registrado com a *Web Push API* (chaves VAPID) para emitir notificações nativas no sistema operacional quando o navegador encontra-se fechado.
3. **Dependência de Conectividade Contínua:** Por operar como uma SPA conectada a uma API REST remota e banco em nuvem, o carregamento de tarefas e a gravação de sessões demandam conexão ativa à internet, não contando ainda com fila de sincronização *offline-first* via *IndexedDB*.

---

## 5. Conclusão e Trabalhos Futuros

O desenvolvimento do **StudyTrack** cumpriu integralmente os objetivos estabelecidos no escopo do PDS, entregando uma solução web funcional e validada que alia engenharia de software moderna aos fundamentos cognitivos da retenção mnemônica. A integração entre planejamento de disciplinas e tarefas, cronometragem de sessões e automação algorítmica da repetição espaçada (D+1, D+7 e D+30) oferece aos estudantes universitários um instrumento objetivo contra a desorganização acadêmica.

Sob a ótica metodológica, a condução do projeto em ciclos iterativos combinada às baterias de auditoria cruzada por pares (*peer testing*) demonstrou alta eficácia prática na descoberta de casos de borda, permitindo elevar a robustez de segurança (anti-enumeração e *rate limiting*), a validação de limites de entrada e a estabilidade responsiva da interface até atingir 100% de aprovação na suíte de testes de homologação.

Para trabalhos futuros, propõem-se quatro evoluções diretas a partir das limitações mapeadas: (i) refatoração do motor do cronômetro utilizando **Web Workers** e sincronização baseada em *timestamps* persistidos em `localStorage` / `IndexedDB` para operação imune a minimizações de tela; (ii) implementação de *Progressive Web App* (PWA) com *Service Workers* e *Web Push Notifications* nativas para alertar revisões vencidas; (iii) integração via padrão LTI com ambientes virtuais de aprendizagem (Moodle e Google Classroom); e (iv) expansão dos mecanismos de gamificação com ofensivas semanais (*streaks*) e metas colaborativas.

### Declaração de Uso de Inteligência Artificial Generativa

Em conformidade com as diretrizes institucionais e as boas práticas de transparência científica da Sociedade Brasileira de Computação [SBC 2024], os autores declaram que ferramentas de Inteligência Artificial Generativa foram utilizadas exclusivamente como instrumento de apoio técnico ao longo do projeto, abrangendo auxílio analítico na depuração sistemática de código, estruturação de scripts de testes automatizados e revisão ortográfica/gramatical. A concepção do sistema, as decisões de engenharia, a execução dos testes, a análise dos resultados e a redação final deste artigo são de autoria e inteira responsabilidade dos autores.

---

## Referências

""" + "\n\n".join([f"{a}*{t}*{s}" for a, t, s in REFERENCES]) + "\n"

md_path = os.path.join(BASE_DIR, "Artigo_Cientifico_StudyTrack.md")
with open(md_path, "w", encoding="utf-8") as f:
    f.write(md_content)

print("MARKDOWN SAVED:", md_path)

# ==============================================================================
# 2. GENERATE WORD DOCUMENT (.docx) IN STRICT SBC FORMAT
# ==============================================================================

def set_cell_border(cell, **kwargs):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = tcPr.first_child_found_in("w:tcBorders")
    if tcBorders is None:
        tcBorders = OxmlElement('w:tcBorders')
        tcPr.append(tcBorders)
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        edge_data = kwargs.get(edge)
        if edge_data:
            tag = 'w:{}'.format(edge)
            element = tcBorders.find(qn(tag))
            if element is None:
                element = OxmlElement(tag)
                tcBorders.append(element)
            for key in ["val", "color", "sz", "space"]:
                if key in edge_data:
                    element.set(qn('w:{}'.format(key)), str(edge_data[key]))


def set_cell_margins(cell, top=60, bottom=60, left=100, right=100):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)


def set_cell_shading(cell, color_hex):
    shading = OxmlElement('w:shd')
    shading.set(qn('w:val'), 'clear')
    shading.set(qn('w:color'), 'auto')
    shading.set(qn('w:fill'), color_hex)
    cell._tc.get_or_add_tcPr().append(shading)


def build_docx(docx_path):
    doc = docx.Document()

    # Page setup: A4, Top 3.5cm, Bottom 2.5cm, Left 3.0cm, Right 3.0cm (Norma SBC)
    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(3.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin = Cm(3.0)
        section.right_margin = Cm(3.0)

    # Default style: Times New Roman 12pt, single line spacing
    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Times New Roman'
    style_normal.font.size = Pt(12)
    style_normal.font.color.rgb = RGBColor(0, 0, 0)

    # Helper functions for SBC paragraphs
    def add_title(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(12)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.first_line_indent = Cm(0)
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(16)
        r.font.bold = True

    def add_authors(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.first_line_indent = Cm(0)
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)
        r.font.bold = True

    def add_affiliation(lines, email_line):
        for line in lines:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.first_line_indent = Cm(0)
            r = p.add_run(line)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(10)
        pe = doc.add_paragraph()
        pe.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pe.paragraph_format.space_before = Pt(4)
        pe.paragraph_format.space_after = Pt(14)
        pe.paragraph_format.line_spacing = 1.0
        pe.paragraph_format.first_line_indent = Cm(0)
        re = pe.add_run(email_line)
        re.font.name = 'Courier New'
        re.font.size = Pt(10)

    def add_abstract_block(label, text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.left_indent = Cm(0.8)
        p.paragraph_format.right_indent = Cm(0.8)
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(10)
        p.paragraph_format.line_spacing = 1.0
        r_lbl = p.add_run(label + " ")
        r_lbl.font.name = 'Times New Roman'
        r_lbl.font.size = Pt(12)
        r_lbl.font.bold = True
        r_lbl.font.italic = True
        r_txt = p.add_run(text)
        r_txt.font.name = 'Times New Roman'
        r_txt.font.size = Pt(12)
        r_txt.font.italic = True

    def add_section_heading(text, level=1):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.keep_with_next = True
        if level == 1:
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(6)
            r = p.add_run(text)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(13)
            r.font.bold = True
        else:
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(4)
            r = p.add_run(text)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(12)
            r.font.bold = True

    def add_body_p(text, is_first=False):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.first_line_indent = Cm(0) if is_first else Cm(1.27)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)
        return p

    def add_numbered_item(num_str, bold_prefix, rest_text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.left_indent = Cm(0.8)
        p.paragraph_format.first_line_indent = Cm(-0.5)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.0
        r1 = p.add_run(f"{num_str} ")
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(12)
        r1.font.bold = True
        r2 = p.add_run(bold_prefix + " ")
        r2.font.name = 'Times New Roman'
        r2.font.size = Pt(12)
        r2.font.bold = True
        r3 = p.add_run(rest_text)
        r3.font.name = 'Times New Roman'
        r3.font.size = Pt(12)

    def add_sbc_table(caption_text, headers, rows, col_widths_cm, center_cols=None):
        if center_cols is None:
            center_cols = []
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.first_line_indent = Cm(0)
        p_cap.paragraph_format.space_before = Pt(8)
        p_cap.paragraph_format.space_after = Pt(4)
        p_cap.paragraph_format.keep_with_next = True
        r_cap = p_cap.add_run(caption_text)
        r_cap.font.name = 'Times New Roman'
        r_cap.font.size = Pt(10)
        r_cap.font.bold = True

        tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.autofit = False

        border_spec = {"val": "single", "sz": "4", "space": "0", "color": "333333"}

        # Header row
        hdr_cells = tbl.rows[0].cells
        for ci, h_text in enumerate(headers):
            cell = hdr_cells[ci]
            cell.width = Cm(col_widths_cm[ci])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_shading(cell, "EAEAEA")
            set_cell_border(cell, top=border_spec, bottom=border_spec, left=border_spec, right=border_spec)
            set_cell_margins(cell, top=50, bottom=50, left=80, right=80)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if (ci in center_cols or ci > 0) else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            r = p.add_run(h_text)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(9.5)
            r.font.bold = True

        # Data rows
        for ri, row_data in enumerate(rows):
            row_cells = tbl.rows[ri + 1].cells
            is_total_row = (ri == len(rows) - 1 and row_data[0].startswith("Total"))
            for ci, val in enumerate(row_data):
                cell = row_cells[ci]
                cell.width = Cm(col_widths_cm[ci])
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                if is_total_row:
                    set_cell_shading(cell, "F5F5F5")
                set_cell_border(cell, top=border_spec, bottom=border_spec, left=border_spec, right=border_spec)
                set_cell_margins(cell, top=45, bottom=45, left=80, right=80)
                p = cell.paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER if (ci in center_cols) else WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.first_line_indent = Cm(0)
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.0
                r = p.add_run(val)
                r.font.name = 'Times New Roman'
                r.font.size = Pt(9.5)
                if is_total_row or (ci == 0 and val.startswith(("RF-", "RNF-", "RN-", "DF-"))):
                    r.font.bold = True

        p_after = doc.add_paragraph()
        p_after.paragraph_format.space_before = Pt(0)
        p_after.paragraph_format.space_after = Pt(4)

    def add_sbc_figure(img_path, caption_text, width_cm=14.8):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.first_line_indent = Cm(0)
        p_img.paragraph_format.space_before = Pt(6)
        p_img.paragraph_format.space_after = Pt(2)
        p_img.paragraph_format.keep_with_next = True
        r_img = p_img.add_run()
        r_img.add_picture(img_path, width=Cm(width_cm))

        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.first_line_indent = Cm(0)
        p_cap.paragraph_format.space_before = Pt(2)
        p_cap.paragraph_format.space_after = Pt(8)
        r_cap = p_cap.add_run(caption_text)
        r_cap.font.name = 'Times New Roman'
        r_cap.font.size = Pt(10)
        r_cap.font.bold = True

    # --- BUILD DOCUMENT CONTENT ---
    add_title(TITLE_PT)
    add_authors(AUTHORS)
    add_affiliation(AFFILIATION_LINES, EMAILS)

    # Abstract first, then Resumo (SBC Pattern)
    add_abstract_block("Abstract.", ABSTRACT_TEXT)
    add_abstract_block("Resumo.", RESUMO_TEXT)

    # 1. Introdução
    add_section_heading("1. Introdução", level=1)
    add_body_p(
        "A expansão das demandas acadêmicas no ensino superior impõe aos estudantes desafios críticos quanto à gestão "
        "autônoma do tempo e à retenção duradoura de conteúdos programáticos densos. Historicamente, grande parte do "
        "corpo discente recorre a mecanismos empíricos e desestruturados — como anotações avulsas, agendas físicas ou "
        "planilhas genéricas. Essa abordagem rudimentar frequentemente desencadeia a procrastinação invisível, "
        "caracterizada pela falsa percepção de produtividade decorrente da ausência de métricas objetivas de dedicação "
        "real [Sommerville 2019].",
        is_first=True
    )
    add_body_p(
        "Aliada à desorganização temporal, constata-se a rápida degradação mnemônica descrita pela Curva do Esquecimento: "
        "sem recapitulações ativas programadas, perde-se até 70% das informações recém-adquiridas em menos de 48 horas "
        "[Ebbinghaus 1885]. As soluções comerciais vigentes falham em suprir essa demanda de forma integrada: ferramentas "
        "de flashcards demandam parametrizações atômicas exaustivas sem conexão com a grade curricular, enquanto "
        "gerenciadores corporativos de tarefas ignoram os intervalos biológicos de consolidação da memória [Wozniak 1990]."
    )
    add_body_p(
        "Nesse cenário, este artigo apresenta a engenharia, o desenvolvimento e a homologação do StudyTrack, plataforma "
        "concebida no âmbito da disciplina de Prática em Desenvolvimento de Software (PDS) do Centro Universitário Alfredo "
        "Nasser (UNIFAN). A solução unifica, em uma interface Single Page Application (SPA) acessível diretamente via "
        "navegador web sem dependência de instalação, o controle curricular de disciplinas, o cômputo cumulativo de "
        "esforço para entregas, a cronometragem interativa de estudos, o agendamento automatizado de revisões e a "
        "extração de relatórios analíticos em PDF para comprovação institucional de horas [Sousa 2026]."
    )
    add_body_p(
        "O restante deste artigo está organizado da seguinte forma: a Seção 2 apresenta a fundamentação teórica e discute "
        "trabalhos correlatos; a Seção 3 detalha a metodologia da pesquisa e o Processo de Desenvolvimento de Software "
        "(PDS) aplicado, abrangendo requisitos, arquitetura, auditoria cruzada por pares e saneamento de defeitos; a "
        "Seção 4 demonstra os resultados operacionais, as interfaces do sistema homologado e as limitações técnicas "
        "identificadas; e a Seção 5 expõe as conclusões e trabalhos futuros."
    )

    # 2. Fundamentação Teórica e Trabalhos Relacionados
    add_section_heading("2. Fundamentação Teórica e Trabalhos Relacionados", level=1)
    add_body_p(
        "Esta seção apresenta os fundamentos cognitivos e computacionais que embasam a concepção do StudyTrack. "
        "Inicialmente, discute-se o modelo psicobiológico da retenção de memória e os algoritmos de repetição espaçada; "
        "em seguida, abordam-se os padrões arquiteturais de aplicações web modernas e mecanismos de segurança da "
        "informação; por fim, realiza-se uma análise comparativa entre a plataforma proposta e soluções correlatas "
        "consolidadas no mercado.",
        is_first=True
    )

    add_section_heading("2.1. Curva do Esquecimento e Sistema de Repetição Espaçada (SRS)", level=2)
    add_body_p(
        "A retenção do aprendizado humano é regida por dinâmicas biológicas documentadas experimentalmente. A Curva do "
        "Esquecimento demonstra que a retenção mnemônica declina exponencialmente após o contato inicial com uma nova "
        "informação [Ebbinghaus 1885]. O método mais eficaz para contrapor esse declínio é a Técnica de Repetição "
        "Espaçada (Spaced Repetition System – SRS), sistematizada por Sebastian Leitner e formalizada algoritmicamente "
        "por Wozniak [1990].",
        is_first=True
    )
    add_body_p(
        "O SRS estabelece intervenções de recordação ativa em intervalos progressivamente espaçados (1 dia, 7 dias e 30 "
        "dias após o estudo inicial), além de incorporar elementos de engajamento contínuo e feedback visual de progresso "
        "que estimulam a regularidade discente [Kapp 2012]. Cada revisão concluída reativa as sinapses neurais, reduzindo "
        "a inclinação da curva de esquecimento e promovendo a consolidação do conteúdo na memória de longo prazo. No "
        "StudyTrack, esse processo é automatizado transacionalmente no servidor a cada sessão de estudo registrada."
    )

    add_section_heading("2.2. Arquiteturas Web Modernas e Segurança da Informação", level=2)
    add_body_p(
        "Interfaces dedicadas à produtividade acadêmica demandam respostas rápidas e portabilidade entre dispositivos. "
        "A arquitetura de Single Page Application (SPA) em React.js cumpre esse papel ao desacoplar a camada de "
        "apresentação da lógica de negócios, comunicando-se via requisições assíncronas JSON sobre HTTPS [Pressman e "
        "Maxim 2021]. Na camada de serviços, o ambiente Node.js com Express.js oferece processamento não bloqueante "
        "orientado a eventos (Event Loop).",
        is_first=True
    )
    add_body_p(
        "A camada de persistência adota o Sistema Gerenciador de Banco de Dados (SGBD) relacional PostgreSQL, assegurando "
        "propriedades ACID, integridade referencial (ON DELETE CASCADE) e isolamento entre contas. A segurança incorpora "
        "autenticação stateless com JSON Web Tokens (JWT), hashing criptográfico irreversível de senhas via algoritmo "
        "BCrypt, mensagens anti-enumeração e controle de taxa de tentativas (rate limiting), prevenindo ataques de força "
        "bruta e garantindo proteção aos dados dos estudantes [Sommerville 2019]."
    )

    add_section_heading("2.3. Análise Comparativa de Trabalhos Relacionados", level=2)
    add_body_p(
        "Para demonstrar as contribuições do StudyTrack, realizou-se uma análise comparativa frente a quatro ferramentas "
        "amplamente utilizadas por estudantes: Anki (foco exclusivo em cartões de memorização atômicos, sem visão "
        "curricular de disciplinas ou horas), Notion e Trello (ambientes genéricos que exigem configuração manual "
        "complexa e carecem de motor nativo de repetição espaçada) e Forest (focado em sessões pontuais de foco baseadas "
        "em gamificação [Kapp 2012], mas sem gestão de tarefas, prazos ou agendamento de revisões). A Tabela 1 sintetiza "
        "a matriz comparativa das soluções analisadas.",
        is_first=True
    )

    add_sbc_table(
        "Tabela 1. Matriz comparativa entre o StudyTrack e soluções correlatas",
        TABLE1_HEADERS,
        TABLE1_ROWS,
        [5.8, 2.5, 2.5, 2.1, 2.1],
        center_cols=[1, 2, 3, 4]
    )

    add_body_p(
        "Observa-se na Tabela 1 que o diferencial do StudyTrack reside na integração direta entre o planejamento de "
        "disciplinas e tarefas, a execução cronometrada de sessões e a automação algorítmica da revisão espaçada com "
        "geração de comprovante acadêmico."
    )

    # 3. Metodologia e PDS
    add_section_heading("3. Metodologia e Processo de Desenvolvimento de Software (PDS)", level=1)
    add_body_p(
        "Esta seção descreve o percurso metodológico adotado na pesquisa e as etapas de engenharia de software aplicadas "
        "na construção do StudyTrack, contemplando a classificação científica do estudo, o ciclo de vida iterativo, a "
        "especificação de requisitos, a arquitetura em camadas e o processo de verificação e validação por pares.",
        is_first=True
    )

    add_section_heading("3.1. Metodologia da Pesquisa e Ciclo de Vida do Software", level=2)
    add_body_p(
        "Quanto à natureza, este trabalho classifica-se como uma pesquisa aplicada de abordagem quanti-qualitativa e "
        "caráter tecnológico-experimental, cujo objetivo consiste em conceber, implementar e avaliar empiricamente um "
        "artefato de software voltado à organização discente [Pressman e Maxim 2021]. O processo de engenharia foi "
        "conduzido sob os princípios do Manifesto Ágil [Beck et al. 2001], combinando ciclos iterativos inspirados no "
        "Scrum e gerenciamento visual de tarefas via Kanban [Schwaber e Sutherland 2020]. O controle de versão "
        "distribuído, o rastreamento de alterações e a integração contínua em nuvem foram gerenciados por meio do Git e "
        "GitHub [Chacon e Straub 2014]. O procedimento metodológico estruturou-se em cinco etapas sequenciais:",
        is_first=True
    )
    add_numbered_item("1.", "Concepção e Definição do Problema:", "Mapeamento das principais falhas de planejamento semanal e perda de retenção teórica enfrentadas por estudantes universitários.")
    add_numbered_item("2.", "Engenharia de Requisitos:", "Elicitação, análise e formalização contratual na Especificação de Requisitos de Software (ERS) [Sousa 2026], estabelecendo critérios verificáveis de aceite.")
    add_numbered_item("3.", "Modelagem e Projeto Arquitetural:", "Definição do esquema relacional normalizado, da arquitetura cliente-servidor em três camadas e do algoritmo de agendamento D+1, D+7 e D+30.")
    add_numbered_item("4.", "Implementação Incremental e Refatoração:", "Construção do frontend em React.js e da API REST em Node.js/PostgreSQL, aplicando técnicas sistemáticas de refatoração estrutural e desenvolvimento orientado a testes (TDD) [Fowler 2018].")
    add_numbered_item("5.", "Verificação, Validação Cruzada por Pares e Homologação:", "Execução de suíte automatizada de testes de API e realização de baterias sucessivas de avaliação cruzada por pares (peer testing), fundamentadas nas características de qualidade da norma ISO/IEC 25010 [ISO 2011] e nas técnicas de particionamento de equivalência e análise de valor-limite do syllabus ISTQB CTFL [ISTQB 2023].")

    add_section_heading("3.2. Engenharia de Requisitos e Regras de Negócio", level=2)
    add_body_p(
        "O levantamento formal documentado na ERS [Sousa 2026] consolidou 9 Requisitos Funcionais (RF), 3 Requisitos Não "
        "Funcionais (RNF) e 3 Regras de Negócio (RN) essenciais, apresentados na Tabela 2.",
        is_first=True
    )

    add_sbc_table(
        "Tabela 2. Especificação Consolidada de Requisitos e Regras de Negócio do StudyTrack",
        TABLE2_HEADERS,
        TABLE2_ROWS,
        [2.0, 2.8, 10.2],
        center_cols=[0, 1]
    )

    add_section_heading("3.3. Arquitetura e Modelagem do Sistema", level=2)
    add_body_p(
        "A solução adota o padrão arquitetural Cliente-Servidor em três camadas desacopladas, composto por: (i) Camada "
        "de Apresentação em React.js com Vite e Tailwind CSS hospedada na rede de borda da Vercel; (ii) Camada de "
        "Serviços e Regras de Negócio em Node.js/Express hospedada em nuvem; e (iii) Camada de Persistência Relacional "
        "em PostgreSQL Serverless (NeonDB). A Figura 1 ilustra a topologia arquitetural implementada.",
        is_first=True
    )

    add_sbc_figure(fig1_path, "Figura 1. Topologia da Arquitetura em Camadas do StudyTrack", width_cm=14.6)

    add_body_p(
        "O fluxo de agendamento mnemônico opera por meio de uma máquina de estados determinística: ao encerrar uma "
        "sessão de estudo, o controlador valida se a duração é igual ou superior a 1 minuto (RN-004) e não excede 1.440 "
        "minutos (24 horas). Confirmada a validade, o sistema persiste a sessão na tabela STUDY_SESSIONS e dispara três "
        "inserções automáticas na tabela REVISIONS, projetando as datas de revisão para D+1, D+7 e D+30 dias. Nas "
        "consultas ao painel e à tela de revisões, aplica-se o predicado restritivo scheduled_date <= data_atual AND "
        "completed = false, assegurando que o estudante visualize apenas revisões vencidas ou programadas para o próprio "
        "dia (RF-007)."
    )

    add_section_heading("3.4. Garantia da Qualidade, Auditoria por Pares e Saneamento de Defeitos", level=2)
    add_body_p(
        "A verificação e validação do software combinaram uma suíte automatizada de testes de integração no backend "
        "(26 asserções cobrindo autenticação, limites de campos, metas e regras de negócio) e baterias sucessivas de "
        "avaliação cruzada por pares (peer testing) conduzidas de forma cega e independente por equipes externas sobre "
        "o ambiente produtivo (https://studytrack-pds.vercel.app), seguindo os critérios de qualidade da ISO/IEC 25010 "
        "[ISO 2011] e técnicas de caixa-preta e valor-limite do ISTQB [2023].",
        is_first=True
    )
    add_body_p(
        "Os apontamentos coletados ao longo das baterias de auditoria foram analisados, agrupados por módulo "
        "arquitetural e integralmente saneados na base de código mediante refatoração orientada a testes [Fowler 2018], "
        "conforme consolidado na Tabela 3."
    )

    add_sbc_table(
        "Tabela 3. Matriz de Defeitos Identificados na Auditoria e Ações Corretivas de Engenharia",
        TABLE3_HEADERS,
        TABLE3_ROWS,
        [1.5, 2.7, 4.8, 6.0],
        center_cols=[0, 1]
    )

    # 4. Resultados, Demonstração do Sistema e Limitações
    add_section_heading("4. Resultados, Demonstração do Sistema e Limitações", level=1)
    add_body_p(
        "Esta seção apresenta as interfaces funcionais homologadas do StudyTrack em operação no ambiente produtivo e "
        "discute as limitações técnicas mapeadas durante a avaliação experimental.",
        is_first=True
    )

    add_section_heading("4.1. Demonstração das Interfaces Homologadas", level=2)
    add_body_p(
        "A versão homologada do StudyTrack entrega uma experiência fluida e integrada aos estudantes. A Figura 2(a) "
        "apresenta o Painel Analítico Central (Dashboard), no qual o estudante acompanha o Tempo Total acumulado "
        "(0h 45min), o progresso percentual da Meta Semanal (0h 45min / 4h – 19%), o indicador de Revisões Pendentes "
        "para a data corrente (0), o total de Matérias Ativas (2), o botão de exportação de comprovante em PDF e o "
        "gráfico proporcional de rosca (Donut Chart) gerado pela biblioteca Recharts, distinguindo visualmente a "
        "dedicação entre Engenharia de Software e Banco de Dados. Ao lado, a Figura 2(b) exibe a tela Suas Matérias, "
        "estruturada em cartões responsivos com faixa lateral cromática personalizada, badges de categoria/período "
        "(2 Periodo) e barra de ações rápidas para edição cadastral (RF-002), arquivamento manual e exclusão protegida "
        "por soft delete (RN-003).",
        is_first=True
    )

    add_sbc_figure(
        fig2_combined_path,
        "Figura 2. Interfaces principais do StudyTrack: (a) Painel Analítico e (b) Gestão de Matérias",
        width_cm=14.8
    )

    add_body_p(
        "A Figura 3(a) ilustra a Agenda de Tarefas, destacando no topo o banner de Esforço Total Pendente (1.0 horas "
        "estimadas para limpar a agenda atual) e a listagem de entregas com identificação da disciplina (Banco de Dados), "
        "data limite (16 de novembro), carga estimada (1h) e criticidade (Alta), além do acionador direto do cronômetro "
        "vinculado. Por sua vez, a Figura 3(b) demonstra o módulo de Sessões de Estudo, composto pelo Cronômetro de "
        "Estudo em tempo real, pelo formulário lateral de registro manual com limite de 1.440 minutos, pelo quadro de "
        "Revisões Pendentes (que oculta agendamentos futuros até a chegada da data programada D+1, D+7 e D+30, conforme "
        "RF-007) e pelo Histórico Recente detalhando as sessões concluídas (30 min em Engenharia de Software e 15 min em "
        "Banco de Dados)."
    )

    add_sbc_figure(
        fig3_combined_path,
        "Figura 3. Módulos operacionais do StudyTrack: (a) Agenda de Tarefas e (b) Cronômetro e Sessões de Estudo",
        width_cm=14.8
    )

    add_section_heading("4.2. Limitações Técnicas e Operacionais", level=2)
    add_body_p(
        "A análise crítica do artefato desenvolvido permitiu identificar três limitações técnicas na arquitetura atual "
        "que orientam sua evolução:",
        is_first=True
    )
    add_numbered_item(
        "1.",
        "Mecanismo de Persistência do Cronômetro em Segundo Plano (Background Tab Throttling):",
        "Na implementação atual do contexto global (TimerContext), o incremento e o decremento de segundos utilizam a "
        "função nativa setInterval executada na thread principal (main thread) do navegador. Conforme as políticas "
        "modernas de economia de recursos de navegadores baseados em Chromium, Gecko e WebKit, quando o usuário minimiza "
        "a janela ou alterna para outra aba por períodos prolongados, o navegador aplica restrição de frequência (timer "
        "throttling), reduzindo a cadência de disparos de 1000 ms ou suspendendo temporariamente a aba em dispositivos "
        "móveis. Além disso, o fechamento acidental da aba interrompe o estado em memória. A mitigação definitiva dessa "
        "limitação requer a migração do contador para uma thread dedicada em segundo plano via Web Workers API, aliada "
        "à persistência do instante exato de início (startTimestamp = Date.now()) no localStorage, calculando o tempo "
        "decorrido por diferença matemática de timestamps independentemente de throttling visual."
    )
    add_numbered_item(
        "2.",
        "Ausência de Notificações Web Push Nativas:",
        "Na versão atual, os alertas de revisões pendentes ocorrem de forma passiva na interface da aplicação (in-app) "
        "e a comunicação ativa por e-mail restringe-se ao envio de códigos de confirmação e recuperação de senha via "
        "SMTP. A plataforma ainda não dispõe de um Service Worker registrado com a Web Push API (chaves VAPID) para "
        "emitir notificações nativas no sistema operacional quando o navegador encontra-se fechado."
    )
    add_numbered_item(
        "3.",
        "Dependência de Conectividade Contínua:",
        "Por operar como uma SPA conectada a uma API REST remota e banco em nuvem, o carregamento de tarefas e a "
        "gravação de sessões demandam conexão ativa à internet, não contando ainda com fila de sincronização "
        "offline-first via IndexedDB."
    )

    # 5. Conclusão e Trabalhos Futuros
    add_section_heading("5. Conclusão e Trabalhos Futuros", level=1)
    add_body_p(
        "O desenvolvimento do StudyTrack cumpriu integralmente os objetivos estabelecidos no escopo do PDS, entregando "
        "uma solução web funcional e validada que alia engenharia de software moderna aos fundamentos cognitivos da "
        "retenção mnemônica. A integração entre planejamento de disciplinas e tarefas, cronometragem de sessões e "
        "automação algorítmica da repetição espaçada (D+1, D+7 e D+30) oferece aos estudantes universitários um "
        "instrumento objetivo contra a desorganização acadêmica.",
        is_first=True
    )
    add_body_p(
        "Sob a ótica metodológica, a condução do projeto em ciclos iterativos combinada às baterias de auditoria cruzada "
        "por pares (peer testing) demonstrou alta eficácia prática na descoberta de casos de borda, permitindo elevar a "
        "robustez de segurança (anti-enumeração e rate limiting), a validação de limites de entrada e a estabilidade "
        "responsiva da interface até atingir 100% de aprovação na suíte de testes de homologação."
    )
    add_body_p(
        "Para trabalhos futuros, propõem-se quatro evoluções diretas a partir das limitações mapeadas: (i) refatoração "
        "do motor do cronômetro utilizando Web Workers e sincronização baseada em timestamps persistidos em localStorage "
        "/ IndexedDB para operação imune a minimizações de tela; (ii) implementação de Progressive Web App (PWA) com "
        "Service Workers e Web Push Notifications nativas para alertar revisões vencidas; (iii) integração via padrão "
        "LTI com ambientes virtuais de aprendizagem (Moodle e Google Classroom); e (iv) expansão dos mecanismos de "
        "gamificação com ofensivas semanais (streaks) e metas colaborativas."
    )

    add_section_heading("Declaração de Uso de Inteligência Artificial Generativa", level=2)
    add_body_p(
        "Em conformidade com as diretrizes institucionais e as boas práticas de transparência científica da Sociedade "
        "Brasileira de Computação [SBC 2024], os autores declaram que ferramentas de Inteligência Artificial Generativa "
        "foram utilizadas exclusivamente como instrumento de apoio técnico ao longo do projeto, abrangendo auxílio "
        "analítico na depuração sistemática de código, estruturação de scripts de testes automatizados e revisão "
        "ortográfica/gramatical. A concepção do sistema, as decisões de engenharia, a execução dos testes, a análise "
        "dos resultados e a redação final deste artigo são de autoria e inteira responsabilidade dos autores.",
        is_first=True
    )

    # Referências
    add_section_heading("Referências", level=1)
    for r_author, r_title, r_rest in REFERENCES:
        p_ref = doc.add_paragraph()
        p_ref.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_ref.paragraph_format.left_indent = Cm(0.5)
        p_ref.paragraph_format.first_line_indent = Cm(-0.5)
        p_ref.paragraph_format.space_before = Pt(0)
        p_ref.paragraph_format.space_after = Pt(3)
        p_ref.paragraph_format.line_spacing = 1.0
        r1 = p_ref.add_run(r_author)
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(10)
        r2 = p_ref.add_run(r_title)
        r2.font.name = 'Times New Roman'
        r2.font.size = Pt(10)
        r2.font.italic = True
        r3 = p_ref.add_run(r_rest)
        r3.font.name = 'Times New Roman'
        r3.font.size = Pt(10)

    doc.save(docx_path)
    print("DOCX SAVED:", docx_path)


docx_out = os.path.join(BASE_DIR, "Artigo_Cientifico_StudyTrack.docx")
build_docx(docx_out)

# ==============================================================================
# 3. GENERATE PDF (.pdf) IN STRICT SBC FORMAT VIA WEASYPRINT
# ==============================================================================

def build_pdf(pdf_path):
    b64_fig1 = img_to_b64(fig1_path)
    b64_fig2 = img_to_b64(fig2_combined_path)
    b64_fig3 = img_to_b64(fig3_combined_path)

    def render_table_html(caption, headers, rows, center_cols=None, allow_break=True):
        if center_cols is None:
            center_cols = []
        ths = "".join([
            f'<th style="text-align: {"center" if (i in center_cols or i > 0) else "left"};">{h}</th>'
            for i, h in enumerate(headers)
        ])
        trs = []
        for ri, row in enumerate(rows):
            is_total = (ri == len(rows) - 1 and row[0].startswith("Total"))
            row_style = ' style="background-color: #f4f4f4; font-weight: bold; page-break-inside: avoid;"' if is_total else ' style="page-break-inside: avoid;"'
            tds = []
            for ci, val in enumerate(row):
                align = "center" if ci in center_cols else "left"
                bold_cell = 'font-weight: bold;' if (is_total or (ci == 0 and val.startswith(("RF-", "RNF-", "RN-", "DF-")))) else ''
                tds.append(f'<td style="text-align: {align}; {bold_cell}">{val}</td>')
            trs.append(f"<tr{row_style}>{''.join(tds)}</tr>")
        block_class = "table-block" if allow_break else "table-block-nobreak"
        return f"""
        <div class="{block_class}">
            <div class="table-caption">{caption}</div>
            <table class="sbc-table">
                <thead><tr>{ths}</tr></thead>
                <tbody>{''.join(trs)}</tbody>
            </table>
        </div>
        """

    t1_html = render_table_html(
        "Tabela 1. Matriz comparativa entre o StudyTrack e soluções correlatas",
        TABLE1_HEADERS, TABLE1_ROWS, center_cols=[1, 2, 3, 4]
    )
    t2_html = render_table_html(
        "Tabela 2. Especificação Consolidada de Requisitos e Regras de Negócio do StudyTrack",
        TABLE2_HEADERS, TABLE2_ROWS, center_cols=[0, 1]
    )
    t3_html = render_table_html(
        "Tabela 3. Matriz de Defeitos Identificados na Auditoria e Ações Corretivas de Engenharia",
        TABLE3_HEADERS, TABLE3_ROWS, center_cols=[0, 1]
    )

    refs_html = "".join([f'<p class="ref-item">{a}<i>{t}</i>{s}</p>' for a, t, s in REFERENCES])

    html_str = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<style>
    @page {{
        size: A4;
        margin-top: 3.3cm;
        margin-bottom: 2.4cm;
        margin-left: 3.0cm;
        margin-right: 3.0cm;
        @bottom-center {{
            content: counter(page);
            font-family: "Times New Roman", Times, serif;
            font-size: 10pt;
        }}
    }}
    body {{
        font-family: "Times New Roman", Times, serif;
        font-size: 11.5pt;
        line-height: 1.15;
        color: #000000;
        margin: 0;
        padding: 0;
    }}
    h1.paper-title {{
        font-size: 16pt;
        font-weight: bold;
        text-align: center;
        margin-top: 0;
        margin-bottom: 12pt;
        line-height: 1.2;
    }}
    .authors {{
        font-size: 12pt;
        font-weight: bold;
        text-align: center;
        margin-bottom: 6pt;
    }}
    .affiliation {{
        font-size: 10pt;
        text-align: center;
        line-height: 1.2;
        margin-bottom: 4pt;
    }}
    .emails {{
        font-family: "Courier New", Courier, monospace;
        font-size: 10pt;
        text-align: center;
        margin-top: 4pt;
        margin-bottom: 14pt;
    }}
    .abstract-box {{
        margin-left: 0.8cm;
        margin-right: 0.8cm;
        margin-bottom: 10pt;
        text-align: justify;
        font-style: italic;
        font-size: 11pt;
        line-height: 1.14;
        text-indent: 0;
    }}
    .abstract-box b {{
        font-weight: bold;
        font-style: italic;
    }}
    h2.sec-1 {{
        font-size: 13pt;
        font-weight: bold;
        margin-top: 12pt;
        margin-bottom: 5pt;
        page-break-after: avoid;
    }}
    h3.sec-2 {{
        font-size: 11.5pt;
        font-weight: bold;
        margin-top: 9pt;
        margin-bottom: 4pt;
        page-break-after: avoid;
    }}
    p.first-p {{
        text-align: justify;
        text-indent: 0cm;
        margin-top: 0;
        margin-bottom: 4pt;
    }}
    p.body-p {{
        text-align: justify;
        text-indent: 1.27cm;
        margin-top: 0;
        margin-bottom: 4pt;
    }}
    .num-list {{
        margin-top: 2pt;
        margin-bottom: 5pt;
        padding-left: 0.8cm;
    }}
    .num-item {{
        text-align: justify;
        text-indent: -0.45cm;
        margin-bottom: 3pt;
    }}
    .table-block {{
        margin-top: 6pt;
        margin-bottom: 6pt;
    }}
    .table-block-nobreak {{
        margin-top: 6pt;
        margin-bottom: 6pt;
        page-break-inside: avoid;
    }}
    .table-caption {{
        font-size: 10pt;
        font-weight: bold;
        text-align: center;
        margin-bottom: 4pt;
        page-break-after: avoid;
    }}
    table.sbc-table {{
        width: 100%;
        border-collapse: collapse;
        font-size: 9.2pt;
        line-height: 1.12;
    }}
    table.sbc-table th, table.sbc-table td {{
        border: 1px solid #333333;
        padding: 2.8pt 4.5pt;
        vertical-align: middle;
    }}
    table.sbc-table th {{
        background-color: #eaeaea;
        font-weight: bold;
    }}
    .fig-block {{
        margin-top: 6pt;
        margin-bottom: 6pt;
        text-align: center;
        page-break-inside: avoid;
    }}
    .fig-block img {{
        max-width: 90%;
        height: auto;
        border: 1px solid #d1d5db;
    }}
    .fig-caption {{
        font-size: 10pt;
        font-weight: bold;
        text-align: center;
        margin-top: 4pt;
    }}
    p.ref-item {{
        font-size: 10pt;
        text-align: justify;
        padding-left: 0.5cm;
        text-indent: -0.5cm;
        margin-top: 0;
        margin-bottom: 3pt;
        line-height: 1.12;
    }}
</style>
</head>
<body>

    <h1 class="paper-title">{TITLE_PT}</h1>
    <div class="authors">{AUTHORS}</div>
    <div class="affiliation">
        {AFFILIATION_LINES[0]}<br>
        {AFFILIATION_LINES[1]}
    </div>
    <div class="emails">{EMAILS}</div>

    <div class="abstract-box">
        <b>Abstract.</b> {ABSTRACT_TEXT}
    </div>

    <div class="abstract-box">
        <b>Resumo.</b> {RESUMO_TEXT}
    </div>

    <h2 class="sec-1">1. Introdução</h2>
    <p class="first-p">
        A expansão das demandas acadêmicas no ensino superior impõe aos estudantes desafios críticos quanto à gestão autônoma do tempo e à retenção duradoura de conteúdos programáticos densos. Historicamente, grande parte do corpo discente recorre a mecanismos empíricos e desestruturados — como anotações avulsas, agendas físicas ou planilhas genéricas. Essa abordagem rudimentar frequentemente desencadeia a <i>procrastinação invisível</i>, caracterizada pela falsa percepção de produtividade decorrente da ausência de métricas objetivas de dedicação real [Sommerville 2019].
    </p>
    <p class="body-p">
        Aliada à desorganização temporal, constata-se a rápida degradação mnemônica descrita pela <i>Curva do Esquecimento</i>: sem recapitulações ativas programadas, perde-se até 70% das informações recém-adquiridas em menos de 48 horas [Ebbinghaus 1885]. As soluções comerciais vigentes falham em suprir essa demanda de forma integrada: ferramentas de <i>flashcards</i> demandam parametrizações atômicas exaustivas sem conexão com a grade curricular, enquanto gerenciadores corporativos de tarefas ignoram os intervalos biológicos de consolidação da memória [Wozniak 1990].
    </p>
    <p class="body-p">
        Nesse cenário, este artigo apresenta a engenharia, o desenvolvimento e a homologação do <b>StudyTrack</b>, plataforma concebida no âmbito da disciplina de Prática em Desenvolvimento de Software (PDS) do Centro Universitário Alfredo Nasser (UNIFAN). A solução unifica, em uma interface <i>Single Page Application</i> (SPA) acessível diretamente via navegador web sem dependência de instalação, o controle curricular de disciplinas, o cômputo cumulativo de esforço para entregas, a cronometragem interativa de estudos, o agendamento automatizado de revisões e a extração de relatórios analíticos em PDF para comprovação institucional de horas [Sousa 2026].
    </p>
    <p class="body-p">
        O restante deste artigo está organizado da seguinte forma: a Seção 2 apresenta a fundamentação teórica e discute trabalhos correlatos; a Seção 3 detalha a metodologia da pesquisa e o Processo de Desenvolvimento de Software (PDS) aplicado, abrangendo requisitos, arquitetura, auditoria cruzada por pares e saneamento de defeitos; a Seção 4 demonstra os resultados operacionais, as interfaces do sistema homologado e as limitações técnicas identificadas; e a Seção 5 expõe as conclusões e trabalhos futuros.
    </p>

    <h2 class="sec-1">2. Fundamentação Teórica e Trabalhos Relacionados</h2>
    <p class="first-p">
        Esta seção apresenta os fundamentos cognitivos e computacionais que embasam a concepção do StudyTrack. Inicialmente, discute-se o modelo psicobiológico da retenção de memória e os algoritmos de repetição espaçada; em seguida, abordam-se os padrões arquiteturais de aplicações web modernas e mecanismos de segurança da informação; por fim, realiza-se uma análise comparativa entre a plataforma proposta e soluções correlatas consolidadas no mercado.
    </p>

    <h3 class="sec-2">2.1. Curva do Esquecimento e Sistema de Repetição Espaçada (SRS)</h3>
    <p class="first-p">
        A retenção do aprendizado humano é regida por dinâmicas biológicas documentadas experimentalmente. A <i>Curva do Esquecimento</i> demonstra que a retenção mnemônica declina exponencialmente após o contato inicial com uma nova informação [Ebbinghaus 1885]. O método mais eficaz para contrapor esse declínio é a <i>Técnica de Repetição Espaçada</i> (<i>Spaced Repetition System</i> – SRS), sistematizada por Sebastian Leitner e formalizada algoritmicamente por Wozniak [1990].
    </p>
    <p class="body-p">
        O SRS estabelece intervenções de recordação ativa em intervalos progressivamente espaçados (1 dia, 7 dias e 30 dias após o estudo inicial), além de incorporar elementos de engajamento contínuo e <i>feedback</i> visual de progresso que estimulam a regularidade discente [Kapp 2012]. Cada revisão concluída reativa as sinapses neurais, reduzindo a inclinação da curva de esquecimento e promovendo a consolidação do conteúdo na memória de longo prazo. No StudyTrack, esse processo é automatizado transacionalmente no servidor a cada sessão de estudo registrada.
    </p>

    <h3 class="sec-2">2.2. Arquiteturas Web Modernas e Segurança da Informação</h3>
    <p class="first-p">
        Interfaces dedicadas à produtividade acadêmica demandam respostas rápidas e portabilidade entre dispositivos. A arquitetura de <i>Single Page Application</i> (SPA) em React.js cumpre esse papel ao desacoplar a camada de apresentação da lógica de negócios, comunicando-se via requisições assíncronas JSON sobre HTTPS [Pressman e Maxim 2021]. Na camada de serviços, o ambiente Node.js com Express.js oferece processamento não bloqueante orientado a eventos (<i>Event Loop</i>).
    </p>
    <p class="body-p">
        A camada de persistência adota o Sistema Gerenciador de Banco de Dados (SGBD) relacional PostgreSQL, assegurando propriedades ACID, integridade referencial (<code>ON DELETE CASCADE</code>) e isolamento entre contas. A segurança incorpora autenticação <i>stateless</i> com <i>JSON Web Tokens</i> (JWT), hashing criptográfico irreversível de senhas via algoritmo BCrypt, mensagens anti-enumeração e controle de taxa de tentativas (<i>rate limiting</i>), prevenindo ataques de força bruta e garantindo proteção aos dados dos estudantes [Sommerville 2019].
    </p>

    <h3 class="sec-2">2.3. Análise Comparativa de Trabalhos Relacionados</h3>
    <p class="first-p">
        Para demonstrar as contribuições do StudyTrack, realizou-se uma análise comparativa frente a quatro ferramentas amplamente utilizadas por estudantes: Anki (foco exclusivo em cartões de memorização atômicos, sem visão curricular de disciplinas ou horas), Notion e Trello (ambientes genéricos que exigem configuração manual complexa e carecem de motor nativo de repetição espaçada) e Forest (focado em sessões pontuais de foco baseadas em gamificação [Kapp 2012], mas sem gestão de tarefas, prazos ou agendamento de revisões). A Tabela 1 sintetiza a matriz comparativa das soluções analisadas.
    </p>

    {t1_html}

    <p class="body-p">
        Observa-se na Tabela 1 que o diferencial do StudyTrack reside na integração direta entre o planejamento de disciplinas e tarefas, a execução cronometrada de sessões e a automação algorítmica da revisão espaçada com geração de comprovante acadêmico.
    </p>

    <h2 class="sec-1">3. Metodologia e Processo de Desenvolvimento de Software (PDS)</h2>
    <p class="first-p">
        Esta seção descreve o percurso metodológico adotado na pesquisa e as etapas de engenharia de software aplicadas na construção do StudyTrack, contemplando a classificação científica do estudo, o ciclo de vida iterativo, a especificação de requisitos, a arquitetura em camadas e o processo de verificação e validação por pares.
    </p>

    <h3 class="sec-2">3.1. Metodologia da Pesquisa e Ciclo de Vida do Software</h3>
    <p class="first-p">
        Quanto à natureza, este trabalho classifica-se como uma pesquisa aplicada de abordagem quanti-qualitativa e caráter tecnológico-experimental, cujo objetivo consiste em conceber, implementar e avaliar empiricamente um artefato de software voltado à organização discente [Pressman e Maxim 2021]. O processo de engenharia foi conduzido sob os princípios do Manifesto Ágil [Beck et al. 2001], combinando ciclos iterativos inspirados no <i>Scrum</i> e gerenciamento visual de tarefas via <i>Kanban</i> [Schwaber e Sutherland 2020]. O controle de versão distribuído, o rastreamento de alterações e a integração contínua em nuvem foram gerenciados por meio do Git e GitHub [Chacon e Straub 2014]. O procedimento metodológico estruturou-se em cinco etapas sequenciais:
    </p>
    <div class="num-list">
        <div class="num-item"><b>1. Concepção e Definição do Problema:</b> Mapeamento das principais falhas de planejamento semanal e perda de retenção teórica enfrentadas por estudantes universitários.</div>
        <div class="num-item"><b>2. Engenharia de Requisitos:</b> Elicitação, análise e formalização contratual na Especificação de Requisitos de Software (ERS) [Sousa 2026], estabelecendo critérios verificáveis de aceite.</div>
        <div class="num-item"><b>3. Modelagem e Projeto Arquitetural:</b> Definição do esquema relacional normalizado, da arquitetura cliente-servidor em três camadas e do algoritmo de agendamento D+1, D+7 e D+30.</div>
        <div class="num-item"><b>4. Implementação Incremental e Refatoração:</b> Construção do <i>frontend</i> em React.js e da API REST em Node.js/PostgreSQL, aplicando técnicas sistemáticas de refatoração estrutural e desenvolvimento orientado a testes (TDD) [Fowler 2018].</div>
        <div class="num-item"><b>5. Verificação, Validação Cruzada por Pares e Homologação:</b> Execução de suíte automatizada de testes de API e realização de baterias sucessivas de avaliação cruzada por pares (<i>peer testing</i>), fundamentadas nas características de qualidade da norma ISO/IEC 25010 [ISO 2011] e nas técnicas de particionamento de equivalência e análise de valor-limite do syllabus ISTQB CTFL [ISTQB 2023].</div>
    </div>

    <h3 class="sec-2">3.2. Engenharia de Requisitos e Regras de Negócio</h3>
    <p class="first-p">
        O levantamento formal documentado na ERS [Sousa 2026] consolidou 9 Requisitos Funcionais (RF), 3 Requisitos Não Funcionais (RNF) e 3 Regras de Negócio (RN) essenciais, apresentados na Tabela 2.
    </p>

    {t2_html}

    <h3 class="sec-2">3.3. Arquitetura e Modelagem do Sistema</h3>
    <p class="first-p">
        A solução adota o padrão arquitetural Cliente-Servidor em três camadas desacopladas, composto por: (i) Camada de Apresentação em React.js com Vite e Tailwind CSS hospedada na rede de borda da Vercel; (ii) Camada de Serviços e Regras de Negócio em Node.js/Express hospedada em nuvem; e (iii) Camada de Persistência Relacional em PostgreSQL Serverless (NeonDB). A Figura 1 ilustra a topologia arquitetural implementada.
    </p>

    <div class="fig-block">
        <img src="{b64_fig1}" alt="Figura 1. Topologia da Arquitetura em Camadas do StudyTrack">
        <div class="fig-caption">Figura 1. Topologia da Arquitetura em Camadas do StudyTrack</div>
    </div>

    <p class="body-p">
        O fluxo de agendamento mnemônico opera por meio de uma máquina de estados determinística: ao encerrar uma sessão de estudo, o controlador valida se a duração é igual ou superior a 1 minuto (RN-004) e não excede 1.440 minutos (24 horas). Confirmada a validade, o sistema persiste a sessão na tabela <code>STUDY_SESSIONS</code> e dispara três inserções automáticas na tabela <code>REVISIONS</code>, projetando as datas de revisão para D+1, D+7 e D+30 dias. Nas consultas ao painel e à tela de revisões, aplica-se o predicado restritivo <code>scheduled_date &lt;= data_atual AND completed = false</code>, assegurando que o estudante visualize apenas revisões vencidas ou programadas para o próprio dia (RF-007).
    </p>

    <h3 class="sec-2">3.4. Garantia da Qualidade, Auditoria por Pares e Saneamento de Defeitos</h3>
    <p class="first-p">
        A verificação e validação do software combinaram uma suíte automatizada de testes de integração no backend (26 asserções cobrindo autenticação, limites de campos, metas e regras de negócio) e baterias sucessivas de avaliação cruzada por pares (<i>peer testing</i>) conduzidas de forma cega e independente por equipes externas sobre o ambiente produtivo (<code>https://studytrack-pds.vercel.app</code>), seguindo os critérios de qualidade da ISO/IEC 25010 [ISO 2011] e técnicas de caixa-preta e valor-limite do ISTQB [2023].
    </p>
    <p class="body-p">
        Os apontamentos coletados ao longo das baterias de auditoria foram analisados, agrupados por módulo arquitetural e integralmente saneados na base de código mediante refatoração orientada a testes [Fowler 2018], conforme consolidado na Tabela 3.
    </p>

    {t3_html}

    <h2 class="sec-1">4. Resultados, Demonstração do Sistema e Limitações</h2>
    <p class="first-p">
        Esta seção apresenta as interfaces funcionais homologadas do StudyTrack em operação no ambiente produtivo e discute as limitações técnicas mapeadas durante a avaliação experimental.
    </p>

    <h3 class="sec-2">4.1. Demonstração das Interfaces Homologadas</h3>
    <p class="first-p">
        A versão homologada do StudyTrack entrega uma experiência fluida e integrada aos estudantes. A Figura 2(a) apresenta o <b>Painel Analítico Central (Dashboard)</b>, no qual o estudante acompanha o Tempo Total acumulado (<code>0h 45min</code>), o progresso percentual da Meta Semanal (<code>0h 45min / 4h – 19%</code>), o indicador de Revisões Pendentes para a data corrente (<code>0</code>), o total de Matérias Ativas (<code>2</code>), o botão de exportação de comprovante em PDF e o gráfico proporcional de rosca (<i>Donut Chart</i>) gerado pela biblioteca Recharts, distinguindo visualmente a dedicação entre <i>Engenharia de Software</i> e <i>Banco de Dados</i>. Ao lado, a Figura 2(b) exibe a tela <b>Suas Matérias</b>, estruturada em cartões responsivos com faixa lateral cromática personalizada, <i>badges</i> de categoria/período (<code>2 Periodo</code>) e barra de ações rápidas para edição cadastral (RF-002), arquivamento manual e exclusão protegida por <i>soft delete</i> (RN-003).
    </p>

    <div class="fig-block">
        <img src="{b64_fig2}" alt="Figura 2. Interfaces principais do StudyTrack">
        <div class="fig-caption">Figura 2. Interfaces principais do StudyTrack: (a) Painel Analítico e (b) Gestão de Matérias</div>
    </div>

    <p class="body-p">
        A Figura 3(a) ilustra a <b>Agenda de Tarefas</b>, destacando no topo o banner de <b>Esforço Total Pendente</b> (<code>1.0 horas</code> estimadas para limpar a agenda atual) e a listagem de entregas com identificação da disciplina (<i>Banco de Dados</i>), data limite (<code>16 de novembro</code>), carga estimada (<code>1h</code>) e criticidade (<code>Alta</code>), além do acionador direto do cronômetro vinculado. Por sua vez, a Figura 3(b) demonstra o módulo de <b>Sessões de Estudo</b>, composto pelo <b>Cronômetro de Estudo</b> em tempo real, pelo formulário lateral de registro manual com limite de 1.440 minutos, pelo quadro de <b>Revisões Pendentes</b> (que oculta agendamentos futuros até a chegada da data programada D+1, D+7 e D+30, conforme RF-007) e pelo <b>Histórico Recente</b> detalhando as sessões concluídas (<code>30 min</code> em <i>Engenharia de Software</i> e <code>15 min</code> em <i>Banco de Dados</i>).
    </p>

    <div class="fig-block">
        <img src="{b64_fig3}" alt="Figura 3. Módulos operacionais do StudyTrack">
        <div class="fig-caption">Figura 3. Módulos operacionais do StudyTrack: (a) Agenda de Tarefas e (b) Cronômetro e Sessões de Estudo</div>
    </div>

    <h3 class="sec-2">4.2. Limitações Técnicas e Operacionais</h3>
    <p class="first-p">
        A análise crítica do artefato desenvolvido permitiu identificar três limitações técnicas na arquitetura atual que orientam sua evolução:
    </p>
    <div class="num-list">
        <div class="num-item"><b>1. Mecanismo de Persistência do Cronômetro em Segundo Plano (<i>Background Tab Throttling</i>):</b> Na implementação atual do contexto global (<code>TimerContext</code>), o incremento e o decremento de segundos utilizam a função nativa <code>setInterval</code> executada na <i>thread</i> principal (<i>main thread</i>) do navegador. Conforme as políticas modernas de economia de recursos de navegadores baseados em Chromium, Gecko e WebKit, quando o usuário minimiza a janela ou alterna para outra aba por períodos prolongados, o navegador aplica restrição de frequência (<i>timer throttling</i>), reduzindo a cadência de disparos de <code>1000 ms</code> ou suspendendo temporariamente a aba em dispositivos móveis. Além disso, o fechamento acidental da aba interrompe o estado em memória. A mitigação definitiva dessa limitação requer a migração do contador para uma <i>thread</i> dedicada em segundo plano via <b>Web Workers API</b>, aliada à persistência do instante exato de início (<code>startTimestamp = Date.now()</code>) no <code>localStorage</code>, calculando o tempo decorrido por diferença matemática de <i>timestamps</i> independentemente de <i>throttling</i> visual.</div>
        <div class="num-item"><b>2. Ausência de Notificações <i>Web Push</i> Nativas:</b> Na versão atual, os alertas de revisões pendentes ocorrem de forma passiva na interface da aplicação (<i>in-app</i>) e a comunicação ativa por e-mail restringe-se ao envio de códigos de confirmação e recuperação de senha via SMTP. A plataforma ainda não dispõe de um <i>Service Worker</i> registrado com a <i>Web Push API</i> (chaves VAPID) para emitir notificações nativas no sistema operacional quando o navegador encontra-se fechado.</div>
        <div class="num-item"><b>3. Dependência de Conectividade Contínua:</b> Por operar como uma SPA conectada a uma API REST remota e banco em nuvem, o carregamento de tarefas e a gravação de sessões demandam conexão ativa à internet, não contando ainda com fila de sincronização <i>offline-first</i> via <i>IndexedDB</i>.</div>
    </div>

    <h2 class="sec-1">5. Conclusão e Trabalhos Futuros</h2>
    <p class="first-p">
        O desenvolvimento do <b>StudyTrack</b> cumpriu integralmente os objetivos estabelecidos no escopo do PDS, entregando uma solução web funcional e validada que alia engenharia de software moderna aos fundamentos cognitivos da retenção mnemônica. A integração entre planejamento de disciplinas e tarefas, cronometragem de sessões e automação algorítmica da repetição espaçada (D+1, D+7 e D+30) oferece aos estudantes universitários um instrumento objetivo contra a desorganização acadêmica.
    </p>
    <p class="body-p">
        Sob a ótica metodológica, a condução do projeto em ciclos iterativos combinada às baterias de auditoria cruzada por pares (<i>peer testing</i>) demonstrou alta eficácia prática na descoberta de casos de borda, permitindo elevar a robustez de segurança (anti-enumeração e <i>rate limiting</i>), a validação de limites de entrada e a estabilidade responsiva da interface até atingir 100% de aprovação na suíte de testes de homologação.
    </p>
    <p class="body-p">
        Para trabalhos futuros, propõem-se quatro evoluções diretas a partir das limitações mapeadas: (i) refatoração do motor do cronômetro utilizando <b>Web Workers</b> e sincronização baseada em <i>timestamps</i> persistidos em <code>localStorage</code> / <code>IndexedDB</code> para operação imune a minimizações de tela; (ii) implementação de <i>Progressive Web App</i> (PWA) com <i>Service Workers</i> e <i>Web Push Notifications</i> nativas para alertar revisões vencidas; (iii) integração via padrão LTI com ambientes virtuais de aprendizagem (Moodle e Google Classroom); e (iv) expansão dos mecanismos de gamificação com ofensivas semanais (<i>streaks</i>) e metas colaborativas.
    </p>

    <h3 class="sec-2">Declaração de Uso de Inteligência Artificial Generativa</h3>
    <p class="first-p">
        Em conformidade com as diretrizes institucionais e as boas práticas de transparência científica da Sociedade Brasileira de Computação [SBC 2024], os autores declaram que ferramentas de Inteligência Artificial Generativa foram utilizadas exclusivamente como instrumento de apoio técnico ao longo do projeto, abrangendo auxílio analítico na depuração sistemática de código, estruturação de scripts de testes automatizados e revisão ortográfica/gramatical. A concepção do sistema, as decisões de engenharia, a execução dos testes, a análise dos resultados e a redação final deste artigo são de autoria e inteira responsabilidade dos autores.
    </p>

    <h2 class="sec-1">Referências</h2>
    {refs_html}

</body>
</html>
"""

    weasyprint.HTML(string=html_str).write_pdf(pdf_path)
    reader = pypdf.PdfReader(pdf_path)
    print(f"PDF SAVED: {pdf_path} | Total Pages: {len(reader.pages)}")
    for idx, page in enumerate(reader.pages):
        print(f"  Page {idx+1}: {len(page.extract_text())} chars")


pdf_out = os.path.join(BASE_DIR, "Artigo_Cientifico_StudyTrack.pdf")
build_pdf(pdf_out)
