"""Projet 16, interpréter un test médical."""
from bib import *

def c1():
    s = Atelier('Les cartes à deux faces', table())
    s.mat('Tous les chats ont des moustaches. Mais tout ce qui a des moustaches est-il un chat ?', ('carte « chat »', fiche('chat', 60, 44), 3), ('carte « autre animal »', fiche('?', 60, 44), 12), ('ficelle (pour entourer)', ficelle(), 2))
    A = [('chat', C_)] * 3 + [('lion', O_), ('lapin', O_), ('phoque', O_), ('souris', O_), ('loutre', O_), ('chien', O_), ('rat', O_), ('tigre', O_), ('hamster', O_)]
    P = lambda i: (90 + (i % 6) * 92, 110 + (i // 6) * 110)
    s.etape('La table', 'Étale des animaux à moustaches', '3 chats, et 9 autres animaux moustachus.', m='événements « chat » et « moustaches »')
    for i, (n, c) in enumerate(A): s.o(f'a{i}', fiche(n, 78, 54, '#efeafc' if c == C_ else '#fdf0e2', 17, c), *P(i), .3 + i * .25)
    s.etape('Première question', 'Pars des chats', 'Parmi les chats, combien ont des moustaches ? Tous : 100 %.', m='P(moustaches | chat) = 1'); s.tr('M42,72 H322 V148 H42Z', C_, .5, 1.4, 800, 5); s.mot(180, 46, '3 sur 3 : 100 %', 2, C_, 19)
    s.etape('La question inverse', 'Pars des moustaches', 'Parmi les moustachus, combien sont des chats ? 3 sur 12 : 25 %.', m='P(chat | moustaches) = 0,25'); s.tr('M30,62 H610 V266 H30Z', O_, .5, 1.8, 1700, 5); s.mot(480, 292, '3 sur 12 : 25 %', 2.4, O_, 19)
    s.etape('Le test', 'Remplace les mots', 'Chat devient « malade », moustaches devient « test positif ».\n!99 % répond à la première question. Toi, tu poses la seconde.', m='P(+ | malade) ≠ P(malade | +)'); s.o('f', fiche('malade ⟶ positif : 99 %\npositif ⟶ malade : ?', 270, 58, '#fdecec', 18, R_), 320, 356, .6)
    s.note = 'Retourner la barre « | » change la question, donc la réponse.'
    return s

def c2():
    s = Atelier('Les trois tamis', '')
    s.mat('Trois nombres suffisent, mais il faut les trois. Fabrique un tamis pour chacun.', ('disque « maladie » : 1 trou sur 100', rond(36, '#e9e2ff', C_) + rond(4, C_, 'none'), 1), ('disque « détection » : 99 trous sur 100', rond(36, '#e9f7ee', V_) + ''.join(rond(4, V_, 'none', x, y) for x in (-18, 0, 18) for y in (-18, 0, 18)), 1), ('disque « erreur » : 5 trous sur 100', rond(36, '#fdf0e2', O_) + ''.join(rond(4, O_, 'none', x, y) for x, y in ((-14, -8), (12, -14), (4, 14))), 1))
    def cent(col, pl, x0, y0): return ''.join(rond(5.5, pl if f else '#fff', '#b9bfc9', x0 + (i % 10) * 15, y0 + (i // 10) * 15) for i, f in enumerate(col))
    def bloc(i, nom, col, pl, dt, x, t2): s.o(f'c{i}', fiche('', 176, 200, '#fff'), x, 170, dt); s.f(cent(col, pl, x - 67, 84) + T(x, 252, nom, 16, pl), dt + .6); s.mot(x, 300, t2, dt + 2, pl, 22)
    s.etape('La rareté', 'Combien sont malades ?', '1 personne sur 100. C’est ce qu’on sait avant tout test.', m='P(M) = 0,01'); bloc(0, 'malades', [i == 44 for i in range(100)], C_, .3, 110, '1 %')
    s.etape('La détection', 'Que fait le test chez les malades ?', 'Il en repère 99 sur 100. Un seul lui échappe.', m='sensibilité : P(+ | M) = 0,99'); bloc(1, 'malades repérés', [i != 73 for i in range(100)], V_, .3, 320, '99 %')
    s.etape('L’erreur', 'Et chez les gens sains ?', 'Il sonne quand même pour 5 sur 100 : les faux positifs.', m='P(+ | sain) = 0,05'); bloc(2, 'sains accusés à tort', [i in (7, 28, 51, 66, 92) for i in range(100)], O_, .3, 530, '5 %')
    s.etape('Ensemble', 'Garde les trois sous les yeux', 'Avec un seul de ces nombres, impossible de conclure.', m='trois données, une conclusion'); s.o('f', fiche('sans la rareté, tout calcul est faux', 330, 44, '#fdecec', 19, R_), 320, 356, .6)
    s.note = 'Demande toujours : « et combien de gens ont cette maladie ? »'
    return s

def c3():
    s = Atelier('La ville de 10 000 haricots', '')
    s.mat('Oublie les pourcentages : compte des gens, avec des haricots.', ('haricot blanc (100 personnes)', '<ellipse rx="15" ry="9" fill="#f6f1e2" stroke="#b9a97c"/>', 99), ('haricot violet (100 malades)', f'<ellipse rx="15" ry="9" fill="{C_}" stroke="#36246f"/>', 1), ('assiette', '<ellipse rx="46" ry="14" fill="#fff" stroke="#9aa0a8" stroke-width="2"/>', 4))
    hb = lambda c, x, y, r=5: f'<ellipse cx="{x}" cy="{y}" rx="{r+2}" ry="{r}" fill="{c}" stroke="#00000044"/>'
    s.etape('La ville', 'Verse 10 000 personnes', 'Un haricot pour cent personnes.', m='N = 10 000'); s.f(''.join(hb('#f6f1e2' if i else C_, 60 + (i % 10) * 18, 110 + (i // 10) * 16) for i in range(100)) + T(140, 84, '10 000', 24), .4)
    s.etape('Deux groupes', 'Sépare malades et sains', '1 % de 10 000 : 100 malades. Il reste 9 900 personnes saines.', m='100 + 9 900 = 10 000')
    s.f(vec(250, 150, 310, 100, C_, 5) + vec(250, 220, 310, 270, '#8b9098', 5), .4); s.o('m', fiche('100 malades', 140, 50, '#efeafc', 19, C_), 385, 90, 1); s.o('s', fiche('9 900 sains', 140, 50, '#f4f4f4', 19), 385, 280, 1.6)
    s.etape('Le test', 'Fais passer le test aux deux groupes', '99 % des malades : 99. Et 5 % des sains : 495 !', m='0,05 × 9 900 = 495'); s.f(vec(460, 90, 500, 90, V_, 5) + vec(460, 280, 500, 280, O_, 5), .4); s.o('p1', fiche('99 +', 100, 50, '#e9f7ee', 24, V_), 565, 90, 1); s.o('p2', fiche('495 +', 100, 50, '#fdf0e2', 24, O_), 565, 280, 2)
    s.etape('Le total', 'Rassemble les positifs', '99 + 495 = 594 personnes reçoivent la mauvaise nouvelle.', m='99 + 495 = 594'); s.f(lig('M565,120 V160 M565,250 V214', R_, 4), .4); s.o('t', fiche('594 positifs', 130, 46, '#fdecec', 20, R_), 565, 187, 1)
    s.note = 'Les médecins qui raisonnent avec des effectifs se trompent bien moins que ceux qui manipulent des pourcentages.'
    return s

def c4():
    s = Atelier('La salle d’attente', '<rect width="640" height="400" fill="#eef5f4"/>')
    s.mat('Six personnes positives dans la salle. Une seule est malade.', ('figurine', g(0, -5, perso('#9aa7b8'), .8), 6), ('carte « positif »', fiche('+', 50, 40, '#fdecec', 26, R_), 6), ('chaise', lig('M-16,-34 V34 M-16,4 H18 V34', BR, 6), 6))
    X = lambda i: 75 + i * 98
    s.etape('La salle', 'Assieds six personnes positives', 'Toutes ont reçu le même papier. Toutes ont peur.', m='on se place parmi les 594 positifs')
    for i in range(6): s.o(f'p{i}', perso('#9aa7b8'), X(i), 210, .3 + i * .4, e=1.2); s.o(f'k{i}', fiche('+', 44, 36, '#fdecec', 24, R_), X(i), 125, 1 + i * .4)
    s.etape('La vérité', 'Regarde sous les cartes', 'Cinq sont en parfaite santé. Une seule est malade.', m='99 ÷ 594 = 1/6')
    for i in range(6): s.off(f'k{i}', dt=.5 + i * .5); s.o(f'v{i}', fiche('malade' if i == 3 else 'sain', 76, 36, '#efeafc' if i == 3 else '#e9f7ee', 17, C_ if i == 3 else V_), X(i), 125, .7 + i * .5, None)
    s.etape('Le chiffre', 'Écris la vraie réponse', 'Une chance sur six : 16,7 %. Très loin des 99 % du début.', m='P(M | +) ≈ 0,167'); s.f(f'<rect x="20" y="320" width="600" height="34" rx="6" fill="#e9f7ee" stroke="{V_}"/><rect x="20" y="320" width="100" height="34" rx="6" fill="{C_}"/>' + T(70, 343, '16,7 %', 17, '#fff') + T(370, 343, '83,3 % en bonne santé', 17, V_), .6)
    s.etape('Pas inutile', 'Le test a quand même servi', 'Avant : 1 chance sur 100. Après : 1 sur 6. Le risque a été multiplié par presque 17.', m='0,01 ⟶ 0,167'); s.mot(320, 44, 'avant 1 %, après 16,7 %', .6, C_, 22)
    s.note = 'Et un test négatif ? Il ne reste qu’environ une chance sur 10 000 d’être malade.'
    return s

def c5():
    s = Atelier('La feuille pliée de Bayes', '<rect width="640" height="400" fill="#f7f3ea"/>')
    s.mat('Un carré de papier contient toute la formule. On plie, on colorie, on compare.', ('grand carré de papier', rec(76, 76, '#fff', 1, '#8b9098', relief=False), 1), ('crayon violet', g(-30, 38, crayon(), .9), 1), ('ciseaux', ciseaux(), 1))
    x0, y0, W, H = 60, 40, 300, 300; w = 60
    s.etape('Le pli', 'Sépare malades et sains', 'Une fine bande à gauche pour les malades (dessinée 20 fois trop large, sinon on ne la verrait pas).', m='largeur : P(M)'); s.f(rec(W, H, '#fff', 0, '#8b9098', x0, y0, 2, False) + rec(w, H, '#e4daf9', 0, C_, x0, y0, 2, False) + T(x0 + w / 2, y0 + H + 24, 'malades 1 %', 15, C_) + T(x0 + 180, y0 + H + 24, 'sains 99 %', 15), .4)
    s.etape('Le crayon', 'Colorie les positifs', 'Presque toute la bande malade. Et seulement 5 % de la hauteur chez les sains.', m='hauteurs : P(+ | M) et P(+ | sain)'); s.f(rec(w, H * .99, C_, 0, 'none', x0, y0 + 3, relief=False), .5); s.f(rec(W - w, H * .05, O_, 0, 'none', x0 + w, y0 + H * .95, relief=False), 2)
    s.etape('Les ciseaux', 'Garde seulement le colorié', 'Tu sais que le test est positif : le reste du papier ne te concerne plus.', m='on divise par P(+)'); s.f(f'<path d="M{x0+w+2},{y0+2} H{x0+W-1} V{y0+H*.95-2} H{x0+w+2}Z" fill="#f7f3ea" stroke="#c9b98a" stroke-dasharray="6 5"/>', .6)
    s.etape('La formule', 'Compare les deux surfaces', '0,0099 pour les malades, 0,0495 pour les sains : 1 part contre 5. Donc 1 sur 6.', m='P(M | +) = P(+ | M) × P(M) ÷ P(+)')
    s.f(T(500, 70, 'vraies surfaces', 17), .3); s.o('a', rec(130, 30, C_, 2, relief=False) + T(0, 6, '0,0099', 17, '#fff'), 500, 105, .6)
    for i in range(5): s.o(f'b{i}', rec(130, 30, O_, 2, relief=False), 500, 150 + i * 32, 1.4 + i * .3)
    s.o('t', T(0, 6, '0,0495', 17, '#fff'), 500, 214, 3); s.mot(500, 330, '1 part sur 6', 3.6, C_, 20)
    s.note = 'Thomas Bayes était pasteur ; sa formule fut publiée en 1763, après sa mort.'
    return s

def c6():
    s = Atelier('L’aiguille et la botte de foin', '<rect width="640" height="400" fill="#f6efd9"/>')
    s.mat('Un détecteur presque parfait, une aiguille, et beaucoup, beaucoup de foin.', ('botte de foin', ''.join(lig(f'M{-40+(i*29)%80},{20-(i*17)%40} l{12-(i*7)%24},{-10}', '#d9b23c', 3) for i in range(26)), 1), ('aiguille', lig('M-34,10 L34,-10', '#6b7179', 4), 1), ('détecteur', rec(60, 40, N_, 5) + ledr(R_, True, 9), 1))
    import random; rd = random.Random(5); A = [(rd.randint(50, 590), rd.randint(60, 320)) for _ in range(230)]
    s.etape('Le foin', 'Cache une aiguille', 'Une seule aiguille, des centaines de brins.', m='P(aiguille) minuscule'); s.f(''.join(lig(f'M{x},{y} l{(i*13)%30-15},{(i*7)%16-14}', '#d9b23c' if i % 3 else '#c49a26', 4) for i, (x, y) in enumerate(A)), .3); s.o('a', lig('M-20,8 L20,-8', '#59606b', 5), 400, 190, 1.2)
    s.etape('Le détecteur', 'Passe-le partout', 'Il se trompe seulement une fois sur vingt.', m='fiabilité 95 %'); s.o('d', rec(70, 46, N_, 6) + ledr(R_, True, 9), 60, 60, .2); s.suit('d', [(580, 60), (580, 150), (60, 150), (60, 240), (580, 240), (580, 320)], .6, 6)
    s.etape('Les bips', 'Marque chaque alerte', 'Une vraie alerte, et une douzaine de fausses.', m='0,05 × 230 ≈ 12'); s.off('d', dt=.1); s.f(rond(26, 'none', C_, 400, 190, 5), .4)
    for q in range(12): x, y = A[q * 19 + 3]; s.f(rond(18, 'none', R_, x, y, 4), 1 + q * .35)
    s.etape('La leçon', 'Regarde combien de cercles sont rouges', 'Le détecteur est bon. C’est le foin qui est trop nombreux.\nCette erreur a un nom : l’oubli du taux de base.', m='a priori petit ⟹ a posteriori modeste'); s.o('f', fiche('1 vraie alerte, 12 fausses', 260, 46, '#fdecec', 20, R_), 320, 362, .6)
    s.note = 'C’est pourquoi on ne dépiste pas tout le monde pour des maladies très rares.'
    return s

def c7():
    s = Atelier('L’échelle de la confiance', '')
    V = [(.01, '1 %'), (.167, '16,7 %'), (.798, '80 %')]
    s.mat('Chaque test déplace le curseur. Le point d’arrivée devient le nouveau point de départ.', ('échelle de 0 à 100 %', rec(24, 80, '#fff', 3, C_, relief=False), 1), ('curseur', pol('M0,0 L22,-12 V12Z', O_), 1), ('test', rec(20, 70, '#fff', 6, '#8b9098', relief=False) + rec(8, 24, '#e9eef5', 2, y=-14, relief=False) + lig('M-3,8 H3', R_, 3), 2))
    Y = lambda p: 360 - p * 310; test = rec(34, 110, '#fff', 9, '#8b9098', relief=False) + rec(14, 40, '#e9eef5', 3, y=-24, relief=False)
    s.etape('Avant', 'Place le curseur sur 1 %', 'C’est ta croyance de départ, avant tout test.', m='a priori : 0,01'); s.f(rec(50, 320, '#fff', 6, C_, 80, 45, 3, False) + ''.join(lig(f'M80,{Y(i/10):.0f} h{16 if i%5 else 26}', C_, 2) + (T(66, Y(i / 10) + 5, f'{i*10} %', 14, a='end') if i % 5 == 0 else '') for i in range(11)), .2); s.o('c', pol('M0,0 L30,-15 V15Z', O_) , 134, Y(.01), .8); s.mot(208, Y(.01) - 4, '1 %', 1.2, O_, 20, 7 - 1.2 + .8)
    s.etape('Un test', 'Premier résultat positif', 'Le curseur monte à 16,7 %.', m='99 ÷ 594'); s.o('t1', test, 330, 130, .3); s.f(g(330, 130, lig('M-6,-18 H6', R_, 4) + T(0, 84, 'test 1 : +', 16, R_)), 1.4); s.va('c', 134, Y(.167), 2.2, 1.8); s.mot(214, Y(.167), '16,7 %', 4, O_, 20, 8)
    s.etape('Deuxième test', 'Repars de 16,7 %, pas de 1 %', 'Le second test est indépendant du premier. Positif encore : on passe à 80 %.', m='0,167 × 0,99 ÷ (0,167 × 0,99 + 0,833 × 0,05) ≈ 0,80'); s.o('t2', test, 460, 130, .3); s.f(g(460, 130, lig('M-6,-18 H6', R_, 4) + T(0, 84, 'test 2 : +', 16, R_)), 1.4); s.va('c', 134, Y(.798), 2.2, 2.2); s.mot(208, Y(.798), '80 %', 4.4, O_, 20)
    s.etape('La chaîne', 'Note le chemin', 'Un troisième positif donnerait près de 99 %. Chaque observation transforme une croyance en une autre.', m='noyau de Markov : 1 % ⟶ 16,7 % ⟶ 80 % ⟶ 98,7 %'); s.o('f', fiche('1 %  puis  16,7 %  puis  80 %', 310, 48, '#efeafc', 19, C_), 440, 320, .6)
    s.note = 'Attention : refaire le même test avec le même défaut n’apporte presque rien.'
    return s

def c8():
    s = Atelier('Le facteur méfiant', table())
    s.mat('Une lettre arrive. Chaque mot fait bouger l’aiguille.', ('lettre', enveloppe('?'), 1), ('cadran à aiguille', cadran(38, []) + aiguille(28), 1), ('carte « mot »', fiche('gratuit', 80, 36, '#fdecec', 17, R_), 4), ('corbeille', gobelet('#8b9098', 64, 60), 1))
    s.etape('Avant de lire', 'Pose la lettre au centre', '40 % des messages sont des spams : l’aiguille commence là.', m='a priori : 0,40')
    s.f('<path d="M170,250 A150,150 0 0 1 470,250" fill="none" stroke="#d5dbe8" stroke-width="22"/>' + f'<path d="M426,144 A150,150 0 0 1 470,250" fill="none" stroke="{R_}" stroke-width="22"/>' + T(178, 276, '0 %', 16) + T(494, 276, '100 %', 16) + T(490, 130, 'seuil', 16, R_), .2); s.o('a', aiguille(120, N_), 320, 250, .5, r=-18); s.o('l', enveloppe('?', 110, 70), 90, 90, .8)
    s.etape('Premier mot', 'Tu lis « gratuit »', 'Ce mot est dix fois plus fréquent dans les spams : l’aiguille bondit.', m='cote × 10 : 0,40 ⟶ 0,87'); s.o('m1', fiche('gratuit', 110, 38, '#fdecec', 18, R_), 90, 170, .4); s.rot('a', 66, 1.4, 1.6)
    s.etape('Deuxième mot', 'Tu lis « grand-mère »', 'Rare dans les spams : l’aiguille redescend.', m='cote ÷ 10 : retour à 0,40'); s.o('m2', fiche('grand-mère', 120, 38, '#e9f7ee', 18, V_), 90, 220, .4); s.rot('a', -18, 1.4, 1.6)
    s.etape('Le verdict', 'Tu lis « gagner » et « cliquez »', '0,99 : au-dessus du seuil. La lettre part à la corbeille, et le filtre apprend.', m='Bayes répété, mot après mot'); s.o('m3', fiche('gagner', 110, 38, '#fdecec', 18, R_), 90, 270, .4); s.rot('a', 66, 1.2, 1); s.o('m4', fiche('cliquez', 110, 38, '#fdecec', 18, R_), 90, 320, 2.4); s.rot('a', 87, 3, 1); s.o('c', gobelet('#8b9098', 80, 70, 'spam'), 560, 285, .4); s.va('l', 560, 250, 4.4, 1.2); s.ech('l', .4, 4.4, 1.2); s.off('l', dt=5.8)
    s.note = 'Si un ami écrit souvent « gratuit », le filtre finit par l’apprendre : la mise à jour est permanente.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
