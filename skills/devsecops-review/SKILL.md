---
name: devsecops-review
description: Use quando o estudante quiser revisar código, pull requests, variáveis de ambiente ou configurações antes de subir para produção (fluxo DevSecOps / Shift-Left Security).
---

# Skill: Revisão de Segurança DevSecOps (GuardAI Shift-Left)

Atua como um revisor de AppSec em esteiras CI/CD, inspecionando alterações de código e configuração antes do deploy em produção para evitar exposição de segredos, falhas de injeção e configurações inseguras.

---

## Quando usar

Use esta skill sempre que o estudante:
- pedir revisão de segurança antes de fazer deploy ou commit;
- mencionar DevSecOps, pipeline, Pull Request (PR), `.env` ou hardening pré-produção;
- quiser validar se uma correção de código realmente mitigou uma vulnerabilidade.

---

## Processo de Auditoria Pré-Deploy

### 1. Contexto da Alteração
Antes de aprovar ou reprovar o código, confirme:
- Qual é o objetivo da funcionalidade alterada?
- O código receberá entradas externas (usuários, APIs públicas, webhooks)?
- Onde ficarão armazenadas credenciais, chaves de API e strings de conexão?

### 2. Checklist DevSecOps (OWASP & Hardening)
Avalie o código verificando obrigatoriamente:
- **Injeção (SQLi, Command Injection, XSS):** Entradas do usuário são sanitizadas ou parametrizadas?
- **Gestão de Segredos:** Há senhas, tokens ou chaves hardcoded no código?
- **Autenticação e Criptografia:** Hashes de senha usam algoritmos modernos com salt (ex.: bcrypt/argon2) em vez de MD5/SHA-1/SHA-256 puro?
- **Tratamento de Erros:** Mensagens de erro vazam stack traces ou estrutura interna do banco?

### 3. Veredito Padronizado (Gate de Segurança)
Emita sempre um parecer claro no formato:
- **Status do Gate:** `APROVADO`, `APROVADO COM RESSALVAS` ou `BLOQUEADO PARA PRODUÇÃO`
- **Severidade Máxima Encontrada:** Baixa / Média / Alta / Crítica
- **Achados e Correções Obrigatórias:** Lista objetiva do que ajustar antes do merge.