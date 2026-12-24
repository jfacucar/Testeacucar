"""Refaz o grafo do projeto em graphify-out/ a partir do código e dos documentos.

O graphify não lê o JavaScript que mora dentro do index.html. Este script
separa esse trecho mantendo o número das linhas, extrai as funções e chamadas
de verdade e liga cada função à aba, à fonte de dados e à seção do contexto.

Uso:  uv tool install graphifyy
      uv tool run --from graphifyy python tools/grafo.py
"""
import json, re, sys, tempfile
from pathlib import Path

import tree_sitter_javascript
from graphify.analyze import god_nodes, suggest_questions, surprising_connections
from graphify.build import build_from_json
from graphify.cluster import cluster, score_all
from graphify.export import to_html, to_json
from graphify.extract import extract
from graphify.report import generate
from tree_sitter import Language, Parser

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "graphify-out"
CTX = "CONTEXTO-APP-PULVERIZACAO.md"

# Seção do contexto -> funções que ela explica. É a única parte escrita à mão;
# nome que não existir mais no código interrompe o script.
EXPLICA = {
    "Limites do T70P": ["plano"],
    "Fórmulas de calibração": ["plano"],
    "Chaves de localStorage": ["salvar", "tabela", "mostraChave", "mostraToken"],
    "5. Fontes de dados": ["fonteOM", "fonteGoogle", "satelite", "kp", "avisos"],
    "Planilha do DJI SmartFarm": ["lePlanilha", "voosDJI", "climaVoo", "climaReg"],
    "Relatório operacional em PDF": ["folha", "fazPDF", "relCampos", "pdfAbre"],
    "Cadastros: clientes e produtos": ["cadGrava", "cliMostra", "cliUsa", "pdtMostra"],
    "Procurar pela molécula": ["molLe", "molMostra", "molAbre"],
    "Um voo não passa para o outro": ["salvar", "limpaRel", "leituraVale", "climaReg"],
    "Login e nuvem": ["conta", "comeca", "sincroniza", "ficha", "rascTroca", "leEquipe"],
    "Mapa da área": ["abreMapa", "medeArea", "leKML", "fechaMapa"],
    "6. Normas e cálculos": ["tw", "zonaDT", "classe", "condicoes"],
    "7. Inversão térmica": ["inversao", "condicoes"],
    "8. Satélite": ["satelite", "vazia", "frente"],
    "9. Layout da aba Condições": ["condicoes", "desenha", "cena", "veredito"],
}

html = (RAIZ / "index.html").read_text(encoding="utf-8")
linhas = html.split("\n")
nos, arestas = {}, []


def no(i, rotulo, tipo, arquivo, linha):
    nos.setdefault(i, dict(id=i, label=rotulo, file_type=tipo, source_file=arquivo,
                           source_location=f"L{linha}", _origin="semantic"))


def liga(a, b, relacao, arquivo, linha, conf="EXTRACTED", nota=1.0):
    chave = (a, b, relacao)
    if a != b and chave not in vistas:
        vistas.add(chave)
        arestas.append(dict(source=a, target=b, relation=relacao, confidence=conf,
                            confidence_score=nota, source_file=arquivo,
                            source_location=f"L{linha}", weight=1.0, _origin="semantic"))


vistas = set()

# 1. Funções e chamadas, só do script principal do app
ini = html.index("<script>")
fim = html.index("</script>", ini)
js = re.sub(r"[^\n]", "", html[:ini]) + html[ini + len("<script>"):fim]
with tempfile.TemporaryDirectory() as tmp:
    arq = Path(tmp) / "index.js"
    arq.write_text(js, encoding="utf-8")
    ast = extract([arq], cache_root=Path(tmp), root=Path(tmp))
for n in ast["nodes"]:
    n["source_file"] = "index.html"
    if n["id"] == "index":
        n["label"] = "index.html"
    nos[n["id"]] = n
for e in ast["edges"]:
    e["source_file"] = "index.html"
    vistas.add((e["source"], e["target"], e["relation"]))
    arestas.append(e)

# 2. Árvore de sintaxe: onde cada função começa e acaba, e que nomes ela usa
arvore = Parser(Language(tree_sitter_javascript.language())).parse(js.encode())


def desce(n):
    yield n
    for filho in n.children:
        yield from desce(filho)


funcoes = {n.child_by_field_name("name").text.decode(): n for n in desce(arvore.root_node)
           if n.type == "function_declaration"}
fid = {nome: f"index_{nome.lower()}" for nome in funcoes}

# 3. Abas e os campos que moram em cada uma
aba_do_id, aba = {}, None
for k, texto in enumerate(linhas[:html[:ini].count("\n")], 1):
    m = re.search(r'<section class="band" id="(\w+)"', texto)
    if m:
        aba = m[1]
        prox = re.search(r"<h2>(.*?)</h2>", "\n".join(linhas[k:k + 6]))
        nome = re.sub("<.*?>", "", prox[1]) if prox else "Condições no seu ponto"
        no("aba_" + aba, f"Aba {aba}: {nome}", "concept", "index.html", k)
        liga("index", "aba_" + aba, "contains", "index.html", k)
    if aba:
        for i in re.findall(r'\bid="([\w-]+)"', texto):
            aba_do_id[i] = aba
    if "</section>" in texto:
        aba = None

# 4. O que cada função toca: tela, internet, aparelho e estado compartilhado
ESTADO = {"CL": "CL: clima atual", "INV": "INV: inversão térmica", "KP": "KP: índice geomagnético",
          "cal": "cal: valores planejados do voo", "voos": "voos: diário de aplicações"}
for nome, corpo in funcoes.items():
    partes = list(desce(corpo))
    locais = {d.child_by_field_name("name").text.decode() for d in partes if d.type == "variable_declarator"}
    for n in partes:
        k, t = n.start_point[0] + 1, n.text.decode()
        if n.type == "string_fragment":
            quem = n.parent.parent.parent if n.parent.parent else None
            chama = quem.child_by_field_name("function") if quem and quem.type == "call_expression" else None
            if chama is not None and chama.text in (b"$", b"num") and t in aba_do_id:
                liga(fid[nome], "aba_" + aba_do_id[t], "references", "index.html", k)
        if n.type in ("string_fragment", "template_string"):
            # links que a pessoa abre (links4) não são fonte de dados do app
            for h in re.findall(r"https://([\w.-]+)", t) if nome != "links4" else []:
                i = "fonte_" + re.sub(r"\W", "_", h)
                no(i, "Fonte " + h, "concept", "index.html", k)
                liga(fid[nome], i, "references", "index.html", k)
        if n.type == "identifier" and t in ESTADO and t not in locais:
            i = "estado_" + t.lower()
            onde = next(j for j, x in enumerate(linhas, 1) if re.match(rf"(let|const) {t}\s*=", x))
            no(i, "Estado " + ESTADO[t], "concept", "index.html", onde)
            liga(fid[nome], i, "shares_data_with", "index.html", k)

# 5. Documentos: cada título vira um nó, pendurado no título acima
for doc in (CTX, "README.md"):
    raiz = re.sub(r"\W", "_", doc.rsplit(".", 1)[0].lower())
    no(raiz, doc, "document", doc, 1)
    pilha, cerca = [(1, raiz)], False
    for k, t in enumerate((RAIZ / doc).read_text(encoding="utf-8").split("\n"), 1):
        cerca ^= t.startswith("```")
        m = re.match(r"(#{2,4}) (.+)", t)
        if m and not cerca:
            nivel = len(m[1])
            titulo = m[2].replace("`", "")
            i = raiz + "_" + re.sub(r"\W+", "_", titulo.lower()).strip("_")
            no(i, titulo, "document", doc, k)
            while pilha[-1][0] >= nivel:
                pilha.pop()
            liga(pilha[-1][1], i, "contains", doc, k)
            pilha.append((nivel, i))
for trecho, nomes in EXPLICA.items():
    sec = [n for n in nos.values() if n["source_file"] == CTX and trecho in n["label"]]
    if len(sec) != 1 or any(x not in fid for x in nomes):
        sys.exit(f"EXPLICA desatualizado: {trecho!r} -> {nomes}")
    for x in nomes:
        liga(sec[0]["id"], fid[x], "rationale_for", CTX, sec[0]["source_location"][1:], "INFERRED", 0.85)

# 6. Grafo, relatório e página
ext = dict(nodes=list(nos.values()), edges=arestas, hyperedges=[], input_tokens=0, output_tokens=0)
G = build_from_json(ext, root=str(RAIZ), directed=True)
com = cluster(G)
nomes = {c: max(m, key=G.degree) for c, m in com.items()}
nomes = {c: "Em torno de " + G.nodes[n]["label"] for c, n in nomes.items()}
SAIDA.mkdir(exist_ok=True)
if not to_json(G, com, str(SAIDA / "graph.json"), force=True, community_labels=nomes):
    sys.exit("graph.json não foi gravado")
det = dict(total_files=3, total_words=len(html.split()), files={}, skipped_sensitive=[])
(SAIDA / "GRAPH_REPORT.md").write_text(
    generate(G, com, score_all(G, com), nomes, god_nodes(G), surprising_connections(G, com), det,
             dict(input=0, output=0), RAIZ.name, suggested_questions=suggest_questions(G, com, nomes)),
    encoding="utf-8")
to_html(G, com, str(SAIDA / "graph.html"), community_labels=nomes)
print(f"{G.number_of_nodes()} nós, {G.number_of_edges()} ligações, {len(funcoes)} funções")
