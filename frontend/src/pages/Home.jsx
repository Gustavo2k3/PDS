import { useEffect, useState } from "react";
import { getSubjects, getTasks } from "../api/api";
import React from "react";
import { useNavigate } from "react-router-dom";

export default function Home() {
  const [subjects, setSubjects] = useState([]);
  const [tasks, setTasks] = useState([]);
  const navigate = useNavigate();
  const user = JSON.parse(localStorage.getItem("user"));

  const handleLogout = () => {
    localStorage.removeItem("user");
    navigate("/");
  };

  useEffect(() => {
    getSubjects().then(setSubjects);
    getTasks().then(setTasks);
  }, []);

  return (
    <div className="min-h-screen bg-gray-50 flex flex-col items-center p-6">
      {/* Cabeçalho */}
      <div className="text-center mb-8">
        <h1 className="text-3xl font-semibold mb-2">
          Bem-vindo, {user?.name || "Usuário"} 👋
        </h1>
        <p className="text-gray-600 mb-4">
          Você está logado com <strong>{user?.email}</strong>
        </p>
        <button
          onClick={handleLogout}
          className="bg-red-500 text-white px-4 py-2 rounded hover:bg-red-600"
        >
          Sair
        </button>
      </div>

      {/* Conteúdo principal */}
      <div className="w-full max-w-2xl bg-white shadow-md rounded-xl p-6">
        <h1 className="text-2xl font-bold mb-4 text-center">📚 StudyTrack</h1>
        <p className="text-gray-600 text-center mb-8">
          Aqui está um resumo dos seus estudos:
        </p>

        {/* Matérias */}
        <section className="mb-6">
          <h2 className="text-xl font-semibold mb-2">Matérias</h2>
          {subjects.length === 0 ? (
            <p className="text-gray-500">Nenhuma matéria cadastrada.</p>
          ) : (
            <ul className="list-disc pl-5">
              {subjects.map((s) => (
                <li key={s.id}>
                  <strong>{s.name}</strong> – {s.description}
                </li>
              ))}
            </ul>
          )}
        </section>

        {/* Tarefas */}
        <section>
          <h2 className="text-xl font-semibold mb-2">Tarefas</h2>
          {tasks.length === 0 ? (
            <p className="text-gray-500">Nenhuma tarefa cadastrada.</p>
          ) : (
            <ul className="list-disc pl-5">
              {tasks.map((t) => (
                <li key={t.id}>
                  <strong>{t.title}</strong> – {t.description} (Prazo:{" "}
                  {t.due_date})
                </li>
              ))}
            </ul>
          )}
        </section>
      </div>
    </div>
  );
}
