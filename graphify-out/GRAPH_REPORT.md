# Graph Report - Testeacucar  (2026-12-24)

## Corpus Check
- 3 files · ~6,971 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 91 nodes · 215 edges · 9 communities (8 shown, 1 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 26 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Em torno de Aba relatorio: Relatório de voo
- Em torno de condicoes()
- Em torno de index.html
- Em torno de CONTEXTO-APP-PULVERIZACAO.md
- Em torno de clima()
- Em torno de jget()
- Em torno de 5. Fontes de dados
- Em torno de fonteGoogle()
- Em torno de README.md

## God Nodes (most connected - your core abstractions)
1. `clima()` - 25 edges
2. `condicoes()` - 15 edges
3. `desenha()` - 11 edges
4. `jget()` - 10 edges
5. `Aba condicoes: Condições no seu ponto` - 10 edges
6. `esc()` - 9 edges
7. `satelite()` - 9 edges
8. `tudo()` - 9 edges
9. `Aba relatorio: Relatório de voo` - 9 edges
10. `salvar()` - 8 edges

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

## Communities (9 total, 1 thin omitted)

### Community 0 - "Em torno de Aba relatorio: Relatório de voo"
Cohesion: 0.21
Nodes (20): Aba calda: Calda e tanque, Aba relatorio: Relatório de voo, 4. Estrutura do app, Chaves de localStorage, Fórmulas de calibração (todas em km/h), Limites do T70P (objeto D no código), Estado cal: valores planejados do voo, Estado voos: diário de aplicações (+12 more)

### Community 1 - "Em torno de condicoes()"
Cohesion: 0.19
Nodes (19): Aba condicoes: Condições no seu ponto, 6. Normas e cálculos agronômicos, 9. Layout da aba Condições (aprovado, não mexer sem pedir), Bloco da gota, Estado CL: clima atual, Estado INV: inversão térmica, Estado KP: índice geomagnético, Fonte geocoding-api.open-meteo.com (+11 more)

### Community 2 - "Em torno de index.html"
Cohesion: 0.22
Nodes (9): Aba planejar: Planejar na véspera, Fonte apiprevmet3.inmet.gov.br, abre(), avisos(), bordakm(), dentro(), links4(), menu() (+1 more)

### Community 3 - "Em torno de CONTEXTO-APP-PULVERIZACAO.md"
Cohesion: 0.17
Nodes (12): 10. Testes Playwright, 11. Pendências, 12. Hosts liberados na rede da sessão, 13. Avisos para quem continuar, 1. O que é, 2. Onde está, 3. Regras de trabalho combinadas, 8. Satélite — o que foi aprendido (+4 more)

### Community 4 - "Em torno de clima()"
Cohesion: 0.28
Nodes (9): Fonte apitempo.inmet.gov.br, Fonte mesonet.agron.iastate.edu, clima(), geo(), momento(), reais(), reaisInmet(), sol() (+1 more)

### Community 5 - "Em torno de jget()"
Cohesion: 0.33
Nodes (7): 7. Inversão térmica — leia antes de mexer, Fonte api.met.no, Fonte api.open-meteo.com, fonteMet(), frente(), inversao(), jget()

### Community 6 - "Em torno de 5. Fontes de dados"
Cohesion: 0.40
Nodes (5): 5. Fontes de dados, CEMADEN — descartado, não insista, Fonte services.swpc.noaa.gov, fonteOM(), kp()

### Community 7 - "Em torno de fonteGoogle()"
Cohesion: 0.67
Nodes (3): Fonte weather.googleapis.com, fonteGoogle(), testaChave()

## Knowledge Gaps
- **18 isolated node(s):** `Fonte mesonet.agron.iastate.edu`, `Fonte apitempo.inmet.gov.br`, `Fonte services.swpc.noaa.gov`, `Fonte apiprevmet3.inmet.gov.br`, `Fonte gibs.earthdata.nasa.gov` (+13 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 22 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `clima()` connect `Em torno de clima()` to `Em torno de Aba relatorio: Relatório de voo`, `Em torno de condicoes()`, `Em torno de index.html`, `Em torno de CONTEXTO-APP-PULVERIZACAO.md`, `Em torno de jget()`, `Em torno de 5. Fontes de dados`, `Em torno de fonteGoogle()`?**
  _High betweenness centrality (0.013) - this node is a cross-community bridge._
- **What connects `Fonte mesonet.agron.iastate.edu`, `Fonte apitempo.inmet.gov.br`, `Fonte services.swpc.noaa.gov` to the rest of the system?**
  _18 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `tudo()` connect `Em torno de Aba relatorio: Relatório de voo` to `Em torno de condicoes()`?**
  _High betweenness centrality (0.003) - this node is a cross-community bridge._