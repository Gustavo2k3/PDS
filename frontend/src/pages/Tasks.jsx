import { useEffect, useState } from "react";
import { getTasks, createTask, getSubjects } from "../api/api";

export default function Tasks() {
  const [tasks, setTasks] = useState([]);
  const [subjects, setSubjects] = useState([]);

  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [dueDate, setDueDate] = useState("");
  const [subjectId, setSubjectId] = useState("");

  async function loadTasks() {
    const data = await getTasks();
    setTasks(data);
  }

  async function loadSubjects() {
    const data = await getSubjects();
    setSubjects(data);
  }

  useEffect(() => {
    loadTasks();
    loadSubjects();
  }, []);

  async function handleSubmit(e) {
    e.preventDefault();
    if (!title.trim()) return alert("Digite o título da tarefa!");
    await createTask({
      title,
      description,
      due_date: dueDate,
      subject_id: subjectId || null,
    });
    setTitle("");
    setDescription("");
    setDueDate("");
    setSubjectId("");
    loadTasks();
  }

  return (
    <div style={{ padding: "20px" }}>
      <h1>📝 Tarefas</h1>

      <form onSubmit={handleSubmit} style={{ marginTop: "20px" }}>
        <input
          type="text"
          placeholder="Título da tarefa"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          style={{ padding: "8px", marginRight: "10px" }}
        />
        <input
          type="text"
          placeholder="Descrição"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          style={{ padding: "8px", marginRight: "10px" }}
        />
        <input
          type="date"
          value={dueDate}
          onChange={(e) => setDueDate(e.target.value)}
          style={{ padding: "8px", marginRight: "10px" }}
        />
        <select
          value={subjectId}
          onChange={(e) => setSubjectId(e.target.value)}
          style={{ padding: "8px", marginRight: "10px" }}
        >
          <option value="">Sem matéria</option>
          {subjects.map((s) => (
            <option key={s.id} value={s.id}>
              {s.name}
            </option>
          ))}
        </select>
        <button type="submit" style={{ padding: "8px 16px" }}>Adicionar</button>
      </form>

      <ul style={{ marginTop: "30px" }}>
        {tasks.map((t) => (
          <li key={t.id}>
            <strong>{t.title}</strong> — {t.description || "Sem descrição"}  
            {t.due_date && <> (Prazo: {t.due_date})</>}
          </li>
        ))}
      </ul>
    </div>
  );
}
