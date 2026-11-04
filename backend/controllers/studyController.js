const db = require('../db/db');

// --- Sessões de Estudo ---
exports.startSession = (req, res) => {
    // Pode ser usado se quisermos criar uma sessão "em andamento", mas vamos focar em registrar sessões concluídas por enquanto.
    // Ou registrar apenas o log final.
    // Vamos fazer log final simples.
};

exports.logSession = (req, res) => {
    const { subject_id, duration_minutes, notes, date } = req.body;
    const userId = req.user.id;

    if (!subject_id || duration_minutes === undefined || duration_minutes === null) {
        return res.status(400).json({ error: "Matéria e duração são obrigatórios" });
    }

    const durationNum = parseInt(duration_minutes);
    // RN-004: Tempo Mínimo de Registro (sessões < 1 min são descartadas e não geram histórico nem revisões)
    if (isNaN(durationNum) || durationNum < 1) {
        return res.status(400).json({ error: "Sessões com duração inferior a 1 minuto são desconsideradas (RN-004)." });
    }

    // DF07: Teto Máximo de Duração (sessões manuais não podem exceder 24 horas / 1440 minutos)
    if (durationNum > 1440) {
        return res.status(400).json({ error: "A duração da sessão não pode exceder 24 horas (1440 minutos)." });
    }

    const sessionDate = date || new Date().toISOString();

    db.run(
        "INSERT INTO study_sessions (user_id, subject_id, duration_minutes, date, notes) VALUES (?, ?, ?, ?, ?)",
        [userId, subject_id, durationNum, sessionDate, notes],
        function (err) {
            if (err) return res.status(500).json({ error: err.message });

            // Trigger automatic revisions logic here (RF-006: 1, 7 e 30 dias depois)
            const revisionsConf = [1, 7, 30];
            revisionsConf.forEach(days => {
                const revDate = new Date();
                revDate.setDate(revDate.getDate() + days);
                db.run("INSERT INTO revisions (user_id, subject_id, topic, scheduled_date) VALUES (?, ?, ?, ?)",
                    [userId, subject_id, notes ? `Revisão: ${notes}` : 'Revisão automática', revDate.toISOString()]
                );
            });

            res.status(201).json({ id: this.lastID, message: "Sessão registrada e revisões agendadas!" });
        }
    );
};

exports.getSessions = (req, res) => {
    const userId = req.user.id;
    db.all(`SELECT study_sessions.*, subjects.name as subject_name, subjects.color as subject_color
            FROM study_sessions 
            JOIN subjects ON study_sessions.subject_id = subjects.id
            WHERE study_sessions.user_id = ? ORDER BY date DESC`, [userId], (err, rows) => {
        if (err) return res.status(500).json({ error: err.message });
        res.json(rows);
    });
};

// --- Metas ---
exports.setGoal = (req, res) => {
    const { weekly_target_minutes } = req.body;
    const userId = req.user.id;

    if (weekly_target_minutes === undefined || weekly_target_minutes === null) {
        return res.status(400).json({ error: "Meta semanal é obrigatória." });
    }

    const targetMinutes = parseInt(weekly_target_minutes);
    if (isNaN(targetMinutes) || targetMinutes < 0) {
        return res.status(400).json({ error: "A meta semanal não pode ser negativa." });
    }

    // DF06: Uma semana possui no máximo 168 horas = 10.080 minutos
    if (targetMinutes > 10080) {
        return res.status(400).json({ error: "A meta semanal não pode exceder 168 horas (10.080 minutos), que é o limite de horas de uma semana." });
    }

    db.get("SELECT id FROM goals WHERE user_id = ?", [userId], (err, row) => {
        if (err) return res.status(500).json({ error: err.message });
        if (row) {
            db.run("UPDATE goals SET weekly_target_minutes = ? WHERE id = ?", [targetMinutes, row.id], (err) => {
                if (err) return res.status(500).json({ error: err.message });
                res.json({ success: true, message: "Meta atualizada", weekly_target_minutes: targetMinutes });
            });
        } else {
            db.run("INSERT INTO goals (user_id, weekly_target_minutes, week_start_date) VALUES (?, ?, ?)",
                [userId, targetMinutes, new Date().toISOString()], (err) => {
                    if (err) return res.status(500).json({ error: err.message });
                    res.json({ success: true, message: "Meta criada", weekly_target_minutes: targetMinutes });
                });
        }
    });
};

exports.getGoal = (req, res) => {
    const userId = req.user.id;
    db.get("SELECT * FROM goals WHERE user_id = ?", [userId], (err, row) => {
        if (err) return res.status(500).json({ error: err.message });
        res.json(row || { weekly_target_minutes: 0 });
    });
};

// --- Revisões ---
exports.getRevisions = (req, res) => {
    const userId = req.user.id;
    // RF-007: Apresentar apenas revisões agendadas que estejam pendentes para a data atual ou anteriores (atrasadas)
    const todayEnd = new Date();
    todayEnd.setHours(23, 59, 59, 999);
    const todayIso = todayEnd.toISOString();

    db.all(`SELECT revisions.*, subjects.name as subject_name 
            FROM revisions 
            JOIN subjects ON revisions.subject_id = subjects.id
            WHERE revisions.user_id = ? 
              AND revisions.completed = false 
              AND revisions.scheduled_date <= ?
            ORDER BY revisions.scheduled_date ASC`, [userId, todayIso], (err, rows) => {
        if (err) return res.status(500).json({ error: err.message });
        res.json(rows);
    });
};

exports.completeRevision = (req, res) => {
    const { id } = req.params; // Revision ID
    const userId = req.user.id;
    db.run("UPDATE revisions SET completed = true WHERE id = ? AND user_id = ?", [id, userId], (err) => {
        if (err) return res.status(500).json({ error: err.message });
        res.json({ success: true });
    });
};

// --- Dashboard Stats ---
exports.getDashboardStats = (req, res) => {
    const userId = req.user.id;
    const stats = {};

    const todayEnd = new Date();
    todayEnd.setHours(23, 59, 59, 999);
    const todayIso = todayEnd.toISOString();

    // Início da semana atual (segunda-feira 00:00:00 da semana corrente)
    const now = new Date();
    const dayOfWeek = now.getDay(); // 0 = Domingo, 1 = Segunda, ..., 6 = Sábado
    const diffToMonday = dayOfWeek === 0 ? -6 : 1 - dayOfWeek;
    const monday = new Date(now);
    monday.setDate(now.getDate() + diffToMonday);
    monday.setHours(0, 0, 0, 0);
    const startOfWeekIso = monday.toISOString();

    // 1. Total Lifetime Study Time
    db.get("SELECT SUM(duration_minutes) as total_minutes FROM study_sessions WHERE user_id = ?", [userId], (err, row) => {
        stats.total_minutes = row?.total_minutes ? Number(row.total_minutes) : 0;

        // 2. Study in Current Week (DF06 / RF-008: apenas sessões da semana corrente)
        db.get("SELECT SUM(duration_minutes) as weekly_minutes FROM study_sessions WHERE user_id = ? AND date >= ?", [userId, startOfWeekIso], (err, weekRow) => {
            stats.weekly_minutes = weekRow ? Number(weekRow.weekly_minutes ?? weekRow.weeklyminutes ?? 0) : 0;

            // 3. Study by Subject (para o gráfico e relatório)
            db.all("SELECT subjects.name, SUM(study_sessions.duration_minutes) as minutes, subjects.color FROM study_sessions JOIN subjects ON study_sessions.subject_id = subjects.id WHERE study_sessions.user_id = ? GROUP BY subjects.name, subjects.color", [userId], (err, rows) => {
                stats.by_subject = (rows || []).map(r => ({ ...r, minutes: Number(r.minutes) }));

                // 4. Weekly Goal Progress
                db.get("SELECT weekly_target_minutes FROM goals WHERE user_id = ?", [userId], (err, goalRow) => {
                    stats.goal = goalRow?.weekly_target_minutes ? Number(goalRow.weekly_target_minutes) : 0;

                    // 5. Pending Revisions Count (apenas com data <= hoje, conforme RF-007 / DEF-02)
                    db.get("SELECT COUNT(*) as count FROM revisions WHERE user_id = ? AND completed = false AND scheduled_date <= ?", [userId, todayIso], (err, revRow) => {
                        stats.pending_revisions = revRow ? Number(revRow.count ?? revRow.COUNT ?? 0) : 0;

                        // 6. Active Subjects Count (contagem real de matérias ativas não arquivadas, conforme RF-008)
                        db.get("SELECT COUNT(*) as count FROM subjects WHERE user_id = ? AND is_archived = 0", [userId], (err, subRow) => {
                            stats.active_subjects = subRow ? Number(subRow.count ?? subRow.COUNT ?? 0) : 0;

                            res.json(stats);
                        });
                    });
                });
            });
        });
    });
};
