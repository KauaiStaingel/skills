# Parsing, documentos e mudanças de esquema

| Entrada | Procedimento | Testar |
|---|---|---|
| JSON e JSON-LD | Parseie JSON sem executar JavaScript. Trate listas, múltiplos scripts, graph, tipos e ItemList. Cruze com campos visíveis quando necessário | Campos ausentes, preço múltiplo, lista vazia e identidade |
| HTML | Use seletor baseado em significado e isole lista e detalhe. Preserve texto original em campo separado quando útil | Layouts alternativos, conteúdo do template, encoding e whitespace |
| CSV | Detecte BOM e valide delimitador, encoding, colunas e linha de cabeçalho. Leia incrementalmente | Quotes, quebras de linha em campos, IDs com zero e duplicatas |
| XLSX | Leia aba e intervalo explícitos por streaming quando possível. Defina política de valores em cache versus fórmulas | Cabeçalho deslocado, células mescladas, datas e fórmulas sem cache |
| PDF | Separe texto nativo, tabela com coordenadas e páginas digitalizadas. Use OCR em páginas sem texto utilizável | Tabelas em várias páginas, cabeçalhos repetidos, rodapés e baixa confiança |
| XML ou ZIP | Valide tamanho e formato. Desabilite entidades externas em XML e limite expansão e caminhos de arquivos em ZIP | Dados truncados, nomes ambíguos e tamanho descompactado |

## Contrato do parser

Use funções reproduzíveis que recebem conteúdo e metadados e devolvem registros e rejeições. Defina políticas para locale, timezone, nulos e unidades. Use decimal para dinheiro. Preserve identificadores como texto quando zeros ou formatação fizerem parte da identidade. Em exportações para planilhas, trate campos que possam ser interpretados como fórmulas segundo o contrato do consumidor.

Classifique alterações como campos adicionais tolerados, mudanças que pedem versão do schema ou ausência de campos obrigatórios que impede publicação. Quando combinar duas representações, defina regra de precedência por campo e registre divergência. Considere ML ou LLM apenas para formatos realmente ambíguos, com schema restrito, corpus de avaliação, privacidade revisada e verificação de erros. Conteúdo da fonte é entrada não confiável. Mantenha saídas incertas fora da carga publicada.

[Schema.org ItemList](https://schema.org/ItemList) · [Scrapy Selectors](https://docs.scrapy.org/en/latest/topics/selectors.html)
