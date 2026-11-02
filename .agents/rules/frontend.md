# Regras de Desenvolvimento: Frontend (React & Tailwind CSS)

1. **Arquitetura de Componentes:**
   - Componentes funcionais com Hooks (`useState`, `useEffect`, `useMemo`, `useCallback`).
   - Manter componentes desacoplados, com responsabilidade única e propriedades tipadas/documentadas.
   - Centralizar chamadas de API em serviços ou funções utilitárias reutilizáveis.

2. **Acessibilidade e Feedback Visual:**
   - Formulários devem conter mensagens visuais de erro de fácil compreensão para o usuário.
   - Campos com restrição de tamanho devem conter o atributo `maxLength` e, preferencialmente, indicador visual de caracteres restantes.
   - Botões de envio devem exibir estado de carregamento (*loading state*) e desabilitar durante a requisição para evitar submissões duplicadas.

3. **Layout e Responsividade:**
   - Usar utilitários Tailwind para garantir flexibilidade em diferentes resoluções.
   - Textos longos em cards ou tabelas devem sempre utilizar `truncate` ou `break-words` para impedir que quebrem o alinhamento de botões de ação (editar, excluir).

