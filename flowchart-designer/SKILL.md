---
name: flowchart-designer
description: Criar, revisar e refinar fluxogramas profissionais, mapas de processo e diagramas de fluxo em SVG vetorial, com notação adequada, layout amplo, fonte editável e validação de legibilidade. Use quando o usuário pedir fluxograma, workflow, swimlane, processo visual, lógica com decisões ou a conversão de texto, requisitos ou imagem em diagrama; não use como substituto de ERD, wireframe, mapa mental ou gráfico estatístico quando esses forem o artefato correto.
---

# Flowchart Designer

Transforme processos e lógicas em diagramas que continuem legíveis em telas grandes, documentos e zoom profundo. Entregue sempre uma fonte editável e um SVG vetorial como artefato principal.

## Contrato central

- Preserve o processo fornecido. Não invente etapas, responsáveis, condições, SLAs ou integrações; identifique suposições quando precisar completar uma lacuna de baixo risco.
- Escolha a notação pela pergunta que o diagrama precisa responder. Fluxograma clássico não é substituto universal para BPMN, UML, DFD, C4, ERD ou máquina de estados.
- Use semântica visual consistente: início/fim, atividade, decisão, entrada/saída, armazenamento e subprocesso devem permanecer distinguíveis sem depender de cor.
- Produza um `.svg` com `viewBox`, texto vetorial e canvas dimensionado pelo conteúdo. Nunca entregue apenas PNG quando o usuário exigir zoom sem perda.
- Inclua a fonte editável (`.json`, `.mmd`, `.puml`, `.dot`, `.d2` ou `.bpmn`) ao lado do SVG.
- Prefira um fluxo dominante de cima para baixo ou da esquerda para a direita. Reduza cruzamentos, retornos longos e mudanças de direção.
- Quebre processos extensos em visão principal e subprocessos quando uma única página exigir texto pequeno, cruzamentos excessivos ou navegação mental difícil.
- Valide estrutura, fidelidade e pixels. Um SVG sintaticamente válido ainda pode ter sobreposição, rótulos cortados ou rotas ambíguas.

## Intake enxuto

Extraia do pedido: objetivo, audiência, escopo, estado atual ou futuro, nível de detalhe, participantes, decisões, exceções, idioma, identidade visual, formato e local de entrega.

Pergunte somente quando a resposta mudar materialmente a estrutura, por exemplo:

1. O diagrama representa o processo atual, o processo futuro ou ambos?
2. Quais participantes ou sistemas precisam aparecer e quem executa cada etapa?
3. O resultado será usado em documentação técnica, apresentação, operação ou automação?

Não repita perguntas já respondidas. Para critérios e defaults, leia [methodology/intake.md](methodology/intake.md).

## Escolher a linguagem visual

| Necessidade dominante | Escolha |
|---|---|
| Passos e decisões simples | Fluxograma clássico alinhado à ISO 5807 |
| Responsabilidade por pessoa, área ou sistema | Swimlane ou fluxograma multifuncional |
| Processo empresarial com eventos, mensagens ou execução | BPMN 2.0; DMN para regras extensas |
| Fluxo interno de software com concorrência | UML Activity |
| Troca temporal de mensagens | UML Sequence, não fluxograma clássico |
| Ciclo de vida persistente | UML State Machine |
| Movimento de dados e fronteiras de confiança | DFD |
| Estrutura de software | C4 |
| Entidades e cardinalidade | ERD |

Leia [standards/notation-selection.md](standards/notation-selection.md) antes de usar BPMN, UML, DFD, C4 ou outra notação especializada.

## Fluxo de trabalho

### 1. Fechar o modelo antes do desenho

Organize o conteúdo em uma lista de nós e conexões. Para cada decisão, registre pergunta, condições de saída e caminho padrão ou de exceção. Para cada atividade, registre responsável quando isso for relevante. Confirme que todo caminho iniciado termina, retorna de forma explícita ou fica marcado como continuação.

### 2. Definir hierarquia e escala

Escolha uma mensagem principal, um nível de abstração e uma direção dominante. Use uma visão geral para orientar e diagramas filhos para detalhes. Não reduza a tipografia para acomodar um processo que deveria ser dividido.

Leia [design/visual-system.md](design/visual-system.md) para grid, dimensões, formas, rótulos, conectores, cores, swimlanes e acessibilidade.

### 3. Produzir a fonte e o SVG

Para fluxogramas clássicos, use o gerador local sem dependências:

```bash
python3 flowchart-designer/scripts/render_flowchart.py processo.flow.json processo.svg
```

Comece por [assets/flowchart-spec.example.json](assets/flowchart-spec.example.json). Posicione nós em `row` e `col`; o canvas cresce automaticamente. O gerador suporta início, fim, processo, decisão, entrada/saída, armazenamento, subprocesso e documento.

Para BPMN, UML, C4, DFD e diagramas de sequência ou estado, use uma ferramenta que preserve a notação e exporte para SVG. Não desenhe símbolos apenas parecidos com o padrão. Leia [implementation/vector-delivery.md](implementation/vector-delivery.md) para escolher fonte, renderer, dimensões e formatos auxiliares.

### 4. Validar

Execute:

```bash
python3 flowchart-designer/scripts/validate_flowchart.py processo.svg --source processo.flow.json
```

Corrija todos os erros e avalie os avisos no contexto. Depois abra o SVG, inspecione o diagrama inteiro e aplique zoom em pelo menos 200% e 400%. Confira início, finais, decisões, loops, rótulos, cruzamentos, contraste e ausência de corte.

Use [qa/validation.md](qa/validation.md) durante o QA e [review/release-checklist.md](review/release-checklist.md) antes da entrega.

## Portões de qualidade

O fluxograma não está pronto quando qualquer condição aplicável for verdadeira:

- A notação não corresponde ao problema ou mistura linguagens sem legenda.
- Existe etapa, condição ou responsável inventado.
- Uma decisão não está formulada como pergunta ou possui saídas sem rótulo.
- Há caminho sem destino, nó inalcançável ou loop sem condição clara.
- O leitor precisa inferir a direção de uma seta ou o significado de uma cor.
- Linhas atravessam nós, rótulos ou outras linhas de forma ambígua.
- O texto foi reduzido para caber, está cortado ou depende de zoom excessivo para ser lido.
- O diagrama tenta combinar visão executiva, processo operacional e implementação detalhada na mesma página.
- O SVG não tem `viewBox`, título, descrição acessível ou fonte editável correspondente.
- O PNG, quando solicitado, é o único artefato ou foi ampliado a partir de uma imagem pequena.
- O resultado não foi inspecionado integralmente após a renderização.

## Entrega

Informe a notação escolhida, o escopo, os arquivos-fonte, o SVG principal, formatos auxiliares e as validações realizadas. Mostre o SVG ao usuário quando o ambiente permitir. Registre lacunas ou decisões de modelagem que ainda dependam de confirmação.

Consulte [references/sources.md](references/sources.md) quando precisar da base normativa e das referências de mercado usadas pela skill.
