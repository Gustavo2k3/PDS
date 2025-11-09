import { useEffect, useState } from "react";
import { getSubjects, createSubject, deleteSubject } from "../api/api";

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
    loadSubjects();
  }

  async function handleDelete(id) {
    if (!window.confirm("Tem certeza que deseja excluir esta matéria?")) return;
    await deleteSubject(id);
    loadSubjects();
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
        <button type="submit" style={{ padding: "8px 16px" }}>
          Adicionar
        </button>
      </form>

      <ul style={{ marginTop: "30px", listStyle: "none", padding: 0 }}>
        {subjects.map((s) => (
          <li key={s.id} style={{ marginBottom: "10px" }}>
            <strong>{s.name}</strong> – {s.description || "Sem descrição"}
            <button
              onClick={() => handleDelete(s.id)}
              style={{
                marginLeft: "10px",
                padding: "4px 10px",
                background: "red",
                color: "white",
                border: "none",
                borderRadius: "4px",
                cursor: "pointer",
              }}
            >
              Excluir
            </button>
          </li>
        ))}
      </ul>
    </div>
  );
}
