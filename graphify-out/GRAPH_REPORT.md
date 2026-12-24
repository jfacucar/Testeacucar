# Graph Report - Testeacucar  (2026-12-24)

## Corpus Check
- 3 files · ~21,414 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 259 nodes · 773 edges · 9 communities (8 shown, 1 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 65 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Em torno de index.html
- Em torno de Aba relatorio: Relatório de voo
- Em torno de 5. Fontes de dados
- Em torno de clima()
- Em torno de fs()
- Em torno de sincroniza()
- Em torno de abreMapa()
- Em torno de Procurar pela molécula
- Em torno de README.md

## God Nodes (most connected - your core abstractions)
1. `Aba relatorio: Relatório de voo` - 44 edges
2. `sincroniza()` - 28 edges
3. `clima()` - 25 edges
4. `posvoo()` - 20 edges
5. `esc()` - 17 edges
6. `condicoes()` - 16 edges
7. `tabela()` - 16 edges
8. `salvar()` - 16 edges
9. `comeca()` - 16 edges
10. `Estado voos: diário de aplicações` - 15 edges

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

## Communities (9 total, 1 thin omitted)

### Community 0 - "Em torno de index.html"
Cohesion: 0.07
Nodes (43): Aba clientes: Meus clientes, Aba produtos: Meus produtos, Relatório operacional em PDF, Fonte apiprevmet3.inmet.gov.br, Fonte apitempo.inmet.gov.br, Fonte servicodados.ibge.gov.br, asPinta(), assTraca() (+35 more)

### Community 1 - "Em torno de Aba relatorio: Relatório de voo"
Cohesion: 0.11
Nodes (42): Aba calda: Calda e tanque, Aba relatorio: Relatório de voo, 4. Estrutura do app, Fórmulas de calibração (todas em km/h), Limites do T70P (objeto D no código), Planilha do DJI SmartFarm, Um voo não passa para o outro, Estado cal: valores planejados do voo (+34 more)

### Community 2 - "Em torno de 5. Fontes de dados"
Cohesion: 0.06
Nodes (38): 10. Testes Playwright, 11. Pendências, 12. Hosts liberados na rede da sessão, 13. Avisos para quem continuar, 1. O que é, 2. Onde está, 3. Regras de trabalho combinadas, 5. Fontes de dados (+30 more)

### Community 3 - "Em torno de clima()"
Cohesion: 0.12
Nodes (35): Aba condicoes: Condições no seu ponto, Aba planejar: Planejar a aplicação, 6. Normas e cálculos agronômicos, 9. Layout da aba Condições (aprovado, não mexer sem pedir), Bloco da gota, Estado CL: clima atual, Estado INV: inversão térmica, Estado KP: índice geomagnético (+27 more)

### Community 4 - "Em torno de fs()"
Cohesion: 0.10
Nodes (33): Aba conta: Minha conta, Aba equipe: Condições no seu ponto, Chaves de localStorage, Fonte firestore.googleapis.com, Fonte securetoken.googleapis.com, abre(), cfgLe(), cfgManda() (+25 more)

### Community 5 - "Em torno de sincroniza()"
Cohesion: 0.17
Nodes (32): Cadastros: clientes e produtos, Login e nuvem, Estado voos: diário de aplicações, bicosPoe(), cadGrava(), cliMostra(), comeca(), conta() (+24 more)

### Community 6 - "Em torno de abreMapa()"
Cohesion: 0.14
Nodes (23): Mapa da área, Fonte cdn.jsdelivr.net, Fonte server.arcgisonline.com, abreMapa(), abreZip(), carregaLeaflet(), cruza(), emMetros() (+15 more)

### Community 7 - "Em torno de Procurar pela molécula"
Cohesion: 0.83
Nodes (4): Procurar pela molécula, molAbre(), molLe(), molMostra()

## Knowledge Gaps
- **28 isolated node(s):** `Fonte securetoken.googleapis.com`, `Fonte firestore.googleapis.com`, `Fonte geocoding-api.open-meteo.com`, `Fonte cdn.jsdelivr.net`, `Fonte mesonet.agron.iastate.edu` (+23 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 34 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `sincroniza()` connect `Em torno de sincroniza()` to `Em torno de Aba relatorio: Relatório de voo`, `Em torno de fs()`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `5. Fontes de dados` (e.g. with `avisos()` and `fonteGoogle()`) actually correct?**
  _`5. Fontes de dados` has 5 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Fonte securetoken.googleapis.com`, `Fonte firestore.googleapis.com`, `Fonte geocoding-api.open-meteo.com` to the rest of the system?**
  _28 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Em torno de index.html` be split into smaller, more focused modules?**
  _Cohesion score 0.07227891156462585 - nodes in this community are weakly interconnected._
- **Why does `posvoo()` connect `Em torno de Aba relatorio: Relatório de voo` to `Em torno de sincroniza()`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Should `Em torno de Aba relatorio: Relatório de voo` be split into smaller, more focused modules?**
  _Cohesion score 0.11382113821138211 - nodes in this community are weakly interconnected._
- **Why does `tudo()` connect `Em torno de Aba relatorio: Relatório de voo` to `Em torno de index.html`, `Em torno de clima()`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._