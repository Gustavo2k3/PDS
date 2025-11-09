import { Link, Outlet, useLocation, useNavigate } from "react-router-dom";
import { BookOpen, Home, Book, CheckSquare, LogOut } from "lucide-react";

export default function Layout() {
  const navigate = useNavigate();
  const location = useLocation();

  const handleLogout = () => {
    localStorage.removeItem("user");
    navigate("/");
  };

  // Estilos base + ativo
  const menuBtn = (path) =>
    `flex items-center gap-1 px-3 py-2 rounded-lg font-medium transition
      ${location.pathname === path 
        ? "bg-white text-blue-700 shadow-md" 
        : "hover:bg-blue-600 hover:text-gray-200"
      }`;

  return (
    // Fundo da Página (cinza) e Estrutura Principal
    <div className="min-h-screen flex flex-col bg-gray-50">
      
      {/* 1. NAVBAR - Cor de fundo (bg-blue-700) preenche 100% da largura */}
      <nav className="bg-blue-700 text-white px-8 py-4 shadow-md">
        
        {/* CONTAINER INTERNO: Centraliza e limita o conteúdo da Navbar */}
        <div className="max-w-7xl mx-auto w-full flex justify-between items-center">
          
          {/* Lado Esquerdo: StudyTrack Logo/Título */}
          <div className="flex items-center space-x-2">
            <BookOpen size={30} />
            <h1 className="text-2xl font-bold tracking-wide">StudyTrack</h1>
          </div>

          {/* Lado Direito: Links de Navegação */}
          <div className="flex items-center space-x-4">
            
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
              className="flex items-center gap-1 bg-red-500 px-3 py-2 rounded-lg hover:bg-red-600 transition"
            >
              <LogOut size={16} />
              Sair
            </button>
          </div>
        </div>
      </nav>

      {/* 2. CONTEÚDO PRINCIPAL - Começa logo abaixo da Navbar, com fundo cinza */}
      <main className="flex-grow p-8">
        <div className="max-w-5xl mx-auto">
          <Outlet />
        </div>
      </main>

      {/* 3. Rodapé */}
      <footer className="bg-blue-700 text-white text-center py-3 mt-auto">
        <p className="text-sm">© {new Date().getFullYear()} StudyTrack — Todos os direitos reservados.</p>
      </footer>
    </div>
  );
}