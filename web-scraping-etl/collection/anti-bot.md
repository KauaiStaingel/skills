# Proteções anti-bot e diagnóstico de respostas

## Distinguir o sintoma e decidir a ação

| Evidência | Classe | Ação |
|---|---|---|
| 200 com o esquema esperado | Resposta normal | Validar e seguir |
| 200 com login, intersticial ou formato inesperado | Sessão, desafio ou alteração de fonte | Suspender publicação, classificar e preservar o último lote válido |
| 401 | Autenticação da fonte | Verificar escopo, validade e procedimento documentado de renovação |
| 403, CAPTCHA, desafio JS ou WAF confirmado | Acesso negado ou desafio | Pausar origem, registrar evidência mínima e revisar com o dono da integração |
| 407 | Proxy pede autenticação | Corrigir política ou credencial do proxy com o operador |
| 429 | Quota ou concorrência excedida | Respeitar Retry-After e ajustar a fila no escopo do limite |
| 502, 503, 504 ou timeout transitório | Possível indisponibilidade | Retentar leitura elegível dentro do orçamento e pausar por falha persistente |
| Erro TLS ou redirecionamento para origem fora do escopo | Configuração ou limite de acesso | Interromper a tentativa e confirmar configuração e destino |

Uma página de desafio Cloudflare pode ser identificada pelo cabeçalho documentado cf-mitigated com valor challenge. O formato do corpo e o status sozinhos podem ser ambíguos. Em fontes próprias, correlacione o identificador da resposta com os logs do WAF e examine as regras aprovadas pelo operador.

## Runbook de bloqueio

1. Pause a fonte ou credencial afetada. Preserve checkpoint, última saída válida e o restante das fontes independentes.
2. Registre domínio, horário, código, etapa, identificador da resposta e classe do erro. Capture apenas evidência sanitizada necessária.
3. Confirme permissão, quota, escopo de autenticação, caminho e política de saída. Use exportação oficial ou peça um canal de integração, quota ou allowlist acordada.
4. Após resolver a causa, valide um lote pequeno e completo antes de retomar a fila. Documente decisão, horário e resultado.

Mantenha a coleta dentro dos controles de acesso da origem. Evite automação de CAPTCHA, mudança de identidade para escapar de bloqueios ou reutilização de artefatos de desafio. Um proxy aprovado atende ao contrato de rede e preserva a mesma política de pausa.

[Cloudflare Challenge Pages](https://developers.cloudflare.com/cloudflare-challenges/challenge-types/challenge-pages/detect-response/) · [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html)
