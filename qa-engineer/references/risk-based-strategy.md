# Estratégia baseada em risco

Leia este guia para criar uma estratégia ou plano, revisar a maturidade de QA, mapear cobertura ampla ou decidir prontidão de release.

## Intake mínimo

Descubra o suficiente para escolher testes que mudem a decisão:

- produto, usuários e consequências de falha;
- versão/mudança em avaliação e comportamento esperado;
- arquitetura, fronteiras, dependências e dados;
- ambientes disponíveis e semelhança com produção;
- requisitos legais, contratuais, SLOs e políticas internas;
- histórico de incidentes, defeitos, flakiness e hotspots de mudança;
- cadência de entrega, orçamento de feedback e capacidade do time;
- observabilidade, rollback, feature flags e resposta a incidentes.

Não bloqueie uma tarefa estreita esperando um documento completo. Registre suposições e faça o plano evoluir com a evidência.

## Modelo de risco

Descreva cada risco com:

| Campo | Pergunta |
|---|---|
| Condição | Que estado, entrada ou mudança torna a falha possível? |
| Evento | O que pode dar errado de forma observável? |
| Impacto | Quem ou o que é afetado e com qual consequência? |
| Exposição | Com que frequência/alcance o caminho é usado? |
| Sinais | Como detectar antes e depois do release? |
| Controles | Que prevenção, teste, monitoramento ou rollback reduz o risco? |

Use categorias qualitativas quando os dados não sustentarem números. Explique por que um risco é prioritário; uma matriz colorida sem raciocínio não é evidência.

## Modelo de qualidade

Selecione apenas atributos materiais ao sistema. Use ISO/IEC 25010 como lembrete de completude, não como checklist obrigatório. Considere:

- adequação funcional e regras de negócio;
- eficiência, capacidade e uso de recursos;
- compatibilidade e interoperabilidade;
- interação, usabilidade e acessibilidade;
- confiabilidade, disponibilidade, tolerância e recuperação;
- segurança e privacidade;
- manutenibilidade, modularidade e testabilidade;
- adaptabilidade/portabilidade e segurança operacional quando aplicáveis;
- qualidade de dados, observabilidade e operabilidade, mesmo quando tratadas por modelos complementares.

Converta atributos escolhidos em critérios mensuráveis. “Rápido” não é um requisito; percentil, carga, janela, ambiente e orçamento são.

## Matriz leve de cobertura

Mantenha uma linha por risco ou requisito relevante:

| ID | Requisito/invariante | Risco | Evidência planejada | Nível | Estado | Resultado/artefato |
|---|---|---|---|---|---|---|
| Q-01 | Pedido não duplica cobrança | retry após timeout duplica débito | propriedade de idempotência + integração | componente/integração | planejado | — |

Estados úteis: planejado, implementado, aprovado, falhou, bloqueado, parcial, não aplicável. Evite “coberto” sem apontar a evidência.

## Portfólio e pipeline

Organize feedback do mais rápido e local ao mais fiel e custoso:

1. pre-commit/local: tipos, lint, estáticos e testes focados;
2. pull request: unidade, componente, contratos e integrações rápidas;
3. build/deploy candidato: migração, smoke, E2E crítico e segurança automatizada proporcional;
4. pré-release agendado: desempenho, compatibilidade, acessibilidade manual, recuperação e exploração quando necessários;
5. produção: canário, sintéticos, métricas, logs, traces e alertas, com rollback.

Posicione cada teste pelo tempo de resposta e pelo risco que controla. Testes lentos não devem atrasar o primeiro diagnóstico quando podem rodar em estágio posterior; testes críticos não devem ficar apenas em execução noturna.

## Critérios de entrada e saída

Defina condições observáveis, não rituais. Exemplos:

- build identificável e ambiente saudável;
- dados e contas de teste disponíveis;
- nenhum defeito aberto acima do apetite de risco, ou exceção aceita por responsável explícito;
- fluxos críticos aprovados na versão candidata;
- limites de desempenho, segurança e confiabilidade satisfeitos no ambiente declarado;
- falhas intermitentes abaixo do limite definido e sem ocultar caminho crítico;
- rollback, monitoramento e responsáveis prontos.

Uma decisão pode ser “go”, “no-go” ou “go condicionado”. Declare condição, dono, prazo e sinal de abortar.

## Métricas que ajudam decisões

Prefira tendências segmentadas a números isolados:

- tempo até primeiro feedback e duração por estágio;
- taxa de falha válida, flakiness e tempo de diagnóstico;
- defeitos escapados por severidade, área e causa-raiz;
- cobertura de riscos/requisitos críticos;
- idade e recorrência de defeitos;
- change failure rate e tempo de recuperação quando QA participa de releases;
- custo de manutenção e redundância da suíte.

Não use contagem de casos, percentual de automação ou cobertura de linhas como proxy único de qualidade ou produtividade individual.

## Formato de estratégia

Entregue somente seções úteis:

1. objetivo e decisão;
2. contexto, escopo e exclusões;
3. riscos priorizados e atributos de qualidade;
4. níveis/técnicas e matriz de cobertura;
5. ambientes, dados, ferramentas e responsabilidades;
6. pipeline, critérios e tratamento de falhas;
7. evidência, métricas e relatório;
8. lacunas, dependências, riscos residuais e próximos incrementos.
