const nodemailer = require('nodemailer');

const transporter = nodemailer.createTransport({
    service: 'gmail',
    auth: {
        user: process.env.EMAIL_USER, // user email from env
        pass: process.env.EMAIL_PASS, // app password from env
    },
});

exports.sendResetEmail = async (toEmail, token) => {
    const resetLink = `http://localhost:5173/reset-password?token=${token}`;

    const mailOptions = {
        from: `"StudyTrack Support" <${process.env.EMAIL_USER}>`,
        to: toEmail,
        subject: 'Recuperação de Senha - StudyTrack',
        html: `
      <div style="font-family: Arial, sans-serif; color: #333;">
        <h2>Recuperação de Senha</h2>
        <p>Você solicitou a recuperação de senha para sua conta no StudyTrack.</p>
        <p>Clique no botão abaixo para redefinir sua senha:</p>
        <a href="${resetLink}" style="background-color: #4F46E5; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; display: inline-block;">Redefinir Senha</a>
        <p>Link válido por 1 hora.</p>
        <p>Ou copie e cole o link: ${resetLink}</p>
        <hr/>
        <p style="font-size: 12px; color: #777;">Se você não solicitou isso, ignore este email.</p>
      </div>
    `,
    };

    try {
        if (!process.env.EMAIL_USER || !process.env.EMAIL_PASS) {
            console.log("⚠️ EMAIL_USER ou EMAIL_PASS não configurados. Email não enviado.");
            console.log(`🔗 Link de recuperação (Simulação): ${resetLink}`);
            return;
        }
        await transporter.sendMail(mailOptions);
        console.log(`📧 Email de recuperação enviado para ${toEmail}`);
    } catch (error) {
        console.error("❌ Erro ao enviar email:", error);
        throw error;
    }
};
