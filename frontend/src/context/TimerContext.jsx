import { createContext, useContext, useState, useEffect, useRef } from "react";

const TimerContext = createContext();

export function TimerProvider({ children }) {
    const [seconds, setSeconds] = useState(0);
    const [isTimerRunning, setIsTimerRunning] = useState(false);
    const timerRef = useRef(null);

    useEffect(() => {
        if (isTimerRunning) {
            timerRef.current = setInterval(() => {
                setSeconds(s => s + 1);
            }, 1000);
        } else {
            clearInterval(timerRef.current);
        }

        return () => clearInterval(timerRef.current);
    }, [isTimerRunning]);

    const toggleTimer = () => {
        setIsTimerRunning(prev => !prev);
    };

    const resetTimer = () => {
        setIsTimerRunning(false);
        setSeconds(0);
    };

    const stopTimer = () => {
        setIsTimerRunning(false);
    }

    return (
        <TimerContext.Provider value={{ seconds, isTimerRunning, toggleTimer, resetTimer, stopTimer }}>
            {children}
        </TimerContext.Provider>
    );
}

export function useTimer() {
    return useContext(TimerContext);
}
