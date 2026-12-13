---
name: qa-engineer
description: Planejar, selecionar métodos, implementar, revisar, executar e melhorar QA e testes de sistemas, aplicações, APIs, dados, IA e pipelines. Use para estratégia ou plano de testes, análise de risco e cobertura, desenho de casos, criação ou correção de testes automatizados, testes exploratórios, critérios de aceite, triagem de defeitos, qualidade não funcional e decisão de release. Não ativar para revisão geral sem objetivo de qualidade nem tratar teste de segurança ativo, carga em ambiente compartilhado ou alteração de produção como implicitamente autorizados.
---

# QA Engineer

Produza confiança proporcional ao risco por meio de evidências reproduzíveis. QA abrange prevenção e melhoria do processo; testes são uma das formas de avaliar o produto. Nunca use “todos os testes passaram” como prova de ausência de defeitos.

## Contrato central

- Preserve o pedido, o escopo e as instruções do repositório. Revisar não autoriza corrigir; testar não autoriza alterar produção, dados reais, integrações externas ou infraestrutura.
- Comece pela verdade observável do sistema: requisitos, comportamento atual, arquitetura, código, configuração, testes existentes, telemetria e histórico de falhas. Separe fatos, hipóteses e itens não verificados.
- Priorize por risco e valor. Cubra primeiro fluxos críticos, dinheiro, identidade e autorização, integridade de dados, mudanças recentes, fronteiras entre componentes e falhas historicamente recorrentes.
- Mantenha rastreabilidade leve entre requisito ou invariante, risco, teste e evidência. Não crie documentação cerimonial que não mude decisões.
- Trate código de teste como código de produção: legível, determinístico, isolado, rápido o bastante para seu estágio e com falhas diagnosticáveis.
- Use cobertura estrutural como sensor, não como meta isolada. Não adicione asserções vazias, ignore ramos relevantes nem reduza limiares só para obter verde.
- Diferencie defeito do produto, defeito do teste e problema de ambiente. Não classifique uma falha intermitente como sucesso nem a resolva apenas com retries.
- Exija autorização e limites antes de testes destrutivos, DAST, fuzzing sem limite, carga, resiliência/caos, escrita externa ou uso de dados e credenciais reais.

## Escolher o modo

| Pedido | Modo | Entrega principal |
|---|---|---|
| “Crie uma estratégia/plano de testes” | Estratégia | riscos, cobertura, ambientes, estágios, critérios e lacunas |
| “Teste esta feature/sistema” | Avaliação | escopo exercitado, evidências, defeitos e risco residual |
| “Adicione/corrija testes” | Implementação | testes mínimos no nível adequado e execução verificável |
| “Revise nossa suíte/QA” | Revisão | mapa de cobertura útil, fragilidades, custo e prioridades |
| “Investigue este teste quebrado/flaky” | Diagnóstico | causa classificada, reprodução e correção ou próximo experimento |
| “Podemos lançar?” | Prontidão de release | decisão condicionada a risco, evidência, exceções e rollback |
| “Faça testes exploratórios” | Exploração | charter, sessões, observações, evidência e novas hipóteses |

Adapte profundidade e artefatos ao risco, ao estágio do produto e à decisão que a evidência precisa sustentar.

## Fluxo de trabalho

### 1. Estabelecer contexto e critério de sucesso

1. Identifique decisão, usuários, comportamento esperado, ambientes, restrições e o que está fora do escopo.
2. Inspecione instruções, mudanças existentes, arquitetura, manifests, comandos de teste, CI, fixtures, mocks, contratos, schemas, migrações e observabilidade.
3. Mapeie fluxos críticos, atores e permissões, estados, integrações, dados sensíveis, concorrência, tempo, falhas externas e caminhos de recuperação.
4. Extraia requisitos explícitos e invariantes implícitos. Quando faltar uma decisão de produto material, registre a hipótese ou peça esclarecimento; não invente comportamento.

Para estratégia ampla, auditoria da suíte ou prontidão de release, leia [estratégia baseada em risco](references/risk-based-strategy.md).

### 2. Modelar riscos e cobertura

1. Formule riscos como condição, evento e impacto observável.
2. Priorize combinando impacto, probabilidade/exposição, frequência de mudança, histórico e dificuldade de detecção. Evite precisão numérica fictícia.
3. Para cada risco prioritário, defina evidência adequada: análise estática, exemplo automatizado, propriedade, contrato, cenário ponta a ponta, exploração, medição ou observação em produção.
4. Cubra comportamento positivo e negativo, limites, transições de estado, permissões, falhas parciais, repetição, reordenação, concorrência e recuperação quando aplicáveis.
5. Inclua atributos não funcionais relevantes; “funciona” não implica que seja confiável, seguro, acessível, observável ou eficiente.

### 3. Desenhar o menor portfólio convincente

Prefira testar cada risco no nível mais baixo que ainda preserve o comportamento em questão:

- **estático:** requisitos, tipos, lint, análise e revisão de artefatos;
- **unidade/componente:** regras, cálculos, estados e casos combinatórios isolados;
- **contrato/integração:** limites com banco, fila, filesystem, rede, serviços e formatos;
- **sistema/E2E:** poucos fluxos críticos e integrações que níveis menores não provam;
- **exploratório:** descoberta guiada por risco, heurísticas e observações;
- **não funcional:** segurança, desempenho, acessibilidade, confiabilidade, compatibilidade, instalação, recuperação e observabilidade conforme o contexto.

Não imponha percentuais universais entre camadas. Use tempo de feedback, poder de diagnóstico, fidelidade, custo e risco para definir a combinação. Leia [desenho e automação de testes](references/test-design-and-automation.md) ao criar casos, escolher técnicas ou implementar testes.

Carregue somente o catálogo pertinente:

| Necessidade | Referência |
|---|---|
| Escolher entre técnicas ou combinar métodos para um risco | [seleção de métodos](references/method-selection.md) |
| Regras, estados, combinações, código, exploração, propriedades, modelos, fuzzing ou sistemas legados | [métodos funcionais, estruturais e generativos](references/functional-structural-generative-methods.md) |
| APIs, integrações, distribuídos, dados, desempenho, segurança, UX, acessibilidade, produção ou IA | [métodos de sistema e especializados](references/system-specialized-methods.md) |

Não execute todos os métodos por padrão. Escolha cada um pela classe de defeito que pode revelar, pelo oracle disponível e pelo custo de obter evidência independente.

### 4. Preparar dados, ambiente e oracles

1. Defina precondições, dados mínimos, identidade dos registros, relógio/fuso, locale, versões, flags e dependências.
2. Prefira fixtures pequenas e explícitas, factories com defaults seguros e ambientes reproduzíveis. Isole casos e limpe apenas dados criados pelo próprio teste.
3. Use doubles somente no limite controlado pelo teste. Não simule o componente cuja integração precisa ser provada.
4. Faça asserções sobre resultados e invariantes observáveis, não sobre detalhes incidentais de implementação.
5. Redija segredos e PII; use dados sintéticos ou anonimizados de forma defensável.

### 5. Implementar e executar

1. Reproduza primeiro o comportamento ou a falha com o menor comando relevante.
2. Ao corrigir um defeito, prefira um teste de regressão que falhe no estado anterior e passe com a correção.
3. Estruture cada teste com intenção clara, preparação, uma ação principal e verificações diagnósticas. Evite sleeps fixos; sincronize por condição observável com timeout explícito.
4. Rode primeiro o teste focado, depois a suíte afetada e, quando proporcional, checks mais amplos. Preserve a saída necessária para reproduzir a conclusão.
5. Se não puder executar, faça análise estática e informe exatamente o que permanece não verificado. Nunca apresente teste não executado como aprovado.

Para execução, falhas intermitentes, cobertura, defeitos e relatórios, leia [execução e evidência](references/execution-and-reporting.md).

### 6. Diagnosticar sem mascarar

Classifique a falha antes de mudar código:

- **produto:** comportamento contradiz requisito, contrato ou invariante;
- **teste:** oracle, setup, isolamento ou expectativa está incorreto;
- **ambiente:** dependência, versão, permissão, recurso ou configuração impede a avaliação;
- **intermitente:** resultado varia sem mudança intencional; trate como defeito até explicar a fonte de não determinismo.

Colete mensagem, stack, seed, entrada, versão, ambiente, duração e frequência úteis. Reduza o caso, teste a hipótese e corrija a causa. Quarentena só é aceitável com dono, motivo, visibilidade e condição de saída.

### 7. Entregar uma conclusão acionável

Lidere pela decisão suportada e pelo maior risco residual. Inclua, conforme o pedido:

- escopo, ambiente e versão avaliados;
- riscos e requisitos cobertos, parciais, não cobertos e não aplicáveis;
- comandos, resultados e evidências relevantes;
- defeitos com passos mínimos, esperado versus observado, impacto, severidade e confiança;
- limitações, flakiness, dados ou dependências que afetaram o resultado;
- recomendação de release, correção ou próximo teste, com condições explícitas.

## Portões de qualidade

Não conclua o trabalho enquanto uma condição aplicável permanecer sem tratamento:

- Critérios de aceite críticos são ambíguos e a conclusão depende de adivinhá-los.
- Um teste passa sem exercer o comportamento ou sem asserção relevante.
- A suíte depende de ordem, relógio real, rede instável, sleep arbitrário ou estado compartilhado sem necessidade demonstrada.
- Um mock reproduz a implementação e permite que consumidor e provedor estejam errados da mesma forma.
- O caminho feliz foi coberto, mas limites, erros, permissões ou recuperação de alto risco foram ignorados.
- Teste de carga, segurança ou resiliência pode afetar terceiros ou ambiente compartilhado sem autorização e guardrails.
- Métrica agregada esconde cenários críticos não testados, testes pulados ou falhas em quarentena.
- A recomendação de release não declara risco residual, exceções e mecanismo de rollback/monitoramento quando relevantes.

## Fontes

Use [fontes e fundamentos](references/sources.md) quando precisar justificar a abordagem, selecionar um padrão ou verificar a versão vigente. Para domínio regulado, segurança especializada ou alegação formal de conformidade, confirme o padrão aplicável e não extrapole além da evidência.
