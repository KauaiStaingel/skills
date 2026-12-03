# Metodologia de auditoria

Use este módulo para transformar um pedido amplo em uma avaliação reproduzível. Ele complementa o fluxo principal; não substitui os módulos de domínio.

## 1. Intake e autorização

Extraia do pedido e do repositório:

- objetivo: diagnóstico, compliance técnico, threat model, correção ou reteste;
- alvo: código, commit/PR, serviço, URL, conta cloud, cluster, pipeline ou artifact;
- ambiente: local, CI, staging ou produção;
- ativos e domínios autorizados, incluindo exclusões e terceiros;
- dados, papéis, tenants e criticidade;
- ações permitidas: leitura, execução local, rede, autenticação, upload, escrita, fuzzing e carga;
- critério de sucesso e formato da entrega.

Não peça detalhes que o projeto já responde. Se faltar apenas contexto de baixo risco, declare a suposição. Se a lacuna mudar a autorização ou puder afetar um sistema real, pare antes da ação relevante.

## 2. Inventário técnico

Procure evidência em:

- manifests e lockfiles;
- arquivos de configuração e exemplos de ambiente;
- rotas, controllers, handlers, resolvers e schemas;
- modelos, migrations, queries, procedures e políticas de linha/coluna;
- clientes HTTP, webhooks, filas, cron jobs e integrações;
- Dockerfiles, Compose, Kubernetes, Terraform e outros IaC;
- workflows, scripts de build/release e registries;
- logging, tracing, alertas, backup e runbooks;
- testes existentes e fixtures de segurança.

Registre a origem de cada conclusão. Configuração de exemplo não comprova produção; código não comprova que um controle esteja habilitado no deploy.

## 3. Modelo de sistema e ameaças

Modele o mínimo necessário:

1. **Ativos:** dados, credenciais, dinheiro, identidade, disponibilidade, código e artifacts.
2. **Atores:** anônimo, usuário, papel privilegiado, serviço, maintainer, pipeline e terceiro.
3. **Componentes:** browser, edge, API, worker, banco, fila, storage, IdP, CI e cloud control plane.
4. **Fluxos:** origem, destino, protocolo, autenticação, autorização, dados e criptografia.
5. **Trust boundaries:** internet, tenant, conta cloud, namespace, ambiente e fornecedor.
6. **Invariantes:** regras que nunca podem ser violadas, mesmo com repetição, concorrência ou falha parcial.

Use STRIDE como conjunto de perguntas:

- spoofing: quem pode assumir outra identidade?
- tampering: quem pode alterar código, artifact, configuração ou dado?
- repudiation: qual ação crítica não deixa evidência confiável?
- information disclosure: que dado cruza uma fronteira indevida?
- denial of service: qual recurso não tem limite ou isolamento?
- elevation of privilege: qual caminho amplia permissão?

Para lógica de negócio, crie abuse cases: operação fora de ordem, repetida, concorrente, com valor extremo, em tenant diferente ou após mudança de estado.

## 4. Seleção de requisitos e testes

Use as fontes pelo papel correto:

- ASVS: o que verificar em aplicação/serviço;
- WSTG: como testar web;
- API Top 10: riscos prioritários de APIs;
- CWE: causa-raiz do achado;
- CAPEC: padrão de ataque;
- ATT&CK: comportamento adversário e detecção operacional;
- SSDF/SAMM: processo de desenvolvimento seguro;
- SCVS/SLSA: supply chain;
- CIS Controls/Benchmarks: hardening e operação;
- MASVS/MASTG: cliente móvel.

Não trate Top 10 como checklist de completude. Selecione controles com base no sistema e explique itens não aplicáveis.

## 5. Estratégia de análise

### Estática

- Procure padrões perigosos, mas confirme fluxo e contexto.
- Faça taint tracking conceitual: source → transformações → validações → sink.
- Revise defaults, fallback, error paths e código morto ainda implantável.
- Compare políticas declaradas com enforcement real.

### Dependências

- Confirme package, versão resolvida, plataforma e artifact final.
- Diferencie vulnerabilidade presente, alcançável e explorável.
- Consulte KEV e EPSS como sinais, não como substitutos de contexto.
- Reconheça backports mantidos; não altere versão apenas para silenciar scanner.

### Dinâmica

Teste ativo exige alvo e autorização explícitos. Prefira local/staging e contas sintéticas. Defina antes:

- limite de requisições e concorrência;
- payload máximo e tempo total;
- operações proibidas;
- dados de teste e cleanup;
- condição de parada por erro, degradação ou comportamento inesperado.

Não extraia dados reais, estabeleça persistência, execute malware, cause indisponibilidade ou atravesse para terceiros. Uma prova mínima deve demonstrar a falha sem ampliar o dano.

## 6. Matriz de cobertura

Registre cada domínio como:

| Estado | Significado |
|---|---|
| Testado | Evidência suficiente para a técnica e o escopo declarados |
| Parcial | Apenas parte das rotas, papéis, ambientes ou técnicas foi avaliada |
| Não testado | Aplicável, mas faltou acesso, tempo, ferramenta ou autorização |
| Não aplicável | O sistema não possui a superfície; inclua justificativa curta |

Domínios mínimos para aplicação full-stack: arquitetura, identidade, autorização, input/output, browser, API, dados, criptografia, dependências, secrets, CI/CD, deploy/cloud, logging, disponibilidade e lógica de negócio.

## 7. Critério de parada

Pare e peça direção quando:

- o próximo passo muda de leitura para exploração ou mutação não autorizada;
- o alvo pode ser de terceiro ou produção sem confirmação;
- uma ferramenta exige credencial ou envio de código/dados a serviço externo não aprovado;
- o teste pode degradar disponibilidade ou gerar custo material;
- a evidência encontrada indica comprometimento ativo e preservar forense é mais importante que continuar.

Em auditorias longas, também pare quando a cobertura acordada estiver concluída, os riscos principais estiverem explicados e o ganho marginal de novos testes não justificar o custo ou risco.
