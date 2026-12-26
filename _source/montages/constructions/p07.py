"""Projet 7, la forme d'un réseau de vaisseaux."""
from bib import *
def tubes(P, E, col='#c93a4b', w=11): return ''.join(lig(f'M{P[a][0]},{P[a][1]} L{P[b][0]},{P[b][1]}', '#7d1f2c', w + 4) for a, b in E) + ''.join(lig(f'M{P[a][0]},{P[a][1]} L{P[b][0]},{P[b][1]}', col, w) for a, b in E)

def c1():
    s = Atelier('Le réseau en fil chenille', bois())
    s.mat('Tords des fils chenille en un réseau, puis compte ce que le radiologue compte.', ('fil chenille rouge', lig('M-44,10 C-20,-30 10,30 44,-12', '#c93a4b', 11) + lig('M-44,10 C-20,-30 10,30 44,-12', '#f0909b', 3, 'stroke-dasharray="2 5"'), 9), ('gommette numérotée', jeton(1, B_, 16), 4), ('ciseaux', ciseaux(), 1))
    P = [(80, 200), (190, 100), (190, 300), (320, 200), (440, 100), (440, 300)]; E = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (3, 5), (4, 5)]
    s.etape('Le réseau', 'Relie six carrefours', 'Sept fils chenille, six carrefours, et un petit vaisseau isolé à droite.', m='graphe : 8 points, 8 traits en tout')
    for i, e in enumerate(E): s.o(f'e{i}', tubes(P, [e]), 0, 0, .3 + i * .6, (0, -40))
    s.o('seul', tubes([(550, 150), (590, 260)], [(0, 1)]), 0, 0, 4.8, (40, 0))
    s.etape('Les morceaux', 'Compte ce qui se tient', 'Soulève le grand réseau : tout vient. Le petit vaisseau reste. Deux morceaux.', m='b₀ = 2 composantes connexes')
    for i in range(7): s.va(f'e{i}', 0, -24, .5, .8); s.va(f'e{i}', 0, 0, 2, .8)
    s.o('m1', jeton(1, B_, 18), 320, 350, 1.4); s.o('m2', jeton(2, B_, 18), 575, 320, 3)
    s.etape('Les boucles', 'Glisse un doigt dans les trous', 'Deux boucles fermées : ce sont les zones que le sang contourne.', m='b₁ = 2, car 8 − 8 + 2 = 2')
    s.f(rond(34, '#f2c23066', J_, 190, 200, 4) + T(190, 210, 'A', 26), .6); s.f(rond(26, '#f2c23066', J_, 408, 200, 4) + T(408, 210, 'B', 26), 1.8)
    s.etape('La coupe', 'Coupe un seul fil', 'La boucle B s’ouvre, mais rien ne se détache. Le nombre de boucles baisse d’un.', m='boucles = traits − points + morceaux')
    s.o('c', ciseaux(), 500, 180, .4, (80, -40)); s.off('e6', dt=1.6); s.off('c', dt=2.4); s.mot(440, 360, 'il reste une boucle', 2.6, R_, 18)
    s.note = 'Le radiologue s’intéresse à ces deux nombres bien plus qu’à la longueur des vaisseaux.'
    return s

def c2():
    s = Atelier('Le réseau sur le ballon', '')
    s.mat('Dessine un réseau sur un ballon, puis gonfle. Les longueurs s’affolent, pas les boucles.', ('ballon de baudruche', ballon(R_), 1), ('feutre permanent', g(-25, 25, feutre(N_)), 1), ('mètre ruban', rond(24, J_) + rec(50, 12, J_, 2, x=0, y=12), 1))
    d = 'M-22,-16 L6,-26 L24,-4 L10,20 L-18,16Z M6,-26 L10,20 M24,-4 L36,8'; B = lambda: ballon('#f28a8f', 50) + lig(d, '#2b2e35', 3) + ''.join(rond(3.4, '#2b2e35', 'none', *p) for p in ((-22, -16), (6, -26), (24, -4), (10, 20), (-18, 16), (36, 8)))
    s.etape('Le dessin', 'Dessine sur le ballon à moitié gonflé', 'Cinq carrefours, deux boucles et un petit vaisseau qui dépasse.', m='2 boucles')
    s.o('b', B(), 210, 200, .3); s.lit(500, 130, [(1.5, '1 cm')], 34, B_); s.lit(500, 260, [(2.4, '2 boucles')], 30, V_); s.f(T(500, 90, 'longueur d’un trait', 16) + T(500, 222, 'nombre de trous', 16), 1.2)
    s.etape('Gonfle', 'Souffle', 'Chaque trait s’allonge. La mesure passe de 1 cm à 3 cm.', p='la pression étire le caoutchouc')
    s.f(rec(200, 60, '#fff', 0, 'none', 400, 100, relief=False), 1.4); s.ech('b', 2.6, .6, 2.6); s.lit(500, 130, [(1.5, '2 cm'), (3, '3 cm')], 34, R_)
    s.etape('Déforme', 'Appuie d’un côté', 'Les traits se tordent et les angles changent. Le bruit d’un appareil fait la même chose, en plus petit.', m='déformation continue')
    s.o('m', '<g transform="rotate(-90)">' + main_() + '</g>', 30, 210, .3, (-80, 0)); s.va('m', 74, 210, 1.2, .6); s.va('b', 232, 200, 1.4, .5); s.rot('b', 14, 1.4, .6)
    s.etape('Le compte', 'Recompte les boucles', 'Toujours deux. C’est un invariant : ce nombre résiste à la mesure imprécise.', m='petite erreur ⟹ même nombre de boucles')
    s.f(rond(46, 'none', V_, 500, 251, 0) + '<rect x="412" y="228" width="176" height="48" rx="10" fill="none" stroke="#2f9a63" stroke-width="5"/>', .8)
    s.note = 'Tu peux comparer deux ballons gonflés différemment : même dessin, même nombre de boucles.'
    return s

def c3():
    s = Atelier('La tasse qui devient donut', table())
    s.mat('Une seule règle : étirer oui, couper et recoller non.', ('pâte à modeler', pate_(), 1), ('vraie tasse', rec(50, 52, W_, 6) + lig('M25,-12 q26,12 0,28', W_, 9) + lig('M25,-12 q26,12 0,28', '#0003', 1), 1), ('petit rouleau', rec(90, 16, 'url(#bois)', 8, '#9a7338', relief=False), 1))
    A = ['M-90,-70 C-60,-60 40,-60 70,-70 C74,-50 74,-30 73,-20 C120,-40 150,0 120,40 C110,54 90,54 71,50 C70,74 60,84 40,84 C0,88 -40,88 -60,84 C-84,80 -90,40 -90,-70Z', 'M-90,-46 C-60,-40 40,-40 66,-52 C74,-48 78,-40 84,-34 C126,-44 150,0 124,42 C112,58 92,60 74,58 C60,72 50,80 30,82 C0,84 -40,84 -64,78 C-86,70 -92,20 -90,-46Z', 'M-86,-10 C-60,-24 0,-40 40,-58 C60,-66 80,-66 96,-58 C136,-40 146,10 124,48 C112,66 92,74 70,76 C40,80 20,78 0,74 C-20,70 -50,60 -66,50 C-86,40 -94,10 -86,-10Z', 'M-84,0 C-80,-50 -30,-84 20,-84 C44,-84 62,-80 78,-72 C116,-52 128,-20 122,20 C116,52 90,76 56,84 C36,88 16,88 -4,84 C-24,80 -44,70 -58,56 C-74,42 -86,24 -84,0Z']
    H = ['M84,2 C104,-8 112,8 98,24 C94,30 88,30 82,28 C80,20 80,10 84,2Z', 'M80,-6 C104,-14 112,6 98,26 C92,34 84,34 76,32 C74,20 74,6 80,-6Z', 'M50,-14 C80,-26 104,0 90,24 C80,38 62,38 48,32 C38,20 38,-4 50,-14Z', 'M-6,-14 C10,-34 48,-30 56,-4 C60,20 44,34 20,34 C-2,34 -18,8 -6,-14Z']
    s.etape('La tasse', 'Modèle une tasse', 'Un creux pour boire, une anse pour la tenir. Le creux n’est pas un trou : on n’y passe pas le doigt à travers.', m='un creux n’est pas un trou')
    tt = []; s.libre(lambda t: f'<g opacity="0">{appear(t + .3)}<g transform="translate(300 226)"><path fill-rule="evenodd" fill="{B_}" stroke="#174a86" stroke-width="2.5">{anim("d", [(a, A[i] + " " + H[i]) for a, i in tt], spline=True)}</path></g></g>'); tt += [(s.t, 0)]
    s.f(etiq(270, 140, 'creux', G_) + etiq(480, 226, 'trou', R_), 1.6, 4.8)
    s.etape('Aplatis', 'Remplis le creux', 'Pousse le fond vers le haut, doucement. Rien ne se déchire.', m='application continue')
    tt += [(s.t + .6, 0), (s.t + 3, 1), (s.t + 6, 2)]
    s.etape('Arrondis', 'Fais grossir l’anse', 'Ramène toute la pâte vers l’anse. Le trou est toujours là, il grandit un peu.', m='homéomorphisme : aller et retour continus')
    tt += [(s.t + .6, 2), (s.t + 4.5, 3)]
    s.etape('Le donut', 'Regarde : un donut', 'Un trou au départ, un trou à l’arrivée. Pour la topologie, c’est le même objet.', m='tasse ≅ donut : genre 1')
    s.f(''.join(lig(f'M{x},{y} l{8-(x%5)*4},6', c, 5) for x, y, c in ((250, 180, R_), (290, 160, J_), (360, 162, W_), (400, 200, R_), (396, 256, J_), (350, 292, W_), (280, 292, R_), (246, 246, W_), (236, 214, J_))), .6); s.mot(320, 60, 'un trou, avant comme après', 1.6, V_, 19)
    s.note = 'Un bol n’a aucun trou, une paire de lunettes sans verres en a deux : impossible de passer de l’un à l’autre.'
    return s

def c4():
    s = Atelier('Le lasso et le poteau', bois())
    s.mat('Un élastique coulissant sait détecter un trou sans le voir.', ('assiette', rond(36, W_, '#9aa0a8') + rond(24, 'none', '#c5c9ce'), 1), ('quille ou bouteille', g(0, 40, bouteille(), .5), 1), ('ficelle nouée en boucle', '<ellipse rx="38" ry="24" fill="none" stroke="#b98d58" stroke-width="6"/>', 2))
    L = lambda r: f'<circle r="{r}" fill="none" stroke="#b98d58" stroke-width="7"/><circle r="{r}" fill="none" stroke="#f0dcb4" stroke-width="2.5" stroke-dasharray="5 5"/>'
    s.etape('Le disque', 'Pose une boucle sur l’assiette', 'Et tire doucement sur la ficelle.', m='un lacet : chemin qui revient à son départ')
    s.f(rond(120, W_, '#9aa0a8', 170, 200, 3) + rond(90, 'none', '#d5d9de', 170, 200, 2), .2); s.o('a', L(92), 170, 200, 1); s.mot(170, 360, 'disque plein', 1.6)
    s.etape('Elle fond', 'La boucle se réduit à un point', 'Rien ne la retient. Toute boucle sur une assiette finit ainsi : pas de trou.', m='π₁(disque) = {0}')
    s.ech('a', .06, .6, 3.4)
    s.etape('Le poteau', 'Recommence autour d’une bouteille', 'La ficelle serre, puis se bloque. Le poteau est un trou dans le plan.', m='la boucle n’est pas contractile')
    s.f(rond(34, '#6fb2dd', '#2a6cab', 470, 200, 3) + rond(16, B_, '#174a86', 470, 200), .2); s.o('b', L(92), 470, 200, .8); s.ech('b', .44, 2.4, 1.6); s.mot(470, 360, 'coincée !', 4.2, R_, 18)
    s.etape('Les tours', 'Fais deux tours, puis trois', 'On ne peut pas passer de 1 tour à 2 sans couper. Chaque boucle porte un nombre entier.\nÀ l’envers, il est négatif.', m='π₁(cercle) = ℤ : … −1, 0, 1, 2 …')
    s.f('<path d="M470,146 a54,54 0 1 1 -1,0 M470,132 a68,68 0 1 0 1,0" fill="none" stroke="#b98d58" stroke-width="6"/>', .6); s.lit(560, 90, [(.4, '1'), (1.4, '2')], 44, C_); s.f(T(560, 50, 'tours', 16), .4)
    s.note = 'Attacher son vélo à un poteau, c’est utiliser cette propriété : l’antivol ne peut pas se contracter.'
    return s

PT = [(110, 110), (180, 70), (260, 90), (300, 160), (270, 240), (180, 270), (100, 210), (420, 120), (470, 150), (430, 190), (520, 300)]
def c5():
    s = Atelier('Les disques qui se touchent', '')
    P = PT[:7]; s.mat('Des points isolés, des disques de papier, et une forme apparaît.', ('disque de papier transparent', f'<circle r="30" fill="{B_}" opacity=".35" stroke="{B_}" stroke-width="2"/>', 7), ('punaise', punaise(), 7), ('allumette', rec(80, 6, '#e9c891', 2, '#9a7338', relief=False) + rond(5, R_, 'none', 40), 8), ('compas', compas(), 1))
    P = [(x * 1.35 + 30, y * 1.2 - 10) for x, y in P]
    s.etape('Les points', 'Marque les carrefours', 'Sept points sur la feuille. La machine ne voit rien d’autre : aucun trait, aucune forme.', m='nuage de points')
    for i, p in enumerate(P): s.o(f'p{i}', rond(8, R_, '#fff'), *p, .3 + i * .5)
    s.etape('Les disques', 'Découpe des disques de rayon ε', 'Un disque centré sur chaque point. Tous ont le même rayon.', m='boule de rayon ε')
    for i, p in enumerate(P): s.o(f'd{i}', f'<circle r="100" fill="{B_}" opacity=".22" stroke="{B_}" stroke-width="3"/>', *p, .3, None, e=.12); s.ech(f'd{i}', .36, 1, 2.4)
    s.etape('Le contact', 'Agrandis jusqu’au contact', 'Dès que deux disques se touchent, pose une allumette entre leurs centres.', m='relier i et j si d(i, j) ≤ 2ε')
    E = sorted((math.dist(P[a], P[b]), a, b) for a in range(7) for b in range(a)); R = 67
    for i in range(7): s.ech(f'd{i}', R / 100, .5, 4.5)
    for d, a, b in E:
        if d <= 2 * R: s.tr(f'M{P[a][0]:.0f},{P[a][1]:.0f} L{P[b][0]:.0f},{P[b][1]:.0f}', '#a97a13', .5 + 4.5 * max(0, (d / 2 - 36) / (R - 36)), .4, 300, 6)
    s.etape('La forme', 'Enlève les disques', 'Un anneau ! Sept points suffisaient à dessiner un vaisseau en boucle.', m='graphe de voisinage')
    s.off(*[f'd{i}' for i in range(7)], dt=.6, dur=1); s.mot(540, 200, 'une boucle', 2, V_, 20)
    s.note = 'Le choix de ε est délicat : trop petit, on ne voit que des points ; trop grand, tout se colle. La question 6 répond.'
    return s

def c6():
    s = Atelier('Les gouttes d’encre', '<rect width="640" height="400" fill="#fbfaf3"/>')
    s.mat('Des gouttes d’encre s’étalent sur un buvard : la forme naît, se referme, puis disparaît.', ('buvard', feuille(80, 84, col='#f4f1e4'), 1), ('flacon d’encre', rec(44, 40, '#22306b', 6) + rec(24, 14, N_, 3, y=-34), 1), ('compte-gouttes', rec(12, 50, '#dff1fb', 4, '#7fa9c4', relief=False) + rond(11, R_, y=-32), 1), ('chronomètre', chrono(), 1))
    P = [(180 + 120 * math.cos(i * math.pi / 5 + .2) * (1 + .1 * (i % 3)), 205 + 118 * math.sin(i * math.pi / 5 + .2)) for i in range(10)]
    s.etape('Naissance', 'Dix gouttes, dix morceaux', 'Rien n’est relié : dix taches séparées, aucune boucle.', m='b₀ = 10, b₁ = 0')
    for i, p in enumerate(P): s.o(f'g{i}', '<circle r="100" fill="#3b4fb0"/>', *p, .3 + i * .2, None, e=.05); s.ech(f'g{i}', .16, 1.5, 2)
    s.f(axes(400, 340, 210, 270, 'rayon ε', ''), .3); s.f(T(420, 40, 'morceaux', 16, B_, a='start') + T(530, 40, 'boucles', 16, R_, a='start'), .3)
    XX = [430, 475, 520, 565]; 
    def rel(dt, i, a, b): s.f(rec(16, a * 24, B_, 2, x=XX[i] - 17, y=338 - a * 24) + (rec(16, b * 24, R_, 2, x=XX[i] + 1, y=338 - b * 24) if b else ''), dt)
    rel(4, 0, 10, 0)
    s.etape('Rencontre', 'Les voisines se rejoignent', 'Les taches se touchent deux par deux. Le nombre de morceaux chute.', m='b₀ : 10, puis 3')
    for i in range(10): s.ech(f'g{i}', .4, .4, 3); 
    rel(3.6, 1, 3, 0)
    s.etape('La boucle', 'L’anneau se ferme', 'Un seul morceau, et une zone blanche au milieu : une boucle est née.', m='b₀ = 1, b₁ = 1')
    for i in range(10): s.ech(f'g{i}', .52, .4, 3)
    rel(3.6, 2, 1, 1)
    s.etape('La fin', 'Le blanc disparaît', 'L’encre remplit tout. La boucle meurt.', m='ε₁ < ε₂ ⟹ dessin(ε₁) ⊂ dessin(ε₂)')
    for i in range(10): s.ech(f'g{i}', 1.4, .4, 3)
    s.off(*[f'g{i}' for i in range(10)], dt=5.6, a=.5); rel(3.8, 3, 1, 0)
    s.note = 'Chaque dessin contient le précédent : comme des poupées russes, on appelle cela une filtration.'
    return s

def c7():
    s = Atelier('Les rubans de survie', '')
    s.mat('Un ruban par boucle, aussi long que sa vie. Les courts partent à la corbeille.', ('ruban de couleur', rec(90, 14, C_, 2) + pol('M45,-7 l14,0 l-8,7 l8,7 h-14Z', C_), 6), ('ciseaux', ciseaux(), 1), ('règle', g(-70, -12, regle(300), .47), 1), ('corbeille', gobelet(G_, 70, 60), 1))
    B = [(1, 1.6), (1.4, 2.2), (2, 7.4), (2.4, 2.9), (3, 8.2), (4, 4.7)]; X = lambda e: 70 + e * 60; Y = lambda i: 70 + i * 42
    s.etape('L’axe', 'Trace la règle du rayon ε', 'De gauche à droite, l’encre grandit. Chaque boucle naît à un moment, meurt à un autre.', m='axe ε')
    s.f(lig('M70,330 H610', '#5b6880', 3, 'marker-end="url(#fa)"') + ''.join(lig(f'M{X(e)},324 v12', '#5b6880', 2) + T(X(e), 356, e, 14) for e in range(9)) + T(600, 380, 'ε', 18), .3)
    s.etape('Les rubans', 'Un ruban par boucle', 'Colle-le de sa naissance à sa mort.', m='durée de vie = mort − naissance')
    for i, (a, b) in enumerate(B): s.o(f'r{i}', rec((b - a) * 60, 20, C_, 2, x=0, y=-10), X(a), Y(i), .3 + i * .8, (-60, 0))
    s.etape('Le tri', 'Jette les plus courts', 'Une boucle qui meurt à peine née vient du bruit de l’image. Elle ne dit rien du tissu.', m='seuil : durée > 2')
    s.o('c', gobelet(G_, 90, 80), 560, 270, .2)
    for q, i in enumerate((0, 1, 3, 5)): s.va(f'r{i}', 545, 250, .8 + q * .9, .7); s.off(f'r{i}', dt=1.4 + q * .9)
    s.etape('Les vraies', 'Garde les deux longs', 'Deux boucles persistent : deux vrais circuits de vaisseaux.', m='homologie persistante')
    s.f(etiq(X(4.7), Y(2) - 18, 'vraie structure', V_) + etiq(X(5.6), Y(4) - 18, 'vraie structure', V_), .6)
    s.note = 'Cette image s’appelle un code-barres. Celui du supermarché identifie un produit, celui-ci une forme.'
    return s

def c8():
    s = Atelier('La balance des tissus', table())
    s.mat('On ne pèse pas les vaisseaux : on pèse leurs boucles qui durent.', ('balance à plateaux', g(0, -20, plateaux() + fleau(60), .5), 1), ('ruban long', rec(90, 14, C_, 2), 6), ('image de tissu', carton_(80, 60) + lig('M-30,10 L-10,-14 L14,8 L30,-12', '#c93a4b', 5), 2))
    s.etape('Les images', 'Prends deux tissus de même densité', 'À gauche, un tissu sain. À droite, un tissu autour d’une tumeur. Même quantité de vaisseaux.', m='même densité', p='imagerie médicale')
    P1 = [(-55, -30), (-15, -35), (30, -25), (55, 5), (10, 25), (-40, 25)]
    s.o('a', carton_(150, 100) + tubes(P1, [(0, 1), (1, 2), (2, 3), (1, 4), (4, 5)], w=5), 120, 70, .3); s.o('b', carton_(150, 100) + tubes(P1, [(0, 1), (1, 2), (2, 3), (3, 4), (1, 4), (4, 5), (5, 0)], w=5), 520, 70, 1.2); s.mot(120, 138, 'sain', 1.4, V_); s.mot(520, 138, 'autour d’une tumeur', 2.2, R_)
    s.etape('La balance', 'Sors la balance', 'Au départ, le fléau est horizontal.', p='équilibre : moments égaux')
    s.o('p', plateaux(), 320, 196, .3); s.o('f', fleau(130), 320, 196, 1, (0, -40))
    s.etape('Les rubans', 'Pose les rubans longs', 'Un seul à gauche. Quatre à droite. Les rubans courts restent sur la table.', m='nombre de barres longues : 1 contre 4')
    s.obj['f']['c'] = lambda: fleau(130, f'<g opacity="0">{appear(R0 + .6)}{rec(56, 12, C_, 2, y=54)}</g>', ''.join(f'<g opacity="0">{appear(R0 + 1.4 + i * .6)}{rec(56, 12, C_, 2, y=54 - i * 13)}</g>' for i in range(4))); R0 = s.t
    s.rot('f', -4, .8, .5); s.rot('f', 11, 1.9, 2)
    s.etape('L’indice', 'Lis l’écart', 'Davantage de boucles persistantes à droite. C’est un indice, à côté de l’œil du médecin, pas un diagnostic.', m='codes-barres différents ⟹ tissus différents')
    s.mot(320, 370, 'un indice, pas un verdict', .8, C_, 19)
    s.note = 'Ne jamais conclure seul : un médecin croise toujours plusieurs examens.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
