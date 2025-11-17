import { Link, Outlet, useLocation, useNavigate } from "react-router-dom";
import { BookOpen, Home, Book, CheckSquare, LogOut } from "lucide-react";

export default function Layout() {
  const navigate = useNavigate();
  const location = useLocation();

  const handleLogout = () => {
    localStorage.removeItem("user");
    navigate("/");
  };

  const menuBtn = (path) =>
    `flex items-center gap-2 px-3 py-2 rounded-lg font-medium transition ${
      location.pathname === path
        ? "bg-white text-blue-700 shadow-md"
        : "hover:bg-blue-600 hover:text-gray-200"
    }`;

  return (
    <div className="min-h-screen flex flex-col bg-gray-100">
      {/* Navbar */}
      <nav className="bg-blue-700 text-white px-6 py-4 flex flex-wrap justify-between items-center shadow-md">
        {/* Logo + Título */}
        <div className="flex items-center gap-2">
          <BookOpen size={28} />
          <h1
            className="text-2xl font-bold tracking-wide transition px-2 py-1 rounded"
            style={{ backgroundColor: "red" }}
          >
            StudyTrack
          </h1>
        </div>

        {/* Menu */}
        <div className="flex items-center gap-4 flex-wrap">
          <Link to="/home" className={menuBtn("/home")}>
            <Home size={18} /> Home
          </Link>
          <Link to="/subjects" className={menuBtn("/subjects")}>
            <Book size={18} /> Matérias
          </Link>
          <Link to="/tasks" className={menuBtn("/tasks")}>
            <CheckSquare size={18} /> Tarefas
          </Link>
          <button
            onClick={handleLogout}
            className="flex items-center gap-1 bg-red-500 px-3 py-2 rounded-lg hover:bg-red-600 text-white transition"
          >
            <LogOut size={16} /> Sair
          </button>
        </div>
      </nav>

      {/* Conteúdo */}
      <main className="flex-grow px-6 py-8">
        <div className="max-w-5xl mx-auto">
          <Outlet />
        </div>
      </main>

      {/* Rodapé */}
      <footer className="bg-red-600 text-white text-center py-3 mt-auto">
        <p className="text-sm">© 2025 StudyTrack — Todos os direitos reservados.</p>
      </footer>
    </div>
  );
}
