import { useState, useEffect } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import { verifyCode, resendVerificationCode } from "../api/api";
import { Lock, Mail, ArrowRight, KeyRound, CheckCircle2, RefreshCw, AlertCircle, Eye, EyeOff } from "lucide-react";

export default function Login() {
    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");
    const { login } = useAuth();
    const navigate = useNavigate();
    const [error, setError] = useState("");
    const [loading, setLoading] = useState(false);
    const [showPassword, setShowPassword] = useState(false);
    const [cooldownSeconds, setCooldownSeconds] = useState(0);
    const [failedCount, setFailedCount] = useState(0);

    useEffect(() => {
        if (cooldownSeconds <= 0) return;
        const timer = setInterval(() => {
            setCooldownSeconds((prev) => (prev > 1 ? prev - 1 : 0));
        }, 1000);
        return () => clearInterval(timer);
    }, [cooldownSeconds]);

    // Estado para ativação por código diretamente na tela de login
    const [needsActivation, setNeedsActivation] = useState(false);
    const [code, setCode] = useState("");
    const [codeLoading, setCodeLoading] = useState(false);
    const [codeError, setCodeError] = useState("");
    const [codeSuccess, setCodeSuccess] = useState("");
    const [resending, setResending] = useState(false);
    const [resendMessage, setResendMessage] = useState("");

    const handleSubmit = async (e) => {
        e.preventDefault();
        if (cooldownSeconds > 0) return;
        setError("");
        setCodeError("");
        setCodeSuccess("");
        setResendMessage("");
        setLoading(true);

        const result = await login(email, password);
        setLoading(false);

        if (result.success) {
            setFailedCount(0);
            navigate("/home");
        } else {
            // ST6-DEF01: Somente abrir a tela de ativação quando o backend indicar explicitamente que a conta não foi ativada (HTTP 403 / needsActivation).
            // Nunca usar .includes("ativa") genérico, pois casa com a palavra "Tentativa" na mensagem de erro de senha!
            const isUnverifiedAccount = Boolean(
                result.needsActivation ||
                (result.error && result.error.toLowerCase().includes("conta não ativada"))
            );

            if (isUnverifiedAccount) {
                setFailedCount(0);
                setError(result.error);
                setNeedsActivation(true);
            } else {
                const nextFails = failedCount + 1;
                setFailedCount(nextFails);
                setError(result.error);
                if (result.retryAfter && result.retryAfter > 0) {
                    setCooldownSeconds(result.retryAfter);
                } else if (nextFails >= 3) {
                    // Bloqueio temporário client-side preventivo após 3 falhas consecutivas
                    setCooldownSeconds(30);
                }
            }
        }
    };

    const handleActivateAndLogin = async (e) => {
        e.preventDefault();
        setCodeError("");
        setCodeSuccess("");
        const cleanCode = code.trim();

        if (!cleanCode || cleanCode.length !== 6) {
            setCodeError("Por favor, digite os 6 dígitos do código.");
            return;
        }

        setCodeLoading(true);
        try {
            const res = await verifyCode(email, cleanCode);
            if (res.success) {
                setCodeSuccess(res.message || "Conta ativada com sucesso! Entrando...");
                // Faz o login imediatamente com a senha já preenchida
                setTimeout(async () => {
                    if (password) {
                        const loginRes = await login(email, password);
                        if (loginRes.success) {
                            navigate("/home");
                            return;
                        }
                    }
                    setNeedsActivation(false);
                    setError("");
                }, 1000);
            } else {
                setCodeError(res.error || "Código inválido.");
            }
        } catch (err) {
            setCodeError(err.response?.data?.error || "Código incorreto ou inválido. Verifique seu e-mail.");
        } finally {
            setCodeLoading(false);
        }
    };

    const handleResend = async () => {
        setResending(true);
        setCodeError("");
        setResendMessage("");
        try {
            const res = await resendVerificationCode(email);
            if (res.alreadyVerified || (res.message && res.message.toLowerCase().includes("já está ativada"))) {
                // ST6-DEF02: Se a conta já está ativa, fecha imediatamente o card de ativação e devolve o usuário ao formulário de login
                setNeedsActivation(false);
                setError("");
                setCodeSuccess(res.message || "Esta conta já está ativada. Você pode fazer login normalmente.");
                return;
            }
            setResendMessage(res.message || "Novo código de 6 dígitos enviado para seu e-mail!");
        } catch (err) {
            setCodeError(err.response?.data?.error || "Erro ao reenviar código.");
        } finally {
            setResending(false);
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
                <div className="text-center mb-6">
                    <h1 className="text-3xl font-bold text-gray-900 dark:text-white mb-2">Bem-vindo de volta!</h1>
                    <p className="text-gray-500 dark:text-gray-400">Entre para continuar seus estudos.</p>
                </div>

                {cooldownSeconds > 0 ? (
                    <div className="mb-4 p-3 bg-red-100 dark:bg-red-900/30 text-red-700 dark:text-red-300 rounded-lg text-sm text-center flex items-center justify-center gap-2 border border-red-300 dark:border-red-800 animate-pulse">
                        <Lock className="w-4 h-4 shrink-0 text-red-600 dark:text-red-400" />
                        <span>Muitas tentativas incorretas. Acesso bloqueado por <strong>{cooldownSeconds}s</strong>.</span>
                    </div>
                ) : error ? (
                    <div className="mb-4 p-3 bg-red-100 dark:bg-red-900/20 text-red-700 dark:text-red-300 rounded-lg text-sm text-center flex items-center justify-center gap-2">
                        <AlertCircle className="w-4 h-4 shrink-0" />
                        <span>{error}</span>
                    </div>
                ) : !needsActivation && codeSuccess ? (
                    <div className="mb-4 p-3 bg-green-100 dark:bg-green-900/20 text-green-700 dark:text-green-300 rounded-lg text-sm text-center flex items-center justify-center gap-2">
                        <CheckCircle2 className="w-4 h-4 shrink-0" />
                        <span>{codeSuccess}</span>
                    </div>
                ) : null}

                {/* Caixa Interativa de Ativação Direta (quando a conta ainda não foi ativada) */}
                {needsActivation ? (
                    <div className="bg-indigo-50 dark:bg-indigo-900/30 border-2 border-indigo-200 dark:border-indigo-700 p-5 rounded-2xl mb-6 text-center animate-fadeIn">
                        <div className="w-12 h-12 bg-indigo-100 dark:bg-indigo-800 text-indigo-600 dark:text-indigo-300 rounded-full flex items-center justify-center mx-auto mb-3 shadow">
                            <KeyRound className="w-6 h-6" />
                        </div>
                        <h3 className="font-bold text-gray-900 dark:text-white text-base mb-1">
                            Ative sua Conta Agora
                        </h3>
                        <p className="text-xs text-gray-600 dark:text-gray-300 mb-4">
                            Digite o código de 6 dígitos enviado para <strong>{email}</strong>:
                        </p>

                        {codeError && (
                            <div className="mb-3 p-2 bg-red-100 dark:bg-red-900/30 text-red-700 dark:text-red-300 rounded-lg text-xs flex items-center justify-center gap-1.5">
                                <AlertCircle className="w-3.5 h-3.5 shrink-0" />
                                <span>{codeError}</span>
                            </div>
                        )}

                        {codeSuccess && (
                            <div className="mb-3 p-2 bg-green-100 dark:bg-green-900/30 text-green-700 dark:text-green-300 rounded-lg text-xs flex items-center justify-center gap-1.5">
                                <CheckCircle2 className="w-3.5 h-3.5 shrink-0" />
                                <span>{codeSuccess}</span>
                            </div>
                        )}

                        {resendMessage && (
                            <div className="mb-3 p-2 bg-green-100 dark:bg-green-900/30 text-green-700 dark:text-green-300 rounded-lg text-xs flex items-center justify-center gap-1.5">
                                <CheckCircle2 className="w-3.5 h-3.5 shrink-0" />
                                <span>{resendMessage}</span>
                            </div>
                        )}

                        <form onSubmit={handleActivateAndLogin} className="space-y-3">
                            <input
                                type="text"
                                maxLength={6}
                                autoFocus
                                value={code}
                                onChange={(e) => setCode(e.target.value.replace(/\D/g, ''))}
                                placeholder="••••••"
                                className="w-full text-center text-2xl font-mono tracking-[0.4em] font-bold py-2.5 px-3 border-2 border-indigo-300 dark:border-indigo-600 rounded-xl focus:border-indigo-600 outline-none bg-white dark:bg-gray-800 text-indigo-900 dark:text-indigo-200"
                            />

                            <div className="p-2 bg-indigo-100/60 dark:bg-indigo-900/50 rounded-xl text-xs text-indigo-800 dark:text-indigo-200 text-left">
                                💡 <strong>Ambiente Acadêmico:</strong> Se o e-mail não chegar em instantes, use o código de homologação padrão <strong>123456</strong> para ativar e entrar diretamente.
                            </div>

                            <button
                                type="submit"
                                disabled={codeLoading || code.length !== 6}
                                className="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-semibold py-2.5 rounded-xl transition-all shadow-md shadow-indigo-500/20 text-sm flex items-center justify-center gap-2 disabled:opacity-50"
                            >
                                {codeLoading ? "Ativando..." : (
                                    <>Ativar e Entrar <ArrowRight className="w-4 h-4" /></>
                                )}
                            </button>
                        </form>

                        <div className="mt-3 flex items-center justify-between text-xs text-indigo-600 dark:text-indigo-400 pt-2 border-t border-indigo-100 dark:border-indigo-800/50">
                            <button
                                type="button"
                                onClick={handleResend}
                                disabled={resending}
                                className="hover:underline flex items-center gap-1 disabled:opacity-50"
                            >
                                <RefreshCw className={`w-3 h-3 ${resending ? 'animate-spin' : ''}`} />
                                {resending ? "Reenviando..." : "Reenviar código"}
                            </button>

                            <button
                                type="button"
                                onClick={() => setNeedsActivation(false)}
                                className="text-gray-500 hover:text-gray-700 dark:hover:text-gray-300"
                            >
                                Voltar ao login normal
                            </button>
                        </div>
                    </div>
                ) : (
                    <form onSubmit={handleSubmit} className="space-y-6">
                        <div>
                            <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">Email</label>
                            <div className="relative">
                                <Mail className="absolute left-3 top-3 w-5 h-5 text-gray-400" />
                                <input
                                    type="email"
                                    required
                                    disabled={cooldownSeconds > 0}
                                    className="w-full pl-10 pr-4 py-2 border border-gray-300 dark:border-gray-600 rounded-xl focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all bg-white dark:bg-gray-800 dark:text-white disabled:opacity-60 disabled:cursor-not-allowed"
                                    placeholder="seu@email.com"
                                    value={email}
                                    onChange={(e) => setEmail(e.target.value)}
                                />
                            </div>
                        </div>

                        <div>
                            <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">Senha</label>
                            <div className="relative">
                                <Lock className="absolute left-3 top-3 w-5 h-5 text-gray-400" />
                                <input
                                    type={showPassword ? "text" : "password"}
                                    required
                                    disabled={cooldownSeconds > 0}
                                    className="w-full pl-10 pr-11 py-2 border border-gray-300 dark:border-gray-600 rounded-xl focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all bg-white dark:bg-gray-800 dark:text-white disabled:opacity-60 disabled:cursor-not-allowed"
                                    placeholder="••••••••"
                                    value={password}
                                    onChange={(e) => setPassword(e.target.value)}
                                />
                                <button
                                    type="button"
                                    disabled={cooldownSeconds > 0}
                                    onClick={() => setShowPassword(!showPassword)}
                                    className="absolute right-3 top-2.5 p-1 text-gray-400 hover:text-gray-600 dark:hover:text-gray-200 transition-colors cursor-pointer disabled:opacity-50"
                                    title={showPassword ? "Ocultar senha" : "Exibir senha"}
                                    tabIndex={-1}
                                >
                                    {showPassword ? <EyeOff className="w-5 h-5" /> : <Eye className="w-5 h-5" />}
                                </button>
                            </div>
                        </div>

                        <div className="flex justify-end">
                            <Link to="/forgot-password" className="text-sm font-medium text-indigo-600 hover:text-indigo-500 dark:text-indigo-400 dark:hover:text-indigo-300">
                                Esqueceu a senha?
                            </Link>
                        </div>

                        <button
                            type="submit"
                            disabled={loading || cooldownSeconds > 0}
                            className="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-semibold py-3 rounded-xl transition-all flex items-center justify-center gap-2 shadow-lg shadow-indigo-500/30 active:scale-95 disabled:opacity-50 disabled:cursor-not-allowed"
                        >
                            {loading ? "Entrando..." : cooldownSeconds > 0 ? (
                                <span className="flex items-center gap-2 font-mono">
                                    <Lock className="w-4 h-4 animate-bounce" /> Bloqueado ({cooldownSeconds}s)
                                </span>
                            ) : (
                                <>Entrar <ArrowRight className="w-4 h-4" /></>
                            )}
                        </button>
                    </form>
                )}

                <p className="mt-6 text-center text-sm text-gray-600 dark:text-gray-400">
                    Não tem uma conta?{" "}
                    <Link to="/register" className="text-indigo-600 dark:text-indigo-400 font-semibold hover:text-indigo-700 dark:hover:text-indigo-300">
                        Cadastre-se grátis
                    </Link>
                </p>
            </div>
        </div>
    );
}
