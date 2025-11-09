import { useEffect, useState } from "react";
import { getTasks, getSubjects, createTask, deleteTask } from "../api/api";

export default function Tasks() {
  const [tasks, setTasks] = useState([]);
  const [subjects, setSubjects] = useState([]);
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [dueDate, setDueDate] = useState("");
  const [selectedSubject, setSelectedSubject] = useState("");

  async function loadData() {
    setTasks(await getTasks());
    setSubjects(await getSubjects());
  }

  useEffect(() => {
    loadData();
  }, []);

  async function handleSubmit(e) {
    e.preventDefault();
    if (!title.trim()) return alert("Digite o título!");

    await createTask({
      title,
      description,
      due_date: dueDate,
      subject_id: selectedSubject ? Number(selectedSubject) : null,
    });

    setTitle("");
    setDescription("");
    setDueDate("");
    setSelectedSubject("");

    loadData();
  }

  async function handleDelete(id) {
    if (!confirm("Tem certeza que deseja excluir esta tarefa?")) return;
    await deleteTask(id);
    loadData();
  }

  return (
    <div style={{ padding: 20 }}>
      <h1>📝 Tarefas</h1>

      <form onSubmit={handleSubmit} style={{ marginTop: 20 }}>
        <input
          type="text"
          placeholder="Título da tarefa"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          style={{ padding: 8, marginRight: 10 }}
        />

        <input
          type="text"
          placeholder="Descrição"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          style={{ padding: 8, marginRight: 10 }}
        />

        <input
          type="date"
          value={dueDate}
          onChange={(e) => setDueDate(e.target.value)}
          style={{ padding: 8, marginRight: 10 }}
        />

        {/* Select de matérias */}
        <select
          value={selectedSubject}
          onChange={(e) => setSelectedSubject(e.target.value)}
          style={{ padding: 8, marginRight: 10 }}
        >
          <option value="">Sem matéria</option>
          {subjects.map((s) => (
            <option key={s.id} value={s.id}>
              {s.name}
            </option>
          ))}
        </select>

        <button style={{ padding: "8px 12px" }}>Adicionar</button>
      </form>

      <ul style={{ marginTop: 30 }}>
        {tasks.map((t) => (
          <li key={t.id}>
            <strong>{t.title}</strong> — {t.description} (Prazo:{" "}
            {t.due_date || "Sem prazo"}) —
            {t.subject_name ? ` Matéria: ${t.subject_name}` : " Sem matéria"}
            <button
              onClick={() => handleDelete(t.id)}
              style={{ marginLeft: 10, padding: "4px 8px", color: "red" }}
            >
              Excluir
            </button>
          </li>
        ))}
      </ul>
    </div>
  );
}
