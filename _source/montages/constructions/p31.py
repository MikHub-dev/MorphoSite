"""Projet 31, envoyer une sonde vers Mars."""
from bib import *
MARS = '#d9663c'
C0 = (300, 205); U = 104; RM = 1.524 * U
P = lambda r, a: (C0[0] + r * math.cos(math.radians(a)), C0[1] - r * math.sin(math.radians(a)))
sonde = rec(18, 14, 'url(#or)', 2, '#8a5d12', relief=False) + rec(16, 8, B_, 1, x=-28, y=-4) + rec(16, 8, B_, 1, x=12, y=-4)
def orbites(e=''): return ''.join(f'<circle cx="{C0[0]}" cy="{C0[1]}" r="{r}" fill="none" stroke="{c}" stroke-width="2" stroke-dasharray="5 6"/>' for r, c in ((U, '#6fa8e8'), (RM, '#e89a7a'))) + g(*C0, soleil(18))
def hohmann(n=60):
    a, e = 1.262, .524 / 2.524; L = []
    for i in range(n + 1):
        M = math.pi * i / n; E_ = M
        for _ in range(20): E_ = M + e * math.sin(E_)
        r = a * (1 - e * math.cos(E_)); v = 2 * math.atan2(math.sqrt(1 + e) * math.sin(E_ / 2), math.sqrt(1 - e) * math.cos(E_ / 2)); L.append(P(r * U, math.degrees(v)))
    return L
def arc(r, a, b, n=40): return [P(r, a + (b - a) * i / n) for i in range(n + 1)]

def c1():
    s = Atelier('Le manège et le panier', nuit() + orbites())
    s.mat('Viser quelqu’un qui tourne, en tournant toi-même.', ('lampe (le Soleil)', ampoule(), 1), ('bille bleue (la Terre)', bille(B_, 13), 1), ('bille rouge (Mars)', bille(MARS, 11), 1), ('assiettes tournantes', rond(34, '#fff', '#b9bfc9') + rond(22, 'none', '#b9bfc9'), 2))
    s.o('t', terre(12), *P(U, 0), 0, None); s.o('m', planete(9, MARS), *P(RM, 0), 0, None); s.etape('Tout tourne', 'Fais tourner les deux billes', 'La Terre file à 30 km/s, Mars à 24 km/s.', p='vitesses autour du Soleil'); s.suit('t', arc(U, 0, 188), .4, 6); s.suit('m', arc(RM, 0, 100), .4, 6)
    s.etape('Tout droit', 'Tire droit sur Mars', 'Raté : le temps du trajet, Mars est partie. Et tu dois d’abord annuler les 30 km/s de la Terre.', p='poussée énorme'); a = P(U, 188); b = P(RM, 100); d = (b[0] - a[0], b[1] - a[1]); s.o('x', rond(5, '#fff'), *a, .3, None); s.va('x', a[0] + d[0] * 1.35, a[1] + d[1] * 1.35, .6, 3.6); s.tr(f'M{a[0]:.0f},{a[1]:.0f} l{d[0]*1.35:.0f},{d[1]*1.35:.0f}', R_, .6, 3.6, 330, 3, '', 6.4); s.suit('m', arc(RM, 100, 160), .4, 4.4); s.mot(500, 60, 'raté !', 4.4, R_, 22, 2.6)
    s.etape('Avec l’élan', 'Pars dans le sens de la Terre', 'Tu profites de sa vitesse, comme quand on saute d’un manège.', p='v = 30 km/s gratuits'); s.f(vec(*P(U, 188), P(U, 188)[0] + 8, P(U, 188)[1] + 74, '#7ce38b', 6), .6); s.mot(80, 330, 'élan', 1.6, V_, 18)
    s.etape('La courbe', 'Laisse la sonde s’éloigner', 'Une courbe qui frôle les deux orbites : peu de carburant.', m='trajectoire tangente'); H = hohmann(); R188 = [(C0[0] + (x - C0[0]) * math.cos(math.radians(-188)) - (y - C0[1]) * math.sin(math.radians(-188)), C0[1] + (x - C0[0]) * math.sin(math.radians(-188)) + (y - C0[1]) * math.cos(math.radians(-188))) for x, y in H]; s.tr('M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in R188), '#7ce38b', .5, 4.5, 460, 4)
    s.note = 'Comme au foot : on n’envoie pas le ballon là où est le joueur, mais là où il sera.'
    return s

def c2():
    s = Atelier('Les quatre perles', nuit())
    s.mat('Quatre anneaux de fil de fer, quatre perles. Chacune à sa vitesse.', ('anneaux en fil de fer', rond(36, 'none', '#7d828a', w=3) + rond(22, 'none', '#7d828a', w=3), 4), ('perles', bille(B_, 9), 4), ('petite lampe', ampoule(True, 18), 1), ('chronomètre', chrono('1 an'), 1))
    cx, cy = 190, 200; PL = [('Mercure', .387, '#c5c9ce'), ('Vénus', .723, '#ecd08a'), ('Terre', 1, B_), ('Mars', 1.524, MARS)]; u = 112
    s.f(g(cx, cy, soleil(13)) + ''.join(f'<circle cx="{cx}" cy="{cy}" r="{a*u:.0f}" fill="none" stroke="#6f7bb0" stroke-width="2"/>' for _, a, _ in PL), 0)
    s.etape('Les anneaux', 'Enfile une perle par anneau', 'Du plus petit au plus grand.', m='a = distance moyenne au Soleil'); [s.o(f'p{i}', rond(9, c, '#fff'), cx + a * u, cy, .4 + i * .4) for i, (n, a, c) in enumerate(PL)]
    s.etape('Un an', 'Laisse passer un an', 'La Terre fait un tour. Mercure en fait quatre, Mars à peine un demi.', m='T = a^1,5', d=8); [s.suit(f'p{i}', [(cx + a * u * math.cos(2 * math.pi * k_ / 90 / a ** 1.5), cy - a * u * math.sin(2 * math.pi * k_ / 90 / a ** 1.5)) for k_ in range(91)], .4, 7) for i, (n, a, c) in enumerate(PL)]
    s.etape('Le tableau', 'Note la taille et l’année', 'Plus l’anneau est grand, plus l’année est longue.', m='Mars : 1,524^1,5 ≈ 1,88 an'); [s.f(T(410, 70 + i * 34, n, 16, c, a='start') + T(560, 70 + i * 34, f'{a}  ·  {a**1.5:.2f} an'.replace('.', ','), 16, '#fff'), .4 + i * .6) for i, (n, a, c) in enumerate(PL)]
    s.etape('Le secret', 'Compare a³ et T²', 'a × a × a, puis T × T. Pour Mars : 3,54 et 3,54. Le même nombre, à chaque planète !', m='T² = a³'); s.o('a', rec(34, 106, MARS, 3) + T(0, -62, '3,54', 17, '#fff'), 460, 300, .5, (0, 60)); s.o('b', rec(34, 106, C_, 3) + T(0, -62, '3,54', 17, '#fff'), 560, 300, 1.2, (0, 60)); s.f(T(460, 376, 'a³', 19, '#fff') + T(560, 376, 'T²', 19, '#fff') + T(510, 312, '=', 34, '#fff'), 1.8)
    s.note = 'Kepler a trouvé cette règle en 1618, après des années de calculs à la main.'
    return s

def c3():
    s = Atelier('L’ellipse du jardinier', bois())
    s.mat('Deux clous, une boucle de ficelle, un crayon : l’ellipse se dessine toute seule.', ('clou', punaise(), 2), ('boucle de ficelle', ficelle(), 1), ('crayon', crayon(), 1), ('compas', compas(), 1))
    a, c = 1.262 * U, .262 * U; b = math.sqrt(a * a - c * c); X0 = C0[0] - c; E_ = lambda t: (X0 + a * math.cos(math.radians(t)), C0[1] - b * math.sin(math.radians(t)))
    s.etape('Deux cercles', 'Trace les orbites au compas', 'Petite pour la Terre, grande pour Mars.', m='rayons 1 et 1,524'); s.tr(f'M{C0[0]+U},{C0[1]} a{U},{U} 0 1 0 {-2*U},0 a{U},{U} 0 1 0 {2*U},0', B_, .4, 2, 660, 4); s.tr(f'M{C0[0]+RM},{C0[1]} a{RM},{RM} 0 1 0 {-2*RM},0 a{RM},{RM} 0 1 0 {2*RM},0', MARS, 2, 2.4, 1000, 4)
    s.etape('Deux clous', 'Plante-les, passe la ficelle', 'Le premier clou, c’est le Soleil. L’autre ne porte rien.', m='foyers de l’ellipse'); s.o('s', soleil(13), *C0, .4); s.o('n', punaise(), C0[0] - 2 * c, C0[1], 1); s.mot(C0[0] + 4, C0[1] + 42, 'Soleil', 1.2, O_, 15)
    TE = [i * 180 / 40 for i in range(41)]
    s.etape('Le tracé', 'Tends la ficelle et tourne', 'Le crayon touche l’orbite de la Terre au départ, celle de Mars à l’arrivée.', m='d₁ + d₂ = constante'); L = [E_(t) for t in TE]; t0 = s.t; dd = lambda p: f'M{C0[0]},{C0[1]} L{p[0]:.0f},{p[1]:.0f} L{C0[0]-2*c:.0f},{C0[1]}'
    s.libre(lambda t: f'<path d="{dd(L[0])}" fill="none" stroke="#b98d58" stroke-width="3" opacity="0">{appear(t + .3)}{anim("d", [(t + .6 + i * .1, dd(p)) for i, p in enumerate(L)])}</path>'); s.o('k', rond(6, ENC), *L[0], .3, None); s.suit('k', L, .6, 4); s.tr('M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in L), V_, .6, 4, 440, 5)
    s.etape('Deux poussées', 'Allume le moteur deux fois', 'Une au départ, une à l’arrivée. Entre les deux : silence.', p='Δv₁ ≈ 2,9 km/s, Δv₂ ≈ 2,6 km/s'); s.f(vec(C0[0] + U, C0[1], C0[0] + U, C0[1] - 62, R_, 6) + etiq(C0[0] + U + 100, C0[1] - 26, 'poussée 1', R_, 16), .5); s.f(vec(C0[0] - RM, C0[1], C0[0] - RM, C0[1] + 58, R_, 6) + etiq(C0[0] - RM - 66, C0[1] + 34, 'poussée 2', R_, 16), 2)
    s.note = 'Walter Hohmann, un architecte allemand, a publié cette idée en 1925.'
    return s

def c4():
    s = Atelier('Le bâton coupé en deux', '<rect width="640" height="400" fill="#f7f3ea"/>')
    s.mat('La longueur de l’ellipse, c’est la distance de la Terre plus celle de Mars.', ('baguette bleue', rec(60, 14, B_, 3), 1), ('baguette rouge', rec(90, 14, MARS, 3), 1), ('scie', pol('M-40,-8 H20 V8 H-40Z', 'url(#metal)') + rec(28, 24, 'url(#bois)', 6, x=18, y=-12), 1))
    u = 200; x0 = 320 - 1.262 * u
    s.etape('La Terre', 'Pose la baguette bleue', 'Du Soleil à la Terre : 1 unité, 150 millions de kilomètres.', m='1 UA'); s.o('a', rec(u, 34, B_, 4) + T(0, 7, '1', 20, '#fff'), x0 + u / 2, 190, .4, (0, -80)); s.o('t', terre(17), x0, 130, .8); s.o('s', soleil(16), x0 + u, 120, 1.2)
    s.etape('Mars', 'Pose la rouge au bout', 'Du Soleil à Mars, de l’autre côté : 1,524.', m='1,524 UA'); s.o('b', rec(1.524 * u, 34, MARS, 4) + T(0, 7, '1,524', 20, '#fff'), x0 + u * 1.762, 190, .4, (0, -80)); s.o('m', planete(14, MARS), x0 + 2.524 * u, 130, .9)
    s.etape('La somme', 'Mesure le tout', 'C’est la longueur totale de l’ellipse.', m='1 + 1,524 = 2,524'); s.f(lig(f'M{x0},250 H{x0+2.524*u:.0f} M{x0},238 V262 M{x0+2.524*u:.0f},238 V262', ENC, 3) + etiq(320, 250, '2,524', ENC, 20), .5)
    s.etape('La moitié', 'Coupe au milieu', 'Chaque moitié mesure 1,262 : c’est le demi-grand axe.', m='a = 2,524 ÷ 2 = 1,262 UA'); s.o('c', '<g transform="rotate(-90)">' + pol('M-70,-9 H30 V9 H-70Z', 'url(#metal)') + rec(40, 34, 'url(#bois)', 8, x=28, y=-17) + '</g>', 320, 120, .4, (0, -60)); s.f(lig('M320,165 V220', '#fff', 5), 2); [s.f(rec(1.262 * u - 6, 30, V_, 4, x=x, y=300, relief=False) + T(x + .631 * u, 322, '1,262', 19, '#fff'), 2.4) for x in (x0, 323)]
    s.note = '1,262 × 150 ≈ 189 millions de kilomètres.'
    return s

def c5():
    s = Atelier('Le calendrier du voyage', nuit() + orbites())
    s.mat('Coche les jours pendant que la sonde avance.', ('calendrier', feuille(90, 90) + rec(90, 20, R_, 3, y=-45, relief=False) + ''.join(rec(9, 9, '#dfe3ea', 1, x=-38 + (i % 6) * 13, y=-16 + i // 6 * 14, relief=False) for i in range(24)), 9), ('calculatrice', rec(56, 80, '#2b2e35', 6) + rec(44, 18, '#cfe8c9', 2, y=-32) + ''.join(rec(9, 9, '#99a', 1, x=-22 + (i % 4) * 12, y=-6 + i // 4 * 13, relief=False) for i in range(12)), 1), ('petite sonde', g(0, 0, sonde, 1.6), 1))
    lead = 180 - 360 * 259 / 687; s.o('t', terre(12), *P(U, 0), 0, None); s.o('m', planete(9, MARS), *P(RM, lead), 0, None)
    s.etape('Le tour complet', 'Applique la règle de Kepler', 'Pour une taille de 1,262, un tour prend 1,418 an.', m='1,262^1,5 ≈ 1,418 an'); s.lit(552, 60, [(.4, '1,262'), (2, '1,418 an')], 22, J_)
    s.etape('La moitié', 'Garde un demi-tour', 'On ne revient pas : 0,709 an.', m='1,418 ÷ 2 = 0,709 an'); s.lit(552, 100, [(.6, '0,709 an')], 22, '#7ce38b')
    s.etape('Partir au bon moment', 'Place Mars un peu en avance', 'Elle doit avoir 44° d’avance. Cela n’arrive que tous les 26 mois.', m='180° − 360° × 259 ÷ 687 ≈ 44°'); s.f(lig(f'M{C0[0]},{C0[1]} L{P(RM, 0)[0]:.0f},{C0[1]} M{C0[0]},{C0[1]} L{P(RM, lead)[0]:.0f},{P(RM, lead)[1]:.0f}', J_, 3) + etiq(P(62, 22)[0] + 14, P(62, 22)[1], '44°', O_, 16), .5, 6.6)
    s.etape('259 jours', 'Lance et coche les jours', 'Départ de la Terre, 8 mois et demi plus tard : rendez-vous avec Mars.', m='0,709 × 365,25 ≈ 259 jours', d=8.5); H = hohmann(); s.o('s', sonde, *H[0], .2, None); s.suit('s', H, .6, 6.6); s.tr('M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in H), '#7ce38b', .6, 6.6, 460, 3); s.suit('m', arc(RM, lead, 180), .6, 6.6); s.suit('t', arc(U, 0, 360 * 259 / 365.25), .6, 6.6); s.lit(552, 340, [(.6 + i * 6.6 / 7, f'jour {37*i}') for i in range(8)], 22, '#fff')
    s.note = 'Rater la fenêtre de départ, c’est attendre plus de deux ans la suivante.'
    return s

def c6():
    s = Atelier('Le curseur pressé ou économe', '')
    s.mat('Un seul curseur, deux jauges : quand l’une descend, l’autre monte.', ('réglette', rec(110, 12, 'url(#bois)', 5, '#9a7338', relief=False) + rond(12, R_), 1), ('réservoir', bocal(rec(56, 40, O_, 3, y=0, relief=False), 70, 84), 1), ('sablier', sablier(), 1))
    s.f(rec(420, 14, 'url(#bois)', 7, '#9a7338', 110, 333, relief=False) + T(110, 378, '5 mois', 16) + T(420, 378, '8,5 mois', 16), 0)
    def jauge(x, V, col, nom):
        s.f(rec(90, 200, '#eef0f4', 8, '#9aa0a8', x, 60, relief=False) + T(x + 45, 48, nom, 18, col), .1)
        s.libre(lambda t: f'<g opacity="0">{appear(5)}<rect x="{x+6}" width="78" rx="4" fill="{col}">' + anim('y', [(tt, f'{254-h:.0f}') for tt, h in V()]) + anim('height', [(tt, f'{h:.0f}') for tt, h in V()]) + '</rect></g>')
    TT = {}
    jauge(150, lambda: [(0, 70), (TT[2] + 1, 70), (TT[2] + 2.5, 175), (TT[3] + 1, 175), (TT[3] + 2.5, 100)], O_, 'carburant'); jauge(400, lambda: [(0, 175), (TT[2] + 1, 175), (TT[2] + 2.5, 90), (TT[3] + 1, 90), (TT[3] + 2.5, 143)], B_, 'durée')
    s.o('c', rond(19, R_), 420, 340, 0, None)
    s.etape('Économe', 'Pose le curseur sur 8,5 mois', 'Le trajet de Hohmann : le moins de carburant possible.', m='carburant minimal')
    s.etape('Pressé', 'Glisse vers 5 mois', 'Tu arrives vite, mais le réservoir devient énorme. Et il faut aussi freiner plus fort.', p='durée ↓ ⟺ carburant ↑'); TT[2] = s.t; s.va('c', 130, 340, 1, 1.5)
    s.etape('Le bon choix', 'Reviens vers 7 mois', 'Un peu plus de carburant, un mois et demi de rayonnements en moins.', m='compromis entre deux objectifs'); TT[3] = s.t; s.va('c', 295, 340, 1, 1.5); s.mot(295, 382, '7 mois', 2.6, V_, 16)
    s.etape('Pourquoi 7', 'Regarde qui voyage', 'Pour un robot, on économise. Pour un équipage, chaque semaine en moins compte.', m='aucun choix n’est parfait'); s.o('r', robot(), 70, 180, .4, e=.8); s.o('p', perso(O_), 570, 180, 1, e=1.1)
    s.note = 'Perseverance est partie en juillet 2020 et s’est posée en février 2021 : un peu moins de 7 mois. Les niveaux des jauges sont indicatifs.'
    return s

def c7():
    s = Atelier('Le tapis roulant', '<rect width="640" height="400" fill="#eef3fb"/>')
    s.mat('Tu marches sur un tapis. À quelle vitesse vas-tu ? Cela dépend de qui regarde.', ('tapis roulant', rec(110, 18, '#444', 9) + ''.join(rond(6, '#99a', x=x) for x in (-44, 0, 44)), 1), ('figurine qui marche', g(0, -5, perso(O_), .8), 1), ('figurine immobile', g(0, -5, perso(B_), .8), 2), ('flèches en papier', vec(-40, 0, 40, 0, V_, 6), 3))
    s.f(rec(560, 26, '#3b4048', 13, x=40, y=220) + ''.join(rond(8, '#9aa0a8', x=x, y=233) for x in range(62, 600, 48)), 0)
    s.etape('Sur le tapis', 'Marche', 'Pour ton voisin de tapis, tu avances doucement : 2,9.', p='v (vue de la Terre) = 2,9 km/s'); s.o('v', perso(V_) + T(0, -46, 'Terre', 16), 90, 172, .2); s.o('m', perso(O_) + T(0, -46, 'sonde', 16), 150, 172, .5); s.va('m', 230, 172, 1.4, 4); s.f(vec(170, 80, 206, 80, O_, 6) + T(240, 87, '2,9', 18, O_, a='start'), 1.4, 6.8)
    s.etape('Le tapis bouge', 'Mets le tapis en marche', 'La Terre emporte tout à 29,8 km/s.', p='v (Terre / Soleil) = 29,8 km/s'); s.va('v', 330, 172, .6, 4.6); s.va('m', 470, 172, .6, 4.6); s.f(vec(170, 50, 520, 50, B_, 6) + T(345, 38, '29,8', 18, B_), .6)
    s.etape('Au sol', 'Demande au Soleil', 'Il voit les deux vitesses s’ajouter : 32,7 km/s.', p='29,8 + 2,9 = 32,7 km/s'); s.o('s', soleil(24), 90, 330, .4); s.f(vec(170, 90, 520, 90, B_, 6) + vec(524, 90, 560, 90, O_, 6) + etiq(365, 90, '32,7', C_, 20), 1.2)
    s.etape('Trois regards', 'Change d’observateur en route', 'Départ : la Terre. Voyage : le Soleil. Arrivée : Mars. Une seule trajectoire.', m='v/Soleil = v/planète + v planète/Soleil'); [s.o(f'o{i}', c, x, 336, .4 + i * .9) for i, (c, x) in enumerate(((terre(22), 250), (soleil(18), 400), (planete(20, MARS), 550)))]; s.f(vec(285, 336, 362, 336, G_, 4) + vec(436, 336, 516, 336, G_, 4), 2.6)
    s.note = 'Dans un train, ton café est immobile. Vu du quai, il fonce à 300 km/h.'
    return s

def c8():
    s = Atelier('La balle contre le train', '<rect width="640" height="400" fill="#dcecf9"/><path d="M0,300 H640 V400 H0Z" fill="#b9c99a"/><path d="M0,300 H640 M0,312 H640" stroke="#6b7179" stroke-width="5"/>')
    s.mat('Une balle rebondit sur un train qui arrive : elle repart bien plus vite.', ('petit train', rec(90, 40, B_, 6) + rec(24, 18, '#d8ecfa', 3, x=-36, y=-12) + ''.join(rond(8, '#333', x=x, y=24) for x in (-28, 0, 28)), 1), ('balle rebondissante', bille(O_, 13), 1), ('flèches en papier', vec(-40, 0, 40, 0, R_, 6), 2))
    tr_ = rec(190, 90, B_, 14) + rec(46, 34, '#d8ecfa', 6, x=-82, y=-30) + ''.join(rond(15, '#333', '#999', x, 50) for x in (-62, 0, 62)) + T(20, 10, 'Jupiter', 22, '#fff')
    s.etape('L’approche', 'Lance la balle vers le train', 'Balle : 10. Train : 50, dans l’autre sens.', p='vitesses vues du quai'); s.o('t', tr_, 530, 232, .2, None); s.o('b', bille(O_, 14), 70, 232, .4); s.va('b', 160, 232, 1, 4.5); s.va('t', 480, 232, 1, 4.5); s.f(vec(70, 150, 120, 150, O_, 6) + T(95, 136, '10', 18, O_) + vec(560, 150, 380, 150, B_, 6) + T(470, 136, '50', 18, B_), 1, 6.8)
    s.etape('Vue du train', 'Monte dans la locomotive', 'Tu vois la balle arriver à 60… et repartir à 60. Rien gagné.', p='10 + 50 = 60 avant, 60 après'); s.va('b', 268, 232, .5, 1.8); s.va('t', 378, 232, .5, 1.8); s.o('f', fiche('vu du train :\n60 puis 60', 180, 66, '#fff', 20, B_), 490, 90, .6)
    s.etape('Vue du quai', 'Redescends sur le quai', 'Elle repart à 60 + 50 = 110. Onze fois plus vite !', p='60 + 50 = 110'); s.va('b', 40, 232, .4, 1); s.va('t', 330, 232, .4, 1); s.f(vec(300, 150, 40, 150, R_, 7) + T(170, 136, '110', 22, R_), 1.2); s.o('q', fiche('vu du quai :\n10 puis 110', 180, 66, '#fff', 20, R_), 170, 66, 1.6)
    s.etape('En vrai', 'Remplace le choc par la gravité', 'La sonde ne touche rien : la planète l’attire, la dévie et la relance.', p='|v/planète| identique ; v/Soleil augmente'); s.tr('M640,372 C520,366 440,350 420,334 C396,316 420,318 640,322', C_, .5, 3.4, 600, 4); s.o('j', planete(16, '#d9b48a'), 456, 343, .3)
    s.note = 'Le train perd un tout petit peu de vitesse. Jupiter aussi : infiniment peu.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
