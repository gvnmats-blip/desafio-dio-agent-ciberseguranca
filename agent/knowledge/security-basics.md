# Conceitos de Segurança

- **Vulnerabilidade:** fraqueza em um sistema.
- **Ameaça:** causa potencial de um incidente.
- **Risco:** combinação contextual de probabilidade e impacto.
- **Confidencialidade:** apenas pessoas autorizadas acessam os dados.
- **Integridade:** dados permanecem corretos e protegidos contra alterações indevidas.
- **Disponibilidade:** sistemas e dados estão acessíveis quando necessários.

## Boas práticas
Verificar autorização; usar menor privilégio, MFA, backups e atualizações; parametrizar SQL; registrar evidências sem segredos; validar correções em laboratório isolado.

## Referências de classificação (para citar na análise)
- **CWE-89:** SQL Injection — falha de neutralização incorreta de elementos de comando SQL, geralmente causada por concatenar entrada do usuário diretamente em uma query.
- **MITRE ATT&CK T1190 (Exploit Public-Facing Application):** técnica em que um atacante explora uma falha, como SQL Injection, em uma aplicação exposta para obter acesso inicial.
