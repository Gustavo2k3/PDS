import { useEffect, useState, useRef } from "react";
import { getSessions, logSession, getSubjects, getRevisions, completeRevision } from "../api/api";
import { Play, Pause, Square, Save, RotateCw, Check, Clock } from "lucide-react";
import { format } from "date-fns";
import { ptBR } from "date-fns/locale";

export default function Sessions() {
    const [sessions, setSessions] = useState([]);
    const [revisions, setRevisions] = useState([]);
    const [subjects, setSubjects] = useState([]);

    // Timer State
    const [isTimerRunning, setIsTimerRunning] = useState(false);
    const [seconds, setSeconds] = useState(0);
    const timerRef = useRef(null);

    // Form State
    const [selectedSubject, setSelectedSubject] = useState("");
    const [manualDuration, setManualDuration] = useState("");
    const [notes, setNotes] = useState("");

    async function loadData() {
        const [sessData, subData, revData] = await Promise.all([getSessions(), getSubjects(), getRevisions()]);
        setSessions(sessData);
        setSubjects(subData);
        setRevisions(revData);
        if (subData.length > 0 && !selectedSubject) setSelectedSubject(subData[0].id);
    }

    useEffect(() => {
        loadData();
        return () => clearInterval(timerRef.current);
    }, []);

    // Timer Logic
    const toggleTimer = () => {
        if (isTimerRunning) {
            clearInterval(timerRef.current);
            setIsTimerRunning(false);
        } else {
            setIsTimerRunning(true);
            timerRef.current = setInterval(() => {
                setSeconds(s => s + 1);
            }, 1000);
        }
    }

    const stopAndSave = () => {
        clearInterval(timerRef.current);
        setIsTimerRunning(false);
        const minutes = Math.ceil(seconds / 60);
        setManualDuration(minutes);
        // Opens save dialog context (already visible below)
    }

    const handleSaveSession = async () => {
        const duration = parseInt(manualDuration);
        if (!duration || !selectedSubject) return alert("Preencha matéria e duração.");

        try {
            await logSession({ subject_id: selectedSubject, duration_minutes: duration, notes });
            setSeconds(0);
            setManualDuration("");
            setNotes("");
            loadData();
            alert("Sessão salva e revisões agendadas!");
        } catch (e) {
            alert("Erro ao salvar");
        }
    }

    const handleCompleteRevision = async (id) => {
        await completeRevision(id);
        loadData();
    }

    // Format Timer
    const formatTime = (totalSeconds) => {
        const h = Math.floor(totalSeconds / 3600);
        const m = Math.floor((totalSeconds % 3600) / 60);
        const s = totalSeconds % 60;
        return `${h.toString().padStart(2, '0')}:${m.toString().padStart(2, '0')}:${s.toString().padStart(2, '0')}`;
    }

    return (
        <div className="space-y-8">
            {/* Topo: Timer e Registro */}
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
                {/* Timer Card */}
                <div className="lg:col-span-2 bg-gradient-to-br from-indigo-600 to-purple-700 rounded-3xl p-8 text-white shadow-xl flex flex-col items-center justify-center relative overflow-hidden">
                    <div className="absolute top-0 right-0 p-4 opacity-20">
                        <Clock size={120} />
                    </div>

                    <h2 className="text-2xl font-medium mb-6 opacity-90">Cronômetro de Estudo</h2>
                    <div className="text-7xl font-mono font-bold tracking-wider mb-8 tabular-nums">
                        {formatTime(seconds)}
                    </div>

                    <div className="flex gap-4">
                        <button
                            onClick={toggleTimer}
                            className={`w-16 h-16 rounded-full flex items-center justify-center transition-all ${isTimerRunning ? 'bg-amber-400 hover:bg-amber-300 text-amber-900' : 'bg-green-400 hover:bg-green-300 text-green-900'}`}
                        >
                            {isTimerRunning ? <Pause size={32} fill="currentColor" /> : <Play size={32} fill="currentColor" className="ml-1" />}
                        </button>
                        {seconds > 0 && (
                            <button
                                onClick={stopAndSave}
                                className="w-16 h-16 rounded-full bg-red-400 hover:bg-red-300 text-red-900 flex items-center justify-center transition-all"
                            >
                                <Square size={28} fill="currentColor" />
                            </button>
                        )}
                    </div>
                </div>

                {/* Form Manual */}
                <div className="bg-white dark:bg-gray-800 p-6 rounded-3xl shadow-sm border border-gray-100 dark:border-gray-700 flex flex-col justify-center">
                    <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">Registrar Sessão</h3>
                    <div className="space-y-4">
                        <div>
                            <label className="text-sm text-gray-500 dark:text-gray-400 block mb-1">Matéria</label>
                            <select
                                value={selectedSubject}
                                onChange={e => setSelectedSubject(e.target.value)}
                                className="w-full p-2 border border-gray-200 dark:border-gray-600 rounded-lg outline-none focus:border-indigo-500 bg-white dark:bg-gray-700 dark:text-white"
                            >
                                <option value="">Selecione...</option>
                                {subjects.map(s => <option key={s.id} value={s.id}>{s.name}</option>)}
                            </select>
                        </div>
                        <div>
                            <label className="text-sm text-gray-500 dark:text-gray-400 block mb-1">Duração (minutos)</label>
                            <input
                                type="number"
                                value={manualDuration}
                                onChange={e => setManualDuration(e.target.value)}
                                className="w-full p-2 border border-gray-200 dark:border-gray-600 rounded-lg outline-none focus:border-indigo-500 bg-white dark:bg-gray-700 dark:text-white"
                                placeholder="Ex: 60"
                            />
                        </div>
                        <div>
                            <label className="text-sm text-gray-500 dark:text-gray-400 block mb-1">Notas</label>
                            <textarea
                                value={notes}
                                onChange={e => setNotes(e.target.value)}
                                className="w-full p-2 border border-gray-200 dark:border-gray-600 rounded-lg outline-none focus:border-indigo-500 bg-white dark:bg-gray-700 dark:text-white"
                                rows="2"
                                placeholder="O que você estudou?"
                            />
                        </div>
                        <button
                            onClick={handleSaveSession}
                            className="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-bold py-3 rounded-xl flex items-center justify-center gap-2"
                        >
                            <Save size={20} /> Salvar Sessão
                        </button>
                    </div>
                </div>
            </div>

            {/* Revisões e Histórico */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
                {/* Revisões */}
                <div className="bg-white dark:bg-gray-800 p-6 rounded-2xl shadow-sm border border-gray-100 dark:border-gray-700">
                    <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4 flex items-center gap-2">
                        <RotateCw className="text-indigo-500" /> Revisões Pendentes
                    </h3>
                    <div className="space-y-3">
                        {revisions.length === 0 ? (
                            <p className="text-gray-400 text-center py-4">Nenhuma revisão pendente.</p>
                        ) : (
                            revisions.map(rev => (
                                <div key={rev.id} className="flex justify-between items-center p-3 bg-indigo-50 dark:bg-indigo-900/20 rounded-xl border border-indigo-100 dark:border-indigo-800">
                                    <div>
                                        <span className="text-xs font-bold text-indigo-600 dark:text-indigo-400 uppercase tracking-wide">{rev.subject_name}</span>
                                        <p className="text-sm font-medium text-gray-900 dark:text-white">{rev.topic}</p>
                                        <p className="text-xs text-gray-500 dark:text-gray-400">Agendado: {format(new Date(rev.scheduled_date), "dd/MM")}</p>
                                    </div>
                                    <button
                                        onClick={() => handleCompleteRevision(rev.id)}
                                        className="p-2 bg-white dark:bg-gray-700 text-green-500 rounded-full hover:bg-green-50 dark:hover:bg-green-900/30 shadow-sm border border-green-100 dark:border-green-800 transition-colors"
                                        title="Concluir Revisão"
                                    >
                                        <Check size={18} />
                                    </button>
                                </div>
                            ))
                        )}
                    </div>
                </div>

                {/* Histórico Recente */}
                <div className="bg-white dark:bg-gray-800 p-6 rounded-2xl shadow-sm border border-gray-100 dark:border-gray-700">
                    <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">Histórico Recente</h3>
                    <div className="space-y-3">
                        {sessions.length === 0 ? (
                            <p className="text-gray-400 text-center py-4">Nenhuma sessão registrada.</p>
                        ) : (
                            sessions.slice(0, 5).map(sess => (
                                <div key={sess.id} className="flex items-center gap-4 p-3 hover:bg-gray-50 dark:hover:bg-gray-700/50 rounded-xl transition-colors">
                                    <div className="w-10 h-10 rounded-full flex items-center justify-center text-white" style={{ backgroundColor: sess.subject_color || '#ccc' }}>
                                        <Clock size={18} />
                                    </div>
                                    <div>
                                        <h4 className="font-semibold text-gray-900 dark:text-white">{sess.subject_name}</h4>
                                        <p className="text-xs text-gray-500 dark:text-gray-400">{format(new Date(sess.date), "dd 'de' MMM, HH:mm", { locale: ptBR })}</p>
                                    </div>
                                    <div className="ml-auto font-bold text-gray-700 dark:text-gray-300">
                                        {sess.duration_minutes} min
                                    </div>
                                </div>
                            ))
                        )}
                    </div>
                </div>
            </div>
        </div>
    );
}
