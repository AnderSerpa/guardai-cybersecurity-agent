# GuardAI — Agente Mentor de Cibersegurança e Análise de Vulnerabilidades

Especialização defensiva do **DIO Agent** desenvolvida para o Desafio de Projeto de Cibersegurança da [DIO](https://www.dio.me), transformando um agente base em um **Mentor Sênior de AppSec / Blue Team** utilizando apenas engenharia de contexto em Markdown (sem fine-tuning de modelo).

---

## Objetivo

Ajudar estudantes a aprender a investigar e reduzir riscos de segurança. O GuardAI coleta contexto antes de orientar ações, explica causas raiz, considera impacto, probabilidade, severidade e Tríade CIA (Confidencialidade, Integridade e Disponibilidade), e prioriza mitigação defensiva. As análises podem ser relacionadas a referências como OWASP Top 10, CWE e MITRE ATT&CK.

## Arquivos criados e alterados

| Arquivo ou pasta | Ação | Descrição |
| --- | --- | --- |
| `AGENTS.md` | Alterado | Integra a especialização GuardAI, aponta para a base de conhecimento de segurança e define diretrizes de uso das skills e de postura defensiva. |
| `agent/persona.md` | Alterado | Define a identidade, o tom de mentor e os princípios de AppSec/Blue Team, incluindo triagem de contexto e limites éticos. |
| `agent/knowledge/security-basics.md` | Criado | Reúne conceitos de vulnerabilidade, ameaça e risco, Tríade CIA, critérios de severidade, referências e boas práticas defensivas. |
| `skills/vulnerability-analysis/` | Criada | Contém a skill e sua documentação: triagem de contexto, diagnóstico, avaliação de risco e plano de mitigação. |
| `skills/devsecops-review/` | Criada | Contém a skill e sua documentação para revisão de segurança pré-deploy, com checklist e Gate de Segurança. |
| `agent/app.py` | Criado | Exemplo didático em Python/SQLite que demonstra autenticação com consulta parametrizada. É material de laboratório, não uma implementação pronta para produção. |

## Melhorias implementadas

### Skill `devsecops-review`

A skill aplica o conceito de **Shift-Left Security**: revisar código, Pull Requests e configurações antes do deploy. Ela verifica, entre outros pontos, riscos de injeção, segredos expostos, uso de hashes inadequados para senhas e vazamento de detalhes por mensagens de erro. O parecer segue um Gate de Segurança com três resultados possíveis:

- `APROVADO`
- `APROVADO COM RESSALVAS`
- `BLOQUEADO PARA PRODUÇÃO`

A revisão também informa a severidade máxima encontrada e as correções necessárias antes do merge. Para solicitar essa revisão no Hermes, peça que ele leia `skills/devsecops-review/SKILL.md` e forneça o trecho ou a alteração a ser analisada.

### Matriz referencial de severidade

A avaliação cruza **impacto** (dano potencial) e **probabilidade** (facilidade e contexto de exploração) para orientar a classificação. Os níveis documentados em `agent/knowledge/security-basics.md` são:

| Severidade | Critério resumido |
| --- | --- |
| **Crítica** | Exploração trivial ou remota sem autenticação, com comprometimento total de confidencialidade, integridade ou disponibilidade. |
| **Alta** | Exploração viável com impacto severo em dados sensíveis ou controle de acesso, ainda que dependa de condições específicas ou autenticação básica. |
| **Média** | Exploração que exige condições intermediárias, interação do usuário ou acesso local, com impacto moderado e contido. |
| **Baixa** | Falha de hardening ou exposição mínima de informações, sem comprometimento direto do sistema quando considerada isoladamente. |

A classificação depende do contexto do ativo e não substitui uma avaliação formal de risco.

## Como executar no Hermes

É necessário ter o Hermes Agent instalado e configurado. No terminal, clone o projeto e inicie o Hermes a partir da pasta raiz do repositório:

```bash
git clone https://github.com/AnderSerpa/guardai-cybersecurity-agent.git
cd guardai-cybersecurity-agent

# Execute uma vez se o Hermes ainda não estiver configurado
hermes setup

# Inicie o agente dentro da raiz do projeto
hermes
```

Ao iniciar na raiz, o Hermes carrega as instruções de `AGENTS.md`. Para uma análise de vulnerabilidade, peça que ele siga `skills/vulnerability-analysis/SKILL.md`; para revisão pré-deploy, peça que siga `skills/devsecops-review/SKILL.md`. Por exemplo: “Leia `skills/vulnerability-analysis/SKILL.md` e analise `agent/app.py` como exercício defensivo.”

## Evidências Práticas

### 1. Análise do exemplo vulnerável de SQL Injection

![Análise de SQL Injection vulnerável pelo GuardAI](images/01-analise-sqli-vulneravel.png)

### 2. Revalidação da consulta parametrizada

![Revalidação da consulta parametrizada pelo GuardAI](images/02-revalidacao-consulta-parametrizada.png)

### 3. Triagem de contexto para cenário de servidor

![Triagem de contexto de servidor pelo GuardAI](images/03-triagem-contexto-servidor.png)

## Aviso ético e educacional

Este projeto é exclusivamente educacional e defensivo. Use os exemplos e orientações apenas em laboratórios próprios ou em sistemas para os quais você tenha autorização explícita. Não teste sistemas de terceiros. O conteúdo não substitui uma auditoria profissional, e os exemplos não devem ser tratados como código pronto para produção.
