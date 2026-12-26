"""Projet 5, le personnage de jeu vidéo."""
from bib import *

HP = dict(t=(0, -70), g=(-34, -30), d=(34, -30), b=(0, 6), mg=(-62, 10), md=(80, -36), pg=(-28, 66), pd=(28, 66))
HE = ['tg', 'td', 'gd', 'gb', 'db']
def heros(e=1, col=C_, points=True):
    p = HP; tri = [('t', 'g', 'd'), ('g', 'd', 'b'), ('g', 'mg', 'b'), ('d', 'md', 'b'), ('b', 'pg', 'pd')]
    return f'<g transform="scale({e})">' + ''.join(pol('M' + ' L'.join(f'{p[k_][0]},{p[k_][1]}' for k_ in t) + 'Z', col, '#fff', 2.5).replace('fill=', f'fill-opacity="{.55+.1*i:.2f}" fill=') for i, t in enumerate(tri)) + (''.join(rond(6, O_, '#fff', *q) for q in p.values()) if points else '') + '</g>'

def c1():
    s = Atelier('Le héros en pailles', '')
    s.mat('Un personnage 3D n’est qu’un squelette de triangles. Construis le tien.', ('paille', g(0, 0, rec(100, 10, O_, 5)), 11), ('boule de pâte à modeler', bille(C_, 16), 8), ('ciseaux', ciseaux(), 1), ('papier quadrillé', feuille(80, 84, True), 1))
    X0, Y0, U = 300, 330, 1.9
    P = {k_: (X0 + x * U, Y0 - 126 + y * U) for k_, (x, y) in HP.items()}
    s.etape('Les points', 'Pose huit boules', 'Une boule par sommet : tête, épaules, ventre, mains, pieds.\nUn vrai personnage en a des dizaines de milliers.', m='un nuage de points')
    s.f(axes(90, 350, 460, 320, 'x', 'y'), .1)
    for i, p in enumerate(P.values()): s.o(f'b{i}', bille(C_, 13), *p, .3 + i * .6)
    s.etape('Les triangles', 'Relie avec des pailles', 'Trois pailles font un triangle, et un triangle est toujours plat et rigide.\nC’est pour cela que les jeux n’utilisent que lui.', m='trois points non alignés définissent un plan', p='le triangle est indéformable')
    for i, (a, b) in enumerate([('t', 'g'), ('t', 'd'), ('g', 'd'), ('g', 'b'), ('d', 'b'), ('g', 'mg'), ('mg', 'b'), ('d', 'md'), ('md', 'b'), ('b', 'pg'), ('b', 'pd'), ('pg', 'pd')]): s.tr(f'M{P[a][0]:.0f},{P[a][1]:.0f} L{P[b][0]:.0f},{P[b][1]:.0f}', O_, .3 + i * .45, .5, 300, 7)
    s.etape('Les nombres', 'Repère une boule', 'La main levée : 3 carreaux à droite, 9 en haut, 2 vers toi. Trois nombres suffisent.', m='M = (x, y, z) = (3, 9, 2)')
    q = P['md']; s.f(lig(f'M{q[0]:.0f},{q[1]:.0f} V350', R_, 3, 'stroke-dasharray="7 6"') + lig(f'M{q[0]:.0f},{q[1]:.0f} H90', V_, 3, 'stroke-dasharray="7 6"'), .5); s.mot(530, 110, '(3, 9, 2)', 1.8, C_, 22); s.mot(q[0], 380, 'x = 3', 1, R_); s.mot(50, q[1] + 5, 'y = 9', 1.4, V_)
    s.etape('La peau', 'Habille les triangles', 'Colle du papier sur chaque triangle : la peau, la cape, l’épée.\nLa machine garde les points et recolorie les faces.', m='maillage : sommets, arêtes, faces')
    s.f(g(X0, Y0 - 126, heros(U)), .6)
    s.note = 'Un cube demande 12 triangles, deux par face. Un héros moderne en demande 100 000.'
    return s

def c2():
    s = Atelier('Le pion et la flèche', '')
    X0, Y0, U = 110, 60, 46; W = lambda x, z: (X0 + x * U, Y0 + z * U)
    s.mat('Un carrelage, un pion, une flèche en carton. Avancer, c’est additionner.', ('damier', grille([[''] * 4] * 4, 20, coul=lambda i, j, v: '#cfc6ee' if (i + j) % 2 else '#fff'), 1), ('pion', pol('M-14,22 H14 L7,-4 A10,10 0 1 0 -7,-4Z', C_), 1), ('flèche en carton', pol('M-36,-7 H10 V-17 L36,0 L10,17 V7 H-36Z', 'url(#cart)', BR), 1))
    s.etape('Le sol', 'Numérote le damier', 'x va vers la droite, z vient vers toi. La hauteur y reste à 0 : le héros marche au sol.', m='plan (x, z), avec y = 0')
    s.f(grille([[''] * 7] * 7, U, coul=lambda i, j, v: '#e4def7' if (i + j) % 2 else '#fff', x0=X0 - U / 2, y0=Y0 - U / 2) + ''.join(T(X0 + i * U, 32, i, 16, R_) + T(74, Y0 + i * U + 6, i, 16, V_) for i in range(7)), .2)
    s.etape('Le départ', 'Pose le pion en (2, 0, 5)', '2 à droite, 0 en haut, 5 vers toi.', m='M = (2, 0, 5)')
    s.o('p', pol('M-16,16 H16 L8,-10 A11,11 0 1 0 -8,-10Z', C_), *W(2, 5), .5); s.lit(530, 90, [(1.6, '(2, 0, 5)')], 28, C_)
    s.etape('Le pas', 'Applique la flèche', 'Un pas : 1 à droite, 0 en haut, 2 vers le fond. On note (1, 0, −2).', m='vecteur v = (1, 0, −2)')
    a, b = W(2, 5), W(3, 3); s.f(vec(a[0] + 8, a[1] - 24, b[0] - 6, b[1] + 26, O_, 7), .4); s.lit(530, 150, [(.8, '+ (1, 0, −2)')], 28, O_); s.va('p', *b, 2.4, 1.6); s.lit(530, 220, [(4, '= (3, 0, 3)')], 28, V_)
    s.etape('Encore', 'Rejoue la même flèche', 'Même flèche, nouvelle case : (4, 0, 1). La flèche ne dépend pas de l’endroit où l’on se trouve.', m='translations : v + v = 2v')
    c = W(4, 1); s.f(vec(b[0] + 8, b[1] - 24, c[0] - 6, c[1] + 26, O_, 7), .4); s.va('p', *c, 1.4, 1.6); s.lit(530, 280, [(3, '= (4, 0, 1)')], 28, V_)
    s.note = 'Pour courir, le jeu applique cette petite addition 60 fois par seconde.'
    return s

def c3():
    s = Atelier('Le pantin et le compas', table())
    s.mat('Un pantin de carton, un compas, et la preuve que marcher ne déforme rien.', ('pantin de carton', g(0, 0, heros(.55)), 1), ('compas', compas(), 1), ('règle', g(-70, -12, regle(300), .47), 1))
    s.etape('La mesure', 'Mesure main et épaule', 'Ouvre le compas de l’épaule à la main. Ne touche plus à son écartement.', m='d(A, B)')
    s.o('h', heros(1.5), 150, 210, .3); cp = lig('M0,0 L34,-90 L69,-9', G_, 7) + rond(7, 'url(#metal)', '#555', 34, -90)
    s.o('c', cp, 201, 165, 1.6, (60, -60)); s.mot(235, 44, 'écartement gardé', 2.8, O_, fin=3.6)
    s.etape('Le trajet', 'Fais glisser le pantin', 'Tous ses points reçoivent la même flèche : aucun ne prend d’avance.', m='f(M) = M + v pour tous les points')
    s.va('h', 460, 210, .6, 2.4)
    for i, (x, y) in enumerate(((0, -70), (-62, 10), (28, 66))): s.f(vec(150 + x * 1.5 + 10, 210 + y * 1.5, 450 + x * 1.5, 210 + y * 1.5, B_, 3), 1 + i * .4)
    s.etape('Le contrôle', 'Repose le compas', 'Il tombe pile sur l’épaule et la main. La distance n’a pas bougé.', m='d(f(A), f(B)) = d(A, B)')
    s.va('c', 511, 165, .6, 1.6); s.mot(500, 340, 'même longueur', 2.6, V_, 19)
    s.etape('Le contre-exemple', 'Étire un pantin élastique', 'Si chaque point recevait une flèche différente, le héros fondrait.\nLe jeu n’a donc jamais à recalculer la forme.', m='isométrie : translations, rotations, symétries')
    s.off('h', 'c', dt=.3); s.o('e', heros(1.5, ROSE), 460, 210, .5, None); s.libre(lambda t: ''); s.obj['e']['c'] = '<g transform="skewX(-24) scale(1.25 .85)">' + heros(1.5, ROSE) + '</g>'; s.mot(330, 60, 'ceci n’est pas une isométrie', 1.5, R_)
    s.note = 'Isométrie vient du grec : « même mesure ».'
    return s

def c4():
    s = Atelier('Le pantographe', '')
    s.mat('Quatre baguettes articulées agrandissent un dessin deux fois, sans aucun calcul.', ('baguette percée', ''.join(g(0, y, rec(100, 9, 'url(#bois)', 4, '#9a7338', relief=False) + rond(2.5, '#5c421a', 'none', -42) + rond(2.5, '#5c421a', 'none', 0) + rond(2.5, '#5c421a', 'none', 42)) for y in (-14, 6)), 4), ('attache parisienne', piece('', 11), 4), ('punaise', punaise(), 1), ('crayon', g(-30, 38, crayon(), .9), 1), ('pointe lisse', rec(8, 50, G_, 3), 1))
    O = (60, 350); tri = [(120, 0), (190, 0), (120, -70)]
    def bras(p, q, w=9): return lig(f'M{p[0]:.1f},{p[1]:.1f} L{q[0]:.1f},{q[1]:.1f}', '#c79a55', w)
    # pantographe : O fixe, A milieu, P=pointe, Q=2P
    def pos(p, L=130):
        x, y = p; d = math.hypot(x, y); a = math.atan2(-y, x); b = math.acos(min(1, d / 2 / L)); return (L * math.cos(a + b), -L * math.sin(a + b))
    def dessin(p):
        a = pos(p); b = (p[0] - a[0], p[1] - a[1]); A2 = (2 * a[0], 2 * a[1]); Q = (2 * p[0], 2 * p[1]); return a, A2, (A2[0] + b[0], A2[1] + b[1]), Q
    def pts():
        c = tri + [tri[0]]; return [(c[i][0] + (c[i + 1][0] - c[i][0]) * j / 8, c[i][1] + (c[i + 1][1] - c[i][1]) * j / 8) for i in range(3) for j in range(8)] + [tri[0]]
    seq = pts()
    s.etape('Le losange', 'Assemble les quatre baguettes', 'Deux longues, deux courtes, une attache à chaque croisement. La punaise fixe le coin en bas à gauche.', m='parallélogramme : côtés opposés parallèles')
    def anime(t, T1):
        def P(f): 
            v = [f(p) for p in seq]; L = [(0, v[0]), (T1, v[0])] + [(T1 + 5.5 * (i + 1) / len(v), q) for i, q in enumerate(v)] + [(T1 + 5.6, v[-1])]
            return anim('d', L)
        d = lambda i, j: (lambda p: (lambda R: f'M{R[i][0]:.1f},{R[i][1]:.1f} L{R[j][0]:.1f},{R[j][1]:.1f}')(((0, 0),) + dessin(p) + (p,)))
        r = ''
        for i, j in ((0, 2), (2, 4), (1, 5), (5, 3)): p0 = d(i, j)(seq[0]); r += f'<path d="{p0}" fill="none" stroke="#8f6a38" stroke-width="12" stroke-linecap="round">{P(d(i, j))}</path><path d="{p0}" fill="none" stroke="#e0b877" stroke-width="8" stroke-linecap="round">{P(d(i, j))}</path>'
        return r
    t1 = s.t; s.f(g(*O, f'<path d="M120,0 L190,0 L120,-70Z" fill="{B_}" fill-opacity=".25" stroke="{B_}" stroke-width="2"/>'), .3); T3 = sum(s.d) + 7 + .4
    s.libre(lambda t: f'<g opacity="0">{appear(t + 1)}{g(*O, anime(t, T3))}</g>'); s.o('pu', punaise(), *O, 2.6)
    s.etape('La pointe', 'Suis le petit triangle', 'La pointe lisse va au milieu, le crayon au bout. Le bout est toujours deux fois plus loin de la punaise.', m='théorème de Thalès : OQ = 2 × OP')
    s.f(g(O[0] + 120, O[1], rond(7, G_, '#fff')) + g(O[0] + 240, O[1], rond(7, R_, '#fff')) + etiq(O[0] + 122, O[1] + 36, 'pointe', G_) + etiq(O[0] + 246, O[1] + 36, 'crayon', R_), .4, 6.2)
    s.etape('Le grand', 'Regarde le crayon', 'Pendant que tu suis le petit, le crayon trace le même triangle, deux fois plus grand.', m='homothétie de rapport 2 : (x, y) ⟼ (2x, 2y)')
    s.tr(f'M{O[0]+240},{O[1]} H{O[0]+380} L{O[0]+240},{O[1]-140}Z', R_, .4, 5.5, 640, 4)
    s.etape('Le tableau', 'Écris-le en matrice', 'Doubler : 2, 0, 0, 2. Quart de tour : (x, y) devient (−y, x), soit 0, −1, 1, 0.\nUne matrice, une transformation.', m='applications linéaires')
    s.o('m1', grille([[2, 0], [0, 2]], 40, 20), 520, 80, .4); s.mot(520, 145, 'doubler', .8, R_); s.o('m2', grille([[0, '−1'], [1, 0]], 40, 20), 520, 215, 1.6); s.mot(520, 280, 'quart de tour', 2, V_)
    s.note = 'Les cartographes ont utilisé cet outil pendant trois siècles pour copier des cartes.'
    return s

def c5():
    s = Atelier('La feuille épinglée', bois())
    s.mat('Une seule punaise explique ce qu’une matrice 3 × 3 ne saura jamais faire.', ('feuille transparente', g(-45, -40, '<path d="M0,0 H90 V80 H0Z" fill="#e6eef5" fill-opacity=".8" stroke="#9fb3c5"/>'), 1), ('punaise', punaise(), 1), ('planche', carton_(100, 66), 1), ('feutre', g(-25, 25, feutre()), 1))
    F = lambda: '<rect x="-110" y="-110" width="220" height="220" fill="#dbe8f4" fill-opacity=".75" stroke="#8fa9c0"/>' + lig('M-100,0 H100 M0,-100 V100', '#8fa9c0', 1.5) + g(60, -52, heros(.55))
    s.etape('L’origine', 'Plante la punaise en O', 'Dessine le héros sur la feuille, à côté. La punaise tient le point O = (0, 0).', m='O = origine du repère')
    s.o('f', F(), 250, 210, .3); s.o('p', punaise(), 250, 210, 1.6); s.mot(228, 240, 'O', 2.2, R_, 18)
    s.etape('Tourner', 'Tourne la feuille', 'Le héros voyage, O ne bouge pas.', m='f(0) = 0 pour une rotation')
    s.rot('f', 90, .5, 2); s.rot('f', 0, 3.6, 1.4)
    s.etape('Grandir', 'Agrandis à la photocopieuse', 'Tout s’éloigne de O, sauf O lui-même. Toute matrice garde l’origine en place.', m='M × 0 = 0, toujours')
    s.ech('f', 1.45, .5, 1.6); s.ech('f', 1, 3.6, 1.2)
    s.etape('Avancer', 'Essaie de glisser la feuille', '!La punaise bloque tout.\nPour avancer, il faut l’arracher : la translation déplace aussi O. Elle est affine, pas linéaire.', m='f(x) = x + a, donc f(0) = a ≠ 0')
    s.va('f', 262, 210, .5, .2); s.va('f', 250, 210, .7, .2); s.va('f', 262, 210, .9, .2); s.va('f', 250, 210, 1.1, .2); s.va('p', 250, 60, 2, .8); s.off('p', dt=2.6); s.va('f', 450, 170, 3.2, 1.6); s.mot(450, 330, 'O a bougé', 5, R_, 19)
    s.note = 'C’est le problème que la question 6 contourne avec une astuce de prestidigitateur.'
    return s

def c6():
    s = Atelier('Le jeu de cartes poussé', table())
    s.mat('Un paquet de cartes transforme un « cisaillement » en déplacement. C’est l’astuce des moteurs de jeu.', ('jeu de cartes', ''.join(g(0, 16 - i * 4, rec(76, 6, '#fff', 2, '#888', relief=False)) for i in range(9)), 1), ('feutre', g(-25, 25, feutre()), 1), ('petit héros de papier', heros(.5), 1), ('règle', g(-70, -12, regle(300), .47), 1))
    N = 20; Y = lambda i: 312 - i * 8
    s.etape('La pile', 'Pose le paquet bien droit', 'La carte du bas est l’étage 0, celle du haut l’étage 1.\nTrace un trait vertical sur la tranche.', m='nouvelle coordonnée w, de 0 à 1')
    for i in range(N): s.o(f'c{i}', rec(170, 7, '#fff', 1.5, '#7d828a', relief=False) + rec(5, 7, R_, 0, 'none', -2.5, relief=False), 200, Y(i), .2 + i * .08, (0, -80))
    s.mot(62, 318, 'étage 0', 2.4, B_); s.mot(62, 166, 'étage 1', 2.8, O_); s.o('h', heros(.55), 200, 118, 3.4)
    s.etape('La poussée', 'Pousse le haut, tiens le bas', 'Chaque carte glisse un peu plus que celle du dessous. La carte du bas ne bouge pas : l’origine est sauve.', m='cisaillement : x ⟼ x + a × w, c’est linéaire')
    for i in range(N): s.va(f'c{i}', 200 + 200 * i / (N - 1), Y(i), .8, 2.2)
    s.va('h', 400, 118, .8, 2.2)
    s.etape('L’étage 1', 'Regarde seulement la carte du haut', 'Pour elle, w = 1 : elle a simplement avancé de a. Le héros se tient là, il croit avoir marché.', m='(x, y, z, 1) ⟼ (x + a, y + b, z + c, 1)')
    s.off(*[f'c{i}' for i in range(N - 1)], dt=.5, a=.25); s.f(vec(200, 60, 392, 60, O_, 6) + etiq(296, 44, 'a', O_, 20), 1.4)
    s.etape('La matrice', 'Range le pas dans la 4e colonne', 'La diagonale garde le point, la dernière colonne ajoute le déplacement, le 1 en bas garde l’étage.', m='matrice 4 × 4 de translation')
    s.o('m', grille([[1, 0, 0, 'a'], [0, 1, 0, 'b'], [0, 0, 1, 'c'], [0, 0, 0, 1]], 38, 19, lambda i, j, v: '#ffe2c6' if j == 3 and i < 3 else '#fff'), 545, 210, .5)
    s.note = 'En deux dimensions, il faut trois coordonnées ; en trois dimensions, il en faut quatre.'
    return s

def c7():
    s = Atelier('Les deux robots de papier', '')
    U = 44; W = lambda x, y: (320 + x * U, 210 - y * U)
    ro = lambda col: rec(38, 38, col, 7) + pol('M0,-32 L11,-18 H-11Z', col) + rond(4, '#fff', 'none', -8, -4) + rond(4, '#fff', 'none', 8, -4)
    s.mat('Deux robots, les deux mêmes ordres, donnés à l’envers. Où arrivent-ils ?', ('robot de papier', ro(B_), 2), ('carte « tourne »', fiche('⟲ quart\nde tour', 76, 54, '#efeafc', 16, C_), 2), ('carte « avance »', fiche('avance\nde 3', 76, 54, '#fdf0e2', 16, O_), 2), ('quadrillage', feuille(80, 84, True), 1))
    s.etape('Le départ', 'Place les deux robots en O', '« Tourner » veut dire tourner autour de O. « Avancer » veut dire 3 cases vers la droite.', m='R : quart de tour ; T : + (3, 0)')
    s.f(''.join(lig(f'M{320+i*U},20 V380', '#ddd6f3', 1.2) for i in range(-7, 8)) + ''.join(lig(f'M8,{210+i*U} H632', '#ddd6f3', 1.2) for i in range(-4, 4)) + rond(5, '#333', 'none', 320, 210) + T(306, 232, 'O', 16), .1); s.o('b', ro(B_), 320, 210, .5); s.o('r', ro(O_), 320, 210, 1.4, (0, 60))
    s.etape('Le bleu', 'Tourne, puis avance', 'Il tourne sur place, puis glisse de 3 à droite : il finit en (3, 0), le nez vers la gauche.', m='M = T × R : R d’abord')
    s.o('k1', fiche('⟲', 50, 44, '#efeafc', 26, C_) + g(60, 0, fiche('+3', 50, 44, '#fdf0e2', 22, O_)), 480, 60, .2); s.rot('b', -90, .6); s.va('b', *W(3, 0), 2.4, 1.4); s.mot(*(W(3, 0)[0], 258), 'T × R', 4, B_, 18)
    s.etape('L’orange', 'Avance, puis tourne', 'Il glisse d’abord en (3, 0), puis tourne autour de O : il finit en (0, 3).', m='M = R × T : T d’abord')
    s.o('k2', fiche('+3', 50, 44, '#fdf0e2', 22, O_) + g(60, 0, fiche('⟲', 50, 44, '#efeafc', 26, C_)), 90, 60, .2); s.va('r', W(3, 0)[0], 210, .6, 1.2); s.suit('r', [(320 + 3 * U * math.cos(i * math.pi / 32), 210 - 3 * U * math.sin(i * math.pi / 32)) for i in range(1, 17)], 2.4, 1.6); s.rot('r', -90, 2.4, 1.6); s.mot(400, 84, 'R × T', 4.4, O_, 18)
    s.etape('L’économie', 'Multiplie les matrices une fois', 'Le jeu calcule M = T × R une seule fois, puis l’applique à tous les sommets.\nMais dans le bon ordre !', m='T × R ≠ R × T : produit non commutatif')
    s.f(lig(f'M{W(3,0)[0]-24},{W(3,0)[1]-24} L344,102', R_, 4, 'stroke-dasharray="8 6"') + etiq(420, 150, '≠', R_, 26), .6)
    s.note = 'Mettre ses chaussettes puis ses chaussures : là aussi, l’ordre compte.'
    return s

def c8():
    s = Atelier('La vitre du peintre', '<rect width="640" height="400" fill="#f3efe4"/><path d="M0,330 H640" stroke="#c7ab7c" stroke-width="3"/>')
    s.mat('Dürer dessinait en perspective avec une vitre et un fil. Ta carte graphique fait la même chose.', ('cadre et film transparent', rec(70, 84, 'none', 3, BR, tw=8, relief=False) + rec(62, 76, '#cfeaf9', 0, 'none', relief=False).replace('fill="#cfeaf9"', 'fill="#cfeaf9" fill-opacity=".5"'), 1), ('feutre effaçable', g(-25, 25, feutre()), 1), ('cube de carton', cube(60, V_), 1), ('fil', ficelle(), 1), ('bouchon percé (l’œil)', oeil(), 1))
    E = (60, 190); C3 = [(500, 150), (560, 175), (500, 290), (560, 315)]; X = 270
    s.etape('Modèle', 'Pose le cube où tu veux', 'Le cube a ses propres mesures. La première matrice le place dans la pièce.', m='matrice « modèle »')
    s.o('c', pol('M500,150 L560,175 V315 L500,290Z', V_) + pol('M560,175 L600,150 V285 L560,315Z', '#1f7a4d') + pol('M500,150 L545,128 L600,150 L560,175Z', '#7fd0a0'), 0, 0, .4)
    s.etape('Vue', 'Place l’œil', 'Un bouchon percé fixe le point de vue. Bouger la caméra ou bouger le monde, c’est pareil.', m='matrice « vue »')
    s.o('o', oeil(), *E, .4, (-60, 0), 1.2); s.mot(E[0], 246, 'caméra', 1.6)
    s.etape('Projection', 'Tends un fil par coin', 'Du coin du cube jusqu’à l’œil. Marque l’endroit où le fil traverse la vitre.', m='matrice « projection » : x′ = x ÷ z', p='la lumière va en ligne droite')
    s.o('v', pol(f'M{X-26},70 L{X+26},40 V320 L{X-26},350Z', '#cfeaf9', BR, 6).replace('fill="#cfeaf9"', 'fill="#cfeaf9" fill-opacity=".45"'), 0, 0, .2, (0, -60)); Q = []
    for i, p in enumerate(C3 + [(600, 150), (600, 285), (545, 128)]):
        k_ = (X - E[0]) / (p[0] - E[0]); q = (X + (p[0] - 550) * .28, E[1] + (p[1] - E[1]) * k_); Q.append(q)
        if i < 4: s.tr(f'M{p[0]},{p[1]} L{q[0]:.0f},{q[1]:.0f} L{E[0]+14},{E[1]}', '#b98d58', 1.4 + i * 1, .9, 700, 2.2); s.f(rond(4.5, R_, '#fff', q[0], round(q[1])), 2.1 + i * 1)
    s.etape('L’image', 'Relie les points sur la vitre', 'Un petit cube apparaît, plat et pourtant en relief. Plus l’objet est loin, plus il est petit.', m='écran = Projection × Vue × Modèle × point')
    a, b, c, d, e, f, h = [f'{x:.0f},{y:.0f}' for x, y in Q]; s.tr(f'M{a} L{b} L{d} L{c}Z M{b} L{e} L{f} L{d} M{a} L{h} L{e}', R_, .4, 3, 700, 3.5); s.mot(X, 380, 'trois matrices, une image', 3.4, C_)
    s.note = 'La gravure de Dürer date de 1525. Les cartes graphiques font ce calcul des milliards de fois par seconde.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
