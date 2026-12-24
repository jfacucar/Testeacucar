# Graph Report - Testeacucar  (2026-12-24)

## Corpus Check
- 3 files · ~11,206 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 150 nodes · 392 edges · 8 communities (7 shown, 1 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 42 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Em torno de index.html
- Em torno de clima()
- Em torno de sincroniza()
- Em torno de jget()
- Em torno de Aba relatorio: Relatório de voo
- Em torno de abreMapa()
- Em torno de CONTEXTO-APP-PULVERIZACAO.md
- Em torno de README.md

## God Nodes (most connected - your core abstractions)
1. `clima()` - 25 edges
2. `Aba relatorio: Relatório de voo` - 21 edges
3. `sincroniza()` - 18 edges
4. `condicoes()` - 15 edges
5. `comeca()` - 13 edges
6. `salvar()` - 12 edges
7. `jget()` - 12 edges
8. `desenha()` - 11 edges
9. `esc()` - 11 edges
10. `abreMapa()` - 11 edges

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

### Community 0 - "Em torno de index.html"
Cohesion: 0.11
Nodes (26): Aba equipe: Equipe, Planilha do DJI SmartFarm, Fonte apiprevmet3.inmet.gov.br, Fonte securetoken.googleapis.com, abre(), abreZip(), avisos(), bordakm() (+18 more)

### Community 1 - "Em torno de clima()"
Cohesion: 0.14
Nodes (28): Aba condicoes: Condições no seu ponto, Aba planejar: Planejar na véspera, 6. Normas e cálculos agronômicos, 9. Layout da aba Condições (aprovado, não mexer sem pedir), Bloco da gota, Estado CL: clima atual, Estado INV: inversão térmica, Estado KP: índice geomagnético (+20 more)

### Community 2 - "Em torno de sincroniza()"
Cohesion: 0.18
Nodes (22): Chaves de localStorage, Login e nuvem, Estado voos: diário de aplicações, comeca(), conta(), djiMostra(), ficha(), guarda() (+14 more)

### Community 3 - "Em torno de jget()"
Cohesion: 0.13
Nodes (20): 5. Fontes de dados, 7. Inversão térmica — leia antes de mexer, CEMADEN — descartado, não insista, Fonte api.met.no, Fonte api.open-meteo.com, Fonte geocoding-api.open-meteo.com, Fonte historical-forecast-api.open-meteo.com, Fonte services.swpc.noaa.gov (+12 more)

### Community 4 - "Em torno de Aba relatorio: Relatório de voo"
Cohesion: 0.26
Nodes (17): Aba calda: Calda e tanque, Aba relatorio: Relatório de voo, 4. Estrutura do app, Fórmulas de calibração (todas em km/h), Limites do T70P (objeto D no código), Estado cal: valores planejados do voo, calda(), climaReg() (+9 more)

### Community 5 - "Em torno de abreMapa()"
Cohesion: 0.19
Nodes (17): Mapa da área, Fonte cdn.jsdelivr.net, Fonte server.arcgisonline.com, abreMapa(), carregaLeaflet(), cruza(), fechaMapa(), mapaSt() (+9 more)

### Community 6 - "Em torno de CONTEXTO-APP-PULVERIZACAO.md"
Cohesion: 0.17
Nodes (12): 10. Testes Playwright, 11. Pendências, 12. Hosts liberados na rede da sessão, 13. Avisos para quem continuar, 1. O que é, 2. Onde está, 3. Regras de trabalho combinadas, 8. Satélite — o que foi aprendido (+4 more)

## Knowledge Gaps
- **21 isolated node(s):** `Fonte securetoken.googleapis.com`, `Fonte historical-forecast-api.open-meteo.com`, `Fonte cdn.jsdelivr.net`, `Fonte server.arcgisonline.com`, `Fonte mesonet.agron.iastate.edu` (+16 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 26 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `sincroniza()` connect `Em torno de sincroniza()` to `Em torno de index.html`?**
  _High betweenness centrality (0.018) - this node is a cross-community bridge._
- **What connects `Fonte securetoken.googleapis.com`, `Fonte historical-forecast-api.open-meteo.com`, `Fonte cdn.jsdelivr.net` to the rest of the system?**
  _21 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Em torno de index.html` be split into smaller, more focused modules?**
  _Cohesion score 0.1053763440860215 - nodes in this community are weakly interconnected._
- **Why does `tudo()` connect `Em torno de Aba relatorio: Relatório de voo` to `Em torno de clima()`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._
- **Should `Em torno de clima()` be split into smaller, more focused modules?**
  _Cohesion score 0.13756613756613756 - nodes in this community are weakly interconnected._
- **Why does `rascPoe()` connect `Em torno de abreMapa()` to `Em torno de Aba relatorio: Relatório de voo`?**
  _High betweenness centrality (0.013) - this node is a cross-community bridge._
- **Should `Em torno de jget()` be split into smaller, more focused modules?**
  _Cohesion score 0.13157894736842105 - nodes in this community are weakly interconnected._