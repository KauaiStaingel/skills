# Desenho e automação de testes

Leia este guia ao criar casos, selecionar técnicas, decidir o nível ou implementar automação.

## Selecionar e instanciar métodos

Use [seleção de métodos](method-selection.md) para partir do risco e [métodos funcionais, estruturais e generativos](functional-structural-generative-methods.md) ou [métodos de sistema e especializados](system-specialized-methods.md) para aplicar a técnica. Não confunda:

- **nível:** onde o teste observa o sistema, como unidade, integração ou E2E;
- **técnica:** como os casos são derivados, como limites, tabela de decisão ou propriedades;
- **objetivo:** que qualidade ou risco é avaliado, como regressão, desempenho ou acessibilidade;
- **execução:** manual, automatizada, contínua, agendada ou em produção.

Um teste pode combinar as quatro dimensões: por exemplo, teste de integração automatizado, derivado por transição de estados, com objetivo de resiliência.

Para cada caso, declare intenção, precondições mínimas, ação, oracle e cleanup. Um nome deve explicar o comportamento e a condição, não apenas o método chamado.

## Selecionar o nível

Use o nível mais baixo que detecta o risco sem remover o fenômeno:

| Fenômeno | Nível inicial provável |
|---|---|
| cálculo, validação, política, serialização pura | unidade/componente |
| schema, protocolo, banco, fila, filesystem, serviço | contrato/integração |
| wiring do deploy, autenticação real, jornada crítica | sistema/E2E |
| comportamento incerto ou risco emergente | exploratório |
| latência, saturação, acessibilidade, recuperação | teste não funcional dedicado |

Suba de nível apenas pelo que o nível anterior não consegue provar. Evite repetir toda a combinatória em E2E.

## Estrutura e oracles

- Use Arrange–Act–Assert ou Given–When–Then como forma de leitura, sem transformar cada teste em narrativa extensa.
- Uma ação principal e verificações coesas facilitam diagnóstico; múltiplas asserções são aceitáveis quando descrevem o mesmo resultado.
- Asserte saídas, efeitos persistidos, mensagens ou invariantes. Evite detalhes privados, ordem incidental e snapshots gigantes sem revisão.
- Para erros, verifique tipo/código e efeito; mensagens literais só quando fazem parte do contrato.
- Para coleções, explicite se ordem e multiplicidade são parte do requisito.
- Para async, aguarde uma condição observável com timeout e diagnóstico; não use sleep como sincronização.

## Doubles e contratos

Distinga stub, fake, spy e mock pelo papel, sem apego terminológico. Regras:

- simule dependências lentas ou fora do controle; não simule a unidade em teste;
- mantenha o double menor que o contrato real;
- valide contratos do consumidor e do provedor quando evoluem separadamente;
- conserve pelo menos um teste contra a implementação real da integração crítica;
- não faça mock de banco quando o risco é query, transação, constraint, migração ou concorrência;
- injete relógio, aleatoriedade e IDs para controlar não determinismo.

## Interfaces e sistemas distribuídos

Além do caminho feliz, teste quando aplicável:

- autenticação, autorização por objeto/tenant e expiração;
- compatibilidade de schema, campos desconhecidos/ausentes e versionamento;
- timeout, retry, backoff, circuit breaker e budgets;
- idempotência, duplicação, perda, reordenação e entrega tardia;
- concorrência, locking, atomicidade e consistência eventual;
- paginação, cursores, limites, rate limiting e respostas parciais;
- migração forward/backward, rollback e coexistência entre versões;
- correlação, logs, métricas e traces necessários para operar a falha.

## UI, mobile e acessibilidade

- Concentre E2E em jornadas críticas, wiring e comportamento realmente visível ao usuário.
- Teste lógica e estados de componentes abaixo da UI quando isso preserva o risco.
- Use seletores estáveis ligados a semântica/acessibilidade; não acople a classes cosméticas.
- Cubra teclado, foco, nome/papel/valor, contraste, zoom/reflow, mensagens de erro e leitores de tela conforme WCAG e público-alvo.
- Automação de acessibilidade encontra parte dos problemas; combine com avaliação humana informada e, quando possível, usuários com deficiência.
- Para mobile, considere ciclo de vida, permissões, interrupções, conectividade, versões de SO, tamanhos e consumo de recursos.

## Dados e pipelines

- Teste schema, tipos, constraints, completude, unicidade, referência, atualidade e regras de negócio.
- Diferencie vazio legítimo, ausência, parcial, duplicado, atrasado e corrompido.
- Verifique idempotência, checkpoint, retomada, late arrivals, backfill e publicação atômica.
- Compare totais, amostras estratificadas e invariantes entre origem, estágios e destino.
- Preserve o último resultado válido quando uma coleta/carga nova falhar validação.

## Qualidade não funcional

Defina objetivo, modelo de carga/falha, ambiente, métrica e limiar antes de executar:

- **desempenho:** baseline, carga, stress, spike, soak, capacidade e custo;
- **confiabilidade:** timeout, degradação, failover, backup/restore e disaster recovery;
- **segurança:** requisitos, análise estática, dependências, configuração e testes autorizados;
- **compatibilidade:** browsers, dispositivos, versões, formatos e interoperabilidade;
- **instalação/upgrade:** configuração limpa, migração, rollback e preservação de dados;
- **observabilidade:** sinais suficientes para detectar, localizar e responder.

Teste carga e caos com guardrails: alvo, janela, taxa, duração, volume, condição de parada, observação, responsável e rollback.

## Manutenibilidade

- Prefira builders/factories que expressem diferenças relevantes; evite fixtures globais misteriosas.
- Torne dados do caso visíveis perto do teste.
- Remova duplicação que obscurece intenção, mas não crie abstrações que escondem comportamento.
- Separe setup caro compartilhável de estado mutável por caso.
- Registre seed para testes aleatórios e reduza o contraexemplo quando houver falha.
- Exclua teste redundante quando outro nível oferece a mesma confiança com menor custo; preserve o teste superior quando ele prova integração adicional.

## Revisar a força do portfólio

Antes de adicionar mais casos, pergunte:

- Há uma classe de defeito importante sem método capaz de revelá-la?
- O oracle é independente ou apenas repete a implementação?
- Um caso superior pode virar propriedade, modelo, contrato ou teste de componente mais diagnóstico?
- Os métodos cobrem exemplos concretos e comportamento geral?
- Há evidência negativa, falhas parciais, recuperação e interações entre fatores?
- O custo de execução e manutenção é proporcional ao risco reduzido?

Prefira diversidade de mecanismos de detecção a grande volume de casos quase idênticos.
