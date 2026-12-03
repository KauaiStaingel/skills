# Front-end e navegador

Use para HTML, templates, SPA, JavaScript/TypeScript, WebSocket, service workers e políticas do navegador.

## XSS e sinks

Rastreie dados de URL, storage, DOM, API, `postMessage` e conteúdo persistido até contextos HTML, atributo, URL, CSS e JavaScript.

Sinks de atenção incluem:

- `innerHTML`, `outerHTML`, `insertAdjacentHTML` e `document.write`;
- `eval`, `Function`, timers com string e compiladores de template;
- atributos/event handlers e URLs com protocolos executáveis;
- bibliotecas que recebem HTML ou mutam conteúdo após sanitização.

Prefira autoescaping do framework, `textContent` e APIs estruturadas. Quando HTML não confiável for requisito real, use sanitizador mantido e não altere o resultado depois. Encoding deve corresponder ao contexto; uma função de escape genérica não protege todos os parsers.

CSP e Trusted Types são defesa em profundidade, não substitutos para corrigir o sink.

## CSRF, CORS e framing

- Para ações autenticadas por cookie, verifique token/padrão do framework, `SameSite`, origem e Fetch Metadata conforme compatibilidade.
- CORS deve usar origens exatas e métodos/headers mínimos. Não combine origem refletida/arbitrária com credenciais.
- Use `frame-ancestors` para restringir framing; avalie clickjacking em ações sensíveis.
- Open redirects devem validar destino e protocolo por allowlist ou usar identificadores internos.

## Tokens e armazenamento do cliente

Verifique:

- tokens/PII em localStorage, sessionStorage, IndexedDB, URL, referrer, cache e analytics;
- bundles, source maps e variáveis `PUBLIC_*` contendo segredo;
- logout que só limpa UI e deixa sessão server-side válida;
- dados sensíveis preservados por back-forward cache ou service worker;
- mensagens de erro e telemetry com conteúdo confidencial.

Nada entregue ao navegador permanece secreto. Se o cliente precisa do valor para funcionar, trate-o como público ao usuário e a extensões/processos com acesso ao contexto.

## Mensageria, navegação e DOM

- `postMessage`: valide `origin`, `source`, schema e ação; nunca use `*` para dados sensíveis.
- Links externos: avalie `noopener`/`noreferrer`, tabnabbing e protocolo.
- DOM clobbering: não confie em propriedades nomeadas derivadas de markup não confiável.
- Prototype pollution: bloqueie chaves mágicas e use merge/parsers seguros; verifique impacto em opções de segurança.
- Não use estado/rota/client guards como autorização de backend.

## Dependências e conteúdo de terceiros

Verifique scripts, widgets, analytics, tag managers, CDN e loaders:

- versão pinada e origem controlada;
- Subresource Integrity quando o recurso externo estático permitir;
- CSP restritiva, nonces/hashes e ausência de permissões desnecessárias;
- risco de supply chain e dados enviados ao terceiro;
- fallback que carrega origem insegura.

## Service workers, cache e offline

- Escopo mínimo e atualização segura do service worker;
- cache key que inclui identidade/tenant/variações relevantes;
- conteúdo sensível não cacheado indevidamente;
- invalidation no logout e em mudança de permissão;
- origem e integridade de assets offline;
- mensagens entre página e worker validadas.

## WebSocket e tempo real

Confirme autenticação no handshake e autorização em cada ação/objeto. Valide `Origin`, schema, tamanho, frequência e ordem das mensagens. Trate reconexão, revogação de sessão, subscriptions e canais/rooms como superfícies de autorização.

## Headers e política do navegador

Avalie conforme o sistema:

- CSP, preferencialmente testada primeiro em report-only;
- HSTS apenas após confirmar HTTPS e subdomínios;
- `X-Content-Type-Options: nosniff`;
- `Referrer-Policy` e `Permissions-Policy` mínimas;
- headers de cache para conteúdo sensível;
- cookies com atributos e escopo corretos.

Não marque ausência de todos os headers possíveis como vulnerabilidade. Explique o ataque concreto que o header relevante reduziria.
