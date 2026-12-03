# Esquema de achados e relatório

Use para classificar, priorizar e entregar a auditoria.

## Status de evidência

| Status | Critério |
|---|---|
| Confirmado | Fluxo/configuração/reprodução demonstra a falha e suas precondições |
| Provável | Evidência forte, mas uma condição material não pôde ser verificada |
| Possível | Padrão suspeito com contexto insuficiente; requer investigação |
| Não verificado | Aplicável, porém sem acesso, ambiente ou autorização para testar |
| Falso positivo | O controle efetivo ou a não alcançabilidade invalida a hipótese |

Não transforme “possível” em vulnerabilidade crítica. Não use “confirmado” só porque uma ferramenta atribuiu severidade.

## Prioridade

| Prioridade | Orientação |
|---|---|
| P0 crítico | Exploração confirmada ou trivial em ativo exposto/privilegiado com impacto severo; credencial válida exposta; RCE, auth bypass ou tenant escape; KEV presente e alcançável sem mitigação eficaz |
| P1 alto | Caminho provável e evidência forte para acesso indevido, alteração crítica, exfiltração ou comprometimento de supply chain/CI |
| P2 médio | Precondições relevantes, impacto limitado ou controle compensatório parcial; correção ainda necessária |
| P3 baixo | Hardening/defesa em profundidade com baixo impacto isolado e sem cadeia plausível demonstrada |
| Informativo | Boa prática, observação, cobertura ou risco não demonstrado; não chamar de vulnerabilidade |

Explique fatores, não aplique fórmula opaca. Considere exposição, privilégio, interação, dados, criticidade, blast radius, multi-tenancy, KEV, EPSS, exploit público, controles e confiança.

CVSS pode expressar severidade técnica de CVE; EPSS estima exploração populacional; CISA KEV indica exploração conhecida. Nenhum deles substitui risco local.

## Campos obrigatórios do achado

```markdown
### [ID] Título específico

- Prioridade: P0/P1/P2/P3/Informativo
- Severidade técnica: Crítica/Alta/Média/Baixa
- Confiança: Alta/Média/Baixa
- Status: Confirmado/Provável/Possível/Não verificado
- Ativo: serviço, endpoint, artifact ou recurso
- Local: arquivo:linha, configuração ou rota
- Mapeamentos: ASVS/WSTG/CWE/CAPEC/CVE/CIS quando defensáveis

**Resumo**
Uma frase sobre causa-raiz e resultado.

**Evidência**
Trecho mínimo redigido, fluxo source-to-sink ou request/response seguro.

**Precondições e caminho de ataque**
Quem, de onde, com qual privilégio/interação e em que configuração.

**Impacto**
Consequência técnica e de negócio; confidencialidade, integridade e disponibilidade.

**Correção**
Causa-raiz, mudança recomendada e mitigação temporária separada.

**Reteste**
Passo ou teste que falha antes e passa depois.

**Risco residual/limitações**
O que permanece ou não pôde ser verificado.
```

## Regras de evidência

- Cite caminho e linha apenas depois de verificar a versão atual.
- Mostre o mínimo necessário; redija tokens, PII e payloads perigosos.
- Para injection, mostre source, transformações, sink e por que o controle falha.
- Para authz, identifique sujeito, ação, recurso e tenant/estado.
- Para CVE, confirme componente e versão resolvida; discuta reachability quando material.
- Para configuração, informe o contexto/ambiente; exemplo ou default não prova produção.
- Para teste dinâmico, preserve request/response redigido, horário e conta de teste.

## Resumo executivo

Inclua:

1. risco dominante e caminho de ataque mais importante;
2. quantidade por prioridade e confiança, sem esconder duplicatas correlacionadas;
3. ações imediatas e responsáveis sugeridos;
4. exposição e ativos críticos;
5. limitações que podem mudar a conclusão.

Evite despejar terminologia. Traduza impacto para decisão.

## Cobertura

Use tabela:

| Domínio | Estado | Evidência/limitação |
|---|---|---|
| Arquitetura e threat model | Testado/Parcial/Não testado/N.A. | ... |
| Identidade e autorização | ... | ... |
| Input/output e APIs | ... | ... |
| Front-end/navegador | ... | ... |
| Banco/dados/criptografia | ... | ... |
| Dependências/supply chain | ... | ... |
| CI/CD e secrets | ... | ... |
| Cloud/container/infra | ... | ... |
| Logging/detecção/backup | ... | ... |
| Lógica de negócio | ... | ... |

Liste controles aprovados relevantes para mostrar o que foi verificado, sem confundir “passou nesta técnica” com garantia total.

## Reteste

Um reteste deve:

- reproduzir a prova original contra o estado corrigido;
- verificar teste de regressão;
- procurar variantes próximas e caminhos alternativos;
- confirmar que a correção não introduziu bypass ou regressão funcional;
- atualizar status e risco residual, preservando o histórico do achado.
