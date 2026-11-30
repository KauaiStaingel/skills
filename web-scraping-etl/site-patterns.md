# Playbooks por padrão de fonte

| Padrão | Caminho principal | Validação e armadilhas |
|---|---|---|
| REST/OpenAPI | Use URL e credencial documentadas, filtros e paginação da API | Tokens opacos, ordenação, erros de negócio, campos opcionais e versão |
| GraphQL publicado | Use consultas documentadas e paginação de conexões | HTTP 200 pode incluir errors e data parcial. Valide pageInfo, limites e custo da consulta |
| OData | Use endpoint publicado e siga o nextLink retornado após validar escopo | Respeite filtros, tipos e timezone. Trate links de continuação como opacos |
| CKAN e dados abertos | Use catálogo para descobrir recurso, formato, versão e licença | IDs de recurso podem mudar. Compare última atualização e tamanho |
| ArcGIS Feature Service | Use uma camada publicada e a API de consulta documentada | Leia maxRecordCount e capabilities, valide referência espacial e completude |
| SDMX e PX-Web | Descubra dimensões, códigos e metadados da tabela antes de filtrar | Respeite limites de células. Mapeie unidade e flags, que podem mudar o sentido do valor |
| HTML renderizado pelo servidor | Extraia tabelas, links, JSON-LD ou seletores semânticos | Variações de categoria, idioma, preço, campos vazios e layouts de detalhe |
| SPA, Next.js ou SSR híbrido | Compare HTML inicial com DOM renderizado. Use dado estruturado publicado ou a UI permitida | Trate payloads internos de hidratação como detalhes instáveis. Aguarde sinais de conteúdo |
| Formulário institucional ou ASP.NET | Use exportação oficial ou fluxo normal da UI com uma sessão dedicada | Estado do formulário pertence à sessão. Valide filtros aplicados e página retornada |
| Tableau ou painel BI | Use recurso de exportação ou API disponível para a conta | Filtros, permissões, totalizações e amostragem podem diferir da visualização |
| RSS/Atom e sitemap | Use feed ou sitemap documentado para descobrir mudanças e links | Janela do feed é limitada. Guarde identidade estável e confirme entradas movidas |
| CSV, XML, XLSX, PDF ou ZIP | Faça streaming com limite e processe localmente | Encoding, separador, versões, paginação lógica, abas, anexos e duplicatas |

Antes de escalar, valide uma amostra por variação crítica. Inclua primeira e última página, lista vazia, filtros, formatos regionais e um documento fora do padrão. Se dados do resumo divergirem dos do detalhe, declare precedência por campo com base no contrato.

[Google AIP-158](https://google.aip.dev/158) · [GraphQL Pagination](https://graphql.org/learn/pagination/) · [CKAN API](https://docs.ckan.org/en/latest/api/) · [ArcGIS Feature Service](https://developers.arcgis.com/rest/services-reference/enterprise/query-feature-service-layer/)
