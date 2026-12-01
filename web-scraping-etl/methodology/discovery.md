# Descoberta da fonte

## Investigar em ordem de custo

1. Procure na documentação e na navegação da fonte links para API, exportação, dados abertos, feed ou download. Compare atualização, cobertura, filtros e quotas.
2. Em HTML permitido, compare o conteúdo devolvido pelo servidor com o que aparece após renderização. Procure JSON-LD, microdados, RDFa, OpenGraph, tabelas e estado estruturado explicitamente publicado.
3. Use sitemap e navegação para delimitar URLs representativas quando isso estiver em escopo. Verifique o robots.txt separadamente. IDs e links encontrados entram na fronteira somente depois da validação de escopo.
4. Em aplicações próprias ou em integração acordada, inspecione a ação necessária em DevTools para identificar qual API documentada ou autorizada entrega o dado. Registre método, tipo de conteúdo, forma da paginação e um exemplo sanitizado de estrutura.
5. Use o navegador quando a sessão autorizada depende da interface, o DOM precisa de JavaScript ou o download exige um gesto esperado.

## HAR e evidência

Use HAR sanitizado apenas quando uma amostra menor não resolver. Revise também query strings, corpos, URLs assinadas, identificadores e dados pessoais, pois a exportação sanitizada não garante remover todo dado sensível. Prefira uma tabela de requisições e schemas reduzidos. Compare respostas pelo campo esperado e pelo status de acesso sem guardar tokens, cookies ou cabeçalhos de autenticação.

| Candidato | Formato | Cobertura | Atualização | Acesso | Limites | Decisão |
|---|---|---|---|---|---|---|
| Exportação do catálogo | CSV | Catálogo integral | Diária | Documentada | Arquivo por dia | Preferida se atende à janela |
| Página de produto | JSON-LD | Preço e título | Conforme página | Caminhos em escopo | Por origem | Complemento se o CSV omite preço |

Feche a descoberta com uma rota escolhida e lacunas conhecidas. Se faltar cobertura, registre quais campos ou períodos faltam e quais fontes documentadas foram consideradas. Se a fonte bloquear, registre o incidente e direcione o acesso ao responsável.

[Chrome DevTools Network](https://developer.chrome.com/docs/devtools/network/reference/) · [Schema.org ItemList](https://schema.org/ItemList)
