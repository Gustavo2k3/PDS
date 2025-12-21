const jwt = require("jsonwebtoken");
const SECRET_KEY = "mysecretkey"; // Em produção deve ser variável de ambiente

module.exports = (req, res, next) => {
    const token = req.headers["authorization"];
    if (!token) return res.status(403).json({ error: "Token não fornecido" });

    jwt.verify(token.split(" ")[1], SECRET_KEY, (err, decoded) => {
        if (err) return res.status(401).json({ error: "Token inválido" });
        req.user = decoded; // { id, email }
        next();
    });
};
