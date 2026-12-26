"""Écrit constructions/NN-qK.svg, les programmes .ino et _source/constructions.json.
Usage : python3 exporter.py [NN ...] (sans argument : tous les fichiers pNN.py du dossier)."""
import importlib, json, pathlib, re, sys, xml.dom.minidom
ICI = pathlib.Path(__file__).resolve().parent; SRC = ICI.parents[1]; SORTIE = SRC.parent / 'constructions'
SORTIE.mkdir(exist_ok=True); fiche = SRC / 'constructions.json'
def exposants(svg):
    """Dans les textes : a^1,5 devient un vrai exposant, f_L un vrai indice."""
    def texte(m):
        t = re.sub(r'\^(\((?:[^()]|\([^()]*\))*\)|[−\d,]*\d|[a-zα-ω]+)', lambda q: f'<tspan dy="-.45em" font-size="72%">{q[1][1:-1] if q[1][0] == "(" else q[1]}</tspan><tspan dy=".324em">\u200b</tspan>', m[1])
        return '>' + re.sub(r'(?<=\b[a-zA-Z])_(\w)', r'<tspan dy=".25em" font-size="72%">\1</tspan><tspan dy="-.18em">​</tspan>', t) + '<'
    dessin, sep, script = svg.partition('<script'); return re.sub(r'>([^<>]*[\^_][^<>]*)<', texte, dessin) + sep + script
data = json.loads(fiche.read_text(encoding='utf-8')) if fiche.exists() else {}
for n in sys.argv[1:] or sorted(p.stem[1:] for p in ICI.glob('p[0-9][0-9].py')):
    data[str(int(n))] = L = []
    for i, f in enumerate(importlib.import_module('p' + n).CONSTRUCTIONS, 1):
        s = f(); svg = exposants(s.svg()); xml.dom.minidom.parseString(svg); nom = f'{n}-q{i}.svg'
        (SORTIE / nom).write_text(svg, encoding='utf-8')
        d = dict(svg=nom, titre=s.titre, note=s.note, etapes=[[e[1], e[2].replace('\n!', '\n').replace('\n', ' ')] for e in s.et[1:]],
                 pieces=[(f'{q} × ' if q != 1 else '') + nom_ for nom_, _, q in s.pieces])
        if s.prog: (SORTIE / s.prog[0]).write_text(s.prog[1], encoding='utf-8'); d['prog'] = s.prog[0]
        L.append(d)
    print(n, len(L), 'constructions')
fiche.write_text(json.dumps(dict(sorted(data.items(), key=lambda x: int(x[0]))), ensure_ascii=False, indent=1), encoding='utf-8')
