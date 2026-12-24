# Graph Report - Testeacucar  (2026-12-24)

## Corpus Check
- 3 files · ~9,526 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 121 nodes · 305 edges · 7 communities (6 shown, 1 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 35 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Em torno de Aba relatorio: Relatório de voo
- Em torno de index.html
- Em torno de clima()
- Em torno de CONTEXTO-APP-PULVERIZACAO.md
- Em torno de abreMapa()
- Em torno de jget()
- Em torno de README.md

## God Nodes (most connected - your core abstractions)
1. `clima()` - 25 edges
2. `Aba relatorio: Relatório de voo` - 16 edges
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
- `5. Fontes de dados` --rationale_for--> `avisos()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html

## Import Cycles
- None detected.

## Communities (7 total, 1 thin omitted)

### Community 0 - "Em torno de Aba relatorio: Relatório de voo"
Cohesion: 0.19
Nodes (24): Aba calda: Calda e tanque, Aba relatorio: Relatório de voo, 4. Estrutura do app, Chaves de localStorage, Fórmulas de calibração (todas em km/h), Limites do T70P (objeto D no código), Estado cal: valores planejados do voo, Estado voos: diário de aplicações (+16 more)

### Community 1 - "Em torno de index.html"
Cohesion: 0.12
Nodes (20): Aba planejar: Planejar na véspera, Planilha do DJI SmartFarm, Fonte apiprevmet3.inmet.gov.br, abre(), abreZip(), avisos(), bordakm(), dentro() (+12 more)

### Community 2 - "Em torno de clima()"
Cohesion: 0.20
Nodes (22): Aba condicoes: Condições no seu ponto, 6. Normas e cálculos agronômicos, 7. Inversão térmica — leia antes de mexer, 9. Layout da aba Condições (aprovado, não mexer sem pedir), Bloco da gota, Estado CL: clima atual, Estado INV: inversão térmica, Estado KP: índice geomagnético (+14 more)

### Community 3 - "Em torno de CONTEXTO-APP-PULVERIZACAO.md"
Cohesion: 0.13
Nodes (16): 10. Testes Playwright, 11. Pendências, 12. Hosts liberados na rede da sessão, 13. Avisos para quem continuar, 1. O que é, 2. Onde está, 3. Regras de trabalho combinadas, 5. Fontes de dados (+8 more)

### Community 4 - "Em torno de abreMapa()"
Cohesion: 0.21
Nodes (16): Mapa da área, Fonte cdn.jsdelivr.net, Fonte server.arcgisonline.com, abreMapa(), carregaLeaflet(), cruza(), fechaMapa(), mapaSt() (+8 more)

### Community 5 - "Em torno de jget()"
Cohesion: 0.15
Nodes (16): Fonte api.met.no, Fonte apitempo.inmet.gov.br, Fonte geocoding-api.open-meteo.com, Fonte historical-forecast-api.open-meteo.com, Fonte mesonet.agron.iastate.edu, Fonte weather.googleapis.com, climaVoo(), fonteGoogle() (+8 more)

## Knowledge Gaps
- **20 isolated node(s):** `Fonte historical-forecast-api.open-meteo.com`, `Fonte cdn.jsdelivr.net`, `Fonte server.arcgisonline.com`, `Fonte mesonet.agron.iastate.edu`, `Fonte apitempo.inmet.gov.br` (+15 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 24 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `clima()` connect `Em torno de clima()` to `Em torno de Aba relatorio: Relatório de voo`, `Em torno de index.html`, `Em torno de CONTEXTO-APP-PULVERIZACAO.md`, `Em torno de jget()`?**
  _High betweenness centrality (0.007) - this node is a cross-community bridge._
- **What connects `Fonte historical-forecast-api.open-meteo.com`, `Fonte cdn.jsdelivr.net`, `Fonte server.arcgisonline.com` to the rest of the system?**
  _20 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Em torno de index.html` be split into smaller, more focused modules?**
  _Cohesion score 0.11956521739130435 - nodes in this community are weakly interconnected._
- **Why does `condicoes()` connect `Em torno de clima()` to `Em torno de index.html`?**
  _High betweenness centrality (0.004) - this node is a cross-community bridge._
- **Should `Em torno de CONTEXTO-APP-PULVERIZACAO.md` be split into smaller, more focused modules?**
  _Cohesion score 0.1323529411764706 - nodes in this community are weakly interconnected._
- **Why does `5. Fontes de dados` connect `Em torno de CONTEXTO-APP-PULVERIZACAO.md` to `Em torno de index.html`, `Em torno de clima()`, `Em torno de abreMapa()`, `Em torno de jget()`?**
  _High betweenness centrality (0.003) - this node is a cross-community bridge._