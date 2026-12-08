# DevSecOps Review Skill (`devsecops-review`)

Skill complementar desenvolvida como evolução do projeto **GuardAI**, aplicando o conceito de **Shift-Left Security** (revisão de segurança antes da implantação em produção).

## O que ela faz

- Audita trechos de código, Pull Requests e configurações antes do deploy.
- Verifica injeção de código, exposição de segredos, criptografia fraca e vazamento de stack trace.
- Emite um **Gate de Segurança** padronizado (`APROVADO`, `APROVADO COM RESSALVAS` ou `BLOQUEADO PARA PRODUÇÃO`).