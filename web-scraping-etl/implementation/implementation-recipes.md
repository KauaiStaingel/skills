# Receitas de implementação

Use estes exemplos como módulos pequenos. Mantenha os formatos e as fronteiras transacionais do projeto existente.

## Cliente HTTP para uma integração conhecida

O exemplo prepara um cliente para uma origem HTTPS fixa e caminhos de catálogo definidos pelo aplicativo. O orquestrador consome a decisão de espera. A política de redirects, limites de bytes, validação de esquema e quota compartilhada é aplicada pelo projeto que chama este módulo.

```python
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
import os

import httpx


def retry_after_seconds(value, now):
    if not value:
        return None
    value = value.strip()
    if value.isascii() and value.isdecimal() and len(value) <= 12:
        return int(value)
    try:
        retry_at = parsedate_to_datetime(value)
    except (ValueError, OverflowError):
        return None
    if retry_at is None or retry_at.tzinfo is None:
        return None
    return max(0, (retry_at - now).total_seconds())


def make_client(origin):
    options = {
        "base_url": origin,
        "follow_redirects": False,
        "timeout": httpx.Timeout(10.0, connect=3.0, pool=2.0),
        "limits": httpx.Limits(max_connections=4, max_keepalive_connections=2),
        "headers": {"Accept": "application/json"},
        "trust_env": False,
    }
    proxy = os.getenv("CATALOG_APPROVED_PROXY")
    if proxy:
        options["proxy"] = proxy
    return httpx.Client(**options)


def classify_headers(response):
    if response.headers.get("cf-mitigated", "").lower() == "challenge":
        return "paused_access", None
    code = response.status_code
    if code in {429, 503}:
        wait = retry_after_seconds(
            response.headers.get("Retry-After"), datetime.now(timezone.utc)
        )
        return ("rate_limited" if code == 429 else "transient_failure"), wait
    if code in {401, 403}:
        return "paused_access", None
    if code == 407:
        return "proxy_authentication", None
    if code in {502, 504}:
        return "transient_failure", None
    if code == 304:
        return "unchanged", None
    if code == 200:
        return "validate_body", None
    return "unexpected_status", None
```

Os tempos e limites acima são ilustrativos. Em HTTPX, falhas no túnel também podem surgir como ProxyError, sem resposta HTTP disponível. Use streaming para limitar bytes. Para API JSON, verifique tipo, parse e assinatura do envelope. Um objeto sintaticamente válido ainda pode representar erro de negócio. Compare schema e campos obrigatórios antes de persistir.

## PostgreSQL com precedência

Para uma fonte que fornece versão monotônica por registro e uma chave única em (source_id, external_id), use staging com uma linha por chave. Deduplicate antes da transação. A coluna source_version precisa ser obrigatória. O exemplo mostra apenas o upsert, que deve rodar na mesma transação da atualização condicional do checkpoint quando a arquitetura permitir.

```sql
INSERT INTO catalog_item (source_id, external_id, source_version, payload)
SELECT source_id, external_id, source_version, payload
FROM catalog_stage
WHERE batch_id = :batch_id
ON CONFLICT (source_id, external_id) DO UPDATE
SET source_version = EXCLUDED.source_version,
    payload = EXCLUDED.payload
WHERE catalog_item.source_version < EXCLUDED.source_version;
```

Se o parceiro corrige conteúdo sem incrementar versão, defina com ele um critério de precedência. Métricas podem mostrar arquivos reprocessados e registros ignorados por versão. Para snapshots, faça a marcação de remoções em etapa explícita e só após provar completude.

## Revisão do custo

Estime requisições como páginas de listagem mais páginas de detalhe mais retentativas. Some tempo, bytes de download, armazenamento e custo de worker por caminho de coleta. Cinco páginas de listagem com cinquenta IDs cada e uma chamada de detalhe por ID geram 255 chamadas antes de retentativas. Se a exportação oficial entregar os mesmos campos em um arquivo, compare cobertura, frequência de atualização e qualidade antes de trocar o desenho.

[HTTPX Clients](https://www.python-httpx.org/advanced/clients/) · [PostgreSQL INSERT](https://www.postgresql.org/docs/current/sql-insert.html)
