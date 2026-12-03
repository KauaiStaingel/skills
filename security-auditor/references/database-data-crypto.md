# Bancos, dados, criptografia e segredos

Use para SQL/NoSQL, migrations, PII, backups, chaves, certificados, tokens e armazenamento de senha.

## Banco e queries

Verifique query construction na aplicação, ORM, procedures e funções. Preparar a chamada externa não protege SQL dinâmico dentro da procedure.

- Use parâmetros para valores.
- Para tabela, coluna, direção e operador que não aceitam bind, mapeie entrada para choices fixas da aplicação.
- Validação de tipo/tamanho não torna concatenação segura.
- Conta do app não deve ser owner/DBA.

Revise SQL, NoSQL, search DSL, graph query e filtros construídos a partir de JSON. Operadores injetados e type confusion podem alterar a semântica mesmo sem strings SQL.

## Isolamento e privilégio

- Banco em rede privada ou com allowlist estrita; TLS quando atravessa fronteira relevante.
- Usuário distinto por serviço e ambiente; separar leitura/escrita/admin quando o ganho justificar.
- Grants mínimos em schema, tabela, coluna e função.
- RLS/tenant filter no banco pode reforçar isolamento, mas deve ser testado com cada papel e bypass administrativo.
- Migrations usam privilégio elevado temporário; runtime não herda capacidade de alterar schema.
- Contas padrão, extensões, links entre bancos e funções perigosas devem ser removidos ou restritos.

## Classificação e ciclo de vida de dados

Identifique credenciais, PII, dados financeiros, saúde, propriedade intelectual e telemetry sensível. Verifique:

- minimização e finalidade;
- retenção e descarte;
- localização e residência quando aplicável;
- masking/tokenização fora de produção;
- exportações, dumps e analytics;
- autorização para pesquisa, bulk export e suporte administrativo.

Não copie dados reais para reproduzir um achado quando dados sintéticos bastam.

## Criptografia

- Use bibliotecas mantidas e algoritmos/protocolos padronizados.
- Para dados, prefira criptografia autenticada (AEAD) com nonce/IV corretamente gerenciado.
- Use CSPRNG para chaves, tokens, nonces e IDs de segurança.
- Não use ECB, algoritmo próprio, hash rápido para senha ou criptografia sem autenticação como default.
- Separe chave de criptografia do dado; use envelope encryption/KMS/HSM quando apropriado.
- Registre geração, distribuição, rotação, revogação, recuperação e destruição de chaves.
- Valide certificado, hostname, chain, audience e protocolo; não aceite “skip verify” em produção.

Criptografia em repouso não corrige autorização quebrada e TLS não corrige input não confiável.

## Senhas, tokens e secrets

- Senhas devem usar função adaptativa e memory-hard; Argon2id é a primeira opção comum, com parâmetros calibrados ao ambiente.
- Salt deve ser único; pepper, se usado, fica fora do banco e precisa de rotação planejada.
- API keys, private keys e tokens não devem estar em Git, imagem, artifact, cache, log ou bundle de cliente.
- Use secret manager e credenciais curtas por workload; prefira federação/OIDC a chaves cloud permanentes.
- Ao encontrar segredo: não valide contra serviço real sem autorização, não imprima o valor e recomende revogação/rotação além da remoção.

## Backup, restore e resiliência

Verifique:

- cobertura de dados/configuração/chaves necessárias;
- criptografia e controle de acesso do backup/snapshot;
- cópias imutáveis/offline conforme ameaça;
- retenção, deleção e inventário;
- restauração testada, RTO/RPO e point-in-time recovery;
- proteção contra deleção lógica replicada, ransomware e corrupção silenciosa.

“Backup concluído” não comprova recuperação. Exija evidência de restore proporcional à criticidade.

## Auditoria de banco

Registre e proteja eventos de:

- mudança de papel/grant/schema/política;
- acesso administrativo e break-glass;
- exportação/bulk read de dados sensíveis;
- falha de autenticação e mudança de configuração;
- backup, restore e rotação de chave.

Evite registrar query completa quando ela carrega senha, token, PII ou conteúdo do usuário.
