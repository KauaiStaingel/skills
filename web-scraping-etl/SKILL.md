---
name: web-scraping-etl
description: Planeje, implemente, revise e depure coleta web autorizada e pipelines ETL para RPAs. Use para APIs, feeds, HTML, JSON-LD, navegação com Scrapy ou Playwright, HTTP/HTTPS, proxies corporativos, limites de requisição, diagnóstico de anti-bot, paginação, checkpoints, qualidade e carga idempotente.
---

# Web Scraping e ETL

## 1. Definir o contrato da fonte

Identifique na tarefa e no repositório as URLs e caminhos em escopo, o acesso permitido, o responsável pela fonte, os campos e exemplos de saída, o volume, a frequência, a quota e seu escopo, o destino e a idade máxima aceitável do dado. Verifique os termos, o `robots.txt` e as regras de autenticação aplicáveis. Se um dado pessoal for necessário, registre a finalidade, a disponibilidade de base legal aplicável e a retenção definida para o projeto. Para dúvidas sobre detalhes reversíveis, explicite a hipótese. Peça esclarecimento sobre lacunas que impeçam acesso ou publicação corretos e avance com amostras locais enquanto isso.

## 2. Escolher a coleta mais simples que atende ao contrato

| Sinal na fonte | Abordagem |
|---|---|
| API documentada, feed ou exportação | Use o formato e a paginação documentados. Comece com o cliente HTTP já adotado no projeto, ou HTTPX em um novo coletor Python. |
| Dados já presentes no HTML | Procure JSON-LD ou outra representação estruturada compatível com a tarefa. Valide os campos contra a página, pois os metadados podem estar incompletos. Use seletores semânticos para o restante. |
| Muitas páginas HTML com navegação recorrente | Use Scrapy quando fila, deduplicação e limites de download justificarem a escolha. Delimite URLs, profundidade, páginas, bytes e duração. |
| Dados disponíveis apenas após renderização JavaScript | Use Playwright em um contexto isolado por sessão autorizada. Aguarde um seletor estável, um estado vazio explícito ou outro sinal verificável de carregamento. |
| CSV, XLSX ou PDF fornecido pela fonte | Use parser do formato. Valide tamanho e estrutura. Para PDF digitalizado, use OCR quando necessário e encaminhe resultados incertos para revisão. |

Registre uma amostra e a forma de acesso escolhida. Use alternativas observadas e permitidas, sem trocar automaticamente para navegador, proxy ou outro canal em resposta a uma negativa de acesso.

## 3. Implementar a política HTTP/HTTPS

- Reutilize o cliente e o pool. Prefira HTTPS com verificação de certificado e hostname. Quando a rede exigir uma CA interna, configure a CA aprovada. Restrinja redirecionamentos ao escopo esperado, limite o tamanho da resposta e impeça destinos internos não autorizados quando URLs vierem de fora da configuração.
- Configure timeouts de conexão, leitura e pool, limite total do job e identificação consistente da integração. Proteja cookies, tokens, credenciais de proxy e arquivos de sessão. Remova segredos de logs, URLs registradas e amostras.
- Controle taxa, concorrência e retentativas separadamente. Quando vários workers compartilham a mesma quota, coordene o limite e o período de espera entre eles. Mantenha uma única camada responsável pelas retentativas. Aplique backoff com jitter, orçamento de tentativas e prazo total a leituras elegíveis com falhas transitórias.
- Use saída direta por padrão. Configure proxy corporativo ou IP de saída fixo quando exigido pelo ambiente ou pela parceria. Monitore falhas de proxy e da origem separadamente. Para bloqueios em fontes próprias ou parceiras, alinhe canal oficial, credencial de integração ou lista de permissão com o responsável.
- Use requisições condicionais quando a fonte oferecer `ETag` ou `Last-Modified`. Respeite as regras de cache e isole respostas por conta e variante de conteúdo.

| Resposta | Tratamento |
|---|---|
| `200` com estrutura esperada | Valide tipo, conteúdo e esquema antes de extrair. |
| `200` com página de login, desafio ou HTML inesperado | Classifique a resposta. Suspenda a publicação e preserve a última carga válida. Em caso de desafio, pause a coleta da fonte. |
| `304` | Registre a verificação e reutilize o resultado correspondente à mesma representação. |
| `401` / `407` | Diagnostique autenticação da fonte ou do proxy, respectivamente. |
| `403` ou desafio anti-bot | Pause a fonte, registre horário e identificador da resposta quando disponível e encaminhe a revisão do acesso. Mantenha a suspensão até a resolução. |
| `404` | Registre a ausência e aplique a regra de remoção definida para a fonte. |
| `429` | Respeite `Retry-After` em segundos ou data HTTP. Se ausente, reduza a taxa e reprograme dentro do orçamento. |
| `5xx` elegível ou timeout transitório | Retente leituras seguras dentro do orçamento. Respeite `Retry-After` quando presente. Pause a fonte em falha persistente e teste a retomada com tráfego limitado. |

## 4. Extrair, transformar e publicar com retomada

1. **Paginar.** Siga a condição de término da fonte. Trate cursores como opacos, mantenha filtros consistentes e detecte tokens repetidos ou expirados. Uma página vazia pode ter continuação. Em coleta por data, use sobreposição quando houver atraso de atualização e deduplique por identidade e versão.
2. **Registrar a origem.** Associe `run_id`, fonte, lote, horário de coleta e versão do parser. Retenha o bruto somente quando adequado e autorizado, com prazo e controle de acesso. Mantenha o parser separado da rede para reprocessar amostras ou lotes.
3. **Normalizar e validar.** Converta datas, moedas e unidades de forma explícita. Valide campos obrigatórios, tipos, identidade, volume e completude. Registre rejeições com motivo. Coloque em quarentena lotes suspeitos e preserve a publicação anterior. Interprete ausências em snapshots como remoção somente após confirmar que a coleta válida está completa.
4. **Publicar de forma idempotente.** Use chave única, como fonte e ID do item. Se usar upsert, aplique uma regra de versão para evitar sobrescrever informação recente. Mantenha chamadas de rede fora da transação de carga. Confirme o checkpoint com a carga na mesma transação quando possível. Quando estiverem separados, confirme o checkpoint após a carga e permita repetir o lote.
5. **Coordenar workers quando necessário.** Impeça avanço concorrente do mesmo cursor com atualização condicional ou coordenação por fonte. No RabbitMQ, envie ACK após persistir um resultado recuperável e trate reentregas pela identidade do lote. Considere transactional outbox quando a carga e a intenção de publicar um evento precisarem do mesmo commit.

## 5. Verificar e operar

- Teste com fixtures ou servidor local. Cubra resposta válida, vazio legítimo, HTML alterado, `304`, `429`, desafio, cursor repetido, snapshot incompleto e repetição do lote após falha de checkpoint. Para falhas, verifique o resultado publicado, o checkpoint e o motivo registrado.
- Se a tarefa autorizar teste ao vivo, rode uma amostra pequena dentro dos limites declarados antes de aumentar o volume. Registre métricas de latência, classes de status, retentativas, desafios, volume e idade do dado. Use IDs individuais em logs ou traces e dimensões de baixa cardinalidade para métricas.
- Em operação, identifique como pausar, retomar e reprocessar por fonte. Separe a última verificação bem-sucedida da última alteração do conteúdo. Um catálogo diário deve publicar um snapshot completo e válido ou preservar o anterior e registrar a causa da interrupção.
- Entregue a decisão de coleta, o esquema e destino da saída, a política de falhas e os cenários verificados. Em código existente, reaproveite o cliente, os componentes de ingestão e as convenções do projeto.

## Referências

- [webscraping-expert, de Gabriel Greco](https://github.com/gabrielgreco1/skills/tree/main/webscraping-expert) para a estrutura de descoberta, extração e confiabilidade.
- [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html), [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) e [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111.html) para regras de crawler, HTTP e cache.
- [HTTPX](https://www.python-httpx.org/advanced/clients/), [Scrapy](https://docs.scrapy.org/en/latest/topics/autothrottle.html) e [Playwright](https://playwright.dev/python/docs/locators) para clientes HTTP, controle de coleta e renderização.
- [Google SRE](https://sre.google/sre-book/addressing-cascading-failures/) e [Stripe](https://docs.stripe.com/rate-limits) para orçamento de retentativas e limites de taxa e concorrência.
- [Apache Airflow](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html) e [RabbitMQ](https://www.rabbitmq.com/docs/confirms) para reexecução, entrega e confirmações.
