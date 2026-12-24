# Graph Report - Testeacucar  (2026-12-24)

## Corpus Check
- 3 files · ~11,748 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 170 nodes · 449 edges · 8 communities (7 shown, 1 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 43 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Em torno de index.html
- Em torno de CONTEXTO-APP-PULVERIZACAO.md
- Em torno de clima()
- Em torno de Aba relatorio: Relatório de voo
- Em torno de sincroniza()
- Em torno de abreMapa()
- Em torno de Aba equipe: Equipe
- Em torno de README.md

## God Nodes (most connected - your core abstractions)
1. `clima()` - 25 edges
2. `Aba relatorio: Relatório de voo` - 23 edges
3. `sincroniza()` - 20 edges
4. `condicoes()` - 15 edges
5. `salvar()` - 13 edges
6. `comeca()` - 13 edges
7. `jget()` - 12 edges
8. `desenha()` - 11 edges
9. `posvoo()` - 11 edges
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
Cohesion: 0.09
Nodes (35): Planilha do DJI SmartFarm, Fonte apiprevmet3.inmet.gov.br, Fonte securetoken.googleapis.com, abre(), abreZip(), avisos(), bordakm(), cfgManda() (+27 more)

### Community 1 - "Em torno de CONTEXTO-APP-PULVERIZACAO.md"
Cohesion: 0.08
Nodes (33): 10. Testes Playwright, 11. Pendências, 12. Hosts liberados na rede da sessão, 13. Avisos para quem continuar, 1. O que é, 2. Onde está, 3. Regras de trabalho combinadas, 5. Fontes de dados (+25 more)

### Community 2 - "Em torno de clima()"
Cohesion: 0.12
Nodes (31): Aba condicoes: Condições no seu ponto, Aba planejar: Planejar na véspera, 6. Normas e cálculos agronômicos, 9. Layout da aba Condições (aprovado, não mexer sem pedir), Bloco da gota, Estado CL: clima atual, Estado INV: inversão térmica, Estado KP: índice geomagnético (+23 more)

### Community 3 - "Em torno de Aba relatorio: Relatório de voo"
Cohesion: 0.24
Nodes (19): Aba calda: Calda e tanque, Aba relatorio: Relatório de voo, 4. Estrutura do app, Fórmulas de calibração (todas em km/h), Limites do T70P (objeto D no código), Estado cal: valores planejados do voo, calda(), climaReg() (+11 more)

### Community 4 - "Em torno de sincroniza()"
Cohesion: 0.24
Nodes (18): Login e nuvem, Estado voos: diário de aplicações, comeca(), conta(), djiMostra(), ficha(), guarda(), leVoos() (+10 more)

### Community 5 - "Em torno de abreMapa()"
Cohesion: 0.21
Nodes (16): Mapa da área, Fonte cdn.jsdelivr.net, Fonte server.arcgisonline.com, abreMapa(), carregaLeaflet(), cruza(), fechaMapa(), mapaSt() (+8 more)

### Community 6 - "Em torno de Aba equipe: Equipe"
Cohesion: 0.33
Nodes (9): Aba equipe: Equipe, Chaves de localStorage, cfgLe(), leEquipe(), metodo(), mostraChave(), mostraEquipe(), mostraEspera() (+1 more)

## Knowledge Gaps
- **22 isolated node(s):** `Fonte securetoken.googleapis.com`, `Fonte historical-forecast-api.open-meteo.com`, `Fonte cdn.jsdelivr.net`, `Fonte server.arcgisonline.com`, `Fonte mesonet.agron.iastate.edu` (+17 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 28 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `sincroniza()` connect `Em torno de sincroniza()` to `Em torno de index.html`, `Em torno de Aba equipe: Equipe`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **What connects `Fonte securetoken.googleapis.com`, `Fonte historical-forecast-api.open-meteo.com`, `Fonte cdn.jsdelivr.net` to the rest of the system?**
  _22 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Em torno de index.html` be split into smaller, more focused modules?**
  _Cohesion score 0.08536585365853659 - nodes in this community are weakly interconnected._
- **Why does `posvoo()` connect `Em torno de Aba relatorio: Relatório de voo` to `Em torno de sincroniza()`?**
  _High betweenness centrality (0.013) - this node is a cross-community bridge._
- **Should `Em torno de CONTEXTO-APP-PULVERIZACAO.md` be split into smaller, more focused modules?**
  _Cohesion score 0.0766488413547237 - nodes in this community are weakly interconnected._
- **Why does `rascPoe()` connect `Em torno de Aba relatorio: Relatório de voo` to `Em torno de index.html`, `Em torno de abreMapa()`?**
  _High betweenness centrality (0.012) - this node is a cross-community bridge._
- **Should `Em torno de clima()` be split into smaller, more focused modules?**
  _Cohesion score 0.11827956989247312 - nodes in this community are weakly interconnected._