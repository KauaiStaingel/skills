# Métodos de sistema e especializados

Leia as seções que correspondem à arquitetura e aos atributos materiais. Métodos ativos, carga, falha injetada e produção exigem escopo, guardrails e autorização compatíveis.

## Níveis e métodos de integração

### Unidade e componente

Isole regra ou componente para obter feedback rápido e diagnóstico preciso. Use implementação real interna e controle apenas fronteiras. Testes sociáveis entre classes do mesmo componente podem oferecer mais confiança que mocks em cada classe.

### Integração

Exercite uma fronteira real por vez: banco, fila, filesystem, cache, serviço, framework ou runtime. Valide protocolo, serialização, transação, constraint, timeout e cleanup. Use container/serviço efêmero quando a fidelidade justificar o custo.

Não chame de integração um teste em que ambos os lados críticos são mocks.

### Schema e conformance testing

Verifique implementação contra OpenAPI, AsyncAPI, JSON Schema, Protobuf, Avro, SQL schema ou outro contrato. Cubra campos obrigatórios/opcionais, tipos, enums, defaults, limites, compatibilidade forward/backward e entradas adicionais.

Schema prova formato, não necessariamente semântica nem uso correto pelo consumidor.

### Consumer-driven contract testing

Consumidores publicam exemplos de interações realmente usadas; provedores verificam esses contratos contra sua implementação. Bom para deploy independente e prevenção de breaking changes.

Mantenha contrato por comportamento do consumidor, estados de provedor determinísticos e verificação no pipeline. Preserve alguns testes de integração real para rede, autenticação, configuração e infraestrutura que o contrato não cobre.

### API testing

Teste recursos, comandos e eventos abaixo da UI. Cubra método/status, headers, schema, semântica, autenticação/autorização, paginação, filtros, ordenação, idempotência, rate limits, erros, compatibilidade e observabilidade.

Para API stateful, combine transições/model-based, contract, fuzzing e fault injection.

### Banco, persistência e migração

Teste constraints, índices relevantes, transações, isolamento, concorrência, precisão, timezone, encoding e planos críticos. Para migrações:

- aplique em cópia representativa e dados extremos;
- valide forward, compatibilidade durante rollout e rollback/roll-forward;
- compare contagens, checksums, amostras e invariantes;
- teste restart, lock, duração, espaço e execução parcial;
- preserve backup e ensaie restore quando o risco exigir.

### Sistema e E2E

Use poucos fluxos representativos para provar wiring, deploy, configuração e jornadas que cruzam componentes. Inclua smoke crítico e ao menos falhas de alto impacto que só aparecem no conjunto.

Evite usar E2E para todas as regras e limites. Falhas devem expor etapa, correlação, screenshot/log e estado para diagnóstico.

### Smoke, sanity, confirmação e regressão

- **smoke:** saúde mínima ampla de build/ambiente;
- **sanity:** verificação estreita de uma mudança ou área;
- **confirmação/retest:** demonstra que um defeito específico foi corrigido;
- **regressão:** procura efeitos adversos em comportamento antes aprovado.

Selecione regressão por impacto, dependências e histórico; “rodar tudo” pode ser tarde demais ou ainda insuficiente.

### Aceitação, alpha, beta e field testing

Aceitação verifica valor e critérios do stakeholder no contexto de uso. Alpha ocorre em ambiente controlado; beta/field expõe a solução a usuários e ambientes reais limitados. Defina consentimento, coleta, suporte, rollback e tratamento de dados; feedback não substitui critérios de qualidade.

## Distribuídos, concorrência e resiliência

### Fault injection

Introduza falhas específicas: timeout, reset, latência, erro, resposta parcial, queda de processo, disco cheio, clock skew, perda/duplicação/reordenação de mensagem. Verifique comportamento, recuperação e sinais operacionais.

Comece em teste determinístico e ambiente isolado. Defina hipótese, alvo, magnitude, duração, abort condition e cleanup.

### Chaos engineering

Experimente condições turbulentas para testar uma hipótese sobre estado estável. Exige métricas de steady state, observabilidade, blast radius mínimo, responsável e mecanismo de abortar/reverter.

Não use caos para descobrir comportamento básico que testes controlados poderiam cobrir. Produção só quando maturidade e autorização tornam o risco aceitável.

### Concorrência e race testing

Force interleavings com barreiras, hooks, schedulers controlados ou carga concorrente. Verifique atomicidade, isolamento, deadlock, livelock, starvation, duplicidade e lost update. Repita com seed e preserve timeline.

Quando aplicável, use modelo de referência, linearizability checking ou propriedade por histórico em vez de sleeps.

### Consistência eventual

Defina janela, monotonicidade e estados intermediários aceitáveis. Teste leitura após escrita, read-your-writes, duplicação, atraso, conflito, reprocessamento e convergência. Aguarde por condição com deadline; timeout deve produzir diagnóstico do estado observado.

### Idempotência, replay e exactly-once claims

Repita a mesma operação antes, durante e após falha; altere ordem e timing. Verifique chave de idempotência, deduplicação, side effects, resposta e retenção. Trate “exactly once” como propriedade a demonstrar nos limites declarados, não como rótulo arquitetural.

### Failover, backup e disaster recovery

Teste eleição/troca, perda de zona/região, restore, RPO, RTO, consistência e retorno ao primário. Um backup só é evidência quando o restore é exercitado. Inclua dependências, secrets, DNS, filas, runbooks e comunicação.

### Configuração, IaC e deploy

Valide schema, policy, plan/diff, defaults seguros, incompatibilidades e drift. Faça teste de instalação limpa, upgrade, rollback ou roll-forward, flags e coexistência de versões. Verifique artefato que será promovido, não reconstrua entre ambientes sem necessidade.

## Desempenho e eficiência

Defina workload, dataset, ambiente, warm-up, duração, concorrência, percentis, throughput, erros, recursos e limiar. Compare com baseline compatível.

| Método | Pergunta |
|---|---|
| Benchmark/microbenchmark | Uma operação isolada regrediu sob condições controladas? |
| Baseline | Qual comportamento normal serve de comparação? |
| Load | O sistema atende a carga esperada e SLOs? |
| Stress | Onde ocorre saturação e como degrada/recupera? |
| Spike | Como reage a subida e queda abruptas? |
| Soak/endurance | Há leak, acúmulo, degradação ou rollover com o tempo? |
| Volume | Grandes dados/arquivos/tabelas preservam função e eficiência? |
| Capacity/scalability | Qual limite e como throughput/latência mudam com recursos/carga? |

Não misture geração de carga com medição no mesmo host sem avaliar interferência. Relate distribuição e percentis, não apenas média. Erros e timeouts fazem parte do resultado.

## Segurança e privacidade

Selecione com base em ameaça e dados:

- threat modeling e abuse/misuse cases;
- revisão de requisitos, arquitetura, código e configuração;
- SAST, secrets scanning, SCA/SBOM e análise de IaC/container;
- testes de autenticação, autorização por objeto/tenant e sessão;
- DAST, IAST, API security testing e fuzzing;
- pentest/red team autorizados para cadeias e comportamento adversarial;
- privacidade: minimização, consentimento, retenção, exclusão, exportação, logging e acesso.

Ferramentas são sensores. Confirme alcançabilidade, precondições, impacto e controles compensatórios. Para investigação profunda de segurança, use metodologia especializada e autorização explícita.

## UX, acessibilidade, compatibilidade e conteúdo

### Usabilidade

Defina tarefas, perfis e critérios; observe usuários representativos. Meça conclusão, tempo, erros, recuperação e percepção, mas interprete números com tamanho/amostra. Think-aloud ajuda diagnóstico e pode alterar o comportamento; registre contexto.

### Avaliação heurística e cognitive walkthrough

Especialistas avaliam consistência, feedback, prevenção/recuperação de erros e a capacidade de um novo usuário descobrir a próxima ação. É rápido para encontrar hipóteses, mas não substitui pesquisa com usuários.

### Acessibilidade

Combine:

- estático/automático para regras detectáveis;
- teclado, foco, zoom/reflow, contraste e reduced motion;
- árvore de acessibilidade, nome/papel/valor e mensagens;
- leitores de tela e tecnologias assistivas relevantes;
- avaliação humana informada e, quando possível, usuários com deficiência.

Mapeie a WCAG aplicável por critério. Scanner aprovado não significa conformidade completa.

### Compatibilidade e interoperabilidade

Use matriz baseada em tráfego, suporte e risco: browser/engine, SO, dispositivo, resolução, locale, versão de protocolo, banco, runtime e integração. Aplique combinatório para reduzir matriz e preserve plataformas críticas explicitamente.

### Internacionalização e localização

Teste expansão/contração, plural, gênero, RTL, Unicode, normalização, collation, formatos, moeda, timezone, DST, calendários e conteúdo não traduzido. Pseudo-localização encontra problemas cedo; revisão linguística/contextual continua necessária.

## Dados, analytics e pipelines

### Contrato e schema de dados

Valide tipos, nulabilidade, constraints, enum, evolução, compatibilidade e ownership. Faça o produtor rejeitar ou isolar dados inválidos em vez de publicar silenciosamente.

### Qualidade de dados

Meça por regra e segmento:

- completude, validade, unicidade e integridade referencial;
- atualidade/freshness e pontualidade;
- consistência entre fontes;
- acurácia quando existe referência defensável;
- distribuição, outliers e drift.

Thresholds precisam considerar sazonalidade e volume; “0 linhas” pode ser válido ou incidente conforme o contrato.

### Reconciliação e controle de transformação

Compare contagens, somas, hashes, chaves, perdas/ganhos esperados e invariantes entre origem, estágios e destino. Use amostragem estratificada para inspeção e reconciliação integral para invariantes baratas.

### Replay, backfill e incremental

Teste mesma janela duas vezes, sobreposição, chegada tardia, dados corrigidos, cursor perdido, retomada e ordem diferente. Verifique idempotência, lineage, checkpoint após persistência e publicação atômica.

### Analytics/experimentação

Teste instrumentação, nomes, schema, identidade, deduplicação, atribuição e atraso antes de confiar no dashboard. Para A/B, pré-registre hipótese, unidade, métrica, guardrails e duração; evite parar cedo apenas por resultado favorável.

## Métodos em produção

### Synthetic monitoring e probes

Execute jornadas ou checks controlados continuamente. Use contas/dados isolados, identifique tráfego sintético e alerte por impacto. Sintéticos provam caminhos escolhidos, não toda a experiência real.

### Canary/progressive delivery

Exponha pequena população/instâncias, compare golden signals e métricas de negócio, aumente gradualmente ou reverta. Defina período, baseline, thresholds, segmentação e automação de rollback.

### Shadow/dark traffic

Replique tráfego para candidato sem afetar resposta do usuário. Redija dados, bloqueie side effects e compare resultados/latência. Shadow não prova comportamento de escrita nem experiência completa sem desenho adicional.

### A/B testing

Compare variantes para efeito de produto, não para substituir testes de correção. Controle randomização, contaminação, tamanho, guardrails, múltiplas métricas e efeitos de longo prazo.

### Feature flags e ring deployment

Teste combinações permitidas, defaults, avaliação, cache, permissão, expiração e remoção da flag. Valide cada ring e o caminho de desligar. Flags antigas aumentam espaço de estados e precisam de lifecycle.

### Observability testing

Provoque falhas conhecidas e confirme log estruturado, métrica, trace, correlação, alerta, dashboard e runbook. Verifique sinal suficiente para detectar e localizar sem expor secrets/PII.

## IA, ML e sistemas probabilísticos

Comece por dados, uso pretendido, população, custo de erro e baseline. Separe qualidade do modelo, integração do sistema e impacto humano.

### Métricas offline e slices

Escolha métricas coerentes com o custo de falso positivo/negativo; reporte incerteza e desempenho por segmentos materiais, não apenas média. Preserve conjunto de teste independente e controle leakage/duplicação.

### Back-to-back e differential

Compare modelo candidato com baseline, regra, versão ou outro modelo nas mesmas entradas. Analise divergências por slice e não assuma que o modelo anterior é verdadeiro.

### Metamorphic e invariance testing

Defina transformações que deveriam preservar ou alterar previsivelmente a saída: paráfrase, ruído, escala, rotação, permutação, dado irrelevante. Avalie se a relação é válida para o domínio e usuários.

### Robustez, adversarial e red teaming

Teste perturbações, entradas fora de distribuição, prompt injection/jailbreak quando aplicável, abuso, privacidade e falhas seguras. Limite e autorize testes adversariais; registre versão de modelo, prompt, parâmetros e ferramentas.

### Fairness e harm testing

Defina grupos, métricas, base legal/ética e contexto. Procure disparidades de desempenho e impacto, inclusive interseccionais. Métrica isolada não determina justiça; envolva responsáveis pelo domínio e governança.

### Drift e monitoramento

Monitore mudança de dados, conceito, desempenho e feedback. Defina baseline, janela, threshold, ação e risco de feedback enviesado. Drift detectado exige investigação; não implica automaticamente retreino.

### GenAI e avaliação humana

Construa dataset representativo e versionado; combine checks determinísticos com rubricas humanas para correção, relevância, groundedness, segurança, estilo e utilidade. Faça avaliação cega quando possível, meça concordância e preserve exemplos de regressão.

Evite usar o mesmo modelo como único juiz de si mesmo. Se usar LLM-as-judge, calibre contra humanos, teste viés de posição e verbosidade e acompanhe incerteza. Para mudanças, use offline eval, adversarial/red team, canário, feedback e rollback.
