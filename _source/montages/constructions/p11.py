"""Projet 11, la tournée de livraison."""
from bib import *
X0, Y0, U = 90, 350, 8.4
Pt = lambda x, y: (X0 + x * U, Y0 - y * U)
def plan(): return axes(X0, Y0, 520, 330, 'colis locaux x', 'longue distance y') + ''.join(T(X0 + i * U, Y0 + 20, i, 13, '#5b6880') for i in (10, 20, 30, 40)) + ''.join(T(X0 - 14, Y0 - i * U + 5, i, 13, '#5b6880', a='end') for i in (10, 20, 30))
poly = 'M' + ' L'.join('%.0f,%.0f' % Pt(*p) for p in ((0, 0), (30, 0), (20, 10), (0, 20))) + 'Z'

def c1():
    s = Atelier('Les colis qui valent des pièces', table())
    s.mat('Un colis, un tas de pièces. Le but du jeu : la plus haute pile.', ('petit colis local', boite('', 50, 40), 6), ('gros colis longue distance', boite('', 80, 56), 4), ('pièce de 20 €', piece('20', 20), 30))
    s.etape('Les tarifs', 'Pose les pièces sur chaque colis', 'Local : 2 pièces, 40 €. Longue distance : 3 pièces, 60 €.', m='prix unitaires : 40 et 60')
    s.o('a', boite('local', 90, 66), 150, 284, .3); s.o('b', boite('longue\ndistance', 130, 96), 430, 270, 1)
    for i in range(2): s.o(f'pa{i}', piece('20', 20), 130 + i * 44, 210, 1.8 + i * .4)
    for i in range(3): s.o(f'pb{i}', piece('20', 20), 390 + i * 44, 180, 2.8 + i * .4)
    s.etape('Un exemple', 'Prends 3 locaux et 2 longs', '3 × 40 + 2 × 60 = 240 €.', m='40 × 3 + 60 × 2 = 240'); s.off('pa0', 'pa1', 'pb0', 'pb1', 'pb2', dt=.1); s.lit(290, 110, [(.8, '3 × 40'), (2.4, '3 × 40 + 2 × 60'), (4, '= 240 €')], 34, C_)
    s.etape('La formule', 'Remplace par des lettres', 'x colis locaux, y longue distance. Le profit devient une machine à deux boutons.', m='profit(x, y) = 40x + 60y'); s.f(rec(460, 60, '#fff', 0, 'none', 60, 76, relief=False), .2); s.o('f', fiche('profit = 40 x + 60 y', 330, 56, '#efeafc', 28, C_), 290, 110, .6)
    s.etape('L’échange', 'Trois locaux valent deux longs', '120 € dans les deux cas. Tous ces choix de même profit s’alignent sur une droite.', m='ligne de niveau : 40x + 60y = constante')
    s.o('c', ''.join(g(i * 52 - 52, 0, boite('', 40, 30)) for i in range(3)), 150, 364, .5); s.f(T(290, 372, '=', 30, C_), 1); s.o('d', ''.join(g(i * 76 - 38, 0, boite('', 60, 44)) for i in range(2)), 430, 364, 1.4)
    s.note = 'La question suivante : qu’est-ce qui empêche d’en mettre à l’infini ?'
    return s

def c2():
    s = Atelier('Le camion à 40 cases', '<rect width="640" height="400" fill="#dfeccf"/><path d="M0,330 H640" stroke="#8b9098" stroke-width="40"/>')
    s.mat('Deux compteurs limitent tout : les cases du camion et les heures du chauffeur.', ('camion en carton', rec(70, 40, W_, 3, x=-40, y=-24) + rec(26, 28, B_, 4, x=32, y=-12) + rond(8, N_, x=-20, y=18) + rond(8, N_, x=44, y=18), 1), ('carton 1 case', rec(22, 22, O_, 2), 20), ('carton 2 cases', rec(44, 22, C_, 2), 10), ('jeton d’heure', jeton('1 h', B_, 17, size=12), 30))
    x0, y0, c = 60, 150, 34
    s.etape('Le camion', 'Trace 40 cases', 'Dix colonnes, quatre rangées. Et 30 jetons d’heures à côté.', m='x + 2y ≤ 40 et x + y ≤ 30')
    s.f(rec(10 * c + 16, 4 * c + 16, '#fdfdf8', 5, '#555', x0 - 8, y0 - 8, 4, False) + ''.join(rec(c, c, '#fff', 0, '#c9ccc6', x0 + i * c, y0 + j * c, 1, False) for i in range(10) for j in range(4)) + rec(86, 104, B_, 10, x=x0 + 10 * c + 12, y=y0 + 40) + rec(50, 40, '#cfe9f8', 5, x=x0 + 10 * c + 36, y=y0 + 52) + ''.join(rond(20, N_, '#111', x, 318) + rond(8, '#c5c9ce', 'none', x, 318) for x in (130, 330, 446)), .3)
    s.f(T(560, 40, 'heures', 16), .8); s.libre(lambda t: ''.join(f'<g opacity="0">{anim("opacity", [(t + 1, 0), (t + 1.2, 1), (H0 + (i * .13 if i < 20 else (i - 20) * .25 + 7.4), 1), (H0 + (i * .13 if i < 20 else (i - 20) * .25 + 7.4) + .2, .15)])}{rond(7, B_, "#174a86", 500 + 20 * (i % 6), 60 + 20 * (i // 6))}</g>' for i in range(30)))
    s.etape('Les locaux', 'Charge 20 colis locaux', 'Chacun prend une case et une heure. Il reste 20 cases et 10 heures.', m='x = 20 : 40 − 20 = 20 cases libres'); H0 = s.t + .5
    s.libre(lambda t: ''.join(f'<g opacity="0">{appear(t + .5 + i * .13, None, .1)}{rec(c - 4, c - 4, O_, 3, x=x0 + 2 + (i // 4) * c, y=y0 + 2 + (i % 4) * c)}</g>' for i in range(20)))
    s.etape('Les longs', 'Ajoute 10 longue distance', 'Deux cases et une heure chacun. Tout est plein, tout est consommé.', m='20 + 2 × 10 = 40 et 20 + 10 = 30')
    s.libre(lambda t: ''.join(f'<g opacity="0">{appear(t + .5 + i * .25, None, .1)}{rec(2 * c - 4, c - 4, C_, 3, x=x0 + 5 * c + 2 + (i // 4) * 2 * c if i < 8 else x0 + 9 * c + 2, y=y0 + 2 + (i % 4) * c) if i < 8 else rec(c - 4, 2 * c - 4, C_, 3, x=x0 + 9 * c + 2, y=y0 + 2 + (i - 8) * 2 * c)}</g>' for i in range(10)))
    s.etape('Un de plus', 'Essaie d’ajouter un colis', '!Impossible : plus de case, plus d’heure. Ces deux limites sont les contraintes du problème.', m='contraintes saturées'); s.o('e', rec(60, 30, C_, 3), 230, 60, .4); s.va('e', 230, 122, 1.4, .5); s.va('e', 230, 60, 2, .5); s.mot(230, 40, 'refusé', 2.6, R_, 18)
    s.note = 'Un choix possible est un couple (x, y) qui respecte toutes les limites à la fois.'
    return s

def c3():
    s = Atelier('Le terrain clôturé', '<rect width="640" height="400" fill="#f7faf1"/>')
    s.mat('Chaque limite est une barrière. Le terrain qui reste contient tous les plans possibles.', ('papier quadrillé', feuille(80, 84, True), 1), ('baguette (barrière)', brochette(100), 2), ('ficelle', ficelle(), 1), ('punaise', punaise(), 4))
    s.etape('Le repère', 'Un point = un plan', 'Vers la droite, les colis locaux. Vers le haut, la longue distance.', m='plan (x, y), avec x ≥ 0 et y ≥ 0'); s.f(plan(), .2); s.o('p', rond(8, C_, '#fff') + T(48, -8, '(10, 5)', 16, C_), *Pt(10, 5), 1.6)
    s.etape('Les barrières', 'Pose les deux baguettes', 'Camion : de (0, 20) à (40, 0). Heures : de (0, 30) à (30, 0).', m='droites x + 2y = 40 et x + y = 30')
    a, b, c, d = Pt(0, 20), Pt(40, 0), Pt(0, 30), Pt(30, 0); s.tr(f'M{a[0]},{a[1]} L{b[0]},{b[1]}', O_, .5, 1.4, 600, 8); s.mot(420, 250, 'camion', 1.6, O_); s.tr(f'M{c[0]},{c[1]} L{d[0]},{d[1]}', B_, 2.6, 1.4, 600, 8); s.mot(200, 110, 'heures', 3.8, B_)
    s.etape('Le terrain', 'Garde ce qui est du bon côté', 'Un polygone à quatre coins. Dedans, tout est faisable. Dehors, il manque une ressource.', m='domaine réalisable'); s.f(f'<path d="{poly}" fill="{V_}" fill-opacity=".3" stroke="{V_}" stroke-width="3"/>', .6)
    s.etape('Les coins', 'Plante une punaise à chaque coin', 'Le meilleur plan est forcément à un coin. Quatre calculs au lieu de centaines.', m='théorème fondamental de l’optimisation linéaire')
    for i, p in enumerate(((0, 0), (30, 0), (20, 10), (0, 20))): s.o(f'c{i}', punaise(), *Pt(*p), .4 + i * .7); s.mot(Pt(*p)[0] + (60 if i in (1, 2) else 46), Pt(*p)[1] - 14, f'({p[0]}, {p[1]})', .8 + i * .7, R_)
    s.note = 'Avec mille produits, le terrain a mille dimensions : l’algorithme du simplexe se promène de coin en coin.'
    return s

def c4():
    s = Atelier('La règle qui glisse jusqu’au bord', '<rect width="640" height="400" fill="#f7faf1"/>')
    s.mat('Fais glisser une règle sans la tourner. Le dernier point qu’elle touche a gagné.', ('règle', g(-70, -12, regle(300), .47), 1), ('équerre (pour glisser droit)', equerre(), 1), ('terrain de la question 3', feuille(84, 70) + pol('M-30,24 L14,24 L0,2 L-30,-18Z', '#9fd6b2'), 1))
    s.etape('La règle', 'Pose-la sur les plans à 600 €', 'Tous les points sous la règle rapportent la même chose.', m='40x + 60y = 600'); s.f(plan() + f'<path d="{poly}" fill="{V_}" fill-opacity=".3" stroke="{V_}" stroke-width="3"/>', .1)
    a, b = Pt(0, 0), Pt(30, -20); ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])); q = lambda p: Pt(p / 2 / 40, p / 2 / 60)
    s.o('r', rec(560, 16, 'url(#bois)', 2, '#9a7338', relief=False).replace('stroke=', 'opacity=".85" stroke='), *q(600), .8, r=ang); s.lit(520, 60, [(1.2, '600 €')], 34, C_)
    def va(v, dt, dur): s.va('r', *q(v), dt, dur)
    s.etape('Glisse', 'Pousse vers le haut à droite', '900 €, puis 1 200 € : la règle touche deux coins, (0, 20) et (30, 0).', m='droites parallèles : même pente −2/3'); s.f(rec(180, 50, '#f7faf1', 0, 'none', 430, 26, relief=False), 1.4); va(900, .5, 1.6); va(1200, 3, 1.6); s.lit(520, 60, [(1.5, '900 €'), (4, '1 200 €')], 34, C_)
    s.etape('Le dernier', 'Continue jusqu’au dernier contact', 'Elle quitte le terrain au coin (20, 10) : 1 400 €.', m='x = 20, y = 10 : 800 + 600 = 1 400'); s.f(rec(180, 50, '#f7faf1', 0, 'none', 430, 26, relief=False), 1.4); va(1400, .5, 2.6); s.lit(520, 60, [(1.5, '1 300 €'), (3, '1 400 €')], 34, V_); s.o('g', punaise(), *Pt(20, 10), 3.2); s.mot(Pt(20, 10)[0] + 60, Pt(20, 10)[1] + 34, '(20, 10)', 3.6, R_, 18)
    s.etape('La preuve', 'Résous les deux équations', 'x + 2y = 40 et x + y = 30. Soustrais : y = 10, donc x = 20.', m='système 2 × 2'); s.o('f', fiche('x + 2y = 40\nx + y = 30\ny = 10, x = 20', 170, 90, '#fffdf2', 19), 530, 150, .6)
    s.note = 'Si la règle était parallèle à un côté, tous les plans de ce côté seraient ex æquo.'
    return s

def c5():
    s = Atelier('Le bol et la boîte à œufs', table())
    s.mat('Une bille aveugle cherche le point le plus bas. Dans un bol, elle réussit toujours.', ('bol', g(0, -15, bol()), 1), ('boîte à œufs', carton_(100, 30) + lig('M-40,-10 q13,24 26,0 q13,24 26,0 q13,24 26,0', '#5c421a', 4), 1), ('bille', bille(R_, 14), 2))
    fb = lambda x: 300 - (x * x) / 78; bo = lambda x: 300 - 40 - 34 * math.sin(x / 21) - (x + 20) ** 2 / 260
    s.etape('Le bol', 'Lâche la bille n’importe où', 'Elle roule vers le bas, dépasse, revient, s’arrête au fond.', m='fonction convexe', p='l’énergie se dissipe en frottements')
    s.f(lig('M' + ' L'.join(f'{160+x},{fb(x)+12:.0f}' for x in range(-120, 121, 6)), B_, 9), .2); s.o('a', bille(R_, 11), 50, fb(-110) - 6, .8)
    pts = [-110 * math.exp(-i * .09) * math.cos(i * .55) for i in range(1, 46)]; s.suit('a', [(160 + x, fb(x) - 4) for x in pts], 1.4, 5)
    s.etape('De l’autre bord', 'Recommence à droite', 'Même arrivée. Le meilleur point local est le meilleur de tous.', m='minimum local = minimum global'); s.off('a', dt=.1); s.o('b', bille(V_, 11), 272, fb(112) - 6, .3); pts = [112 * math.exp(-i * .1) * math.cos(i * .55) for i in range(1, 46)]; s.suit('b', [(160 + x, fb(x) - 4) for i, x in enumerate(pts)], 1, 5)
    s.etape('Le piège', 'Essaie dans la boîte à œufs', 'La bille se coince dans le premier creux.\n!Il existe un creux plus bas, elle ne le saura jamais.', m='fonction non convexe : minima locaux')
    s.f(lig('M' + ' L'.join(f'{480+x},{bo(x)+12:.0f}' for x in range(-130, 131, 5)), O_, 9), .2); x1 = min(range(70, 131), key=lambda x: -bo(x)); s.o('c', bille(R_, 11), 480 + 128, bo(128) - 6, .8); s.suit('c', [(480 + x1 + (128 - x1) * math.exp(-i * .12) * math.cos(i * .5), bo(x1 + (128 - x1) * math.exp(-i * .12) * math.cos(i * .5)) - 2) for i in range(1, 40)], 1.6, 3.4)
    s.etape('Le test', 'Tends une corde entre deux points', 'Au-dessus d’un bol, la corde reste toujours au-dessus de la courbe. Sur la boîte à œufs, elle touche une bosse.\nLe problème des colis est un bol.', m='convexité : la corde est au-dessus du graphe'); s.tr(f'M80,{fb(-80)+8:.0f} L240,{fb(80)+8:.0f}', V_, .5, 1, 300, 5); s.tr(f'M390,{bo(-90)+8:.0f} L560,{bo(80)+8:.0f}', R_, 1.8, 1, 300, 5)
    s.note = 'Entraîner une IA, c’est chercher dans une boîte à œufs : voilà pourquoi c’est difficile.'
    return s

def c6():
    s = Atelier('Le marchand de ressources', table())
    s.mat('Quelqu’un veut te racheter tes cases et tes heures. À quel prix accepterais-tu ?', ('jeton « case »', jeton('case', O_, 22, size=13), 40), ('jeton « heure »', jeton('h', B_, 22), 30), ('pièce', piece('20'), 12), ('balance', g(0, -20, plateaux() + fleau(60), .5), 1))
    s.etape('La question', 'Un acheteur se présente', 'Il paie u euros par case et v euros par heure. Tu vends seulement si tu n’y perds pas.', m='prix inconnus : u et v'); s.o('v', perso(V_, nom='toi'), 90, 270, .3, e=1.1); s.o('a', perso(O_, nom='acheteur'), 550, 270, .9, e=1.1); s.o('p', fiche('case : u €\nheure : v €', 130, 60, size=19), 320, 60, 1.8)
    s.etape('Local', 'Pèse un colis local', 'Il te rapporte 40 € et consomme 1 case et 1 heure. Il faut donc u + v ≥ 40.', m='u + v ≥ 40'); s.o('l', plateaux(), 320, 190, .2); R1 = s.t; s.o('f', lambda: fleau(110, f'<g opacity="0">{appear(R1 + 1)}{jeton("40 €", J_, 22, "#5f3f08", 13)}</g>'.replace('<circle', '<circle', 1).replace('<g opacity="0">', '<g opacity="0" transform="translate(0 44)">', 1), f'<g opacity="0" transform="translate(0 46)">{appear(R1 + 2.2)}{g(-14, 0, jeton("c", O_, 14))}{g(14, 0, jeton("h", B_, 14))}</g>'), 320, 190, .4); s.rot('f', -7, 1.2, .5); s.rot('f', 0, 2.4, .8)
    s.etape('Le prix', 'Trouve l’accord', 'Longue distance : 2u + v ≥ 60. En payant le moins possible, l’acheteur trouve u = 20 et v = 20.', m='min 40u + 30v sous u + v ≥ 40, 2u + v ≥ 60'); s.o('q', fiche('u = 20 €, v = 20 €', 200, 46, '#e9f7ee', 22, V_), 320, 128, 1.6)
    s.etape('Le miracle', 'Compare les totaux', '40 cases × 20 + 30 heures × 20 = 1 400 €. Exactement ton profit maximal !\nUne heure de plus vaut donc 20 €.', m='dualité forte : max du primal = min du dual'); s.off('f', 'l', dt=.3); s.lit(320, 230, [(.8, '40 × 20 = 800'), (2.4, '30 × 20 = 600'), (4, 'total : 1 400 €')], 30, C_)
    s.note = 'Vérifie : avec 31 heures, le meilleur plan devient (22, 9), soit 1 420 €.'
    return s

def c7():
    s = Atelier('Le tuyau pincé', '')
    s.mat('Élargir un tuyau ne sert à rien si un autre est plus étroit.', ('tuyau large', tube(90, 34), 2), ('tuyau étroit', tube(90, 14), 1), ('entonnoir', entonnoir(), 1), ('verre', verre(.5), 1))
    def ligne(w): 
        o = ''; x = 60
        for i, d in enumerate(w): o += rec(170, d, '#dff1fb', 0, '#7fa9c4', x, 180 - d / 2, 3, False); x += 170
        return o
    flot = lambda h, d: f'<path d="M66,180 H566" stroke="#4aa8e0" stroke-width="{h}" stroke-dasharray="26 8"><animate attributeName="stroke-dashoffset" values="34;0" dur="{d}s" repeatCount="indefinite"/></path>'
    s.etape('La ligne', 'Raccorde trois tuyaux', 'Camions, heures, quais de chargement. Chacun a sa largeur.', p='débit limité par la section'); s.o('l', ligne((70, 30, 90)), 0, 0, .3); s.f(T(145, 272, 'camions', 17, O_) + T(315, 272, 'heures', 17, B_) + T(485, 272, 'quais', 17, V_), 1)
    s.etape('Le débit', 'Fais couler l’eau', 'Les heures étranglent tout. Les quais ne sont qu’à moitié utilisés.', m='débit = le plus petit des trois'); s.o('w', flot(18, .7), 0, 0, .5, None); s.mot(315, 110, 'goulot', 1.6, R_, 19, nom='go')
    s.etape('Inutile', 'Élargis les quais', 'Le débit n’a pas changé d’une goutte. Cette ressource ne vaut rien de plus : son prix est zéro.', m='contrainte non atteinte ⟹ prix dual = 0'); s.off('l', dt=.8); s.o('l2', ligne((70, 30, 130)), 0, 0, .8, None); s.ordre.remove('l2'); s.ordre.insert(s.ordre.index('w'), 'l2'); s.mot(485, 304, 'prix : 0 €', 2.4, V_, 20)
    s.etape('Utile', 'Élargis les heures', 'Là, tout s’accélère. Seule une ressource qui bloque a un prix.', m='prix × reste = 0, toujours : complémentarité'); s.off('l2', 'w', 'go', dt=.8); s.o('l3', ligne((70, 56, 130)), 0, 0, .8, None); s.o('w2', flot(40, .4), 0, 0, 1.2, None); s.mot(315, 304, 'prix : 20 €', 2.4, B_, 20)
    s.note = 'Avant d’acheter une ressource, demande toujours : est-ce vraiment elle qui bloque ?'
    return s

def c8():
    s = Atelier('La broderie de tangentes', '<rect width="640" height="400" fill="#22284a"/>')
    s.mat('Uniquement des fils droits, et pourtant une courbe apparaît. C’est l’idée de Legendre.', ('carton noir', rec(80, 70, '#22284a', 3), 1), ('fil de couleur', lig('M-40,14 C-20,-30 0,34 14,0 S40,-20 42,10', J_, 4), 1), ('aiguille', rec(80, 3, 'url(#metal)', 1), 1), ('règle', g(-70, -12, regle(300), .47), 1))
    n = 17; A = lambda i: (90 + i * 24, 360); B = lambda i: (90, 360 - i * 20)
    s.etape('Les trous', 'Perce deux rangées de trous', 'Une rangée en bas, une à gauche, espacées régulièrement.', m='deux axes gradués'); s.f(''.join(rond(3.5, '#fff', 'none', *A(i)) + rond(3.5, '#fff', 'none', *B(i)) for i in range(n)), .4)
    s.etape('Les fils', 'Relie le haut au début, et ainsi de suite', 'Chaque fil est une droite, avec sa pente et son point de départ.', m='droite : pente p et ordonnée −f*(p)', d=9)
    for i in range(n): a, b = A(i), B(n - 1 - i); s.tr(f'M{b[0]},{b[1]} L{a[0]},{a[1]}', [J_, O_, '#7fe0d0'][i % 3], .3 + i * .45, .5, 620, 2)
    s.etape('La courbe', 'Prends du recul', 'Une courbe lisse surgit, alors que tu n’as cousu que des lignes droites. Chacune la touche.', m='enveloppe d’une famille de tangentes')
    c = [(90 + 384 * u * u, 360 - 320 * (1 - u) ** 2) for u in [i / 30 for i in range(31)]]; s.tr('M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in c), '#fff', .6, 2.6, 700, 6)
    s.etape('Le double', 'Décris-la par ses pentes', 'Au lieu de donner des points, on donne des pentes : c’est le même objet, vu à l’envers.\nRefais l’opération et tu reviens au début.', m='f*(p) = sup(p·x − f(x)) et f** = f si f est convexe'); s.o('f', fiche('points ⟷ pentes\nquantités ⟷ prix', 210, 66, '#fffdf2', 20), 500, 90, .6)
    s.note = 'Les thermodynamiciens utilisent cette transformation pour passer de l’énergie à l’enthalpie.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
