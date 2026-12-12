# Intake e modelagem do processo

## Informações que alteram o diagrama

- **Finalidade:** explicar, treinar, operar, auditar, analisar ou automatizar.
- **Audiência:** público geral, operação, negócio, engenharia, auditoria ou liderança.
- **Estado:** processo atual, processo futuro ou comparação entre ambos.
- **Fronteira:** gatilho de início, resultado final e o que fica fora do escopo.
- **Granularidade:** macroetapas, tarefas operacionais ou comportamento técnico.
- **Participantes:** pessoas, funções, áreas, sistemas e terceiros.
- **Controle:** decisões, paralelismo, esperas, eventos, loops, cancelamentos e exceções.
- **Dados:** entradas, saídas, stores e mensagens relevantes.
- **Uso:** tela, impressão, apresentação, wiki, repositório ou motor de processo.

Pergunte apenas pelo que não puder ser inferido sem alterar o resultado. Quando o usuário fornecer somente uma narrativa, extraia um rascunho estruturado e destaque ambiguidades reais.

## Modelo intermediário

Antes do layout, transforme o processo em uma tabela:

| ID | Tipo | Rótulo | Responsável | Entradas | Saídas |
|---|---|---|---|---|---|
| start | início | Solicitação recebida | — | — | validar |
| validar | processo | Validar solicitação | Operação | start | completa? |
| completa | decisão | A solicitação está completa? | Operação | validar | sim, não |

Use IDs estáveis, curtos e sem espaços. Uma alteração de texto não deve mudar a identidade do nó.

## Regras de conteúdo

- Atividade: verbo no infinitivo + objeto, como “Validar cadastro”.
- Decisão: pergunta que possa ser respondida pelos ramos, como “Cadastro válido?”.
- Ramo: condição concreta, como “Sim”, “Não”, “Saldo ≥ valor” ou “Timeout”.
- Estado: condição estável, como “Aguardando pagamento”.
- Mensagem: conteúdo ou intenção, como “Evento pedido_pago”.
- Participante: papel ou sistema, não o nome de uma pessoa, salvo necessidade explícita.

## Decomposição

Crie um subprocesso ou diagrama filho quando houver:

- mais de um nível de detalhe competindo;
- um grupo reutilizado em vários caminhos;
- muitas exceções locais;
- cruzamentos que não desaparecem com reordenação;
- texto que exige fonte menor;
- uma etapa cuja explicação é maior que o processo principal.

Mantenha um identificador comum entre o subprocesso na visão principal e o título do diagrama detalhado.
