# Graph Report - Testeacucar  (2026-12-24)

## Corpus Check
- Corpus is ~13,414 words - fits in a single context window. You may not need a graph.

## Summary
- 50 nodes · 63 edges · 8 communities (7 shown, 1 thin omitted)
- Extraction: 57% EXTRACTED · 38% INFERRED · 5% AMBIGUOUS · INFERRED: 24 edges (avg confidence: 0.82)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Regras agronômicas e vento
- Veredito de condições e inversão
- Calibração e gota
- Fontes de clima e INMET
- Fontes de previsão e localização
- Estrutura e limites do T70P
- Calda, tanque e diário
- Satélite e nuvem

## God Nodes (most connected - your core abstractions)
1. `Função clima (orquestra fontes)` - 5 edges
2. `Aba Condições e gota` - 4 edges
3. `Open-Meteo (fonte de clima sem chave)` - 4 edges
4. `Inversão térmica (camada 4 a 20 m)` - 4 edges
5. `Satélite GOES-19 Band 13 com BlueMarble` - 4 edges
6. `Token do INMET (pendente)` - 4 edges
7. `Função condicoes (veredito de condições)` - 4 edges
8. `Aba Calibração` - 3 edges
9. `Aba Limites do T70P` - 3 edges
10. `Limites do T70P (objeto D)` - 3 edges

## Surprising Connections (you probably didn't know these)
- `Função fonteMet (api.met.no)` --conceptually_related_to--> `Faixas internas de temperatura, umidade e bomba (sem norma)`  [AMBIGUOUS]
  index.html → README.md
- `Delta T` --references--> `Bulbo úmido de Stull (2011)`  [INFERRED]
  README.md → CONTEXTO-APP-PULVERIZACAO.md
- `Função satelite (quadros GIBS)` --conceptually_related_to--> `Rumo da nuvem descartado (crescimento confunde deslocamento)`  [AMBIGUOUS]
  index.html → CONTEXTO-APP-PULVERIZACAO.md
- `index.html (app de página única)` --conceptually_related_to--> `Aba Limites do T70P`  [INFERRED]
  index.html → README.md
- `Índice Kp (NOAA SWPC, afeta RTK)` --conceptually_related_to--> `Aba Calibração`  [INFERRED]
  CONTEXTO-APP-PULVERIZACAO.md → README.md

## Communities (8 total, 1 thin omitted)

### Community 0 - "Regras agronômicas e vento"
Cohesion: 0.20
Nodes (9): Delta T, Função fonteOM (Open-Meteo por modelo), Função frente (previsão de 6 h), Função links4 (Windy, Climatempo, INMET, Agrolink), Open-Meteo (fonte de clima sem chave), README do projeto, Aba Calda e tanque, Aba Condições e gota (+1 more)

### Community 1 - "Veredito de condições e inversão"
Cohesion: 0.32
Nodes (6): Bloco da gota (régua e pílulas), Função condicoes (veredito de condições), Função inversao (temperatura 80 m menos 2 m), Função tw (bulbo úmido), Inversão térmica (camada 4 a 20 m), Bulbo úmido de Stull (2011)

### Community 2 - "Calibração e gota"
Cohesion: 0.29
Nodes (6): Fórmulas de calibração (vazão, rendimento, velocidade máxima), Função calib (vazão, uso, rendimento, tanque), Função classe (nome da gota), Função kp (NOAA), Índice Kp (NOAA SWPC, afeta RTK), Aba Calibração

### Community 3 - "Fontes de clima e INMET"
Cohesion: 0.29
Nodes (6): Pedido de token por e-mail ao INMET, Documento de passagem (contexto), Função avisos (avisos INMET ativos), Função reaisInmet (estações INMET), Token do INMET (pendente), Testes Playwright (pasta de sessão perdida)

### Community 4 - "Fontes de previsão e localização"
Cohesion: 0.40
Nodes (5): Google Weather (chave do próprio usuário), Função clima (orquestra fontes), Função fonteGoogle, Função fonteMet (api.met.no), Função geo e porCidade (localização)

### Community 5 - "Estrutura e limites do T70P"
Cohesion: 0.50
Nodes (5): index.html (app de página única), Constante ABAS e navegação por hash, Objeto D com limites do T70P, Aba Limites do T70P, Limites do T70P (objeto D)

### Community 6 - "Calda, tanque e diário"
Cohesion: 0.50
Nodes (4): Chaves de localStorage (voos, chaves de API), Função calda, Diário de voos (salvar, tabela), Função posvoo (taxa real e registro)

## Ambiguous Edges - Review These
- `Faixas internas de temperatura, umidade e bomba (sem norma)` → `Função fonteMet (api.met.no)`  [AMBIGUOUS]
  index.html · relation: conceptually_related_to
- `CEMADEN descartado (CORS restrito)` → `Google Weather (chave do próprio usuário)`  [AMBIGUOUS]
  CONTEXTO-APP-PULVERIZACAO.md · relation: conceptually_related_to
- `Rumo da nuvem descartado (crescimento confunde deslocamento)` → `Função satelite (quadros GIBS)`  [AMBIGUOUS]
  index.html · relation: conceptually_related_to

## Knowledge Gaps
- **12 isolated node(s):** `Aba Calda e tanque`, `Aba Relatório pós-voo`, `Testes Playwright (pasta de sessão perdida)`, `Pedido de token por e-mail ao INMET`, `Função calda` (+7 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 13 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Documento de passagem (contexto)` connect `Fontes de clima e INMET` to `Veredito de condições e inversão`, `Calibração e gota`, `Estrutura e limites do T70P`, `Calda, tanque e diário`, `Satélite e nuvem`?**
  _High betweenness centrality (0.541) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Open-Meteo (fonte de clima sem chave)` (e.g. with `Função fonteOM (Open-Meteo por modelo)` and `Função frente (previsão de 6 h)`) actually correct?**
  _`Open-Meteo (fonte de clima sem chave)` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Aba Calda e tanque`, `Aba Relatório pós-voo`, `Testes Playwright (pasta de sessão perdida)` to the rest of the system?**
  _12 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `README do projeto` connect `Regras agronômicas e vento` to `Calibração e gota`, `Estrutura e limites do T70P`?**
  _High betweenness centrality (0.331) - this node is a cross-community bridge._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `Faixas internas de temperatura, umidade e bomba (sem norma)` and `Função fonteMet (api.met.no)`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._
- **What is the exact relationship between `CEMADEN descartado (CORS restrito)` and `Google Weather (chave do próprio usuário)`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._
- **What is the exact relationship between `Rumo da nuvem descartado (crescimento confunde deslocamento)` and `Função satelite (quadros GIBS)`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._