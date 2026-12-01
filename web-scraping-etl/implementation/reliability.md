# Paginação, retentativas e retomada

## Fronteira e paginação

- Registre identidade canônica da requisição. Preserve parâmetros que mudam a representação, filtros, região e paginação. Deduplicate requisições e registros separadamente. Limite combinações de filtros, calendário, profundidade, páginas, bytes e duração.
- Siga o contrato documentado. Token opaco, link próximo, offset, marcador de tela e marca d'água exigem condições diferentes para terminar. Mantenha os filtros constantes durante a travessia. Uma página vazia pode conter continuação. Detecte tokens repetidos, expirados e estagnação do conjunto de IDs.
- Para dados ordenados por data, use uma ordem estável com desempate por ID se a fonte permitir. Releia uma janela de sobreposição quando contiver registros atrasados. Deduplique por ID e versão. Se houver atrasos sem limite ou remoções silenciosas, planeje reconciliação periódica conforme o contrato.
- Mantenha checkpoint por fonte, conjunto de filtros e estratégia de ordenação. Use locks ou atualização condicional somente para coordenar o avanço. Faça chamadas de rede fora de transações de carga.

## Política de retentativas

Defina uma camada responsável. Use backoff exponencial com jitter e teto por job, por requisição e por janela compartilhada. Para Retry-After válido, espere pelo menos o período informado. Aceite segundos ou data HTTP e reprograme a execução quando a espera ultrapassar o prazo do job. Não segure worker dormindo por períodos longos se o orquestrador puder reagendar. Configure pausa por fonte após falhas repetidas e sondagem limitada para falha transitória. Bloqueio de acesso exige revisão antes da retomada.

Use limite de taxa antes de iniciar chamadas, além de limite de requisições simultâneas. Quando a quota é de uma credencial, o controle deve ser compartilhado por todos os workers dessa credencial, inclusive quando usam saídas de rede diferentes.

## Matriz de recuperação

| Falha simulada | Resposta esperada |
|---|---|
| Download interrompido | Não promover incompleto. Tentar novamente se elegível |
| Commit ocorreu, checkpoint falhou | Reaplicar lote idempotente e confirmar cursor |
| Worker atrasado tenta gravar cursor antigo | Falhar atualização condicional e reconciliar execução |
| Token expirou | Retomar da última marca suportada ou reiniciar janela com dedup |
| Duas entregas da mesma mensagem | Uma publicação atribuída à chave do lote |
| Item ambíguo ou schema mudou | Quarentena com código de motivo |
| Snapshot com páginas faltantes | Preservar anterior e não gerar remoções |
| Reexecução de backfill antigo | Preservar versão mais nova já publicada |

Para backfill, defina janela, estimativa de pedidos, orçamento menor que o usado pela coleta regular quando compartilham a mesma quota e uma regra de precedência explícita. Separe checkpoints de backfill e de coleta regular.

[Google AIP-158](https://google.aip.dev/158) · [Google SRE Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/) · [Scrapy Jobs](https://docs.scrapy.org/en/latest/topics/jobs.html)
