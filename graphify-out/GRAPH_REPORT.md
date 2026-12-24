# Graph Report - Testeacucar  (2026-12-24)

## Corpus Check
- 3 files · ~14,020 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 194 nodes · 558 edges · 8 communities (7 shown, 1 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 52 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Em torno de index.html
- Em torno de sincroniza()
- Em torno de clima()
- Em torno de Aba relatorio: Relatório de voo
- Em torno de condicoes()
- Em torno de abreMapa()
- Em torno de Aba equipe: Equipe
- Em torno de README.md

## God Nodes (most connected - your core abstractions)
1. `Aba relatorio: Relatório de voo` - 30 edges
2. `sincroniza()` - 25 edges
3. `clima()` - 25 edges
4. `posvoo()` - 16 edges
5. `salvar()` - 16 edges
6. `comeca()` - 16 edges
7. `condicoes()` - 15 edges
8. `esc()` - 12 edges
9. `jget()` - 12 edges
10. `desenha()` - 11 edges

## Surprising Connections (you probably didn't know these)
- `Limites do T70P (objeto D no código)` --rationale_for--> `plano()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Fórmulas de calibração (todas em km/h)` --rationale_for--> `plano()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Chaves de localStorage` --rationale_for--> `salvar()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Chaves de localStorage` --rationale_for--> `tabela()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `5. Fontes de dados` --rationale_for--> `avisos()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html

## Import Cycles
- None detected.

## Communities (8 total, 1 thin omitted)

### Community 0 - "Em torno de index.html"
Cohesion: 0.08
Nodes (38): Aba planejar: Planejar na véspera, Relatório operacional em PDF, Fonte apiprevmet3.inmet.gov.br, abre(), abreZip(), asPinta(), assTraca(), avisos() (+30 more)

### Community 1 - "Em torno de sincroniza()"
Cohesion: 0.14
Nodes (35): Login e nuvem, Estado voos: diário de aplicações, Fonte firestore.googleapis.com, Fonte securetoken.googleapis.com, comeca(), conta(), djiMostra(), expulsa() (+27 more)

### Community 2 - "Em torno de clima()"
Cohesion: 0.11
Nodes (32): Aba condicoes: Condições no seu ponto, 5. Fontes de dados, 8. Satélite — o que foi aprendido, CEMADEN — descartado, não insista, Rumo da nuvem — tentado e descartado, Fonte api.met.no, Fonte api.open-meteo.com, Fonte apitempo.inmet.gov.br (+24 more)

### Community 3 - "Em torno de Aba relatorio: Relatório de voo"
Cohesion: 0.20
Nodes (26): Aba calda: Calda e tanque, Aba relatorio: Relatório de voo, Planilha do DJI SmartFarm, Um voo não passa para o outro, Estado cal: valores planejados do voo, assMostra(), calda(), climaReg() (+18 more)

### Community 4 - "Em torno de condicoes()"
Cohesion: 0.12
Nodes (24): 10. Testes Playwright, 11. Pendências, 12. Hosts liberados na rede da sessão, 13. Avisos para quem continuar, 1. O que é, 2. Onde está, 3. Regras de trabalho combinadas, 6. Normas e cálculos agronômicos (+16 more)

### Community 5 - "Em torno de abreMapa()"
Cohesion: 0.21
Nodes (16): Mapa da área, Fonte cdn.jsdelivr.net, Fonte server.arcgisonline.com, abreMapa(), carregaLeaflet(), cruza(), fechaMapa(), folhaMapa() (+8 more)

### Community 6 - "Em torno de Aba equipe: Equipe"
Cohesion: 0.19
Nodes (15): Aba equipe: Equipe, 4. Estrutura do app, Chaves de localStorage, Fórmulas de calibração (todas em km/h), Limites do T70P (objeto D no código), cfgLe(), cfgManda(), cfgPoe() (+7 more)

## Knowledge Gaps
- **20 isolated node(s):** `Fonte securetoken.googleapis.com`, `Fonte firestore.googleapis.com`, `Fonte cdn.jsdelivr.net`, `Fonte mesonet.agron.iastate.edu`, `Fonte apitempo.inmet.gov.br` (+15 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 25 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `sincroniza()` connect `Em torno de sincroniza()` to `Em torno de index.html`, `Em torno de Aba equipe: Equipe`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **What connects `Fonte securetoken.googleapis.com`, `Fonte firestore.googleapis.com`, `Fonte cdn.jsdelivr.net` to the rest of the system?**
  _20 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Em torno de index.html` be split into smaller, more focused modules?**
  _Cohesion score 0.07641196013289037 - nodes in this community are weakly interconnected._
- **Why does `posvoo()` connect `Em torno de Aba relatorio: Relatório de voo` to `Em torno de index.html`, `Em torno de sincroniza()`, `Em torno de condicoes()`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._
- **Should `Em torno de sincroniza()` be split into smaller, more focused modules?**
  _Cohesion score 0.13781512605042018 - nodes in this community are weakly interconnected._
- **Should `Em torno de clima()` be split into smaller, more focused modules?**
  _Cohesion score 0.10685483870967742 - nodes in this community are weakly interconnected._
- **Should `Em torno de condicoes()` be split into smaller, more focused modules?**
  _Cohesion score 0.12333333333333334 - nodes in this community are weakly interconnected._