# Sistema visual e layout

## Canvas e escala

- Entregue SVG como formato principal.
- Use `viewBox` cobrindo o conteúdo inteiro e dimensões naturais proporcionais ao layout.
- Comece em pelo menos 1600 × 1000 para diagramas comuns; aumente o canvas, não diminua o texto, quando o processo crescer.
- Preserve margem externa de ao menos um espaçamento de grid.
- Use texto real no SVG, não texto rasterizado.

## Direção e grid

- Use top-to-bottom para processos narrativos e documentos verticais.
- Use left-to-right para timelines, integrações e telas widescreen.
- Mantenha nós principais alinhados a um grid.
- Reserve mais espaço ao redor de decisões, loops e convergências.
- Coloque caminhos comuns na direção dominante e exceções nas laterais.

## Formas e dimensões

- Use dimensões consistentes para elementos do mesmo tipo.
- Expanda altura para rótulos maiores antes de reduzir a fonte.
- Quebre rótulos em linhas semanticamente naturais.
- Use no máximo uma frase curta dentro do nó; detalhes pertencem a nota, legenda ou documentação associada.

## Conectores

- Prefira segmentos ortogonais ou curvas suaves consistentes.
- Evite diagonais atravessando o diagrama.
- Não deixe a linha tocar texto ou atravessar um nó.
- Use uma seta por relacionamento dirigido.
- Posicione o rótulo próximo do primeiro segmento após uma decisão, quando possível.
- Em retornos, roteie o loop pela borda externa e rotule a condição de repetição.

## Cor

Cor reforça hierarquia; forma e texto carregam o significado.

- Fundo geral claro ou escuro com contraste estável.
- Uma cor primária para o caminho principal.
- Cores de estado ou risco somente quando acompanhadas de texto, ícone ou padrão.
- Evite arco-íris categórico sem necessidade.
- Garanta contraste mínimo de 4,5:1 para texto comum e 3:1 para formas necessárias à compreensão.

## Tipografia

- Use família sem serifa legível e fallback do sistema.
- Mantenha pelo menos 16 px no canvas natural; 18–22 px é preferível para nós.
- Use peso e tamanho para hierarquia, não muitas famílias.
- Preserve caixa normal; texto totalmente em maiúsculas reduz a leitura de rótulos longos.

## Título, legenda e metadados

O diagrama deve poder circular fora do documento original. Inclua:

- título específico;
- escopo ou subtítulo curto;
- legenda quando símbolos, cores ou linhas não forem autoexplicativos;
- versão, responsável ou fonte quando a governança exigir.

## Acessibilidade

- Adicione `<title>` e `<desc>` ao SVG e associe-os com `aria-labelledby`.
- Não dependa apenas de cor.
- Mantenha ordem lógica no conteúdo textual do SVG.
- Forneça uma descrição textual equivalente para processos complexos.
- Verifique o resultado em escala de cinza e com zoom.
