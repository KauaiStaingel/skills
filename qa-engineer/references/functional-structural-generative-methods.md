# Métodos funcionais, estruturais e generativos

Leia somente as famílias pertinentes ao risco. Cada método responde a perguntas diferentes; nenhum demonstra ausência de defeitos.

## Revisão e teste estático

### Revisão de requisitos, exemplos e critérios

Use antes de executar software para encontrar ambiguidades, conflitos, lacunas, termos não mensuráveis e casos sem resposta definida. Converta regras em exemplos e contraexemplos concretos; use conversas de três/quatro amigos quando produto, desenvolvimento, teste e operação precisam alinhar comportamento.

Não transforme exemplos em substitutos da regra geral. Registre decisões de negócio que alterem o oracle.

### Walkthrough, revisão técnica e inspeção

- **walkthrough:** autor conduz o artefato; útil para entendimento e feedback inicial;
- **revisão técnica:** pares avaliam correção, alternativas e riscos;
- **inspeção:** papéis, critérios, preparação, registro e follow-up mais formais para itens críticos.

Aplique a requisitos, modelos, código, migrações, IaC, runbooks, testes e observabilidade. Checklists devem refletir falhas reais do domínio, não substituir análise.

### Análise estática

Inclui compilador/tipos, lint, data-flow, análise de dependências, SAST, secrets, configuração e regras arquiteturais. É rápida e antecipada, mas produz falsos positivos e não prova comportamento em execução. Valide alcançabilidade e contexto antes de tratar alertas como defeitos.

## Técnicas baseadas em especificação

### Particionamento de equivalência

Divida entradas ou estados em classes que deveriam produzir comportamento equivalente. Escolha pelo menos um representante de classes válidas e inválidas; refine quando membros da classe seguem caminhos ou riscos diferentes.

Bom para validações, formatos, papéis, categorias e faixas. Fraco para interações entre fatores e sequências.

### Análise de valores-limite

Teste imediatamente abaixo, no e acima de cada fronteira, incluindo limites internos. Considere vazio, zero, um, máximo, overflow, arredondamento, precisão, datas, fuso, mudança de horário e tamanho de coleção.

Use limites de dois valores quando a fronteira simples basta e três valores quando ambos os lados precisam ser diferenciados. Combine com propriedades quando o domínio é grande.

### Tabela de decisão

Modele condições, combinações relevantes e ações esperadas. Simplifique regras impossíveis e equivalentes, mas preserve combinações de alto risco. Útil para preço, elegibilidade, autorização, roteamento e políticas.

Defina precedência quando várias regras se aplicam. Uma tabela incompleta revela lacunas de requisito antes de virar casos.

### Grafo causa–efeito

Represente causas booleanas, restrições e efeitos; derive uma tabela de decisão ou casos mínimos. Use quando relações lógicas são complexas demais para enumerar informalmente. Evite o custo em regras simples.

### Transição de estados

Modele estados, eventos, guardas, ações e transições válidas/proibidas. Selecione cobertura de estados, transições, pares de transições ou sequências de maior ordem conforme o risco.

Bom para workflows, sessão, pagamento, pedido, protocolo, lifecycle e retries. Inclua reinício, timeout, cancelamento, repetição e recuperação.

### Cenários, casos de uso e jornadas

Derive fluxo principal, alternativos, exceções e pós-condições a partir do objetivo do ator. Use para integração e aceitação; evite concentrar toda a combinatória no E2E. Extraia regras e limites para testes menores.

### Classificação tree/domain testing

Liste dimensões de entrada, classes por dimensão, constraints e combinações. Útil quando o domínio possui categorias hierárquicas ou muitas opções. Domain testing aprofunda fronteiras, pontos dentro/fora e interações entre variáveis.

### Teste combinatório t-way

Modele fatores, valores e restrições; gere combinações pairwise (2-way) ou de força maior conforme risco e evidência histórica. Use para configuração, browsers, permissões, flags, formatos e compatibilidade.

Pairwise não é sinônimo de cobertura suficiente. Aumente a força para grupos críticos, use variable-strength e inclua base choices/defaults. Revise combinações inválidas para não eliminar defeitos plausíveis por constraints erradas.

### Syntax/grammar-based testing

Derive casos válidos e inválidos de uma gramática, schema ou protocolo. Cubra produções, profundidade, recursão, tokens reservados, truncamento e violações estruturais. Bom para parsers, compiladores, arquivos, queries e mensagens.

## Técnicas estruturais

Use cobertura estrutural para encontrar caminhos não exercitados e avaliar testes; não a use sozinha para declarar correção.

### Statement e branch coverage

- **statement:** cada instrução executada ao menos uma vez;
- **branch/decision:** cada resultado de decisão exercitado.

Branch é mais forte que statement, mas ambos podem passar sem verificar resultado. Investigue branches críticos descobertos, não persiga 100% indiscriminadamente.

### Condition, multiple-condition e MC/DC

- **condition:** cada condição atômica assume verdadeiro e falso;
- **multiple-condition:** combinações de condições, com custo exponencial;
- **MC/DC:** cada condição demonstra efeito independente sobre a decisão.

Use em lógica crítica e domínios safety-critical quando exigido. Não alegue MC/DC apenas por branch coverage.

### Path e loop testing

Selecione caminhos independentes e ciclos com zero, uma, duas, valores típicos, limite e acima do limite. Cobertura completa de caminhos geralmente é inviável por loops e combinações; foque caminhos de risco e complexidade ciclomática.

### Data-flow testing

Examine definições, usos e caminhos definition–use de variáveis. Procure uso antes de definir, definição sem uso, sobrescrita, estado obsoleto e cleanup ausente. Útil para pipelines, estados mutáveis e recursos.

### Mutation testing

Introduza pequenas mudanças sistemáticas no código e rode a suíte. Um mutante sobrevivente pode indicar ausência de cobertura, oracle fraco ou mutante equivalente.

Use primeiro em módulos críticos com testes rápidos. Analise sobreviventes, exclua código gerado/irrelevante e evite transformar mutation score em meta cega. Mutation testing avalia a suíte; não substitui testes do produto.

## Técnicas baseadas em experiência

### Error guessing e fault attacks

Derive casos de histórico, tecnologias, incidentes e modos de falha conhecidos: nulo, duplicado, truncado, stale, ordem errada, permissões, timeout, clock skew e resource exhaustion. Documente a heurística para que o aprendizado seja reutilizável.

### Checklist-based testing

Use uma lista curta e específica ao contexto, mantida por evidências. Remova itens automatizáveis, genéricos ou sem ação. Checklists ajudam consistência, mas tendem a repetir defeitos conhecidos e precisam ser combinadas com descoberta.

### Exploratory testing

Projete, execute, avalie e aprenda simultaneamente. Defina charter, escopo, duração, heurísticas e evidência. Adapte o próximo experimento ao observado.

Use quando especificações são fracas, risco mudou, tempo é curto, UX importa ou automação deixou lacunas. Não é “clicar aleatoriamente”. Preserve notas suficientes para reproduzir descobertas materiais.

### Session-based test management

Estruture exploração em timebox com charter, setup, execução/investigação, notas e debrief. Registre cobertura, defeitos, perguntas, bloqueios e tempo aproximado em teste, investigação e setup. Métricas de sessão apoiam planejamento, não produtividade individual.

### Tours e heurísticas

Use perspectivas para provocar observações: jornada do usuário, dados, interrupções, permissões, histórico, configuração, consistência, acessibilidade e operação. Tours orientam atenção; não são listas de aprovação.

## Técnicas generativas e para o problema do oracle

### Teste parametrizado/data-driven

Execute a mesma regra com exemplos explícitos. Bom para tabelas pequenas, regressões e legibilidade. Quando a lista cresce sem critério, migre para partições, combinatório ou property-based.

### Property-based testing

Gere muitos valores de um domínio e verifique propriedades. Defina estratégias que produzam dados válidos e inválidos relevantes, preserve seeds/exemplos falhos e use shrinking para obter contraexemplo mínimo.

Propriedades comuns:

- round-trip: decodificar(codificar(x)) = x;
- idempotência: f(f(x)) = f(x) quando aplicável;
- conservação: total antes/depois mantém relação definida;
- monotonicidade e limites;
- equivalência entre implementação simples e otimizada;
- ausência de crash para entradas válidas;
- invariantes após sequências de operações.

Não escreva propriedades tautológicas nem gere quase sempre dados triviais. Cubra exemplos históricos explicitamente além da geração.

### Stateful/model-based testing

Defina um modelo de estados e comandos, gere sequências e compare sistema com modelo/invariantes. Bom para APIs, protocolos, coleções, workflows e sistemas com muitas ordens possíveis.

Mantenha o modelo mais simples e independente que a implementação. Controle setup/reset e reduza sequências falhas para torná-las diagnosticáveis.

### Metamorphic testing

Quando a resposta exata é difícil, defina como a saída deve mudar — ou permanecer — após transformar a entrada. Exemplos:

- reordenar entradas não altera resultado quando ordem é irrelevante;
- duplicar volume dobra um total aditivo;
- converter ida/volta preserva significado;
- adicionar dado irrelevante não altera classificação;
- aumentar recurso não deveria piorar capacidade sob condições definidas.

Valide a relação metamórfica com o domínio; uma relação falsa gera alarmes enganosos.

### Differential/back-to-back testing

Execute as mesmas entradas em duas implementações, versões, engines ou modelos e compare. Útil em migrações, compiladores, cálculos, serializadores e ML. Investigue divergências sem assumir que a referência está correta.

Normalize somente diferenças realmente irrelevantes; não apague sinais com tolerâncias largas.

### Fuzz testing

Gere ou mutacione grande volume de entradas para encontrar crash, hang, violação de memória, erro de parser, invariant breach e falha de segurança.

Escolha conforme o alvo:

- mutation-based para sementes existentes;
- generation/grammar-based para estrutura válida;
- coverage-guided para explorar novos caminhos;
- stateful/protocol/API fuzzing para sequências;
- dumb fuzzing apenas como baseline barato.

Instrumente crash, timeout, sanitizer e cobertura; mantenha corpus, deduplicate e minimize casos. Limite recursos e nunca faça fuzzing ativo em alvo externo sem autorização.

### Random/statistical testing

Amostre segundo distribuição explícita para estimar comportamento ou revelar casos variados. Registre seed e distribuição. Aleatoriedade sem modelo não garante representatividade; combine com estratificação e casos de borda.

### Symbolic/concolic execution

Explore caminhos resolvendo constraints simbólicas, às vezes misturando execução concreta. Útil para funções com branches e domínios finitos; sofre com path explosion, chamadas externas e estado complexo. Use de forma focada.

### Characterization, golden master e approval testing

Capture comportamento observado para detectar mudanças quando a especificação é incompleta. Revise e aprove diffs de artefatos estáveis. Bom para legado, renderização, serialização e migrações.

Redija dados voláteis, normalize apenas ruído comprovado e evite snapshots gigantes. O baseline descreve o passado; não prova que ele está correto.

### Fault seeding

Insira defeitos conhecidos de forma controlada para avaliar se processo, testes ou monitoramento os detectam. Remova todos os seeds e não confunda com mutation testing automatizado. Útil para exercitar detecção ponta a ponta e treinamento, com isolamento rigoroso.
