# ETL, contratos e publicação

## Definir camadas

| Camada | Conteúdo | Regra de publicação |
|---|---|---|
| Bronze / bruto | Resposta ou arquivo original quando retenção permitida, manifesto sanitizado e checksum quando útil | Imutabilidade lógica por lote, acesso controlado e política de expiração |
| Silver / normalizado | Esquema tipado, identidade, versão e regras de negócio | Validação contra contrato, dedup e carga idempotente |
| Gold / consumo | Visões, agregados ou formato acordado | Publicar somente se fizer parte da entrega e após validação do conjunto de entrada |

Para entrega pontual de dados da fonte, conserve nomes e valores originais conforme o formato pedido e declare conversões executadas. Para um RPA que já exige tabelas tipadas, publique a camada prevista no contrato. Se o bruto contiver segredos, dados desnecessários ou material com restrições, retenha apenas o subconjunto aprovado e indique se o replay continuará possível.

## Manifesto de lote

```json
{
  "source_id": "catalogo-parceiro",
  "run_id": "2026-11-30T14:00:00Z_001",
  "batch_id": "catalogo-parceiro_2026-11-30",
  "mode": "snapshot",
  "parser_version": "2.1.0",
  "schema_version": "1",
  "pages_expected": 4,
  "pages_observed": 4,
  "records_seen": 1250,
  "records_valid": 1250,
  "records_rejected": 0,
  "complete": true,
  "publication_state": "published"
}
```

Associe timestamps em UTC, referência ao artefato quando existir, motivo de falha e identidade do job. Use chave de lote estável para reprocessamento e um run_id diferente por tentativa. Evite incluir URLs assinadas ou cursores que contêm segredos.

## Publicar sem mudança parcial

- **Arquivo.** Grave em temporário no mesmo volume, finalize e renomeie atomicamente. Para vários objetos, grave com chaves imutáveis e só promova um manifesto ou ponteiro quando o conjunto inteiro estiver pronto.
- **PostgreSQL.** Carregue staging em lotes, deduplique pela chave e versione a precedência. Faça upsert, alterações de snapshot e checkpoint na transação de publicação quando compartilharem o banco. Use (source_id, external_id) ou outra chave aprovada. Se a fonte fornecer ordem estável, use-a para evitar que backfill antigo sobrescreva valor atual. Compare hash estável para evitar escrita sem mudança.
- **Snapshot.** Distinga um vazio legítimo de zero causado pelo parser. Só marque itens ausentes como removidos após comprovar completude. Em fonte incremental, use eventos de remoção ou regra documentada.
- **RabbitMQ.** Confirme após persistir resultado recuperável. Reentrega após commit é esperada, então use chave idempotente de lote ou mensagem. Se evento e gravação precisam ser coordenados, grave a intenção do evento na mesma transação e publique a partir do outbox.
- **S3.** Use prefixo por fonte e janela ou chave de lote. Registre checksum conforme a necessidade e configure retenção, inclusive versões antigas quando aplicável. Controle acesso e anonimização de evidências separadamente.

Teste também retomada de carga entre staging e promoção, rejeição por schema e replay com dados antigos. Quando o checkpoint fica fora do banco, repita a carga sem duplicação antes de confirmar progresso.

[PostgreSQL INSERT](https://www.postgresql.org/docs/current/sql-insert.html) · [RabbitMQ Confirms](https://www.rabbitmq.com/docs/confirms) · [AWS Transactional Outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)
