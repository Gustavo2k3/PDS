# Regras de Segurança e Autenticação (StudyTrack)

1. **Política de Senhas Fortes:**
   - Senhas devem ter comprimento mínimo de 8 caracteres.
   - Devem conter pelo menos uma letra maiúscula, uma letra minúscula e um número.
   - Senhas sequenciais ou triviais (`123456`, `password`, `12345678`) devem ser expressamente rejeitadas no backend e no frontend.
   - O armazenamento no banco de dados deve utilizar exclusivamente hash com `bcrypt` (mínimo de 10 rounds de salt). Nunca armazenar senhas em texto puro.

2. **Integridade de E-mail:**
   - O campo de e-mail deve ser validado via expressão regular (RFC 5322 compliance simplificado).
   - Aplicar normalização de e-mail (`trim()` e `toLowerCase()`) antes da persistência ou verificação de duplicidade.

3. **Proteção de Rotas com JWT:**
   - Tokens JWT devem ter tempo de expiração definido (ex: 24 horas).
   - O segredo JWT (`JWT_SECRET`) deve ser lido via variáveis de ambiente (`.env`) e nunca fixado diretamente no código (*hardcoded*).

