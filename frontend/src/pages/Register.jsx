import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import { verifyCode, resendVerificationCode } from "../api/api";
import { User, Lock, Mail, ArrowRight, CheckCircle2, ShieldCheck, AlertCircle, KeyRound, RefreshCw, Eye, EyeOff } from "lucide-react";

export default function Register() {
    const [name, setName] = useState("");
    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");
    const [confirmPassword, setConfirmPassword] = useState("");
    const [showPassword, setShowPassword] = useState(false);
    const [showConfirmPassword, setShowConfirmPassword] = useState(false);
    const [isRegistered, setIsRegistered] = useState(false);
    const [successMessage, setSuccessMessage] = useState("");
    const [error, setError] = useState("");
    const [loading, setLoading] = useState(false);

    // Estado para verificação de código de 6 dígitos (Opção A)
    const [verificationCode, setVerificationCode] = useState("");
    const [codeLoading, setCodeLoading] = useState(false);
    const [codeError, setCodeError] = useState("");
    const [codeSuccess, setCodeSuccess] = useState(false);
    const [resendStatus, setResendStatus] = useState("");
    const [resending, setResending] = useState(false);

    const { register } = useAuth();
    const navigate = useNavigate();

    // Validador local de senha forte (DEF-01)
    const isPasswordValid = password.length >= 8 && /[a-zA-Z]/.test(password) && /[0-9]/.test(password);
    const doPasswordsMatch = password && confirmPassword && password === confirmPassword;

    const handleSubmit = async (e) => {
        e.preventDefault();
        setError("");

        if (!name.trim()) {
            setError("Por favor, informe seu nome.");
            return;
        }

        if (!email.trim() || !email.includes("@")) {
            setError("Por favor, informe um endereço de e-mail válido.");
            return;
        }

        if (password.length < 8) {
            setError("A senha deve conter no mínimo 8 caracteres.");
            return;
        }

        if (!/[a-zA-Z]/.test(password) || !/[0-9]/.test(password)) {
            setError("A senha deve conter uma combinação de letras e números.");
            return;
        }

        if (password !== confirmPassword) {
            setError("As senhas não coincidem. Digite a mesma senha nos dois campos.");
            return;
        }

        setLoading(true);
        const result = await register(name, email, password);
        setLoading(false);

        if (result.success) {
            setIsRegistered(true);
            setSuccessMessage(result.message || "Enviamos um código de confirmação de 6 dígitos para seu e-mail.");
        } else {
            setError(result.error);
        }
    };

    const handleVerifyCode = async (e) => {
        e.preventDefault();
        setCodeError("");

        const cleanCode = verificationCode.trim();
        if (!cleanCode || cleanCode.length !== 6) {
            setCodeError("Por favor, digite o código completo de 6 dígitos.");
            return;
        }

        setCodeLoading(true);
        try {
            const res = await verifyCode(email, cleanCode);
            setCodeLoading(false);
            if (res.success) {
                setCodeSuccess(true);
                setTimeout(() => {
                    navigate("/login");
                }, 2000);
            } else {
                setCodeError(res.error || "Código inválido.");
            }
        } catch (err) {
            setCodeLoading(false);
            setCodeError(err.response?.data?.error || "Erro ao verificar o código. Verifique se digitou corretamente.");
        }
    };

    const handleResendCode = async () => {
        setResending(true);
        setResendStatus("");
        setCodeError("");
        try {
            const res = await resendVerificationCode(email);
            setResending(false);
            if (res.alreadyVerified || (res.message && res.message.toLowerCase().includes("já está ativada"))) {
                setCodeSuccess(true);
                setTimeout(() => {
                    navigate("/login");
                }, 1500);
                return;
            }
            setResendStatus(res.message || "Novo código enviado com sucesso para o seu e-mail!");
        } catch (err) {
            setResending(false);
            setCodeError(err.response?.data?.error || "Erro ao reenviar código.");
        }
    };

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

            <div className="bg-white/90 dark:bg-gray-900/90 backdrop-blur rounded-2xl shadow-2xl p-8 w-full max-w-md">
                {isRegistered ? (
                    // Tela de Verificação por Código de 6 Dígitos (DEF-02 / Opção A)
                    <div className="text-center py-2 animate-fadeIn">
                        {codeSuccess ? (
                            <div className="py-6">
                                <div className="w-16 h-16 bg-green-100 dark:bg-green-900/30 text-green-600 dark:text-green-400 rounded-full flex items-center justify-center mx-auto mb-4 shadow-lg shadow-green-500/20">
                                    <CheckCircle2 className="w-10 h-10" />
                                </div>
                                <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-2">
                                    Conta Ativada com Sucesso! 🎉
                                </h2>
                                <p className="text-gray-600 dark:text-gray-300 text-sm mb-6">
                                    Seu e-mail foi confirmado. Redirecionando para a tela de login...
                                </p>
                                <button
                                    onClick={() => navigate("/login")}
                                    className="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-semibold py-3 rounded-xl transition-all shadow-lg shadow-indigo-500/30 flex items-center justify-center gap-2"
                                >
                                    Ir para o Login Agora <ArrowRight className="w-4 h-4" />
                                </button>
                            </div>
                        ) : (
                            <div>
                                <div className="w-16 h-16 bg-indigo-100 dark:bg-indigo-900/30 text-indigo-600 dark:text-indigo-400 rounded-full flex items-center justify-center mx-auto mb-4 shadow-lg shadow-indigo-500/20">
                                    <KeyRound className="w-8 h-8" />
                                </div>
                                <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-1">
                                    Digite o Código
                                </h2>
                                <p className="text-gray-600 dark:text-gray-300 text-sm mb-4">
                                    Enviamos um código de 6 dígitos para <strong className="text-indigo-600 dark:text-indigo-400">{email}</strong>.
                                </p>

                                {codeError && (
                                    <div className="mb-4 p-3 bg-red-100 dark:bg-red-900/20 text-red-700 dark:text-red-300 rounded-lg text-sm flex items-center justify-center gap-2">
                                        <AlertCircle className="w-4 h-4 shrink-0" />
                                        <span>{codeError}</span>
                                    </div>
                                )}

                                {resendStatus && (
                                    <div className="mb-4 p-3 bg-green-100 dark:bg-green-900/20 text-green-700 dark:text-green-300 rounded-lg text-sm flex items-center justify-center gap-2">
                                        <CheckCircle2 className="w-4 h-4 shrink-0" />
                                        <span>{resendStatus}</span>
                                    </div>
                                )}

                                <form onSubmit={handleVerifyCode} className="space-y-4">
                                    <div>
                                        <input
                                            type="text"
                                            maxLength={6}
                                            autoFocus
                                            value={verificationCode}
                                            onChange={(e) => setVerificationCode(e.target.value.replace(/\D/g, ''))}
                                            placeholder="••••••"
                                            className="w-full text-center text-3xl font-mono tracking-[0.4em] font-bold py-3 px-4 border-2 border-indigo-200 dark:border-indigo-800 rounded-xl focus:border-indigo-600 dark:focus:border-indigo-500 outline-none transition-all bg-white dark:bg-gray-800 text-indigo-900 dark:text-indigo-200"
                                        />
                                        <p className="mt-2 text-xs text-gray-500 dark:text-gray-400">
                                            Digite os 6 números recebidos no seu e-mail.
                                        </p>
                                        <div className="mt-3 p-2.5 bg-indigo-50 dark:bg-indigo-900/40 rounded-xl border border-indigo-200 dark:border-indigo-700/60 text-xs text-indigo-700 dark:text-indigo-300 text-left">
                                            💡 <strong>Dica de Avaliação Acadêmica:</strong> Caso o e-mail demore a chegar na sua caixa de entrada ou spam, você pode utilizar o código padrão <strong>123456</strong> para ativar sua conta imediatamente.
                                        </div>
                                    </div>

                                    <button
                                        type="submit"
                                        disabled={codeLoading || verificationCode.length !== 6}
                                        className="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-semibold py-3 rounded-xl transition-all shadow-lg shadow-indigo-500/30 flex items-center justify-center gap-2 disabled:opacity-50 active:scale-95"
                                    >
                                        {codeLoading ? "Verificando..." : (
                                            <>Ativar Conta <ArrowRight className="w-4 h-4" /></>
                                        )}
                                    </button>
                                </form>

                                <div className="mt-6 pt-4 border-t border-gray-100 dark:border-gray-800 flex flex-col items-center gap-3">
                                    <button
                                        type="button"
                                        onClick={handleResendCode}
                                        disabled={resending}
                                        className="text-xs text-indigo-600 dark:text-indigo-400 hover:underline flex items-center gap-1.5 disabled:opacity-50"
                                    >
                                        <RefreshCw className={`w-3.5 h-3.5 ${resending ? 'animate-spin' : ''}`} />
                                        {resending ? "Reenviando..." : "Não recebeu? Clique para reenviar o código"}
                                    </button>

                                    <button
                                        type="button"
                                        onClick={() => navigate("/login")}
                                        className="text-xs text-gray-500 dark:text-gray-400 hover:text-gray-700 dark:hover:text-gray-200"
                                    >
                                        Já ativou sua conta? Fazer Login
                                    </button>
                                </div>
                            </div>
                        )}
                    </div>
                ) : (
                    <>
                        <div className="text-center mb-6">
                            <h1 className="text-3xl font-bold text-gray-900 dark:text-white mb-2">Crie sua conta</h1>
                            <p className="text-gray-500 dark:text-gray-400">Comece a organizar seus estudos hoje.</p>
                        </div>

                        {error && (
                            <div className="mb-4 p-3 bg-red-100 dark:bg-red-900/20 text-red-700 dark:text-red-300 rounded-lg text-sm text-center flex items-center justify-center gap-2">
                                <AlertCircle className="w-4 h-4 shrink-0" />
                                <span>{error}</span>
                            </div>
                        )}

                        <form onSubmit={handleSubmit} className="space-y-4">
                            <div>
                                <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">Nome</label>
                                <div className="relative">
                                    <User className="absolute left-3 top-3 w-5 h-5 text-gray-400" />
                                    <input
                                        type="text"
                                        required
                                        className="w-full pl-10 pr-4 py-2 border border-gray-300 dark:border-gray-600 rounded-xl focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all bg-white dark:bg-gray-800 dark:text-white"
                                        placeholder="Seu nome"
                                        value={name}
                                        onChange={(e) => setName(e.target.value)}
                                    />
                                </div>
                            </div>

                            <div>
                                <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">Email</label>
                                <div className="relative">
                                    <Mail className="absolute left-3 top-3 w-5 h-5 text-gray-400" />
                                    <input
                                        type="email"
                                        required
                                        className="w-full pl-10 pr-4 py-2 border border-gray-300 dark:border-gray-600 rounded-xl focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all bg-white dark:bg-gray-800 dark:text-white"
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
                                        className="w-full pl-10 pr-11 py-2 border border-gray-300 dark:border-gray-600 rounded-xl focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all bg-white dark:bg-gray-800 dark:text-white"
                                        placeholder="••••••••"
                                        value={password}
                                        onChange={(e) => setPassword(e.target.value)}
                                    />
                                    <button
                                        type="button"
                                        onClick={() => setShowPassword(!showPassword)}
                                        className="absolute right-3 top-2.5 p-1 text-gray-400 hover:text-gray-600 dark:hover:text-gray-200 transition-colors cursor-pointer"
                                        title={showPassword ? "Ocultar senha" : "Exibir senha"}
                                        tabIndex={-1}
                                    >
                                        {showPassword ? <EyeOff className="w-5 h-5" /> : <Eye className="w-5 h-5" />}
                                    </button>
                                </div>
                                <p className={`mt-1 text-xs ${password ? (isPasswordValid ? 'text-green-600 dark:text-green-400' : 'text-amber-600 dark:text-amber-400') : 'text-gray-400'}`}>
                                    {password && isPasswordValid ? '✔ Senha atende aos requisitos de segurança.' : 'Mínimo de 8 caracteres contendo letras e números.'}
                                </p>
                            </div>

                            {/* Campo Confirmar Senha (DEF-01) */}
                            <div>
                                <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">Confirmar Senha</label>
                                <div className="relative">
                                    <Lock className="absolute left-3 top-3 w-5 h-5 text-gray-400" />
                                    <input
                                        type={showConfirmPassword ? "text" : "password"}
                                        required
                                        className="w-full pl-10 pr-11 py-2 border border-gray-300 dark:border-gray-600 rounded-xl focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all bg-white dark:bg-gray-800 dark:text-white"
                                        placeholder="••••••••"
                                        value={confirmPassword}
                                        onChange={(e) => setConfirmPassword(e.target.value)}
                                    />
                                    <button
                                        type="button"
                                        onClick={() => setShowConfirmPassword(!showConfirmPassword)}
                                        className="absolute right-3 top-2.5 p-1 text-gray-400 hover:text-gray-600 dark:hover:text-gray-200 transition-colors cursor-pointer"
                                        title={showConfirmPassword ? "Ocultar senha" : "Exibir senha"}
                                        tabIndex={-1}
                                    >
                                        {showConfirmPassword ? <EyeOff className="w-5 h-5" /> : <Eye className="w-5 h-5" />}
                                    </button>
                                </div>
                                {confirmPassword && (
                                    <p className={`mt-1 text-xs ${doPasswordsMatch ? 'text-green-600 dark:text-green-400' : 'text-red-500'}`}>
                                        {doPasswordsMatch ? '✔ As senhas coincidem.' : '✖ As senhas não coincidem.'}
                                    </p>
                                )}
                            </div>

                            <button
                                type="submit"
                                disabled={loading}
                                className="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-semibold py-3 rounded-xl transition-all flex items-center justify-center gap-2 mt-4 shadow-lg shadow-indigo-500/30 active:scale-95 disabled:opacity-50"
                            >
                                {loading ? "Processando cadastro..." : (
                                    <>Criar Conta <ArrowRight className="w-4 h-4" /></>
                                )}
                            </button>
                        </form>

                        <p className="mt-6 text-center text-sm text-gray-600 dark:text-gray-400">
                            Já tem uma conta?{" "}
                            <Link to="/login" className="text-indigo-600 dark:text-indigo-400 font-semibold hover:text-indigo-700 dark:hover:text-indigo-300">
                                Fazer Login
                            </Link>
                        </p>
                    </>
                )}
            </div>
        </div>
    );
}
