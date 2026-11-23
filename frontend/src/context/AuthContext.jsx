import React, { createContext, useState, useEffect, useContext } from 'react';
import { loginUser, registerUser } from '../api/api';

const AuthContext = createContext();

export function AuthProvider({ children }) {
    const [user, setUser] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const storedUser = localStorage.getItem('user');
        if (storedUser) {
            setUser(JSON.parse(storedUser));
        }
        setLoading(false);
    }, []);

    const login = async (email, password) => {
        try {
            const data = await loginUser({ email, password });
            setUser(data);
            localStorage.setItem('user', JSON.stringify(data));
            return { success: true };
        } catch (error) {
            const errorMsg = error.response?.data?.error || error.response?.data?.message || 'E-mail ou senha incorretos.';
            const retryAfter = error.response?.data?.retryAfter || (error.response?.status === 429 ? 60 : 0);
            const needsActivation = Boolean(
                error.response?.data?.needsActivation ||
                error.response?.status === 403 ||
                errorMsg.toLowerCase().includes('conta não ativada')
            );
            return { success: false, error: errorMsg, retryAfter, needsActivation };
        }
    };

    const register = async (name, email, password) => {
        try {
            const data = await registerUser({ name, email, password });
            // Cadastro criado com sucesso, pendente de confirmação por e-mail (DEF-02)
            return { success: true, message: data.message };
        } catch (error) {
            const errorMsg = error.response?.data?.error || error.response?.data?.message || 'Erro ao registrar conta';
            return { success: false, error: errorMsg };
        }
    };

    const logout = () => {
        setUser(null);
        localStorage.removeItem('user');
    };

    return (
        <AuthContext.Provider value={{ user, login, register, logout, loading }}>
            {children}
        </AuthContext.Provider>
    );
}

export function useAuth() {
    return useContext(AuthContext);
}
