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

exports.sendActivationEmail = async (toEmail, token) => {
    const activationLink = `http://localhost:5173/activate?token=${token}`;

    const mailOptions = {
        from: `"StudyTrack Support" <${process.env.EMAIL_USER}>`,
        to: toEmail,
        subject: 'Confirme seu cadastro - StudyTrack',
        html: `
      <div style="font-family: Arial, sans-serif; color: #333; max-width: 600px; margin: 0 auto; padding: 20px; border: 1px solid #e0e0e0; border-radius: 8px;">
        <h2 style="color: #4F46E5;">Bem-vindo ao StudyTrack! 🎓</h2>
        <p>Obrigado por se cadastrar. Para ativar sua conta e começar a gerenciar seus estudos, clique no botão abaixo:</p>
        <p style="text-align: center; margin: 30px 0;">
          <a href="${activationLink}" style="background-color: #4F46E5; color: white; padding: 12px 24px; text-decoration: none; border-radius: 6px; font-weight: bold; display: inline-block;">Ativar Minha Conta</a>
        </p>
        <p>Se o botão não funcionar, copie e cole o link a seguir no seu navegador:</p>
        <p style="word-break: break-all; color: #6366F1;">${activationLink}</p>
        <hr style="border: none; border-top: 1px solid #eee; margin: 20px 0;" />
        <p style="font-size: 12px; color: #888;">Se você não criou uma conta no StudyTrack, por favor ignore esta mensagem.</p>
      </div>
    `,
    };

    try {
        if (!process.env.EMAIL_USER || !process.env.EMAIL_PASS) {
            console.log("⚠️ EMAIL_USER ou EMAIL_PASS não configurados. Email não enviado.");
            console.log(`🔗 Link de ativação (Simulação): ${activationLink}`);
            return;
        }
        await transporter.sendMail(mailOptions);
        console.log(`📧 Email de ativação enviado para ${toEmail}`);
    } catch (error) {
        console.error("❌ Erro ao enviar email de ativação:", error);
        // Não derruba a requisição em ambiente de teste/desenvolvimento
    }
};
