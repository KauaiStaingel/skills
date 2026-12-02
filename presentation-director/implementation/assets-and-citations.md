# Assets, autoria e citações

## Prioridade de assets

1. Materiais fornecidos pelo usuário.
2. Assets existentes no projeto ou marca.
3. Gráficos e diagramas criados a partir dos dados fornecidos.
4. Imagens com licença e origem verificáveis, quando pesquisa externa estiver autorizada.
5. Ilustração gerada, somente quando fizer sentido e estiver dentro do pedido.

Não use placeholders como entrega final.

## Organização

Para arquivo único, incorpore SVG e CSS pequenos. Para mídia maior, use:

```text
deck/
|-- index.html
`-- assets/
    |-- images/
    |-- data/
    `-- media/
```

Use nomes descritivos, caminhos relativos e formatos amplamente suportados. Comprima imagens sem destruir legibilidade.

## Imagens

- Preserve proporção e use `object-fit` conscientemente.
- Não estique, pixelize ou recorte o sujeito importante.
- Verifique contraste quando houver texto sobre imagem.
- Registre autoria/licença quando necessário.
- Use `alt` que descreva a informação, não a aparência óbvia.

## Dados e fontes

Cada afirmação externa ou dado relevante deve apontar para fonte fornecida ou pesquisada. Em slides, use citação curta e legível; em apêndice, inclua referência completa ou link.

Uma fonte deve permitir responder:

- quem publicou;
- o que foi medido;
- qual período;
- qual universo ou amostra;
- quando foi acessada ou atualizada, se isso afetar validade.

Não cite uma página que não sustenta a afirmação. Não invente DOI, URL, autoria ou data.

## Conteúdo fornecido versus derivado

Marque internamente:

- **fornecido:** transcrito ou resumido dos materiais;
- **derivado:** cálculo reproduzível feito a partir dos dados;
- **interpretado:** conclusão ou recomendação construída sobre a evidência.

Quando um cálculo muda a decisão, confira a fórmula e explique a base.

## Fontes tipográficas e mídia remota

Prefira fontes de sistema para funcionamento offline. Se usar fonte customizada, valide licença, carregamento e fallback. Não dependa de CDN silenciosamente. Vídeos e áudios precisam de alternativa ou explicação caso não carreguem.
