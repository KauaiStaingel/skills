---
name: presentation-director
description: Criar apresentações profissionais em HTML, semelhantes a slides de PowerPoint, a partir de dados e informações fornecidos pelo usuário. Use para decks executivos, pitches, palestras, treinamentos, relatórios e pre-reads que precisem de narrativa, design, visualização de dados, navegação exclusiva pelas setas do teclado e QA renderizado; não use para arquivos PPTX, páginas web com rolagem ou documentos comuns.
---

# Presentation Director

Transforme conteúdo fornecido em um deck HTML profissional, coerente e pronto para apresentar. Trate narrativa, direção visual, implementação e validação como uma única entrega.

## Contrato central

- Use os dados do usuário como fonte de verdade. Não invente números, citações, clientes, resultados, pesquisas ou conclusões factuais.
- Descubra primeiro o que já está respondido. Faça no máximo três perguntas curtas, agrupadas em uma única rodada, e somente quando as respostas mudarem materialmente o deck.
- Entregue uma apresentação em HTML com palco 16:9, sem rolagem e sem controles clicáveis. `←` e `↑` voltam; `→` e `↓` avançam.
- Dê a cada slide uma mensagem dominante. Prefira títulos que expressem conclusões a rótulos de assunto.
- Ajuste densidade e ritmo ao modo de consumo. Um deck projetado e um documento para leitura não são o mesmo artefato.
- Crie uma direção visual específica para o conteúdo, a audiência e a marca. Não aplique um tema genérico apenas para preencher a tela.
- Preserve fontes, notas metodológicas e incertezas relevantes. Diferencie fato fornecido, cálculo derivado e interpretação.
- Inspecione o resultado renderizado. HTML válido e CSS organizado não provam legibilidade, composição ou ausência de overflow.

## Intake enxuto

Extraia do pedido e dos materiais: audiência, objetivo, decisão ou transformação desejada, contexto de uso, duração, idioma, identidade visual, dados disponíveis e formato de entrega.

Pergunte apenas pelos pontos ainda ausentes que mais alteram a solução:

1. Quem verá o deck e o que deve decidir, compreender ou fazer?
2. Ele será apresentado ao vivo ou lido sozinho, e qual é a duração aproximada?
3. Há marca, referências visuais ou restrições que precisam ser seguidas?

Não repita perguntas já respondidas. Se a lacuna for de baixo risco, declare uma suposição e avance. Use os padrões de [intake e defaults](methodology/intake.md).

## Escolha o modo

| Contexto | Modo | Prioridade |
|---|---|---|
| Palestra, keynote ou apresentação ao vivo | Live | Ritmo, legibilidade à distância e apoio à fala |
| Reunião de liderança ou pedido de decisão | Executivo | Resposta primeiro, evidência, riscos e decisão |
| Venda, captação ou defesa de proposta | Pitch | Problema, valor, prova, diferenciação e ação |
| Material enviado para leitura | Pre-read | Autossuficiência, escaneabilidade e fontes |
| Resultado periódico ou análise detalhada | Relatório | Comparabilidade, precisão e consistência |
| Aula, onboarding ou workshop | Treinamento | Progressão, exemplos e retenção |

Leia [modes/deck-types.md](modes/deck-types.md) para adaptar estrutura, densidade e ritmo. Se o deck combinar modos, defina um modo primário e use apêndices ou uma versão separada para o secundário.

## Fluxo de trabalho

### 1. Fechar o brief

Resuma em poucas linhas: audiência, objetivo, modo, duração, tese central, ação final, restrições, fontes e critérios de sucesso. Para decisões de intake, leia [methodology/intake.md](methodology/intake.md).

### 2. Construir a história antes dos layouts

1. Formule a tese do deck em uma frase.
2. Organize os argumentos e evidências em sequência lógica.
3. Escreva os títulos de todos os slides antes de desenhá-los.
4. Leia somente os títulos; eles devem formar uma narrativa compreensível.
5. Remova slides que não mudem compreensão, confiança ou ação.

Use [methodology/story-architecture.md](methodology/story-architecture.md) para pirâmide, situação–complicação–resolução, assertion–evidence, ritmo e storyboard.

### 3. Definir o sistema visual

Escolha uma direção curta e verificável, como “editorial, precisa e otimista”. Defina papéis de cor, tipografia, grid, margens, densidade, iconografia, imagens, gráficos e movimento. Preserve a marca existente quando houver.

- Leia [design/foundations.md](design/foundations.md) para hierarquia, tipografia, cor, espaço, imagem e motion.
- Leia [design/composition-patterns.md](design/composition-patterns.md) para selecionar composições por função do slide.
- Leia [design/data-visualization.md](design/data-visualization.md) quando houver números, tabelas, gráficos ou comparações.

### 4. Implementar o deck HTML

Use [assets/deck-starter.html](assets/deck-starter.html) como base estrutural quando não houver projeto existente. Substitua todo conteúdo demonstrativo e personalize o sistema visual; o starter não é um tema final.

Mantenha estes invariantes:

- um `index.html` autocontido por padrão;
- palco lógico de 1600 × 900, escalado para caber na viewport;
- cada slide como `<section class="slide">` com título único;
- exatamente um slide ativo e os demais fora da árvore de acessibilidade;
- navegação somente pelas quatro teclas de seta;
- nenhum botão, seta clicável, carrossel, gesto ou rolagem para trocar slides;
- sem dependência de framework ou etapa de build, salvo exigência do projeto;
- funcionamento offline, exceto quando fontes ou mídia remota forem explicitamente necessárias;
- suporte a `prefers-reduced-motion` e impressão/exportação para PDF.

Leia [implementation/html-runtime.md](implementation/html-runtime.md) antes de alterar a mecânica de navegação ou escala. Para imagens, mídia, autoria e citações, leia [implementation/assets-and-citations.md](implementation/assets-and-citations.md).

### 5. Validar conteúdo, comportamento e pixels

Execute:

```bash
python3 presentation-director/scripts/validate_deck.py <caminho/index.html> --mode live
```

Troque o modo por `executive`, `pitch`, `read` ou `report` conforme a entrega. Corrija erros; trate avisos no contexto.

Depois, abra o deck em navegador, percorra todos os slides apenas com as setas e inspecione pelo menos em 1366×768 e 1920×1080. Verifique também o primeiro slide, o último, retorno, redimensionamento, impressão, foco, contraste, imagens, gráficos e textos longos.

Siga [qa/validation.md](qa/validation.md) e finalize com [review/release-checklist.md](review/release-checklist.md).

## Portões de qualidade

O deck não está pronto quando qualquer condição aplicável for verdadeira:

- A audiência ou a ação desejada permanece ambígua.
- Os títulos não contam uma história quando lidos em sequência.
- Um slide tem várias mensagens competindo pelo mesmo peso.
- O texto depende de redução extrema para caber.
- Um gráfico não explicita conclusão, unidade, período ou fonte.
- A apresentação inventa fatos ou esconde incerteza relevante.
- O visual poderia pertencer a qualquer assunto sem alteração.
- Cor é o único meio de comunicar significado.
- Há conteúdo cortado, scroll, mudança de layout ou fonte substituída.
- Mouse, clique, espaço ou botões são necessários para avançar.
- As quatro setas não funcionam exatamente como definido.
- O deck não foi renderizado e percorrido integralmente.

## Entrega

Informe o arquivo principal, a direção narrativa e visual, como navegar, validações executadas e limitações materiais. Inclua os assets locais necessários e, quando útil, uma exportação em PDF. Não apresente suposições como fatos verificados.

Consulte [references/sources.md](references/sources.md) quando precisar da base de pesquisa e dos padrões que fundamentam esta skill.
