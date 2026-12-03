# Fontes e padrões

Consulte somente as fontes relevantes ao sistema e prefira links/versionamentos estáveis. Verifique a versão atual quando a decisão depender dela.

## Aplicação e testes

- [OWASP ASVS](https://asvs.owasp.org/) — requisitos verificáveis de aplicação e serviços.
- [OWASP Web Security Testing Guide](https://wstg.owasp.org/) — técnicas de teste; cite IDs e links versionados.
- [OWASP Top 10](https://top10.owasp.org/) — priorização e conscientização, não checklist completo.
- [OWASP API Security Top 10](https://api-security.owasp.org/) — riscos específicos de APIs.
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) — orientação de implementação por controle.
- [OWASP MASVS](https://mas.owasp.org/MASVS/) — cliente móvel; use ASVS para o backend.

## Fraquezas e comportamento adversário

- [MITRE CWE](https://cwe.mitre.org/) — taxonomia de fraquezas e causas-raiz.
- [MITRE CAPEC](https://capec.mitre.org/) — padrões de ataque.
- [MITRE ATT&CK](https://attack.mitre.org/) — técnicas e táticas observadas em operações reais.

Use CWE para o defeito, CAPEC para o padrão de exploração e ATT&CK para comportamento operacional. Não os trate como equivalentes.

## Desenvolvimento e maturidade

- [NIST SP 800-218 — SSDF](https://csrc.nist.gov/pubs/sp/800/218/final) — práticas de desenvolvimento seguro.
- [OWASP SAMM](https://owaspsamm.org/model/) — maturidade do programa de software seguro.
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework) — governança e gestão de risco.
- [NIST SP 800-63B](https://csrc.nist.gov/pubs/sp/800/63/B/4/final) — autenticação e authenticator management.

## Supply chain e hardening

- [OWASP SCVS](https://scvs.owasp.org/) — verificação de componentes e supply chain.
- [SLSA](https://slsa.dev/spec/) — integridade, provenance e níveis de garantia da cadeia.
- [OWASP Top 10 CI/CD Security Risks](https://owasp.org/projects/top-10-cicd-security-risks) — riscos de pipeline.
- [CIS Controls](https://www.cisecurity.org/controls) — controles priorizados.
- [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks) — hardening específico por produto.
- [Kubernetes Security Checklist](https://kubernetes.io/docs/concepts/security/security-checklist/) — baseline de cluster/workloads.

## Vulnerabilidades conhecidas

- [CVE](https://www.cve.org/) e [NVD](https://nvd.nist.gov/) — identificação e metadados.
- [CISA Known Exploited Vulnerabilities](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) — exploração conhecida.
- [FIRST CVSS](https://www.first.org/cvss/) — severidade técnica.
- [FIRST EPSS](https://www.first.org/epss/) — probabilidade de exploração nos próximos 30 dias.

Para um CVE, procure também advisory e patch do fornecedor/projeto, pois eles definem versões, configuração afetada e correção com mais autoridade.

## Segurança de agentes

- [OWASP Agentic Skills Top 10](https://owasp.org/projects/agentic-skills-top-10) — riscos na camada de skills.
- [OWASP Prompt Injection](https://genai.owasp.org/glossary/prompt-injection/) — injeção direta e indireta.
- [OWASP Agentic Tool Misuse](https://genai.owasp.org/agentic-applications-2026/asi02-tool-misuse-and-exploitation/) — least agency, sandbox, egress e aprovação.

Projetos incubadores ajudam no threat model, mas não substituem requisitos normativos ou validação contextual.
