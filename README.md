# DIO Agent — Especialização em Cibersegurança

Este repositório contém o DIO Agent, um agente de IA para acompanhamento de estudos na [DIO](https://dio.me), com uma especialização em segurança da informação adicionada como parte de um desafio educacional.

---

## Objetivo

Estender o DIO Agent com a capacidade de atuar como mentor de cibersegurança: analisar vulnerabilidades, avaliar riscos, orientar correções e validar mitigações, seguindo a arquitetura já estabelecida pelo repositório original.

---

## Especialização adicionada

A especialização introduz uma Skill de análise de vulnerabilidades que guia o agente por um processo estruturado em seis etapas:

1. Entendimento do contexto (ambiente, autorização, objetivo)
2. Identificação da vulnerabilidade (causa técnica, vetores de ataque, evidências)
3. Avaliação de risco (impacto, probabilidade, severidade)
4. Classificação (CWE, CVE, CVSS, OWASP, MITRE ATT&CK)
5. Recomendação de correção (causa raiz, implementação segura, efeitos colaterais)
6. Validação (confirmação da correção, regressões, riscos residuais)

O agente investiga antes de recomendar e explica o raciocínio por trás de cada conclusão. Toda análise exige ambiente próprio ou autorização explícita.

---

## Arquivos criados e modificados

### Criados

| Arquivo | Descrição |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Skill principal da especialização. Define o processo de análise, o formato de saída e os limites éticos. |
| `agent/knowledge/security-basics.md` | Base de conhecimento com fundamentos de segurança: tríade CIA, CVE/CWE/CVSS, OWASP Top 10, MITRE ATT&CK e boas práticas. |

### Modificados

| Arquivo | Alteração |
|---|---|
| `agent/persona.md` | Bloco de especialização em segurança adicionado ao final, sem alterar o conteúdo original. |
| `AGENTS.md` | Linha da skill `vulnerability-analysis` adicionada à tabela de Skills. |

---

## Como usar o agente

### Pré-requisitos

- Um harness compatível com o padrão `AGENTS.md` (Kiro CLI, Claude Code, Codex, OpenCode ou similar).

### Passos

1. Clone o repositório:
   ```
   git clone https://github.com/victorxkd/dio-agent-cybersecurity.git
   ```
2. Abra a pasta `dio-agent-cybersecurity` no harness.
3. Inicie uma conversa. O harness lê `AGENTS.md` automaticamente.

Para atualizar o agente:
```
git pull
```

---

## Funcionamento da Skill de análise de vulnerabilidades

O agente ativa a Skill automaticamente quando identifica que a conversa envolve análise de segurança. Não é necessário chamá-la pelo nome.

Quando acionada, o agente:

- Coleta o contexto antes de qualquer recomendação (sistema, ambiente, autorização).
- Conduz a análise pelas seis etapas definidas na Skill.
- Usa o formato estruturado de saída (resumo, ativo afetado, vulnerabilidade, evidências, impacto, probabilidade, severidade, referências, correção, validação).
- Adapta o formato quando o cenário não exige todos os campos.

A base de conhecimento em `agent/knowledge/security-basics.md` fornece os fundamentos técnicos que sustentam as análises.

---

## Experimento: SQL Injection

### Cenário

Código Python que concatena entrada do usuário diretamente em uma consulta SQL, em ambiente local de laboratório.

```python
# Código vulnerável
username = input("Usuário: ")
query = "SELECT * FROM users WHERE username = '" + username + "'"
cursor.execute(query)
```

### Análise do agente

**Resumo:** entrada do usuário concatenada diretamente na query SQL sem sanitização ou parametrização.

**Ativo afetado:** módulo de autenticação da aplicação Python.

**Vulnerabilidade:** SQL Injection por concatenação direta de entrada não confiável.

**Evidências:** a variável `username` é inserida na string da query sem nenhum tratamento.

**Impacto:** um atacante pode manipular a query para bypassar autenticação, extrair dados de outras tabelas ou, dependendo das permissões do banco, executar operações destrutivas. Afeta confidencialidade e integridade (CIA).

**Probabilidade:** alta. A exploração é trivial: basta inserir `' OR '1'='1` como entrada para alterar a lógica da query.

**Severidade:** alta.

**Referências:** CWE-89 (Improper Neutralization of Special Elements used in an SQL Command), OWASP Top 10 A03:2021 – Injection.

**Correção:** usar consultas parametrizadas (prepared statements), que separam o código SQL dos dados fornecidos pelo usuário.

```python
# Código corrigido
username = input("Usuário: ")
query = "SELECT * FROM users WHERE username = ?"
cursor.execute(query, (username,))
```

**Validação:** com a consulta parametrizada, a entrada `' OR '1'='1` é tratada como dado literal, não como parte do SQL. A query retorna vazio, não todos os usuários.

---

## Capacidade de solicitar contexto

Em um segundo experimento, o agente recebeu a mensagem: *"Analisa esse servidor pra mim."*, sem nenhum contexto adicional.

Antes de qualquer recomendação, o agente perguntou:

- Qual servidor e qual serviço está sendo analisado?
- O ambiente é de desenvolvimento, homologação ou produção?
- Há autorização para realizar testes nesse ambiente?
- Qual é o objetivo da análise?

Somente após obter essas informações o agente iniciou a análise. Esse comportamento está definido na Etapa 1 da Skill.

---

## Melhorias implementadas

- **Skill estruturada em 6 etapas**, com formato de saída padronizado e adaptável ao contexto.
- **Base de conhecimento dedicada** à segurança, centralizada em um único arquivo para evitar duplicação.
- **Persona atualizada** com postura técnica de segurança, sem comprometer o perfil de mentor do agente original.
- **Limites éticos explícitos** na Skill: autorização obrigatória, sem exploração destrutiva, sem sugestões de impacto em produção sem análise de risco.

---

## Estrutura do repositório

```
dio-agent-cybersecurity/
├── README.md                           Este arquivo
├── AGENTS.md                           Definição do agente (lida pelo harness)
├── app.py                              Aplicação de laboratório para teste de SQL Injection
├── agent/
│   ├── persona.md                      Personalidade do agente (atualizada)
│   └── knowledge/
│       ├── dio-platform.md             Conhecimento sobre a DIO
│       ├── learning-experiences.md     Tipos de experiência educacional da DIO
│       └── security-basics.md          Fundamentos de segurança (novo)
├── skills/
│   ├── vulnerability-analysis/
│   │   └── SKILL.md                    Skill de análise de vulnerabilidades (nova)
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── web-search/SKILL.md
│   ├── portfolio-review/SKILL.md
│   └── ai-builder-path/SKILL.md
└── docs/
    ├── glossary.md
    └── youcom-mcp.md
```
