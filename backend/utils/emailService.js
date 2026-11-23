const path = require('path');
require('dotenv').config({ path: path.resolve(__dirname, '../.env') });
const nodemailer = require('nodemailer');

const EMAIL_USER = process.env.EMAIL_USER || 'studytrack121@gmail.com';
const EMAIL_PASS = process.env.EMAIL_PASS || 'cgepaxrgrwjipsdl';

const transporter = nodemailer.createTransport({
    host: 'smtp.gmail.com',
    port: 587,
    secure: false,
    requireTLS: true,
    family: 4,
    connectionTimeout: 10000,
    greetingTimeout: 10000,
    socketTimeout: 15000,
    auth: {
        user: EMAIL_USER,
        pass: EMAIL_PASS,
    },
    tls: {
        rejectUnauthorized: false
    }
});

const getFrontendBase = () => {
    return process.env.FRONTEND_URL || (process.env.NODE_ENV === 'production' ? 'https://studytrack-pds.vercel.app' : 'http://localhost:5173');
};

exports.sendResetEmail = async (toEmail, token) => {
    const resetLink = `${getFrontendBase()}/reset-password?token=${token}`;

    const mailOptions = {
        from: `"StudyTrack Support" <${EMAIL_USER}>`,
        to: toEmail,
        subject: 'Recuperação de Senha - StudyTrack',
        html: `
      <div style="font-family: Arial, sans-serif; color: #333; max-width: 600px; margin: 0 auto; padding: 20px; border: 1px solid #e0e0e0; border-radius: 8px;">
        <h2 style="color: #4F46E5;">Recuperação de Senha 🔐</h2>
        <p>Você solicitou a recuperação de senha para sua conta no StudyTrack.</p>
        <p>Clique no botão abaixo para redefinir sua senha:</p>
        <p style="text-align: center; margin: 25px 0;">
          <a href="${resetLink}" style="background-color: #4F46E5; color: white; padding: 12px 24px; text-decoration: none; border-radius: 6px; font-weight: bold; display: inline-block;">Redefinir Senha</a>
        </p>
        <p style="font-size: 13px; color: #666;">Link válido por 1 hora.</p>
        <hr style="border: none; border-top: 1px solid #eee; margin: 20px 0;" />
        <p style="font-size: 12px; color: #888;">Se você não solicitou isso, ignore este email.</p>
      </div>
    `,
    };

    try {
        if (!EMAIL_USER || !EMAIL_PASS) {
            console.log("⚠️ EMAIL_USER ou EMAIL_PASS não configurados. Email não enviado.");
            console.log(`🔗 Link de recuperação (Simulação): ${resetLink}`);
            return { sent: false };
        }
        await transporter.sendMail(mailOptions);
        console.log(`📧 Email de recuperação enviado para ${toEmail}`);
        return { sent: true };
    } catch (error) {
        console.error("❌ Erro ao enviar email:", error.message);
        throw error;
    }
};

exports.sendActivationEmail = async (toEmail, code) => {
    const activationLink = `${getFrontendBase()}/activate?token=${code}`;

    const mailOptions = {
        from: `"StudyTrack Support" <${EMAIL_USER}>`,
        to: toEmail,
        subject: `${code} é o seu código de confirmação - StudyTrack`,
        html: `
      <div style="font-family: Arial, sans-serif; color: #333; max-width: 600px; margin: 0 auto; padding: 24px; border: 1px solid #e5e7eb; border-radius: 12px; background-color: #ffffff;">
        <div style="text-align: center; margin-bottom: 24px;">
          <h2 style="color: #4F46E5; margin: 0; font-size: 24px;">StudyTrack 🎓</h2>
          <p style="color: #6b7280; font-size: 14px; margin-top: 4px;">Organize seus estudos e alcance suas metas</p>
        </div>

        <p style="font-size: 16px; color: #1f2937;">Olá!</p>
        <p style="font-size: 15px; color: #4b5563; line-height: 1.5;">
          Obrigado por criar sua conta no <strong>StudyTrack</strong>. Use o código de 6 dígitos abaixo para ativar seu acesso:
        </p>

        <div style="background-color: #f3f4f6; padding: 20px; border-radius: 12px; text-align: center; margin: 25px 0; border: 1px dashed #c7d2fe;">
          <p style="margin: 0 0 8px 0; color: #6b7280; font-size: 12px; text-transform: uppercase; letter-spacing: 1px; font-weight: 600;">Código de Ativação</p>
          <div style="font-size: 38px; font-weight: 800; letter-spacing: 10px; color: #4338ca; font-family: monospace;">
            ${code}
          </div>
          <p style="margin: 8px 0 0 0; color: #9ca3af; font-size: 12px;">Basta digitar este código na tela de cadastro do aplicativo</p>
        </div>

        <div style="text-align: center; margin: 30px 0 20px 0;">
          <p style="font-size: 13px; color: #6b7280; margin-bottom: 10px;">Ou se preferir ativar com 1 clique:</p>
          <a href="${activationLink}" style="background-color: #4F46E5; color: white; padding: 12px 24px; text-decoration: none; border-radius: 6px; font-weight: bold; font-size: 14px; display: inline-block;">Ativar Minha Conta Diretamente</a>
        </div>

        <hr style="border: none; border-top: 1px solid #f3f4f6; margin: 24px 0;" />
        <p style="font-size: 12px; color: #9ca3af; text-align: center; margin: 0;">
          Se você não solicitou este cadastro, pode desconsiderar esta mensagem com segurança.
        </p>
      </div>
    `,
    };

    try {
        if (!EMAIL_USER || !EMAIL_PASS) {
            console.log("⚠️ EMAIL_USER ou EMAIL_PASS não configurados. Email não enviado.");
            console.log(`🔢 Código de ativação (Simulação): ${code}`);
            console.log(`🔗 Link de ativação (Simulação): ${activationLink}`);
            return { sent: false };
        }
        await transporter.sendMail(mailOptions);
        console.log(`📧 Email de ativação enviado para ${toEmail}`);
        return { sent: true };
    } catch (error) {
        console.error("❌ Erro ao enviar email de ativação:", error.message);
        return { sent: false, error: error.message };
    }
};
