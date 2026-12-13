# Seleção de métodos de teste

Leia este guia quando o pedido exigir decidir **como** testar. O objetivo não é acumular métodos, mas montar um conjunto de evidências com mecanismos de detecção diferentes.

## Separar quatro dimensões

Classifique cada teste antes de desenhá-lo:

| Dimensão | Pergunta | Exemplos |
|---|---|---|
| Nível | Quanto do sistema está sob observação? | unidade, componente, integração, sistema, aceitação |
| Técnica | Como casos e dados são derivados? | limites, decisão, estados, propriedades, fuzzing |
| Objetivo | Que risco ou atributo é avaliado? | regressão, segurança, desempenho, acessibilidade |
| Execução | Como e quando a evidência é obtida? | manual, automatizada, CI, agendada, produção |

Não use “teste funcional”, “teste de integração” ou “teste automatizado” como descrições completas. Combine as dimensões para tornar a intenção verificável.

## Diagnóstico antes da escolha

Responda o que for aplicável:

1. **Base de teste:** requisito, exemplo, contrato, modelo, implementação, versão anterior, comportamento de outro sistema ou expectativa humana?
2. **Classe de falha:** regra errada, limite, combinação, sequência, integração, concorrência, degradação, segurança, experiência ou operação?
3. **Oracle:** resultado exato, invariante, relação entre execuções, modelo, implementação de referência, telemetria ou avaliação humana?
4. **Controlabilidade:** entradas, tempo, aleatoriedade, dependências, falhas e estado podem ser controlados?
5. **Observabilidade:** saídas, efeitos, eventos, estado persistido, métricas e traces podem ser vistos?
6. **Espaço:** domínio pequeno e enumerável, combinatório, sequencial, contínuo ou essencialmente aberto?
7. **Custo e risco:** qual feedback precisa ser imediato, qual pode ser agendado e qual exige ambiente fiel ou autorização?

Se não há oracle confiável, não force exemplos exatos. Use propriedades, relações metamórficas, diferencial/back-to-back, modelo, reconciliação ou avaliação humana estruturada.

## Matriz risco → método

| Risco dominante | Métodos primários | Complementos úteis |
|---|---|---|
| Classes válidas e inválidas | partições de equivalência | limites, tabela de decisão |
| Off-by-one, vazio, máximo, overflow | valores-limite e domínio | property-based, mutation testing |
| Muitas regras condicionais | tabela de decisão ou causa–efeito | cobertura MC/DC, pairwise |
| Workflow, protocolo ou ciclo de vida | transição de estados | model-based/stateful, exploração |
| Muitas configurações/plataformas | combinatório t-way | base-choice, compatibilidade |
| Algoritmo com invariantes | property-based | metamórfico, diferencial |
| Oracle exato caro ou impossível | metamórfico | diferencial, modelo, aprovação humana |
| Parser, protocolo ou entrada hostil | grammar/structure-aware fuzzing | propriedades, sanitizers, segurança |
| Legado sem especificação confiável | caracterização/golden master | diferencial, exploração, mutation testing |
| Qualidade das asserções | mutation testing | branch/condition coverage |
| Integração entre equipes/serviços | contract testing | schema, integração real, E2E crítico |
| Falhas de dependência/distribuição | fault injection | resiliência, caos, canário |
| Concorrência e ordenação | stress concorrente/stateful | linearizabilidade/model checking quando viável |
| Dados/ETL | invariantes e reconciliação | metamórfico, backfill/replay, amostragem |
| UX desconhecida | exploratório e usabilidade | acessibilidade, tours, analytics |
| Desempenho/capacidade | benchmark + carga | stress, spike, soak, profiling |
| Mudança de produção | canário e sintéticos | shadow traffic, feature flag, rollback |
| Modelo de IA/ML | métricas por slice | metamórfico, back-to-back, adversarial, drift |

## Padrões de combinação

### Regra de negócio crítica

1. Exemplos de aceite para linguagem compartilhada.
2. Tabela de decisão para combinações de regras.
3. Valores-limite para thresholds e datas.
4. Propriedades para invariantes amplas.
5. Mutation testing em módulo crítico para avaliar a força da suíte.

### API ou microserviço

1. Schema/conformance para formato e compatibilidade.
2. Consumer-driven contract para expectativas usadas.
3. Integração real para serialização, auth, storage e fila.
4. Stateful/model-based para sequências.
5. Fault injection para timeout, retry e respostas parciais.
6. Poucos E2E para wiring e jornadas essenciais.

### Sistema legado

1. Smoke para preservar disponibilidade básica.
2. Caracterização ou approval testing para comportamento observado.
3. Exploração para descobrir regras e inconsistências.
4. Diferencial entre versão antiga e candidata.
5. Extrair propriedades e casos menores antes de refatorar.

Não congele defeitos conhecidos como comportamento desejado. Marque exceções e substitua snapshots amplos por oracles específicos conforme o entendimento aumenta.

### Dados e pipelines

1. Contrato/schema na entrada e saída.
2. Invariantes de completude, unicidade, referência e conservação.
3. Reconciliação entre estágios.
4. Metamórfico para transformações sem resposta exata.
5. Replay/backfill, idempotência e late arrivals.
6. Monitoramento de freshness, volume e distribuição em produção.

### Sistema distribuído crítico

1. Contratos e integração por fronteira.
2. Testes determinísticos de retry, idempotência e timeout.
3. Concorrência e consistência sob interleavings relevantes.
4. Fault injection em ambiente controlado.
5. Caos somente com estado estável, observabilidade, blast radius e abort condition.
6. Canário e rollback verificado na entrega.

## Escolher profundidade

Use mais de um método quando:

- métodos compartilham o mesmo ponto cego;
- impacto é alto e a evidência precisa ser independente;
- há diferença relevante entre ambiente isolado e integrado;
- exemplos cobrem casos conhecidos, mas o espaço é amplo;
- execução automatizada não avalia experiência, acessibilidade ou significado.

Pare de adicionar métodos quando o próximo teste repete o mesmo mecanismo, oracle e superfície sem reduzir risco material.

## Avaliar automatização

Automatize quando a verificação é repetível, o oracle é programável e o sinal será usado mais de uma vez. Mantenha humano quando a tarefa exige julgamento contextual, descoberta, percepção, conteúdo ou investigação aberta. Use abordagem híbrida quando automação prepara dados, percorre estados ou captura evidência e a pessoa avalia o resultado.

Não automatize apenas por frequência. Considere estabilidade da interface, custo de manutenção, tempo de feedback, criticidade e poder de diagnóstico.

## Registro da escolha

Para riscos importantes, registre uma linha curta:

```text
Risco: duplicar cobrança após timeout
Métodos: tabela de decisão + propriedade de idempotência + integração com storage real
Oracle: uma chave produz no máximo uma cobrança; retries devolvem o mesmo resultado
Não cobre: falha do provedor externo em produção
Complemento: canário com métrica de duplicidade e rollback
```

Uma seleção está pronta quando cada risco prioritário tem método, oracle, nível, ambiente e limitação explícitos.
