# Produção e entrega vetorial

## Formato principal

SVG é o artefato canônico para zoom sem perda porque formas, linhas e texto continuam vetoriais. O arquivo deve conter:

- `xmlns="http://www.w3.org/2000/svg"`;
- `viewBox="0 0 largura altura"`;
- dimensões naturais coerentes com o viewBox;
- título e descrição acessível;
- texto como `<text>`;
- estilos locais ou incorporados;
- nenhuma dependência remota necessária para renderizar.

Evite fontes remotas, imagens raster incorporadas, filtros pesados e coordenadas negativas fora do viewBox.

## Fonte editável por modo

| Modo | Fonte recomendada | Saída |
|---|---|---|
| Fluxograma clássico | `.flow.json` do renderer incluído | SVG |
| Mermaid | `.mmd` ou bloco Markdown | SVG via Mermaid CLI/editor |
| PlantUML | `.puml` | SVG via PlantUML |
| Graphviz | `.dot` | SVG via Graphviz |
| D2 | `.d2` | SVG via D2 |
| BPMN | `.bpmn` XML | SVG/PDF do modeler e XML executável quando aplicável |

Escolha a tecnologia já usada pelo projeto quando ela atender ao pedido. Não introduza uma dependência apenas por preferência estética.

## PNG auxiliar

Gere PNG somente quando uma plataforma não aceitar SVG ou quando o usuário pedir preview raster.

- Renderize diretamente do SVG na dimensão final.
- Use escala 2× para telas de alta densidade ou 4× para impressão e recorte.
- Não redimensione um PNG pequeno.
- Mantenha o SVG junto do PNG.
- Confirme transparência ou fundo antes da exportação.

## PDF

Use PDF vetorial para impressão, aprovação ou arquivamento. Confirme tamanho da página, orientação e margens; diagramas muito largos podem exigir página personalizada ou divisão em pranchas.

## Imagens de referência

Ao converter um fluxograma recebido como imagem:

1. transcreva nós e conexões;
2. marque trechos ilegíveis como incerteza;
3. reconstrua formas e texto vetorialmente;
4. compare a estrutura, não apenas a aparência;
5. não incorpore a imagem original como fundo na entrega final, salvo pedido explícito.
