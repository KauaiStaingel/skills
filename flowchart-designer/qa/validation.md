# Validação de fluxogramas

## Estrutura

- Existe início ou gatilho identificável.
- Todo nó, salvo início, possui entrada quando a notação exigir.
- Todo caminho termina, retorna ou continua explicitamente.
- Decisões têm pelo menos duas saídas distintas e rotuladas.
- Convergências não parecem decisões novas.
- Loops têm condição de entrada ou saída compreensível.
- Não há IDs duplicados, destinos inexistentes ou nós isolados acidentais.

## Fidelidade

- Compare cada atividade, condição, responsável, mensagem e exceção com a fonte.
- Diferencie conteúdo fornecido, inferência de estrutura e suposição.
- Confirme que a direção das setas corresponde ao significado dos rótulos.
- Em BPMN, valide semântica no modeler de destino quando houver execução.

## Visual

Inspecione o SVG inteiro e também em 200% e 400%:

- texto legível e não cortado;
- formas sem sobreposição;
- setas ligadas às formas corretas;
- rótulos sem colisão;
- linhas sem atravessar nós;
- decisões e retornos fáceis de seguir;
- contraste suficiente;
- margens externas presentes;
- legenda coerente;
- ausência de pixels borrados.

## Formatos

- Abra o SVG em navegador e em pelo menos um segundo visualizador quando disponível.
- Confirme que o `viewBox` contém todo o conteúdo.
- Se houver PNG, compare-o com o SVG e confirme a resolução final.
- Se houver PDF, verifique página, escala, fontes e quebras.
- Mantenha fonte e saída com nomes relacionados e versão compatível.

## Automação incluída

Execute o validador com a fonte JSON quando disponível:

```bash
python3 flowchart-designer/scripts/validate_flowchart.py diagrama.svg --source diagrama.flow.json
```

O script detecta problemas estruturais e de empacotamento. A inspeção visual continua obrigatória.
