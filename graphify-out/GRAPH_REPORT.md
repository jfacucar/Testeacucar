# Graph Report - Testeacucar  (2026-12-24)

## Corpus Check
- 3 files · ~11,631 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 166 nodes · 441 edges · 13 communities (11 shown, 2 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 42 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Em torno de clima()
- Em torno de Aba relatorio: Relatório de voo
- Em torno de jget()
- Em torno de sincroniza()
- Em torno de index.html
- Em torno de abreMapa()
- Em torno de CONTEXTO-APP-PULVERIZACAO.md
- Em torno de Aba equipe: Equipe
- Em torno de prTodos()
- Em torno de prLoja()
- Em torno de leKML()
- Em torno de abre()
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
- `5. Fontes de dados` --rationale_for--> `satelite()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html

## Import Cycles
- None detected.

## Communities (13 total, 2 thin omitted)

### Community 0 - "Em torno de clima()"
Cohesion: 0.14
Nodes (28): Aba condicoes: Condições no seu ponto, Aba planejar: Planejar na véspera, 6. Normas e cálculos agronômicos, 9. Layout da aba Condições (aprovado, não mexer sem pedir), Bloco da gota, Estado CL: clima atual, Estado INV: inversão térmica, Estado KP: índice geomagnético (+20 more)

### Community 1 - "Em torno de Aba relatorio: Relatório de voo"
Cohesion: 0.17
Nodes (25): Aba calda: Calda e tanque, Aba relatorio: Relatório de voo, 4. Estrutura do app, Fórmulas de calibração (todas em km/h), Limites do T70P (objeto D no código), Planilha do DJI SmartFarm, Estado cal: valores planejados do voo, Fonte historical-forecast-api.open-meteo.com (+17 more)

### Community 2 - "Em torno de jget()"
Cohesion: 0.11
Nodes (23): 5. Fontes de dados, 7. Inversão térmica — leia antes de mexer, CEMADEN — descartado, não insista, Fonte api.met.no, Fonte api.open-meteo.com, Fonte apiprevmet3.inmet.gov.br, Fonte geocoding-api.open-meteo.com, Fonte services.swpc.noaa.gov (+15 more)

### Community 3 - "Em torno de sincroniza()"
Cohesion: 0.26
Nodes (17): Login e nuvem, Estado voos: diário de aplicações, comeca(), conta(), djiMostra(), ficha(), guarda(), leVoos() (+9 more)

### Community 4 - "Em torno de index.html"
Cohesion: 0.18
Nodes (9): Fonte securetoken.googleapis.com, cidDJI(), expulsa(), fbPede(), fbTok(), guardaSessao(), lgModo(), pedeConta() (+1 more)

### Community 5 - "Em torno de abreMapa()"
Cohesion: 0.24
Nodes (14): Mapa da área, Fonte cdn.jsdelivr.net, Fonte server.arcgisonline.com, abreMapa(), carregaLeaflet(), cruza(), medeArea(), mpDesenha() (+6 more)

### Community 6 - "Em torno de CONTEXTO-APP-PULVERIZACAO.md"
Cohesion: 0.17
Nodes (12): 10. Testes Playwright, 11. Pendências, 12. Hosts liberados na rede da sessão, 13. Avisos para quem continuar, 1. O que é, 2. Onde está, 3. Regras de trabalho combinadas, 8. Satélite — o que foi aprendido (+4 more)

### Community 7 - "Em torno de Aba equipe: Equipe"
Cohesion: 0.33
Nodes (9): Aba equipe: Equipe, Chaves de localStorage, cfgLe(), leEquipe(), metodo(), mostraChave(), mostraEquipe(), mostraEspera() (+1 more)

### Community 8 - "Em torno de prTodos()"
Cohesion: 0.33
Nodes (7): cfgManda(), cfgPoe(), prApaga(), prLimpa(), prTira(), prTodos(), sair()

### Community 9 - "Em torno de prLoja()"
Cohesion: 0.40
Nodes (6): prAbre(), prLoja(), prMostra(), prPega(), prPoe(), prSobe()

### Community 10 - "Em torno de leKML()"
Cohesion: 0.40
Nodes (5): abreZip(), emMetros(), enxuga(), leKML(), lePlanilha()

## Knowledge Gaps
- **21 isolated node(s):** `Fonte securetoken.googleapis.com`, `Fonte historical-forecast-api.open-meteo.com`, `Fonte cdn.jsdelivr.net`, `Fonte server.arcgisonline.com`, `Fonte mesonet.agron.iastate.edu` (+16 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 27 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `sincroniza()` connect `Em torno de sincroniza()` to `Em torno de index.html`, `Em torno de Aba equipe: Equipe`, `Em torno de prLoja()`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **What connects `Fonte securetoken.googleapis.com`, `Fonte historical-forecast-api.open-meteo.com`, `Fonte cdn.jsdelivr.net` to the rest of the system?**
  _21 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Em torno de clima()` be split into smaller, more focused modules?**
  _Cohesion score 0.13756613756613756 - nodes in this community are weakly interconnected._
- **Why does `posvoo()` connect `Em torno de Aba relatorio: Relatório de voo` to `Em torno de sincroniza()`?**
  _High betweenness centrality (0.014) - this node is a cross-community bridge._
- **Should `Em torno de jget()` be split into smaller, more focused modules?**
  _Cohesion score 0.11067193675889328 - nodes in this community are weakly interconnected._
- **Why does `rascPoe()` connect `Em torno de Aba relatorio: Relatório de voo` to `Em torno de prLoja()`?**
  _High betweenness centrality (0.012) - this node is a cross-community bridge._