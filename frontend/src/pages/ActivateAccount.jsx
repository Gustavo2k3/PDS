import { useState, useEffect } from "react";
import { Link, useNavigate, useSearchParams } from "react-router-dom";
import { verifyAccount } from "../api/api";
import { CheckCircle2, AlertCircle, ArrowRight, Loader2, Sparkles } from "lucide-react";

export default function ActivateAccount() {
    const [searchParams] = useSearchParams();
    const token = searchParams.get("token");
    const [status, setStatus] = useState("loading"); // "loading" | "success" | "error"
    const [message, setMessage] = useState("");
    const navigate = useNavigate();

    useEffect(() => {
        if (!token) {
            setStatus("error");
            setMessage("Nenhum token de ativação foi fornecido no link.");
            return;
        }

        const handleVerification = async () => {
            try {
                const data = await verifyAccount(token);
                setStatus("success");
                setMessage(data.message || "Conta ativada com sucesso! Você já pode fazer login.");
            } catch (err) {
                setStatus("error");
                setMessage(err.response?.data?.error || "Token de ativação inválido, expirado ou já utilizado.");
            }
        };

        handleVerification();
    }, [token]);

    return (
        <div className="min-h-screen flex flex-col items-center justify-center bg-gradient-to-br from-purple-600 to-indigo-500 p-4 transition-colors">
            {/* Logo do StudyTrack */}
            <div className="mb-6 flex flex-col items-center">
                <img
                    src="/logo.png"
                    alt="StudyTrack Logo"
                    className="w-24 h-auto md:w-28 object-contain drop-shadow-2xl hover:scale-105 transition-transform duration-300 select-none"
                />
            </div>

            <div className="bg-white/90 dark:bg-gray-900/90 backdrop-blur rounded-2xl shadow-2xl p-8 w-full max-w-md text-center">
                {status === "loading" && (
                    <div className="py-8">
                        <Loader2 className="w-12 h-12 text-indigo-600 dark:text-indigo-400 animate-spin mx-auto mb-4" />
                        <h2 className="text-xl font-bold text-gray-900 dark:text-white mb-2">
                            Verificando sua conta...
                        </h2>
                        <p className="text-gray-500 dark:text-gray-400 text-sm">
                            Aguarde enquanto confirmamos seu cadastro no StudyTrack.
                        </p>
                    </div>
                )}

                {status === "success" && (
                    <div className="py-4">
                        <div className="w-16 h-16 bg-green-100 dark:bg-green-900/30 text-green-600 dark:text-green-400 rounded-full flex items-center justify-center mx-auto mb-4 shadow-lg shadow-green-500/20">
                            <CheckCircle2 className="w-10 h-10" />
                        </div>
                        <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-2 flex items-center justify-center gap-2">
                            Conta Ativada! <Sparkles className="w-5 h-5 text-amber-500" />
                        </h2>
                        <p className="text-gray-600 dark:text-gray-300 text-sm mb-6 leading-relaxed">
                            {message}
                        </p>
                        <button
                            onClick={() => navigate("/login")}
                            className="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-semibold py-3 rounded-xl transition-all shadow-lg shadow-indigo-500/30 active:scale-95 flex items-center justify-center gap-2"
                        >
                            Fazer Login <ArrowRight className="w-4 h-4" />
                        </button>
                    </div>
                )}

                {status === "error" && (
                    <div className="py-4">
                        <div className="w-16 h-16 bg-red-100 dark:bg-red-900/30 text-red-600 dark:text-red-400 rounded-full flex items-center justify-center mx-auto mb-4 shadow-lg shadow-red-500/20">
                            <AlertCircle className="w-10 h-10" />
                        </div>
                        <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-2">
                            Falha na Ativação
                        </h2>
                        <p className="text-red-600 dark:text-red-400 text-sm mb-6 leading-relaxed">
                            {message}
                        </p>
                        <div className="flex flex-col gap-2">
                            <Link
                                to="/login"
                                className="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-semibold py-3 rounded-xl transition-all shadow-lg shadow-indigo-500/30 active:scale-95 flex items-center justify-center gap-2"
                            >
                                Ir para o Login
                            </Link>
                            <Link
                                to="/register"
                                className="w-full bg-gray-100 dark:bg-gray-800 text-gray-700 dark:text-gray-300 font-semibold py-2.5 rounded-xl transition-all hover:bg-gray-200 dark:hover:bg-gray-700 text-sm"
                            >
                                Criar Nova Conta
                            </Link>
                        </div>
                    </div>
                )}
            </div>
        </div>
    );
}

