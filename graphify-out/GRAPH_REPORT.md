# Graph Report - Testeacucar  (2026-12-24)

## Corpus Check
- 3 files · ~13,056 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 184 nodes · 495 edges · 12 communities (11 shown, 1 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 47 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Em torno de clima()
- Em torno de 5. Fontes de dados
- Em torno de Aba relatorio: Relatório de voo
- Em torno de abreMapa()
- Em torno de sincroniza()
- Em torno de CONTEXTO-APP-PULVERIZACAO.md
- Em torno de index.html
- Em torno de Aba equipe: Equipe
- Em torno de prLoja()
- Em torno de folha()
- Em torno de fbTok()
- Em torno de README.md

## God Nodes (most connected - your core abstractions)
1. `Aba relatorio: Relatório de voo` - 26 edges
2. `clima()` - 25 edges
3. `sincroniza()` - 20 edges
4. `condicoes()` - 15 edges
5. `salvar()` - 14 edges
6. `comeca()` - 13 edges
7. `posvoo()` - 12 edges
8. `jget()` - 12 edges
9. `desenha()` - 11 edges
10. `esc()` - 11 edges

## Surprising Connections (you probably didn't know these)
- `Limites do T70P (objeto D no código)` --rationale_for--> `plano()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Fórmulas de calibração (todas em km/h)` --rationale_for--> `plano()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Chaves de localStorage` --rationale_for--> `mostraChave()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `Chaves de localStorage` --rationale_for--> `mostraToken()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html
- `5. Fontes de dados` --rationale_for--> `satelite()`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → index.html

## Import Cycles
- None detected.

## Communities (12 total, 1 thin omitted)

### Community 0 - "Em torno de clima()"
Cohesion: 0.14
Nodes (28): Aba condicoes: Condições no seu ponto, Aba planejar: Planejar na véspera, 6. Normas e cálculos agronômicos, 9. Layout da aba Condições (aprovado, não mexer sem pedir), Bloco da gota, Estado CL: clima atual, Estado INV: inversão térmica, Estado KP: índice geomagnético (+20 more)

### Community 1 - "Em torno de 5. Fontes de dados"
Cohesion: 0.11
Nodes (24): 5. Fontes de dados, 7. Inversão térmica — leia antes de mexer, Atualização sozinha, CEMADEN — descartado, não insista, Fonte api.met.no, Fonte api.open-meteo.com, Fonte apiprevmet3.inmet.gov.br, Fonte geocoding-api.open-meteo.com (+16 more)

### Community 2 - "Em torno de Aba relatorio: Relatório de voo"
Cohesion: 0.22
Nodes (23): Aba calda: Calda e tanque, Aba relatorio: Relatório de voo, Planilha do DJI SmartFarm, Estado cal: valores planejados do voo, Fonte historical-forecast-api.open-meteo.com, assMostra(), calda(), climaReg() (+15 more)

### Community 3 - "Em torno de abreMapa()"
Cohesion: 0.14
Nodes (22): Mapa da área, Fonte cdn.jsdelivr.net, Fonte server.arcgisonline.com, abreMapa(), abreZip(), carregaLeaflet(), cruza(), emMetros() (+14 more)

### Community 4 - "Em torno de sincroniza()"
Cohesion: 0.22
Nodes (19): Chaves de localStorage, Login e nuvem, Estado voos: diário de aplicações, comeca(), conta(), djiMostra(), ficha(), guarda() (+11 more)

### Community 5 - "Em torno de CONTEXTO-APP-PULVERIZACAO.md"
Cohesion: 0.13
Nodes (15): 10. Testes Playwright, 11. Pendências, 12. Hosts liberados na rede da sessão, 13. Avisos para quem continuar, 1. O que é, 2. Onde está, 3. Regras de trabalho combinadas, 4. Estrutura do app (+7 more)

### Community 6 - "Em torno de index.html"
Cohesion: 0.17
Nodes (11): abre(), asPinta(), assTraca(), cidDJI(), lgModo(), menu(), pedeConta(), voosDJI() (+3 more)

### Community 7 - "Em torno de Aba equipe: Equipe"
Cohesion: 0.31
Nodes (10): Aba equipe: Equipe, cfgLe(), empGuarda(), empMostra(), leEquipe(), metodo(), mostraChave(), mostraEquipe() (+2 more)

### Community 8 - "Em torno de prLoja()"
Cohesion: 0.27
Nodes (10): cfgManda(), cfgPoe(), prApaga(), prLimpa(), prLoja(), prPoe(), prSobe(), prTira() (+2 more)

### Community 9 - "Em torno de folha()"
Cohesion: 0.31
Nodes (9): Relatório operacional em PDF, fazPDF(), folha(), pdfAbre(), prAbre(), prBusca(), prMostra(), prPega() (+1 more)

### Community 10 - "Em torno de fbTok()"
Cohesion: 0.40
Nodes (5): Fonte securetoken.googleapis.com, expulsa(), fbPede(), fbTok(), guardaSessao()

## Knowledge Gaps
- **21 isolated node(s):** `Fonte securetoken.googleapis.com`, `Fonte historical-forecast-api.open-meteo.com`, `Fonte cdn.jsdelivr.net`, `Fonte mesonet.agron.iastate.edu`, `Fonte apitempo.inmet.gov.br` (+16 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 26 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `sincroniza()` connect `Em torno de sincroniza()` to `Em torno de Aba equipe: Equipe`, `Em torno de prLoja()`, `Em torno de fbTok()`?**
  _High betweenness centrality (0.018) - this node is a cross-community bridge._
- **What connects `Fonte securetoken.googleapis.com`, `Fonte historical-forecast-api.open-meteo.com`, `Fonte cdn.jsdelivr.net` to the rest of the system?**
  _21 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Em torno de clima()` be split into smaller, more focused modules?**
  _Cohesion score 0.13756613756613756 - nodes in this community are weakly interconnected._
- **Why does `posvoo()` connect `Em torno de Aba relatorio: Relatório de voo` to `Em torno de sincroniza()`?**
  _High betweenness centrality (0.013) - this node is a cross-community bridge._
- **Should `Em torno de 5. Fontes de dados` be split into smaller, more focused modules?**
  _Cohesion score 0.10507246376811594 - nodes in this community are weakly interconnected._
- **Why does `rascPoe()` connect `Em torno de Aba relatorio: Relatório de voo` to `Em torno de abreMapa()`, `Em torno de folha()`?**
  _High betweenness centrality (0.011) - this node is a cross-community bridge._
- **Should `Em torno de abreMapa()` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._