"""Gera agrofit.json, a lista de produtos por molécula que o app usa.

Fonte: AGROFIT, Ministério da Agricultura e Pecuária, dados abertos, licença CC BY,
na versão compacta que github.com/RenanRB/agrofit-catalog atualiza toda semana.
Uso: python tools/agrofit.py [products.json]   (sem arquivo, baixa da internet)
"""
import json, re, sys, urllib.request
from pathlib import Path

URL = "https://raw.githubusercontent.com/RenanRB/agrofit-catalog/main/data/products.json"
dados = json.loads(Path(sys.argv[1]).read_text() if len(sys.argv) > 1 else urllib.request.urlopen(URL, timeout=60).read())
assert len(dados["products"]) > 1000, "lista pequena demais"

# não vai em calda de pulverização: inseto vivo, gás, isca, armadilha, semente
FORA = re.compile(r"insetos? vivos?|gerador de g|gás|isca|ferom|semente|termo ?nebuliz|fumigante|^(GE|FS|DS|WS|LS|RB|GB|BB|HN|FU|FK|VP) ", re.I)
TOX = {"1": "I", "2": "II", "3": "III", "4": "IV", "5": "V"}


def molecula(t):
    """Junta os sais da mesma molécula: 2,4-D-dimetilamina e 2,4-D são 2,4-D."""
    n = re.split(r"\s\(", t.strip())[0].strip()
    for base in ("2,4-D", "Picloram", "Glifosato"):
        if re.match(re.escape(base) + r"\b", n, re.I):
            return base
    if re.match("glufosinato", n, re.I):
        return "Glufosinato de amônio"
    if n.lower() == "pidiflumetofem":
        n = "Pidiflumetofen"
    return n[:1].upper() + n[1:]


mols, prods = {}, []
for p in dados["products"]:
    if FORA.search(p["f"] or "") or FORA.search(p["c"] or "") or not p["a"]:
        continue
    partes = []
    for t in re.split(r"\s\+\s", p["a"]):
        c = re.findall(r"\(([\d.,]+ ?[^()]*)\)\s*$", t)
        partes.append((molecula(t), c[0].replace(".", ",") if c else ""))
    partes.sort(key=lambda x: x[0].lower())
    nome = " + ".join(dict.fromkeys(x[0] for x in partes))
    i = mols.setdefault(nome.lower(), [len(mols), nome])[0]
    conc = " + ".join(f"{a} {c}".strip() for a, c in partes)
    m = re.match(r"Categoria (\d)", p["t"] or "")
    tox = TOX.get(m[1], "") if m else "Não classificado" if (p["t"] or "").startswith("Não Classificado") else ""
    prods.append([[b.strip() for b in p["b"] if b.strip()], i, conc, (p["f"] or "").split(" - ")[0], tox, (p["c"] or "").lower(), p["r"]])

saida = {"fonte": "AGROFIT/MAPA, dados abertos, CC BY", "data": dados["source"]["updatedAt"][:10], "m": [n for _, n in sorted(mols.values())], "p": prods}
Path(__file__).parent.parent.joinpath("agrofit.json").write_text(json.dumps(saida, ensure_ascii=False, separators=(",", ":")))
print(len(prods), "registros,", len(mols), "combinações,", sum(len(p[0]) for p in prods), "nomes,", saida["data"])
