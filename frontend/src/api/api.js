import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || (typeof window !== "undefined" && window.location.hostname === "localhost" ? "http://localhost:5000" : "https://pds-bx7k.onrender.com")
});

// Interceptor para adicionar token em todas as requisições
api.interceptors.request.use((config) => {
  const user = JSON.parse(localStorage.getItem("user"));
  if (user?.accessToken) {
    config.headers.Authorization = `Bearer ${user.accessToken}`;
  }
  return config;
});

// Interceptor para lidar com erros de autenticação (Token expirado)
api.interceptors.response.use(
  (response) => response,
  (error) => {
    const isAuthRoute = error.config?.url?.includes("/users/login") || 
                        error.config?.url?.includes("/users/register") || 
                        error.config?.url?.includes("/users/verify") ||
                        error.config?.url?.includes("/users/verify-code") ||
                        error.config?.url?.includes("/users/resend-code");
    if (error.response && (error.response.status === 401 || error.response.status === 403) && !isAuthRoute) {
      clearApiCache();
      localStorage.removeItem("user");
      if (window.location.pathname !== "/login") {
        window.location.href = "/login";
      }
    }
    return Promise.reject(error);
  }
);

// Cache em memória (Stale-While-Revalidate) isolado por usuário para navegação instantânea entre abas
const apiCache = new Map();

function getCacheScope() {
  try {
    const user = JSON.parse(localStorage.getItem("user"));
    return user?.id || user?.email || "anon";
  } catch {
    return "anon";
  }
}

export function getCached(key) {
  return apiCache.get(`${getCacheScope()}:${key}`) ?? null;
}

function setCached(key, data) {
  apiCache.set(`${getCacheScope()}:${key}`, data);
  return data;
}

export function clearApiCache(...keys) {
  if (keys.length === 0) {
    apiCache.clear();
    return;
  }
  const scope = getCacheScope();
  keys.forEach((k) => apiCache.delete(`${scope}:${k}`));
}

export default api;

// -------- Auth --------
export const registerUser = async (userData) => {
  const res = await api.post("/users/register", userData);
  return res.data;
};

export const verifyAccount = async (token) => {
  const res = await api.get(`/users/verify/${token}`);
  return res.data;
};

export const verifyCode = async (email, code) => {
  const res = await api.post("/users/verify-code", { email, code });
  return res.data;
};

export const resendVerificationCode = async (email) => {
  const res = await api.post("/users/resend-code", { email });
  return res.data;
};

export const loginUser = async (credentials) => {
  clearApiCache();
  const res = await api.post("/users/login", credentials);
  return res.data;
};

export const forgotPassword = async (email) => {
  const res = await api.post("/users/forgot-password", { email });
  return res.data;
};

export const resetPassword = async (token, newPassword) => {
  const res = await api.post("/users/reset-password", { token, newPassword });
  return res.data;
};

// -------- Subjects --------
export const getSubjects = async () => {
  const res = await api.get("/subjects");
  return setCached("subjects", res.data);
};

export const createSubject = async (subject) => {
  const res = await api.post("/subjects", subject);
  clearApiCache("subjects", "dashboard");
  return res.data;
};

export const updateSubject = async (id, subject) => {
  const res = await api.put(`/subjects/${id}`, subject);
  clearApiCache("subjects", "dashboard", "tasks", "sessions", "revisions");
  return res.data;
};

export const deleteSubject = async (id) => {
  const res = await api.delete(`/subjects/${id}`);
  clearApiCache("subjects", "dashboard", "tasks", "sessions", "revisions");
  return res.data;
};

export const toggleArchiveSubject = async (id) => {
  const res = await api.patch(`/subjects/${id}/archive`);
  clearApiCache("subjects", "dashboard");
  return res.data;
};

// -------- Tasks --------
export const getTasks = async () => {
  const res = await api.get("/tasks");
  return setCached("tasks", res.data);
};

export const createTask = async (task) => {
  const res = await api.post("/tasks", task);
  clearApiCache("tasks");
  return res.data;
};

export const deleteTask = async (id) => {
  const res = await api.delete(`/tasks/${id}`);
  clearApiCache("tasks");
  return res.data;
};

export const toggleTaskStatus = async (id) => {
  const res = await api.patch(`/tasks/${id}/toggle`);
  clearApiCache("tasks");
  return res.data;
};

// -------- Study & Dashboard --------
export const getSessions = async () => {
  const res = await api.get("/study/sessions");
  return setCached("sessions", res.data);
};

export const logSession = async (sessionData) => {
  const res = await api.post("/study/sessions", sessionData);
  clearApiCache("sessions", "revisions", "dashboard");
  return res.data;
};

export const getGoal = async () => {
  const res = await api.get("/study/goals");
  return res.data;
};

export const setGoal = async (goalData) => {
  const res = await api.post("/study/goals", goalData);
  clearApiCache("dashboard");
  return res.data;
};

export const getRevisions = async () => {
  const res = await api.get("/study/revisions");
  return setCached("revisions", res.data);
};

export const completeRevision = async (id) => {
  const res = await api.patch(`/study/revisions/${id}/complete`);
  clearApiCache("revisions", "dashboard");
  return res.data;
};

export const getDashboardStats = async () => {
  const res = await api.get("/study/dashboard");
  return setCached("dashboard", res.data);
};
