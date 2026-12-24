# Graph Report - visual-novo  (2026-12-24)

## Corpus Check
- 3 files · ~15,345 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 200 nodes · 578 edges · 8 communities (7 shown, 1 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 53 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Em torno de index.html
- Em torno de clima()
- Em torno de Aba relatorio: Relatório de voo
- Em torno de fs()
- Em torno de CONTEXTO-APP-PULVERIZACAO.md
- Em torno de sincroniza()
- Em torno de prBusca()
- Em torno de README.md

## God Nodes (most connected - your core abstractions)
1. `Aba relatorio: Relatório de voo` - 34 edges
2. `sincroniza()` - 25 edges
3. `clima()` - 25 edges
4. `posvoo()` - 17 edges
5. `condicoes()` - 16 edges
6. `salvar()` - 16 edges
7. `comeca()` - 16 edges
8. `desenha()` - 12 edges
9. `jget()` - 12 edges
10. `esc()` - 11 edges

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
Nodes (42): Mapa da área, Planilha do DJI SmartFarm, Fonte apiprevmet3.inmet.gov.br, Fonte cdn.jsdelivr.net, Fonte server.arcgisonline.com, abre(), abreMapa(), abreZip() (+34 more)

### Community 1 - "Em torno de clima()"
Cohesion: 0.09
Nodes (42): Aba condicoes: Condições no seu ponto, Aba planejar: Planejar na véspera, 6. Normas e cálculos agronômicos, 7. Inversão térmica — leia antes de mexer, 9. Layout da aba Condições (aprovado, não mexer sem pedir), Bloco da gota, Estado INV: inversão térmica, Estado KP: índice geomagnético (+34 more)

### Community 2 - "Em torno de Aba relatorio: Relatório de voo"
Cohesion: 0.14
Nodes (32): Aba calda: Calda e tanque, Aba relatorio: Relatório de voo, Um voo não passa para o outro, Estado cal: valores planejados do voo, Estado CL: clima atual, assMostra(), calda(), climaReg() (+24 more)

### Community 3 - "Em torno de fs()"
Cohesion: 0.13
Nodes (23): Aba equipe: Equipe, Chaves de localStorage, Login e nuvem, Fonte firestore.googleapis.com, Fonte securetoken.googleapis.com, cfgLe(), cfgManda(), cfgPoe() (+15 more)

### Community 4 - "Em torno de CONTEXTO-APP-PULVERIZACAO.md"
Cohesion: 0.09
Nodes (22): 10. Testes Playwright, 11. Pendências, 12. Hosts liberados na rede da sessão, 13. Avisos para quem continuar, 1. O que é, 2. Onde está, 3. Regras de trabalho combinadas, 4. Estrutura do app (+14 more)

### Community 5 - "Em torno de sincroniza()"
Cohesion: 0.23
Nodes (23): Estado voos: diário de aplicações, comeca(), djiMostra(), leVoos(), loja(), montaAbas(), nvDiz(), papel() (+15 more)

### Community 6 - "Em torno de prBusca()"
Cohesion: 0.36
Nodes (8): Relatório operacional em PDF, fazPDF(), folha(), pdfAbre(), prAbre(), prBusca(), prMostra(), prPega()

## Knowledge Gaps
- **20 isolated node(s):** `Fonte securetoken.googleapis.com`, `Fonte firestore.googleapis.com`, `Fonte cdn.jsdelivr.net`, `Fonte mesonet.agron.iastate.edu`, `Fonte apitempo.inmet.gov.br` (+15 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 25 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `sincroniza()` connect `Em torno de sincroniza()` to `Em torno de Aba relatorio: Relatório de voo`, `Em torno de fs()`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **What connects `Fonte securetoken.googleapis.com`, `Fonte firestore.googleapis.com`, `Fonte cdn.jsdelivr.net` to the rest of the system?**
  _20 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Em torno de index.html` be split into smaller, more focused modules?**
  _Cohesion score 0.0841813135985199 - nodes in this community are weakly interconnected._
- **Why does `posvoo()` connect `Em torno de Aba relatorio: Relatório de voo` to `Em torno de clima()`, `Em torno de sincroniza()`?**
  _High betweenness centrality (0.018) - this node is a cross-community bridge._
- **Should `Em torno de clima()` be split into smaller, more focused modules?**
  _Cohesion score 0.08943089430894309 - nodes in this community are weakly interconnected._
- **Why does `tudo()` connect `Em torno de Aba relatorio: Relatório de voo` to `Em torno de clima()`?**
  _High betweenness centrality (0.014) - this node is a cross-community bridge._
- **Should `Em torno de Aba relatorio: Relatório de voo` be split into smaller, more focused modules?**
  _Cohesion score 0.1431451612903226 - nodes in this community are weakly interconnected._