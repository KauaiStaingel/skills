# Relatório técnico de descoberta e entrega

Use este formato na resposta ou no artefato pedido. Para diagnóstico ou trabalho exploratório, registre o que foi comprovado antes de recomendar implementação. Para produção, associe o relatório ao lote, versão do parser e destino. Use HTML ou outro arquivo quando solicitado ou quando for a forma mais útil de compartilhar o resultado.

## Estrutura

1. **Objetivo e escopo.** Fonte, períodos, campos, limites e tipo de entrega.
2. **Alternativas observadas.** Métodos considerados, amostra, cobertura e motivo de escolha.
3. **Extração.** Ferramenta, representação, paginação e evidências sanitizadas.
4. **Contrato de saída.** Identidade, campos, formatos, tabela ou artefato, classificação de dados e retenção.
5. **Contagens e qualidade.** Páginas esperadas e obtidas, registros vistos, válidos, rejeitados e duplicados. Distinga desconhecido de zero.
6. **Confiabilidade.** Como pausar, retomar e reprocessar. Diga quais falhas foram simuladas e o que foi verificado.
7. **Estado final.** Publicado, inalterado, parcial, pausado ou falhou. Indique última saída válida e se o cursor avançou.
8. **Lacunas verificadas.** Campos, fontes, hipóteses e testes ainda pendentes. Destaque limitações que mudam a interpretação.

## Exemplo

Um catálogo de parceiro ofereceu CSV integral e tela de consulta. O CSV incluiu os cinco campos contratados e evitou navegação por página. A execução observou quatro de quatro partes e publicou 1.250 registros únicos. Nenhum rejeitado. Um teste de replay repetiu o lote sem criar registros, e um snapshot incompleto preservou o catálogo anterior. A identidade de origem e a versão do parser constam no manifesto. Exemplo fictício para validar o formato.

Antes de concluir, confira se a cobertura foi demonstrada, se a classificação de vazio ou parcial está correta e se os testes reproduzem as garantias prometidas. Declare decisões tomadas por hipótese e cite as evidências disponíveis. Evite incluir segredos, HTML sensível ou links assinados.
