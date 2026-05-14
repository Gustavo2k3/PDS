import { createContext, useContext, useState, useEffect, useRef } from "react";

const TimerContext = createContext();

export function TimerProvider({ children }) {
    const [seconds, setSeconds] = useState(0);
    const [isTimerRunning, setIsTimerRunning] = useState(false);
    const [isCountdown, setIsCountdown] = useState(false);
    const [linkedTask, setLinkedTask] = useState(null);
    const timerRef = useRef(null);

    useEffect(() => {
        if (isTimerRunning) {
            timerRef.current = setInterval(() => {
                setSeconds(s => {
                    if (isCountdown) {
                        if (s <= 1) {
                            setIsTimerRunning(false);
                            return 0; // stop at 0
                        }
                        return s - 1;
                    }
                    return s + 1;
                });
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
        setIsCountdown(false);
        setLinkedTask(null);
    };

    const stopTimer = () => {
        setIsTimerRunning(false);
    };

    const startTimerForTask = (task) => {
        setLinkedTask(task);
        if (task.estimated_hours) {
            setSeconds(Math.floor(parseFloat(task.estimated_hours) * 3600));
            setIsCountdown(true);
        } else {
            setSeconds(0);
            setIsCountdown(false);
        }
        setIsTimerRunning(true);
    };

    return (
        <TimerContext.Provider value={{ seconds, isTimerRunning, isCountdown, linkedTask, toggleTimer, resetTimer, stopTimer, startTimerForTask }}>
            {children}
        </TimerContext.Provider>
    );
}

export function useTimer() {
    return useContext(TimerContext);
}
