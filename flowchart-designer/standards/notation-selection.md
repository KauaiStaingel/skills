# Seleção de notação

## Fluxograma clássico

Use para sequência, decisões e loops simples. Preserve a semântica visual consolidada:

- início/fim: terminador;
- atividade: retângulo;
- decisão: losango;
- entrada/saída: paralelogramo;
- armazenamento: cilindro;
- subprocesso: retângulo com barras laterais;
- documento: retângulo com base ondulada;
- direção: conectores com seta.

Não use variações decorativas que façam duas formas semanticamente diferentes parecerem iguais.

## Swimlane

Use lanes quando a pergunta “quem faz?” for relevante. Cada atividade deve pertencer a exatamente uma lane. Uma seta cruzando lanes representa transferência de responsabilidade; destaque o conteúdo transferido quando isso evitar ambiguidade.

Não use lanes apenas para colorir departamentos se a responsabilidade não for parte da análise.

## BPMN 2.0

Use BPMN quando eventos, mensagens, paralelismo, participantes ou execução forem parte essencial do processo.

- Evento inicia, interrompe, espera ou termina comportamento.
- Atividade representa trabalho.
- Gateway controla divergência e convergência.
- Sequence flow permanece dentro de um pool.
- Message flow conecta participantes em pools diferentes.
- Lane organiza responsabilidade dentro do participante.

Use DMN para decisões com muitas regras; não transforme uma tabela de decisão em dezenas de gateways.

Para automação, modele para o motor de destino e valide no modeler correspondente. Compatibilidade visual com BPMN não prova executabilidade.

## UML

- **Activity:** comportamento interno, objetos e concorrência.
- **Sequence:** ordem temporal de chamadas e mensagens.
- **State Machine:** estados, eventos, guardas e transições.

Não converta uma interação temporal em fluxograma se ordem, participantes, timeout ou resposta forem a informação principal.

## DFD

Use DFD para mostrar entidades externas, processos, data stores, fluxos e fronteiras de confiança. Rotule o conteúdo do dado, não apenas “envia” ou “usa”. Em threat modeling, mostre onde o nível de confiança muda.

## C4 e ERD

C4 responde à estrutura e aos relacionamentos de arquitetura; ERD responde a entidades e cardinalidades. Ambos podem complementar um fluxo, mas não são fluxogramas.

## Mistura de notações

Prefira diagramas separados. Quando uma combinação for necessária:

1. mantenha uma notação principal;
2. use poucos elementos auxiliares;
3. inclua legenda;
4. explique a semântica das linhas;
5. não reutilize a mesma forma com dois significados.
