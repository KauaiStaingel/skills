# HTTP, HTTPS e proxies

## Configurar o cliente

- Reutilize HTTPX Client, Requests Session ou o cliente adotado pelo projeto. Configure pool e timeouts de conexão, leitura, escrita quando aplicável e espera pelo pool. Defina também um prazo total do job e um limite de bytes por resposta, inclusive após descompressão.
- Use HTTPS com validação de hostname e certificado. Para CA corporativa aprovada, configure o contexto de confiança explicitamente. Trate falhas de certificado como erro de fonte ou configuração.
- Configure um User-Agent identificável quando apropriado. Defina Accept e idioma conforme a representação desejada. Preserve cookies e autenticação apenas no contexto da conta e origem autorizadas.
- Controle destinos e esquemas. Para URLs vindas de páginas ou usuários, valide parsing, host e porta e cada redirecionamento. Use controles de saída para impedir acesso a destinos internos ou de metadados fora do escopo, inclusive após resolução DNS. Nunca envie credenciais a uma origem de redirecionamento diferente sem configuração explícita.
- Aplique limites de taxa antes de despachar solicitações. Mantenha limite de concorrência separado. Para fontes com validação de cache, registre ETag ou Last-Modified por variante e use requisições condicionais. Trate 304 como verificação de uma representação conhecida, com respeito a Cache-Control, Vary e isolamento por conta.

## Decidir o caminho de rede

| Opção | Uso típico | Verificar |
|---|---|---|
| Direto | Integração com acesso normal | Origem observada, política de saída e latência |
| NAT/IP fixo | Parceiro exige origem previsível | Allowlist combinada, disponibilidade e custo |
| Proxy corporativo | Auditoria e política de tráfego | CA aprovada, autenticação, logs e falhas de rede |
| Saída regional aprovada | Validação de conteúdo para região prevista em contrato | Variante correta, residência dos dados e custo |

Em HTTPS, CONNECT pode estabelecer o túnel até a origem. O proxy pode fazer parte da fronteira de confiança, em especial quando há inspeção TLS. Use segredo gerenciado, configuração por fonte, logs sanitizados e medição separada da latência e dos erros do proxy. Classifique 407 como autenticação do proxy. Mantenha decisões sobre quota e bloqueio independentes do caminho de saída.

## Selecionar ferramentas

Use Requests ou HTTPX para poucas rotas controladas. Considere HTTPX AsyncClient quando o processo já é assíncrono e a quota permite concorrência, com semáforo e limite de taxa próprios. Use Scrapy para fronteira de URLs, dedup e persistência do crawl. AutoThrottle adapta o intervalo pela latência. Ele complementa a quota configurada e o controle distribuído.

[HTTPX](https://www.python-httpx.org/advanced/clients/) · [HTTPX Proxies](https://www.python-httpx.org/advanced/proxies/) · [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111.html) · [OWASP SSRF](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)
