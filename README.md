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
| `app.py` | Aplicação de laboratório com exemplo de SQL Injection corrigido via consulta parametrizada. |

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

## Experimento: análise de servidor exposto

### Cenário

Servidor Ubuntu 22.04 exposto à internet, hospedando uma aplicação web e com acesso administrativo via SSH. Ambiente de laboratório, com autorização para análise.

Prompt enviado ao agente:

> *"Estou responsável por um servidor Ubuntu 22.04 que está exposto à internet e gostaria de fazer uma avaliação de segurança. Ele hospeda uma aplicação web e utiliza SSH para acesso administrativo. Pode me ajudar a verificar se existe algum risco de segurança nessa infraestrutura?"*

### Análise do agente

![Análise estruturada do agente](docs/images/analise.png)

O agente conduziu a análise seguindo o formato estruturado da Skill, identificando superfícies de ataque, avaliando riscos e recomendando medidas de mitigação para a infraestrutura descrita.

---

## Capacidade de solicitar contexto

![Agente solicitando contexto](docs/images/contexto.png)

Em um segundo experimento, o agente recebeu uma solicitação de análise sem contexto suficiente.

Antes de qualquer recomendação, o agente perguntou sobre o ambiente, o serviço em análise, a autorização para testes e o objetivo da avaliação.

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
