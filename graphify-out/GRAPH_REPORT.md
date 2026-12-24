# Graph Report - Testeacucar  (2026-12-24)

## Corpus Check
- 3 files · ~11,118 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 149 nodes · 390 edges · 7 communities (6 shown, 1 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 42 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Em torno de clima()
- Em torno de index.html
- Em torno de Aba relatorio: Relatório de voo
- Em torno de posvoo()
- Em torno de CONTEXTO-APP-PULVERIZACAO.md
- Em torno de abreMapa()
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

## Communities (7 total, 1 thin omitted)

### Community 0 - "Em torno de clima()"
Cohesion: 0.12
Nodes (35): Aba condicoes: Condições no seu ponto, 6. Normas e cálculos agronômicos, 7. Inversão térmica — leia antes de mexer, 9. Layout da aba Condições (aprovado, não mexer sem pedir), Bloco da gota, Estado CL: clima atual, Estado INV: inversão térmica, Estado KP: índice geomagnético (+27 more)

### Community 1 - "Em torno de index.html"
Cohesion: 0.09
Nodes (29): Aba equipe: Equipe, Aba planejar: Planejar na véspera, Fonte apiprevmet3.inmet.gov.br, Fonte securetoken.googleapis.com, abre(), abreZip(), avisos(), bordakm() (+21 more)

### Community 2 - "Em torno de Aba relatorio: Relatório de voo"
Cohesion: 0.17
Nodes (24): Aba relatorio: Relatório de voo, Chaves de localStorage, Login e nuvem, Estado voos: diário de aplicações, comeca(), conta(), djiMostra(), djiVolta() (+16 more)

### Community 3 - "Em torno de posvoo()"
Cohesion: 0.19
Nodes (19): Aba calda: Calda e tanque, 4. Estrutura do app, Fórmulas de calibração (todas em km/h), Limites do T70P (objeto D no código), Planilha do DJI SmartFarm, Estado cal: valores planejados do voo, Fonte historical-forecast-api.open-meteo.com, calda() (+11 more)

### Community 4 - "Em torno de CONTEXTO-APP-PULVERIZACAO.md"
Cohesion: 0.12
Nodes (17): 10. Testes Playwright, 11. Pendências, 12. Hosts liberados na rede da sessão, 13. Avisos para quem continuar, 1. O que é, 2. Onde está, 3. Regras de trabalho combinadas, 5. Fontes de dados (+9 more)

### Community 5 - "Em torno de abreMapa()"
Cohesion: 0.19
Nodes (17): Mapa da área, Fonte cdn.jsdelivr.net, Fonte server.arcgisonline.com, abreMapa(), carregaLeaflet(), cruza(), fechaMapa(), mapaSt() (+9 more)

## Knowledge Gaps
- **21 isolated node(s):** `Fonte securetoken.googleapis.com`, `Fonte historical-forecast-api.open-meteo.com`, `Fonte cdn.jsdelivr.net`, `Fonte server.arcgisonline.com`, `Fonte mesonet.agron.iastate.edu` (+16 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 26 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `sincroniza()` connect `Em torno de Aba relatorio: Relatório de voo` to `Em torno de index.html`?**
  _High betweenness centrality (0.018) - this node is a cross-community bridge._
- **What connects `Fonte securetoken.googleapis.com`, `Fonte historical-forecast-api.open-meteo.com`, `Fonte cdn.jsdelivr.net` to the rest of the system?**
  _21 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Em torno de clima()` be split into smaller, more focused modules?**
  _Cohesion score 0.11764705882352941 - nodes in this community are weakly interconnected._
- **Why does `tudo()` connect `Em torno de posvoo()` to `Em torno de clima()`, `Em torno de Aba relatorio: Relatório de voo`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._
- **Should `Em torno de index.html` be split into smaller, more focused modules?**
  _Cohesion score 0.09090909090909091 - nodes in this community are weakly interconnected._
- **Why does `rascPoe()` connect `Em torno de abreMapa()` to `Em torno de posvoo()`?**
  _High betweenness centrality (0.013) - this node is a cross-community bridge._
- **Should `Em torno de CONTEXTO-APP-PULVERIZACAO.md` be split into smaller, more focused modules?**
  _Cohesion score 0.12418300653594772 - nodes in this community are weakly interconnected._