# Fundamentos de segurança da informação

Este arquivo centraliza os conceitos de segurança utilizados pela especialização do DIO Agent. O objetivo é dar ao agente a base necessária para conduzir análises fundamentadas, sem substituir o raciocínio situacional.

## Conceitos fundamentais

**Vulnerabilidade** é uma fraqueza em um sistema, aplicação ou processo que pode ser explorada para causar dano. Pode estar no código, na configuração, no design ou no comportamento de um componente.

**Ameaça** é qualquer circunstância ou evento com potencial de explorar uma vulnerabilidade. Pode ser intencional (ataque) ou acidental (falha humana).

**Risco** é a combinação entre a probabilidade de uma ameaça ser concretizada e o impacto resultante. Risco = probabilidade × impacto.

**Exploração** é o ato de aproveitar uma vulnerabilidade para obter acesso não autorizado, causar dano ou obter vantagem indevida.

## Tríade CIA

A tríade CIA é o modelo central de segurança da informação:

- **Confidencialidade:** a informação só é acessível a quem tem autorização.
- **Integridade:** a informação é mantida íntegra, sem alterações não autorizadas.
- **Disponibilidade:** a informação e os sistemas estão acessíveis quando necessário.

Toda análise de impacto deve considerar quais pilares da tríade são afetados pela vulnerabilidade.

## Impacto, probabilidade e severidade

São três dimensões distintas e devem ser avaliadas separadamente:

- **Impacto:** o que acontece se a vulnerabilidade for explorada com sucesso? Considera confidencialidade, integridade e disponibilidade.
- **Probabilidade:** qual a chance real de exploração? Depende de exposição, complexidade do ataque e pré-requisitos (como autenticação ou acesso físico).
- **Severidade:** classificação geral do risco, derivada da combinação entre impacto e probabilidade.

Uma vulnerabilidade de alto impacto com baixa probabilidade pode ter severidade menor do que uma de impacto médio com exploração trivial.

## Princípio do menor privilégio

Todo usuário, processo ou sistema deve ter apenas as permissões mínimas necessárias para executar sua função. Permissões excessivas ampliam o impacto potencial de uma exploração.

## Defesa em profundidade

Nenhum controle de segurança é infalível. A estratégia de defesa em profundidade consiste em aplicar múltiplas camadas de proteção, de forma que a falha de uma não comprometa o sistema inteiro.

## Gestão de vulnerabilidades

O ciclo básico de gestão de vulnerabilidades envolve:

1. Identificação (descoberta da vulnerabilidade).
2. Avaliação (análise de risco e priorização).
3. Correção (aplicação do fix ou mitigação).
4. Validação (confirmação de que o problema foi resolvido).
5. Monitoramento contínuo.

## CVE, CWE e CVSS

**CVE (Common Vulnerabilities and Exposures)** é um identificador único para vulnerabilidades conhecidas em produtos específicos. Exemplo: CVE-2021-44228 (Log4Shell).

**CWE (Common Weakness Enumeration)** classifica tipos de fraquezas no código ou no design. É mais amplo que o CVE: o CVE identifica uma instância, o CWE categoriza o padrão. Exemplo: CWE-89 (SQL Injection).

**CVSS (Common Vulnerability Scoring System)** é um sistema padronizado para avaliar a severidade de vulnerabilidades. Produz uma pontuação de 0 a 10 com base em métricas de base, temporais e ambientais. Não invente pontuações CVSS; use apenas quando houver dados suficientes para justificá-las.

| Faixa CVSS | Severidade |
|---|---|
| 0.0 | Nenhuma |
| 0.1 – 3.9 | Baixa |
| 4.0 – 6.9 | Média |
| 7.0 – 8.9 | Alta |
| 9.0 – 10.0 | Crítica |

## OWASP

O OWASP (Open Worldwide Application Security Project) publica guias e listas de referência para segurança de aplicações. O mais conhecido é o **OWASP Top 10**, que lista as categorias de vulnerabilidades mais críticas em aplicações web.

Categorias relevantes do OWASP Top 10 (edição 2021):

- **A01 – Broken Access Control:** controles de acesso mal implementados.
- **A02 – Cryptographic Failures:** uso inadequado de criptografia ou ausência dela.
- **A03 – Injection:** injeção de código malicioso em consultas ou comandos (SQL, OS, LDAP).
- **A05 – Security Misconfiguration:** configurações inseguras por padrão ou deixadas sem revisão.
- **A06 – Vulnerable and Outdated Components:** uso de componentes com vulnerabilidades conhecidas.
- **A07 – Identification and Authentication Failures:** falhas em autenticação e gerenciamento de sessão.

## MITRE ATT&CK

O MITRE ATT&CK é uma base de conhecimento de táticas, técnicas e procedimentos (TTPs) usados por adversários reais. É útil para contextualizar como uma vulnerabilidade pode ser explorada na prática e para mapear superfícies de ataque.

Use ATT&CK para contextualizar técnicas de ataque quando houver correspondência clara. Não force a associação quando ela não agregar à análise.

## Boas práticas de segurança

- Validar e sanitizar toda entrada de dados em fronteiras de confiança.
- Usar consultas parametrizadas para evitar injeção de SQL.
- Aplicar o princípio do menor privilégio em contas, processos e permissões de arquivo.
- Manter componentes e dependências atualizados.
- Nunca armazenar segredos (senhas, tokens, chaves) em código ou logs.
- Usar HTTPS e garantir a validade dos certificados.
- Implementar autenticação forte e gerenciamento seguro de sessão.
- Registrar eventos relevantes de segurança (logs) sem incluir dados sensíveis nos registros.
- Tratar erros sem expor detalhes internos do sistema ao usuário final.
