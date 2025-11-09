import axios from "axios";

const api = axios.create({
  baseURL: "http://localhost:5000",
});

export default api;

const API_URL = "http://localhost:5000";

export async function getSubjects() {
  const res = await fetch(`${API_URL}/subjects`);
  return res.json();
}

export async function getTasks() {
  const res = await fetch(`${API_URL}/tasks`);
  return res.json();
}

export async function createSubject(subject) {
  const res = await fetch(`${API_URL}/subjects`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(subject),
  });
  return res.json();
}

export async function createTask(task) {
  const res = await fetch(`${API_URL}/tasks`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(task),
  });
  return res.json();
}

// -------- Usuários --------
export const registerUser = async (userData) => {
  try {
    const res = await api.post("/users/register", userData);
    return res.data;
  } catch (err) {
    throw err.response?.data || { error: "Erro ao registrar usuário" };
  }
};

export const loginUser = async (credentials) => {
  try {
    const res = await api.post("/users/login", credentials);
    return res.data;
  } catch (err) {
    throw err.response?.data || { error: "Erro ao fazer login" };
  }
};

export async function deleteSubject(id) {
  const res = await fetch(`${API_URL}/subjects/${id}`, { method: "DELETE" });
  return res.json();
}

export const deleteTask = async (id) => {
  const res = await fetch(`${API_URL}/tasks/${id}`, {
    method: "DELETE",
  });
  return await res.json();
};



