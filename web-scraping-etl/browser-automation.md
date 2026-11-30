# Automação de navegador

## Implementar Playwright quando necessário

1. Defina um contexto por sessão ou conta autorizada. Prefira login documentado ou perfil dedicado aprovado. Guarde o estado quando permitido como segredo com TTL, fora do Git. Trate MFA ou expiração que exija interação como um estado explícito.
2. Navegue para o caminho permitido. Aguarde o sinal de negócio, como tabela visível, linha com identidade ou marcador de vazio. Use selectors estáveis como papéis, labels e IDs conhecidos. Evite usar pausas fixas ou estado geral da rede como prova de completude.
3. Para paginação, aguarde mudança de chave/estado após cada ação e detecte estagnação. Para scroll infinito, aplique orçamento e deduplique IDs visíveis até o marcador de fim ou o critério validado. Em lista virtualizada, colete páginas conforme aparecem e preserve identidade.
4. Em iframe autorizado, selecione o frame pelo contexto esperado. Para downloads, aguarde o evento de download antes de acionar a interface, valide formato e tamanho, use caminho controlado e trate nomes vindos da fonte como dados.
5. Classifique sessão expirada, estado vazio, erro de carregamento e desafio como resultados distintos. Encerre contextos em finally. Armazene screenshot ou trace de erro apenas quando permitido e sanitize dados.

## Exemplo para uma fixture local

```python
from playwright.sync_api import expect

def catalog_rows(page):
    page.goto("http://127.0.0.1:8000/catalog", wait_until="domcontentloaded")
    table = page.get_by_role("table", name="Catálogo")
    expect(table).to_be_visible()
    expect(page.get_by_test_id("catalog-ready")).to_be_visible()
    return table.get_by_role("row").all_inner_texts()
```

O marcador catalog-ready precisa representar uma lista completa ou um vazio explícito no contrato de teste. Em produção, escolha uma condição equivalente que a fonte realmente ofereça. Separe testes de navegação dos testes do parser para reduzir custo.

[Playwright Locators](https://playwright.dev/python/docs/locators) · [Browser Contexts](https://playwright.dev/python/docs/browser-contexts) · [Downloads](https://playwright.dev/python/docs/downloads)
