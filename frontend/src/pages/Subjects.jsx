import { useEffect, useState } from "react";
import { getSubjects, createSubject } from "../api/api";

export default function Subjects() {
  const [subjects, setSubjects] = useState([]);
  const [name, setName] = useState("");
  const [description, setDescription] = useState("");

  async function loadSubjects() {
    const data = await getSubjects();
    setSubjects(data);
  }

  useEffect(() => {
    loadSubjects();
  }, []);

  async function handleSubmit(e) {
    e.preventDefault();
    if (!name.trim()) return alert("Digite o nome da matéria!");
    await createSubject({ name, description });
    setName("");
    setDescription("");
    loadSubjects(); // Atualiza lista
  }

  return (
    <div style={{ padding: "20px" }}>
      <h1>📘 Matérias</h1>

      <form onSubmit={handleSubmit} style={{ marginTop: "20px" }}>
        <input
          type="text"
          placeholder="Nome da matéria"
          value={name}
          onChange={(e) => setName(e.target.value)}
          style={{ padding: "8px", marginRight: "10px" }}
        />
        <input
          type="text"
          placeholder="Descrição (opcional)"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          style={{ padding: "8px", marginRight: "10px" }}
        />
        <button type="submit" style={{ padding: "8px 16px" }}>Adicionar</button>
      </form>

      <ul style={{ marginTop: "30px" }}>
        {subjects.map((s) => (
          <li key={s.id}>
            <strong>{s.name}</strong> – {s.description || "Sem descrição"}
          </li>
        ))}
      </ul>
    </div>
  );
}
