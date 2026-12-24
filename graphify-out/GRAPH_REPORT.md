# Graph Report - Testeacucar  (2026-12-24)

## Corpus Check
- 3 files · ~7,806 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 101 nodes · 250 edges · 8 communities (7 shown, 1 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 29 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Em torno de clima()
- Em torno de Aba relatorio: Relatório de voo
- Em torno de index.html
- Em torno de jget()
- Em torno de condicoes()
- Em torno de CONTEXTO-APP-PULVERIZACAO.md
- Em torno de salvar()
- Em torno de README.md

## God Nodes (most connected - your core abstractions)
1. `clima()` - 25 edges
2. `condicoes()` - 15 edges
3. `Aba relatorio: Relatório de voo` - 13 edges
4. `jget()` - 12 edges
5. `desenha()` - 11 edges
6. `esc()` - 10 edges
7. `salvar()` - 10 edges
8. `Aba condicoes: Condições no seu ponto` - 10 edges
9. `posvoo()` - 9 edges
10. `climaVoo()` - 9 edges

## Surprising Connections (you probably didn't know these)
- `Limites do T70P (objeto D no código)` --rationale_for--> `plano()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Fórmulas de calibração (todas em km/h)` --rationale_for--> `plano()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Chaves de localStorage` --rationale_for--> `mostraChave()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Chaves de localStorage` --rationale_for--> `mostraToken()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `5. Fontes de dados` --rationale_for--> `avisos()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html

## Import Cycles
- None detected.

## Communities (8 total, 1 thin omitted)

### Community 0 - "Em torno de clima()"
Cohesion: 0.16
Nodes (19): Aba condicoes: Condições no seu ponto, 8. Satélite — o que foi aprendido, Rumo da nuvem — tentado e descartado, Fonte apitempo.inmet.gov.br, Fonte gibs.earthdata.nasa.gov, Fonte mesonet.agron.iastate.edu, clima(), frente() (+11 more)

### Community 1 - "Em torno de Aba relatorio: Relatório de voo"
Cohesion: 0.25
Nodes (18): Aba calda: Calda e tanque, Aba relatorio: Relatório de voo, Planilha do DJI SmartFarm, Estado cal: valores planejados do voo, Fonte geocoding-api.open-meteo.com, Fonte historical-forecast-api.open-meteo.com, calda(), climaReg() (+10 more)

### Community 2 - "Em torno de index.html"
Cohesion: 0.19
Nodes (11): Aba planejar: Planejar na véspera, Fonte apiprevmet3.inmet.gov.br, abre(), abreZip(), avisos(), bordakm(), dentro(), lePlanilha() (+3 more)

### Community 3 - "Em torno de jget()"
Cohesion: 0.18
Nodes (14): 5. Fontes de dados, 7. Inversão térmica — leia antes de mexer, CEMADEN — descartado, não insista, Fonte api.met.no, Fonte api.open-meteo.com, Fonte services.swpc.noaa.gov, Fonte weather.googleapis.com, fonteGoogle() (+6 more)

### Community 4 - "Em torno de condicoes()"
Cohesion: 0.26
Nodes (14): 6. Normas e cálculos agronômicos, 9. Layout da aba Condições (aprovado, não mexer sem pedir), Bloco da gota, Estado CL: clima atual, Estado INV: inversão térmica, Estado KP: índice geomagnético, card(), ceu() (+6 more)

### Community 5 - "Em torno de CONTEXTO-APP-PULVERIZACAO.md"
Cohesion: 0.18
Nodes (10): 10. Testes Playwright, 11. Pendências, 12. Hosts liberados na rede da sessão, 13. Avisos para quem continuar, 1. O que é, 2. Onde está, 3. Regras de trabalho combinadas, 4. Estrutura do app (+2 more)

### Community 6 - "Em torno de salvar()"
Cohesion: 0.36
Nodes (8): Chaves de localStorage, Estado voos: diário de aplicações, djiMostra(), mostraChave(), mostraToken(), salvar(), setV(), tabela()

## Knowledge Gaps
- **18 isolated node(s):** `Fonte historical-forecast-api.open-meteo.com`, `Fonte mesonet.agron.iastate.edu`, `Fonte apitempo.inmet.gov.br`, `Fonte services.swpc.noaa.gov`, `Fonte apiprevmet3.inmet.gov.br` (+13 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 22 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `clima()` connect `Em torno de clima()` to `Em torno de Aba relatorio: Relatório de voo`, `Em torno de index.html`, `Em torno de jget()`, `Em torno de condicoes()`?**
  _High betweenness centrality (0.011) - this node is a cross-community bridge._
- **What connects `Fonte historical-forecast-api.open-meteo.com`, `Fonte mesonet.agron.iastate.edu`, `Fonte apitempo.inmet.gov.br` to the rest of the system?**
  _18 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `condicoes()` connect `Em torno de condicoes()` to `Em torno de clima()`?**
  _High betweenness centrality (0.006) - this node is a cross-community bridge._
- **Why does `posvoo()` connect `Em torno de Aba relatorio: Relatório de voo` to `Em torno de salvar()`?**
  _High betweenness centrality (0.003) - this node is a cross-community bridge._