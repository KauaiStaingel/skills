# DevSecOps, CI/CD e cadeia de suprimentos

Use para packages, lockfiles, SBOM, builds, GitHub Actions ou equivalentes, registries, artifacts e releases.

## Dependências

Verifique:

- manifest e lockfile coerentes, revisados e usados no build;
- versões resolvidas e transitivas no artifact real;
- origem/registry, integridade e namespace;
- typosquatting, dependency confusion, pacote abandonado ou maintainer alterado;
- scripts de install/build e geração de código;
- CVEs, advisory do fornecedor, CISA KEV, EPSS e existência de exploit;
- alcançabilidade do código vulnerável e controles compensatórios.

Não conclua “não afetado” apenas porque a função vulnerável não aparece em busca textual; wrappers, reflection, plugin loading e dados podem ativá-la. Também não conclua “afetado” apenas pelo número da versão quando o fornecedor mantém backport.

## Secrets e credenciais de pipeline

- Faça secret scanning em árvore atual e histórico quando autorizado.
- Procure secrets em logs, artifacts, caches, imagens, `.env`, fixtures e outputs.
- PR de fork/untrusted code não deve receber secret nem executar em runner privilegiado.
- Prefira OIDC/federação e credencial efêmera a access keys permanentes.
- Restrinja escopo, audience, ambiente e duração do token do job.
- Masking de log não substitui impedir que o secret chegue ao processo indevido.

Quando houver exposição, remover o arquivo é insuficiente: revogue/rotacione e considere histórico, caches e forks.

## Workflows e trust boundaries

Revise eventos, contexto e interpolação:

- código de PR não confiável executado com permissões de branch base;
- variáveis controláveis interpoladas em shell/script;
- workflows reutilizáveis e actions/plugins de terceiros;
- runner persistente ou self-hosted contaminado entre jobs;
- tokens com `write-all`, acesso a environments ou capacidade de aprovar próprio deploy;
- branch/tag/environment protection e required reviews;
- separação entre testar, assinar, publicar e implantar.

Pin actions, imagens e ferramentas por commit/digest quando a integridade exigir. Uma tag é mutável mesmo quando parece versionada.

## Poisoned pipeline e artifacts

Considere alteração de:

- source e branch protections;
- build script e dependências;
- configuração do pipeline;
- runner/build service;
- registry, package repository e cache;
- artifact após o build;
- metadata, SBOM e provenance.

Controles:

- builds isolados e efêmeros;
- acesso mínimo ao source e artifact store;
- assinatura/attestation e verificação no consumo/deploy;
- separação de funções para release sensível;
- logs protegidos e trilha de quem aprovou o quê;
- reprodução ou verificação independente para alta garantia.

## SBOM, VEX e provenance

- Gere SBOM por artifact, não apenas por repositório.
- Inclua dependências de sistema, base image e componentes gerados quando possível.
- Ligue SBOM ao digest do artifact.
- Use VEX apenas com justificativa verificável de não afetação; mantenha owner e validade temporal.
- Provenance deve identificar source, builder, parâmetros relevantes e artifact; verifique-a antes do deploy.

Use OWASP SCVS e SLSA para graduar garantia. Não reivindique nível formal sem verificar todos os requisitos aplicáveis.

## Gates e exceções

Integre conforme maturidade:

- pre-commit: segredo e lint rápido;
- build: SAST, SCA, testes e SBOM;
- staging: DAST seguro, IaC/image scan e configuração;
- release: assinatura, provenance, policy e aprovação;
- produção: drift, novas CVEs/KEV, runtime detection e reassessment.

Exceção precisa de ID específico, owner, justificativa, prazo, controle compensatório e condição de reabertura. Não use suppressions globais ou regex ampla para reduzir ruído.

## Priorização de CVEs

Combine:

- presença e versão;
- alcançabilidade/exposição;
- CISA KEV;
- EPSS como probabilidade populacional;
- CVSS como severidade técnica;
- exploit público e precondições;
- criticidade do asset e dados;
- mitigação efetiva e confiança.

CVSS isolado não é risco local; EPSS isolado não conhece o ambiente; ausência em KEV não prova que não haja exploração.
