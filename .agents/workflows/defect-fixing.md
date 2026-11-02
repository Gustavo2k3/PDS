# Workflow: Resolução de Defeito (Bugfix Runbook)

Este fluxo padronizado deve ser seguido ao corrigir qualquer defeito formal reportado no PDS:

```mermaid
flowchart TD
    A[Identificar Defeito: DEF-ID] --> B[Reproduzir a Falha Localmente]
    B --> C[Escrever Teste de Falha - TDD Red]
    C --> D[Implementar Correção Mínima - Green]
    D --> E[Executar Suíte de Testes]
    E --> F{Passou em todos os testes?}
    F -- Não --> D
    F -- Sim --> G[Validar na Interface / API]
    G --> H[Coletar Evidência Visual / Log]
    H --> I[Git Commit Semântico fix: DEF-ID]
```

### Passos Detalhados:
1. **Identificação:** Ler o título, passos de reprodução e requisitos violados no relatório da bateria.
2. **Reprodução:** Testar o cenário na API ou interface local para confirmar o comportamento inadequado.
3. **TDD:** Adicionar o caso de teste específico no backend ou frontend esperando o comportamento correto.
4. **Implementação:** Alterar o código para atender ao teste sem introduzir regressões.
5. **Verificação:** Rodar a verificação e registrar a evidência de sucesso.
6. **Commit:** `git commit -m "fix(auth): implementa politica de senha minima de 8 caracteres (DEF-01)"`.

