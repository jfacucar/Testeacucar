# App de conferência de pulverização (DJI Agras T70P)

## Regras
- Falar em português do Brasil. Velocidade sempre em km/h.
- Os limites são fixos: o usuário não edita valores.
- Mexer só na aba pedida. Sem relatório durante o trabalho, só um resumo curto no fim.
- Nunca pedir chave ou token no chat.

## Usar o grafo antes de varrer o código
O projeto está mapeado em `graphify-out/graph.json`: funções e quem chama quem,
abas, fontes de dados, estado compartilhado e as seções do contexto, tudo com
arquivo e linha. Consulte o grafo primeiro e abra só os trechos que ele apontar.
Se a tarefa pedir mais, leia o que for preciso.

Se o comando não existir: `uv tool install graphifyy`.

| Pergunta | Comando |
|---|---|
| Onde está | `graphify def inversao` |
| Quem usa, o que quebra se mudar | `graphify callers condicoes --depth 3` |
| O que ela chama | `graphify callees clima` |
| Caminho entre duas funções | `graphify chain geo tw` |
| Aba, fontes, estado e regra ligados a ela | `graphify explain "inversao()"` |
| Assunto espalhado | `graphify query "inversao condicoes vento"` |

A ligação "rationale_for" leva à seção do `CONTEXTO-APP-PULVERIZACAO.md` que
explica a função. Leia essa seção antes de mudar a função.

Mudou o `index.html` ou os documentos? Refaça o grafo e envie junto no commit:
`uv tool run --from graphifyy python tools/grafo.py`

Não use `graphify update`: ele não lê o JavaScript de dentro do HTML.

## Antes de dar por pronto
Testar com Playwright em 430x932, pt-BR, America/Fortaleza, -5,95 / -45,55,
com zero erro de console.
