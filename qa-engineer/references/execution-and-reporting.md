# Execução e evidência

Leia este guia ao rodar suítes, investigar falhas, avaliar cobertura, relatar defeitos ou emitir recomendação de release.

## Laço de execução

1. Registre versão/commit, ambiente, configuração, dependências e comando.
2. Faça preflight do alvo e dos dados sem mascarar falhas do produto.
3. Rode o menor teste que responde à hipótese.
4. Preserve exit code, falhas, duração, casos pulados e artefatos úteis.
5. Repita apenas para caracterizar determinismo ou validar uma correção; repetição não converte falha em aprovação.
6. Expanda para a suíte afetada e checks amplos conforme blast radius.
7. Limpe apenas recursos criados pela execução e confirme o estado final quando a mutação for material.

## Triagem de falha

Colete o mínimo que diferencia causas:

- primeira falha causal, stack e logs correlacionados;
- entrada, seed, horário/fuso e identidade do caso;
- versões de app, teste, schema, browser/OS e dependências;
- disponibilidade, latência, quota e permissões externas;
- frequência, ordem, paralelismo e diferença entre aprovado/falhou.

Reduza o caso e formule uma hipótese falsificável. Mude uma variável por vez quando possível. Para concorrência, preserve timeline e IDs de correlação.

### Flakiness

Fontes comuns: relógio, aleatoriedade, ordem, estado compartilhado, race, rede, recurso insuficiente, consistência eventual, seletor frágil e dependência externa.

- Não acrescente retry cego ou timeout enorme como correção padrão.
- Se retry é comportamento do produto, teste a política explicitamente.
- Quarentena deve manter visibilidade, impedir uso como sinal de aprovação e ter dono, issue, prazo e critério de retorno.
- Meça flakiness por teste e estágio para encontrar concentração, não para punir autores.

## Interpretar cobertura

Combine dimensões:

- requisitos, riscos, jornadas e plataformas;
- estados, regras, limites e permissões;
- linhas/ramos/mutações quando a ferramenta existe;
- integrações reais e modos de falha;
- atributos não funcionais;
- ambientes e versões.

Investigue código crítico sem cobertura e testes que executam linhas sem verificar comportamento. Mutation testing pode avaliar força de oracles em módulos importantes, mas seu custo deve ser proporcional.

## Relatório de defeito

Inclua:

1. título com condição e impacto observável;
2. ambiente e versão;
3. precondições e dados mínimos redigidos;
4. passos determinísticos ou comando;
5. esperado versus observado;
6. evidência mínima: log, trace, screenshot ou resposta;
7. frequência/reprodutibilidade;
8. impacto e alcance;
9. severidade e confiança separadas;
10. suspeita de regressão, workaround e risco de dados quando conhecidos.

Severidade descreve impacto; prioridade incorpora urgência, alcance, dependências e estratégia de negócio. Não misture as duas.

## Relatório de execução

Use um resumo compacto:

```markdown
## Decisão
Go condicionado: fluxos críticos passaram; release depende de aceitar Q-17 e manter canário de 10% por 30 min.

## Escopo
- Versão/ambiente:
- Incluído/excluído:
- Dados/configuração:

## Resultados
| Área/risco | Evidência | Estado | Observação |
|---|---|---|---|

## Defeitos e bloqueios
- ID, severidade, confiança, impacto e dono

## Risco residual
- não testado, parcial, flaky, diferença ambiental

## Próxima ação
- ação, responsável, condição e sinal de rollback
```

Contagens agregadas podem acompanhar o relatório, mas não devem liderar a conclusão nem ocultar criticidade.

## Recomendação de release

Avalie em conjunto:

- requisitos e riscos críticos cobertos;
- defeitos abertos e exceções aceitas;
- confiabilidade dos sinais e itens em quarentena;
- diferença entre ambiente testado e produção;
- migração, compatibilidade e rollback;
- feature flag, canário, monitoramento e alertas;
- suporte e responsável durante a janela.

Formule a conclusão como decisão condicional, não como certificado de qualidade. Se a evidência for insuficiente, diga qual experimento ou autorização destrava a decisão.

## Evidência e retenção

- Preserve somente o necessário para reprodução e auditoria.
- Redija secrets, tokens, PII e conteúdo de usuários.
- Registre origem e timestamp de artifacts relevantes.
- Não anexe dumps enormes quando um trecho correlacionado basta.
- Respeite políticas de retenção e exclusão do ambiente.
