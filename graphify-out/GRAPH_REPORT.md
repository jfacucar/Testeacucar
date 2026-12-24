# Graph Report - Testeacucar  (2026-12-24)

## Corpus Check
- 3 files · ~18,740 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 227 nodes · 666 edges · 8 communities (7 shown, 1 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 64 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Em torno de index.html
- Em torno de sincroniza()
- Em torno de clima()
- Em torno de Aba relatorio: Relatório de voo
- Em torno de condicoes()
- Em torno de abreMapa()
- Em torno de Procurar pela molécula
- Em torno de README.md

## God Nodes (most connected - your core abstractions)
1. `Aba relatorio: Relatório de voo` - 39 edges
2. `sincroniza()` - 26 edges
3. `clima()` - 25 edges
4. `posvoo()` - 19 edges
5. `condicoes()` - 16 edges
6. `salvar()` - 16 edges
7. `comeca()` - 16 edges
8. `Estado voos: diário de aplicações` - 16 edges
9. `esc()` - 15 edges
10. `tabela()` - 13 edges

## Surprising Connections (you probably didn't know these)
- `Limites do T70P (objeto D no código)` --rationale_for--> `plano()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Fórmulas de calibração (todas em km/h)` --rationale_for--> `plano()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Chaves de localStorage` --rationale_for--> `salvar()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Chaves de localStorage` --rationale_for--> `tabela()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Planilha do DJI SmartFarm` --rationale_for--> `climaReg()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html

## Import Cycles
- None detected.

## Communities (8 total, 1 thin omitted)

### Community 0 - "Em torno de index.html"
Cohesion: 0.08
Nodes (43): Aba clientes: Meus clientes, Aba equipe: Equipe, Aba planejar: Planejar na véspera, Aba produtos: Meus produtos, Chaves de localStorage, Planilha do DJI SmartFarm, Relatório operacional em PDF, abreZip() (+35 more)

### Community 1 - "Em torno de sincroniza()"
Cohesion: 0.10
Nodes (47): Aba conta: Minha conta, Cadastros: clientes e produtos, Login e nuvem, Estado voos: diário de aplicações, Fonte firestore.googleapis.com, Fonte securetoken.googleapis.com, abre(), bicosPoe() (+39 more)

### Community 2 - "Em torno de clima()"
Cohesion: 0.08
Nodes (43): Aba condicoes: Condições no seu ponto, 5. Fontes de dados, 7. Inversão térmica — leia antes de mexer, 8. Satélite — o que foi aprendido, CEMADEN — descartado, não insista, Equipamentos, Rumo da nuvem — tentado e descartado, Unidade da dose (+35 more)

### Community 3 - "Em torno de Aba relatorio: Relatório de voo"
Cohesion: 0.13
Nodes (33): Aba calda: Calda e tanque, Aba relatorio: Relatório de voo, 4. Estrutura do app, Fórmulas de calibração (todas em km/h), Limites do T70P (objeto D no código), Estado cal: valores planejados do voo, assMostra(), calda() (+25 more)

### Community 4 - "Em torno de condicoes()"
Cohesion: 0.11
Nodes (28): 10. Testes Playwright, 11. Pendências, 12. Hosts liberados na rede da sessão, 13. Avisos para quem continuar, 1. O que é, 2. Onde está, 3. Regras de trabalho combinadas, 6. Normas e cálculos agronômicos (+20 more)

### Community 5 - "Em torno de abreMapa()"
Cohesion: 0.16
Nodes (21): Mapa da área, Fonte cdn.jsdelivr.net, Fonte server.arcgisonline.com, abreMapa(), carregaLeaflet(), cruza(), emMetros(), enxuga() (+13 more)

### Community 6 - "Em torno de Procurar pela molécula"
Cohesion: 0.83
Nodes (4): Procurar pela molécula, molAbre(), molLe(), molMostra()

## Knowledge Gaps
- **22 isolated node(s):** `Fonte securetoken.googleapis.com`, `Fonte firestore.googleapis.com`, `Fonte cdn.jsdelivr.net`, `Fonte mesonet.agron.iastate.edu`, `Fonte apitempo.inmet.gov.br` (+17 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 27 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `sincroniza()` connect `Em torno de sincroniza()` to `Em torno de index.html`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **What connects `Fonte securetoken.googleapis.com`, `Fonte firestore.googleapis.com`, `Fonte cdn.jsdelivr.net` to the rest of the system?**
  _22 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Em torno de index.html` be split into smaller, more focused modules?**
  _Cohesion score 0.07801418439716312 - nodes in this community are weakly interconnected._
- **Why does `posvoo()` connect `Em torno de Aba relatorio: Relatório de voo` to `Em torno de sincroniza()`, `Em torno de condicoes()`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Should `Em torno de sincroniza()` be split into smaller, more focused modules?**
  _Cohesion score 0.1026827012025902 - nodes in this community are weakly interconnected._
- **Why does `tudo()` connect `Em torno de Aba relatorio: Relatório de voo` to `Em torno de index.html`, `Em torno de condicoes()`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._
- **Should `Em torno de clima()` be split into smaller, more focused modules?**
  _Cohesion score 0.0753045404208195 - nodes in this community are weakly interconnected._