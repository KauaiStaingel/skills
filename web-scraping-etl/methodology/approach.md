# Intake e arquitetura

## Escolher a profundidade

- **Primeira coleta.** Explique API, HTML e navegador em uma frase cada quando fizer diferença. Peça de uma vez o link ou arquivo, dois exemplos de dados desejados e o formato final se estiverem ausentes.
- **Desenvolvimento de RPA.** Reaproveite o stack, a fila, os clientes, o agendamento e a observabilidade existentes. Inspecione primeiro a configuração, o código de extração, as migrações e os testes.
- **Revisão ou incidente.** Peça ou encontre a execução afetada, o comportamento esperado, sinais sanitizados e a última publicação válida. Comece pelas amostras existentes e restrinja o diagnóstico ao escopo autorizado.

## Contrato mínimo por fonte

| Decisão | Registrar |
|---|---|
| Acesso | Fonte e dono, documentação ou acordo, origens e caminhos permitidos, autenticação e contato operacional |
| Dados | Granularidade, identidade estável, campos, exemplos, nulos, idioma, timezone, moeda, histórico |
| Transporte | Quota e escopo, concorrência, frequência, tamanho máximo, tempo de execução, proxy se exigido |
| Avanço | Cursor ou marca d'água, ordenação, lotes sobrepostos, final de paginação, atualização e remoção |
| Publicação | Destino, esquema, dados brutos quando permitido, completude, rejeições, recuperação, retenção |
| Serviço | Idade máxima aceitável, alertas, dono do job, pausa e retomada |

Use termos e condições aplicáveis e as regras de crawl da fonte. Para dados pessoais de acesso público, avalie finalidade, base legal, minimização e retenção aplicáveis à operação. [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html) · [LGPD](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm)

## Dimensionar a solução

| Modo | Desenho inicial |
|---|---|
| Pontual | Cliente reutilizável, parser testável e arquivo publicado atomicamente |
| Recorrente por fonte | Configuração por fonte, staging, checkpoint, carga idempotente e métricas |
| Crawl de muitas URLs | Fronteira de navegação explícita, fila deduplicada, orçamento por domínio e persistência |
| Vários workers ou destinos | Quota compartilhada, controle de concorrência do checkpoint e fronteiras de transação |

Separe transporte, parser, regra de negócio, persistência e orquestração. Em um projeto pequeno bastam funções com interfaces claras. No legado, preserve endpoints, formatos e caminhos dos consumidores conhecidos. Use a abstração existente se ela preserva as garantias do contrato.
