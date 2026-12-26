"""Moteur des constructions : une petite construction animée par question. Chaque scène fait 640 x 400."""
import re, sys, os, html, math, textwrap
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import dessins as D, moteur as M
from dessins import anim, appear, drop, txt, k
e_ = html.escape
def coupe(s, n):
    """Coupe en lignes sans séparer un nombre de son unité ni laisser une ponctuation double seule."""
    s = re.sub(r' ([:;?!»%°])', '\u00a0\\1', s).replace('« ', '«\u00a0'); s = re.sub(r'(\d) (?=\d|[a-zµ]{1,2}\b)', '\\1\u00a0', s)
    return textwrap.wrap(s, n)
MAT = '#6d4fd0'; PHY = '#1f66b8'; CHI = '#1f7a4d'; ENC = '#2b2150'
DEFS = '''<linearGradient id="cart" x2="0" y2="1"><stop stop-color="#d8b483"/><stop offset="1" stop-color="#c39a64"/></linearGradient>
<linearGradient id="cyl" x2="1"><stop stop-color="#8f959d"/><stop offset=".3" stop-color="#f2f4f6"/><stop offset=".7" stop-color="#bfc4ca"/><stop offset="1" stop-color="#7c828a"/></linearGradient>
<linearGradient id="eau" x2="1"><stop stop-color="#8fc7ea"/><stop offset=".35" stop-color="#d9f0fc"/><stop offset="1" stop-color="#6fb2dd"/></linearGradient>
<linearGradient id="pile" x2="0" y2="1"><stop stop-color="#555b64"/><stop offset=".3" stop-color="#2a2d33"/><stop offset="1" stop-color="#101114"/></linearGradient>
<linearGradient id="or" x2="0" y2="1"><stop stop-color="#f1c56a"/><stop offset=".4" stop-color="#d79a34"/><stop offset="1" stop-color="#a06c17"/></linearGradient>
<linearGradient id="bois" x2="0" y2="1"><stop stop-color="#e9c891"/><stop offset="1" stop-color="#cfa464"/></linearGradient>
<linearGradient id="balance" x2="0" y2="1"><stop stop-color="#fdfdfd"/><stop offset="1" stop-color="#cfd4da"/></linearGradient>
<radialGradient id="bille" cx=".35" cy=".3"><stop stop-color="#fff"/><stop offset=".4" stop-color="#8ec5f0"/><stop offset="1" stop-color="#2a6cab"/></radialGradient>
<marker id="fa" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker>'''


# Sur un écran en hauteur (téléphone) : la scène en haut, le texte en grand dessous, les onglets réduits à des barres.
ETROIT = '''
(function(){var s=document.documentElement;if(!s.querySelector||!s.setCurrentTime)return;
function poser(){var h=innerHeight>innerWidth*1.2;s.setAttribute('viewBox',h?'0 50 680 1310':'0 0 1000 530');s.setAttribute('class',h?'haut':'');
s.querySelector('#onglets').setAttribute('transform',h?'translate(6.4 0) scale(.68 1)':'');s.querySelector('#panneau').setAttribute('transform',h?'translate(-1391 285) scale(2.1)':'')}
poser();addEventListener('resize',poser)})();'''


class Cons:
    """durees : une durée par étape (la 1re est « Matériel »)."""
    def __init__(s, titre, durees):
        s.titre = titre; s.d = durees; s.S = [sum(durees[:i]) for i in range(len(durees))]
        s.T = D.T = float(sum(durees)); s.scene = []; s.et = []; s.pieces = []; s.notions = []; s.prog = None; s.note = ''

    def materiel(s, *pieces):
        """(nom, dessin svg centré dans 120x84, quantité)"""
        s.pieces = pieces

    def etape(s, onglet, titre, texte, m='', p='', c=''):
        s.et.append((onglet, titre, texte, (m, p, c)))
        s.t = s.S[len(s.et) - 1]; s.fin = s.t + s.d[len(s.et) - 1]
        return s.t

    def add(s, x): s.scene.append(x)
    def pose(s, corps, dt=.2, dx=0, dy=-140, dur=1.3): s.add(drop(corps, s.t + dt, dx, dy, dur))
    def montre(s, corps, dt=.2, fin=None): s.add(f'<g opacity="0">{appear(s.t + dt, fin)}{corps}</g>')
    def trace(s, d, col, dt=.2, dur=1.5, L=700, w=3, extra='', fin=None):
        s.add(f'<g opacity="0">{appear(s.t + dt, fin, .1)}<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="{L}" {extra}>{anim("stroke-dashoffset", [(0, L), (s.t + dt, L), (s.t + dt + dur, 0)])}</path></g>')

    def svg(s):
        assert len(s.et) == len(s.d), (s.titre, len(s.et), len(s.d)); D.T = s.T
        n = len(s.et); tw = 960 / n; o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 530" font-family="Segoe UI, Helvetica, Arial, sans-serif" role="img" aria-label="{e_(s.titre)}">',
             '<style>.tab,.cmd{cursor:pointer}.tab:focus,.cmd:focus{outline:none}.tab:focus-visible rect:first-child,.cmd:focus-visible rect{stroke:#ff9d2e;stroke-width:3}.cmd text,.tab text{pointer-events:none;user-select:none}svg.haut .tab text{display:none}.mono{font-family:Consolas,Menlo,monospace}</style>',
             D.defs.replace('</defs>', DEFS + '</defs>'), '<rect width="1000" height="1400" fill="#f3f1fb"/>', txt(20, 37, s.titre, 25, ENC, 700), '<g id="onglets">']
        for i, (ong, *_) in enumerate(s.et):
            x = 20 + i * tw; a = s.S[i]; b = a + s.d[i]; der = i == n - 1
            on = [(0, '#6d4fd0' if i == 0 else '#fff')] + ([(a, '#fff'), (a + .01, '#6d4fd0')] if i else []) + ([] if der else [(b - .01, '#6d4fd0'), (b, '#fff')])
            inv = [(t, '#fff' if v != '#fff' else '#4a3f78') for t, v in on]
            o.append(f'<g class="tab" data-t="{a}" data-e="{b}" tabindex="0" role="button" aria-label="Étape {i} : {e_(ong)}"><rect x="{x:.1f}" y="56" width="{tw - 8:.1f}" height="36" rx="9" fill="#fff" stroke="#cfc6ee">{anim("fill", on)}</rect><text x="{x + (tw - 8) / 2:.1f}" y="80" font-size="{16 if len(ong) < 17 else 14}" font-weight="700" text-anchor="middle" fill="#4a3f78">{anim("fill", inv)}{str(i) + ". " if i else ""}{e_(ong)}</text>'
                     f'<rect x="{x:.1f}" y="97" width="{tw - 8:.1f}" height="8" rx="4" fill="#ddd6f3"/><rect x="{x:.1f}" y="97" height="8" rx="4" width="0" fill="#ff9d2e">{anim("width", [(a, 0), (b - .02, round(tw - 8, 1))] + ([] if der else [(b, 0)]))}</rect></g>')
        o.append('<rect id="barre" x="16" y="92" width="968" height="20" fill="#fff" fill-opacity="0" style="display:none;cursor:pointer;touch-action:none"/></g>')
        for ident, x, l, lab in (('retour', 640, '◀ Retour', 'Étape précédente'), ('pause', 756, '❚❚ Pause', 'Pause ou lecture'), ('avance', 872, 'Avance ▶', 'Étape suivante')):
            o.append(f'<g id="{ident}" class="cmd" tabindex="0" role="button" aria-label="{lab}" style="display:none"><rect x="{x}" y="10" width="108" height="36" rx="9" fill="{"#6d4fd0" if ident == "pause" else ENC}"/><text x="{x + 54}" y="34" font-size="15" font-weight="700" text-anchor="middle" fill="#fff">{l}</text></g>')
        o.append('<clipPath id="sc"><rect width="640" height="400" rx="12"/></clipPath><g transform="translate(20 116)"><rect width="640" height="400" rx="12" fill="#fff" stroke="#ddd6f3"/><g clip-path="url(#sc)">')
        # matériel
        m = [f'<g>{anim("opacity", [(0, 1), (s.d[0] - .3, 1), (s.d[0], 0)])}']
        N = len(s.pieces); col = 4 if N > 6 else 3; lar = 620 / col; hau = 190 if N > col else 260; y0 = 10 if N > col else 70
        for i, (nom, des, q) in enumerate(s.pieces):
            x = 10 + (i % col) * lar; y = y0 + (i // col) * hau; L = coupe((f'{q} × ' if q != 1 else '') + nom, int(lar / 9))
            assert len(L) <= 3, (s.titre, nom)
            m.append(f'<g>{appear(.15 + i * .25)}<rect x="{x + 4:.0f}" y="{y}" width="{lar - 8:.0f}" height="{hau - 10}" rx="10" fill="#f7f6fc" stroke="#e4def7"/><g transform="translate({x + lar / 2:.0f} {y + (hau - 55) / 2:.0f})">{des}</g>' + ''.join(txt(x + lar / 2, y + hau - 20 - 18 * (len(L) - 1 - j), l, 15, ENC, 600, 'middle') for j, l in enumerate(L)) + '</g>')
        o.append(''.join(m) + '</g>'); o += s.scene; o.append('</g></g>')
        # panneau
        o.append('<g id="panneau"><rect x="672" y="116" width="308" height="400" rx="12" fill="#fff" stroke="#ddd6f3"/>')
        for i, (ong, ti, te, f) in enumerate(s.et):
            a = s.S[i]; b = a + s.d[i]; der = i == n - 1
            pts = ([(0, 0), (a, 0), (a + .3, 1)] if i else [(0, 1)]) + ([] if der else [(b - .15, 1), (b, 0)])
            g = [f'<g opacity="{0 if i else 1}">{anim("opacity", pts)}']; y = 146
            for l in coupe((f'{i}. ' if i else '') + ti, 27): g.append(txt(688, y, l, 19, ENC, 700)); y += 24
            y += 6
            for par in te.split('\n'):
                w = par.startswith('!')
                for l in coupe(par.lstrip("!"), 34): g.append(txt(688, y, l, 16, '#b3261e' if w else '#23314a', 700 if w else 400)); y += 22
                y += 5
            F = [(d, c, coupe(x, 36)) for d, c, x in zip(('Maths', 'Physique', 'Chimie'), (MAT, PHY, CHI), f) if x]
            h = sum(20 + 19 * len(L) for *_, L in F) + 12; y1 = 508 - h
            assert y - 14 < y1, (s.titre, ti, 'panneau trop plein', y, y1)
            if F: g.append(f'<rect x="680" y="{y1}" width="292" height="{h}" rx="9" fill="#f7f6fc" stroke="#e4def7"/>')
            yy = y1 + 19
            for d, c, L in F:
                g.append(txt(690, yy, d, 13.5, c, 700)); yy += 19
                for l in L: g.append(txt(690, yy, l, 15)); yy += 19
                yy += 1
            o.append(''.join(g) + '</g>')
        o.append('</g>')
        nav = open(M.ICI + '/nav.js', encoding='utf-8').read()
        nav = nav.replace('(p.x-40)/132', f'(p.x-20)/{tw}').replace('(p.x-40-i*132)/124', f'(p.x-20-i*{tw})/{tw - 8}')
        assert '132' not in nav
        nav = nav.replace('s.getScreenCTM()', 'b.getScreenCTM()') + ETROIT
        o.append('<script><![CDATA[\n' + nav + '\n]]></script></svg>')
        return '\n'.join(o)


# ------------------------------------------------------------ animations
def g(x, y, corps, s=1, r=0): return f'<g transform="translate({x} {y}){f" rotate({r})" if r else ""}{f" scale({s})" if s != 1 else ""}">{corps}</g>'
def tourne(corps, pts, spline=True):
    """rotation autour de l'origine : pts = [(temps, angle)]"""
    return '<g>' + anim('transform', pts, 'animateTransform', 'type="rotate"', spline) + corps + '</g>'
def glisse(corps, pts): return '<g>' + anim('transform', [(t, f'{x} {y}') for t, (x, y) in pts], 'animateTransform', 'type="translate"', True) + corps + '</g>'
def ecrans(x, y, vals, size=26, col='#10331f', anchor='middle', w=700):
    """vals = [(t0, t1, texte)] : un afficheur qui change de valeur."""
    o = ''
    for a, b, v in vals:
        pts = ([(0, 0), (a, 0), (a + .01, 1)] if a > 0 else [(0, 1)]) + ([(b - .01, 1), (b, 0)] if b < D.T else [])
        o += f'<g opacity="0">{anim("opacity", pts)}{txt(x, y, v, size, col, w, anchor, "class=\"mono\"")}</g>'
    return o
def fleche(x1, y1, x2, y2, col=PHY, w=5): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" marker-end="url(#fa)"/>'
def etiq(x, y, s, col=ENC, size=15, anchor='middle'):
    l = len(s) * size * .54 + 14; x0 = x - l / 2 if anchor == 'middle' else x - 7
    return f'<rect x="{x0:.0f}" y="{y - size - 2:.0f}" width="{l:.0f}" height="{size + 10}" rx="6" fill="#fff" fill-opacity=".92" stroke="{col}" stroke-opacity=".5"/>' + txt(x, y, s, size, col, 700, anchor)

# ------------------------------------------------------------ objets dessinés
def moteur():
    """Petit moteur vu de côté, axe vers le haut. Origine : base de l'axe."""
    return '<rect x="-2.5" y="-16" width="5" height="18" fill="url(#cyl)"/><rect x="-8" y="-3" width="16" height="6" rx="1" fill="#dfe3e7" stroke="#80868e"/><rect x="-21" y="2" width="42" height="44" rx="5" fill="url(#cyl)" stroke="#6b7179"/><rect x="-21" y="38" width="42" height="12" rx="3" fill="#2d6fd2" stroke="#1b4688"/><path d="M-12,50 v7 M12,50 v7" stroke="#d79a34" stroke-width="4"/>'
def helice(l=62):
    """Vue de côté : une pale allongée qui tourne = largeur qui change. Origine : moyeu."""
    return f'<path d="M0,-3 C{l*.4},-13 {l},-10 {l},-2 C{l},3 {l*.4},3 0,3 C{-l*.4},13 {-l},10 {-l},2 C{-l},-3 {-l*.4},-3 0,-3Z" fill="#f08a3c" stroke="#a2521a" stroke-width="1.5"/><rect x="-6" y="-7" width="12" height="13" rx="3" fill="#d4691f" stroke="#8c4313"/>'
def helice_tourne(t, l=62, fin=None):
    fl = lambda a, b: f'<animateTransform attributeName="transform" type="scale" values="1 1;-1 1;1 1" dur=".16s" repeatCount="indefinite"/>'
    pal = lambda corps, pts: f'<g>{anim("opacity", pts)}{corps}</g>'
    return pal(helice(l), [(0, 1), (t, 1), (t + .01, 0)] + ([(fin, 0), (fin + .01, 1)] if fin else [])) + pal(f'<ellipse rx="{l}" ry="9" fill="#f08a3c" opacity=".3"/><g>{fl(0, 0)}{helice(l)}</g>', [(0, 0), (t, 0), (t + .01, 1)] + ([(fin, 1), (fin + .01, 0)] if fin else []))
def piles():
    """Support de 2 piles AA, 130 x 62, origine en haut à gauche ; fils à droite."""
    o = '<rect x="0" y="0" width="130" height="62" rx="5" fill="#1b1d21" stroke="#000"/>'
    for y, inv in ((5, 0), (33, 1)):
        b = f'<rect x="8" y="{y}" width="106" height="24" rx="4" fill="url(#pile)"/><rect x="{82 if not inv else 8}" y="{y}" width="32" height="24" rx="4" fill="url(#or)"/><rect x="{114 if not inv else 3}" y="{y + 7}" width="5" height="10" fill="#d4d8dc"/>'
        o += b + txt(46 if not inv else 76, y + 17, 'AA 1,5 V', 11, '#e8eaee', 700, 'middle')
    return o
def bouteille():
    """Origine : milieu du fond. 74 x 150."""
    return '<path d="M-37,-4 V-96 Q-37,-118 -17,-126 V-140 H17 V-126 Q37,-118 37,-96 V-4 Q37,0 32,0 H-32 Q-37,0 -37,-4Z" fill="url(#eau)" fill-opacity=".85" stroke="#4c8fbb" stroke-width="2"/><rect x="-37" y="-78" width="74" height="34" fill="#fff" opacity=".85"/>' + txt(0, -56, 'EAU', 15, '#2a6cab', 700, 'middle') + '<rect x="-20" y="-152" width="40" height="15" rx="3" fill="#2d6fd2" stroke="#1b4688"/>'
def balance(l=250):
    """Origine : milieu du dessus du plateau. Afficheur centré en (0, 40)."""
    return f'<rect x="{-l/2+10}" y="0" width="{l-20}" height="9" rx="4" fill="#e8ebee" stroke="#8b9098"/><path d="M{-l/2},14 Q{-l/2},9 {-l/2+8},9 H{l/2-8} Q{l/2},9 {l/2},14 L{l/2+8},62 H{-l/2-8}Z" fill="url(#balance)" stroke="#8b9098"/><rect x="-62" y="17" width="124" height="34" rx="5" fill="#b9d6bd" stroke="#5d7f63"/><circle cx="{l/2-28}" cy="35" r="10" fill="#dfe3e7" stroke="#8b9098"/>' + txt(l / 2 - 28, 39, 'TARE', 7, '#444', 700, 'middle')
def carton(w, h, r=4): return f'<rect width="{w}" height="{h}" rx="{r}" fill="url(#cart)" stroke="#8f6a38" stroke-width="1.5"/>'
def punaise(col='#d9363e'): return f'<circle cx="2" cy="3" r="10" fill="#000" opacity=".2"/><circle r="10" fill="{col}" stroke="#00000055"/><circle cx="-3" cy="-3" r="3.5" fill="#fff" opacity=".6"/>'
def crayon(): return '<g transform="rotate(-50)"><path d="M0,0 L14,-6 V6Z" fill="#f0d3a4"/><path d="M0,0 L5,-2.2 V2.2Z" fill="#333"/><rect x="14" y="-6" width="78" height="12" fill="#f2b431" stroke="#a97a13"/><rect x="92" y="-6" width="9" height="12" fill="#c5c9ce"/><rect x="101" y="-6" width="9" height="12" rx="3" fill="#e58a95"/></g>'
def ciseaux(): return '<g stroke-linecap="round"><path d="M-34,-24 L20,12 M-34,24 L20,-12" stroke="#c5c9ce" stroke-width="9"/><path d="M-34,-24 L20,12 M-34,24 L20,-12" stroke="#8b9098" stroke-width="2"/><circle cx="32" cy="18" r="13" fill="none" stroke="#d9363e" stroke-width="7"/><circle cx="32" cy="-18" r="13" fill="none" stroke="#d9363e" stroke-width="7"/><circle cx="-4" cy="0" r="3" fill="#555"/></g>'
def adhesif(): return '<circle r="32" fill="#e8d9a8" stroke="#b59d56" stroke-width="2"/><circle r="20" fill="#f7f6fc" stroke="#b59d56" stroke-width="2"/><circle r="26" fill="none" stroke="#cdb876"/>'
def ficelle(): return '<path d="M-40,14 C-20,-30 0,34 14,0 S40,-20 42,10" fill="none" stroke="#b98d58" stroke-width="5"/><path d="M-40,14 C-20,-30 0,34 14,0 S40,-20 42,10" fill="none" stroke="#e3c79a" stroke-width="2" stroke-dasharray="4 4"/>'
def ecrou(): return '<path d="M-14,0 L-7,-12 H7 L14,0 L7,12 H-7Z" fill="url(#metal)" stroke="#6b7179" stroke-width="1.5"/><circle r="6" fill="#fff" stroke="#6b7179" stroke-width="1.5"/>'
def rapporteur(R=130):
    """Demi-cercle vers le bas, origine : centre."""
    o = f'<path d="M{-R},0 A{R},{R} 0 0 0 {R},0Z" fill="#cfe6f7" fill-opacity=".8" stroke="#3b7fb8" stroke-width="2"/>'
    for a in range(-90, 91, 5):
        r = math.radians(a); l = 16 if a % 10 == 0 else 9; o += f'<line x1="{R*math.sin(r):.1f}" y1="{R*math.cos(r):.1f}" x2="{(R-l)*math.sin(r):.1f}" y2="{(R-l)*math.cos(r):.1f}" stroke="#23577f" stroke-width="1.3"/>'
        if a % 30 == 0 and abs(a) < 90: o += txt(f'{(R-28)*math.sin(r):.0f}', f'{(R-28)*math.cos(r)+5:.0f}', str(abs(a)), 13, '#23577f', 700, 'middle')
    return o
def regle(l=300): return f'<rect width="{l}" height="26" rx="3" fill="url(#bois)" stroke="#9a7338"/>' + ''.join(f'<line x1="{8+i*(l-16)/30:.1f}" x2="{8+i*(l-16)/30:.1f}" y1="0" y2="{11 if i%5==0 else 6}" stroke="#5c421a"/>' for i in range(31))
def drone_haut(c=20, col='#6d4fd0'):
    """Silhouette vue de dessus, bras de c."""
    return f'<path d="M{-c},{-c} L{c},{c} M{c},{-c} L{-c},{c}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="{c*.42}" fill="{col}" fill-opacity=".18" stroke="{col}" stroke-width="2.5"/>' for x in (-c, c) for y in (-c, c)) + f'<rect x="{-c*.42}" y="{-c*.42}" width="{c*.84}" height="{c*.84}" rx="4" fill="{col}"/>'
def boussole(pts=None, a=0):
    """Aiguille : rouge vers le haut à 0°. pts pour l'animer."""
    aig = '<path d="M-6,0 L0,-25 L6,0Z" fill="#d9363e"/><path d="M-6,0 L0,25 L6,0Z" fill="#e9ecef" stroke="#8b9098" stroke-width=".8"/><circle r="3.5" fill="#333"/>'
    return '<circle cx="2" cy="4" r="34" fill="#000" opacity=".18"/><circle r="34" fill="url(#or)" stroke="#6f4c10"/><circle r="29" fill="#fbfaf5" stroke="#6f4c10"/>' + ''.join(f'<line x1="0" y1="-28" x2="0" y2="-23" stroke="#777" transform="rotate({q})"/>' for q in range(0, 360, 30)) + (tourne(aig, pts) if pts else f'<g transform="rotate({a})">{aig}</g>')
def aimant(): return '<ellipse cy="5" rx="26" ry="13" fill="#6b7179"/><rect x="-26" y="-3" width="52" height="8" fill="#9aa0a8"/><ellipse cy="-3" rx="26" ry="13" fill="url(#metal)" stroke="#6b7179"/>'
def photo(k, s=84): return f'<image href="{M.image64(k)}" x="{-s/2}" y="{-s/2}" width="{s}" height="{s}"/>'
def fil(d, col, fonce): return f'<path d="{d}" fill="none" stroke="{fonce}" stroke-width="7" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="4.5" stroke-linecap="round"/>'
