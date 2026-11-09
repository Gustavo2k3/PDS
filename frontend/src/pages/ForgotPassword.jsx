import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { Mail, ArrowRight, ArrowLeft, CheckCircle } from "lucide-react";
import { forgotPassword } from "../api/api";

export default function ForgotPassword() {
    const [email, setEmail] = useState("");
    const [submitted, setSubmitted] = useState(false);
    const [resetUrl, setResetUrl] = useState("");
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        setError(""); // Clear previous errors

        try {
            const res = await forgotPassword(email);
            if (res && res.resetUrl) {
                setResetUrl(res.resetUrl);
            }
            setSubmitted(true);
        } catch (e) {
            console.error(e);
            setError(e.response?.data?.error || "Erro ao enviar email. Tente novamente.");
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="min-h-screen flex flex-col items-center justify-center bg-gradient-to-br from-indigo-500 to-purple-600 p-4 transition-colors">
            {/* Logo do StudyTrack */}
            <div className="mb-6 flex flex-col items-center">
                <img
                    src="/logo.png"
                    alt="StudyTrack Logo"
                    className="w-24 h-auto md:w-28 object-contain drop-shadow-2xl hover:scale-105 transition-transform duration-300 select-none"
                />
            </div>

            <div className="bg-white/90 dark:bg-gray-900/90 backdrop-blur rounded-2xl shadow-2xl p-8 w-full max-w-md">

                {!submitted ? (
                    <>
                        <div className="text-center mb-8">
                            <h1 className="text-2xl font-bold text-gray-900 dark:text-white mb-2">Recuperar Senha</h1>
                            <p className="text-gray-500 dark:text-gray-400 text-sm">Digite seu email e enviaremos um link de recuperação.</p>
                        </div>

                        <form onSubmit={handleSubmit} className="space-y-6">
                            <div>
                                <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">Email Cadastrado</label>
                                <div className="relative">
                                    <Mail className="absolute left-3 top-3 w-5 h-5 text-gray-400" />
                                    <input
                                        type="email"
                                        required
                                        className="w-full pl-10 pr-4 py-2 border border-gray-300 dark:border-gray-600 rounded-xl focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all bg-white dark:bg-gray-800 dark:text-white"
                                        placeholder="seu@email.com"
                                        value={email}
                                        onChange={(e) => setEmail(e.target.value)}
                                        disabled={loading}
                                    />
                                </div>
                            </div>

                            <button
                                type="submit"
                                disabled={loading}
                                className="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-semibold py-3 rounded-xl transition-all flex items-center justify-center gap-2 shadow-lg shadow-indigo-500/30 active:scale-95 disabled:opacity-70 disabled:cursor-not-allowed"
                            >
                                {loading ? "Enviando..." : <>Enviar Link <ArrowRight className="w-4 h-4" /></>}
                            </button>
                        </form>
                    </>
                ) : (
                    <div className="text-center py-6">
                        <div className="w-16 h-16 bg-green-100 dark:bg-green-900/30 rounded-full flex items-center justify-center mx-auto mb-4">
                            <CheckCircle className="w-8 h-8 text-green-600 dark:text-green-400" />
                        </div>
                        <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-2">Verifique seu Email!</h2>
                        <p className="text-gray-500 dark:text-gray-400 mb-4">
                            Enviamos um link de recuperação para <strong>{email}</strong>.
                        </p>
                        {resetUrl && (
                            <div className="mb-6 p-4 bg-indigo-50 dark:bg-indigo-900/30 rounded-xl border border-indigo-200 dark:border-indigo-700 text-left">
                                <p className="text-xs text-indigo-800 dark:text-indigo-200 font-semibold mb-2">
                                    💡 Link de Redefinição Direta (Ambiente Acadêmico/Avaliação):
                                </p>
                                <a
                                    href={resetUrl}
                                    className="block text-center w-full py-2.5 px-4 bg-indigo-600 hover:bg-indigo-700 text-white font-medium text-sm rounded-lg transition-colors shadow-sm"
                                >
                                    Acessar Tela de Redefinir Senha
                                </a>
                            </div>
                        )}
                        <p className="text-xs text-gray-400 dark:text-gray-500 mb-6">
                            Caso não receba a mensagem em alguns minutos, verifique sua caixa de spam ou utilize o atalho de homologação acima.
                        </p>
                        <Link
                            to="/login"
                            className="inline-flex items-center text-indigo-600 dark:text-indigo-400 font-semibold hover:text-indigo-700 dark:hover:text-indigo-300"
                        >
                            <ArrowLeft className="w-4 h-4 mr-2" /> Voltar para o Login
                        </Link>
                    </div>
                )}

                {!submitted && (
                    <div className="mt-6 text-center">
                        <Link to="/login" className="text-sm text-gray-500 hover:text-gray-900 dark:text-gray-400 dark:hover:text-white">
                            Voltar
                        </Link>
                    </div>
                )}
            </div>
        </div>
    );
}
