# Validação

Valide em camadas. Nenhuma camada substitui as demais.

## 1. Conteúdo

- Tese e ação final estão explícitas.
- Títulos contam a história em sequência.
- Fatos, números, nomes e datas correspondem às fontes.
- Cálculos derivados foram refeitos.
- Incertezas e limitações relevantes não foram apagadas.
- Ortografia, terminologia e tom estão consistentes.

## 2. Estrutura automatizada

Execute:

```bash
python3 presentation-director/scripts/validate_deck.py path/to/index.html --mode live
```

O script verifica estrutura HTML, slides, estado inicial, setas, ausência de botões, imagens, dependências remotas e sinais de densidade. Ele não avalia qualidade narrativa ou visual.

## 3. Comportamento

Abra o arquivo como será entregue e confirme:

- `→` e `↓` avançam uma posição;
- `←` e `↑` voltam uma posição;
- primeiro e último slides bloqueiam corretamente;
- nenhuma outra tecla, clique, wheel ou gesto troca slides;
- redimensionamento mantém o palco inteiro visível;
- não há scroll horizontal ou vertical;
- o deck funciona offline.

## 4. Inspeção visual

Renderize todos os slides, não apenas capa e exemplos. Inspecione pelo menos em 1366×768 e 1920×1080.

Procure:

- texto cortado, sobreposto ou pequeno demais;
- alinhamentos quase iguais;
- margens inconsistentes;
- baixo contraste;
- hierarquia ambígua;
- excesso de densidade;
- imagens deformadas ou ruins;
- gráficos ilegíveis;
- rodapés e fontes invadindo o conteúdo;
- repetição monótona ou variedade sem sistema.

Use visão de miniaturas para avaliar ritmo e coerência. Use escala de cinza e squint test para verificar hierarquia.

## 5. Acessibilidade

- Cada slide tem título único.
- Ordem do DOM corresponde à leitura.
- Slides ocultos usam `aria-hidden="true"`.
- Imagens têm `alt` apropriado.
- Significado não depende de cor.
- Contraste atende aos limites definidos.
- Movimento respeita preferência reduzida.
- O estado atual é anunciado sem interromper a apresentação.

## 6. Impressão e entrega

- A visualização de impressão mostra um slide por página.
- Fundos e cores essenciais são preservados.
- Assets usam caminhos relativos e acompanham o HTML.
- Não existem links locais quebrados ou dados sensíveis.
- O arquivo final abre em uma cópia limpa do diretório.

Documente qualquer validação que não pôde ser executada.
