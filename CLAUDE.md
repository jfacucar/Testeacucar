# App de conferência de pulverização (DJI Agras T70P)

## Regras
- Falar em português do Brasil. Velocidade sempre em km/h.
- Os limites são fixos: o usuário não edita valores.
- Mexer só na aba pedida. Sem relatório durante o trabalho, só um resumo curto no fim.
- Nunca pedir chave ou token no chat.

## Gastar pouco
- Não ler o `index.html` inteiro. Procurar o nome com Grep e ler só o trecho.
- Só abrir `CONTEXTO-APP-PULVERIZACAO.md` na seção que a tarefa exige
  (7: inversão, 8: satélite, 9: layout da aba Condições).
- Não usar subagentes sem pedido.
- Não refazer o grafo (`graphify-out/`) sem pedido.
- Não ler os `proto*.html`: são protótipos antigos.

## Onde está cada coisa no `index.html`
Abas (`location.hash`, constante `ABAS`): calibracao, condicoes, calda, posvoo, planejar, modelos.

| Assunto | Procurar |
|---|---|
| Limites do drone | `const D=` |
| Calibração | `function calib` |
| Veredito e cartões | `function condicoes`, `function card` |
| Classe de gota, Delta T | `function classe`, `function tw` |
| Clima e fontes | `function clima`, `function fonte` |
| Inversão térmica | `function inversao` |
| Satélite, previsão 6 h | `function satelite`, `function frente` |
| INMET, Kp | `function avisos`, `function reaisInmet`, `function kp` |
| Calda | `function calda` |
| Pós-voo e diário | `function posvoo`, `function salvar`, `function tabela` |

## Antes de dar por pronto
Testar com Playwright em 430x932, pt-BR, America/Fortaleza, -5,95 / -45,55,
com zero erro de console.
