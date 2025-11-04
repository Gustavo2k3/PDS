import { Link, Outlet, useNavigate } from "react-router-dom";
import { BookOpen, LogOut } from "lucide-react";

export default function Layout() {
  const navigate = useNavigate();

  const handleLogout = () => {
    localStorage.removeItem("user");
    navigate("/");
  };

  return (
    <div className="min-h-screen flex flex-col bg-gray-50">
      {/* Navbar */}
      <nav className="bg-blue-700 text-white px-8 py-4 flex justify-between items-center shadow-md">
        <div className="flex items-center space-x-2">
          <BookOpen size={28} />
          <h1 className="text-2xl font-bold tracking-wide">StudyTrack</h1>
        </div>

        <div className="flex items-center space-x-6">
          <Link to="/home" className="hover:text-gray-200 font-medium transition">
            Home
          </Link>
          <Link to="/subjects" className="hover:text-gray-200 font-medium transition">
            Matérias
          </Link>
          <Link to="/tasks" className="hover:text-gray-200 font-medium transition">
            Tarefas
          </Link>
          <button
            onClick={handleLogout}
            className="flex items-center gap-1 bg-red-500 px-3 py-1.5 rounded-lg hover:bg-red-600 transition"
          >
            <LogOut size={16} />
            Sair
          </button>
        </div>
      </nav>

      {/* Conteúdo das páginas */}
      <main className="flex-grow p-8">
        <div className="max-w-5xl mx-auto">
          <Outlet />
        </div>
      </main>

      {/* Rodapé simples */}
      <footer className="bg-blue-700 text-white text-center py-3 mt-auto">
        <p className="text-sm">© {new Date().getFullYear()} StudyTrack — Todos os direitos reservados.</p>
      </footer>
    </div>
  );
}
