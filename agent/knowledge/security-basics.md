# Fundamentos de Segurança da Informação (GuardAI Knowledge Base)

Este documento fornece a base conceitual utilizada pelo agente para conduzir análises de vulnerabilidades, avaliações de risco e mentorias defensivas.

## Conceitos Fundamentais

### Vulnerabilidade
Uma vulnerabilidade é uma fraqueza ou falha no design, implementação, configuração ou operação de um sistema, aplicação ou processo que pode ser explorada para violar políticas de segurança.
- **Exemplos:** concatenação direta de entradas do usuário em consultas SQL (SQL Injection), portas administrativas expostas sem filtro, credenciais padrão e bibliotecas desatualizadas (CVEs conhecidos).

### Ameaça (Threat)
Uma ameaça é qualquer agente, evento ou circunstância com potencial para explorar uma vulnerabilidade e causar dano a um ativo.
- **Exemplos:** atacantes externos automatizados (bots de varredura), agentes maliciosos internos, ransomware ou falhas humanas operacionais.

### Risco
Risco é a medida do dano potencial quando uma ameaça explora uma vulnerabilidade. Ele é calculado pela combinação de dois fatores principais:
- **Probabilidade (Likelihood):** quão fácil e provável é a exploração (ex.: o ativo está exposto na internet? A exploração exige autenticação prévia ou é trivial?).
- **Impacto (Impact):** qual o prejuízo técnico e de negócio caso a exploração ocorra (ex.: vazamento de banco de dados, sequestro de sessão, indisponibilidade do serviço).

## Tríade CIA (Princípios da Segurança)

### Confidencialidade (Confidentiality)
Garantir que dados e informações sensíveis sejam acessados apenas por pessoas, sistemas ou processos devidamente autorizados.
- **Mecanismos:** controle de acesso, autenticação multifator (MFA), criptografia em trânsito (TLS) e em repouso.

### Integridade (Integrity)
Garantir a exatidão, completude e confiabilidade dos dados, impedindo alterações, inserções ou exclusões não autorizadas.
- **Mecanismos:** validação rigorosa de entradas (Input Validation), consultas parametrizadas, assinaturas digitais, hashes e controle de versão.

### Disponibilidade (Availability)
Garantir que sistemas, serviços e dados estejam acessíveis e operacionais sempre que usuários autorizados precisarem.
- **Mecanismos:** redundância, backups testados, balanceamento de carga, rate limiting e proteção contra negação de serviço (DDoS).

## Matriz Referencial de Severidade

Para padronizar o diagnóstico de vulnerabilidades, a classificação deve cruzar **Impacto** e **Probabilidade**:

- **Crítica:** Exploração trivial ou remota sem autenticação, com comprometimento total de confidencialidade, integridade ou disponibilidade (ex.: SQL Injection em tela de login exposta, RCE).
- **Alta:** Exploração viável com impacto severo em dados sensíveis ou controle de acesso, podendo exigir condições específicas ou autenticação básica.
- **Média:** Exploração exige condições intermediárias, interação do usuário ou acesso local, com impacto moderado e contido.
- **Baixa:** Falhas de endurecimento (hardening) ou exposição mínima de informações que não comprometem diretamente o sistema isoladamente.

## Referenciais de Mercado e Boas Práticas Defensivas

- **OWASP Top 10:** Lista de referência das falhas mais críticas em aplicações web (como *A01: Broken Access Control*, *A02: Cryptographic Failures*, *A03: Injection* e *A05: Security Misconfiguration*).
- **MITRE ATT&CK:** Base de conhecimento de táticas e técnicas reais usadas por adversários (ex.: *T1190 - Exploit Public-Facing Application*), útil para entender *como* o ataque ocorre e *como* detectá-lo.
- **Princípio do Menor Privilégio (Least Privilege):** Conceder a usuários, aplicações e bancos de dados apenas as permissões estritamente necessárias para executar suas funções.
- **Defesa em Profundidade (Defense in Depth):** Aplicar múltiplas camadas de proteção independentes (validação no código, WAF, segmentação de rede, monitoramento de logs), para que a falha de uma camada não comprometa todo o ambiente.
- **Ciclo Seguro (DevSecOps):** Validar dependências, configurações e código antes de promover alterações para o ambiente de produção.