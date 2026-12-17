import { useEffect, useState } from "react";
import { getTasks, createTask, deleteTask, toggleTaskStatus, getSubjects, getCached } from "../api/api";
import { Plus, Trash, CheckCircle, Circle, Calendar, X, Clock, AlertCircle, Play } from "lucide-react";
import { format } from "date-fns";
import { ptBR } from "date-fns/locale";
import { useTimer } from "../context/TimerContext";
import { useNavigate } from "react-router-dom";
import ConfirmModal from "../components/ConfirmModal";

export default function Tasks() {
  const cachedTasks = getCached("tasks");
  const cachedSubjects = getCached("subjects");
  const [tasks, setTasks] = useState(() => (Array.isArray(cachedTasks) ? cachedTasks : []));
  const [subjects, setSubjects] = useState(() => (Array.isArray(cachedSubjects) ? cachedSubjects.filter(s => !s.is_archived) : []));
  const [loading, setLoading] = useState(!cachedTasks);
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [filter, setFilter] = useState("all"); // all, pending, completed
  const [taskToDelete, setTaskToDelete] = useState(null);
  const [isDeleting, setIsDeleting] = useState(false);
  const { startTimerForTask } = useTimer();
  const navigate = useNavigate();

  // Form
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [dueDate, setDueDate] = useState("");
  const [subjectId, setSubjectId] = useState("");
  const [estimatedHours, setEstimatedHours] = useState("");
  const [priority, setPriority] = useState("Medium");
  const [isSubmitting, setIsSubmitting] = useState(false);

  async function loadData() {
    try {
      const [tData, sData] = await Promise.all([getTasks(), getSubjects()]);
      setTasks(Array.isArray(tData) ? tData : []);
      const activeSubs = (Array.isArray(sData) ? sData : []).filter(s => !s.is_archived);
      setSubjects(activeSubs);
      if (activeSubs.length > 0 && !subjectId) setSubjectId(activeSubs[0].id);
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadData();
  }, []);

  async function handleSubmit(e) {
    e.preventDefault();
    if (isSubmitting) return;

    if (!title.trim()) {
      return alert("O título da tarefa é obrigatório.");
    }
    if (title.trim().length > 100) {
      return alert("O título da tarefa não pode exceder 100 caracteres.");
    }
    if (description && description.length > 500) {
      return alert("A descrição da tarefa não pode exceder 500 caracteres.");
    }
    if (!subjectId) {
      return alert("Selecione uma matéria para vincular à tarefa.");
    }

    setIsSubmitting(true);
    try {
      await createTask({ title: title.trim(), description, due_date: dueDate, subject_id: subjectId, estimated_hours: estimatedHours, priority });
      setIsModalOpen(false);
      setTitle("");
      setDescription("");
      setDueDate("");
      setEstimatedHours("");
      setPriority("Medium");
      loadData();
    } catch (err) {
      alert(err.response?.data?.error || "Erro ao criar tarefa");
    } finally {
      setIsSubmitting(false);
    }
  }

  async function handleToggle(id) {
    await toggleTaskStatus(id);
    loadData();
  }

  async function confirmDeleteTask() {
    if (!taskToDelete) return;
    setIsDeleting(true);
    try {
      await deleteTask(taskToDelete.id);
      setTaskToDelete(null);
      loadData();
    } catch (err) {
      console.error(err);
      setTaskToDelete(null);
    } finally {
      setIsDeleting(false);
    }
  }

  const filteredTasks = tasks.filter(t => {
    if (filter === 'all') return true;
    return t.status === filter;
  });

  const totalPendingHours = tasks
    .filter(t => t.status !== 'completed' && t.estimated_hours && !isNaN(parseFloat(t.estimated_hours)))
    .reduce((acc, curr) => acc + parseFloat(curr.estimated_hours), 0);

  const renderDueDateBadge = (task) => {
    if (!task.due_date) return null;
    const rawDate = String(task.due_date).split('T')[0];
    const parsedNoon = new Date(rawDate + 'T12:00:00');
    const parsedMidnight = new Date(rawDate + 'T00:00:00');
    if (isNaN(parsedNoon.getTime())) return null;

    const todayMidnight = new Date(new Date().setHours(0, 0, 0, 0));
    const isOverdue = task.status !== 'completed' && parsedMidnight < todayMidnight;

    return (
      <span className={`flex items-center gap-1 ${isOverdue ? 'text-red-500 font-bold bg-red-50 dark:bg-red-900/20 px-2 rounded-md' : ''}`}>
        <Calendar className="w-3 h-3 shrink-0" />
        {isOverdue ? 'Atrasada' : format(parsedNoon, "dd 'de' MMMM", { locale: ptBR })}
      </span>
    );
  };

  return (
    <div className="space-y-6">
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-gray-900 dark:text-white">Agenda de Tarefas</h1>
          <p className="text-gray-500 dark:text-gray-400">Mantenha o controle de prazos e deveres.</p>
        </div>
        <div className="flex items-center gap-3">
          <select
            value={filter}
            onChange={e => setFilter(e.target.value)}
            className="bg-white dark:bg-gray-800 border border-gray-200 dark:border-gray-700 text-gray-700 dark:text-gray-200 py-2 px-4 rounded-xl outline-none focus:ring-2 focus:ring-indigo-500"
          >
            <option value="all">Todas</option>
            <option value="pending">Pendentes</option>
            <option value="completed">Concluídas</option>
          </select>
          <button
            onClick={() => setIsModalOpen(true)}
            className="bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2 rounded-xl flex items-center gap-2 font-medium transition-colors shadow-lg shadow-indigo-500/20"
          >
            <Plus className="w-5 h-5" /> Nova Tarefa
          </button>
        </div>
      </div>

      {totalPendingHours > 0 && filter !== 'completed' && (
        <div className="bg-indigo-50 dark:bg-indigo-900/20 border border-indigo-100 dark:border-indigo-800 rounded-xl p-4 flex items-center gap-3">
          <div className="bg-indigo-100 dark:bg-indigo-800 p-2 rounded-lg">
            <Clock className="w-6 h-6 text-indigo-600 dark:text-indigo-400" />
          </div>
          <div>
            <h3 className="text-indigo-900 dark:text-indigo-200 font-semibold text-sm">Esforço Total Pendente</h3>
            <p className="text-indigo-700 dark:text-indigo-300 text-xs">Você precisa de aproximadamente <strong>{totalPendingHours.toFixed(1)} horas</strong> para limpar sua agenda atual de tarefas pendentes.</p>
          </div>
        </div>
      )}

      <div className="space-y-3">
        {loading ? (
          <p className="text-center text-gray-500 dark:text-gray-400 py-10">Carregando tarefas...</p>
        ) : filteredTasks.length === 0 ? (
          <p className="text-center text-gray-500 dark:text-gray-400 py-10">Nenhuma tarefa encontrada.</p>
        ) : (
          filteredTasks.map(task => (
            <div key={task.id} className={`bg-white dark:bg-gray-800 p-4 rounded-2xl shadow-sm border border-gray-100 dark:border-gray-700 flex items-center justify-between gap-4 group transition-all overflow-hidden ${task.status === 'completed' ? 'opacity-75 bg-gray-50 dark:bg-gray-800/50' : ''}`}>
              <div className="flex items-center gap-4 min-w-0 flex-1">
                <button onClick={() => handleToggle(task.id)} className="text-gray-400 dark:text-gray-500 hover:text-indigo-600 dark:hover:text-indigo-400 transition-colors shrink-0">
                  {task.status === 'completed' ? <CheckCircle className="w-6 h-6 text-green-500" /> : <Circle className="w-6 h-6" />}
                </button>

                <div className="min-w-0 flex-1">
                  <h3 className={`font-semibold text-lg break-words line-clamp-2 ${task.status === 'completed' ? 'line-through text-gray-500 dark:text-gray-500' : 'text-gray-900 dark:text-white'}`} title={task.title}>{task.title}</h3>
                  <div className="flex flex-wrap items-center gap-3 text-sm text-gray-500 dark:text-gray-400 mt-1">
                    <span className="px-2 py-0.5 bg-indigo-50 dark:bg-indigo-900/30 text-indigo-700 dark:text-indigo-300 rounded-md font-medium text-xs max-w-[200px] truncate" title={task.subject_name || "Geral"}>
                      {task.subject_name || "Geral"}
                    </span>
                    {renderDueDateBadge(task)}
                    {task.estimated_hours && (
                      <span className="flex items-center gap-1 text-blue-600 dark:text-blue-400">
                        <Clock className="w-3 h-3" />
                        {task.estimated_hours}h
                      </span>
                    )}
                    {task.priority && (
                       <span className={`flex items-center gap-1 font-semibold text-xs ${task.priority === 'High' ? 'text-red-500' : task.priority === 'Medium' ? 'text-orange-500' : 'text-green-500'}`}>
                         <AlertCircle className="w-3 h-3" />
                         {task.priority === 'High' ? 'Alta' : task.priority === 'Medium' ? 'Média' : 'Baixa'}
                       </span>
                    )}
                  </div>
                  {task.description && <p className="text-sm text-gray-500 dark:text-gray-400 mt-1 break-words line-clamp-2">{task.description}</p>}
                </div>
              </div>

              <div className="flex items-center gap-2 shrink-0 opacity-100 md:opacity-0 md:group-hover:opacity-100 transition-opacity">
                {task.status !== 'completed' && (
                   <button 
                     onClick={() => { startTimerForTask(task); navigate('/sessions'); }} 
                     className="bg-indigo-100 dark:bg-indigo-900/30 text-indigo-600 dark:text-indigo-400 p-2 rounded-lg hover:bg-indigo-200 dark:hover:bg-indigo-900/50 transition-colors"
                     title="Começar a Estudar (Cronômetro)"
                   >
                     <Play className="w-5 h-5 fill-current" />
                   </button>
                )}
                <button onClick={() => setTaskToDelete(task)} className="text-gray-300 dark:text-gray-600 hover:text-red-500 p-2 rounded-lg transition-colors" title="Excluir tarefa">
                  <Trash className="w-5 h-5" />
                </button>
              </div>
            </div>
          ))
        )}
      </div>

      {/* Modal Nova Tarefa */}
      {isModalOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/50 backdrop-blur-sm p-4 animate-fadeIn">
          <div className="bg-white dark:bg-gray-800 rounded-2xl shadow-2xl w-full max-w-md p-6 border border-gray-100 dark:border-gray-700">
            <div className="flex justify-between items-center mb-6">
              <h2 className="text-xl font-bold text-gray-900 dark:text-white">Nova Tarefa</h2>
              <button onClick={() => setIsModalOpen(false)} className="text-gray-400 hover:text-gray-600 dark:hover:text-gray-200">
                <X className="w-6 h-6" />
              </button>
            </div>

            <form onSubmit={handleSubmit} className="space-y-4">
              <div>
                <div className="flex justify-between items-center mb-1">
                  <label className="block text-sm font-medium text-gray-700 dark:text-gray-300">Título <span className="text-red-500">*</span></label>
                  <span className={`text-xs font-mono ${title.length >= 100 ? 'text-red-500 font-bold' : title.length > 80 ? 'text-amber-500 font-medium' : 'text-gray-400'}`}>
                    {title.length}/100
                  </span>
                </div>
                <input
                  type="text"
                  required
                  maxLength={100}
                  value={title}
                  onChange={e => setTitle(e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-xl focus:ring-2 focus:ring-indigo-500 outline-none bg-white dark:bg-gray-700 dark:text-white"
                  placeholder="Ex: Ler Capítulo 3 (máx. 100 caracteres)"
                />
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">Matéria</label>
                  <select
                    value={subjectId}
                    onChange={e => setSubjectId(e.target.value)}
                    className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-xl focus:ring-2 focus:ring-indigo-500 outline-none bg-white dark:bg-gray-700 dark:text-white"
                  >
                    <option value="">Selecione...</option>
                    {subjects.map(s => <option key={s.id} value={s.id}>{s.name}</option>)}
                  </select>
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">Prazo</label>
                  <input
                    type="date"
                    value={dueDate}
                    onChange={e => setDueDate(e.target.value)}
                    className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-xl focus:ring-2 focus:ring-indigo-500 outline-none bg-white dark:bg-gray-700 dark:text-white"
                  />
                </div>
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">Prioridade</label>
                  <select
                    value={priority}
                    onChange={e => setPriority(e.target.value)}
                    className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-xl focus:ring-2 focus:ring-indigo-500 outline-none bg-white dark:bg-gray-700 dark:text-white"
                  >
                    <option value="Low">Baixa</option>
                    <option value="Medium">Média</option>
                    <option value="High">Alta</option>
                  </select>
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">Horas Estimadas</label>
                  <input
                    type="number"
                    step="0.5"
                    min="0"
                    max="168"
                    placeholder="Ex: 2.5 (máx 168h)"
                    value={estimatedHours}
                    onChange={e => setEstimatedHours(e.target.value)}
                    className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-xl focus:ring-2 focus:ring-indigo-500 outline-none bg-white dark:bg-gray-700 dark:text-white"
                  />
                </div>
              </div>

              <div>
                <div className="flex justify-between items-center mb-1">
                  <label className="block text-sm font-medium text-gray-700 dark:text-gray-300">Descrição</label>
                  <span className={`text-xs font-mono ${description.length >= 500 ? 'text-red-500 font-bold' : description.length > 400 ? 'text-amber-500 font-medium' : 'text-gray-400'}`}>
                    {description.length}/500
                  </span>
                </div>
                <textarea
                  maxLength={500}
                  value={description}
                  onChange={e => setDescription(e.target.value)}
                  placeholder="Opcional (máx. 500 caracteres)..."
                  className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-xl focus:ring-2 focus:ring-indigo-500 outline-none bg-white dark:bg-gray-700 dark:text-white"
                  rows="2"
                />
              </div>

              <button
                type="submit"
                disabled={isSubmitting}
                className="w-full bg-indigo-600 hover:bg-indigo-700 disabled:opacity-50 text-white font-bold py-3 rounded-xl transition-colors cursor-pointer disabled:cursor-not-allowed"
              >
                {isSubmitting ? "Adicionando Tarefa..." : "Adicionar Tarefa"}
              </button>
            </form>
          </div>
        </div>
      )}

      <ConfirmModal
        isOpen={Boolean(taskToDelete)}
        title="Excluir Tarefa"
        message={`Tem certeza que deseja excluir a tarefa "${taskToDelete?.title || ""}"? Esta ação não poderá ser desfeita.`}
        confirmLabel="Excluir"
        cancelLabel="Cancelar"
        loading={isDeleting}
        onConfirm={confirmDeleteTask}
        onCancel={() => setTaskToDelete(null)}
      />
    </div>
  );
}
