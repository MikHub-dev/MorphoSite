"""Projet 17, ouvrir une nouvelle route."""
from bib import *
herbe = '<rect width="640" height="400" fill="#dfeccf"/>'
def rt(d, w=34): return lig(d, '#6d7480', w) + lig(d, '#fff', 2, 'stroke-dasharray="12 10"')
A, B, Cc, D = (70, 200), (570, 200), (320, 70), (320, 330)
pan = lambda p, n: f'<circle cx="{p[0]}" cy="{p[1]}" r="24" fill="#fff" stroke="{ENC}" stroke-width="3"/>' + T(p[0], p[1] + 8, n, 22)
L = lambda *P: 'M' + ' L'.join(f'{x},{y}' for x, y in P)
def reseau(cd=False): return rt(L(A, Cc, B)) + rt(L(A, D, B)) + (rt(L(Cc, D), 26).replace('#6d7480', V_) if cd else '') + pan(A, 'A') + pan(B, 'B') + pan(Cc, 'C') + pan(D, 'D')
def flotte(s, pre, voies, dt, dur, n):
    for i in range(n): P = voies[i % len(voies)]; s.o(f'{pre}{i}', voiture([R_, B_, O_, C_, J_][i % 5]), *P[0], dt + i * .35, None, e=.55); s.suit(f'{pre}{i}', P[1:], dt + i * .35 + .1, dur); s.off(f'{pre}{i}', dt=dt + i * .35 + dur, dur=.2)

def c1():
    s = Atelier('Les deux caisses du magasin', '<rect width="640" height="400" fill="#f3eee6"/>')
    s.mat('Quelle file choisir ? Ça dépend de celle que les autres choisissent.', ('figurine', g(0, -5, perso(B_), .8), 6), ('caisse', boite('caisse', 90, 60), 2), ('minuteur', chrono(), 1))
    s.etape('Les caisses', 'Ouvre deux caisses', 'Aucune file : le choix est libre.', m='deux stratégies : gauche ou droite'); s.o('a', boite('caisse 1', 120, 70), 170, 60, .3); s.o('b', boite('caisse 2', 120, 70), 460, 60, .8)
    s.etape('La ruée', 'Tout le monde va à gauche', 'Elle est plus près. Six personnes, six minutes d’attente.', m='temps = nombre de personnes'); P = [(110 + (i % 2) * 110, 150 + (i // 2) * 74) for i in range(6)]
    for i, p in enumerate(P): s.o(f'p{i}', perso([B_, V_, C_, O_][i % 4]), *p, .3 + i * .5, (-60, 60), e=.7)
    s.etape('Les malins', 'Certains changent de file', 'À droite, c’est vide ! Mais chaque arrivée la rend moins intéressante.', m='mon meilleur choix = f(choix des autres)')
    for q, i in enumerate((4, 5, 3)): s.va(f'p{i}', 400 + (q % 2) * 110, 150 + (q // 2) * 74, .5 + q * 1.6, 1.2)
    s.etape('Le calme', 'Trois et trois', 'Plus personne ne gagne à bouger. La dernière personne arrivée hésite : les deux se valent.', m='équilibre : 3 = 3'); s.f(etiq(170, 385, '3 minutes', V_, 18) + etiq(460, 385, '3 minutes', V_, 18), .6)
    s.note = 'Le GPS de chacun joue ce jeu sans arrêt avec celui des autres.'
    return s

def c2():
    s = Atelier('Le damier des deux suspects', bois())
    s.mat('Deux suspects, deux salles, quatre fins possibles. On les range dans un carré.', ('case en papier', rec(56, 56, '#fff', 2, '#8b9098', relief=False), 4), ('figurine bleue', g(0, -5, perso(B_), .8), 1), ('figurine orange', g(0, -5, perso(O_), .8), 1), ('allumette (1 an)', rec(70, 6, '#e9c891', 2, '#9a7338', relief=False) + rond(6, R_, 'none', 35), 20))
    X, Y = [270, 440], [150, 300]
    s.etape('Les choix', 'Écris les choix sur les bords', 'Bleu choisit la ligne. Orange choisit la colonne. Ils ne peuvent pas se parler.', m='ensemble de stratégies de chacun')
    s.f(rec(340, 300, '#fff', 4, '#5b6880', 185, 75, 2, False) + lig('M355,75 V375 M185,225 H525', '#5b6880', 2) + T(270, 62, 'orange se tait', 15, O_) + T(440, 62, 'orange dénonce', 15, O_) + T(178, 155, 'bleu se tait', 15, B_, a='end') + T(178, 305, 'bleu dénonce', 15, B_, a='end'), .3); s.o('b', perso(B_), 60, 225, .6, e=.9); s.o('o', perso(O_), 585, 130, .9, e=.9)
    G = [[(1, 1), (10, 0)], [(0, 10), (5, 5)]]
    def cas(i, j, dt): b, o = G[i][j]; s.f(T(X[j] - 36, Y[i] - 32, b, 28, B_) + T(X[j] + 36, Y[i] - 32, o, 28, O_) + ''.join(lig(f'M{X[j]-62+k_*6},{Y[i]-14} v24', B_, 3) for k_ in range(b)) + ''.join(lig(f'M{X[j]+8+k_*6},{Y[i]-14} v24', O_, 3) for k_ in range(o)), dt)
    s.etape('La confiance', 'Remplis la case « se tait, se tait »', 'Un an chacun : on n’a presque rien contre eux.', m='case (1, 1) = (1 an, 1 an)'); cas(0, 0, .5)
    s.etape('La trahison', 'Remplis les deux coins', 'Celui qui dénonce sort libre. L’autre prend dix ans.', m='(0, 10) et (10, 0)'); cas(1, 0, .5); cas(0, 1, 2)
    s.etape('La méfiance', 'Dernière case', 'Les deux dénoncent : cinq ans chacun.', m='tableau complet : matrice des gains'); cas(1, 1, .5)
    s.note = 'Quatre cases suffisent pour décrire un conflit entre deux personnes, deux magasins ou deux pays.'
    return s

def c3():
    s = Atelier('La bille dans le bol à quatre places', '<rect width="640" height="400" fill="#f7f3ea"/>')
    s.mat('Fais glisser le pion tant que quelqu’un gagne à bouger. Où s’arrête-t-il ?', ('tableau de la question 2', grille([[1, 10], [0, 5]], 32, 15), 1), ('pion', jeton('', R_, 20), 1), ('flèche bleue', vec(-30, 0, 30, 0, B_, 6), 2), ('flèche orange', vec(-30, 0, 30, 0, O_, 6), 2))
    X, Y = [210, 430], [110, 290]; N = [['se taire\nse taire', 'se taire\ndénoncer'], ['dénoncer\nse taire', 'dénoncer\ndénoncer']]; W = [['1 an / 1 an', '10 ans / 0'], ['0 / 10 ans', '5 ans / 5 ans']]
    s.etape('Le départ', 'Pose le pion sur « se taire »', 'Un an chacun. Ça semble parfait pour tous les deux.', m='profil de stratégies'); s.f(''.join(g(X[j], Y[i], rec(170, 120, '#fff', 8, '#8b9098', relief=False) + T(0, -34, W[i][j], 17)) for i in range(2) for j in range(2)), .2); s.o('p', jeton('', R_, 22), X[0], Y[0] + 14, 1)
    s.etape('Bleu réfléchit', 'Et si je dénonce tout seul ?', 'Je passe de 1 an à 0. Je bouge !', m='meilleure réponse de Bleu'); s.f(vec(X[0], 178, X[0], 222, B_, 8), .4); s.va('p', X[0], Y[1] + 14, 1.4, 1.4)
    s.etape('Orange réfléchit', 'Dix ans ? Je dénonce aussi', 'De 10 ans à 5. Il bouge à son tour.', m='meilleure réponse d’Orange'); s.f(vec(300, Y[1], 340, Y[1], O_, 8), .4); s.va('p', X[1], Y[1] + 14, 1.4, 1.4)
    s.etape('Coincés', 'Qui veut encore bouger ?', 'Seul, personne n’y gagne : c’est l’équilibre de Nash. Pourtant, « se taire » était mieux pour les deux !', m='point fixe : meilleure réponse(s*) = s*'); s.f(f'<rect x="{X[1]-88}" y="{Y[1]-63}" width="176" height="126" rx="10" fill="none" stroke="{V_}" stroke-width="6"/>', .5); s.mot(X[1], 376, 'équilibre', 1.2, V_, 20)
    s.note = 'Pollution, course aux prix, dopage : beaucoup de problèmes ont exactement cette forme.'
    return s

def c4():
    s = Atelier('Les routes avant le raccourci', herbe)
    s.mat('Une vraie maquette : 40 petites voitures, deux chemins.', ('petite voiture (100 vraies)', voiture(R_), 40), ('ruban gris (route)', rec(110, 20, '#6d7480', 2) + lig('M-50,0 H50', '#fff', 2, 'stroke-dasharray="10 8"'), 4), ('panneau', fiche('45 min', 70, 36), 2), ('panneau « trafic »', fiche('t/100', 70, 36), 2))
    s.etape('La carte', 'Colle quatre routes', 'De A à B, on passe par C ou par D.', m='graphe : 4 sommets, 4 arêtes'); s.f(reseau(), .3)
    s.etape('Les durées', 'Pose les panneaux', 'Deux petites routes se bouchent avec le trafic. Deux grandes routes prennent toujours 45 minutes.', m='t/100 et 45'); s.o('a', fiche('t/100', 76, 34, '#fdf0e2', 18, O_), 172, 104, .4); s.o('b', fiche('45 min', 76, 34, '#e8f2fd', 18, B_), 470, 104, .9); s.o('c', fiche('45 min', 76, 34, '#e8f2fd', 18, B_), 172, 298, 1.4); s.o('d', fiche('t/100', 76, 34, '#fdf0e2', 18, O_), 470, 298, 1.9)
    s.etape('Le trafic', 'Lâche les voitures', 'Si un chemin est plus rapide, on s’y précipite… et il ralentit. Elles se partagent moitié-moitié.', m='2 000 en haut, 2 000 en bas'); flotte(s, 'v', [[A, Cc, B], [A, D, B]], .3, 2.6, 11)
    s.etape('Le temps', 'Additionne', '2 000 ÷ 100 = 20, plus 45 : 65 minutes par les deux chemins.', m='20 + 45 = 65 min'); s.o('t', fiche('65 min', 130, 54, '#e9f7ee', 28, V_), 320, 200, .6)
    s.note = 'Si 2 100 passaient en haut, ils mettraient 66 minutes, contre 64 en bas : ils reviendraient.'
    return s

def c5():
    s = Atelier('Le raccourci qui fait envie', herbe)
    s.mat('On ajoute une seule route, instantanée. Que va faire le premier conducteur malin ?', ('maquette de la question 4', rec(90, 60, '#dfeccf', 3) + lig('M-36,0 L0,-20 L36,0 L0,20Z', '#6d7480', 7), 1), ('ruban vert (nouvelle route)', rec(110, 20, V_, 2), 1), ('petite voiture', voiture(R_), 40), ('calculatrice', rec(56, 80, N_, 6) + rec(44, 18, '#b9d6bd', 2, y=-32), 1))
    s.etape('Le pont', 'Relie C à D', 'Un tunnel ultra-rapide : 0 minute.', m='nouvelle arête de coût 0'); s.f(reseau(), 0); s.f(reseau(True), .6); s.o('z', fiche('0 min', 70, 34, '#e9f7ee', 18, V_), 376, 200, 1.4)
    s.f(etiq(172, 104, 't/100', O_, 17) + etiq(470, 104, '45', B_, 17) + etiq(172, 298, '45', B_, 17) + etiq(470, 298, 't/100', O_, 17), .3)
    s.etape('Le malin', 'Un conducteur essaie', 'A, C, D, B : 20 + 0 + 20 = 40 minutes. Les autres en mettent 65 !', m='40 < 65'); flotte(s, 'm', [[A, Cc, D, B]], .5, 3.6, 1); s.mot(320, 30, 'lui : 40 min', 3.6, V_, 19, 6.7)
    s.etape('La contagion', 'Tout le monde l’imite', 'La petite route ne prend jamais plus de 40 minutes, toujours moins que 45. Ce choix gagne quoi que fassent les autres.', m='t/100 ≤ 40 < 45 : stratégie dominante'); flotte(s, 'n', [[A, Cc, D, B]], .3, 3.2, 10)
    s.etape('Les routes vides', 'Regarde les grandes routes', 'Plus personne sur les deux routes à 45 minutes.', m='équilibre : 4 000 sur A-C-D-B'); s.f(lig(L(Cc, B), '#dfeccf', 36, 'opacity=".6"') + lig(L(A, D), '#dfeccf', 36, 'opacity=".6"') + pan(A, 'A') + pan(B, 'B') + pan(Cc, 'C') + pan(D, 'D') + etiq(470, 104, 'vide', R_, 17) + etiq(172, 298, 'vide', R_, 17), .6)
    s.note = 'Chacun a raison… et c’est justement le problème.'
    return s

def c6():
    s = Atelier('Les ressorts qui remontent', '')
    s.mat('Le même paradoxe avec des ressorts : on coupe une ficelle, et le poids… monte.', ('ressort', ressort(60), 2), ('ficelle', ficelle(), 3), ('masse', masse('1 kg'), 1), ('ciseaux', ciseaux(), 1))
    s.etape('Le montage', 'Accroche ressort, ficelle, ressort', 'Une ficelle courte relie les deux ressorts. Deux ficelles longues pendent, un peu lâches.', p='ressorts en série : chacun porte tout le poids', m='allongement = poids ÷ raideur')
    s.f(rec(300, 14, 'url(#bois)', 2, '#9a7338', 170, 16, relief=False), .2)
    a = 'M320,30 ' ; r1 = g(320, 30, ressort(120, 9, 15)); s.o('s1', r1, 0, 0, .4, None); s.o('fi', lig('M320,150 V174', R_, 4), 0, 0, .8, None); s.o('s2', g(320, 174, ressort(120, 9, 15)), 0, 0, 1.2, None); s.o('l1', lig('M260,24 C230,120 285,150 318,174', '#b98d58', 3) + lig('M322,150 C380,190 372,250 322,294', '#b98d58', 3), 0, 0, 1.6, None); s.o('m', masse('1 kg', 80, 60), 320, 330, 2)
    s.etape('Le repère', 'Marque la hauteur du poids', 'Un trait au feutre sur le mur.', m='position d’équilibre'); s.f(lig('M150,360 H490', O_, 4, 'stroke-dasharray="10 7"') + T(110, 366, 'avant', 17, O_), .6)
    s.etape('La coupe', 'Coupe la ficelle du milieu', 'On retire un lien. Tout devrait tomber, non ?', p='les ressorts passent en parallèle'); s.o('ci', ciseaux(), 440, 162, .3, (120, 0)); s.va('ci', 350, 162, 1.2, .8); s.off('fi', dt=2.4, dur=.2); s.off('s1', 's2', 'l1', dt=2.6, dur=.2); s.o('n', g(290, 30, ressort(86, 9, 13)) + lig('M290,116 V262 H320', '#b98d58', 3) + lig('M350,24 V176', '#b98d58', 3) + g(350, 176, ressort(86, 9, 13)) + lig('M350,262 H320 V276', '#b98d58', 3), 0, 0, 2.7, None); s.va('m', 320, 304, 2.6, .9)
    s.etape('La surprise', 'Le poids est monté', 'Chaque ressort ne porte plus que la moitié. Retirer un lien améliore tout.\nAvec les voitures, c’est pareil à l’envers : ajouter une route fait passer de 65 à 80 minutes.', m='40 + 0 + 40 = 80 > 65'); s.f(lig('M150,334 H490', V_, 4) + T(110, 340, 'après', 17, V_) + vec(520, 362, 520, 332, V_, 6), .5)
    s.note = 'Paradoxe de Braess, 1968. L’expérience des ressorts marche vraiment, si les longueurs sont bien choisies.'
    return s

def c7():
    s = Atelier('Fermer une route pour aller plus vite', herbe)
    s.mat('Le maire a la solution : une barrière.', ('barrière', rec(110, 14, W_, 3) + ''.join(rec(16, 14, R_, 0, 'none', -50 + i * 32, -7, relief=False) for i in range(4)), 1), ('petite voiture', voiture(B_), 40), ('minuteur', chrono(), 2), ('maquette', rec(90, 60, '#dfeccf', 3) + lig('M-36,0 L0,-20 L36,0 L0,20Z M0,-20 V20', '#6d7480', 7), 1))
    s.etape('L’embouteillage', 'Chacun pour soi', 'Tous par le raccourci : 80 minutes.', m='équilibre de Nash : 80 min'); s.f(reseau(True), 0); flotte(s, 'a', [[A, Cc, D, B]], .3, 3.8, 9); s.mot(320, 28, '80 minutes', 3, R_, 21, 13.6)
    s.etape('La gêne', 'Une voiture de plus, qui paie ?', 'Elle fait perdre un tout petit peu à chacune des 4 000 autres. Elle ne le voit pas.', m='coût social = coût privé + gêne des autres'); flotte(s, 'b', [[A, Cc, D, B]], .3, 3.8, 9)
    s.etape('La barrière', 'Ferme le raccourci', 'Les conducteurs râlent, puis se répartissent.', m='on retire la stratégie dominante'); s.o('x', rec(110, 18, W_, 3) + ''.join(rec(16, 18, R_, 0, 'none', -50 + i * 32, -9, relief=False) for i in range(4)), 320, 200, .3, (0, -80)); flotte(s, 'c', [[A, Cc, B], [A, D, B]], 1.4, 2.6, 8)
    s.etape('Le résultat', 'Lis le minuteur', '65 minutes pour tous : 15 de gagnées en supprimant une route.', m='65 < 80 : optimum collectif'); s.mot(320, 28, '65 minutes', .8, V_, 21); flotte(s, 'd', [[A, Cc, B], [A, D, B]], .3, 2.6, 10)
    s.note = 'À Séoul, une autoroute urbaine a été remplacée par une rivière en 2005, sans le chaos annoncé.'
    return s

def c8():
    s = Atelier('La vente aux enveloppes', table())
    s.mat('Celui qui offre le plus gagne, mais paie le prix du deuxième. Essaie avec un gâteau.', ('gâteau à vendre', rec(80, 30, '#c98a5a', 5, y=0) + rec(80, 12, ROSE, 5, y=-12) + rond(6, R_, y=-20), 1), ('enveloppe', enveloppe('?'), 4), ('jeton (1 €)', piece('1'), 30))
    P = [('Alice', 12, C_), ('Bob', 9, B_), ('Chloé', 7, V_), ('David', 4, O_)]; X = lambda i: 95 + i * 150
    s.etape('Les offres', 'Écris ton prix en secret', 'Chacun ferme son enveloppe. Personne ne voit celle des autres.', m='valeurs privées vᵢ')
    for i, (n, v, c) in enumerate(P): s.o(f'p{i}', perso(c, nom=n), X(i), 260, .3 + i * .4); s.o(f'e{i}', enveloppe('?', 90, 58), X(i), 170, 1 + i * .4)
    s.o('g', rec(110, 40, '#c98a5a', 6, y=0) + rec(110, 16, ROSE, 6, y=-18) + rond(8, R_, y=-32), 320, 80, .3)
    s.etape('L’ouverture', 'Ouvre toutes les enveloppes', '12, 9, 7 et 4 €. Alice gagne.', m='le plus offrant : max'); 
    for i, (n, v, c) in enumerate(P): s.off(f'e{i}', dt=.5 + i * .5); s.o(f'v{i}', fiche(f'{v} €', 80, 46, '#fff', 24, c), X(i), 170, .7 + i * .5, None)
    s.va('g', X(0), 100, 4, 1.2)
    s.etape('Le prix', 'Alice paie 9 €, pas 12', 'Le prix de Bob, le deuxième. Elle gagne 3 € de satisfaction.', m='gain = 12 − 9 = 3'); s.f(rond(40, 'none', R_, X(1), 170, 5), .6); s.mot(400, 80, 'prix payé : 9 €', 1.6, R_, 22)
    s.etape('Tricher ?', 'Essaie de mentir', 'Dire 10 au lieu de 12 ne change pas le prix. Dire 8 fait perdre le gâteau. La vérité est le meilleur choix.', m='offrir sa vraie valeur : stratégie dominante'); s.o('f', fiche('dire 10 € : elle paie toujours 9 €\ndire 8 € : gâteau perdu', 320, 58, '#fdf0e2', 18, O_), 320, 356, .6)
    s.note = 'Enchère de Vickrey. Les publicités en ligne ont longtemps utilisé une variante de cette règle.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
