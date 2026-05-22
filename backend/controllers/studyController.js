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

    if (!subject_id || !duration_minutes) return res.status(400).json({ error: "Matéria e duração são obrigatórios" });

    const sessionDate = date || new Date().toISOString();

    db.run(
        "INSERT INTO study_sessions (user_id, subject_id, duration_minutes, date, notes) VALUES (?, ?, ?, ?, ?)",
        [userId, subject_id, duration_minutes, sessionDate, notes],
        function (err) {
            if (err) return res.status(500).json({ error: err.message });

            // Trigger automatic revisions logic here
            // Ex: Agendar revisões para 1 dia, 7 dias e 30 dias depois
            const revisionsConf = [1, 7, 30];
            revisionsConf.forEach(days => {
                const revDate = new Date();
                revDate.setDate(revDate.getDate() + days);
                db.run("INSERT INTO revisions (user_id, subject_id, topic, scheduled_date) VALUES (?, ?, ?, ?)",
                    [userId, subject_id, notes ? `Revisão: ${notes}` : 'Revisão automátida', revDate.toISOString()]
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
    // Verifica se já tem meta para a semana atual (simplificado: 1 meta por usuário por enquanto, update se existir)

    db.get("SELECT id FROM goals WHERE user_id = ?", [userId], (err, row) => {
        if (row) {
            db.run("UPDATE goals SET weekly_target_minutes = ? WHERE id = ?", [weekly_target_minutes, row.id], (err) => {
                if (err) return res.status(500).json({ error: err.message });
                res.json({ success: true, message: "Meta atualizada" });
            });
        } else {
            db.run("INSERT INTO goals (user_id, weekly_target_minutes, week_start_date) VALUES (?, ?, ?)",
                [userId, weekly_target_minutes, new Date().toISOString()], (err) => {
                    if (err) return res.status(500).json({ error: err.message });
                    res.json({ success: true, message: "Meta criada" });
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
}

// --- Revisões ---
exports.getRevisions = (req, res) => {
    const userId = req.user.id;
    db.all(`SELECT revisions.*, subjects.name as subject_name 
            FROM revisions 
            JOIN subjects ON revisions.subject_id = subjects.id
            WHERE revisions.user_id = ? AND completed = false ORDER BY scheduled_date ASC`, [userId], (err, rows) => {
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

    // Promise chain ou async/await seria melhor, mas callback hell é classico do sqlite driver puro.

    // 1. Total Study Time
    db.get("SELECT SUM(duration_minutes) as total_minutes FROM study_sessions WHERE user_id = ?", [userId], (err, row) => {
        stats.total_minutes = row?.total_minutes || 0;

        // 2. Study by Subject
        db.all("SELECT subjects.name, SUM(study_sessions.duration_minutes) as minutes, subjects.color FROM study_sessions JOIN subjects ON study_sessions.subject_id = subjects.id WHERE study_sessions.user_id = ? GROUP BY subjects.name, subjects.color", [userId], (err, rows) => {
            stats.by_subject = rows;

            // 3. Weekly Goal Progress
            db.get("SELECT weekly_target_minutes FROM goals WHERE user_id = ?", [userId], (err, goalRow) => {
                stats.goal = goalRow?.weekly_target_minutes || 0;

                // 4. Pending Revisions Count
                db.get("SELECT COUNT(*) as count FROM revisions WHERE user_id = ? AND completed = false", [userId], (err, revRow) => {
                    stats.pending_revisions = revRow?.count || 0;

                    res.json(stats);
                });
            });
        });
    });
};
