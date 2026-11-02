# Regras de Desenvolvimento: Backend (Node.js & Express)

1. **Estrutura Modular (MVC):**
   - Rotas em `backend/routes/`.
   - Lógica de negócio e validações em `backend/controllers/`.
   - Conexão e queries com o banco de dados em `backend/db/`.
   - Middlewares de autorização e logging em `backend/middleware/`.

2. **Tratamento de Erros e Respostas HTTP:**
   - Sempre retornar códigos de status HTTP semânticos:
     - `200 OK` / `201 Created` para operações bem-sucedidas.
     - `400 Bad Request` para erros de validação de dados de entrada com mensagem clara (`{ error: "Mensagem descritiva" }`).
     - `401 Unauthorized` para ausência de token JWT válido.
     - `403 Forbidden` quando o usuário não tiver permissão para o recurso solicitado.
     - `404 Not Found` para entidades inexistentes.
     - `500 Internal Server Error` devidamente tratado em bloco `try/catch` para não derrubar a aplicação.

3. **Validação de Entrada:**
   - Todo endpoint de escrita (`POST`, `PUT`, `PATCH`) deve validar os parâmetros recebidos no `req.body` antes de executar qualquer query no banco de dados.
   - Tratar strings com `.trim()` para evitar espaços em branco acidentais.

