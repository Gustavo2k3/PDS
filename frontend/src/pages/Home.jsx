import { useEffect, useState } from "react";
import { getDashboardStats } from "../api/api";
import { useAuth } from "../context/AuthContext";
import { PieChart, Pie, Cell, Tooltip, ResponsiveContainer, Legend } from "recharts";
import { Clock, Target, AlertCircle, BookOpen } from "lucide-react";

export default function Home() {
  const { user } = useAuth();
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadData() {
      try {
        const data = await getDashboardStats();
        setStats(data);
      } catch (error) {
        console.error("Erro ao carregar dashboard", error);
      } finally {
        setLoading(false);
      }
    }
    loadData();
  }, []);

  if (loading) return <div className="text-center p-10 text-gray-500">Carregando seus dados...</div>;

  // Prepara dados para o gráfico
  const chartData = stats?.by_subject?.map(s => ({
    name: s.name,
    value: s.minutes,
    color: s.color || '#4F46E5'
  })) || [];

  const goalProgress = stats?.total_minutes && stats?.goal ? Math.round((stats.total_minutes / stats.goal) * 100) : 0;

  return (
    <div className="space-y-8">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-gray-900">Olá, {user?.name?.split(' ')[0]}! 👋</h1>
        <p className="text-gray-500 mt-1">Aqui está o resumo do seu progresso hoje.</p>
      </div>

      {/* Cards de Resumo */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <StatsCard
          icon={Clock}
          title="Tempo Total"
          value={`${Math.floor((stats?.total_minutes || 0) / 60)}h ${(stats?.total_minutes || 0) % 60}min`}
          color="bg-blue-500"
        />
        <StatsCard
          icon={Target}
          title="Progresso Semanal"
          value={`${goalProgress}%`}
          subText={`Meta: ${Math.floor((stats?.goal || 0) / 60)}h`}
          color="bg-green-500"
        />
        <StatsCard
          icon={AlertCircle}
          title="Revisões Pendentes"
          value={stats?.pending_revisions || 0}
          color="bg-amber-500"
        />
        <StatsCard
          icon={BookOpen}
          title="Matérias Ativas"
          value={stats?.by_subject?.length || 0}
          color="bg-indigo-500"
        />
      </div>

      {/* Gráficos e Detalhes */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">

        {/* Gráfico de Distribuição */}
        <div className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100">
          <h2 className="text-lg font-bold text-gray-900 mb-6">Distribuição de Estudos</h2>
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
                  <Tooltip />
                  <Legend />
                </PieChart>
              </ResponsiveContainer>
            ) : (
              <div className="h-full flex flex-col items-center justify-center text-gray-400">
                <p>Ainda não há dados de estudo.</p>
                <p className="text-sm">Registre uma sessão para ver o gráfico.</p>
              </div>
            )}
          </div>
        </div>

        {/* Revisões Rápidas (Placeholder ou lista real) */}
        <div className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100">
          <h2 className="text-lg font-bold text-gray-900 mb-4">Próximas Revisões</h2>
          {stats?.pending_revisions > 0 ? (
            <div className="space-y-4">
              <p className="text-gray-600">Você tem {stats.pending_revisions} revisões pendentes. Vá para a aba Sessões/Revisões para completá-las.</p>
              {/* Poderia listar aqui, mas vamos simplificar */}
            </div>
          ) : (
            <p className="text-gray-500 flex items-center gap-2">
              <CheckCircle className="w-5 h-5 text-green-500" /> Tudo em dia! Nenhuma revisão pendente.
            </p>
          )}
        </div>

      </div>
    </div>
  );
}

function StatsCard({ icon: Icon, title, value, subText, color }) {
  return (
    <div className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100 flex items-start justify-between card-hover">
      <div>
        <p className="text-sm font-medium text-gray-500 mb-1">{title}</p>
        <h3 className="text-2xl font-bold text-gray-900">{value}</h3>
        {subText && <p className="text-xs text-gray-400 mt-1">{subText}</p>}
      </div>
      <div className={`p-3 rounded-xl ${color} bg-opacity-10`}>
        <Icon className={`w-6 h-6 text-${color.split('-')[1]}-600`} style={{ color: color.replace('bg-', '').replace('-500', '') }} /> {/* Hack rápido de cor, idealmente usar classes maps */}
      </div>
    </div>
  )
}

function CheckCircle({ className }) { // Fallback icon
  return <svg className={className} fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" /></svg>
}
