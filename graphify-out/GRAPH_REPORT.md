# Graph Report - Testeacucar  (2026-12-24)

## Corpus Check
- 3 files · ~7,498 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 89 nodes · 202 edges · 7 communities (6 shown, 1 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 25 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Em torno de clima()
- Em torno de tudo()
- Em torno de condicoes()
- Em torno de index.html
- Em torno de CONTEXTO-APP-PULVERIZACAO.md
- Em torno de satelite()
- Em torno de README.md

## God Nodes (most connected - your core abstractions)
1. `clima()` - 25 edges
2. `condicoes()` - 14 edges
3. `desenha()` - 10 edges
4. `jget()` - 10 edges
5. `Aba condicoes: Condições no seu ponto` - 10 edges
6. `esc()` - 9 edges
7. `satelite()` - 9 edges
8. `tudo()` - 9 edges
9. `avisos()` - 8 edges
10. `calib()` - 7 edges

## Surprising Connections (you probably didn't know these)
- `Limites do T70P (objeto D no código)` --rationale_for--> `calib()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Fórmulas de calibração (todas em km/h)` --rationale_for--> `calib()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Chaves de localStorage` --rationale_for--> `mostraChave()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Chaves de localStorage` --rationale_for--> `mostraToken()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `5. Fontes de dados` --rationale_for--> `avisos()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html

## Import Cycles
- None detected.

## Communities (7 total, 1 thin omitted)

### Community 0 - "Em torno de clima()"
Cohesion: 0.14
Nodes (20): 7. Inversão térmica — leia antes de mexer, Fonte api.met.no, Fonte api.open-meteo.com, Fonte apitempo.inmet.gov.br, Fonte geocoding-api.open-meteo.com, Fonte mesonet.agron.iastate.edu, Fonte services.swpc.noaa.gov, clima() (+12 more)

### Community 1 - "Em torno de tudo()"
Cohesion: 0.19
Nodes (19): Aba calda: Calda e tanque, Aba calibracao: Calibração da aplicação, Aba posvoo: Relatório pós-voo, 4. Estrutura do app, Chaves de localStorage, Fórmulas de calibração (todas em km/h), Limites do T70P (objeto D no código), Estado cal: resultado da calibração (+11 more)

### Community 2 - "Em torno de condicoes()"
Cohesion: 0.26
Nodes (15): Aba condicoes: Condições no seu ponto, 6. Normas e cálculos agronômicos, 9. Layout da aba Condições (aprovado, não mexer sem pedir), Bloco da gota, Estado CL: clima atual, Estado INV: inversão térmica, Estado KP: índice geomagnético, card() (+7 more)

### Community 3 - "Em torno de index.html"
Cohesion: 0.20
Nodes (11): Aba modelos: Limites do DJI Agras T70P, Aba planejar: Planejar na véspera, Fonte apiprevmet3.inmet.gov.br, abre(), avisos(), bordakm(), dentro(), janelaCintilacao() (+3 more)

### Community 4 - "Em torno de CONTEXTO-APP-PULVERIZACAO.md"
Cohesion: 0.15
Nodes (12): 10. Testes Playwright, 11. Pendências, 12. Hosts liberados na rede da sessão, 13. Avisos para quem continuar, 1. O que é, 2. Onde está, 3. Regras de trabalho combinadas, 5. Fontes de dados (+4 more)

### Community 5 - "Em torno de satelite()"
Cohesion: 0.40
Nodes (6): 8. Satélite — o que foi aprendido, Rumo da nuvem — tentado e descartado, Fonte gibs.earthdata.nasa.gov, frente(), satelite(), vazia()

## Knowledge Gaps
- **19 isolated node(s):** `Aba modelos: Limites do DJI Agras T70P`, `Fonte mesonet.agron.iastate.edu`, `Fonte apitempo.inmet.gov.br`, `Fonte services.swpc.noaa.gov`, `Fonte apiprevmet3.inmet.gov.br` (+14 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 22 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `clima()` connect `Em torno de clima()` to `Em torno de tudo()`, `Em torno de condicoes()`, `Em torno de index.html`, `Em torno de CONTEXTO-APP-PULVERIZACAO.md`, `Em torno de satelite()`?**
  _High betweenness centrality (0.013) - this node is a cross-community bridge._
- **What connects `Aba modelos: Limites do DJI Agras T70P`, `Fonte mesonet.agron.iastate.edu`, `Fonte apitempo.inmet.gov.br` to the rest of the system?**
  _19 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Em torno de clima()` be split into smaller, more focused modules?**
  _Cohesion score 0.14210526315789473 - nodes in this community are weakly interconnected._
- **Why does `condicoes()` connect `Em torno de condicoes()` to `Em torno de index.html`?**
  _High betweenness centrality (0.007) - this node is a cross-community bridge._
- **Why does `tudo()` connect `Em torno de tudo()` to `Em torno de condicoes()`?**
  _High betweenness centrality (0.003) - this node is a cross-community bridge._