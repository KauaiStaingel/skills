# Fontes e fundamentos

Use fontes primárias e a versão estável aplicável ao contexto. Estes materiais fundamentam a skill; não são uma checklist obrigatória.

## Base geral

- [ISTQB Certified Tester Foundation Level Syllabus v4.0.1](https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf) — separa QA de teste, trata verificação e validação, princípios, ciclo de teste, rastreabilidade, técnicas, abordagem de time e teste baseado em risco.
- [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html) — modelo de qualidade de produto com nove características para requisitos, objetivos de teste, critérios de aceite e medição. O texto integral é normativo; a página pública contém o resumo e metadados.

## Portfólio e confiabilidade

- [Google Testing Blog — Test Sizes](https://testing.googleblog.com/2010/12/test-sizes.html) — classifica testes por recursos, duração e isolamento, uma alternativa mais operacional a nomes ambíguos.
- [Google Testing Blog — Just Say No to More End-to-End Tests](https://testing.googleblog.com/2015/04/just-say-no-to-more-end-to-end-tests.html) — explica custo, diagnóstico e flakiness de uma estratégia dominada por E2E; recomenda maioria de testes menores e poucos E2E críticos. A proporção 70/20/10 é ponto de partida histórico, não meta universal.
- [Google SRE — Testing for Reliability](https://sre.google/sre-book/testing-reliability/) — conecta testes offline, regressão, performance, configuração, produção, canários e monitoramento à confiança operacional.
- [The Practical Test Pyramid, Thoughtworks/Martin Fowler](https://martinfowler.com/articles/practical-test-pyramid.html) — orienta feedback rápido, testes no nível mais baixo que preserve o risco, evitar duplicação e manter código de teste legível.

## Segurança e acessibilidade

- [NIST SP 800-218, Secure Software Development Framework 1.1](https://csrc.nist.gov/pubs/sp/800/218/final) — integra práticas de segurança ao SDLC e inclui revisão/análise de código, teste do executável e resposta a vulnerabilidades.
- [NIST Recommended Minimum Standards for Developer Verification](https://www.nist.gov/itl/executive-order-14028-improving-nations-cybersecurity/software-supply-chain-security-guidance-2) — recomenda verificação frequente e precoce com técnicas estáticas e dinâmicas, ajustadas ao contexto.
- [OWASP Web Security Testing Guide 4.2](https://wstg.owasp.org/stable/) — metodologia e cenários versionados para testes de segurança de aplicações e serviços web. Testes ativos continuam dependentes de autorização e escopo.
- [W3C WAI — Evaluating Web Accessibility](https://www.w3.org/WAI/test-evaluate/) — recomenda avaliação cedo e continuamente e deixa explícito que ferramentas automáticas não determinam conformidade sozinhas; avaliação humana informada é necessária.
- [W3C — Understanding WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/) — explica critérios, técnicas, falhas e avaliação de conformidade de acessibilidade.

## Como aplicar

- Confirme atualizações quando o usuário pedir norma vigente, conformidade formal ou informação regulatória.
- Cite a edição utilizada e diferencie orientação, padrão normativo e prática contextual.
- Não alegue certificação ou conformidade completa a partir de uma amostra, scanner ou suíte automatizada.
- Para segurança ofensiva, privacidade, safety-critical, finanças, saúde ou outro domínio regulado, complemente com o padrão específico e especialistas responsáveis.
