# Aplicação, identidade e APIs

Use para backend, APIs, autenticação, sessão, autorização, uploads, parsers e lógica de negócio.

## Identidade e sessão

Verifique:

- enumeração, credential stuffing, password spraying, brute force e lockout abusável;
- MFA, recuperação de conta, troca de senha e reautenticação após eventos de risco;
- hashing de senha moderno, salt por credencial e gestão separada de pepper quando usado;
- sessão imprevisível, rotação após login/elevação, expiração, revogação e logout server-side;
- cookies `Secure`, `HttpOnly`, `SameSite`, domínio/path mínimos e ausência de token em URL/log;
- JWT: assinatura, allowlist de algoritmo, issuer, audience, expiração, `nbf`, finalidade, rotação e revogação;
- OAuth/OIDC: redirect URI exata, `state`, PKCE, nonce, audience/issuer e prevenção de token leakage;
- contas de serviço, chaves longas, credenciais compartilhadas e login de contas internas em UI pública.

Não recomende bloqueio rígido que permita DoS contra a vítima. Combine rate limiting, detecção de abuso, MFA e mensagens que reduzam enumeração.

## Autorização

Crie matriz sujeito × ação × recurso × tenant × estado. Teste:

- BOLA/IDOR: trocar identificador de objeto;
- BFLA: chamar função de outro papel;
- autorização de propriedade: ler/gravar campos protegidos;
- mass assignment e binding automático;
- elevação horizontal e vertical;
- tenant escape e cache sem chave de tenant;
- enforcement apenas em UI, gateway ou middleware parcial;
- job assíncrono, exportação, busca e webhook que pulam a política principal.

IDs aleatórios reduzem descoberta, não substituem autorização. Um middleware existente não prova que todos os handlers, resolvers e caminhos de erro o usam.

## Injeções e interpretadores

Mapeie entrada não confiável até:

- SQL, NoSQL e query languages de ORM;
- shell, comando e argumentos;
- template/expression language e geração de código;
- LDAP, XPath/XQuery e filtros de busca;
- headers, CRLF, logs, email e CSV/fórmulas;
- XML/XXE, XSLT e parsers expansíveis;
- desserialização que instancia tipos ou executa callbacks.

Controles preferidos:

- parâmetros estruturados para valores;
- mapeamento allowlist para identificadores, nomes de coluna e ordem;
- APIs sem shell e argumentos separados;
- autoescaping/encoding contextual e sanitização somente onde HTML é necessário;
- parsers com recursos externos desabilitados, tipos explícitos e limites;
- formatos de dados simples em vez de object graphs executáveis.

Validação de input complementa a separação entre código e dados; não a substitui.

## Rede, filesystem e conteúdo

### SSRF

Verifique destinos controláveis, protocolos alternativos, redirects, DNS rebinding, IPv4/IPv6, endereços privados/link-local e metadata de cloud. A defesa robusta combina allowlist quando possível, validação após resolução, redirect controlado, egress restrito e bloqueio de metadata.

### Paths e arquivos

Procure path traversal, LFI/RFI, zip slip, symlink, sobrescrita e canonicalização inconsistente. Para upload, valide tamanho e conteúdo, gere o nome, armazene fora do webroot em local não executável e processe com biblioteca isolada. Extensão e MIME declarados não bastam.

### Proxies e caches

Considere request smuggling/desync, host header injection, response splitting, cache poisoning/deception e diferenças entre edge, gateway e backend.

## APIs e integrações

Além de autenticação/autorização, verifique:

- inventário, versões antigas, shadow APIs e endpoints de debug;
- schema de request/response, unknown fields e excessive data exposure;
- paginação, tamanho, frequência, profundidade, complexidade e custo;
- GraphQL: authz por resolver, aliases, batching, introspection e ciclos;
- gRPC/WebSocket: identidade por conexão e por operação, origem, schema e limites;
- webhooks: assinatura sobre bytes corretos, timestamp, replay store, idempotência e rotação;
- API de terceiro: TLS, schema, redirects, dados não confiáveis, timeout, retry e circuit breaker;
- chaves/API tokens com escopo, audience, expiração e armazenamento adequados.

## Lógica de negócio e condições excepcionais

Teste invariantes sob:

- repetição e replay;
- reordenação de etapas;
- concorrência e TOCTOU;
- valores negativos, zero, limites e overflow;
- mudança de papel/tenant/estado durante a operação;
- falha parcial, timeout, retry e rollback;
- cupom, saldo, estoque, aprovação, reembolso e idempotência.

Procure fail-open, exceção que ignora autorização, estado parcialmente confirmado e retry que duplica efeito. Use constraints, transações, idempotency keys e state machines quando apropriado.

## Disponibilidade e erros

Limite CPU, memória, conexões, filas, payload, decompression, regex, paginação e recursão. Verifique ReDoS, parser bombs, fan-out e tarefas assíncronas sem backpressure.

Erros ao cliente não devem expor stack, query, caminho, token ou segredo. O backend de observabilidade pode guardar contexto adicional com acesso e retenção restritos.

## Código nativo, FFI e runtimes inseguros

Quando houver C, C++, Rust `unsafe`, extensões nativas, parsers binários ou FFI, inclua:

- leitura/escrita fora de limites, use-after-free, double free e null dereference;
- integer overflow/truncation antes de alocação, cópia ou cálculo de offset;
- buffer/stack/heap overflow, format string e lifetime incorreto;
- validação de tamanho, ownership e representação na fronteira FFI;
- compilação com proteções da plataforma, sanitizers em testes e fuzzing de parsers;
- dependências nativas e flags de build do artifact entregue.

Prefira abstrações memory-safe. Um wrapper seguro não corrige uma função nativa vulnerável se entradas alternativas ainda a alcançam.
