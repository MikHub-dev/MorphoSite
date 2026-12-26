"""Projet 8, un récepteur GPS."""
from bib import *
satel = lambda e=1: f'<g transform="scale({e})">' + rec(34, 18, B_, 2, x=-56) + rec(34, 18, B_, 2, x=22) + lig('M-22,0 H22', G_, 3) + rec(24, 28, '#e9ebee', 4) + pol('M-8,14 H8 L12,24 H-12Z', J_) + '</g>'

def c1():
    s = Atelier('Les deux cordes dans la cour', '<rect width="640" height="400" fill="#8d9399"/>')
    s.mat('Deux cordes, une craie : trouve où tu es sans boussole.', ('corde', ficelle(), 2), ('craie', rec(50, 14, W_, 4), 1), ('plot', pol('M-16,20 H16 L5,-22 H-5Z', O_), 2), ('mètre', g(-50, -13, regle(100)), 1))
    A, B, L = (190, 200), (390, 200), [(241, 108), (241, 292)]; r1, r2 = math.dist(A, L[0]), math.dist(B, L[0])
    s.etape('Les repères', 'Place l’église et la gare', 'Deux plots dans la cour : 1 grand pas représente 1 km.', m='deux points connus')
    s.o('a', pol('M-24,30 V-4 H24 V30Z', '#f3d9b8') + pol('M-8,-4 V-34 L0,-52 L8,-34 V-4Z', '#c9a27a'), *A, .3); s.o('b', maison('#dfe6ea', B_), *B, 1); s.mot(A[0], 250, 'église', 1.4); s.mot(B[0], 262, 'gare', 2)
    s.etape('Le premier', 'Tourne autour de l’église', 'Tu sais que l’église est à 3 km. Corde de 3 pas, craie au bout : un cercle.', m='d(église, moi) = 3')
    s.tr(f'M{A[0]+r1:.0f},{A[1]} A{r1:.0f},{r1:.0f} 0 1 1 {A[0]+r1:.0f},{A[1]-1}', '#fff', .6, 4, 1000, 4)
    s.etape('Le second', 'Tourne autour de la gare', 'La gare est à 5 km, ta corde est plus longue. Le second cercle coupe le premier.', m='d(gare, moi) = 5')
    s.tr(f'M{B[0]+r2:.0f},{B[1]} A{r2:.0f},{r2:.0f} 0 1 1 {B[0]+r2:.0f},{B[1]-1}', J_, .6, 4, 1300, 4)
    s.etape('Deux réponses', 'Marque les croisements', 'Il n’y a que deux endroits possibles. Un regard autour de toi, et tu sais lequel.', m='intersection de deux cercles : 2 points')
    for i, p in enumerate(L): s.o(f'p{i}', perso([V_, G_][i]), p[0], p[1] - 20, .5 + i, e=.7)
    s.mot(310, 96, 'ici ?', 2, V_, 18); s.mot(310, 300, 'ou là ?', 2.6, R_, 18)
    s.note = 'Le satellite remplace l’église, et la durée du signal remplace la corde.'
    return s

def c2():
    s = Atelier('L’orage au chronomètre', '<rect width="640" height="400" fill="#2a3154"/><path d="M0,330 Q200,300 640,330 V400 H0Z" fill="#26402f"/>')
    ecl = pol('M0,0 L-26,64 H-6 L-24,120 L24,46 H4 L20,0Z', J_)
    s.mat('Un éclair, un tonnerre : tu mesures une distance avec du temps, comme le GPS.', ('chronomètre', chrono(), 1), ('carnet', feuille(60, 76, True), 1), ('orage (à l’abri !)', nuage('#8490a8') + g(0, 10, ecl, .3), 1))
    s.etape('L’éclair', 'Démarre à la lumière', 'La lumière arrive tout de suite. Lance le chronomètre dès l’éclair.', p='lumière : 300 000 km/s')
    s.f(g(500, 90, nuage('#6d7793', 2.4)), .1); s.o('m', maison(), 100, 290, .3); s.f(g(500, 130, ecl), 1.4, .5); s.f(g(500, 130, ecl), 2.2, .3); s.o('c', chrono('', 52), 240, 110, .4)
    s.lit(240, 120, [(1.4, '0 s'), (3, '1 s'), (4.4, '2 s'), (5.8, '3 s')], 28)
    s.etape('Le son', 'Attends le tonnerre', 'Le son se traîne à 340 m/s. Il t’atteint au bout de 6 secondes.', p='son dans l’air : 340 m/s')
    s.f(rec(70, 36, '#eef5ef', 0, 'none', 205, 95, relief=False), 0); s.lit(240, 120, [(0, '4 s'), (1.6, '5 s'), (3.2, '6 s')], 28)
    s.libre(lambda t: ''.join(f'<path d="M{500-r*.8:.0f},{190+r*.2:.0f} q-20,40 0,80" fill="none" stroke="#fff" stroke-width="4" opacity="0">{anim("opacity", [(t + i * .45, 0), (t + i * .45 + .1, .9), (t + i * .45 + .6, 0)])}</path>' for i, r in enumerate(range(20, 440, 60)))); s.mot(100, 250, 'boum', 3.4, R_)
    s.etape('Le calcul', 'Multiplie', '340 m/s pendant 6 s : l’orage est à environ 2 km.', m='d = v × Δt = 340 × 6 = 2 040 m')
    s.f(lig('M140,350 H490', '#fff', 3, 'marker-end="url(#fa)" marker-start="url(#fa)"'), .5); s.mot(315, 356, '2 040 m', 1, B_, 22)
    s.etape('Le satellite', 'Même idée, autre vitesse', 'Le signal du satellite file à 300 000 km/s. En 0,067 s, il parcourt 20 200 km.\nTon téléphone est un chronomètre à éclairs.', m='d = c × Δt = 300 000 × 0,067 ≈ 20 100 km')
    s.o('s', satel(1.2), 330, 230, .5, (0, -80)); s.mot(330, 280, '0,067 s', 1.6, C_, 20)
    s.note = 'Règle des anciens : compte les secondes et divise par 3, tu obtiens les kilomètres.'
    return s

def c3():
    s = Atelier('Les bulles qui se coupent', '<rect width="640" height="400" fill="#e6f2fb"/>')
    bul = lambda r, col: f'<circle r="{r}" fill="{col}" fill-opacity=".22" stroke="{col}" stroke-width="3"/>' + lig(f'M{-r*.6:.0f},{-r*.35:.0f} A{r*.7:.0f},{r*.7:.0f} 0 0 1 {-r*.1:.0f},{-r*.68:.0f}', '#fff', 6)
    s.mat('Souffle des bulles : leur rencontre dessine exactement ce que calcule le récepteur.', ('eau savonneuse', verre(.6), 1), ('paille', tube(100, 10, O_), 1), ('assiette mouillée', '<ellipse rx="48" ry="16" fill="#fff" stroke="#9aa0a8" stroke-width="2"/>', 1), ('bille', bille(R_, 14), 1))
    s.etape('Une bulle', 'Souffle la première', 'Une distance à un satellite : tu es quelque part sur cette bulle, n’importe où.', m='sphère : tous les points à distance r', p='le savon choisit la sphère : surface minimale')
    s.o('a', bul(120, B_), 230, 200, .4, None, e=.1); s.ech('a', 1, .6, 1.8); s.f(''.join(f'<text x="{230+120*math.cos(a):.0f}" y="{206+120*math.sin(a):.0f}" text-anchor="middle" font-size="20" font-weight="700" fill="{R_}">?</text>' for a in (0.3, 1.5, 2.6, 3.8, 5)), 2.8, 3.6)
    s.etape('Deux bulles', 'Colle la seconde', 'Elles se coupent selon un cercle. Regarde l’anneau à la jonction : tu es dessus.', m='sphère ∩ sphère = cercle')
    s.o('b', bul(100, V_), 380, 200, .4, (200, 0)); s.f(f'<ellipse cx="319" cy="200" rx="16" ry="79" fill="none" stroke="{R_}" stroke-width="5"/>', 1.8)
    s.etape('Trois bulles', 'Ajoute la troisième', 'Elle coupe l’anneau en deux points seulement.', m='cercle ∩ sphère = 2 points')
    s.o('c', bul(90, O_), 310, 110, .4, (0, -160)); s.o('p1', bille(R_, 9), 304, 184, 2, None); s.o('p2', bille(R_, 9), 334, 184, 2.4, None)
    s.etape('Le choix', 'Élimine le point absurde', 'L’un est au sol, l’autre dans l’espace, à des milliers de kilomètres. Le récepteur garde le premier.', m='deux solutions, une seule plausible')
    s.off('p2', dt=1.2); s.ech('p1', 1.7, 1.6); s.mot(320, 350, 'une seule position au sol', 2.2, V_, 19)
    s.note = 'Touche deux bulles : la paroi commune est un disque parfait, dont le bord est ce fameux cercle.'
    return s

def c4():
    s = Atelier('Les quatre ficelles trop longues', bois())
    s.mat('Quatre ficelles, toutes trop longues de la même quantité. Laquelle faut-il couper ? Toutes !', ('punaise', punaise(), 4), ('ficelle', ficelle(), 4), ('carte sur liège', carton_(100, 66), 1), ('feutre', g(-25, 25, feutre()), 1))
    S = [(110, 80), (530, 70), (560, 320), (130, 340)]; M = (330, 190); K = [R_, B_, V_, O_]
    s.etape('Les satellites', 'Plante quatre punaises', 'Chacune a sa ficelle, dont la longueur vient du temps mesuré par ton téléphone.', m='rᵢ = c × (tᵢ + erreur)')
    for i, p in enumerate(S): s.o(f's{i}', satel(.7), *p, .3 + i * .6)
    s.etape('Le désaccord', 'Trace les quatre arcs', 'Ils ne se croisent pas en un point : ils laissent une petite zone au milieu.\n!L’horloge du téléphone est décalée.', m='4 équations, aucune solution commune')
    s.libre(lambda t: ''.join(f'<g opacity="0">{appear(t + .4 + i * .7)}<circle cx="{p[0]}" cy="{p[1]}" fill="none" stroke="{K[i]}" stroke-width="4" r="0">{anim("r", [(0, math.dist(p, M) + 30), (t + 8, math.dist(p, M) + 30), (t + 12, math.dist(p, M))], spline=True)}</circle></g>' for i, p in enumerate(S)))
    s.etape('L’accord', 'Raccourcis-les toutes pareil', 'Coupe 1 mm partout, puis encore. À un moment, les quatre arcs passent par le même point.', m='inconnues : x, y, z et le décalage b')
    s.o('p', perso(C_), M[0], M[1] - 8, 5.2, e=.55)
    s.etape('Le cadeau', 'Tu as aussi gagné l’heure', 'La longueur coupée donne l’erreur de l’horloge. Ton téléphone est maintenant à l’heure atomique.', m='4 équations pour 4 inconnues')
    s.o('h', horloge(46, 10, 9), M[0], 330, .5); s.mot(M[0] + 96, 336, 'mise à l’heure', 1.4, V_)
    s.note = 'C’est pourquoi des banques et des réseaux électriques utilisent le GPS seulement pour connaître l’heure.'
    return s

def c5():
    s = Atelier('La ficelle de la nanoseconde', table())
    s.mat('Grace Hopper distribuait des fils de 30 cm : la distance que parcourt la lumière en un milliardième de seconde.', ('ficelle de 30 cm', ficelle(), 1), ('règle de 30 cm', g(-70, -12, regle(300), .47), 1), ('ciseaux', ciseaux(), 1), ('carte de la ville', carton_(90, 60) + lig('M-40,-10 L40,14 M-10,-28 L6,28', '#fff', 5), 1))
    s.etape('Le fil', 'Coupe 30 cm de ficelle', 'C’est une nanoseconde de lumière. Tu tiens du temps dans ta main.', m='300 000 km/s × 0,000 000 001 s = 0,3 m', p='c, vitesse limite')
    s.o('r', regle(480), 80, 236, .3); s.f(corde(88, 220, 552, 220), 1.4); s.mot(320, 190, '1 nanoseconde = 30 cm', 2.4, C_, 20)
    s.etape('Mille fils', 'Mets-en mille bout à bout', 'Une microseconde : 300 mètres. Trois terrains de football !', m='1 000 × 0,3 m = 300 m')
    s.off('r', dt=.2)
    for i in range(3): s.o(f't{i}', rec(150, 80, '#6fbf73', 3, '#fff') + lig('M0,-40 V40', '#fff', 2.5) + rond(14, 'none', '#fff', w=2.5), 160 + i * 160, 110, .6 + i * .7)
    s.etape('L’erreur', 'Décale l’horloge d’une microseconde', 'Le point GPS saute de 300 m : tu cherches la boulangerie et tu tombes dans le fleuve.', m='erreur de position = c × erreur de temps')
    s.off('t0', 't1', 't2', dt=.1); s.f(rec(560, 120, '#e8f0d8', 6, '#b9c79c', 40, 40, relief=False) + lig('M40,100 H600', '#fff', 14) + '<path d="M470,40 C500,80 450,120 490,160 H550 C510,120 560,80 530,40Z" fill="#7fc4ee"/>' + g(120, 76, maison(), .5), .4); s.o('p', pol('M0,0 C-22,-28 -16,-48 0,-48 C16,-48 22,-28 0,0Z', R_) + rond(7, '#fff', 'none', 0, -32), 150, 104, .8); s.va('p', 505, 104, 2.4, 1.6)
    s.etape('L’atome', 'Il faut une horloge atomique', 'Une montre à quartz dérive d’une demi-seconde par jour. L’horloge d’un satellite, de quelques milliardièmes.', p='transition de l’atome de césium : 9 192 631 770 battements par seconde', c='césium (Cs), rubidium (Rb)')
    s.o('h', horloge(40, 10, 10), 250, 340, .5); s.o('a', rond(13, C_) + ''.join(f'<ellipse rx="46" ry="16" fill="none" stroke="{B_}" stroke-width="3" transform="rotate({q})"/>' for q in (0, 60, 120)), 390, 345, 1.4)
    s.note = 'Entre deux ordinateurs, la longueur d’un câble compte vraiment : 30 cm, c’est déjà un milliardième de seconde.'
    return s

def c6():
    s = Atelier('L’horloge à lumière', '')
    s.mat('Une balle entre deux planches : un tic-tac. Fais rouler l’ensemble et compare.', ('miroir ou planche', '<g transform="rotate(90)">' + miroir(90) + '</g>', 4), ('balle', bille(J_, 14), 2), ('planche à roulettes', rec(100, 12, BR, 5) + rond(8, N_, y=12, x=-32) + rond(8, N_, y=12, x=32), 1), ('craie', rec(50, 14, W_, 4), 1))
    Mi = lambda w: rec(w, 10, G_, 2, y=-5) + rec(w - 4, 3, '#e6f6ff', 1, 'none', y=5, relief=False)
    s.etape('Au repos', 'Un tic à chaque rebond', 'La balle monte et descend tout droit. La lumière fait pareil entre deux miroirs.', m='durée d’un tic : 2h ÷ c', p='la lumière garde la même vitesse pour tous')
    s.f(g(90, 80, Mi(90)) + g(90, 300, f'<g transform="scale(1 -1)">{Mi(90)}</g>'), .3); s.o('a', bille(J_, 12), 90, 280, .8, None)
    s.suit('a', [(90, 100 if i % 2 == 0 else 280) for i in range(8)], 1.2, 5.4)
    s.etape('En route', 'Fais rouler les miroirs', 'Vue du trottoir, la balle dessine un zigzag. Le trajet est plus long.', m='hypoténuse > côté')
    s.o('m', Mi(90), 230, 80, .3); s.o('n', rec(120, 12, BR, 5, y=6) + rond(9, N_, y=26, x=-38) + rond(9, N_, y=26, x=38) + f'<g transform="scale(1 -1)">{Mi(90)}</g>', 230, 300, .3); s.o('b', bille(J_, 12), 230, 280, .8, None)
    s.va('m', 560, 80, 1.6, 4.8); s.va('n', 560, 300, 1.6, 4.8); s.obj['m']['pos'][-2:] = [(s.t + 1.6, (230, 80))] + [(s.t + 1.6 + i * .8, (230 + 55 * i, 80)) for i in range(1, 7)] + [(s.t + 6.5 + i * .01, (560, 80)) for i in range(8)]; s.obj['n']['pos'][-2:] = [(s.t + 1.6, (230, 300))] + [(s.t + 1.6 + i * .8, (230 + 55 * i, 300)) for i in range(1, 7)] + [(s.t + 6.5 + i * .01, (560, 300)) for i in range(8)]
    s.suit('b', [(230 + 55 * (i + 1) / 3, 280 - 180 * (((i + 1) % 6) / 3 if (i + 1) % 6 <= 3 else (6 - (i + 1) % 6) / 3)) for i in range(18)], 1.6, 4.8); s.tr('M230,280 ' + ' '.join(f'L{230+55*(i+1)},{100 if i%2==0 else 280}' for i in range(6)), O_, 1.6, 4.8, 1140, 3)
    s.etape('Compte', 'Compte les tics', 'La lumière ne peut pas accélérer pour rattraper le détour. L’horloge qui bouge bat donc plus lentement.', m='γ = 1 / √(1 − v²/c²) ≥ 1')
    s.f(lig('M285,100 V280', B_, 3, 'stroke-dasharray="6 5"') + lig('M230,280 H285', V_, 5) + lig('M230,280 L285,100', R_, 5) + etiq(258, 306, 'v·t', V_) + etiq(212, 176, 'c·t', R_) + etiq(316, 200, 'h', B_), .6)
    s.etape('Le satellite', 'À 3,9 km par seconde', 'Le détour est minuscule, mais il s’accumule : 7,2 microsecondes de retard par jour.', m='7,2 µs par jour × 300 m par µs ≈ 2 km')
    s.o('s', satel(1.1), 450, 180, .5, (-80, 0)); s.mot(450, 232, '−7,2 µs par jour', 1.6, R_, 20)
    s.note = 'Avec Pythagore, tu peux retrouver la formule d’Einstein à partir de ce triangle rectangle.'
    return s

def c7():
    s = Atelier('Le drap et les deux montres', '')
    s.mat('Un drap tendu, une boule lourde : le temps s’écoule moins vite dans le creux.', ('drap élastique', rec(100, 60, '#dfe6f7', 6, '#9fb3d5', relief=False), 1), ('boule lourde', bille(B_, 24), 1), ('montre', horloge(26), 2), ('réglette de papier', rec(100, 16, '#fdfdf8', 2, '#999', relief=False), 1))
    dr = lambda k_: ''.join(lig('M40,%.0f ' % (y0) + ' '.join(f'L{x},{y0 + k_ * (1-abs(j-3)*.12) * 95 / (1 + ((x-200)/46)**2):.1f}' for x in range(56, 361, 16)), '#8ea3cf', 2) for j, y0 in enumerate(range(120, 190, 11)))
    s.etape('Le drap', 'Tends le drap', 'Plat, sans rien dessus : partout, les montres battent au même rythme.', p='espace-temps sans masse')
    s.o('d0', dr(0), 0, 0, .3, None)
    s.etape('La Terre', 'Pose la boule', 'Le drap se creuse. Plus on est près de la boule, plus la pente est forte.', p='une masse courbe l’espace-temps')
    s.off('d0', dt=1.2); s.o('d1', dr(1), 0, 0, 1.2, None); s.o('t', terre(34), 200, 226, .2, (0, -170))
    s.etape('Les montres', 'Une dans le creux, une au bord', 'Au bord, la gravité est plus faible : la montre avance de 45,7 microsecondes par jour.', p='g diminue avec l’altitude', m='+45,7 µs par jour')
    s.o('h1', horloge(26, 3, 0), 200, 320, .4); s.o('h2', horloge(26, 3, 6), 345, 84, 1.4); s.o('sa', satel(.8), 345, 32, 1.4); s.mot(200, 372, 'au sol', 1); s.mot(440, 90, '+45,7 µs', 2.4, V_, 20)
    s.etape('Le total', 'Additionne les deux effets', 'La vitesse retire 7,2, la gravité ajoute 45,7. Il reste 38,5 µs d’avance par jour, environ 10 km d’erreur quotidienne.', m='45,7 − 7,2 = 38,5 ; 38,5 × 0,3 ≈ 11,5 km')
    s.f(rec(200, 26, V_, 3, x=420, y=180) + T(520, 199, '+45,7', 16, '#fff'), .4); s.f(rec(32, 26, R_, 3, x=588, y=212) + T(570, 231, '−7,2', 16, R_, a='end'), 1.4); s.f(rec(168, 26, C_, 3, x=420, y=250) + T(504, 269, '+38,5 µs', 16, '#fff'), 2.4)
    s.note = 'Ta tête vieillit un tout petit peu plus vite que tes pieds : des horloges atomiques l’ont mesuré sur 30 cm.'
    return s

def c8():
    s = Atelier('Le pendule réglé d’avance', '<path d="M0,40 H640" stroke="#c7ab7c" stroke-width="16"/>')
    s.mat('Puisqu’on connaît l’erreur, on la fabrique à l’envers avant le départ.', ('ficelle', ficelle(), 2), ('écrou', g(0, 0, ecrou(), 2.2), 2), ('règle', g(-70, -12, regle(300), .47), 1), ('chronomètre', chrono(), 1))
    P = lambda l: lig(f'M0,0 V{l}', '#b98d58', 4) + g(0, l, ecrou(), 1.8)
    def bal(n, per, amp, n_, t1=.8): 
        for i in range(n_): s.rot(n, amp * (1 if i % 2 == 0 else -1), t1 + i * per, per)
    s.etape('Le modèle', 'Suspends un pendule de 1 mètre', 'Il bat la seconde : c’est la bonne cadence, celle qu’on veut en orbite.', p='T = 2π √(L ÷ g)', m='1 m donne 2 s aller-retour')
    s.o('a', P(200), 170, 48, .3, None); bal('a', 1, 14, 6)
    s.etape('L’orbite', 'Là-haut, il va trop vite', 'Même pendule, mais sur le satellite il avance de 38,5 µs par jour.\n!Au bout d’un jour, 10 km d’erreur.', m='effet net connu')
    s.o('b', P(200), 460, 48, .3, None); bal('a', 1, 14, 5); bal('b', .72, 14, 7); s.o('sa', satel(.9), 460, 340, .4); s.mot(170, 340, 'au sol', .6)
    s.etape('Le réglage', 'Rallonge-le avant le lancement', 'Un pendule plus long bat plus lentement. On choisit exactement le retard qui annulera l’avance.', m='fréquence réglée × effet net = 10,23 MHz', p='L augmente, T augmente')
    s.off('b', dt=.4); s.o('c', P(250), 460, 48, .8, None); s.f(lig('M520,262 V312', R_, 4, 'marker-end="url(#fa)" marker-start="url(#fa)"') + etiq(576, 292, 'en plus', R_), 1.6); s.off('sa', dt=.2)
    s.etape('L’accord', 'Une fois en orbite, tout s’aligne', 'Le retard fabriqué et l’avance d’Einstein se compensent. Les deux battent ensemble.', m='transformation suivie de son inverse = identité')
    s.o('sa2', satel(.8), 460, 366, .3); bal('a', 1, 14, 5); bal('c', 1, 11, 5); s.mot(315, 200, 'même cadence', 3, V_, 19)
    s.note = 'En vrai, 10,23 MHz devient 10,229 999 995 43 MHz au sol. Le pendule n’est qu’une image : en orbite, il ne battrait pas du tout.'
    return s

def c9():
    s = Atelier('Le bâton et ses deux ombres', '<path d="M90,20 V340 H620" fill="none" stroke="#c7ab7c" stroke-width="12"/>')
    s.mat('Tourne un bâton : ses ombres changent sans cesse, sa longueur jamais.', ('bâton de 50 cm', brochette(100), 1), ('lampe', ampoule(), 2), ('équerre', equerre(), 1), ('deux murs de carton', carton_(90, 60), 2))
    C, L = (340, 190), 125
    A = [(.0, 53)]
    s.etape('Le bâton', 'Place-le entre deux murs', 'Une lampe en haut, une à droite. Chaque mur reçoit une ombre.', m='projections sur x et sur y')
    s.f(g(340, 30, ampoule(True, 15)) + g(606, 190, ampoule(True, 15)), .2)
    pts = [(s.t, 53)]
    def bat(t0):
        L_ = []
        for t, a in pts: L_.append((t, a))
        # interpolation régulière pour garder ombres et bâton d'accord
        F = [];
        for (t1, a1), (t2, a2) in zip(L_, L_[1:]):
            n = max(1, int(abs(a2 - a1) / 4)); F += [(t1 + (t2 - t1) * i / n, a1 + (a2 - a1) * i / n) for i in range(n)]
        F.append(L_[-1]); c = lambda a: L * math.cos(math.radians(a)); z = lambda a: L * math.sin(math.radians(a)); an = lambda at, f: anim(at, [(t, f'{f(a):.1f}') for t, a in F])
        return f'<g opacity="0">{appear(t0 + .6)}<line stroke="#8f6a38" stroke-width="12" stroke-linecap="round">{an("x1", lambda a: C[0]-c(a))}{an("x2", lambda a: C[0]+c(a))}{an("y1", lambda a: C[1]+z(a))}{an("y2", lambda a: C[1]-z(a))}</line><line y1="340" y2="340" stroke="{R_}" stroke-width="12">{an("x1", lambda a: C[0]-abs(c(a)))}{an("x2", lambda a: C[0]+abs(c(a)))}</line><line x1="90" x2="90" stroke="{B_}" stroke-width="12">{an("y1", lambda a: C[1]-abs(z(a)))}{an("y2", lambda a: C[1]+abs(z(a)))}</line></g>'
    s.libre(bat); s.mot(340, 376, 'ombre x', 1.6, R_); s.mot(44, 196, 'ombre y', 2, B_)
    s.etape('Tourne', 'Change d’observateur', 'L’ombre rouge s’allonge, la bleue raccourcit. Personne ne ment : chacun regarde sous son angle.', m='x = L cos θ, y = L sin θ')
    pts += [(s.t + .6, 53), (s.t + 3.4, 12), (s.t + 6.2, 53)]
    s.etape('Mesure', 'Calcule x² + y²', '30² + 40² = 2 500. Tourne : 48² + 14² = 2 500 encore.\nLa longueur vaut toujours 50.', m='Pythagore : x² + y² = L², invariant')
    pts += [(s.t + .4, 53), (s.t + 3, 16.3)]; s.lit(500, 90, [(.3, '30² + 40² = 50²'), (3.1, '48² + 14² = 50²')], 22, V_)
    s.etape('L’espace-temps', 'Remplace un mur par le temps', 'Deux observateurs ne sont d’accord ni sur la durée, ni sur la distance. Mais sur l’intervalle, oui.', m='s² = c²t² − x² − y² − z² : le signe change', p='transformation de Lorentz')
    s.o('f', fiche('durée : change\ndistance : change\nintervalle : fixe', 190, 86, '#efeafc', 18, C_), 520, 285, .6)
    s.note = 'C’est la grande idée d’Einstein et de Minkowski : chercher ce qui ne change pas.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8, c9]
