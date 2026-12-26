"""Projet 15, le risque d'une action en bourse."""
from bib import *
import random
def zig(n, graine, p=.5):
    rd = random.Random(graine); L = [0]
    for _ in range(n): L.append(L[-1] + (1 if rd.random() < p else -1))
    return L
def zigf(n, fin):
    for q in range(20000):
        L = zig(n, q)
        if L[-1] == fin and max(L) < 8 and min(L) > -8: return L

def c1():
    s = Atelier('Pile je monte, face je descends', '')
    s.mat('Une pièce, un papier quadrillé : tu viens de fabriquer un cours de bourse.', ('pièce', piece('P'), 1), ('papier quadrillé', feuille(80, 84, True), 1), ('crayon', g(-30, 38, crayon(), .9), 1))
    L = zigf(25, -3); X, Y = lambda i: 60 + i * 21, lambda v: 200 - v * 17
    s.etape('La feuille', 'Trace un axe', 'Vers la droite, les jours. Vers le haut, les gains en pourcentage.', m='départ : S₀ = 0'); s.f(rec(560, 330, '#fdfdf8', 4, '#b9bfc9', 44, 34, relief=False) + ''.join(lig(f'M44,{y} H604', '#e2ebf3', 1) for y in range(47, 364, 17)) + lig('M44,200 H604', '#5b6880', 2.5) + T(585, 194, 'jours', 14), .2)
    s.etape('Un lancer', 'Lance la pièce', 'Pile : un carreau vers le haut, +1 %. Face : un carreau vers le bas.', m='X₁ = ±1 %'); s.o('p', piece('P', 26), 320, 372, .3); s.tr(f'M{X(0)},{Y(0)} L{X(1)},{Y(L[1])} L{X(2)},{Y(L[2])}', C_, 2, 1.6, 100, 5)
    s.etape('25 lancers', 'Continue', 'Une ligne en zigzag apparaît. Montre-la à un adulte : il croira voir une vraie action.', m='Sₙ = X₁ + X₂ + … + Xₙ', d=8); s.tr('M' + ' L'.join(f'{X(i)},{Y(v)}' for i, v in enumerate(L) if i > 1), C_, .4, 6, 900, 5); [s.ech('p', 1.0 if i % 2 else .55, .4 + i * .4, .38) for i in range(15)]
    s.etape('Un autre monde', 'Recommence', 'Mêmes règles, tout autre dessin. Rien, dans la première ligne, n’annonçait la seconde.', m='marche aléatoire'); L2 = zigf(25, 5); s.tr('M' + ' L'.join(f'{X(i)},{Y(v)}' for i, v in enumerate(L2)), O_, .4, 4.5, 900, 5)
    s.note = 'Une pièce n’a pas de mémoire : après cinq « pile », le sixième reste à une chance sur deux.'
    return s

def c2():
    s = Atelier('La balance des lancers', table())
    s.mat('Les gains d’un côté, les pertes de l’autre. Pour qui penche la balance ?', ('balance', g(0, -20, plateaux() + fleau(60), .5), 1), ('jeton +1', jeton('+1', V_, 18), 10), ('jeton −1', jeton('−1', R_, 18), 10))
    s.etape('La balance', 'Pose-la bien droite', 'À gauche les gains, à droite les pertes.', m='E = somme des gains × probabilités'); s.o('p', plateaux(), 320, 180, .2)
    def tas(c, n, t0, p): return ''.join(f'<g opacity="0">{appear(t0 + i * p)}{g(-26 + (i % 3) * 26, 36 - (i // 3) * 20, jeton(c, V_ if c == "+1" else R_, 13, size=12))}</g>' for i in range(n))
    T0 = 8.0
    s.o('f', lambda: fleau(150, tas('+1', 6, A, .5), tas('−1', 6, A + .25, .5)), 320, 180, .4)
    s.etape('Empile', 'Range tes lancers', 'À peu près autant de chaque côté. Elle hésite, puis s’équilibre.', m='½ × (+1 %) + ½ × (−1 %) = 0'); A = s.t + .4; [s.rot('f', a, .6 + i * .7, .6) for i, a in enumerate((-9, 6, -6, 4, -2, 0))]
    s.etape('Le piège', '« En moyenne rien »', 'Deux joueurs. Le premier ne joue pas : 0. Le second gagne ou perd 1 000 € : en moyenne, 0 aussi.', m='même espérance, vie très différente'); s.o('a', perso(B_, nom='0 €'), 80, 250, .4); s.o('b', perso(O_, nom='± 1 000 €'), 560, 250, 1.2)
    s.etape('Ce qui manque', 'Il faut un deuxième nombre', 'La moyenne dit où est le centre. Il faut aussi dire de combien on s’en écarte.', m='espérance + dispersion'); s.f(lig('M560,170 V130 M560,170 V205', R_, 0) + vec(608, 222, 608, 150, V_, 5) + vec(608, 230, 608, 284, R_, 5), .5)
    s.note = 'Un casino, lui, a une espérance légèrement négative pour toi : c’est tout son métier.'
    return s

def c3():
    s = Atelier('Les carrés des écarts', '')
    s.mat('Chaque écart devient un carré de papier. La moyenne des carrés, c’est la variance.', ('carré de papier vert', rec(50, 50, V_, 2), 4), ('carré de papier rouge', rec(50, 50, R_, 2), 4), ('règle', g(-70, -12, regle(300), .47), 1), ('ciseaux', ciseaux(), 1))
    E_ = [1, -2, 1, 2, -1, -1]; X = lambda i: 80 + i * 92; u = 38
    s.etape('Les écarts', 'Trace six jours', 'Certains montent, d’autres descendent. La somme des écarts fait zéro : elle ne sert à rien !', m='1 − 2 + 1 + 2 − 1 − 1 = 0'); s.f(lig('M40,130 H610', '#5b6880', 3) + T(600, 154, 'moyenne', 14), .2)
    for i, e in enumerate(E_): s.f(vec(X(i), 130, X(i), 130 - e * u, V_ if e > 0 else R_, 7), .6 + i * .6)
    s.etape('Les carrés', 'Construis un carré sur chaque écart', 'Un carré est toujours positif : les hausses et les baisses ne s’annulent plus.', m='(−2)² = 4')
    for i, e in enumerate(E_): w = abs(e) * u * .9; s.o(f'c{i}', rec(w, w, V_ if e > 0 else R_, 2, y=-w, relief=False, op=.8), X(i), 330, .3 + i * .5)
    s.f(lig('M40,331 H610', '#5b6880', 2), .2)
    s.etape('La moyenne', 'Répartis la surface', '1 + 4 + 1 + 4 + 1 + 1 = 12. Divisé par 6 : un carré d’aire 2.', m='variance = 12 ÷ 6 = 2')
    for i in range(6): s.off(f'c{i}', dt=.6 + i * .1, a=.15); w = math.sqrt(2) * u * .9; s.o(f'm{i}', rec(w, w, C_, 2, y=-w, relief=False), X(i), 330, 1 + i * .3)
    s.etape('L’écart-type', 'Mesure le côté', 'Le côté du carré moyen : 1,41 %. On revient dans l’unité de départ.\nPour notre pièce, tous les écarts valent 1 : σ = 1 % par jour.', m='σ = √variance'); s.f(vec(X(2) - w / 2, 350, X(2) + w / 2, 350, O_, 5), .4); s.mot(X(2), 376, 'σ = √2 ≈ 1,41 %', .9, O_)
    s.note = 'Sur une action très agitée, σ peut dépasser 3 % par jour.'
    return s

def c4():
    s = Atelier('L’équerre du temps', '<rect width="640" height="400" fill="#f7faf1"/>')
    s.mat('Les risques ne s’ajoutent pas bout à bout : ils se posent à angle droit.', ('baguette de 1 dm', brochette(60), 2), ('équerre', equerre(), 1), ('règle', g(-70, -12, regle(300), .47), 1), ('gommette', rond(10, O_, '#fff'), 25))
    s.etape('Deux jours', 'Pose deux baguettes à angle droit', 'Un jour, un jour. La diagonale : 1,41, pas 2.', m='√(1² + 1²) = √2'); s.tr('M80,300 H180', B_, .4, .8, 120, 9); s.tr('M180,300 V200', B_, 1.4, .8, 120, 9); s.tr('M80,300 L180,200', O_, 2.6, 1, 160, 6); s.mot(100, 226, '√2', 3.6, O_, 18)
    s.etape('L’escargot', 'Ajoute un jour après l’autre', 'Toujours une baguette de longueur 1, à angle droit de la diagonale.', m='longueur après n jours : √n', d=9)
    s.f(rec(200, 150, '#f7faf1', 0, 'none', 60, 170, relief=False), 0); u = 50; cx, cy = 400, 200; a, P = 0., [(cx + u, cy)]
    for n in range(1, 25): a += math.atan(1 / math.sqrt(n)); r = u * math.sqrt(n + 1); P.append((cx + r * math.cos(a) * .72, cy - r * math.sin(a) * .72))
    P[0] = (cx + u * .72, cy)
    for n in range(1, 25): s.f(pol(f'M{cx},{cy} L{P[n-1][0]:.0f},{P[n-1][1]:.0f} L{P[n][0]:.0f},{P[n][1]:.0f}Z', ['#d9e8fa', '#e8e0fa', '#fde8d3', '#ddf1e4'][n % 4], '#6a7690', 1.5), .3 + n * .3)
    s.etape('25 jours', 'Mesure la dernière diagonale', '25 baguettes, mais une distance de 5 seulement : les hausses et les baisses se compensent en partie.', m='√25 = 5 ⟹ σ = 5 %'); s.tr(f'M{cx},{cy} L{P[24][0]:.0f},{P[24][1]:.0f}', R_, .5, 1.6, 300, 7); s.mot(110, 120, '25 jours : 5 %', 2.2, R_, 20)
    s.etape('La règle', 'Retiens la racine', 'Pour doubler l’incertitude, il faut attendre quatre fois plus longtemps.', m='σₙ = σ₁ × √n'); s.lit(110, 190, [(.6, '4 j : 2 %'), (2.2, '9 j : 3 %'), (3.8, '100 j : 10 %')], 24, C_)
    s.note = 'Cette figure s’appelle l’escargot de Pythagore, ou spirale de Théodore.'
    return s

def c5():
    s = Atelier('La cloche de grains', '')
    s.mat('Verse du riz dans un entonnoir à clous : la même forme revient toujours.', ('entonnoir', entonnoir(), 1), ('riz', ''.join(f'<ellipse cx="{(i*37)%60-30}" cy="{(i*23)%36-18}" rx="5" ry="2" fill="#f4ecd8" stroke="#b9a97c" transform="rotate({i*40} {(i*37)%60-30} {(i*23)%36-18})"/>' for i in range(16)), 1), ('peigne de séparations', ''.join(rec(4, 60, 'url(#bois)', 1, '#9a7338', x=-44 + i * 14, y=-30, relief=False) for i in range(7)), 1))
    C = [math.comb(10, k_) for k_ in range(11)]; X = lambda k_: 95 + k_ * 45; H = lambda k_: C[k_] / 252 * 190
    s.etape('Les cases', 'Aligne onze cases', 'Une case par résultat final, de très mauvais à très bon.', m='résultats possibles'); s.f(''.join(rec(4, 210, 'url(#bois)', 1, '#9a7338', 95 + (k_ - .5) * 45 - 2, 140, relief=False) for k_ in range(12)) + lig('M68,350 H572', BR, 6) + T(95, 376, 'grosse perte', 14, R_) + T(320, 376, '0', 16) + T(540, 376, 'gros gain', 14, V_), .3)
    s.etape('Les grains', 'Verse', 'Chaque grain tombe au hasard à gauche ou à droite, dix fois de suite.', m='somme de petits hasards', d=8); s.o('e', entonnoir(80), 320, 50, .2)
    s.libre(lambda t: ''.join(f'<rect x="{X(k_)-20}" width="40" fill="#e9d9a8" stroke="#b9a97c" y="350" height="0">{anim("y", [(t + 1, 350), (t + 7, 347 - H(k_))])}{anim("height", [(t + 1, 0), (t + 7, H(k_))])}</rect>' for k_ in range(11))); s.f(lig('M320,90 V340', '#d9c68a', 5, 'stroke-dasharray="4 5"'), .8, 7)
    s.etape('La cloche', 'Trace le contour', 'Beaucoup de grains au milieu, presque aucun aux bords.', m='loi normale N(0 ; 5 %)'); s.tr('M' + ' L'.join(f'{x},{347-192*math.exp(-((x-320)/45)**2/5):.0f}' for x in range(70, 571, 10)), C_, .4, 3, 800, 6)
    s.etape('Les bornes', 'Marque un écart-type', 'Entre −5 % et +5 % : environ deux grains sur trois. Entre −10 % et +10 % : 95 sur 100.', m='68 % et 95 %'); d_ = 71; s.f(''.join(lig(f'M{x},130 V350', c, 3, 'stroke-dasharray="7 5"') for x, c in ((320 - d_, O_), (320 + d_, O_), (320 - 2 * d_, R_), (320 + 2 * d_, R_))) + etiq(320 - d_, 120, '−5 %', O_, 15) + etiq(320 + d_, 120, '+5 %', O_, 15) + etiq(320 - 2 * d_, 120, '−10 %', R_, 15) + etiq(320 + 2 * d_, 120, '+10 %', R_, 15), .5)
    s.note = 'Additionne assez de petits hasards indépendants : tu obtiens toujours une cloche.'
    return s

def c6():
    s = Atelier('Les vingt cartes du futur', table())
    s.mat('Vingt futurs possibles, rangés du pire au meilleur. Où mets-tu la barrière ?', ('carte « futur »', fiche('−3 €', 60, 40), 20), ('barrière en carton', rec(8, 70, R_, 2), 1), ('billet de 100 €', rec(84, 44, '#bfe0c4', 3, '#4c8a5a', relief=False) + T(0, 7, '100', 20, '#2c6a3a'), 1))
    q = [-11.8, -7.2, -5.8, -4.7, -3.8, -3, -2.3, -1.6, -.9, -.3, .3, .9, 1.6, 2.3, 3, 3.8, 4.7, 5.8, 7.2, 11.8]
    s.etape('Les futurs', 'Tire vingt résultats sur 25 jours', 'Pour 100 € placés, chaque carte dit le gain ou la perte.', m='X suit N(0 ; 5 €)'); import random as r_; Z = list(range(20)); r_.Random(2).shuffle(Z)
    P = lambda i: (62 + (i % 10) * 57, 100 + (i // 10) * 90)
    for i, v in enumerate(q): s.o(f'c{i}', fiche(f'{v:+.1f}'.replace('.', ',').replace('-', '−'), 50, 56, '#fdecec' if v < 0 else '#e9f7ee', 15, R_ if v < 0 else V_), *P(Z[i]), .2 + Z[i] * .2)
    s.etape('Le tri', 'Range-les du pire au meilleur', 'Les grosses pertes à gauche de la première ligne.', m='quantiles')
    for i in range(20): s.va(f'c{i}', *P(i), .6 + i * .1, 1.6)
    s.etape('La barrière', 'Isole une carte sur vingt', 'Une sur vingt, c’est 5 %. La barrière tombe vers −8,2 €.', m='1,645 × 5 % ≈ 8,2 %'); s.o('b', rec(9, 84, R_, 2), 91, 100, .6, (0, -80)); s.mot(130, 40, 'seuil : −8,2 €', 1.4, R_, 19)
    s.etape('La phrase', 'Dis-le correctement', '« Il y a 5 % de chances de perdre plus de 8,20 € en 25 jours. »\n!Cela ne dit pas combien tu perds quand la barrière cède.', m='VaR à 95 %'); s.o('f', fiche('VaR 95 % = 8,20 €', 230, 50, '#efeafc', 22, C_), 320, 360, .6); s.ech('c0', 1.25, 1, .5)
    s.note = 'Beaucoup de banques ont regardé ce seul nombre avant la crise de 2008.'
    return s

def c7():
    s = Atelier('Le grain de pollen', '')
    s.mat('Une grosse balle bousculée par des milliers de petites : voilà le mouvement brownien.', ('grosse balle légère', ballon(J_, 26), 1), ('petite bille', bille(B_, 9), 30), ('plateau à rebords', rec(100, 60, '#fff', 4, '#7fa9c4', 0, 0, relief=False).replace('x="0.0"', 'x="-50"').replace('y="0.0"', 'y="-30"'), 1), ('téléphone pour filmer', g(0, 0, telephone(), .6), 1))
    rd = random.Random(6)
    s.etape('Le plateau', 'Lâche les petites billes', 'Elles filent dans tous les sens, comme les molécules d’eau.', p='agitation thermique'); s.f(rec(600, 360, '#eaf5fb', 10, '#7fa9c4', 20, 20, relief=False), .1)
    for i in range(22): s.o(f'm{i}', rond(6, B_, 'none'), rd.randint(50, 590), rd.randint(50, 350), .3 + i * .05, None)
    def agite(dt, n, d):
        for i in range(22): s.suit(f'm{i}', [(rd.randint(40, 600), rd.randint(40, 360)) for _ in range(n)], dt, d)
    agite(1.6, 5, 4.6)
    s.etape('Le pollen', 'Pose la grosse balle', 'Elle reçoit des petits coups de partout, jamais équilibrés.', p='chocs moléculaires'); B = [(320, 200)]
    for _ in range(150): B.append((max(80, min(560, B[-1][0] + rd.gauss(0, 13))), max(70, min(330, B[-1][1] + rd.gauss(0, 13)))))
    s.o('b', rond(20, J_, '#a87d10'), 320, 200, .3); agite(.4, 6, 6); s.suit('b', B[1:50], 1, 5.6)
    s.etape('La trace', 'Filme et relie les positions', 'Grand pas de temps : une ligne brisée. Petit pas : encore plus de zigzags, jamais de ligne lisse.', m='Δx ∝ √Δt'); agite(.2, 6, 6); s.suit('b', B[50:100], .4, 5.6); s.tr('M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in B[:100]), R_, .4, 5.8, 2600, 2.5)
    s.etape('La bourse', 'Remplace l’eau par des acheteurs', 'Des milliers d’ordres, une poussée ici, une autre là. Le cours tremble comme le grain.', m='mouvement brownien : limite de la marche aléatoire'); agite(.2, 6, 6); s.suit('b', B[100:150], .4, 5.6)
    s.note = 'Bachelier l’a utilisé pour la bourse en 1900, cinq ans avant Einstein pour le pollen.'
    return s

def c8():
    s = Atelier('Le vêtement trop court', '')
    s.mat('La cloche va presque bien. Regarde ce qui dépasse aux deux bouts.', ('cloche en tissu', pol('M-46,24 C-20,22 -16,-34 0,-34 C16,-34 20,22 46,24Z', '#cfc3f5', C_, 2), 1), ('gommette (un vrai jour)', rond(10, O_, '#fff'), 60), ('gommette rouge (un krach)', rond(12, R_, '#fff'), 3))
    F = lambda x: 330 - 220 * math.exp(-((x - 320) / 70) ** 2 / 2)
    s.etape('La cloche', 'Étale le modèle', 'Beaucoup de jours calmes, presque pas de jours fous.', m='loi normale'); s.f(axes(40, 330, 570, 300, 'variation du jour', 'nombre de jours') + '<path d="M60,330 ' + ' '.join(f'L{x},{F(x):.0f}' for x in range(60, 581, 10)) + f' L580,330Z" fill="#cfc3f5" fill-opacity=".7" stroke="{C_}" stroke-width="4"/>', .3)
    s.etape('Les vrais jours', 'Colle les jours réels', 'Au centre, ça colle bien.', m='données observées'); rd = random.Random(3); n = 0
    for i in range(46): x = max(190, min(450, rd.gauss(320, 58))); y = 322 - rd.random() * max(0, 318 - F(x)); s.f(rond(6, O_, '#fff', round(x), round(y)), .3 + i * .12)
    s.etape('Les bouts', 'Ajoute les krachs', 'Octobre 1987 : −20 % en un jour. La cloche disait : une fois en des milliards d’années.', m='≈ 20 écarts-types : « impossible »'); s.o('k', rond(11, R_, '#fff'), 72, 312, .6, (0, -160)); s.o('k2', rond(9, R_, '#fff'), 118, 316, 1.6, (0, -160)); s.o('k3', rond(9, R_, '#fff'), 560, 316, 2.4, (0, -160)); s.mot(110, 270, '1987', 1.2, R_, 18)
    s.etape('La leçon', 'Garde le modèle, avec prudence', 'Les vraies queues sont plus épaisses. Un bon modèle est utile ; le croire parfait est dangereux.', m='queues épaisses'); s.tr('M60,314 C120,312 170,306 200,270', R_, .5, 1.4, 250, 5); s.tr('M580,314 C520,312 470,306 440,270', R_, 1.6, 1.4, 250, 5)
    s.note = '« Tous les modèles sont faux, certains sont utiles », disait le statisticien George Box.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
