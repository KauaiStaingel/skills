# Cloud, containers e infraestrutura

Use para IAM, Terraform/IaC, storage/compute gerenciado, Docker, Kubernetes, rede, logging e disponibilidade.

## Cloud e IAM

Procure:

- principal com wildcard ou capacidade de se autoelevar;
- `PassRole`/impersonation/assume-role amplo e trust policy frouxa;
- chaves permanentes, compartilhadas ou sem rotação;
- serviço público por default: bucket, banco, fila, função, dashboard ou control plane;
- security group/firewall aberto, rede plana e egress irrestrito;
- metadata service acessível por workloads e SSRF;
- logs/control plane audit desabilitados ou sem retenção/alerta;
- KMS key policy ampla, snapshot público e backup em mesma blast radius.

Modele caminhos de escalada, não apenas permissões individuais. Uma sequência de permissões aparentemente moderadas pode resultar em admin.

## IaC e drift

- Faça policy-as-code e scan antes do merge/deploy.
- Revise modules/providers, sources, versões e checksums.
- Proteja state remoto com criptografia, versionamento, locking, acesso mínimo e auditoria.
- Nunca trate plan como seguro quando contém segredo; redija antes de compartilhar.
- Compare IaC com recursos reais quando houver acesso autorizado; documente drift.
- Garanta que defaults seguros não possam ser desabilitados silenciosamente por variável vazia/fallback.

## Containers

Verifique:

- usuário root, modo privileged, host PID/network/IPC e capabilities;
- Docker socket, device e hostPath montados;
- filesystem gravável, ausência de `no-new-privileges` e profiles seccomp/AppArmor/SELinux;
- secrets e credenciais em layer, env, history ou build args;
- base image vulnerável, desnecessariamente grande ou sem suporte;
- tag mutável, digest/assinatura/provenance não verificados;
- shell/debug tools e package manager em imagem de produção;
- limites de CPU/memória/PID e healthcheck.

Prefira build multi-stage, imagem mínima, usuário não root, filesystem read-only, capabilities removidas e diretórios graváveis explícitos.

## Kubernetes

Avalie:

- API server, kubelet e etcd expostos;
- `system:masters`, `cluster-admin` e RBAC com wildcards;
- service account token automounted sem necessidade e tokens sem expiração;
- Pod Security Standards/admission ausentes;
- privileged, host namespaces, hostPath, capabilities, device e unsafe sysctls;
- NetworkPolicy ausente; considere default-deny ingress/egress por namespace;
- secrets em ConfigMap, sem encryption at rest ou lidos por papel amplo;
- image tag mutável, pull policy inadequada e assinatura não validada;
- quotas, limits, priority e isolamento de workloads sensíveis;
- audit logs desprotegidos e admission webhooks inseguros.

Criar workload costuma equivaler a acesso relevante ao node/cluster sem admission controls adicionais; trate essa permissão como sensível.

## Rede e edge

- Inventarie serviços externos e portas de gestão.
- Restrinja administração a canal controlado com MFA e logging.
- Use TLS moderno e validação completa; remova protocolos legados.
- Segmente usuário, app, dados, gestão e ambientes.
- Controle egress onde reduz blast radius e SSRF/exfiltração.
- Avalie DNS/subdomain takeover, registros pendentes e proteção do registrar.
- WAF é defesa em profundidade; não substitui correção no código.

## Disponibilidade

Considere DDoS volumétrico e aplicação:

- rate limit por identidade, tenant, endpoint e custo;
- timeouts, circuit breakers, bulkheads e backpressure;
- limites de conexão, fila, memória, disco, payload e fan-out;
- autoscaling com teto para evitar bill shock;
- redundância, failover e dependências regionais;
- backups/restore e runbooks testados.

## Logging, detecção e resposta

Registre de modo estruturado:

- autenticação e falha relevante;
- autorização negada e tentativa de cross-tenant;
- mudança de IAM, configuração, policy, secret e chave;
- uso de privilégio administrativo/break-glass;
- build, assinatura, release e deploy;
- acesso/exportação de dados críticos.

Proteja logs contra alteração pelo mesmo principal comprometido, sincronize tempo, limite acesso e alerte sobre padrões acionáveis. Teste se o alerta chega a alguém e se o runbook funciona.
