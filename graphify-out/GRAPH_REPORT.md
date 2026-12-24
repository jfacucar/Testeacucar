# Graph Report - Testeacucar  (2026-12-24)

## Corpus Check
- 3 files · ~18,646 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 226 nodes · 662 edges · 8 communities (7 shown, 1 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 64 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Em torno de index.html
- Em torno de Aba relatorio: Relatório de voo
- Em torno de clima()
- Em torno de sincroniza()
- Em torno de condicoes()
- Em torno de abreMapa()
- Em torno de 5. Fontes de dados
- Em torno de README.md

## God Nodes (most connected - your core abstractions)
1. `Aba relatorio: Relatório de voo` - 39 edges
2. `sincroniza()` - 26 edges
3. `clima()` - 25 edges
4. `posvoo()` - 19 edges
5. `condicoes()` - 16 edges
6. `salvar()` - 16 edges
7. `comeca()` - 16 edges
8. `esc()` - 15 edges
9. `Estado voos: diário de aplicações` - 15 edges
10. `tudo()` - 13 edges

## Surprising Connections (you probably didn't know these)
- `Limites do T70P (objeto D no código)` --rationale_for--> `plano()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Fórmulas de calibração (todas em km/h)` --rationale_for--> `plano()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Chaves de localStorage` --rationale_for--> `salvar()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Chaves de localStorage` --rationale_for--> `tabela()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `5. Fontes de dados` --rationale_for--> `fonteGoogle()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html

## Import Cycles
- None detected.

## Communities (8 total, 1 thin omitted)

### Community 0 - "Em torno de index.html"
Cohesion: 0.08
Nodes (47): Aba clientes: Meus clientes, Aba equipe: Equipe, Aba produtos: Meus produtos, Chaves de localStorage, Login e nuvem, Relatório operacional em PDF, Fonte firestore.googleapis.com, Fonte securetoken.googleapis.com (+39 more)

### Community 1 - "Em torno de Aba relatorio: Relatório de voo"
Cohesion: 0.11
Nodes (41): Aba calda: Calda e tanque, Aba relatorio: Relatório de voo, Um voo não passa para o outro, Estado cal: valores planejados do voo, Estado CL: clima atual, Fonte geocoding-api.open-meteo.com, assMostra(), bicosPoe() (+33 more)

### Community 2 - "Em torno de clima()"
Cohesion: 0.10
Nodes (34): Aba condicoes: Condições no seu ponto, Aba planejar: Planejar na véspera, 8. Satélite — o que foi aprendido, Rumo da nuvem — tentado e descartado, Fonte api.met.no, Fonte api.open-meteo.com, Fonte apitempo.inmet.gov.br, Fonte gibs.earthdata.nasa.gov (+26 more)

### Community 3 - "Em torno de sincroniza()"
Cohesion: 0.16
Nodes (32): Aba conta: Minha conta, Cadastros: clientes e produtos, Estado voos: diário de aplicações, abre(), cadGrava(), cliMostra(), comeca(), djiMostra() (+24 more)

### Community 4 - "Em torno de condicoes()"
Cohesion: 0.11
Nodes (25): 10. Testes Playwright, 11. Pendências, 12. Hosts liberados na rede da sessão, 13. Avisos para quem continuar, 1. O que é, 2. Onde está, 3. Regras de trabalho combinadas, 4. Estrutura do app (+17 more)

### Community 5 - "Em torno de abreMapa()"
Cohesion: 0.16
Nodes (21): Mapa da área, Fonte cdn.jsdelivr.net, Fonte server.arcgisonline.com, abreMapa(), carregaLeaflet(), cruza(), emMetros(), enxuga() (+13 more)

### Community 6 - "Em torno de 5. Fontes de dados"
Cohesion: 0.12
Nodes (18): 5. Fontes de dados, CEMADEN — descartado, não insista, Equipamentos, Planilha do DJI SmartFarm, Procurar pela molécula, Unidade da dose, Fonte apiprevmet3.inmet.gov.br, abreZip() (+10 more)

## Knowledge Gaps
- **22 isolated node(s):** `Fonte securetoken.googleapis.com`, `Fonte firestore.googleapis.com`, `Fonte cdn.jsdelivr.net`, `Fonte mesonet.agron.iastate.edu`, `Fonte apitempo.inmet.gov.br` (+17 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 27 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `sincroniza()` connect `Em torno de sincroniza()` to `Em torno de index.html`, `Em torno de Aba relatorio: Relatório de voo`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **What connects `Fonte securetoken.googleapis.com`, `Fonte firestore.googleapis.com`, `Fonte cdn.jsdelivr.net` to the rest of the system?**
  _22 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Em torno de index.html` be split into smaller, more focused modules?**
  _Cohesion score 0.07692307692307693 - nodes in this community are weakly interconnected._
- **Why does `posvoo()` connect `Em torno de Aba relatorio: Relatório de voo` to `Em torno de clima()`, `Em torno de sincroniza()`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Should `Em torno de Aba relatorio: Relatório de voo` be split into smaller, more focused modules?**
  _Cohesion score 0.11219512195121951 - nodes in this community are weakly interconnected._
- **Why does `tudo()` connect `Em torno de Aba relatorio: Relatório de voo` to `Em torno de index.html`, `Em torno de condicoes()`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._
- **Should `Em torno de clima()` be split into smaller, more focused modules?**
  _Cohesion score 0.09803921568627451 - nodes in this community are weakly interconnected._