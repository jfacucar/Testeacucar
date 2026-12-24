# Graph Report - Testeacucar  (2026-12-24)

## Corpus Check
- 3 files · ~9,625 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 122 nodes · 307 edges · 11 communities (10 shown, 1 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 36 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Em torno de clima()
- Em torno de jget()
- Em torno de Aba relatorio: Relatório de voo
- Em torno de CONTEXTO-APP-PULVERIZACAO.md
- Em torno de index.html
- Em torno de abreMapa()
- Em torno de satelite()
- Em torno de Mapa da área
- Em torno de mpPontos()
- Em torno de avisos()
- Em torno de README.md

## God Nodes (most connected - your core abstractions)
1. `clima()` - 25 edges
2. `Aba relatorio: Relatório de voo` - 17 edges
3. `condicoes()` - 15 edges
4. `jget()` - 12 edges
5. `desenha()` - 11 edges
6. `abreMapa()` - 11 edges
7. `esc()` - 10 edges
8. `salvar()` - 10 edges
9. `Aba condicoes: Condições no seu ponto` - 10 edges
10. `posvoo()` - 9 edges

## Surprising Connections (you probably didn't know these)
- `Limites do T70P (objeto D no código)` --rationale_for--> `plano()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Fórmulas de calibração (todas em km/h)` --rationale_for--> `plano()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Chaves de localStorage` --rationale_for--> `mostraChave()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Chaves de localStorage` --rationale_for--> `mostraToken()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Chaves de localStorage` --rationale_for--> `salvar()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html

## Import Cycles
- None detected.

## Communities (11 total, 1 thin omitted)

### Community 0 - "Em torno de clima()"
Cohesion: 0.15
Nodes (26): Aba condicoes: Condições no seu ponto, 6. Normas e cálculos agronômicos, 9. Layout da aba Condições (aprovado, não mexer sem pedir), Bloco da gota, Estado CL: clima atual, Estado INV: inversão térmica, Estado KP: índice geomagnético, Fonte apitempo.inmet.gov.br (+18 more)

### Community 1 - "Em torno de jget()"
Cohesion: 0.12
Nodes (21): 5. Fontes de dados, 7. Inversão térmica — leia antes de mexer, CEMADEN — descartado, não insista, Planilha do DJI SmartFarm, Fonte api.met.no, Fonte api.open-meteo.com, Fonte geocoding-api.open-meteo.com, Fonte historical-forecast-api.open-meteo.com (+13 more)

### Community 2 - "Em torno de Aba relatorio: Relatório de voo"
Cohesion: 0.26
Nodes (19): Aba calda: Calda e tanque, Aba relatorio: Relatório de voo, Estado cal: valores planejados do voo, Estado voos: diário de aplicações, calda(), climaReg(), dataBR(), djiMostra() (+11 more)

### Community 3 - "Em torno de CONTEXTO-APP-PULVERIZACAO.md"
Cohesion: 0.14
Nodes (13): 10. Testes Playwright, 11. Pendências, 12. Hosts liberados na rede da sessão, 13. Avisos para quem continuar, 1. O que é, 2. Onde está, 3. Regras de trabalho combinadas, 4. Estrutura do app (+5 more)

### Community 4 - "Em torno de index.html"
Cohesion: 0.27
Nodes (6): Aba planejar: Planejar na véspera, abre(), abreZip(), lePlanilha(), links4(), menu()

### Community 5 - "Em torno de abreMapa()"
Cohesion: 0.33
Nodes (7): Fonte cdn.jsdelivr.net, Fonte server.arcgisonline.com, abreMapa(), carregaLeaflet(), mpEnquadra(), mpGira(), mpLivre()

### Community 6 - "Em torno de satelite()"
Cohesion: 0.40
Nodes (6): 8. Satélite — o que foi aprendido, Rumo da nuvem — tentado e descartado, Fonte gibs.earthdata.nasa.gov, frente(), satelite(), vazia()

### Community 7 - "Em torno de Mapa da área"
Cohesion: 0.33
Nodes (6): Mapa da área, emMetros(), enxuga(), fechaMapa(), leKML(), mapaSt()

### Community 8 - "Em torno de mpPontos()"
Cohesion: 0.60
Nodes (6): cruza(), medeArea(), mpDesenha(), mpLinhas(), mpNumeros(), mpPontos()

### Community 9 - "Em torno de avisos()"
Cohesion: 0.40
Nodes (5): Fonte apiprevmet3.inmet.gov.br, avisos(), bordakm(), dentro(), munperto()

## Knowledge Gaps
- **20 isolated node(s):** `Fonte historical-forecast-api.open-meteo.com`, `Fonte cdn.jsdelivr.net`, `Fonte server.arcgisonline.com`, `Fonte mesonet.agron.iastate.edu`, `Fonte apitempo.inmet.gov.br` (+15 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 24 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `clima()` connect `Em torno de clima()` to `Em torno de jget()`, `Em torno de Aba relatorio: Relatório de voo`, `Em torno de index.html`, `Em torno de satelite()`, `Em torno de avisos()`?**
  _High betweenness centrality (0.007) - this node is a cross-community bridge._
- **What connects `Fonte historical-forecast-api.open-meteo.com`, `Fonte cdn.jsdelivr.net`, `Fonte server.arcgisonline.com` to the rest of the system?**
  _20 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Em torno de jget()` be split into smaller, more focused modules?**
  _Cohesion score 0.12380952380952381 - nodes in this community are weakly interconnected._
- **Why does `5. Fontes de dados` connect `Em torno de jget()` to `Em torno de satelite()`, `Em torno de Mapa da área`, `Em torno de avisos()`?**
  _High betweenness centrality (0.003) - this node is a cross-community bridge._
- **Should `Em torno de CONTEXTO-APP-PULVERIZACAO.md` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._