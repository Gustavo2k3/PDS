import { Link, useLocation } from "react-router-dom";
import { LayoutDashboard, BookOpen, CheckSquare, Clock, LogOut, Sun, Moon, X } from "lucide-react";
import { useAuth } from "../context/AuthContext";
import { useTheme } from "../context/ThemeContext";

export default function Sidebar({ isOpen, onClose }) {
    const { logout } = useAuth();
    const { theme, toggleTheme } = useTheme();
    const location = useLocation();

    const menuItems = [
        { icon: LayoutDashboard, label: "Painel", path: "/home" },
        { icon: BookOpen, label: "Matérias", path: "/subjects" },
        { icon: CheckSquare, label: "Tarefas", path: "/tasks" },
        { icon: Clock, label: "Sessões", path: "/sessions" },
    ];

    const handleNavClick = () => {
        if (onClose) onClose();
    };

    return (
        <aside
            className={`
                w-64 bg-white dark:bg-gray-900 border-r border-gray-200 dark:border-gray-800 
                flex flex-col h-screen fixed left-0 top-0 z-40 transition-transform duration-300 ease-in-out
                ${isOpen ? "translate-x-0 shadow-2xl" : "-translate-x-full md:translate-x-0"}
            `}
        >
            <div className="p-6 border-b border-gray-100 dark:border-gray-800 flex items-center justify-between">
                <div className="flex items-center gap-3">
                    <img src="/logo.png" alt="StudyTrack Logo" className="w-8 h-8 object-contain" />
                    <span className="text-xl font-bold text-gray-800 dark:text-white">StudyTrack</span>
                </div>
                {/* Botão de fechar visível no mobile */}
                <button
                    onClick={onClose}
                    className="md:hidden p-1.5 text-gray-400 hover:text-gray-600 dark:hover:text-gray-200 rounded-lg"
                    aria-label="Fechar menu"
                >
                    <X className="w-5 h-5" />
                </button>
            </div>

            <nav className="flex-1 p-4 space-y-1">
                {menuItems.map((item) => {
                    const isActive = location.pathname === item.path;
                    return (
                        <Link
                            key={item.path}
                            to={item.path}
                            onClick={handleNavClick}
                            className={`flex items-center gap-3 px-4 py-3 rounded-xl transition-all duration-200 group ${isActive
                                ? "bg-indigo-50 dark:bg-indigo-900/20 text-indigo-600 dark:text-indigo-400 font-medium shadow-sm"
                                : "text-gray-500 dark:text-gray-400 hover:bg-gray-50 dark:hover:bg-gray-800 hover:text-gray-900 dark:hover:text-gray-200"
                                }`}
                        >
                            <item.icon className={`w-5 h-5 ${isActive ? "text-indigo-600 dark:text-indigo-400" : "text-gray-400 dark:text-gray-500 group-hover:text-gray-600 dark:group-hover:text-gray-300"}`} />
                            {item.label}
                        </Link>
                    );
                })}
            </nav>

            <div className="p-4 border-t border-gray-100 dark:border-gray-800 space-y-2">
                <button
                    onClick={toggleTheme}
                    className="flex items-center gap-3 w-full px-4 py-3 text-gray-600 dark:text-gray-400 hover:bg-gray-50 dark:hover:bg-gray-800 rounded-xl transition-colors"
                >
                    {theme === 'light' ? <Moon className="w-5 h-5" /> : <Sun className="w-5 h-5" />}
                    {theme === 'light' ? 'Modo Escuro' : 'Modo Claro'}
                </button>
                <button
                    onClick={() => { handleNavClick(); logout(); }}
                    className="flex items-center gap-3 w-full px-4 py-3 text-red-500 hover:bg-red-50 dark:hover:bg-red-900/10 rounded-xl transition-colors"
                >
                    <LogOut className="w-5 h-5" />
                    Sair
                </button>
            </div>
        </aside>
    );
}
