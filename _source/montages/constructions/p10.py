"""Projet 10, la météo."""
from bib import *

def c1():
    s = Atelier('L’atmosphère dans un bac', table())
    s.mat('De l’eau froide bleue, de l’eau chaude rouge : regarde pourquoi aucune formule ne suffit.', ('bac transparent', rec(100, 56, '#dff1fb', 4, '#7fa9c4', relief=False), 1), ('glaçon bleu', glacon(34).replace('#d7f0fc', '#5aa4e6'), 3), ('eau chaude rouge', verre(.7, '#e06a5a'), 1), ('compte-gouttes', rec(12, 50, '#dff1fb', 4, '#7fa9c4', relief=False) + rond(11, R_, y=-32), 1))
    s.etape('Le bac', 'Remplis d’eau tiède', 'Attends que l’eau soit parfaitement calme : cinq minutes sans y toucher.', p='fluide au repos')
    s.o('b', rec(540, 210, '#cfeaf8', 6, 'none', relief=False), 320, 214, .3)
    s.etape('Le froid', 'Pose les glaçons bleus à gauche', 'L’eau froide est plus dense : elle coule et rampe au fond.', p='masse volumique : le froid descend', m='T dépend de x, y, z et t')
    for i, x in enumerate((84, 116, 148)): s.o(f'g{i}', glacon(30).replace('#d7f0fc', '#5aa4e6'), x, 126, .3 + i * .3)
    s.tr('M112,146 C108,250 120,300 190,302 S360,304 420,300', B_, 1.4, 4.5, 700, 26, 'opacity=".55"'); 
    s.etape('Le chaud', 'Verse l’eau rouge à droite', 'Elle flotte et s’étale en surface. Les deux courants se croisent.', p='convection : comme le vent entre mer et terre')
    s.tr('M540,290 C548,200 520,130 450,124 S280,122 210,132', R_, .8, 4.5, 700, 26, 'opacity=".55"'); s.o('v', '<g transform="rotate(-50)">' + verre(.5, '#e06a5a', 50, 70) + '</g>', 590, 84, .3)
    s.etape('Le mélange', 'Essaie de prévoir une goutte', 'Température, vitesse et densité se changent l’une l’autre, partout à la fois.\n!Aucune formule ne donne sa position. Il faut calculer pas à pas.', m='équations aux dérivées partielles couplées')
    s.f(''.join(lig(f'M{x},{y} q22,-26 44,0 t44,0', c, 5, 'opacity=".7"') for x, y, c in ((190, 200, C_), (330, 220, C_), (250, 250, C_), (400, 180, C_))), .5); s.o('q', T(0, 10, '?', 60, C_), 320, 180, 1.6)
    s.note = 'Ces équations, dites de Navier et Stokes, sont l’un des problèmes à un million de dollars de l’Institut Clay.'
    return s

def c2():
    s = Atelier('Le marcheur à la règle', '')
    F = lambda x: 300 - 190 * (1 / (1 + math.exp(-(x - 260) / 62))); dF = lambda x: (F(x + 1) - F(x - 1)) / 2
    s.mat('Un marcheur dans le brouillard ne voit que la pente sous ses pieds. Il avance quand même.', ('petite règle', g(-45, -8, regle(300), .3), 1), ('crayon', g(-30, 38, crayon(), .9), 1), ('courbe dessinée', feuille(90, 60) + g(-36, 14, courbe(lambda x: 1 / (1 + math.exp(-x)), -5, 5, 0, 0, 72, 34)), 1), ('figurine', g(0, -5, perso(B_), .8), 1))
    s.etape('Le départ', 'Pose la règle sur la courbe', 'La règle touche la courbe et suit sa direction : c’est la tangente.', m='pente en x : f′(x)')
    s.f(axes(40, 340, 570, 310, 'temps', 'température') + courbe(lambda x: -F(x) / 100, 60, 580, 60, 0, 520, 100, 90, '#b9c4dd', 5), .2)
    x0 = 70; s.o('r', rec(150, 8, 'url(#bois)', 2, '#9a7338', relief=False), x0 + 60, F(x0) + dF(x0) * 60, 1.4, r=math.degrees(math.atan(dF(x0))))
    s.etape('Un pas', 'Avance un peu le long de la règle', 'Un grand pas de 100. On quitte la courbe, un peu.', m='f(x + h) ≈ f(x) + h × f′(x)')
    s.off('r', dt=.2); h = 100; P = [(x0, F(x0))]
    while P[-1][0] < 560: x, y = P[-1]; P.append((x + h, y + h * dF(x)))
    s.tr('M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in P[:2]), R_, .6, 1.4, 1500, 5); s.o('m', perso(B_), P[0][0], P[0][1] - 26, .3, e=.55); s.va('m', P[1][0], P[1][1] - 26, .8, 1.4)
    s.etape('Encore', 'Repose la règle et recommence', 'Nouveau point, nouvelle pente, nouveau pas. L’écart s’accumule.', m='suite de petites tangentes')
    s.tr('M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in P[1:]), R_, .5, 4.5, 1500, 5); s.suit('m', [(x, y - 26) for x, y in P[2:]], .5, 4.5); s.mot(500, 60, 'grands pas', 4.6, R_, 18)
    s.etape('Plus fin', 'Raccourcis le pas', 'Des pas quatre fois plus petits : la trace épouse la courbe.', m='méthode d’Euler : erreur proportionnelle à h')
    Q = [(x0, F(x0))]
    while Q[-1][0] < 565: x, y = Q[-1]; Q.append((x + 25, y + 25 * dF(x)))
    s.tr('M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in Q), V_, .5, 4, 1500, 5); s.mot(500, 322, 'petits pas', 4, V_, 18)
    s.note = 'Un bulletin à cinq jours enchaîne des milliers de ces petits pas.'
    return s

def c3():
    s = Atelier('Le ciel en boîtes d’allumettes', '<rect width="640" height="400" fill="#dcecf9"/><path d="M0,330 H640 V400 H0Z" fill="#9cc78a"/>')
    s.mat('On ne peut pas noter la température partout. Alors on range l’air dans des boîtes.', ('boîte d’allumettes', cube(56, B_), 27), ('gommettes de couleur', rond(9, R_, 'none', -16) + rond(9, J_, 'none', 8) + rond(9, B_, 'none', 30), 27), ('étiquette', fiche('12 °C', 66, 30), 4))
    pos = lambda i, j, k_: (250 + (i - j) * 46, 300 + (i + j) * 26 - k_ * 58); CO = ['#e8604c', '#f2a13c', '#f2d24c', '#9fd06a', '#5bb8d8', '#3b7fd0']
    s.etape('Le sol', 'Pose un étage de neuf boîtes', 'Chaque boîte représente un cube d’air de quelques kilomètres de côté.', m='maillage : x, y')
    def couche(k_, t0):
        for j in range(3):
            for i in range(3): s.o(f'c{i}{j}{k_}', cube(84, CO[min(5, k_ * 2 + (i + j) // 2)]), pos(i, j, k_)[0], pos(i, j, k_)[1] - 70, t0 + (i + 3 * j) * .3, (0, -50), 1.1)
    couche(0, .3)
    s.etape('Les étages', 'Empile vers le haut', 'Deux étages de plus. Il fait plus froid en altitude : change de couleur.', m='troisième axe : z', p='environ −6,5 °C par kilomètre'); couche(1, .3); couche(2, 3.3)
    s.etape('Le contenu', 'Remplis chaque boîte', 'Quatre nombres par boîte : température, pression, vent, humidité. Et rien entre deux boîtes.', m='continu ⟶ fini')
    for i, (t, c) in enumerate((('12 °C', R_), ('1 008 hPa', C_), ('vent 20 km/h', V_), ('humidité 70 %', B_))): s.o(f'f{i}', fiche(t, 140, 36, size=17, enc=c), 530, 80 + i * 48, .4 + i * .7, (60, 0))
    s.etape('Le compte', 'Imagine la vraie grille', 'La France entière, des dizaines d’étages : des centaines de millions de boîtes.', m='1 500 × 1 500 × 90 ≈ 200 millions de cases')
    s.o('n', fiche('≈ 200 000 000\nde boîtes', 180, 64, '#efeafc', 21, C_), 530, 320, .5)
    s.note = 'Un nuage plus petit qu’une boîte est invisible pour le modèle : d’où les orages mal prévus.'
    return s

def c4():
    s = Atelier('Les piles de pièces voisines', table())
    s.mat('Une pièce représente un degré. Les voisins s’échangent des pièces, jamais au hasard.', ('pièce', piece(''), 65), ('assiette', '<ellipse rx="46" ry="14" fill="#fff" stroke="#9aa0a8" stroke-width="2"/>', 3), ('règle de l’échange', fiche('un cinquième\nde l’écart', 110, 50, size=15), 1))
    X = [130, 320, 510]; pc = lambda c='url(#or)': f'<ellipse rx="34" ry="8" fill="{c}" stroke="#8a5d12"/>'
    s.etape('Les piles', '20, 25 et 20 pièces', 'Trois points voisins de la grille. Celui du milieu est plus chaud.', m='T = (20, 25, 20)')
    for i, (x, n) in enumerate(zip(X, (20, 23, 20))): s.o(f'p{i}', ''.join(g(0, -j * 9, pc()) for j in range(n)), x, 306, .3 + i * .8)
    s.o('a', pc('#f0883a'), 320, 306 - 23 * 9, 2.4); s.o('b', pc('#f0883a'), 320, 306 - 24 * 9, 2.6)
    for x, n in zip(X, ('20 °C', '25 °C', '20 °C')): s.mot(x, 350, n, 3, ENC, 19, nom=f'e{x}')
    s.etape('Les écarts', 'Compare avec chaque voisin', '5 de plus que le voisin de gauche, 5 de plus que celui de droite.', m='T gauche − 2 × T milieu + T droite = −10', p='la chaleur va du chaud vers le froid')
    s.f(vec(290, 88, 170, 118, R_, 5) + vec(350, 88, 470, 118, R_, 5) + etiq(225, 78, 'écart 5', R_) + etiq(415, 78, 'écart 5', R_), .6, 5.6)
    s.etape('L’échange', 'Donne un cinquième de l’écart', 'Une pièce à gauche, une à droite. Le milieu passe à 23, les voisins à 21.', m='α = 0,2 : 25 + 0,2 × (−10) = 23')
    s.va('b', 130, 306 - 20 * 9, .8, 1.2); s.va('a', 510, 306 - 20 * 9, 2.2, 1.2); s.off(*[f'e{x}' for x in X], dt=3.4)
    for x, n in zip(X, ('21 °C', '23 °C', '21 °C')): s.mot(x, 350, n, 3.7, V_, 19)
    s.etape('La règle', 'Écris-la une fois pour toutes', 'Chaque case ne regarde que ses voisines. Une règle minuscule, répétée partout.', m='Tᵢ ← Tᵢ + α (Tᵢ₋₁ − 2Tᵢ + Tᵢ₊₁)')
    s.o('f', fiche('je regarde mes voisins,\nje corrige un peu', 240, 60, '#efeafc', 18, C_), 320, 40, .5)
    s.note = 'Les pièces ne disparaissent pas : la chaleur est conservée, elle change seulement de place.'
    return s

def c5():
    s = Atelier('La barre qui refroidit', '')
    s.mat('Touche le milieu d’une cuillère chaude, puis attends : la chaleur glisse vers les bords.', ('barre de métal', rec(110, 18, 'url(#cyl)', 4), 1), ('bougie (avec un adulte)', g(0, 0, bougie(), .8), 1), ('glaçon à chaque bout', glacon(34), 2), ('thermomètre', g(0, 40, thermo(.4, 100), .8), 1))
    n = 11; L = [[20.] * n]; L[0][5] = 25.; V5 = [25, 23, 21.8, 21.1, 20.6]
    s.etape('Le chaud', 'Chauffe seulement le milieu', 'La barre a trois points : bord, milieu, bord. Les bords resteront à 20 °C.', m='conditions aux bords : T = 20', p='conduction')
    grad = '<linearGradient id="ba"><stop stop-color="#6fa8dc"/><stop offset=".5" stop-color="#e8432e"/><stop offset="1" stop-color="#6fa8dc"/></linearGradient>'
    s.o('b', f'<defs>{grad}</defs>' + rec(480, 40, '#6fa8dc', 6, '#445'), 320, 90, .3); s.o('c', f'<rect x="-240" y="-20" width="480" height="40" rx="6" fill="url(#ba)" stroke="#445"/>', 320, 90, 1.4, None); s.o('g', g(0, 0, flamme(1.3)), 320, 152, .8); s.f(T(80, 140, '20 °C', 16, B_) + T(560, 140, '20 °C', 16, B_), 1.2)
    X = lambda i: 110 + i * 105; Y = lambda v: 360 - (v - 19.5) * 30
    s.etape('Les pas', 'Retire la flamme et calcule', '25, puis 23, puis 21,8. À chaque pas, le milieu perd 40 % de son écart avec les bords.', m='écart × 0,6 à chaque pas : suite géométrique')
    s.off('g', dt=.2); s.f(axes(70, 370, 540, 190, 'pas', 'milieu'), .4); s.off('c', dt=1, dur=5, a=.42)
    for i in range(3): s.o(f'v{i}', rond(8, R_, '#fff') + T(26, -8, str(V5[i]).replace('.', ','), 16, R_), X(i), Y(V5[i]), 1 + i * 1.7, (0, -20))
    s.etape('La suite', 'Continue', '21,1 puis 20,6. On se rapproche de 20 sans jamais passer en dessous.', m='Tₙ = 20 + 5 × 0,6ⁿ')
    s.off('c', dt=.5, dur=5, a=.08)
    for i in range(3, 5): s.o(f'v{i}', rond(8, R_, '#fff') + T(26, -8, str(V5[i]).replace('.', ','), 16, R_), X(i), Y(V5[i]), .5 + (i - 3) * 1.7, (0, -20))
    s.f(lig(f'M70,{Y(20)} H600', B_, 3, 'stroke-dasharray="9 7"'), 3.6)
    s.etape('L’équilibre', 'Relie les points', 'Tout est à la même température : plus rien ne bouge.', m='limite : 20', p='équilibre thermique')
    s.tr('M' + ' L'.join(f'{X(i/8):.0f},{Y(20+5*.6**(i/8)):.0f}' for i in range(33)), C_, .4, 3, 700, 4)
    s.note = 'Dans l’air, c’est pareil, mais le vent transporte la chaleur bien plus vite que la diffusion.'
    return s

def c6():
    s = Atelier('La douche qui s’affole', '<rect width="640" height="400" fill="#eaf4f8"/>' + ''.join(lig(f'M{x},0 V400', '#d5e6ee', 1.5) for x in range(0, 640, 64)) + ''.join(lig(f'M0,{y} H640', '#d5e6ee', 1.5) for y in range(0, 400, 64)))
    s.mat('Tu as froid, tu tournes trop fort, tu te brûles. Le calcul fait exactement la même erreur.', ('robinet', rond(22, 'url(#metal)', '#555') + rec(8, 34, G_, 3, x=-4, y=-34), 1), ('thermomètre', g(0, 40, thermo(.4, 100), .8), 1), ('carnet', feuille(60, 76, True), 1))
    X = lambda i: 270 + i * 50; Y = lambda v: 200 - (v - 20) * 22
    A = [25, 23, 21.8, 21.08, 20.65, 20.39]; B = [25, 17, 21.8, 18.92, 20.65, 19.61]; Cc = [25, 14, 27.2, 11.36, 30.4, 7.6]
    tour = lambda L, dt: [s.rot('r', max(-150, min(150, (v - 20) * 14)), dt + i * .9, .5) for i, v in enumerate(L)]
    s.etape('Doucement', 'Corrige un peu à la fois', 'α = 0,2 : tu vas vers 20 °C sans jamais le dépasser.', m='α ≤ 0,5 : stable')
    s.o('r', rond(44, 'url(#metal)', '#555') + rec(14, 74, G_, 5, x=-7, y=-70) + rond(12, '#fff', '#555'), 110, 210, .2); s.f(rec(370, 370, '#fff', 8, '#ddd6f3', 256, 15, relief=False) + lig(f'M262,{Y(20)} H610', B_, 3, 'stroke-dasharray="8 6"') + T(284, Y(20) + 20, '20 °C', 13, B_), .2)
    s.libre(lambda t: f'<g opacity="0">{appear(t)}{g(200, 330, thermo(0, 250))}</g>'); tour(A, .8); s.tr('M' + ' L'.join(f'{X(i)},{Y(v):.0f}' for i, v in enumerate(A)), V_, .8, 5, 600, 5, nom='la')
    M = [(0, .6)]; ni = lambda v: (v - 5) / 28; [M.append((s.t + .9 + i * .9, ni(v))) for i, v in enumerate(A)]
    s.libre(lambda t: f'<g opacity="0">{appear(t)}{g(200, 330, mercure(M, 250))}</g>')
    s.etape('Trop fort', 'Corrige énormément', 'α = 0,8 : 17 °C, plus froid que les voisins. Absurde ! Puis 21,8, puis 18,9…', m='α = 0,8 : 25 + 0,8 × (−10) = 17'); s.off('la', dt=.3, a=.25); tour(B, .8); s.tr('M' + ' L'.join(f'{X(i)},{Y(v):.0f}' for i, v in enumerate(B)), O_, .8, 5, 900, 5, nom='lb'); [M.append((s.t + .9 + i * .9, ni(v))) for i, v in enumerate(B)]
    s.etape('L’explosion', 'Encore plus fort', 'α = 1,1 : chaque correction est pire que la précédente.\n!La simulation explose.', m='facteur 1 − 2α = −1,2 : ça grandit'); s.off('lb', dt=.3, a=.25); tour(Cc, .8); s.tr('M' + ' L'.join(f'{X(i)},{max(20, min(380, Y(v))):.0f}' for i, v in enumerate(Cc)), R_, .8, 5, 1800, 5); [M.append((s.t + .9 + i * .9, max(.02, min(1, ni(v))))) for i, v in enumerate(Cc)]
    s.etape('La règle', 'Respecte la limite', 'Un petit pas de temps pour de petites cases : c’est le prix de la stabilité.', m='condition CFL : α ≤ 0,5')
    s.o('f', fiche('α ≤ 0,5\nsinon ça s’emballe', 200, 62, '#e9f7ee', 19, V_), 490, 340, .5)
    s.note = 'CFL : Courant, Friedrichs et Lewy, 1928, bien avant les ordinateurs.'
    return s

def c7():
    s = Atelier('L’usine à calculs de Richardson', '<rect width="640" height="400" fill="#efe9dc"/>')
    s.mat('En 1922, Richardson rêvait de 64 000 personnes calculant la météo dans un stade. Joue-le à neuf.', ('camarade calculateur', g(0, -5, perso(B_), .8), 9), ('carte à passer', fiche('21 °C', 60, 34), 24), ('chef avec un sifflet', g(0, -5, perso(O_), .8), 1), ('minuteur', chrono(), 1))
    P = [(130 + (i % 3) * 120, 90 + (i // 3) * 120) for i in range(9)]
    s.etape('Les places', 'Une personne par case', 'Neuf élèves assis en carré. Chacun calcule la température d’une seule case.', m='une case = un calculateur')
    for i, p in enumerate(P): s.o(f'p{i}', perso([B_, V_, C_][i % 3]), *p, .3 + i * .35, e=.75)
    s.etape('Les voisins', 'Passe ta carte aux voisins', 'Au coup de sifflet, chacun montre son nombre à ses voisins, puis recalcule.', m='un pas de temps = une tournée')
    s.o('ch', perso(O_, nom='chef'), 540, 90, .2); k_ = 0
    for a in range(9):
        for b in (a + 1 if a % 3 < 2 else None, a + 3 if a < 6 else None):
            if b is not None: (x1, y1), (x2, y2) = P[a], P[b]; s.o(f'k{k_}', rec(26, 16, '#fffdf2', 2, '#b59d56', relief=False), x1, y1 + 16, 1 + (k_ % 3) * .2, None); s.suit(f'k{k_}', [(x2, y2 + 16), (x1, y1 + 16), (x2, y2 + 16), (x1, y1 + 16)], 1.5 + (k_ % 3) * .2, 4.6); k_ += 1
    s.etape('Le rythme', 'Compte les opérations', 'Neuf cases, quatre grandeurs, dix pas : 360 calculs. Tu as mis un quart d’heure ?', m='opérations = points × variables × pas'); s.lit(540, 230, [(.6, '9 × 4 × 10'), (3, '= 360')], 24, C_)
    s.etape('La machine', 'Passe à l’échelle', '200 millions de cases, cinq jours, un pas par minute.\nMême ta ville entière n’y suffirait pas : un supercalculateur, si.', m='≈ 10¹⁵ à 10¹⁸ opérations', p='des milliers de processeurs en parallèle')
    s.o('su', ''.join(rec(34, 90, N_, 3, x=-70 + i * 36) + ''.join(rec(26, 4, [V_, B_, O_][(i + j) % 3], 1, 'none', -66 + i * 36, -36 + j * 12, relief=False) for j in range(7)) for i in range(4)), 545, 325, .5)
    s.note = 'Richardson avait mis six semaines pour prévoir six heures, et s’était trompé. L’idée, elle, était juste.'
    return s

def c8():
    s = Atelier('Les dix billes presque pareilles', '')
    s.mat('Lâche dix billes presque du même endroit. Compte où elles finissent.', ('planche inclinée', rec(90, 60, 'url(#bois)', 4, '#9a7338', relief=False), 1), ('clou', ''.join(rond(4, G_, '#444', x, y) for x, y in ((-20, -10), (0, -10), (20, -10), (-10, 8), (10, 8))), 15), ('bille', bille(B_, 14), 10), ('gobelet', gobelet(), 2))
    CL = [(320 + (j - i / 2) * 60, 90 + i * 46) for i in range(5) for j in range(i + 1)]
    s.etape('La planche', 'Plante les clous en triangle', 'En bas, une arête : à gauche « pluie », à droite « soleil ».', m='obstacles = hasards de l’atmosphère')
    s.f(rec(480, 380, 'url(#bois)', 8, '#9a7338', 80, 10, relief=False), .1)
    for i, p in enumerate(CL): s.o(f'c{i}', rond(6, 'url(#metal)', '#444'), *p, .4 + i * .15, (0, -20))
    s.f(rec(8, 74, '#8a5d12', 2, x=316, y=312) + etiq(200, 376, 'pluie', B_, 17) + etiq(440, 376, 'soleil', O_, 17), 3)
    s.etape('Une bille', 'Lâche la première', 'Elle va dans « pluie ». Peut-on l’annoncer ? Non : une seule simulation ne dit rien de sa fiabilité.', m='une trajectoire')
    import random; rd = random.Random(3)
    def lache(q, cote, dt, dur):
        x, L = 320 + rd.uniform(-3, 3), []
        gauche = [1, 1, 1, 0, 1] if cote else [0, 0, 1, 0, 0]; rd.shuffle(gauche)
        xx = 320
        for i, a in enumerate(gauche): xx += -30 if a else 30; L.append((xx + rd.uniform(-4, 4), 112 + i * 46))
        n = [q_ for q_ in rang if q_ == cote]; rang.append(cote); k_ = len(n); fx = (150 + (k_ % 5) * 34, 340 - (k_ // 5) * 24) if cote else (370 + (k_ % 5) * 34, 340); s.o(f'b{q}', bille([B_, V_, C_, R_, O_][q % 5], 11), 320, 44, dt, None); s.suit(f'b{q}', L + [fx], dt + .4, dur)
    rang = []; lache(0, 1, .4, 3.4)
    s.etape('Les neuf autres', 'Décale à peine le départ', 'Un cheveu à gauche ou à droite : chaque bille prend un autre chemin.', m='sensibilité aux conditions initiales', p='effet papillon', d=9)
    for q, a in enumerate((1, 0, 1, 1, 0, 1, 1, 0, 1), 1): lache(q, a, .2 + q * .5, 2.4)
    s.etape('Le bulletin', 'Compte', '7 billes sur 10 dans « pluie » : on annonce 70 %. Connaître sa marge, c’est déjà prévoir.', m='probabilité estimée : 7 ÷ 10 = 0,7')
    s.o('f', fiche('pluie : 70 %', 180, 50, '#e8f2fd', 24, B_), 320, 210, .6)
    s.note = 'Les services météo lancent chaque jour plusieurs dizaines de simulations légèrement différentes.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
