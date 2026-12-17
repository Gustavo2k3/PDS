import { useEffect, useState } from "react";
import { getDashboardStats, setGoal as apiSetGoal, getCached } from "../api/api";
import { useAuth } from "../context/AuthContext";
import { PieChart, Pie, Cell, Tooltip, ResponsiveContainer, Legend } from "recharts";
import { Clock, Target, AlertCircle, BookOpen, Edit2, Download } from "lucide-react";
import jsPDF from "jspdf";
import autoTable from "jspdf-autotable";

export default function Home() {
  const { user } = useAuth();
  const initialStats = getCached("dashboard");
  const [stats, setStats] = useState(initialStats);
  const [loading, setLoading] = useState(!initialStats);
  const [isGoalModalOpen, setIsGoalModalOpen] = useState(false);
  const [newGoalHours, setNewGoalHours] = useState("");
  const [goalError, setGoalError] = useState("");

  const loadData = async () => {
    try {
      const data = await getDashboardStats();
      setStats(data);
    } catch (error) {
      console.error("Erro ao carregar dashboard", error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadData();
  }, []);

  const handleUpdateGoal = async () => {
    setGoalError("");
    const hours = parseInt(newGoalHours);
    if (isNaN(hours) || hours < 1 || hours > 168) {
      setGoalError("O valor da meta semanal deve ser menor ou igual a 168 horas (entre 1 e 168 horas).");
      return;
    }

    try {
      await apiSetGoal({ weekly_target_minutes: hours * 60 });
      setIsGoalModalOpen(false);
      setNewGoalHours("");
      setGoalError("");
      loadData(); // Recarrega os dados
    } catch (e) {
      setGoalError(e.response?.data?.error || "Erro ao salvar meta.");
    }
  };

  const handleGeneratePDF = () => {
    if (!stats || !stats.by_subject) return alert("Não há dados suficientes para gerar o relatório.");

    const doc = new jsPDF();
    
    // Header
    doc.setFont("helvetica", "bold");
    doc.setFontSize(20);
    doc.text("Declaração de Horas Complementares", 105, 20, { align: "center" });

    doc.setFontSize(12);
    doc.setFont("helvetica", "normal");
    const today = new Date().toLocaleDateString("pt-BR");
    
    doc.text(`Certificamos que o(a) aluno(a) ${user?.name || 'Estudante'},`, 20, 40);
    doc.text(`realizou atividades extracurriculares de estudo ao longo do período, totalizando`, 20, 48);
    
    const totalH = Math.floor((stats?.total_minutes || 0) / 60);
    const totalM = (stats?.total_minutes || 0) % 60;
    doc.setFont("helvetica", "bold");
    doc.text(`${totalH} horas e ${totalM} minutos.`, 20, 56);
    doc.setFont("helvetica", "normal");

    doc.text("Abaixo segue o detalhamento das atividades curriculares e matérias:", 20, 70);

    // Table
    const tableColumn = ["Matéria / Disciplina", "Minutos Cursados", "Equivalente em Horas"];
    const tableRows = [];

    stats.by_subject.forEach(sub => {
      const hrs = Math.floor(sub.minutes / 60);
      const mins = sub.minutes % 60;
      const timeStr = `${hrs}h ${mins}min`;
      const displayName = sub.name.length > 45 ? `${sub.name.substring(0, 42)}...` : sub.name;
      tableRows.push([displayName, `${sub.minutes} min`, timeStr]);
    });

    autoTable(doc, {
      head: [tableColumn],
      body: tableRows,
      startY: 80,
      theme: 'grid',
      styles: {
        fontSize: 10,
        cellPadding: 4,
        overflow: 'linebreak'
      },
      headStyles: {
        fillColor: [79, 70, 229], // Cor indigo-600
        textColor: 255,
        fontStyle: 'bold',
        halign: 'center'
      },
      columnStyles: {
        0: { cellWidth: 'auto' },
        1: { cellWidth: 40, halign: 'center' },
        2: { cellWidth: 45, halign: 'center' }
      }
    });

    const finalY = doc.lastAutoTable?.finalY || doc.autoTable?.previous?.finalY || Math.max(80 + (tableRows.length * 10), 100);

    doc.text(`Documento gerado eletronicamente em: ${today}`, 20, finalY + 20);
    doc.text("Plataforma StudyTrack (Autenticação Verificada)", 20, finalY + 28);

    doc.save(`Comprovante_Horas_${user?.name?.split(' ')[0] || 'Estudante'}.pdf`);
  };

  if (loading) return <div className="text-center p-10 text-gray-500 dark:text-gray-400">Carregando seus dados...</div>;

  // Prepara dados para o gráfico (DF03 S4: trunca nomes longos de resíduos antigos para não quebrar a legenda)
  const chartData = stats?.by_subject?.map(s => ({
    name: s.name && s.name.length > 45 ? `${s.name.substring(0, 42)}...` : s.name,
    fullName: s.name,
    value: Number(s.minutes),
    color: s.color || '#4F46E5'
  })) || [];

  const goalMinutes = stats?.goal || 0;
  const weeklyMinutes = stats?.weekly_minutes || 0;
  const goalProgress = goalMinutes > 0 ? Math.round((weeklyMinutes / goalMinutes) * 100) : 0;

  return (
    <div className="space-y-8">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h1 className="text-3xl font-bold text-gray-900 dark:text-white">Olá, {user?.name?.split(' ')[0]}!</h1>
          <p className="text-gray-500 dark:text-gray-400 mt-1">Aqui está o resumo do seu progresso hoje.</p>
        </div>
        <button
          onClick={handleGeneratePDF}
          className="bg-indigo-600 hover:bg-indigo-700 text-white px-5 py-2.5 rounded-xl flex items-center gap-2 font-medium transition-colors shadow-lg shadow-indigo-500/20"
          title="Exportar todas as suas horas em PDF para entregar na faculdade"
        >
          <Download className="w-5 h-5" /> Gerar Comprovante (PDF)
        </button>
      </div>

      {/* Cards de Resumo */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <StatsCard
          icon={Clock}
          title="Tempo Total"
          value={`${Math.floor((stats?.total_minutes || 0) / 60)}h ${(stats?.total_minutes || 0) % 60}min`}
          color="bg-blue-500"
        />

        {/* Card de Meta Semanal com Barra de Progresso e Ação Clara */}
        <div className="bg-white dark:bg-gray-800 p-6 rounded-2xl shadow-sm border border-gray-100 dark:border-gray-700 flex flex-col justify-between">
          <div className="flex items-center justify-between mb-2">
            <div className="flex items-center gap-2">
              <div className="p-2 rounded-xl bg-green-500 bg-opacity-10 dark:bg-opacity-20 text-green-600 dark:text-green-400">
                <Target className="w-5 h-5 text-green-500" />
              </div>
              <span className="text-sm font-medium text-gray-500 dark:text-gray-400">Meta Semanal</span>
            </div>
            <button
              onClick={() => {
                setNewGoalHours(stats?.goal ? Math.round(stats.goal / 60).toString() : "");
                setGoalError("");
                setIsGoalModalOpen(true);
              }}
              className="px-2.5 py-1 text-xs font-semibold text-indigo-600 dark:text-indigo-400 bg-indigo-50 dark:bg-indigo-900/30 hover:bg-indigo-100 dark:hover:bg-indigo-900/50 rounded-lg transition-colors flex items-center gap-1"
              title="Ajustar meta de horas semanais"
            >
              <Edit2 className="w-3.5 h-3.5" /> Ajustar
            </button>
          </div>

          <div>
            <div className="flex items-baseline justify-between mt-1">
              <h3 className="text-2xl font-bold text-gray-900 dark:text-white">
                {Math.floor(weeklyMinutes / 60)}h {weeklyMinutes % 60}min
                <span className="text-xs font-normal text-gray-400 dark:text-gray-500 ml-1.5">
                  / {Math.floor(goalMinutes / 60)}h
                </span>
              </h3>
              {goalProgress >= 100 ? (
                <span className="text-xs font-bold text-emerald-600 dark:text-emerald-400 flex items-center gap-1">
                  <CheckCircle className="w-3.5 h-3.5 text-emerald-500" /> Batida! ({goalProgress}%)
                </span>
              ) : (
                <span className="text-xs font-medium text-gray-500 dark:text-gray-400">
                  {goalProgress}%
                </span>
              )}
            </div>

            {/* Barra de Progresso */}
            <div className="w-full bg-gray-100 dark:bg-gray-700 h-2 rounded-full mt-3 overflow-hidden">
              <div
                className={`h-full rounded-full transition-all duration-500 ${
                  goalProgress >= 100 ? "bg-emerald-500" : "bg-green-500"
                }`}
                style={{ width: `${Math.min(100, goalProgress)}%` }}
              />
            </div>
          </div>
        </div>
        <StatsCard
          icon={AlertCircle}
          title="Revisões Pendentes"
          value={stats?.pending_revisions || 0}
          color="bg-amber-500"
        />
        <StatsCard
          icon={BookOpen}
          title="Matérias Ativas"
          value={stats?.active_subjects !== undefined ? stats.active_subjects : (stats?.by_subject?.length || 0)}
          color="bg-indigo-500"
        />
      </div>

      {/* Gráficos e Detalhes */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">

        {/* Gráfico de Distribuição */}
        <div className="bg-white dark:bg-gray-800 p-6 rounded-2xl shadow-sm border border-gray-100 dark:border-gray-700">
          <h2 className="text-lg font-bold text-gray-900 dark:text-white mb-6">Distribuição de Estudos</h2>
          <div className="h-64">
            {chartData.length > 0 ? (
              <ResponsiveContainer width="100%" height="100%">
                <PieChart>
                  <Pie
                    data={chartData}
                    cx="50%"
                    cy="50%"
                    innerRadius={60}
                    outerRadius={80}
                    paddingAngle={5}
                    dataKey="value"
                  >
                    {chartData.map((entry, index) => (
                      <Cell key={`cell-${index}`} fill={entry.color} />
                    ))}
                  </Pie>
                  <Tooltip contentStyle={{ backgroundColor: "#1f2937", borderColor: "#374151", color: "#f3f4f6" }} itemStyle={{ color: "#f3f4f6" }} />
                  <Legend />
                </PieChart>
              </ResponsiveContainer>
            ) : (
              <div className="h-full flex flex-col items-center justify-center text-gray-400 dark:text-gray-500">
                <p>Ainda não há dados de estudo.</p>
                <p className="text-sm">Registre uma sessão para ver o gráfico.</p>
              </div>
            )}
          </div>
        </div>

        {/* Revisões Rápidas */}
        <div className="bg-white dark:bg-gray-800 p-6 rounded-2xl shadow-sm border border-gray-100 dark:border-gray-700">
          <h2 className="text-lg font-bold text-gray-900 dark:text-white mb-4">Próximas Revisões</h2>
          {stats?.pending_revisions > 0 ? (
            <div className="space-y-4">
              <p className="text-gray-600 dark:text-gray-300">Você tem {stats.pending_revisions} revisões pendentes. Vá para a aba Sessões/Revisões para completá-las.</p>
            </div>
          ) : (
            <p className="text-gray-500 dark:text-gray-400 flex items-center gap-2">
              <CheckCircle className="w-5 h-5 text-green-500" /> Tudo em dia! Nenhuma revisão pendente.
            </p>
          )}
        </div>

      </div>

      {/* Modal de Meta */}
      {isGoalModalOpen && (
        <div className="fixed inset-0 bg-black/50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
          <div className="bg-white dark:bg-gray-800 p-6 rounded-2xl shadow-xl w-full max-w-sm border border-gray-100 dark:border-gray-700 animate-fadeIn">
            <h3 className="text-xl font-bold text-gray-900 dark:text-white mb-2">Definir Meta Semanal</h3>
            <p className="text-xs text-gray-500 dark:text-gray-400 mb-4">
              A meta é contabilizada de segunda a domingo para a semana corrente (1 a 168 horas).
            </p>
            <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              Quantas horas por semana você quer estudar?
            </label>
            <input
              type="number"
              min="1"
              max="168"
              className="w-full p-2 border border-gray-300 dark:border-gray-600 rounded-lg mb-2 bg-white dark:bg-gray-700 dark:text-white outline-none focus:ring-2 focus:ring-green-500"
              placeholder="Ex: 10 (máx 168h)"
              value={newGoalHours}
              onChange={e => {
                setNewGoalHours(e.target.value);
                setGoalError("");
                e.target.setCustomValidity("");
              }}
              onInvalid={e => e.target.setCustomValidity("O valor deve estar entre 1 e 168 horas.")}
            />
            {goalError && (
              <p className="text-xs text-red-600 dark:text-red-400 font-medium mb-3">
                {goalError}
              </p>
            )}
            <div className="flex gap-3 justify-end mt-2">
              <button
                onClick={() => { setIsGoalModalOpen(false); setGoalError(""); }}
                className="px-4 py-2 text-gray-500 dark:text-gray-400 hover:text-gray-700 dark:hover:text-gray-200"
              >
                Cancelar
              </button>
              <button
                onClick={handleUpdateGoal}
                className="px-4 py-2 bg-green-600 hover:bg-green-700 text-white rounded-lg font-semibold"
              >
                Salvar Meta
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

function StatsCard({ icon: Icon, title, value, subText, color, onClick, actionIcon: ActionIcon }) {
  return (
    <div
      onClick={onClick}
      className={`bg-white dark:bg-gray-800 p-6 rounded-2xl shadow-sm border border-gray-100 dark:border-gray-700 flex items-start justify-between card-hover relative group ${onClick ? 'cursor-pointer hover:border-green-300 dark:hover:border-green-700 transition-colors' : ''}`}
    >
      <div>
        <p className="text-sm font-medium text-gray-500 dark:text-gray-400 mb-1">{title}</p>
        <h3 className="text-2xl font-bold text-gray-900 dark:text-white">{value}</h3>
        {subText && <p className="text-xs text-gray-400 dark:text-gray-500 mt-1">{subText}</p>}
      </div>
      <div className={`p-3 rounded-xl ${color} bg-opacity-10 dark:bg-opacity-20`}>
        <Icon className={`w-6 h-6 text-${color.split('-')[1]}-600 dark:text-${color.split('-')[1]}-400`} style={{ color: color.replace('bg-', '').replace('-500', '') }} />
      </div>

      {/* Ícone de Ação (Editar) aparece no hover se houver um onClick */}
      {onClick && ActionIcon && (
        <div className="absolute top-2 right-2 opacity-0 group-hover:opacity-100 transition-opacity bg-gray-100 dark:bg-gray-700 p-1.5 rounded-full text-gray-500 dark:text-gray-400">
          <ActionIcon className="w-4 h-4" />
        </div>
      )}
    </div>
  )
}

function CheckCircle({ className }) { // Fallback icon
  return <svg className={className} fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" /></svg>
}
