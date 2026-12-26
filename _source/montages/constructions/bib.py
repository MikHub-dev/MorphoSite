"""Bibliothèque d'objets dessinés et scène à objets nommés (Atelier) pour les constructions des projets.
Sauf mention contraire, l'origine d'un objet est son centre."""
import math
import kit
from kit import *

kit.DEFS += '''<linearGradient id="rel" x2="0" y2="1"><stop stop-color="#fff" stop-opacity=".45"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".22"/></linearGradient>
<linearGradient id="relh" x2="1"><stop stop-color="#000" stop-opacity=".18"/><stop offset=".3" stop-color="#fff" stop-opacity=".45"/><stop offset=".7" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".25"/></linearGradient>
<radialGradient id="relr" cx=".35" cy=".3" r=".75"><stop stop-color="#fff" stop-opacity=".75"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></radialGradient>
<radialGradient id="halo"><stop stop-color="#fff3a8" stop-opacity=".95"/><stop offset="1" stop-color="#ffd84d" stop-opacity="0"/></radialGradient>'''
R_, V_, B_, O_, J_, G_, N_, C_, W_ = '#d9363e', '#2f9a63', '#2d7fd6', '#f08a3c', '#f2c230', '#8b9098', '#2b2e35', '#6d4fd0', '#ffffff'
ROSE = '#e0567a'; BR = '#8f6a38'
def T(x, y, s, size=16, col=ENC, w=700, a='middle'): return txt(x, y, str(s), size, col, w, a)
def om(w, h, r=6): return f'<rect x="{-w/2+3}" y="{-h/2+5}" width="{w}" height="{h}" rx="{r}" fill="#000" opacity=".16"/>'
def rec(w, h, col, r=4, trait='#00000055', x=None, y=None, tw=1.5, relief=True, op=None):
    x = -w / 2 if x is None else x; y = -h / 2 if y is None else y
    a = f'x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}"' + (f' opacity="{op}"' if op else '')
    return f'<rect {a} fill="{col}" stroke="{trait}" stroke-width="{tw}"/>' + (f'<rect {a} fill="url(#rel)"/>' if relief else '')
def lig(d, col='#333', w=3, extra=''): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def pol(d, col, trait='#00000055', w=1.5): return f'<path d="{d}" fill="{col}" stroke="{trait}" stroke-width="{w}" stroke-linejoin="round"/>'
def rond(r, col, trait='#00000055', x=0, y=0, w=1.5): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{trait}" stroke-width="{w}"/>'
def lignes(s, size=16, col=ENC, w=700, h=1.25):
    L = str(s).split('\n'); return ''.join(T(0, size * .36 + (i - (len(L) - 1) / 2) * size * h, l, size, col, w) for i, l in enumerate(L))
def feuille(w=90, h=110, carreaux=False, col='#fdfdf8'):
    o = om(w, h, 2) + rec(w, h, col, 2, '#b9bfc9', relief=False)
    if carreaux: o += ''.join(lig(f'M{x},{-h/2} V{h/2}', '#c4d9ec', 1) for x in range(int(-w / 2) + 10, int(w / 2), 10)) + ''.join(lig(f'M{-w/2},{y} H{w/2}', '#c4d9ec', 1) for y in range(int(-h / 2) + 10, int(h / 2), 10))
    return o
def fiche(s, w=90, h=50, col='#fffdf2', size=17, enc=ENC, trait='#c9b98a'): return om(w, h, 5) + rec(w, h, col, 5, trait, relief=False) + lignes(s, size, enc)
def jeton(s='', col=R_, r=18, enc='#fff', size=None): return rond(r, '#000', 'none', 2, 3).replace('fill="#000"', 'fill="#000" opacity=".18"') + rond(r, col) + f'<circle r="{r}" fill="url(#relr)" opacity=".55"/><circle r="{r*.78:.1f}" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="1.5"/>' + (lignes(s, size or r * .85, enc) if s != '' else '')
def bille(col=B_, r=12): return f'<circle cx="2" cy="4" r="{r}" fill="#000" opacity=".18"/><circle r="{r}" fill="{col}"/><circle r="{r}" fill="url(#relr)"/>'
def de(n=5, s=44, col='#fdfdfb', pt='#23262c'):
    P = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, 1), (-1, 1), (1, -1)], 5: [(-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0)], 6: [(-1, -1), (1, 1), (-1, 1), (1, -1), (-1, 0), (1, 0)]}[n]
    return om(s, s, s * .2) + rec(s, s, col, s * .2, '#9aa0a8') + ''.join(rond(s * .09, pt, 'none', x * s * .27, y * s * .27) for x, y in P)
def piece(s='1', r=20): return f'<circle cx="2" cy="3" r="{r}" fill="#000" opacity=".18"/><circle r="{r}" fill="url(#or)" stroke="#8a5d12" stroke-width="1.5"/><circle r="{r*.78:.1f}" fill="none" stroke="#8a5d12" stroke-opacity=".6"/>' + lignes(s, r * .8, '#5f3f08')
def gobelet(col=R_, w=56, h=70, s='', envers=False):
    a, b = (w * .36, w / 2) if not envers else (w / 2, w * .36); d = f'M{-b},{-h/2} H{b} L{a},{h/2} H{-a}Z'
    return pol(d, col) + pol(d, 'url(#relh)', 'none') + rec(b * 2 + 6, 6, '#fff', 3, '#00000044', -b - 3, -h / 2 - 3) + (lignes(s, 17, '#fff') if s != '' else '')
def verre(niv=.6, col='#7fc4ee', w=60, h=90):
    """Verre droit ; niv de 0 à 1."""
    H = (h - 8) * niv
    return (f'<rect x="{-w/2+3}" y="{h/2-5-H:.1f}" width="{w-6}" height="{H:.1f}" rx="3" fill="{col}" fill-opacity=".85"/><ellipse cy="{h/2-5-H:.1f}" rx="{w/2-3}" ry="4" fill="#fff" opacity=".45"/>' if niv else '') + f'<path d="M{-w/2},{-h/2} V{h/2-4} Q{-w/2},{h/2} {-w/2+4},{h/2} H{w/2-4} Q{w/2},{h/2} {w/2},{h/2-4} V{-h/2}" fill="#dff1fb" fill-opacity=".3" stroke="#7fa9c4" stroke-width="2.5"/><path d="M{-w/2+9},{-h/2+10} V{h/2-14}" stroke="#fff" stroke-width="4" opacity=".7" stroke-linecap="round"/>'
def bocal(corps='', w=90, h=100): return f'<rect x="{-w/2+8}" y="{-h/2-12}" width="{w-16}" height="16" rx="4" fill="url(#metal)" stroke="#7d828a"/>' + corps + f'<rect x="{-w/2}" y="{-h/2+2}" width="{w}" height="{h}" rx="14" fill="#dff1fb" fill-opacity=".35" stroke="#7fa9c4" stroke-width="2.5"/><path d="M{-w/2+10},{-h/2+20} V{h/2-18}" stroke="#fff" stroke-width="5" opacity=".7" stroke-linecap="round"/>'
def boite(s='', w=100, h=70, col='url(#cart)', size=17, enc='#4a3208'): return om(w, h, 4) + rec(w, h, col, 4, BR, relief=False) + pol(f'M{-w/2},{-h/2} L{-w/2+12},{-h/2-14} H{w/2+12} L{w/2},{-h/2}Z', '#e6c79a', BR) + pol(f'M{w/2},{-h/2} L{w/2+12},{-h/2-14} V{h/2-14} L{w/2},{h/2}Z', '#b48a54', BR) + (lignes(s, size, enc) if s != '' else '')
def carton_(w=100, h=70, s='', size=17): return om(w, h, 3) + rec(w, h, 'url(#cart)', 3, BR, relief=False) + (lignes(s, size, '#4a3208') if s != '' else '')
def livre(col=B_, s='', w=70, h=92): return om(w, h, 3) + rec(w, h, col, 4) + rec(9, h, '#00000022', 3, 'none', -w / 2, -h / 2, relief=False) + (rec(w * .68, h * .34, '#fff', 2, 'none', -w * .25, -h * .3, relief=False) + g(w * .09, -h * .13, lignes(s, 13)) if s != '' else '')
def enveloppe(s='', w=100, h=64, col='#fbf3df', ouverte=False): return om(w, h, 4) + (pol(f'M{-w/2},{-h/2} L0,{-h*1.05} L{w/2},{-h/2}Z', '#efe2c0', '#b59d56') if ouverte else '') + rec(w, h, col, 4, '#b59d56', relief=False) + lig(f'M{-w/2},{h/2} L-8,2 M{w/2},{h/2} L8,2', '#cdb876', 1.5) + ('' if ouverte else pol(f'M{-w/2},{-h/2} L0,{h*.12} L{w/2},{-h/2}Z', '#f5e9cb', '#b59d56')) + (g(0, h * .26, lignes(s, 15)) if s != '' else '')
def telephone(s='', w=74, h=130, size=15): return om(w, h, 12) + rec(w, h, '#23262c', 12) + rec(w - 10, h - 22, '#eaf4ff', 4, 'none', relief=False) + rond(3, '#555', 'none', 0, h / 2 - 6) + (lignes(s, size) if s != '' else '')
def ordi(s='', w=150, h=96, size=15, enc='#7fe0a8'): return rec(w, h, '#2b2e35', 7, y=-h / 2 - 8) + rec(w - 12, h - 14, '#10131c', 3, 'none', y=-h / 2 - 1, relief=False) + pol(f'M{-w/2-14},{h/2+4} L{-w/2},{h/2-8} H{w/2} L{w/2+14},{h/2+4} Q{w/2+14},{h/2+9} {w/2+8},{h/2+9} H{-w/2-8} Q{-w/2-14},{h/2+9} {-w/2-14},{h/2+4}Z', 'url(#metal)') + (g(0, -8, lignes(s, size, enc)) if s != '' else '')
def ledr(col=R_, on=True, r=13): return (f'<circle r="{r*2.6:.0f}" fill="{col}" opacity=".28"/>' if on else '') + lig(f'M-5,{r} V{r+20} M5,{r} V{r+14}', '#a9adb3', 3) + f'<path d="M{-r},{r} V0 A{r},{r} 0 0 1 {r},0 V{r}Z" fill="{col}" fill-opacity="{1 if on else .38}" stroke="#00000066"/><path d="M{-r-2},{r} H{r+2}" stroke="#00000088" stroke-width="4"/><path d="M{-r*.5},{-r*.1} A{r*.6},{r*.6} 0 0 1 0,{-r*.6}" stroke="#fff" stroke-width="3" fill="none" opacity=".8"/>'
def ampoule(on=True, r=24): return (f'<circle r="{r*2.4:.0f}" fill="url(#halo)"/>' if on else '') + f'<path d="M{-r*.42},{r*.9} Q{-r*.5},{r*.6} {-r*.8},{r*.5} A{r},{r} 0 1 1 {r*.8},{r*.5} Q{r*.5},{r*.6} {r*.42},{r*.9}Z" fill="{"#ffe98a" if on else "#eef3f7"}" stroke="#8b9098" stroke-width="1.5"/><path d="M-6,{r*.8} L-7,-2 L-2,5 L2,-4 L7,3 L6,{r*.8}" fill="none" stroke="{"#d97a00" if on else "#777"}" stroke-width="1.6"/><rect x="{-r*.42}" y="{r*.9}" width="{r*.84}" height="{r*.7}" rx="3" fill="url(#metal)" stroke="#7d828a"/>'
def torche(on=True, l=170): return (f'<path d="M34,-16 L{l},-62 V62 L34,16Z" fill="#ffe27a" opacity=".45"/>' if on else '') + rec(62, 26, R_, 5, x=-50, y=-13) + pol('M12,-13 L32,-20 V20 L12,13Z', '#3a3d44') + rec(5, 40, '#ffe98a' if on else '#dfe6ea', 2, x=31, y=-20) + rec(14, 6, '#fff', 3, x=-26, y=-10)
def pile_(s='1,5 V', w=84): return rec(w, 30, 'url(#pile)', 5, relief=False) + rec(w * .3, 30, 'url(#or)', 5, x=w * .2, relief=False) + rec(6, 12, '#d4d8dc', 2, x=w / 2) + T(-w * .14, 5, s, 12, '#fff')
def inter(on=False): return rec(64, 16, 'url(#bois)', 3, '#9a7338', relief=False, y=0) + rond(6, 'url(#or)', '#8a5d12', -22, 2) + rond(6, 'url(#or)', '#8a5d12', 22, 2) + lig('M-22,0 L%s' % ('24,-3' if on else '14,-26'), '#b9bec4', 6)
def ressort(l=100, n=9, w=11, col='#7d828a'): return lig('M0,0 V6 ' + ' '.join(f'L{w if i%2 else -w},{6+(l-12)*(i+.5)/n:.1f}' for i in range(n)) + f' L0,{l-6} V{l}', col, 3)
def masse(s='', w=46, h=40): return rec(w, h, 'url(#cyl)', 4, '#6b7179', relief=False) + lig(f'M0,{-h/2} v-6 a5,5 0 1 1 1,0', '#6b7179', 3) + (lignes(s, 14, '#23262c') if s != '' else '')
def flamme(k_=1): return f'<g transform="scale({k_})"><path d="M0,-30 C12,-14 14,-6 9,3 Q0,12 -9,3 C-14,-6 -4,-14 0,-30Z" fill="#ff9d2e"><animate attributeName="d" dur=".7s" repeatCount="indefinite" values="M0,-30 C12,-14 14,-6 9,3 Q0,12 -9,3 C-14,-6 -4,-14 0,-30Z;M3,-33 C10,-14 15,-6 9,3 Q0,12 -9,3 C-14,-6 -8,-14 3,-33Z;M0,-30 C12,-14 14,-6 9,3 Q0,12 -9,3 C-14,-6 -4,-14 0,-30Z"/></path><path d="M0,-14 C6,-6 7,-1 4,4 Q0,8 -4,4 C-7,-1 -3,-6 0,-14Z" fill="#fff0a0"/></g>'
def bougie(allumee=True, h=50): return rec(22, h, '#fbf6e6', 3, '#c9b98a', y=0) + lig('M0,0 V-7', '#333', 2) + (g(0, -9, flamme(.75)) if allumee else '')
def thermo(niv=.4, h=130, s=''):
    H = (h - 30) * niv
    return rec(28, h, '#fbfbf8', 13, '#9aa0a8', y=-h) + ''.join(lig(f'M5,{-24-i*(h-34)/10:.1f} h{8 if i%5==0 else 5}', '#555', 1.2) for i in range(11)) + f'<rect x="-3" y="{-h+8}" width="6" height="{h-18}" rx="3" fill="#dfe6ea"/><rect x="-3" y="{-24-H:.1f}" width="6" height="{H+12:.1f}" rx="3" fill="{R_}"/>' + rond(9, R_, 'none', 0, -13) + (T(0, 20, s, 15) if s else '')
def mercure(vals, h=130):
    """Colonne animée à poser sur thermo(0) : vals = [(temps absolu, niveau)]."""
    L = [(t, (h - 30) * n + 12) for t, n in vals]
    return f'<rect x="-3" width="6" rx="3" fill="{R_}">{anim("height", [(t, round(v,1)) for t, v in L])}{anim("y", [(t, round(-12-v,1)) for t, v in L])}</rect>'
def bol(col='#7fc4ee', w=130, contenu=''): return contenu + pol(f'M{-w/2},0 Q{-w/2+6},{w*.42} {-w*.2},{w*.44} H{w*.2} Q{w/2-6},{w*.42} {w/2},0Z', col) + pol(f'M{-w/2},0 Q{-w/2+6},{w*.42} {-w*.2},{w*.44} H{w*.2} Q{w/2-6},{w*.42} {w/2},0Z', 'url(#relh)', 'none')
def glacon(s=24): return f'<rect x="{-s/2}" y="{-s/2}" width="{s}" height="{s}" rx="5" fill="#d7f0fc" fill-opacity=".85" stroke="#8cc4e2" stroke-width="1.5"/>' + lig(f'M{-s*.25},{-s*.2} l{s*.2},{-s*.1}', '#fff', 3)
def maison(col='#f3d9b8', toit=R_, s=''): return pol('M-34,0 V40 H34 V0Z', col) + pol('M-44,2 L0,-36 L44,2Z', toit) + rec(16, 24, '#7a4a22', 2, x=-24, y=16) + rec(18, 16, '#bfe3f7', 1, x=6, y=10, relief=False) + (T(0, 58, s, 15) if s else '')
def arbre(): return rec(9, 26, '#8a5a2b', 2, y=6) + rond(22, '#3d9a57', '#256b39', 0, -10) + rond(13, '#54b56e', 'none', -8, -14)
def perso(col=B_, s='', nom=''): return f'<ellipse cy="44" rx="22" ry="5" fill="#000" opacity=".15"/>' + pol('M-20,42 V14 Q-20,-4 0,-4 Q20,-4 20,14 V42Z', col) + pol('M-20,42 V14 Q-20,-4 0,-4 Q20,-4 20,14 V42Z', 'url(#rel)', 'none') + rond(15, '#f3c9a0', '#b98d60', 0, -20) + pol('M-15,-22 A15,15 0 0 1 15,-22 Q6,-30 -15,-22Z', '#5a3a1e', 'none') + rond(1.8, '#222', 'none', -5, -18) + rond(1.8, '#222', 'none', 5, -18) + lig('M-4,-12 q4,4 8,0', '#a2521a', 1.6) + (T(0, 26, s, 17, '#fff') if s != '' else '') + (T(0, 62, nom, 14) if nom else '')
def voiture(col=R_, s=''): return pol('M-34,8 V-4 Q-34,-8 -28,-8 L-18,-10 L-10,-22 H12 L22,-9 L32,-6 Q36,-5 36,0 V8Z', col) + pol('M-12,-10 L-6,-19 H1 V-10Z M5,-10 V-19 H11 L18,-10Z', '#cfe9f8') + rond(8, N_, '#111', -20, 9) + rond(3.5, '#c5c9ce', 'none', -20, 9) + rond(8, N_, '#111', 20, 9) + rond(3.5, '#c5c9ce', 'none', 20, 9) + (T(0, 5, s, 11, '#fff') if s else '')
def fusee(on=True): return (g(0, 40, f'<g transform="rotate(180)">{flamme(1)}</g>') if on else '') + pol('M-14,14 L-26,34 H-10Z M14,14 L26,34 H10Z', R_) + pol('M0,-46 Q18,-26 14,30 H-14 Q-18,-26 0,-46Z', '#eef1f4') + pol('M0,-46 Q9,-37 13,-22 H-13 Q-9,-37 0,-46Z', R_) + rond(7, '#8ec5f0', '#4c6f8f', 0, -8)
def planete(r=30, col=B_, s=''): return rond(r, col, 'none') + f'<circle r="{r}" fill="url(#relr)"/>' + (T(0, r + 18, s, 15) if s else '')
def terre(r=30): return rond(r, B_, 'none') + f'<path d="M{-r*.6},{-r*.5} q{r*.4},{-r*.3} {r*.7},0 q{-r*.1},{r*.5} {-r*.5},{r*.4}Z M{r*.1},{r*.2} q{r*.5},{-r*.2} {r*.6},{r*.1} q{-r*.2},{r*.5} {-r*.5},{r*.4}Z" fill="#4fae6a"/><circle r="{r}" fill="url(#relr)"/>'
def soleil(r=26): return f'<circle r="{r*2.1:.0f}" fill="url(#halo)"/>' + rond(r, '#ffc93c', '#e09a00')
def roue(r=40, col='url(#cart)', rayons=6): return rond(r, col, BR) + ''.join(lig(f'M0,0 L{r*.85*math.cos(i*2*math.pi/rayons):.1f},{r*.85*math.sin(i*2*math.pi/rayons):.1f}', '#8f6a38', 3) for i in range(rayons)) + rond(r * .16, '#c5c9ce', '#6b7179')
def engrenage(r=40, n=12, col=G_, s=''):
    p = []
    for i in range(n):
        for q, d in ((0, r), (.22, r), (.32, r * 1.2), (.68, r * 1.2), (.78, r)): a = (i + q) * 2 * math.pi / n; p.append(f'{d*math.cos(a):.1f},{d*math.sin(a):.1f}')
    return pol('M' + ' L'.join(p) + 'Z', col) + rond(r * .72, '#ffffff33', '#00000033') + rond(r * .16, '#fff', '#00000088') + (T(0, -r * .35, s, r * .35, '#fff') if s != '' else '')
def cadran(r, etiqs, col='#fdfdf8', size=14, sec=True):
    """Disque à secteurs portant des étiquettes, la première en haut, sens horaire."""
    n = len(etiqs); o = rond(r, col, '#6f4c10', w=2.5)
    for i, e in enumerate(etiqs):
        a = i * 2 * math.pi / n; b = a + math.pi / n
        if sec: o += lig(f'M0,0 L{r*math.sin(b):.1f},{-r*math.cos(b):.1f}', '#cbbf9e', 1.2)
        o += T(f'{r*.8*math.sin(a):.1f}', f'{-r*.8*math.cos(a)+size*.36:.1f}', e, size)
    return o
def aiguille(l=50, col=R_): return pol(f'M-5,8 L0,{-l} L5,8Z', col) + rond(5, '#333', 'none')
def cle(col='url(#or)'): return f'<circle cx="-22" r="13" fill="none" stroke="#b98420" stroke-width="7"/>' + lig('M-9,0 H34 M22,0 V11 M32,0 V11', '#b98420', 6)
def cadenas(ferme=True, col='url(#or)'): return lig('M-14,%s V-18 A14,14 0 0 1 14,-18 V%s' % (('-2', '-2') if ferme else ('-2', '-20')), '#8b9098', 7) + rec(46, 36, col, 5, '#8a5d12', y=-4, relief=False) + rond(5, '#4a3208', 'none', 0, 11) + lig('M0,12 V22', '#4a3208', 4)
def tube(l=140, d=26, col='#dff1fb'): return f'<rect x="{-l/2}" y="{-d/2}" width="{l}" height="{d}" fill="{col}" fill-opacity=".65" stroke="#7fa9c4" stroke-width="2"/><path d="M{-l/2+6},{-d*.25} H{l/2-6}" stroke="#fff" stroke-width="3" opacity=".8"/><ellipse cx="{-l/2}" rx="5" ry="{d/2}" fill="#fff" stroke="#7fa9c4" stroke-width="2"/><ellipse cx="{l/2}" rx="5" ry="{d/2}" fill="#cfe6f7" stroke="#7fa9c4" stroke-width="2"/>'
def entonnoir(w=90, col='#7fc4ee'): return pol(f'M{-w/2},-34 H{w/2} L9,10 V38 H-9 V10Z', col) + pol(f'M{-w/2},-34 H{w/2} L9,10 V38 H-9 V10Z', 'url(#relh)', 'none')
def eponge(w=80, h=44): return om(w, h, 8) + rec(w, h, '#f6d34a', 8, '#b8921c') + ''.join(rond(3 + i % 3, '#d9ae22', 'none', -w / 2 + 12 + (i * 23) % (w - 20), -h / 2 + 10 + (i * 17) % (h - 16)) for i in range(9))
def brochette(l=120): return rec(l, 5, 'url(#bois)', 2.5, '#9a7338', relief=False)
def ballon(col=R_, r=30, s=''): return f'<ellipse rx="{r}" ry="{r*1.15:.1f}" fill="{col}"/><ellipse rx="{r}" ry="{r*1.15:.1f}" fill="url(#relr)"/>' + pol(f'M-5,{r*1.15+7:.1f} L0,{r*1.15-1:.1f} L5,{r*1.15+7:.1f}Z', col) + (lignes(s, 17, '#fff') if s != '' else '')
def feutre(col=R_): return '<g transform="rotate(-50)">' + pol('M0,-2 L10,-5 V5 L0,2Z', col) + rec(66, 16, '#f4f5f7', 4, x=10, y=-8) + rec(26, 16, col, 4, x=62, y=-8) + '</g>'
def compas(): return lig('M0,-44 L-20,38', '#8b9098', 6) + lig('M0,-44 L20,34', '#8b9098', 6) + rond(7, 'url(#metal)', '#6b7179', 0, -46) + pol('M17,30 L24,28 L26,44Z', '#f2b431') + lig('M-20,38 l-2,8', '#444', 2)
def equerre(w=90, h=70, col='#cfe6f7'): return f'<path d="M{-w/2},{h/2} V{-h/2} L{w/2},{h/2}Z M{-w/2+14},{h/2-14} V{-h/2+34} L{w/2-38},{h/2-14}Z" fill="{col}" fill-opacity=".85" fill-rule="evenodd" stroke="#3b7fb8" stroke-width="2"/>'
def miroir(h=80): return rec(10, h, '#8b9098', 2) + rec(4, h - 4, '#e6f6ff', 1, '#8cc4e2', x=5, y=-h / 2 + 2, relief=False)
def loupe(r=24, col='#cfeaf9'): return lig(f'M{r*.75},{r*.75} L{r*1.8},{r*1.8}', '#5a3a1e', 9) + f'<circle r="{r}" fill="{col}" fill-opacity=".45" stroke="#8b9098" stroke-width="5"/>' + lig(f'M{-r*.5},{-r*.3} A{r*.6},{r*.6} 0 0 1 0,{-r*.6}', '#fff', 4)
def grille(vals, c=40, size=17, coul=None, x0=None, y0=None):
    """Tableau de cases, centré. coul(i, j, v) donne la couleur de fond."""
    n, m = len(vals), len(vals[0]); x0 = -m * c / 2 if x0 is None else x0; y0 = -n * c / 2 if y0 is None else y0
    return ''.join(rec(c, c, (coul and coul(i, j, v)) or '#fff', 2, '#a9a3c8', x0 + j * c, y0 + i * c, 1.2, False) + (T(x0 + (j + .5) * c, y0 + (i + .5) * c + size * .36, v, size) if v != '' else '') for i, L in enumerate(vals) for j, v in enumerate(L))
def lego(n=2, col=R_, u=22, h=26, s=''): return ''.join(rec(u * .55, 7, col, 2, x=(i - n / 2) * u + u * .22, y=-h / 2 - 6) for i in range(n)) + rec(n * u, h, col, 2) + (lignes(s, 13, '#fff') if s != '' else '')
def cube(s=40, col=B_):
    a, b = s * .5, s * .28
    return pol(f'M0,{-b*2} L{a*1.0},{-b} L0,0 L{-a},{-b}Z', col) + f'<path d="M0,{-b*2} L{a},{-b} L0,0 L{-a},{-b}Z" fill="#fff" opacity=".35"/>' + pol(f'M{-a},{-b} L0,0 V{s*.55} L{-a},{s*.55-b}Z', col) + pol(f'M{a},{-b} L0,0 V{s*.55} L{a},{s*.55-b}Z', col) + f'<path d="M{a},{-b} L0,0 V{s*.55} L{a},{s*.55-b}Z" fill="#000" opacity=".22"/>'
def domino(a, b, w=34): return om(w, w * 2, 5) + rec(w, w * 2, '#fdfdf8', 5, '#9aa0a8') + lig(f'M{-w/2+4},0 H{w/2-4}', '#777', 1.5) + g(0, -w / 2, lignes(a, 15)) + g(0, w / 2, lignes(b, 15))
def cartejeu(v='A', c='♥', w=54, h=76): q = R_ if c in '♥♦' else '#222'; return om(w, h, 6) + rec(w, h, '#fff', 6, '#9aa0a8', relief=False) + T(-w * .3, -h * .28, v, 16, q) + T(0, 12, c, 32, q)
def dos(w=54, h=76, col=B_): return om(w, h, 6) + rec(w, h, col, 6, '#fff') + rec(w - 12, h - 12, 'none', 4, '#ffffffaa', relief=False) + lig(f'M{-w/2+8},{-h/2+8} L{w/2-8},{h/2-8} M{w/2-8},{-h/2+8} L{-w/2+8},{h/2-8}', '#ffffff88', 2)
def horloge(r=34, h=3, m=0): a, b = math.radians(h * 30 + m / 2), math.radians(m * 6); return rond(r, '#fff', '#444', w=4) + ''.join(lig(f'M{r*.8*math.sin(i*math.pi/6):.1f},{-r*.8*math.cos(i*math.pi/6):.1f} l{r*.1*math.sin(i*math.pi/6):.1f},{-r*.1*math.cos(i*math.pi/6):.1f}', '#444', 2) for i in range(12)) + lig(f'M0,0 L{r*.45*math.sin(a):.1f},{-r*.45*math.cos(a):.1f}', '#222', 4) + lig(f'M0,0 L{r*.7*math.sin(b):.1f},{-r*.7*math.cos(b):.1f}', R_, 2.5) + rond(3, '#222', 'none')
def chrono(s='0,0 s', r=36): return rec(12, 12, G_, 3, y=-r - 11) + rond(r, 'url(#metal)', '#555') + rond(r * .82, '#eef5ef', '#5d7f63') + lignes(s, r * .42, '#10331f')
def goutte(r=9, col='#4aa8e0'): return f'<path d="M0,{-r*1.7} C{r*.6},{-r*.7} {r},{-r*.2} {r},{r*.2} A{r},{r} 0 0 1 {-r},{r*.2} C{-r},{-r*.2} {-r*.6},{-r*.7} 0,{-r*1.7}Z" fill="{col}" stroke="#00000033"/><circle cx="{-r*.35}" cy="{r*.1}" r="{r*.22}" fill="#fff" opacity=".8"/>'
def nuage(col='#eef3f8', k_=1): return f'<path transform="scale({k_})" d="M-34,14 A15,15 0 0 1 -30,-14 A20,20 0 0 1 6,-24 A16,16 0 0 1 32,-8 A12,12 0 0 1 32,14Z" fill="{col}" stroke="#8b9bb0" stroke-width="2"/>'
def hp(r=30): return rec(r * 2.2, r * 2.4, '#33363d', 6) + rond(r * .85, '#1c1e23', '#777') + rond(r * .35, '#555b64', '#999')
def note_(col=C_): return f'<ellipse cx="-6" cy="14" rx="10" ry="7" fill="{col}" transform="rotate(-18 -6 14)"/>' + lig('M3,11 V-22 Q14,-16 14,-4', col, 4)
def oeil(): return pol('M-30,0 Q0,-28 30,0 Q0,28 -30,0Z', '#fff', '#444', 2) + rond(12, '#4c86c0', '#23577f') + rond(5, '#111', 'none')
def coeur(col=R_, k_=1): return f'<path transform="scale({k_})" d="M0,22 C-34,-2 -24,-26 -10,-24 Q-2,-23 0,-13 Q2,-23 10,-24 C24,-26 34,-2 0,22Z" fill="{col}" stroke="#00000044"/>'
def main_(): return '<path d="M-6,34 V6 L-10,-24 Q-10,-30 -5,-30 Q0,-30 0,-24 L2,-2 Q10,-6 13,0 Q20,-3 22,4 Q28,3 28,10 V24 Q26,34 20,38 V46 H0Z" fill="#f3c9a0" stroke="#b98d60" stroke-width="1.8" stroke-linejoin="round"/>'
def plateaux(): return lig('M0,0 V130 M-46,132 H46', '#8a5d12', 8) + rond(8, 'url(#or)', '#8a5d12')
def fleau(l=130, a='', b=''): return rec(l * 2, 8, 'url(#or)', 3, '#8a5d12', relief=False) + ''.join(g(x, 0, lig('M0,0 L-34,62 M0,0 L34,62', '#8a5d12', 1.8) + pol('M-40,62 H40 Q30,82 0,82 Q-30,82 -40,62Z', 'url(#or)', '#8a5d12') + c_) for x, c_ in ((-l, a), (l, b)))
def pate_(col=ROSE, w=60, h=36): return f'<path d="M{-w/2},{h*.3} Q{-w*.55},{-h*.3} {-w*.2},{-h*.42} Q{w*.12},{-h*.62} {w*.4},{-h*.25} Q{w*.6},{h*.1} {w*.36},{h*.42} Q0,{h*.6} {-w/2},{h*.3}Z" fill="{col}" stroke="#00000055" stroke-width="1.5"/><path d="M{-w*.25},{-h*.2} q{w*.15},{-h*.12} {w*.3},0" stroke="#fff" stroke-width="3" fill="none" opacity=".5" stroke-linecap="round"/>'
def corde(x1, y1, x2, y2, mou=0, col='#b98d58', w=4): d = f'M{x1},{y1} Q{(x1+x2)/2},{(y1+y2)/2+mou} {x2},{y2}'; return lig(d, col, w) + lig(d, '#f0dcb4', w * .35, 'stroke-dasharray="4 4"')
def vec(x1, y1, x2, y2, col=PHY, w=5): return fleche(x1, y1, x2, y2, col, w)
def courbe(f, a, b, x0, y0, w, h, n=60, col=C_, lw=3): return lig('M' + ' L'.join(f'{x0+w*i/n:.1f},{y0-h*f(a+(b-a)*i/n):.1f}' for i in range(n + 1)), col, lw)
def axes(x0, y0, w, h, nx='', ny=''): return f'<path d="M{x0},{y0-h} V{y0} H{x0+w}" fill="none" stroke="#5b6880" stroke-width="2.5" marker-end="url(#fa)" marker-start="url(#fa)"/>' + T(x0 + w, y0 + 20, nx, 14, '#5b6880', 700, 'end') + T(x0 + 8, y0 - h + 6, ny, 14, '#5b6880', 700, 'start')
def table(): return '<rect y="320" width="640" height="80" fill="#efe6d6"/><path d="M0,320 H640" stroke="#c7ab7c" stroke-width="3"/>'
def bois(): return '<rect width="640" height="400" fill="#f4ead8"/>' + ''.join(f'<path d="M0,{y} H640" stroke="#e4d3b4" stroke-width="2"/>' for y in range(40, 400, 60))
def nuit(): return '<rect width="640" height="400" fill="#10163a"/>' + ''.join(f'<circle cx="{(i*137)%640}" cy="{(i*89)%400}" r="{1+i%3*.6}" fill="#fff" opacity="{.4+i%4*.15:.2f}"/>' for i in range(50))


class Atelier(Cons):
    """Scène à objets nommés. Les temps « dt » comptent depuis le début de l'étape courante."""
    def __init__(s, titre, fond=''):
        s.titre = titre; s.fond = fond; s.d = [5]; s.et = []; s.obj = {}; s.ordre = []; s.pieces = []; s.note = ''; s.prog = None; s.scene = []; s.t = 0; s._n = 0
    def mat(s, texte, *pieces):
        s.pieces = [(p + (1,))[:3] for p in pieces]; s.et = [('Matériel', 'Ce qu’il te faut', texte, ('', '', ''))]; s.t = s.d[0]  # ce qui est posé avant la première étape attend la fin du matériel
    def et_(s, onglet, titre, texte, m='', p='', c='', d=7): s.et.append((onglet, titre, texte, (m, p, c))); s.t = sum(s.d); s.d.append(d); s._dernier = 0
    etape = et_
    def o(s, nom, corps, x, y, dt=.2, de=(0, -60), e=1, r=0, fondu=True):
        """Pose un objet ; de = d'où il arrive (décalage)."""
        if nom is None: s._n += 1; nom = f'_{s._n}'
        assert nom not in s.obj, (s.titre, nom); t = s.t + dt
        k_ = dict(c=corps, pos=[(t, (x + de[0], y + de[1])), (t + .8, (x, y))] if de else [(t, (x, y))], rot=[(t, r)], ech=[(t, e)], op=[(t, 0), (t + .35, 1)]); s.obj[nom] = k_; s.ordre.append(nom); return nom
    def _piste(s, nom, p, v, dt, dur): L = s.obj[nom][p]; t = max(s.t + dt, L[-1][0]); L += [(t, L[-1][1]), (t + dur, v)]
    def va(s, nom, x, y, dt=.5, dur=1.2):
        for n in ([nom] if isinstance(nom, str) else nom): s._piste(n, 'pos', (x, y), dt, dur)
    def rot(s, nom, a, dt=.5, dur=1.2): s._piste(nom, 'rot', a, dt, dur)
    def ech(s, nom, e, dt=.5, dur=.8): s._piste(nom, 'ech', e, dt, dur)
    def off(s, *noms, dt=0, dur=.3, a=0):
        for n in noms: s._piste(n, 'op', a, dt, dur)
    def on(s, *noms, dt=0, dur=.3):
        for n in noms: s._piste(n, 'op', 1, dt, dur)
    def f(s, corps, dt=.2, fin=None, nom=None):
        """Fondu sur place, dans le repère de la scène ; fin = secondes après dt."""
        n = s.o(nom, corps, 0, 0, dt, None)
        if fin: s.obj[n]['op'] += [(s.t + dt + fin, 1), (s.t + dt + fin + .3, 0)]
        return n
    def mot(s, x, y, texte, dt=.5, col=ENC, size=16, fin=None, nom=None): return s.f(etiq(x, y, texte, col, size), dt, fin, nom)
    def lit(s, x, y, L, size=26, col='#10331f', a='middle'):
        """Afficheur : L = [(dt, texte)] ; la dernière valeur reste."""
        t0 = s.t; s.ordre.append(('e', lambda: ecrans(x, y, [(t0 + d, (t0 + L[i + 1][0] if i + 1 < len(L) else D.T), str(v)) for i, (d, v) in enumerate(L)], size, col, a)))
    def tr(s, d, col=C_, dt=.4, dur=1.5, L=900, w=3, extra='', fin=None, nom=None):
        """Trait qui se dessine. Avec un nom, on peut l'effacer par off()."""
        t = s.t; n = s.o(nom, lambda: f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{L}" {extra}>{anim("stroke-dashoffset", [(0, L), (t + dt, L), (t + dt + dur, 0)])}</path>', 0, 0, dt, None)
        if fin: s.obj[n]['op'] += [(t + dt + fin, 1), (t + dt + fin + .3, 0)]
        return n
    def libre(s, fn): """fn(t0) -> svg, évalué quand la durée totale est connue."""; t = s.t; s.ordre.append(('e', lambda: fn(t)))
    def suit(s, nom, pts, dt=.5, dur=3):
        """Fait suivre une suite de points à vitesse régulière."""
        L = s.obj[nom]['pos']; t = max(s.t + dt, L[-1][0]); L.append((t, L[-1][1])); n = len(pts); L += [(t + dur * (i + 1) / n, p) for i, p in enumerate(pts)]
    def svg(s):
        s.S = [sum(s.d[:i]) for i in range(len(s.d))]; s.T = D.T = float(sum(s.d)); out = []
        if s.fond: out.append(f'<g opacity="0">{appear(s.d[0] - .2)}{s.fond}</g>')
        def piste(L, f):
            L = sorted(((min(t, s.T), v) for t, v in L), key=lambda q: q[0]); return [(t, f(v)) for t, v in L]
        for q in s.ordre:
            if isinstance(q, tuple): out.append(q[1]()); continue
            k_ = s.obj[q]; c = k_['c']() if callable(k_['c']) else k_['c']
            assert k_['op'][0][0] < s.T and max(t for p in ('pos', 'rot', 'ech', 'op') for t, _ in k_[p]) < s.T + .5, (s.titre, q, 'animation hors durée')
            if len(k_['ech']) > 1: c = '<g>' + anim('transform', piste(k_['ech'], str), 'animateTransform', 'type="scale"', True) + c + '</g>'
            elif k_['ech'][0][1] != 1: c = f'<g transform="scale({k_["ech"][0][1]})">{c}</g>'
            if len(k_['rot']) > 1: c = '<g>' + anim('transform', piste(k_['rot'], str), 'animateTransform', 'type="rotate"', True) + c + '</g>'
            elif k_['rot'][0][1]: c = f'<g transform="rotate({k_["rot"][0][1]})">{c}</g>'
            p = k_['pos']
            if len(p) > 1: c = '<g>' + anim('transform', piste(p, lambda v: f'{v[0]:.1f} {v[1]:.1f}'), 'animateTransform', 'type="translate"', len(p) < 14) + c + '</g>'
            elif p[0][1] != (0, 0): c = f'<g transform="translate({p[0][1][0]} {p[0][1][1]})">{c}</g>'
            out.append(f'<g opacity="0">{anim("opacity", [(0, 0)] + piste(k_["op"], str) if k_["op"][0][0] > 0 else piste(k_["op"], str))}{c}</g>')
        s.scene = out; return Cons.svg(s)
def drapeau(col=R_): return lig('M-16,34 V-34', '#8a5a2b', 4) + pol('M-14,-34 L24,-20 L-14,-6Z', col)
def crayon(): return '<g transform="rotate(-50)">' + pol('M-40,0 L-26,-7 V7Z', '#f4ead8', '#8a5a2b') + rec(60, 14, J_, 2, x=-26, y=-7) + rec(8, 14, ROSE, 2, x=34, y=-7) + '</g>'
def sablier(k_=1): return f'<g transform="scale({k_})">' + pol('M-20,-32 H20 Q20,-10 3,0 Q20,10 20,32 H-20 Q-20,10 -3,0 Q-20,-10 -20,-32Z', '#dff1fb', '#7da7c0', 2) + pol('M-14,30 Q0,10 14,30Z', '#e8bf6a', 'none') + pol('M-12,-16 H12 L1,-1 H-1Z', '#e8bf6a', 'none') + rec(50, 7, 'url(#bois)', 2, '#9a7338', y=-38) + rec(50, 7, 'url(#bois)', 2, '#9a7338', y=32) + '</g>'
def robot(): return lig('M0,-34 V-46', '#7d828a', 3) + rond(5, R_, y=-48) + rec(52, 40, 'url(#metal)', 8, y=-34) + ''.join(rond(6, '#2d7fd6', '#fff', x, -16) for x in (-12, 12)) + lig('M-10,-2 H10', '#555', 3) + rec(60, 40, 'url(#metal)', 6, y=10) + ''.join(rond(8, '#333', '#999', x, 54) for x in (-18, 18))
def perroquet(): return pol('M-10,20 L-30,62 L-6,40Z', B_) + pol('M-22,0 Q-24,-46 6,-46 Q30,-44 26,-18 Q28,34 0,42 Q-24,34 -22,0Z', R_) + pol('M-18,0 Q-34,26 -6,34 Q6,14 -18,0Z', V_) + rond(11, '#fff', 'none', 9, -26) + rond(4, '#222', 'none', 11, -26) + pol('M22,-32 Q42,-30 32,-10 Q30,-18 21,-18Z', J_, '#8a5d12') + rec(80, 7, 'url(#bois)', 3, '#9a7338', x=-40, y=42)
