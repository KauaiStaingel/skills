# Runtime HTML

## Modelo de entrega

Por padrão, gere um `index.html` autocontido com HTML semântico, CSS e JavaScript no próprio arquivo. Use uma pasta `assets/` ao lado somente para mídia que não seja razoável incorporar.

Não introduza React, Vue, Reveal.js, bundlers, CDN ou etapa de build sem necessidade explícita. O deck deve abrir diretamente no navegador e funcionar offline.

## Estrutura semântica

```html
<main class="viewport">
  <div class="deck" aria-live="polite">
    <section class="slide is-active" aria-hidden="false">...</section>
    <section class="slide" aria-hidden="true">...</section>
  </div>
</main>
```

- Cada slide possui um título único, visível ou disponível para tecnologia assistiva.
- Somente o slide ativo fica visível e com `aria-hidden="false"`.
- Conteúdo decorativo usa `aria-hidden="true"`.
- Imagens informativas têm `alt`; imagens decorativas usam `alt=""`.

## Palco e escala

- Dimensão lógica: 1600 × 900.
- A `.deck` mantém essas dimensões e recebe `transform: scale(...)`.
- Calcule `scale = min(viewportWidth / 1600, viewportHeight / 900)` em carregamento e `resize`.
- Centralize o palco e aceite letterboxing quando a viewport não for 16:9.
- Use `overflow: hidden` no documento e no palco.
- Não reorganize o layout por breakpoint; escala preserva a composição. Crie variações responsivas somente quando o contexto realmente exigir consumo em telas pequenas.

## Navegação

O contrato é fixo:

| Tecla | Ação |
|---|---|
| `ArrowRight` | Próximo slide |
| `ArrowDown` | Próximo slide |
| `ArrowLeft` | Slide anterior |
| `ArrowUp` | Slide anterior |

- Use `keydown` e `preventDefault()` para essas teclas.
- Pare no primeiro e no último slide; não faça loop.
- Não navegue por clique, wheel, swipe, espaço, PageUp/PageDown ou controles visuais.
- Não crie botões de avançar, voltar ou tela cheia.
- Um indicador de progresso pode existir, desde que não seja interativo.

## Estado

Mantenha um índice numérico. Ao mudar:

1. remova `is-active` do slide anterior;
2. atualize `aria-hidden`;
3. adicione `is-active` ao atual;
4. atualize progresso e anúncio acessível;
5. preserve limites do array.

Evite roteamento ou histórico se isso não trouxer benefício solicitado.

## CSS e unidades

- Centralize tokens em `:root`.
- Use pixels no canvas lógico para previsibilidade de composição.
- Use `clamp()` apenas quando houver adaptação real, não como substituto da escala do palco.
- Resete margens de headings, parágrafos e figuras.
- Evite posicionamento absoluto para todo o conteúdo; use grid e flex como estrutura e absoluto apenas para camadas deliberadas.

## Motion

- A transição padrão pode usar opacidade e pequeno deslocamento.
- Não atrase navegação para esperar animações.
- Em `prefers-reduced-motion: reduce`, remova transições e animações.

## Impressão e PDF

Inclua `@media print` que:

- mostra todos os slides;
- remove escala e fundo externo;
- aplica `break-after: page`;
- preserva 16:9;
- oculta indicadores que não pertencem ao conteúdo.

Use `@page { size: 13.333in 7.5in; margin: 0; }` quando a ferramenta de exportação respeitar CSS paginado.

## Segurança e robustez

- Não execute código recebido como conteúdo.
- Escape texto inserido em HTML.
- Prefira SVG inline controlado ou assets locais.
- Não inclua trackers, analytics ou chamadas de rede não solicitadas.
