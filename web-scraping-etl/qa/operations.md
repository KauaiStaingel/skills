# Operação, testes e qualidade

## Antes de colocar em produção

1. Rode parser com fixtures para cada variação e valide os dados esperados, não só o status da execução. Teste vazio legítimo, HTML alterado, 304, 429, login, desafio, cursor repetido, download truncado e falha após o commit.
2. Use servidor local ou mocks para verificar orçamentos, guardas de destino, classificação HTTP e retentativas. Simule o relógio para testar Retry-After sem dormir. Execute o mesmo lote duas vezes e compare linhas publicadas e cursor.
3. Faça uma execução em modo de simulação ou staging quando possível. Se os testes reais estiverem em escopo, rode uma pequena amostra autorizada e compare contagens, schema, completude, tempo, uso de browser e bytes com a estimativa.
4. Documente primeira execução, pausa, replay, mudança de parser e rollback. Para fonte de alto impacto, mantenha publicação isolada até a verificação do lote e uma forma explícita de voltar ao último manifesto válido.

## Métricas e alertas

| Grupo | Observar |
|---|---|
| Transporte | Taxa, concorrência, latência p95, bytes, erros por classe, 429, desafios e proxy |
| Execução | Última tentativa, últimas verificação e publicação válidas, duração, fila, cursor e tentativas |
| Qualidade | Rejeição, chaves duplicadas, campos obrigatórios ausentes, volume e completude |
| Produto | Idade dos dados publicados, cobertura esperada, impacto de lote ausente e custo por registro válido |

Registre IDs individuais em logs ou traces e mantenha dimensões estáveis nas métricas. Use limiares ajustados à sazonalidade da fonte. Separe hora de verificação da hora em que o dado mudou, especialmente em respostas 304. Em rotina pequena, registre contagens e estado em um resumo de job. Em pipeline distribuído, correlacione eventos entre coleta, fila, carga e checkpoint.

Em incidente, pause somente o escopo afetado quando possível. Classifique transporte, acesso, schema, atraso ou publicação. Preserve a última versão válida. Reproduza com fixture sanitizada, aplique a menor correção e compare um lote recuperado antes de retomar.

[Google SRE Data Processing](https://sre.google/workbook/data-processing/) · [OpenTelemetry HTTP Metrics](https://opentelemetry.io/docs/specs/semconv/http/http-metrics/) · [OpenLineage](https://openlineage.io/docs/spec/object-model/)
