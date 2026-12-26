"""Projet 6, le drone : dix constructions, une par question."""
from kit import *
import math

def c1():
    s = Cons('Pèse la poussée d’une hélice', [5, 7, 7, 8, 9])
    s.materiel(('balance de cuisine', g(0, -22, balance(140), .95), 1), ('bouteille d’eau pleine', g(0, 45, bouteille(), .6), 1), ('petit moteur 3 V', g(0, -20, moteur(), 1.1), 1),
               ('hélice en plastique', helice(70), 1), ('support et 2 piles AA', g(-62, -30, piles(), .95), 1), ('ruban adhésif', adhesif(), 1))
    s.etape('Matériel', 'Ce qu’il te faut', 'Six objets faciles à trouver. Aucune carte électronique ici : la balance suffit pour mesurer une force.')
    s.etape('La base', 'Pose la bouteille sur la balance', 'La bouteille lourde sert de socle : elle empêche tout de s’envoler ou de tomber.\nLa balance mesure la force qui appuie sur elle.', p='poids P = m × g, avec g = 9,8 N/kg', m='proportionnalité : P et m varient ensemble')
    s.montre(g(320, 316, balance(300)), .1); s.pose(g(320, 316, bouteille()), 1.2)
    B = s.S
    s.etape('Le moteur', 'Colle le moteur au bouchon', 'Fixe le moteur debout avec le ruban, bien droit, puis enfonce l’hélice sur l’axe.\nChoisis le sens qui souffle vers le haut : le souffle ne tapera pas sur la balance.', p='l’électricité devient mouvement (énergie électrique, énergie mécanique)', c='pile : zinc et dioxyde de manganèse')
    s.pose(g(320, 111, moteur()) + '<rect x="294" y="140" width="52" height="13" rx="2" fill="#e8d9a8" fill-opacity=".9" stroke="#b59d56"/>', .3)
    on = B[4] + 1.5
    s.add(f'<g opacity="0">{appear(s.t + 2.6)}{glisse(g(320, 94, helice_tourne(on)), [(0, (0, -80)), (s.t + 2.8, (0, -80)), (s.t + 4.2, (0, 0))])}</g>')
    s.etape('La tare', 'Branche, puis appuie sur TARE', 'Relie un seul fil au support de piles et laisse l’autre libre : ce sera ton interrupteur.\nTARE remet la balance à zéro. Elle n’affichera plus que ce qui change.', m='la tare est une soustraction : on enlève une constante', p='un circuit ouvert ne laisse passer aucun courant')
    s.pose(g(470, 175, piles()), .1, 120, 0)
    s.trace('M600,190 C632,190 632,130 560,130 S380,110 341,125', '#d9363e', 1.4, 1.2, 420, 4.5)
    s.trace('M600,222 C632,232 620,262 560,262 S452,250 440,240', '#1d1f24', 2.2, 1, 420, 4.5, fin=on)
    s.add(f'<g opacity="0">{appear(s.t + 3.6, s.t + 5.4, .2)}<circle cx="442" cy="351" r="16" fill="none" stroke="#ff9d2e" stroke-width="4"/></g>')
    s.etape('La mesure', 'Touche le fil : la balance monte', 'L’hélice pousse l’air vers le haut, donc l’air pousse l’hélice vers le bas. La balance lit cette poussée.\nIci 18 g. Quatre hélices porteraient donc un drone de moins de 72 g.', m='4 × 18 = 72 : somme de vecteurs parallèles', p='3e loi de Newton ; vol stationnaire si poussée = poids')
    s.trace('M600,222 C632,232 620,272 520,240 S380,150 341,137', '#1d1f24', 1, .5, 460, 4.5)
    s.montre(''.join(f'<path d="M{x},84 V62" stroke="#7fb8e6" stroke-width="4" stroke-linecap="round" stroke-dasharray="10 14"><animate attributeName="stroke-dashoffset" values="24;0" dur=".4s" repeatCount="indefinite"/></path>' for x in (275, 298, 342, 365)) + etiq(320, 45, 'air poussé vers le haut', PHY), 1.6)
    s.montre(fleche(210, 95, 210, 165, '#d9363e', 7) + etiq(166, 195, 'poussée sur l’hélice', '#b3261e'), 2.4)
    s.add(ecrans(320, 360, [(B[1] + .4, B[1] + 2.4, '0 g'), (B[1] + 2.4, B[2] + 1.8, '540 g'), (B[2] + 1.8, B[2] + 3.9, '572 g'), (B[2] + 3.9, B[3] + 4.6, '575 g'), (B[3] + 4.6, on + .3, '0 g'), (on + .3, on + .8, '9 g'), (on + .8, on + 1.3, '16 g'), (on + 1.3, s.T, '18 g')], 24))
    s.note = 'La valeur de 18 g est un exemple : la tienne dépend du moteur, de l’hélice et des piles. Garde les doigts loin de l’hélice qui tourne.'
    return s

def c2():
    s = Cons('Le bâton qui tourne tout seul', [5, 7, 8, 7, 9])
    disc = lambda col='#6d4fd0': f'<circle cx="2" cy="4" r="44" fill="#000" opacity=".15"/><circle r="44" fill="url(#cart)" stroke="#8f6a38"/><path d="M0,0 L0,-44 A44,44 0 0 1 44,0Z M0,0 L0,44 A44,44 0 0 1 -44,0Z" fill="{col}" fill-opacity=".75"/><circle r="6" fill="url(#cyl)" stroke="#6b7179"/>'
    bat = '<rect x="-190" y="-11" width="380" height="22" rx="5" fill="url(#bois)" stroke="#9a7338"/>'
    s.materiel(('bâton de bois de 30 cm', g(0, 0, bat, .45), 1), ('moteur 3 V', g(0, -20, moteur(), 1.1), 2), ('disque de carton', g(0, 0, disc(), .85), 2), ('support et 2 piles AA', g(-62, -30, piles(), .95), 1), ('ficelle', ficelle(), 1), ('fil souple', fil('M-40,10 C-10,-40 10,40 40,-8', '#d9363e', '#8c1d23'), 4))
    s.etape('Matériel', 'Ce qu’il te faut', 'Le bâton est la carcasse du drone. Les disques remplacent les hélices : ils sont plus sûrs et plus lourds, on voit mieux l’effet.')
    A = s.S; C = (320, 200)
    # angle du baton
    a2, a4 = A[2] + 2, A[4]
    rot = [(0, 0), (a2, 0), (A[3] - .4, -330), (A[3], -360), (s.T, -360)]
    d1 = [(0, 0), (a2, 0), (A[3] - .5, 3400), (A[3], 3600), (a4 + 1.5, 3600), (s.T, 3600 + 4600)]
    d2 = [(0, 0), (a4 + 1.5, 0), (s.T, -4600)]
    s.etape('Suspends', 'Accroche le bâton par son milieu', 'Vu de dessus. Noue la ficelle exactement au centre : le bâton doit rester à l’horizontale et tourner librement.\nLe support de piles se colle dessous, au milieu.', m='le milieu est le centre de symétrie du bâton', p='équilibre d’un levier : F₁ × d₁ = F₂ × d₂')
    s.add(f'<g transform="translate({C[0]} {C[1]})">' + '<g>' + anim('transform', rot, 'animateTransform', 'type="rotate"') +
          f'<g opacity="0">{appear(A[1] + .1)}<rect x="-34" y="-30" width="68" height="60" rx="5" fill="#1b1d21"/>{bat}</g>'
          + f'<g opacity="0">{appear(A[2] + .1)}<path d="M-20,-4 H-150" stroke="#d9363e" stroke-width="4"/><path d="M-20,4 H-150" stroke="#1d1f24" stroke-width="4"/><g transform="translate(-160 0)"><g>' + anim('transform', d1, 'animateTransform', 'type="rotate"') + disc() + '</g></g></g>'
          + f'<g opacity="0">{appear(A[3] + .4)}<path d="M20,4 H150" stroke="#d9363e" stroke-width="4"/><path d="M20,-4 H150" stroke="#1d1f24" stroke-width="4"/><g transform="translate(160 0)"><g>' + anim('transform', d2, 'animateTransform', 'type="rotate"') + disc('#f08a3c') + '</g></g></g>'
          + '</g>' + f'<g opacity="0">{appear(A[1] + 1.8)}<circle r="11" fill="#e3c79a" stroke="#9a7338" stroke-width="2"/><circle r="4" fill="#7a5a2a"/></g></g>')
    s.montre(etiq(320, 150, 'ficelle, vers le plafond', '#7a5a2a'), 2.2, s.fin)
    arc = lambda x, y, r, sens, col: f'<path d="M{x-r},{y} A{r},{r} 0 0 {1 if sens else 0} {x+r*.7:.0f},{y-r*.7 if sens else y+r*.7:.0f}" fill="none" stroke="{col}" stroke-width="5" marker-end="url(#fa)"/>'
    s.etape('Un seul', 'Un seul disque : le bâton tourne', 'Branche un moteur à gauche. Le disque part dans un sens, et tout le bâton part dans l’autre.\n!Un drone à une seule hélice ferait la toupie.', m='rotation d’angle θ autour du centre', p='action et réaction : le moment cinétique total reste nul')
    s.montre(etiq(320, 382, 'le disque tourne à droite, le bâton à gauche', PHY), 2.2, s.fin)
    s.etape('Le second', 'Ajoute un moteur, fils croisés', 'Colle le second moteur au même écart du centre, à droite.\nCroise ses deux fils : le + va sur le − du moteur. Il tournera donc à l’envers du premier.', m='symétrique, mais de sens opposé : −ω', p='inverser le courant inverse le sens d’un moteur à courant continu')
    s.montre(etiq(480, 285, 'fils croisés', '#b3261e'), 1.8, s.fin)
    s.etape('L’équilibre', 'Les deux ensemble : plus rien ne tourne', 'Les deux effets s’annulent, le bâton reste en place.\nSur un drone, deux hélices tournent dans un sens, deux dans l’autre. Pour pivoter, il en ralentit deux.', m='ω + (−ω) = 0 : deux opposés s’annulent', p='théorème de Noether : pas de direction privilégiée, donc moment cinétique conservé')
    s.montre(etiq(160, 285, 'sens horaire', '#6d4fd0') + etiq(480, 285, 'sens inverse', '#c05f16') + etiq(320, 382, 'total : zéro, le bâton est immobile', PHY), 2)
    s.note = 'Lâche le bâton sans le lancer : c’est le moteur, pas ta main, qui doit le faire tourner.'
    return s

def c3():
    s = Cons('Le calque qui glisse', [5, 7, 7, 8, 9])
    X0, Y0, U = 70, 340, 30
    grid = f'<rect x="{X0-30}" y="20" width="480" height="355" rx="4" fill="#fdfdf8" stroke="#cfd4da"/>' + ''.join(f'<path d="M{X0+i*U},30 V{Y0}" stroke="#b9d3ea" stroke-width="1"/>' for i in range(15)) + ''.join(f'<path d="M{X0},{Y0-j*U} H{X0+14*U}" stroke="#b9d3ea" stroke-width="1"/>' for j in range(11))
    s.materiel(('papier quadrillé', g(-45, -45, '<rect width="90" height="90" fill="#fdfdf8" stroke="#cfd4da"/>' + ''.join(f'<path d="M{i*10},0 V90 M0,{i*10} H90" stroke="#b9d3ea"/>' for i in range(1, 9))), 1), ('papier calque', g(-45, -40, '<path d="M0,0 H90 V70 L75,82 H0Z" fill="#e6eef5" fill-opacity=".8" stroke="#9fb3c5"/><path d="M90,70 H75 V82Z" fill="#c5d3df" stroke="#9fb3c5"/>'), 1), ('crayon', g(-30, 38, crayon(), .9), 1), ('règle graduée', g(-70, -12, regle(300), .47), 1), ('punaise', punaise(), 4))
    s.etape('Matériel', 'Ce qu’il te faut', 'Du papier, un crayon et une règle. On fabrique le repère dans lequel le drone sait où il est.')
    s.etape('Le repère', 'Trace deux axes gradués', 'L’origine O est le point de décollage. L’axe x part vers l’est, l’axe y vers le nord.\nUn carreau vaut un mètre.', m='repère orthonormé (O, x, y)', p='référentiel : le sol, supposé fixe')
    s.montre(grid, .1)
    s.trace(f'M{X0},{Y0} H{X0+14*U+12}', '#d9363e', 1.2, 1.3, 500, 3.5, 'marker-end="url(#fa)"'); s.trace(f'M{X0},{Y0} V34', '#1f7a4d', 2.6, 1.3, 500, 3.5, 'marker-end="url(#fa)"')
    s.montre(''.join(txt(X0 + i * U, Y0 + 20, str(i), 14, '#b3261e', 700, 'middle') for i in range(0, 14, 2)) + ''.join(txt(X0 - 8, Y0 - j * U + 5, str(j), 14, '#1f7a4d', 700, 'end') for j in range(2, 11, 2)) + txt(X0 + 14 * U + 10, Y0 - 12, 'x', 20, '#b3261e', 700) + txt(X0 + 12, 40, 'y', 20, '#1f7a4d', 700), 3.8)
    dr = [(2, 2), (6, 2), (6, 6), (2, 6)]; nom = 'ABCD'; P = lambda x, y: (X0 + x * U, Y0 - y * U); c = P(4, 4)
    s.etape('Le drone', 'Dessine le drone sur le calque', 'Pose le calque et marque les quatre moteurs A, B, C et D.\nLe drone entier tient dans quatre couples de nombres.', m='A(2 ; 2), B(6 ; 2), C(6 ; 6), D(2 ; 6)', p='solide indéformable : ses points gardent leurs distances')
    A = s.S; dep = [(0, (0, 0)), (A[3] + 1.5, (0, 0)), (A[3] + 4.5, (6 * U, 3 * U * -1)), (s.T, (6 * U, -3 * U))]
    body = f'<rect x="{c[0]-85}" y="{c[1]-85}" width="170" height="170" fill="#dbe8f4" fill-opacity=".65" stroke="#8fa9c0"/>' + g(*c, drone_haut(60)) + ''.join(f'<circle cx="{P(*p)[0]}" cy="{P(*p)[1]}" r="5" fill="{ENC}"/>' + txt(P(*p)[0] + (-36 if p[0] == 2 else 36), P(*p)[1] + (28 if p[1] == 2 else -18), n, 18, ENC, 700, 'middle') for p, n in zip(dr, nom))
    s.montre(g(*c, drone_haut(60), 1) .replace('<g ', '<g opacity=".22" ', 1), 7.3)
    s.add(f'<g opacity="0">{appear(s.t + .3)}{glisse(body, dep)}</g>')
    s.etape('Glisse', 'Fais glisser le calque sans le tourner', 'Avance de 6 carreaux à droite et de 3 vers le haut.\nTous les moteurs font exactement le même trajet : c’est une translation.', m='(x ; y) devient (x + 6 ; y + 3)', p='mouvement de translation : même vecteur pour tous les points')
    s.montre(''.join(f'<path d="M{P(*p)[0]},{P(*p)[1]} l{6*U-6},{-3*U+3}" stroke="#ff9d2e" stroke-width="3" stroke-dasharray="7 5" marker-end="url(#fa)"/>' for p in dr), 4.6)
    s.etape('La hauteur', 'Ajoute une règle pour l’altitude', 'Dresse la règle à la verticale : elle donne z, le troisième nombre.\nVérifie : de A à B, il y avait 4 carreaux, il y en a toujours 4.', m='(x ; y ; z) et AB = √(4² + 0²) = 4 avant comme après', p='isométrie : elle conserve les longueurs')
    s.pose(g(590, 342, regle(300), 1, -90), .2, 60, 0); s.montre(txt(603, 32, 'z', 20, PHY, 700, 'middle'), 1.4)
    s.add(f'<g opacity="0">{appear(s.t + 1.8)}{glisse(g(556, 330, drone_haut(11)) + fleche(570, 330, 586, 330, "#6d4fd0", 3), [(0, (0, 0)), (s.t + 2.2, (0, 0)), (s.t + 5, (0, -190))])}</g>')
    q = [(8, 5), (12, 5)]; s.montre(f'<path d="M{P(*q[0])[0]},{P(*q[0])[1]+34} H{P(*q[1])[0]}" stroke="#d9363e" stroke-width="3" marker-start="url(#fa)" marker-end="url(#fa)"/>' + etiq(P(10, 5)[0], P(10, 5)[1] + 60, 'AB = 4', '#b3261e'), 5.2)
    s.note = 'Essaie aussi de tourner le calque : cette fois, les quatre moteurs ne font plus le même trajet.'
    return s

def c4():
    s = Cons('Le niveau à fil à plomb', [5, 7, 7, 8, 9])
    paille = '<rect x="-170" y="-14" width="340" height="14" rx="5" fill="#f08a3c" stroke="#a2521a"/>' + ''.join(f'<path d="M{x},-14 l10,14" stroke="#fff" stroke-width="4" opacity=".7"/>' for x in range(-155, 160, 26))
    s.materiel(('rapporteur', g(0, -28, rapporteur(), .5), 1), ('paille ou règle droite', g(0, 6, paille, .47), 1), ('fil de couture', '<rect x="-20" y="-34" width="40" height="8" rx="2" fill="url(#bois)" stroke="#9a7338"/><rect x="-14" y="-26" width="28" height="48" fill="#d9363e"/><path d="M-14,-18 h28 M-14,-10 h28 M-14,-2 h28 M-14,6 h28 M-14,14 h28" stroke="#8c1d23"/><rect x="-20" y="22" width="40" height="8" rx="2" fill="url(#bois)" stroke="#9a7338"/>', 1), ('écrou', g(0, 0, ecrou(), 2.2), 1), ('ruban adhésif', adhesif(), 1))
    s.etape('Matériel', 'Ce qu’il te faut', 'Avec un fil et un écrou, tu vas mesurer une inclinaison au degré près, comme le premier capteur du drone.')
    A = s.S; C = (320, 120)
    bas = [(0, 0), (A[3] + 1, 0), (A[3] + 3.4, 20), (A[4] + 1, 20), (A[4] + 3.4, 35), (s.T, 35)]
    s.etape('Le cadran', 'Colle le rapporteur sous la paille', 'Le bord droit du rapporteur suit la paille. Le zéro est tout en bas.\nLa paille représente un bras du drone.', m='angle droit : 90° entre la paille et le zéro')
    s.add(f'<g transform="translate({C[0]} {C[1]})">{tourne(f"<g opacity=\"0\">{appear(A[1] + 1.6)}{glisse(rapporteur(170), [(0, (0, 160)), (A[1] + 1.8, (0, 160)), (A[1] + 3.4, (0, 0))])}</g><g opacity=\"0\">{appear(A[1] + .2)}{paille}</g><g opacity=\"0\">{appear(A[1] + 3.8)}<rect x=\"-120\" y=\"-17\" width=\"26\" height=\"34\" fill=\"#e8d9a8\" fill-opacity=\".85\" stroke=\"#b59d56\"/><rect x=\"94\" y=\"-17\" width=\"26\" height=\"34\" fill=\"#e8d9a8\" fill-opacity=\".85\" stroke=\"#b59d56\"/></g>", bas)}</g>')
    s.etape('Le fil', 'Suspends l’écrou au centre', 'Attache le fil au centre du cadran et noue l’écrou au bout.\nLe fil doit pendre librement, sans frotter le carton.', p='le fil à plomb indique la verticale, direction du poids', m='deux droites perpendiculaires à une même droite sont parallèles')
    osc = [(0, 0), (A[2] + 2.2, 0)]
    for t0, amp in ((A[2] + 2.2, 14), (A[3] + 1.2, 9), (A[4] + 1.2, 8)):
        osc += [(t0 + i * .5, round(amp * math.exp(-i * .45) * math.cos(math.pi * i), 2) if i else 0) for i in range(0, 9)]
    osc.append((s.T, 0))
    s.add(f'<g opacity="0">{appear(A[2] + .3)}<g transform="translate({C[0]} {C[1]})">{tourne("<line y2=\"205\" stroke=\"#d9363e\" stroke-width=\"3\"/><g transform=\"translate(0 215)\">" + ecrou() + "</g><circle r=\"5\" fill=\"#333\"/>", osc)}</g></g>')
    s.etape('Penche', 'Penche le bras de 20 degrés', 'Le cadran penche avec le drone, le fil reste vertical.\nLe nombre en face du fil est l’inclinaison, ici 20°.', m='rotation d’angle α = 20°, notée e^(iα)', p='le poids ne change pas de direction : c’est notre référence')
    s.add(ecrans(560, 60, [(A[3] + 3.6, A[4] + 1, '20°'), (A[4] + 3.8, s.T, '35°')], 44, '#b3261e'))
    s.etape('Ajoute', 'Penche encore de 15 degrés', 'Le fil affiche 35°. Deux inclinaisons dans le même plan s’additionnent, dans n’importe quel ordre.\nCela marche pour un seul axe. La question 5 montre ce qui casse avec trois.', m='e^(iα) × e^(iβ) = e^(i(α+β)) et 20 + 15 = 35', p='roulis, tangage, lacet : un angle par axe')
    s.montre(etiq(560, 92, '20° + 15°', MAT), 3.8)
    s.note = 'Attends que l’écrou s’arrête de balancer avant de lire : le drone a le même souci, voir la question 7.'
    return s

# ---- anneaux 3D
def _rx(a): c, q = math.cos(a), math.sin(a); return [[1, 0, 0], [0, c, -q], [0, q, c]]
def _ry(a): c, q = math.cos(a), math.sin(a); return [[c, 0, q], [0, 1, 0], [-q, 0, c]]
def _rz(a): c, q = math.cos(a), math.sin(a); return [[c, -q, 0], [q, c, 0], [0, 0, 1]]
def _mm(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def _pj(M_, p):
    v = [sum(M_[i][k] * p[k] for k in range(3)) for i in range(3)]; x, y, z = v
    a, b = math.radians(-28), math.radians(20); x, z = x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a); y, z = y * math.cos(b) - z * math.sin(b), y * math.sin(b) + z * math.cos(b)
    f = 900 / (900 - z); return 320 + x * f, 205 - y * f
def _path(M_, pts, ferme=True): return 'M' + ' L'.join('%.1f,%.1f' % _pj(M_, p) for p in pts) + ('Z' if ferme else '')

def c5():
    s = Cons('Les trois anneaux qui se bloquent', [5, 8, 8, 8, 9]); A = s.S
    an = lambda R, col: f'<circle r="{R}" fill="none" stroke="{col}" stroke-width="9"/><circle r="{R}" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="2"/>'
    s.materiel(('anneaux de carton, trois tailles', an(40, '#d9363e') + an(28, '#1f7a4d') + an(16, '#1f66b8'), 1), ('petite tige de bois', ''.join(g(0, y, '<rect x="-45" y="-3" width="90" height="6" rx="3" fill="url(#bois)" stroke="#9a7338"/>') for y in (-18, 0, 18)), 3), ('drone de papier', drone_haut(24), 1), ('ciseaux', ciseaux(), 1), ('perle ou bouton', '<circle r="16" fill="url(#bille)" stroke="#23577f"/><circle r="4" fill="#23577f"/>', 6))
    s.etape('Matériel', 'Ce qu’il te faut', 'Trois anneaux de carton emboîtés, comme dans les vieux gyroscopes d’avion. Chaque anneau pivote sur une tige.')
    # angles : (lacet exterieur Y, tangage X, roulis Z)
    N = 96; ts = [s.T * i / N for i in range(N + 1)]
    def ang(t):
        def osc(t0, t1, amp): return amp * math.sin(2 * math.pi * (t - t0) / (t1 - t0)) if t0 < t < t1 else 0
        y = osc(A[1] + 2, A[2] - .5, 40); r = osc(A[2] + 4.6, A[3] - .3, 40); x = osc(A[2] + 1.6, A[2] + 4.6, 35)
        if t > A[3] + 1:
            u = min(1, (t - A[3] - 1) / 2.5); x = -90 * (3 * u * u - 2 * u ** 3)
        if t > A[4] + 1: y = osc(A[4] + 1, A[4] + 4, 45); r = osc(A[4] + 4.4, A[4] + 7.8, 45)
        return [math.radians(v) for v in (y, x, r)]
    F = [ang(t) for t in ts]; I = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    def mats(f): y = _ry(f[0]); x = _mm(y, _rx(f[1])); return y, x, _mm(x, _rz(f[2]))
    Ms = [mats(f) for f in F]
    cer = lambda R: [(R * math.cos(i * math.pi / 18), R * math.sin(i * math.pi / 18), 0) for i in range(36)]
    # exterieur : cercle dans le plan xy, tige verticale (y) ; milieu tige x ; interieur tige z
    def an3(j, pts, ferme, col, w, t0, extra=''):
        v = ';'.join(_path(m[j], pts, ferme) for m in Ms); d0 = _path(Ms[0][j], pts, ferme)
        return f'<path d="{d0}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" {extra}><animate attributeName="d" dur="{s.T}s" repeatCount="indefinite" values="{v}"/></path>'
    s.etape('Le lacet', 'Le grand anneau pivote : lacet', 'Enfile le grand anneau rouge sur une tige verticale. Il tourne à gauche et à droite.\nC’est le nez du drone qui change de cap.', m='rotation d’axe vertical, angle ψ', p='une liberté de rotation')
    bloc = lambda dt, x: f'<g opacity="0">{appear(dt)}{x}</g>'
    haut, bas_ = _pj(I, (0, 178, 0)), _pj(I, (0, -178, 0))
    s.add(bloc(A[1] + .2, f'<path d="M{haut[0]:.0f},{haut[1]:.0f} L{bas_[0]:.0f},{bas_[1]:.0f}" stroke="#cfa464" stroke-width="7" stroke-linecap="round" stroke-dasharray="26 304"/>' + an3(0, cer(152), True, '#8c1d23', 15, 0) + an3(0, cer(152), True, '#d9363e', 10, 0)))
    s.etape('Tangage, roulis', 'Ajoute les deux autres anneaux', 'L’anneau vert pivote sur une tige horizontale : le nez monte ou descend.\nL’anneau bleu tourne sur lui-même : le drone penche sur le côté. Le trait orange est son nez.', m='composition de trois rotations', p='trois libertés : lacet, tangage, roulis')
    cr = [(42, 0, 42), (-42, 0, -42), (0, 0, 0), (42, 0, -42), (-42, 0, 42)]; rot4 = lambda x, y: [(x + 18 * math.cos(i * math.pi / 6), 0, y + 18 * math.sin(i * math.pi / 6)) for i in range(12)]
    s.add(bloc(A[2] + .2, an3(0, [(-152, 0, 0), (-122, 0, 0)], False, '#cfa464', 7, 0) + an3(0, [(152, 0, 0), (122, 0, 0)], False, '#cfa464', 7, 0) + an3(1, cer(120), True, '#0f4a2c', 14, 0) + an3(1, cer(120), True, '#2f9a63', 9, 0)))
    s.add(bloc(A[2] + 1, an3(2, cer(90), True, '#123f73', 13, 0) + an3(2, cer(90), True, '#2d7fd6', 8, 0) + an3(2, cr, False, '#6d4fd0', 8, 0) + ''.join(an3(2, rot4(*q), True, '#6d4fd0', 4, 0) for q in ((42, 42), (-42, -42), (42, -42), (-42, 42))) + an3(2, [(0, 0, 0), (0, 0, 80)], False, '#ff9d2e', 5, 0)))
    s.etape('Le piège', 'Lève le nez à 90 degrés', 'Bascule l’anneau vert d’un quart de tour.\n!L’axe du roulis vient se coucher sur l’axe du lacet.\nLes deux tournent maintenant autour de la même droite.', m='pour θ = 90°, il ne reste que ψ ± φ', p='une liberté sur trois a disparu')
    ax = lambda: f'<path d="M{haut[0]:.0f},{haut[1]-8:.0f} L{bas_[0]:.0f},{bas_[1]+4:.0f}" stroke="#ff9d2e" stroke-width="4" stroke-dasharray="10 7"/>'
    s.montre(ax() + etiq(500, 40, 'deux axes confondus', '#b3261e'), 3.8)
    s.etape('Bloqué', 'Tourne le rouge, puis le bleu', 'Les deux gestes donnent le même mouvement. Impossible de pencher le drone sur le troisième côté.\nC’est le blocage de cardan. Les quaternions l’évitent.', m='q = (w, x, y, z), avec w² + x² + y² + z² = 1', p='une orientation, pas trois angles à la suite')
    s.add(ecrans(320, 388, [(A[4] + 1, A[4] + 4, 'je tourne le rouge'), (A[4] + 4.4, A[4] + 7.8, 'je tourne le bleu : pareil')], 19, '#b3261e'))
    s.note = 'Les vaisseaux Apollo avaient ce problème : un voyant avertissait les astronautes quand les anneaux risquaient de s’aligner.'
    return s

INO6 = '''// Drone, question 6 : lire l'inclinaison avec un MPU6050
#include <Wire.h>

const int MPU = 0x68;      // adresse du capteur sur le bus I2C
float angle = 0;           // inclinaison retenue, en degrés
unsigned long avant;

int16_t lire16() {         // deux octets forment un nombre de 16 bits
  int haut = Wire.read();
  int bas = Wire.read();
  return (int16_t)((haut << 8) | bas);
}

void setup() {
  Serial.begin(115200);
  Wire.begin(33, 32);      // SDA sur 33, SCL sur 32
  Wire.beginTransmission(MPU);
  Wire.write(0x6B);        // registre de veille
  Wire.write(0);           // 0 : le capteur se réveille
  Wire.endTransmission();
  avant = micros();
}

void loop() {
  Wire.beginTransmission(MPU);
  Wire.write(0x3B);        // premier registre de mesure
  Wire.endTransmission(false);
  Wire.requestFrom(MPU, 14);
  if (Wire.available() < 14) {
    Serial.println("Capteur introuvable");
    delay(500);
    return;
  }
  lire16();                               // accélération x, inutile ici
  float ay = lire16() / 16384.0;          // accélération y, en g
  float az = lire16() / 16384.0;          // accélération z, en g
  lire16();                               // température, inutile ici
  float gx = lire16() / 131.0;            // vitesse de rotation, en degrés/s
  lire16();
  lire16();

  unsigned long maintenant = micros();
  float dt = (maintenant - avant) / 1e6;  // durée depuis la dernière mesure
  avant = maintenant;

  float parPesanteur = atan2(ay, az) * 180 / PI;  // l'angle vu par le poids
  float parRotation = angle + gx * dt;            // l'angle vu par la rotation
  angle = 0.98 * parRotation + 0.02 * parPesanteur;

  Serial.print("inclinaison : ");
  Serial.print(angle, 1);
  Serial.println(" degres");
  delay(10);
}
'''
def c6():
    s = Cons('Le capteur qui sent la pente', [5, 7, 8, 8, 9]); A = s.S
    s.materiel(('carte NodeMCU-32S (ESP32)', photo('esp', 110), 1), ('capteur MPU6050', g(-62, -42, M.m_mpu(), .7), 1), ('plaque d’essai', g(-62, -40, D.breadboard(), .156), 1), ('fil de liaison', ''.join(fil(f'M-40,{y} C-10,{y-22} 10,{y+22} 40,{y}', c, f) for y, c, f in ((-24, '#d9363e', '#8c1d23'), (-8, '#3a3d44', '#111'), (8, '#2f9a63', '#0f4a2c'), (24, '#2d7fd6', '#123f73'))), 4), ('câble USB', g(-46, 0, D.fiche_usb()), 1))
    s.etape('Matériel', 'Ce qu’il te faut', 'C’est la seule construction électronique du parcours : le vrai capteur d’inclinaison des drones et des manettes de jeu.')
    s.etape('La carte', 'Plante la carte dans la plaque', 'Pose la carte à cheval sur la rainure centrale : ses deux rangées de broches restent séparées.\nLa plaque relie les trous d’une même colonne.', p='plaque d’essai : chaque demi-colonne est un même fil', c='contacts en bronze phosphoreux (Cu, Sn, P)')
    K = .74; sc = lambda x: f'<g transform="translate(26 12) scale({K})">{x}</g>'
    s.montre(sc(D.breadboard()), .1); s.add(sc(drop(g(D.cx(12), D.ROW['b'], D.esp32()), A[1] + 1.2)))
    s.etape('Le capteur', 'Branche les quatre fils', 'VCC sur 3V3 en rouge, GND sur GND en noir, SCL sur 32 en vert, SDA sur 33 en bleu.\nQuatre fils suffisent : deux pour l’énergie, deux pour parler.', p='bus I2C : SDA porte les données, SCL donne le rythme', m='adresse 0x68 = 104 en base 10')
    # capteur posé à gauche, broches tournées vers la carte ; seule la rangée « a » a des trous libres sous la carte
    s.add(sc(drop(g(198, 140, M.m_mpu(), 1, 90), A[2] + .2, -120, 0)))
    bas = D.ROW['a']
    for n, (i, br, col, dk) in enumerate(((0, 0, '#d9363e', '#8c1d23'), (1, 13, '#3a3d44', '#111'), (2, 6, '#2f9a63', '#0f4a2c'), (3, 7, '#2d7fd6', '#123f73'))):
        y = 140 + 54 + 24 * i; x2 = D.cx(12) + br * D.P
        s.add(sc(D.wire(f'M185,{y} C{262 - 10 * i},{y} {200 - 8 * i},{bas + 40 + 22 * (3 - i if i != 1 else 4)} {x2 - 60 - 3 * br},{bas + 34 + 5 * br} S{x2 - 6},{bas + 30} {x2},{bas}', col, dk, A[2] + 2 + n * 1.3, 1100, 1)))
    s.etape('Le calcul', 'Verse le programme : il mélange deux avis', 'L’accéléromètre sent le poids : juste, mais bruité. Le gyroscope sent la rotation : lisse, mais il dérive.\nLe programme garde le meilleur des deux.', m='α = 0,98 (α + ω·dt) + 0,02 atan2(ay, az)', p='masse sur ressort : l’accélération devient tension', c='capteur gravé dans du silicium (Si)')
    s.add(sc(drop(g(D.cx(12) + 18 * D.P + 40, D.ROW['b'] - 5 * D.P, D.fiche_usb()), A[3] + .2, 130, 0)))
    boite = '<rect x="190" y="268" width="430" height="118" rx="10" fill="#10131c" stroke="#3b4260" stroke-width="2"/>' + txt(206, 290, 'Moniteur série, 115 200 bauds', 13, '#8f9ac0')
    s.montre(boite, 1.8)
    s.etape('L’essai', 'Penche la plaque, lis l’angle', 'Relève un côté de la plaque avec un livre : le nombre suit la pente.\nMouvement, tension, nombre, angle : c’est la chaîne complète du drone.', m='composition d’applications', p='à plat, l’accéléromètre mesure 1 g vers le haut')
    vals = [(A[3] + 2.4, A[4] + 1, '0.0'), (A[4] + 1, A[4] + 1.8, '4.7'), (A[4] + 1.8, A[4] + 2.6, '11.3'), (A[4] + 2.6, A[4] + 3.4, '17.8'), (A[4] + 3.4, s.T, '20.1')]
    s.add(ecrans(206, 340, [(a, b, f'inclinaison : {v} degres') for a, b, v in vals], 18, '#7fe0a8', 'start'))
    s.add(f'<g opacity="0">{appear(A[4] + .4)}<g transform="translate(560 344)">{tourne("<rect x=\"-38\" y=\"-5\" width=\"76\" height=\"10\" rx=\"3\" fill=\"#fbfbf8\"/><rect x=\"-14\" y=\"-13\" width=\"44\" height=\"8\" fill=\"#5b6b9c\"/>", [(0, 0), (A[4] + 1, 0), (A[4] + 3.4, -20), (s.T, -20)])}</g></g>')
    s.prog = ('drone_inclinaison.ino', INO6)
    s.note = 'Bibliothèque : aucune à installer, Wire est fournie avec la carte. Programme compilé pour l’ESP32, à essayer sur ta carte ; les angles affichés ici sont un exemple.'
    return s

def c7():
    s = Cons('Le filtre à élastique', [5, 7, 8, 8, 9]); A = s.S
    zig = lambda y0, y1, n=14: 'M0,%.0f ' % y0 + ' '.join(f'L{(-7 if i % 2 else 7)},{y0+(y1-y0)*(i+.5)/n:.1f}' for i in range(n)) + f' L0,{y1:.0f}'
    masse = lambda sc=1: g(0, 0, '<rect x="-3" y="-8" width="6" height="18" fill="#8b9098"/>' + ''.join(g(0, 18 + i * 13, '<rect x="-30" y="-6" width="60" height="12" rx="3" fill="url(#cyl)" stroke="#6b7179"/>') for i in range(4)), sc)
    s.materiel(('élastique', '<ellipse rx="38" ry="16" fill="none" stroke="#d9873c" stroke-width="6"/>', 3), ('gros écrou', g(0, 0, ecrou(), 2.2), 4), ('bâton', '<rect x="-55" y="-6" width="110" height="12" rx="4" fill="url(#bois)" stroke="#9a7338"/>', 1), ('carton de repère', g(-35, -30, carton(70, 60)) + '<path d="M-25,-10 H25 M-25,6 H25" stroke="#5c421a" stroke-width="2"/>', 1))
    s.etape('Matériel', 'Ce qu’il te faut', 'Des élastiques et des écrous lourds. Ensemble, ils effacent les secousses rapides : c’est un filtre, sans calcul ni carte.')
    X = 170; H0, M0 = 60, 230
    vib0, vib1 = A[2] + 1.5, A[2] + 7.6; len0, len1 = A[3] + 1.2, A[3] + 7.4; mix0, mix1 = A[4] + .6, s.T - .4
    N = int(s.T * 14); ts = [s.T * i / N for i in range(N + 1)]
    def sm(t, a, b): return max(0, min(1, (t - a) / .5, (b - t) / .5))
    def main(t):
        return sm(t, vib0, vib1) * 13 * math.sin(2 * math.pi * 3.2 * t) + sm(t, len0, len1) * 32 * math.sin(2 * math.pi * .33 * (t - len0)) + sm(t, mix0, mix1) * (26 * math.sin(2 * math.pi * .28 * (t - mix0)) + 11 * math.sin(2 * math.pi * 3.2 * t))
    def mas(t):
        return sm(t, vib0, vib1) * 1.2 * math.sin(2 * math.pi * 3.2 * t + 3) + sm(t, len0, len1) * 33 * math.sin(2 * math.pi * .33 * (t - len0) - .12) + sm(t, mix0, mix1) * (27 * math.sin(2 * math.pi * .28 * (t - mix0) - .12) + 1 * math.sin(2 * math.pi * 3.2 * t + 3))
    tr = lambda f: anim('transform', [(t, f'0 {f(t):.1f}') for t in ts], 'animateTransform', 'type="translate"')
    zs = ';'.join(zig(H0 + main(t) + 8, M0 + mas(t) - 8) for t in ts)
    s.etape('Le montage', 'Suspends les écrous aux élastiques', 'Noue les élastiques bout à bout sous le bâton, puis accroche les quatre écrous tout en bas.\nPlace le carton derrière, comme repère.', p='ressort : F = k × allongement (loi de Hooke)', c='caoutchouc : longues chaînes qui se déplient')
    s.montre(g(70, 30, carton(200, 330)) + ''.join(f'<path d="M80,{y} H260" stroke="#8f6a38" stroke-width="1" stroke-dasharray="4 5"/>' for y in range(60, 350, 30)), .1)
    s.add(f'<g transform="translate({X} 0)"><g opacity="0">{appear(A[1] + 2)}<path d="{zig(H0 + 8, M0 - 8)}" fill="none" stroke="#d9873c" stroke-width="5" stroke-linejoin="round"><animate attributeName="d" dur="{s.T}s" repeatCount="indefinite" values="{zs}"/></path></g>'
          f'<g opacity="0">{appear(A[1] + .8)}<g>{tr(main)}<g transform="translate(0 {H0})"><rect x="-80" y="-8" width="160" height="16" rx="5" fill="url(#bois)" stroke="#9a7338"/><circle r="9" fill="none" stroke="#d9873c" stroke-width="5"/></g></g></g>'
          f'<g opacity="0">{appear(A[1] + 3.2)}<g>{tr(mas)}<g transform="translate(0 {M0})">{masse()}</g></g></g></g>')
    # traces
    def courbe(f, a, b, x0, y0, w, k_): return 'M' + ' L'.join(f'{x0 + w * i / 160:.1f},{y0 + k_ * f(a + (b - a) * i / 160):.1f}' for i in range(161))
    def cadre(y, l, col): return f'<rect x="310" y="{y}" width="312" height="150" rx="9" fill="#f7f6fc" stroke="#e4def7"/>' + txt(322, y + 22, l, 15, col, 700)
    s.montre(cadre(30, 'la main (ce qui secoue)', '#a2521a') + cadre(205, 'les écrous (ce qui reste)', PHY), 4.2)
    for a, b, deb, last in ((vib0, vib1, A[2], 0), (len0, len1, A[3], 0), (mix0, mix1, A[4], 1)):
        for f, y, col in ((main, 118, '#e07b2a'), (mas, 293, '#1f66b8')):
            s.add(f'<clipPath id="k{int(a*10)}{y}"><rect x="318" y="0" height="400" width="0">{anim("width", [(0, 0), (a, 0), (b, 296)])}</rect></clipPath><g opacity="0">{anim("opacity", [(0, 0), (a - .1, 0), (a, 1)] + ([] if last else [(deb + (A[3] - A[2] if deb == A[2] else A[4] - A[3]) - .2, 1), (deb + (A[3] - A[2] if deb == A[2] else A[4] - A[3]), 0)]))}<path clip-path="url(#k{int(a*10)}{y})" d="{courbe(f, a, b, 318, y, 296, 1.25)}" fill="none" stroke="{col}" stroke-width="2.5"/></g>')
    s.etape('Secoue vite', 'Petites secousses rapides', 'Fais trembler le bâton le plus vite possible.\nLa main vibre, les écrous restent presque immobiles. La vibration du moteur est effacée.', m='sinus de haute fréquence, amplitude presque nulle à la sortie', p='inertie : une masse résiste aux changements rapides')
    s.etape('Bouge lent', 'Grand mouvement lent', 'Monte et descends doucement.\nCette fois les écrous suivent fidèlement. Le vrai mouvement du drone passe donc sans être abîmé.', m='gain proche de 1 aux basses fréquences', p='fréquence propre f₀ = (1/2π) × √(k/m)')
    s.etape('Les deux', 'Mélange les deux : le tri se fait seul', 'Monte lentement en tremblant. En haut, la courbe est brouillée. En bas, elle est propre.\nLe drone fait la même chose avec des nombres.', m='Fourier : signal = somme de sinus ; le filtre passe-bas garde les lents', p='au-dessus de f₀, la secousse ne passe plus')
    s.note = 'Si les écrous se mettent à danser très fort, tu es tombé sur la fréquence propre : c’est la résonance. Va plus vite ou plus lentement.'
    return s

def c8():
    s = Cons('Le culbuto qui se redresse', [5, 8, 7, 9, 9]); A = s.S
    demi = '<path d="M-90,-90 A90,90 0 0 0 90,-90Z" fill="#cfe6f7" fill-opacity=".45" stroke="#3b7fb8" stroke-width="3"/><ellipse cy="-90" rx="90" ry="12" fill="#e4f2fb" stroke="#3b7fb8" stroke-width="2"/>'
    pate = '<path d="M-52,-17 Q0,-62 52,-17 A90,90 0 0 1 -52,-17Z" fill="#e0567a" stroke="#9c2f4d" stroke-width="2"/>'
    sil = '<rect x="-3" y="-178" width="6" height="90" fill="url(#bois)" stroke="#9a7338"/><rect x="-70" y="-190" width="140" height="13" rx="6" fill="#6d4fd0"/><rect x="-22" y="-202" width="44" height="26" rx="8" fill="#8468e0" stroke="#4a34a0"/>' + ''.join(f'<rect x="{x-5}" y="-206" width="10" height="17" fill="#4a34a0"/><rect x="{x-28}" y="-211" width="56" height="6" rx="3" fill="#f08a3c"/>' for x in (-62, 62))
    s.materiel(('demi-boule en plastique', g(0, 32, demi, .5), 1), ('pâte à modeler', '<path d="M-36,16 Q-42,-14 -14,-18 Q10,-30 30,-12 Q46,8 28,20 Q0,28 -36,16Z" fill="#e0567a" stroke="#9c2f4d" stroke-width="2"/>', 1), ('gros écrou', g(0, 0, ecrou(), 2.2), 2), ('drone de carton sur pique', g(0, 92, sil, .6), 1))
    s.etape('Matériel', 'Ce qu’il te faut', 'Un jouet vieux de plusieurs siècles qui se redresse tout seul. Il contient toute l’idée du pilote automatique.')
    def balance_(t0, a0, dur, pas=.12, om=5.2, am=.55): return [(t0 + i * pas, round(a0 * math.exp(-am * i * pas) * math.cos(om * i * pas), 2)) for i in range(int(dur / pas))]
    pts = [(0, 0), (A[3] + .8, 0), (A[3] + 1.6, 32)] + balance_(A[3] + 2, 32, 6.6) + [(A[4] - .05, 0), (A[4] + 2.4, 0), (A[4] + 2.6, 3), (A[4] + 3.1, 14), (A[4] + 3.5, 38), (A[4] + 3.9, 74), (s.T, 74)]
    pts = sorted(pts); X, Y = 250, 330
    # roulement sans glisser : translation = R*theta autour du centre (0,-90)
    def roule(c): return '<g>' + anim('transform', [(t, f'{math.radians(a) * 90:.1f} 0') for t, a in pts], 'animateTransform', 'type="translate"') + '<g transform="translate(0 -90)"><g>' + anim('transform', pts, 'animateTransform', 'type="rotate"') + '<g transform="translate(0 90)">' + c + '</g></g></g></g>'
    s.etape('Le lest', 'Tasse les écrous et la pâte au fond', 'Enfonce les deux écrous tout en bas, puis recouvre-les de pâte.\nIls doivent rester plus bas que le centre de la boule : tout le secret est là.', p='centre de gravité plus bas que le centre de la boule', m='barycentre : moyenne pondérée des positions')
    s.montre('<rect x="0" y="330" width="640" height="70" fill="#efe6d6"/><path d="M0,330 H640" stroke="#b59d76" stroke-width="3"/>', 0)
    up = A[4] + 1.2
    def lest(c, vis): return f'<g>{anim("opacity", vis)}{c}</g>'
    poids = lambda: g(-16, -10, ecrou(), .9) + g(16, -10, ecrou(), .9)
    s.add(f'<g transform="translate({X} {Y})">' + roule(
        f'<g opacity="0">{appear(A[2] + .4)}{glisse(sil, [(0, (0, -120)), (A[2] + .8, (0, -120)), (A[2] + 2.4, (0, 0))])}</g>'
        + lest(g(-16, -196, ecrou(), 1.5) + g(20, -196, ecrou(), 1.5) + '<path d="M-44,-200 Q0,-240 48,-200 Q40,-184 0,-184 Q-40,-184 -44,-200Z" fill="#e0567a" stroke="#9c2f4d" stroke-width="2"/>', [(0, 0), (up, 0), (up + .4, 1)])
        + lest(f'<g opacity="0">{appear(A[1] + 1.6)}{glisse(poids(), [(0, (0, -150)), (A[1] + 1.8, (0, -150)), (A[1] + 3.2, (0, 0))])}</g><g opacity="0">{appear(A[1] + 3.8)}{glisse(pate, [(0, (0, -150)), (A[1] + 4, (0, -150)), (A[1] + 5.4, (0, 0))])}</g>', [(0, 1), (up - .4, 1), (up, 0)])
        + f'<g opacity="0">{appear(A[1] + .3)}{demi}</g>') + '</g>')
    s.etape('Le drone', 'Plante le petit drone au milieu', 'Enfonce la pique bien droite dans la pâte.\nLe drone doit être léger : du carton fin suffit, sinon il fait remonter le centre de gravité.', m='position voulue : θ = 0', p='équilibre stable : le poids ramène vers la verticale')
    s.etape('La rafale', 'Donne une pichenette', 'Il penche, revient, dépasse un peu, puis se calme. Plus il est écarté, plus il est ramené fort.\nLa courbe montre l’écart qui s’éteint.', m='θ(t) = θ₀ e^(−at) cos(ωt) : oscillation amortie', p='rappel presque égal à −K × θ pour les petits angles')
    s.montre(fleche(130, 120, 205, 120, '#d9363e', 7) + etiq(100, 95, 'rafale', '#b3261e'), .6, A[3] + 2)
    cx0, cw = 420, 200
    s.montre(f'<rect x="{cx0-12}" y="30" width="224" height="150" rx="9" fill="#f7f6fc" stroke="#e4def7"/><path d="M{cx0},115 H{cx0+cw}" stroke="#9aa0b5" stroke-dasharray="4 4"/>' + txt(cx0, 54, 'écart θ au fil du temps', 14, MAT, 700), .8, A[4])
    b = balance_(0, 32, 6.6); L = 'M' + ' L'.join(f'{cx0 + cw * t / 6.6:.1f},{115 - 1.4 * v:.1f}' for t, v in b)
    s.trace(L, '#6d4fd0', 2, 6.5, 640, 3, fin=A[4])
    s.etape('Le contraire', 'Mets le lest en haut : tout tombe', 'Déplace la pâte et les écrous sur le drone. La moindre poussée l’éloigne encore plus.\n!Une correction dans le mauvais sens fait chuter.\nLe drone mesure et corrige 1 000 fois par seconde.', m='rappel de signe + : l’écart grandit en exponentielle', p='équilibre instable ; boucle de rétroaction')
    s.note = 'Un drone n’a pas de lest : ce sont ses moteurs, commandés par l’écart mesuré, qui jouent le rôle de la pâte à modeler.'
    return s

def c9():
    s = Cons('Le GPS en ficelle', [5, 7, 7, 8, 10]); A = s.S
    carte = '<rect x="16" y="16" width="608" height="368" rx="8" fill="url(#cart)" stroke="#8f6a38" stroke-width="2"/><rect x="34" y="32" width="572" height="336" fill="#eef4e4" stroke="#c9cfb4"/><path d="M34,250 C150,210 240,300 360,260 S540,200 606,240 V290 C540,250 480,310 370,308 S160,262 34,300Z" fill="#b9dbf0"/><path d="M90,32 L170,368 M34,120 L606,170 M430,32 L470,368" stroke="#fff" stroke-width="9"/><path d="M90,32 L170,368 M34,120 L606,170 M430,32 L470,368" stroke="#d9c9a0" stroke-width="1.5"/>' + ''.join(f'<rect x="{x}" y="{y}" width="26" height="20" fill="#e3b9a0" stroke="#b98d70"/>' for x, y in ((190, 60), (230, 66), (250, 180), (500, 90), (540, 100), (500, 320), (210, 330), (60, 180)))
    S = [(150, 95), (500, 75), (430, 325)]; Pn = (330, 195); R = [math.dist(a, Pn) for a in S]; col = ['#d9363e', '#1f66b8', '#1f7a4d']
    s.materiel(('planche de liège ou carton épais', g(-45, -32, carton(90, 64)), 1), ('carte du quartier', g(-48, -31, carte, .15), 1), ('punaise', punaise(), 3), ('ficelle', ficelle(), 3), ('crayon', g(-30, 38, crayon(), .9), 1), ('règle', g(-70, -12, regle(300), .47), 1))
    s.etape('Matériel', 'Ce qu’il te faut', 'Trois punaises joueront les satellites, trois ficelles joueront les ondes radio. Le crayon jouera le drone perdu.')
    s.etape('Les satellites', 'Pique trois punaises sur la carte', 'Leur position est connue d’avance, comme celle des vrais satellites.\nNe les aligne pas : trois points alignés donneraient deux réponses possibles.', m='trois points non alignés', p='vrais satellites GPS : à 20 200 km d’altitude')
    s.montre(carte, .1)
    s.etape('Les distances', 'Coupe chaque ficelle à la bonne longueur', 'Le satellite dit : « mon signal a mis tant de temps ». Tu multiplies par la vitesse de la lumière et tu as la longueur.\nIci, 1 cm représente 100 m.', m='d = c × Δt', p='c = 299 792 458 m/s ; une erreur de 1 µs fait 300 m')
    for i, (p, r) in enumerate(zip(S, R)):
        # ficelle droite posée, puis tendue autour
        a0 = math.degrees(math.atan2(Pn[1] - p[1], Pn[0] - p[0]))
        t0 = A[3] + .3 + i * 2.4 if i < 2 else A[4] + .4
        deb, swe = ((-5, 120), (62, 125), (-168, 98))[i]; a0 += 0 if a0 > deb else 360
        rot = [(0, deb), (t0, deb), (t0 + 2, deb + swe), (t0 + 2.6, a0)]
        q = lambda a: (p[0] + r * math.cos(math.radians(a)), p[1] + r * math.sin(math.radians(a))); u, v = q(deb), q(deb + swe)
        La = r * math.radians(swe) + 5
        s.add(f'<path d="M{u[0]:.1f},{u[1]:.1f} A{r:.1f},{r:.1f} 0 0 1 {v[0]:.1f},{v[1]:.1f}" fill="none" stroke="{col[i]}" stroke-width="3" stroke-dasharray="{La:.0f}" stroke-dashoffset="{La:.0f}">{anim("stroke-dashoffset", [(0, round(La)), (t0, round(La)), (t0 + 2, 0)])}</path>')
        s.add(f'<g opacity="0">{appear(A[2] + .4 + i * 1.6)}<g transform="translate({p[0]} {p[1]})">{tourne(f"<path d=\"M0,0 H{r:.0f}\" stroke=\"#b98d58\" stroke-width=\"4\"/><path d=\"M0,0 H{r:.0f}\" stroke=\"#f0dcb4\" stroke-width=\"1.5\" stroke-dasharray=\"4 4\"/><circle cx=\"{r:.0f}\" r=\"5\" fill=\"#7a5a2a\"/>", rot)}</g></g>')
        s.add(drop(g(*p, punaise(col[i])), A[1] + 1.5 + i * 1.2, 0, -80, .8)); s.add(f'<g opacity="0">{appear(A[1] + 3 + i * 1.2)}{etiq(p[0], p[1] - 20, f"satellite {i+1}", col[i])}</g>')
        s.add(f'<g opacity="0">{appear(A[2] + 1 + i * 1.6, A[3])}{etiq(p[0], p[1] + 38, f"{r/25:.1f} cm".replace(".", ","), col[i])}</g>')
        s.add(f'<g opacity="0">{appear(t0, t0 + 2.4 if i < 2 else t0 + 2.4, .1)}<g transform="translate({p[0]} {p[1]})">{tourne(f"<g transform=\"translate({r:.0f} 0)\">" + "<g>" + anim("transform", [(t, -a) for t, a in rot], "animateTransform", "type=\"rotate\"", True) + g(0, 0, crayon(), .8) + "</g></g>", rot)}</g></g>')
    s.etape('Deux arcs', 'Tends la ficelle et trace un arc', 'Le drone est quelque part sur l’arc rouge. Avec le bleu, il reste deux endroits possibles.\nIl manque encore une information.', m='cercle : tous les points à la même distance du centre', p='une mesure, un cercle ; deux mesures, deux points')
    # second point d'intersection
    (x0, y0), (x1, y1) = S[0], S[1]; dx, dy = x1 - x0, y1 - y0; D2 = dx * dx + dy * dy; w = ((Pn[0] - x0) * dx + (Pn[1] - y0) * dy) / D2; f = (x0 + w * dx, y0 + w * dy); P2 = (2 * f[0] - Pn[0], 2 * f[1] - Pn[1])
    assert P2[1] < 32
    s.montre(etiq(200, 350, 'l’autre point possible : plus au nord', '#8a5a00'), 5.6, s.fin)
    s.etape('Trouvé', 'Le troisième arc désigne le drone', 'Les trois arcs se coupent en un seul point : c’est lui.\nEn vrai, il faut un quatrième satellite, car la montre du drone n’est pas exacte et son erreur est une inconnue de plus.', m='4 inconnues (x, y, z, Δt), donc 4 équations', p='Einstein : 38 µs corrigées par jour, sinon plus de 10 km d’erreur')
    s.montre(f'<circle cx="{Pn[0]}" cy="{Pn[1]}" r="20" fill="none" stroke="#ff9d2e" stroke-width="4"><animate attributeName="r" values="16;30;16" dur="1.4s" repeatCount="indefinite"/></circle>' + g(*Pn, drone_haut(13)) + etiq(Pn[0], Pn[1] + 48, 'le drone est ici', '#a2521a', 17), 3.4)
    s.note = 'Dans l’espace, les cercles deviennent des sphères : la méthode s’appelle la trilatération.'
    return s

def c10():
    s = Cons('Trois boussoles et un menteur', [5, 7, 8, 8, 9]); A = s.S
    s.materiel(('petite boussole', boussole(), 3), ('aimant rond', aimant(), 1), ('boîte de carton', g(-40, -26, carton(80, 52)) + '<path d="M-40,-10 H40" stroke="#8f6a38"/>', 1), ('règle', g(-70, -12, regle(300), .47), 1))
    s.etape('Matériel', 'Ce qu’il te faut', 'La boussole est aussi un capteur du drone. On va en piéger une, puis mener l’enquête comme le fait le drone.')
    P = [(100, 190), (270, 190), (440, 190)]
    tromp = [(0, 0), (A[2] + 1.6, 0), (A[2] + 2.4, 95), (A[2] + 3, 58), (A[2] + 3.5, 80), (A[2] + 4, 72), (A[4] + 3.4, 72), (A[4] + 4.2, 14), (A[4] + 4.8, -6), (A[4] + 5.4, 0), (s.T, 0)]
    s.etape('L’accord', 'Aligne les trois boussoles', 'Pose-les à 20 cm l’une de l’autre, loin de tout métal.\nLes trois aiguilles rouges montrent le nord : les capteurs sont d’accord.', p='champ magnétique terrestre : environ 50 µT', m='trois mesures égales : 0°, 0°, 0°')
    s.montre('<rect x="0" y="0" width="640" height="400" fill="#f4ead8"/>' + ''.join(f'<path d="M0,{y} H640" stroke="#e4d3b4" stroke-width="2"/>' for y in range(40, 400, 60)), 0)
    vis = lambda p, body, dt: s.pose(g(*p, body, 1.75), dt, 0, -160, 1)
    for i, p in enumerate(P): vis(p, boussole(tromp if i == 2 else [(0, 14), (A[1] + 1.4 + i * .8, 14), (A[1] + 2.2 + i * .8, -8), (A[1] + 2.8 + i * .8, 0)]), .2 + i * .8)
    s.montre(''.join(etiq(p[0], 120, f'capteur {i+1}', ENC) for i, p in enumerate(P)), 3.4)
    s.etape('Le piège', 'Glisse un aimant sous une boîte', 'Un ami cache l’aimant sous la boîte, près de la troisième boussole.\n!Son aiguille part de travers.\nSi le drone n’avait qu’elle, il filerait du mauvais côté.', p='l’aimant est bien plus fort que la Terre, mais son champ chute en 1/d³', c='fer, cobalt et nickel sont attirés')
    tir = [(0, (150, 0)), (A[2] + .4, (150, 0)), (A[2] + 1.8, (0, 0)), (A[4] + 2, (0, 0)), (A[4] + 3.6, (170, 0)), (s.T, (170, 0))]
    s.add(f'<g opacity="0">{appear(A[2] + .2)}{glisse(f"<g>" + anim("opacity", [(0, 0), (A[4] + 1.2, 0), (A[4] + 1.6, 1)]) + g(577, 200, aimant()) + "</g>", tir)}</g>')
    s.add(f'<g opacity="0">{appear(A[2] + .2)}{glisse(glisse(g(522, 155, carton(110, 80)) + "<path d=\"M522,178 H632\" stroke=\"#8f6a38\"/>" + txt(577, 211, "?", 30, "#6f4c10", 700, "middle"), [(0, (0, 0)), (A[4] + .8, (0, 0)), (A[4] + 1.8, (0, 140)), (s.T, (0, 140))]), [(0, (150, 0)), (A[2] + .4, (150, 0)), (A[2] + 1.8, (0, 0)), (s.T, (0, 0))])}</g>')
    s.etape('Le vote', 'Compare les trois réponses', 'Lis les angles : 0°, 0° et 72°. Range-les dans l’ordre et prends celui du milieu.\nLa moyenne se laisse tromper par le menteur, la médiane non.', m='moyenne = (0 + 0 + 72) ÷ 3 = 24° ; médiane = 0°', p='redondance : plusieurs capteurs pour une seule grandeur')
    s.montre(''.join(etiq(p[0], 95, v, c, 20) for p, v, c in zip(P, ('0°', '0°', '72°'), (PHY, PHY, '#b3261e'))), .6, A[4] + 3.4)
    s.montre('<rect x="60" y="292" width="400" height="86" rx="10" fill="#fff" stroke="#cfc6ee"/>' + txt(80, 326, 'moyenne : 24°', 20, '#b3261e', 700) + txt(80, 358, 'médiane : 0°', 20, '#1f7a4d', 700) + txt(250, 326, 'le drone dévie', 17) + txt(250, 358, 'le drone garde le cap', 17), 3, A[4])
    s.etape('L’enquête', 'Remonte de l’effet à la cause', 'Deux boussoles sur trois sont d’accord : la cause est donc près de la troisième.\nSoulève la boîte, éloigne l’aimant de 20 cm : l’aiguille revient.', m='problème inverse : trouver x quand on connaît f(x)', p='la cause est locale : l’effet diminue vite avec la distance')
    s.note = 'Plusieurs causes peuvent donner la même aiguille de travers. C’est pourquoi le drone croise boussole, GPS et gyroscope avant de décider. Tiens l’aimant loin des cartes bancaires.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
