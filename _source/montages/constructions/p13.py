"""Projet 13, régler un thermostat."""
from bib import *
Tc = lambda t: 25 - 10 * math.exp(-.05 * t)

def c1():
    s = Atelier('Le thermostat humain', '<rect width="640" height="400" fill="#f6efe4"/><path d="M0,330 H640 V400 H0Z" fill="#d9c3a0"/>')
    s.mat('L’un lit, l’autre décide, le dernier agit. À trois, vous êtes un thermostat.', ('camarade « capteur »', g(0, -5, perso(B_), .8), 1), ('camarade « cerveau »', g(0, -5, perso(C_), .8), 1), ('camarade « interrupteur »', g(0, -5, perso(O_), .8), 1), ('thermomètre', g(0, 40, thermo(.4, 100), .8), 1), ('carte « consigne 20 °C »', fiche('20 °C', 70, 36), 1))
    P = [(130, 260), (320, 260), (510, 260)]
    s.etape('Les rôles', 'Placez-vous en ligne', 'Le capteur lit. Le cerveau compare. L’interrupteur agit.', p='chaîne d’information, chaîne d’énergie')
    for i, (p, n, c) in enumerate(zip(P, ('capteur', 'cerveau', 'interrupteur'), (B_, C_, O_))): s.o(f'p{i}', perso(c, nom=n), *p, .3 + i * .6, e=1.3)
    s.o('t', thermo(.45, 100), 60, 330, 1.8); s.o('r', ''.join(rec(14, 80, W_, 5, '#8b9098', x=-42 + i * 18, y=-40) for i in range(5)), 590, 285, 2.2)
    s.etape('Le froid', 'Le capteur annonce 18 °C', 'Le cerveau compare à 20 : il manque 2 °C. Il dit : « Allume ! »', m='écart = 20 − 18 = +2'); s.o('m', fiche('18 °C', 70, 34), 130, 180, .3); s.va('m', 320, 180, 1.2, 1); s.mot(320, 110, 'écart : +2', 2.4, C_, 19, 6.6); s.o('o', fiche('Allume !', 90, 34, '#fdecec', 17, R_), 320, 180, 3.2); s.off('m', dt=3); s.va('o', 510, 180, 4, 1); s.o('ch', rec(98, 84, R_, 6, 'none', op=.45, relief=False), 590, 285, 5.2, None)
    s.etape('Le chaud', 'Le capteur annonce 21 °C', 'Cette fois, c’est trop : « Éteins ! »', m='écart = 20 − 21 = −1'); s.off('o', dt=.1); s.o('m2', fiche('21 °C', 70, 34), 130, 180, .3); s.va('m2', 320, 180, 1.2, 1); s.off('m2', dt=3); s.mot(320, 110, 'écart : −1', 2.4, C_, 19); s.o('o2', fiche('Éteins !', 90, 34, '#e8f2fd', 17, B_), 320, 180, 3.2); s.va('o2', 510, 180, 4, 1); s.off('ch', dt=5.2)
    s.etape('La boucle', 'Recommencez sans fin', 'Le radiateur change la température, que le capteur relit. La fin de la chaîne revient au début.', m='rétroaction négative : on corrige contre l’écart'); s.tr('M580,350 C540,392 120,392 70,352', V_, .5, 2.6, 640, 6); s.mot(320, 376, 'la chaleur revient au capteur', 2.6, V_, 17)
    s.note = 'Ton corps fait pareil pour rester à 37 °C : il frissonne ou il transpire.'
    return s

def c2():
    s = Atelier('La canette qui se réchauffe', table())
    s.mat('Une canette sortie du frigo suit la même courbe que ta pièce.', ('canette froide', rec(44, 76, B_, 6) + rec(34, 6, G_, 2, y=-40), 1), ('thermomètre', g(0, 40, thermo(.3, 100), .8), 1), ('minuteur', chrono(), 1), ('papier quadrillé', feuille(80, 84, True), 1))
    X, Y = lambda t: 250 + t * 5.6, lambda T_: 330 - (T_ - 14) * 25
    s.etape('Le départ', 'Pose la canette à 15 °C', 'La pièce, elle, est à 25 °C. L’écart est de 10 °C.', m='T(0) = 15 et T finale = 25'); s.o('c', rec(80, 140, B_, 10) + rec(62, 10, G_, 3, y=-74), 110, 230, .3); niv = [(0, .08), (s.t, .08)]; s.f(rec(400, 330, '#fff', 6, '#ddd6f3', 226, 14, relief=False) + axes(250, 330, 360, 290, 'minutes', 'température') + lig(f'M250,{Y(25)} H600', R_, 2.5, 'stroke-dasharray="8 6"') + T(560, Y(25) - 8, '25 °C', 15, R_), .4)
    s.libre(lambda t: f'<g opacity="0">{appear(t + 1)}{g(190, 296, thermo(0, 210) + mercure(niv, 210))}</g>')
    def pt(L, dt, p):
        for i, t_ in enumerate(L): s.o(f'q{t_}', rond(7, O_, '#fff'), X(t_), Y(Tc(t_)), dt + i * p, (0, -20)); niv.append((s.t + dt + i * p, .08 + (Tc(t_) - 15) * .08))
    s.etape('Vite', 'Relève les premières minutes', 'Presque 4 °C gagnés en dix minutes : l’écart est grand, la chaleur se précipite.', m='T′ = 0,05 × (25 − T)', p='flux proportionnel à l’écart'); pt([0, 5, 10], .5, 1.6)
    s.etape('Lentement', 'Continue', 'Entre 40 et 50 minutes : moins de 1 °C gagné. Plus l’écart est petit, plus c’est lent.', m='T′ ⟶ 0'); pt([20, 30, 40, 50, 60], .4, 1.1)
    s.etape('La courbe', 'Relie les points', 'Une exponentielle qui se couche sous la ligne rouge, sans jamais la toucher.', m='T(t) = 25 − 10 e^(−0,05 t)'); s.tr('M' + ' L'.join(f'{X(t):.0f},{Y(Tc(t)):.0f}' for t in range(0, 61, 2)), C_, .4, 3, 520, 5)
    s.note = 'Loi de refroidissement de Newton : elle marche aussi pour un chocolat chaud, dans l’autre sens.'
    return s

def c3():
    s = Atelier('Le portrait-robot d’une courbe', '<rect width="640" height="400" fill="#f7faf1"/>')
    s.mat('L’énigme ne cache pas un nombre, mais une courbe entière. Il faut suivre les flèches.', ('petite flèche en carton', vec(-34, 0, 34, 0, B_, 7), 60), ('grande feuille quadrillée', feuille(86, 80, True), 1), ('bouchon qui flotte', rec(30, 24, '#c9955a', 5), 1))
    X, Y = lambda t: 60 + t * 9, lambda T_: 350 - (T_ - 10) * 20
    s.etape('Les pentes', 'Pose une flèche partout', 'L’équation ne donne pas la température, mais la pente, en chaque point.', m='T′ = 0,05 × (25 − T) : champ de pentes', d=8); s.f(axes(60, 350, 560, 330, 'minutes', 'température'), .1)
    k_ = 0
    for i, t in enumerate(range(3, 60, 6)):
        for T_ in (11, 13.5, 16, 18.5, 21, 23.5, 26): a = math.atan(.05 * (25 - T_) * 20 / 9); u, v = 15 * math.cos(a), 15 * math.sin(a); s.f(vec(round(X(t) - u), round(Y(T_) + v), round(X(t) + u), round(Y(T_) - v), '#8fb3dd', 2.5), .4 + i * .5)
    s.etape('Le départ', 'Lâche le bouchon à 15 °C', 'Comme dans une rivière, il ne peut suivre que les flèches.', m='condition initiale T(0) = 15'); s.o('b', rond(9, O_, '#fff'), X(0), Y(15), .5); s.suit('b', [(X(t), Y(Tc(t))) for t in range(1, 61)], 1.2, 5)
    s.tr('M' + ' L'.join(f'{X(t)},{Y(Tc(t)):.0f}' for t in range(0, 61, 2)), O_, 1.2, 5, 680, 5)
    s.etape('Un autre départ', 'Lâche-le à 11 °C', 'Autre départ, autre courbe. Mais les deux finissent ensemble.', m='une solution par condition initiale'); g2 = lambda t: 25 - 14 * math.exp(-.05 * t); s.tr('M' + ' L'.join(f'{X(t)},{Y(g2(t)):.0f}' for t in range(0, 61, 2)), V_, .6, 4, 720, 5)
    s.etape('L’inconnue', 'Entoure la réponse', 'La réponse n’est pas « 20 ». C’est toute cette ligne orange, une infinité de nombres d’un coup.', m='inconnue : la fonction t ↦ T(t)'); s.o('f', fiche('inconnue :\nune courbe entière', 190, 62, '#fdf0e2', 19, O_), 480, 290, .6)
    s.note = 'Équation ordinaire : x + 3 = 5. Équation différentielle : quelle courbe a cette pente ?'
    return s

def c4():
    s = Atelier('Le tunnel de Laplace', '')
    s.mat('Entre avec un problème difficile, change de langue, ressors avec un problème facile.', ('tunnel en carton', tube(90, 50, '#e0c08a'), 1), ('carte « dériver »', fiche('f ′', 70, 40), 2), ('carte « multiplier par s »', fiche('× s', 70, 40), 2), ('papier calque', rec(80, 60, '#e8eef6', 2, '#a5b4c8', op=.6, relief=False), 1))
    s.etape('Les deux mondes', 'Sépare la table en deux', 'À gauche, le monde du temps, avec ses courbes. À droite, le monde de s, avec ses fractions.', m='t ⟷ s'); s.f(rec(230, 330, '#e8f2fd', 12, 'none', 14, 40, relief=False) + rec(230, 330, '#fdf0e2', 12, 'none', 396, 40, relief=False) + T(129, 72, 'monde du temps t', 17, B_) + T(511, 72, 'monde de s', 17, O_), .2); s.o('tu', tube(110, 90, '#cbb6f2') + T(0, 6, 'Laplace', 17, C_), 320, 205, 1)
    def passe(n, a, b, y, dt): s.o(n + 'a', fiche(a, 150, 44, size=18), 129, y, dt); s.va(n + 'a', 320, 205, dt + 1, 1); s.off(n + 'a', dt=dt + 1.8); s.f(g(129, y, fiche(a, 150, 44, '#fffdf2', 18), 1), dt + 2.2); s.o(n + 'b', fiche(b, 190, 44, '#fff', 18, O_), 511, y, dt + 2.4, (-190, 205 - y))
    s.etape('Une constante', 'Fais passer « 25 »', 'Elle ressort en 25 divisé par s.', m='L{c} = c ÷ s'); passe('a', '25', '25 ÷ s', 120, .4)
    s.etape('Une exponentielle', 'Fais passer la courbe qui décroît', 'Une courbe compliquée devient une toute petite fraction.', m='L{e⁻ᵏᵗ} = 1 ÷ (s + k)'); passe('b', 'e⁻ᵏᵗ', '1 ÷ (s + k)', 190, .4)
    s.etape('Le miracle', 'Fais passer la dérivée', 'Dériver devient multiplier par s. Le calcul infinitésimal devient de l’algèbre de collège !', m='L{f′} = s F(s) − f(0)'); passe('c', 'f ′ (dériver)', 's × F − f(0)', 290, .4)
    s.note = 'Même idée que les logarithmes : ils transforment une multiplication en addition.'
    return s

def c5():
    s = Atelier('Les fractions en briques', bois())
    s.mat('Une grosse fraction se démonte en deux briques toutes simples.', ('grande brique', lego(4, C_, 20, 28), 1), ('brique « 25 sur s »', lego(2, B_, 20, 28), 1), ('brique « 10 sur s + k »', lego(2, O_, 20, 28), 1), ('table de retour', feuille(80, 70), 1))
    s.etape('L’équation', 'Écris-la en langage s', 's T − 15 + k T = 25 k ÷ s. Plus aucune dérivée.', m='premier degré en T'); s.o('e', fiche('s T − 15 + k T = 25k ÷ s', 330, 50, size=23), 320, 60, .4)
    s.etape('Isole T', 'Comme au collège', 'Regroupe les T, puis divise par (s + k).', m='(s + k) T = 15 + 25k ÷ s'); s.o('t', fiche('T = 15 ÷ (s + k) + 25k ÷ (s (s + k))', 440, 50, '#efeafc', 21, C_), 320, 130, .6)
    s.etape('Démonte', 'Coupe la grosse fraction', '25k ÷ (s(s + k)) = 25 ÷ s − 25 ÷ (s + k). Puis 15 − 25 = −10.', m='décomposition en éléments simples'); s.o('l1', rec(200, 60, B_, 6) + T(0, 8, '25 ÷ s', 24, '#fff'), 200, 230, .5); s.f(T(320, 240, '−', 34), 1.6); s.o('l2', rec(200, 60, O_, 6) + T(0, 8, '10 ÷ (s + k)', 22, '#fff'), 440, 230, 1.4)
    s.etape('Le retour', 'Lis la table à l’envers', 'Chaque brique a sa traduction en temps. Recolle : la courbe est trouvée.', m='T(t) = 25 − 10 e⁻ᵏᵗ'); s.f(vec(200, 266, 200, 306, V_, 6) + vec(440, 266, 440, 306, V_, 6), .4); s.o('r1', fiche('25', 90, 46, '#e9f7ee', 24, V_), 200, 338, 1.2); s.f(T(320, 348, '−', 34), 2.2); s.o('r2', fiche('10 e⁻ᵏᵗ', 150, 46, '#e9f7ee', 24, V_), 440, 338, 2)
    s.note = 'Vérifie : à t = 0, on trouve 25 − 10 = 15 °C. C’est bien le départ.'
    return s

def c6():
    s = Atelier('Le papier plié en deux', table())
    s.mat('L’écart fond de moitié à chaque pliage. Combien de temps dure un pliage ?', ('bande de papier de 10 cm', rec(110, 24, '#f2a13c', 1, relief=False), 1), ('règle', g(-70, -12, regle(300), .47), 1), ('minuteur', chrono(), 1))
    s.etape('L’écart', 'Coupe une bande de 10 cm', '1 cm pour 1 °C d’écart : la pièce est à 15, le radiateur mène à 25.', m='écart(0) = 10'); w = 400
    s.o('c', rec(200, 60, O_, 2, '#7d4a10', x=0, y=-30, relief=False), 60, 130, .4, (0, -40)); s.o('d', rec(200, 60, '#f6bd72', 2, '#7d4a10', x=0, y=-30, relief=False), 260, 130, .4, (0, -40)); s.f(g(60, 180, regle(400)), 1); s.lit(545, 140, [(1, '15 °C')], 30, R_)
    s.etape('Un pli', 'Plie en deux', 'Il reste 5 °C d’écart : la pièce est à 20 °C.', m='10 × e^(−0,05 t) = 5'); s.va('d', 60, 130, .8, 1.4); s.f(rec(140, 50, '#fff', 0, 'none', 480, 110, relief=False), 2.2); s.lit(545, 140, [(2.4, '20 °C')], 30, R_)
    s.etape('La durée', 'Demande au logarithme', 'Quel t donne la moitié ? ln 2 ÷ 0,05 = 13,9 minutes. Un peu moins d’un quart d’heure.', m='t = ln 2 ÷ k ≈ 0,693 ÷ 0,05 ≈ 13,9'); s.o('ch', chrono('13,9', 52), 430, 330, .5); s.o('f', fiche('t = ln 2 ÷ 0,05', 200, 46, '#efeafc', 21, C_), 200, 330, 1.2)
    s.etape('Encore', 'Plie une deuxième fois', 'Encore 13,9 minutes, et l’écart n’est plus que de 2,5 °C : 22,5 °C. Toujours la même durée.', m='demi-vie constante'); s.off('d', dt=.6); s.o('d2', rec(100, 60, '#f6bd72', 2, '#7d4a10', x=0, y=-30, relief=False), 160, 130, .5, None); s.o('c2', rec(100, 60, O_, 2, '#7d4a10', x=0, y=-30, relief=False), 60, 130, .5, None); s.off('c', dt=.6); s.va('d2', 60, 130, 1.4, 1.4); s.f(rec(140, 50, '#fff', 0, 'none', 480, 110, relief=False), 2.8); s.lit(545, 140, [(3, '22,5 °C')], 30, R_)
    s.note = 'La radioactivité suit la même loi : on parle aussi de demi-vie.'
    return s

def c7():
    s = Atelier('Interrupteur contre variateur', '')
    s.mat('Deux façons de viser 20 °C : par à-coups ou en douceur.', ('interrupteur', inter(True), 1), ('variateur', cadran(34, []) + aiguille(24), 1), ('ampoule (le chauffage)', g(0, 0, ampoule(True), .9), 2), ('papier quadrillé', feuille(80, 84, True), 2))
    X = lambda t: 210 + t * 6.6
    def cadre(y, n, c): return rec(420, 160, '#fff', 6, '#ddd6f3', 200, y, relief=False) + lig(f'M205,{y+70} H615', V_, 2.5, 'stroke-dasharray="7 6"') + T(590, y + 62, '20 °C', 14, V_) + T(80, y + 20, n, 17, c)
    L, T_, on = [], 15., True
    for i in range(601):
        L.append((i / 10, T_, on)); T_ += .1 * (.05 * (25 - T_) if on else .05 * (15 - T_)) * 3
        on = False if T_ > 20.5 else True if T_ < 19.5 else on
    Y = lambda v, y: y + 70 - (v - 20) * 14
    s.etape('Tout ou rien', 'Branche l’interrupteur', 'Allumé sous 19,5 °C, éteint au-dessus de 20,5 °C.', m='commande ∈ {0, 1}'); s.f(cadre(20, 'interrupteur', B_), .2); s.o('i', inter(True), 60, 100, .5); s.o('a0', g(0, 0, ampoule(False), .8), 140, 100, .8); s.o('a1', g(0, 0, ampoule(True), .8), 140, 100, .9, None)
    s.etape('La scie', 'Regarde la température', 'Elle monte, dépasse, redescend, repart. Jamais tranquille.', m='oscillation entre 19,5 et 20,5'); s.tr('M' + ' L'.join(f'{X(t):.1f},{min(176, Y(v, 20)):.1f}' for t, v, o in L[::4]), B_, .4, 5.6, 900, 4)
    s.etape('Doser', 'Branche le variateur', 'Beaucoup d’écart, beaucoup de chauffage. Peu d’écart, juste un filet.', m='commande = base + K × écart'); s.f(cadre(210, 'variateur', O_), .2); s.o('v', cadran(38, []), 56, 295, .5); s.o('w', aiguille(28), 56, 295, .6, r=120); s.o('b0', g(0, 0, ampoule(False), .8), 140, 295, .8); s.o('b1', g(0, 0, ampoule(True), .8), 140, 295, 1, None)
    s.etape('La douceur', 'Compare les deux courbes', 'Une montée lisse, puis plus rien ne bouge. C’est ce que fait un pilote automatique.', m='régulateur proportionnel, puis PID'); s.tr('M' + ' L'.join(f'{X(t):.1f},{min(366, Y(20 - 5 * math.exp(-t / 7), 210)):.1f}' for t in range(0, 61)), O_, .4, 4.6, 600, 4); s.rot('w', 0, .6, 3.4); s.off('b1', dt=.8, dur=4, a=.5)
    s.note = 'PID : on corrige selon l’écart (P), son accumulation (I) et sa vitesse (D).'
    return s

def c8():
    s = Atelier('Les deux seaux reliés', table())
    s.mat('Un seul robinet, un seul regard par la fente. Peut-on tout commander ? Tout deviner ?', ('bocal', bocal(), 2), ('tuyau souple', lig('M-46,0 C-20,24 20,-24 46,0', '#7fa9c4', 10), 1), ('cache en carton', rec(70, 60, 'url(#cart)', 3, BR), 1), ('bouteille d’eau', g(0, 45, bouteille(), .6), 1))
    A, B = [], []
    s.etape('Le montage', 'Relie les deux bocaux', 'Deux pièces d’une maison, avec une porte entre elles.', p='vases communicants'); A.append((s.t, 20)); B.append((s.t, 20))
    def eau(L, x, i): return f'<rect x="{x-60}" width="120" fill="#4aa8e0" fill-opacity=".8" height="170">{anim("y", [(t, 310 - v) for t, v in L])}</rect>'
    s.libre(lambda t: f'<g opacity="0">{appear(t + .3)}<clipPath id="vc"><path d="M100,130 h120 v180 h-120Z M400,130 h120 v180 h-120Z"/></clipPath><g clip-path="url(#vc)">{eau(A, 160, 0)}{eau(B, 460, 1)}</g><path d="M100,130 V310 H220 V130 M400,130 V310 H520 V130" fill="none" stroke="#5b6880" stroke-width="5"/><path d="M220,296 H400" stroke="#5b6880" stroke-width="18"/><path d="M216,296 H404" stroke="#4aa8e0" stroke-width="12"/></g>')
    s.etape('Commander', 'Verse seulement à gauche', 'L’eau passe par le tuyau : le bocal de droite monte aussi. Un seul robinet suffit.', m='contrôlable : on atteint tout état voulu'); s.f(lig('M160,30 V290', '#4aa8e0', 10), .5, 3.6); A += [(s.t + .5, 20), (s.t + 3.6, 150), (s.t + 6.5, 115)]; B += [(s.t + .5, 20), (s.t + 3.6, 70), (s.t + 6.5, 115)]
    s.etape('Observer', 'Cache le bocal de droite', 'Regarde seulement celui de gauche : s’il descend, c’est que l’autre est plus bas. Tu devines sans voir.', m='observable : l’état se déduit de la mesure'); A += [(s.t + .5, 115), (s.t + 6, 115)]; B += [(s.t + .5, 115), (s.t + 6, 115)]; s.o('k', rec(150, 200, 'url(#cart)', 4, BR) + T(0, 14, '?', 60, '#5c421a'), 460, 220, .4, (0, -160)); s.o('o', oeil(), 60, 200, 1.6)
    s.etape('Le piège', 'Pince le tuyau', '!Plus de lien : le robinet ne commande plus la droite, et la gauche n’en dit plus rien. Les deux pouvoirs tombent ensemble.', m='observable ⟺ le système dual est contrôlable'); s.f(lig('M296,270 L324,322 M324,270 L296,322', R_, 9), .6)
    s.note = 'C’est pour cela qu’on choisit avec soin où placer les capteurs d’un avion.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
