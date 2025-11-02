import { useEffect, useState } from "react";
import { getSubjects, getTasks } from "../api";

export default function Home() {
  const [subjects, setSubjects] = useState([]);
  const [tasks, setTasks] = useState([]);

  useEffect(() => {
    getSubjects().then(setSubjects);
    getTasks().then(setTasks);
  }, []);

  return (
    <div style={{ padding: "20px" }}>
      <h1>📚 StudyTrack</h1>
      <p>Bem-vindo! Aqui está um resumo dos seus estudos:</p>

      <section style={{ marginTop: "20px" }}>
        <h2>Matérias</h2>
        {subjects.length === 0 ? (
          <p>Nenhuma matéria cadastrada.</p>
        ) : (
          <ul>
            {subjects.map((s) => (
              <li key={s.id}>
                <strong>{s.name}</strong> – {s.description}
              </li>
            ))}
          </ul>
        )}
      </section>

      <section style={{ marginTop: "30px" }}>
        <h2>Tarefas</h2>
        {tasks.length === 0 ? (
          <p>Nenhuma tarefa cadastrada.</p>
        ) : (
          <ul>
            {tasks.map((t) => (
              <li key={t.id}>
                <strong>{t.title}</strong> – {t.description} (Prazo: {t.due_date})
              </li>
            ))}
          </ul>
        )}
      </section>
    </div>
  );
}
