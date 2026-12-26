"""Projet 14, le prix d'une assurance inondation."""
from bib import *

def c1():
    s = Atelier('Le calendrier des jours jumeaux', '<rect width="640" height="400" fill="#eef3f8"/>')
    s.mat('On range côte à côte tous les jours qui ressemblaient à samedi.', ('carte « jour »', fiche('', 44, 40), 100), ('gommette bleue (pluie)', goutte(10), 30), ('gommette jaune (sec)', soleil(12), 70), ('cahier de météo', livre(B_, 'météo'), 1))
    import random; rd = random.Random(8); O = list(range(100)); rd.shuffle(O); pl = set(O[:30]); P = lambda i: (50 + (i % 10) * 34, 40 + (i // 10) * 34)
    s.etape('Les jumeaux', 'Aligne cent jours semblables', 'Même saison, même pression, même vent que ce samedi.', m='univers Ω : 100 jours', d=8)
    for j in range(10): s.o(f'l{j}', ''.join(rec(28, 28, '#fff', 4, '#b9bfc9', *P(i) , relief=False).replace(f'x="{P(i)[0]:.1f}"', f'x="{P(i)[0]-14:.1f}"').replace(f'y="{P(i)[1]:.1f}"', f'y="{P(i)[1]-14:.1f}"') for i in range(j * 10, j * 10 + 10)), 0, 0, .3 + j * .55, (0, 20))
    s.etape('Les gouttes', 'Colle une goutte quand il a plu', 'Impossible de deviner lesquels à l’avance. Mais on peut les compter.', m='événement A : « il a plu »')
    for q, i in enumerate(sorted(pl)): s.f(g(*P(i), goutte(7)), .4 + q * .16)
    s.etape('Le tri', 'Rassemble les jours de pluie', '30 sur 100. C’est exactement ce que veut dire « 30 % de risque ».', m='P(A) = 30 ÷ 100 = 0,3'); s.o('b', rec(80, 200, '#fff', 6, '#5b6880', relief=False), 500, 190, .4); s.libre(lambda t: f'<rect x="462" width="76" fill="{B_}" y="288" height="0">{anim("y", [(t + 1.2, 288), (t + 4, 228)])}{anim("height", [(t + 1.2, 0), (t + 4, 60)])}</rect>'); s.mot(500, 210, '30 %', 4, B_, 22); s.mot(500, 130, '70 %', 4, O_, 22)
    s.etape('Samedi', 'Et ce samedi-là ?', 'Il pleuvra, ou pas. Le nombre mesure ton ignorance, pas le ciel.', m='0 ≤ P(A) ≤ 1'); s.o('q', rec(60, 60, '#fff', 6, C_, relief=False) + T(0, 14, '?', 40, C_), 500, 340, .5)
    s.note = 'On juge une météo sur la durée : quand elle dit 30 %, pleut-il vraiment 3 fois sur 10 ?'
    return s

def c2():
    s = Atelier('Le mur aux traits de crue', '<rect width="640" height="400" fill="#dfeaf2"/>')
    s.mat('Sur les vieux ponts, chaque grande crue a laissé un trait et une date. Fabrique le tien.', ('mur en carton', rec(90, 70, '#cdb79a', 3), 1), ('craie bleue', rec(60, 14, B_, 5), 1), ('archives de la mairie', livre(BR, '1976'), 1), ('frise de 50 ans', rec(110, 14, W_, 1, '#8b9098', relief=False), 1))
    s.etape('Le mur', 'Dessine un mur au bord de l’eau', 'La rivière est basse presque toute l’année.', p='hauteur d’eau'); s.f(rec(300, 330, '#cdb79a', 2, '#9a7b52', 60, 20) + ''.join(lig(f'M60,{y} H360', '#b59b78', 2) for y in range(50, 340, 30)) + ''.join(lig(f'M{80+x+(j%2)*25},{20+j*30} v30', '#b59b78', 2) for j in range(11) for x in range(0, 260, 50)), .2)
    niv = [(s.t, 350)]; s.libre(lambda t: f'<g opacity="0">{appear(t)}<rect x="0" width="380" height="380" fill="{B_}" fill-opacity=".55">{anim("y", [(a, b) for a, b in niv])}</rect></g>')
    s.etape('Les archives', 'Lis cinquante années', 'Des petites montées sans gravité. Puis une seule fois, l’eau dépasse la ligne rouge.', m='50 années observées', d=8); s.f(lig('M60,150 H360', R_, 5) + etiq(212, 136, 'niveau grave', R_, 16), .2); ys = [330, 350, 300, 350, 320, 350, 280, 350, 110, 110, 350, 310, 350]; niv += [(s.t + .8 + i * .5, y) for i, y in enumerate(ys)]; s.f(lig('M70,108 H190', B_, 6) + T(130, 98, 'crue de 1995', 16, '#174a86'), 5)
    s.etape('La frise', 'Reporte sur 50 cases', 'Une case bleue sur cinquante.', m='fréquence = 1 ÷ 50')
    s.f(''.join(rec(20, 26, B_ if i == 19 else '#fff', 2, '#8b9098', 400 + (i % 10) * 22, 60 + (i // 10) * 32, relief=False) for i in range(50)), .5)
    s.etape('Le nombre', 'Passe à la probabilité', '1 ÷ 50 = 0,02 par an, soit 2 %. Avec une seule crue observée, c’est une estimation fragile.', m='p = 0,02'); s.o('f', fiche('p = 1/50 = 2 % par an', 230, 50, '#e8f2fd', 19, B_), 510, 290, .6)
    s.note = '« Crue cinquantennale » ne veut pas dire « tous les 50 ans », mais « 2 % chaque année ».'
    return s

def c3():
    s = Atelier('Le sac aux cinquante billes', table())
    s.mat('Un sac, 49 billes blanches, une bille bleue. Dix tirages pour dix ans.', ('sac opaque', pol('M-30,-30 Q0,-20 30,-30 Q46,30 0,36 Q-46,30 -30,-30Z', '#7a6a9a'), 1), ('bille blanche', bille('#eef0f4', 13), 49), ('bille bleue', bille(B_, 13), 1), ('feuille de score', feuille(70, 84, True), 1))
    s.etape('Le sac', 'Une seule bille bleue', 'Bleue : inondation. Une chance sur cinquante à chaque tirage.', m='p = 0,02'); s.o('s', pol('M-52,-60 Q0,-44 52,-60 Q86,40 0,58 Q-86,40 -52,-60Z', '#7a6a9a') + lig('M-52,-60 Q0,-44 52,-60', '#4e4266', 6), 100, 250, .3)
    s.etape('Dix ans', 'Tire dix fois en remettant la bille', 'Chaque année oublie la précédente : les tirages sont indépendants.', m='n = 10 épreuves de Bernoulli', d=8)
    for i in range(10): s.o(f'b{i}', bille(B_ if i == 6 else '#eef0f4', 14), 100, 200, .3 + i * .6, None, e=.5); s.va(f'b{i}', 215 + i * 42, 60, .35 + i * .6, .6); s.ech(f'b{i}', 1, .35 + i * .6, .6); s.f(T(215 + i * 42, 96, i + 1, 13, '#5b6880'), .9 + i * .6)
    s.etape('Mille fois', 'Recommence avec toute l’école', 'Sur 1 000 séries : 817 sans aucune bille bleue, 167 avec une, 15 avec deux.', m='loi binomiale B(10 ; 0,02)')
    for i, (p, n) in enumerate(((.817, '0'), (.167, '1'), (.015, '2'), (.001, '3 et +'))): h = max(2, p * 210); s.o(f'h{i}', rec(64, h, [V_, O_, R_, R_][i], 3, y=-h) + T(0, 24, n, 17) + T(0, -h - 10, f'{p*100:.1f} %'.replace('.', ','), 16), 270 + i * 95, 350, .5 + i * .9, (0, 40))
    s.etape('Les chemins', 'Pourquoi 16,7 % ?', 'La bille bleue peut sortir la 1re année, ou la 2e… dix places possibles.', m='10 × 0,02 × 0,98⁹ ≈ 0,167'); s.f(rec(150, 34, '#fdf0e2', 5, O_, 400, 160, relief=False) + T(475, 183, '10 places possibles', 14, O_), .6)
    s.note = 'Il reste moins de 0,1 % pour trois inondations ou plus.'
    return s

def c4():
    s = Atelier('Les dix portes', '<rect width="640" height="400" fill="#f6efe4"/><path d="M0,300 H640 V400 H0Z" fill="#d9c3a0"/>')
    s.mat('Pour rester au sec, il faut passer dix portes sans accroc. Chacune en laisse passer 98 %.', ('porte en carton', rec(36, 74, 'url(#cart)', 3, BR) + rond(3, J_, '#8a5d12', 11), 10), ('figurine', g(0, -5, perso(B_), .8), 100), ('bassine (inondé)', g(0, -15, bol()), 1))
    X = lambda i: 70 + i * 54
    s.etape('Les portes', 'Aligne dix portes', 'Une par année. À chaque porte, deux personnes sur cent tombent à l’eau.', m='P(sec une année) = 0,98')
    for i in range(10): s.o(f'p{i}', rec(34, 130, 'url(#cart)', 3, BR) + rond(3.5, J_, '#8a5d12', 10), X(i), 235, .2 + i * .3); s.f(T(X(i), 328, i + 1, 15), .4 + i * .3)
    s.etape('La traversée', 'Fais avancer 100 personnes', 'Il en reste 98, puis 96, puis 94… On multiplie, on ne soustrait pas.', m='0,98 × 0,98 × … dix fois', d=8)
    s.o('m', perso(B_), 20, 262, .2, e=.8); s.suit('m', [(X(i) + 27, 262) for i in range(10)], .6, 6)
    for i in range(10): s.o(f'n{i}', T(0, 0, f'{100*.98**(i+1):.0f}', 19, V_), X(i), 150, 1 + i * .6, (0, 12))
    s.etape('Au sec', 'Compte à l’arrivée', '82 personnes environ sont au sec : 81,7 %.', m='0,98¹⁰ ≈ 0,817'); s.o('a', fiche('au sec : 81,7 %', 190, 50, '#e9f7ee', 21, V_), 180, 60, .5)
    s.etape('Le contraire', 'Retourne la question', 'Tous les autres ont eu au moins une inondation : 100 − 81,7 = 18,3 %.\nPresque une chance sur cinq.', m='P(au moins une) = 1 − P(aucune)'); s.o('b', fiche('au moins une : 18,3 %', 240, 50, '#fdecec', 21, R_), 460, 60, .5)
    s.note = 'Attention au piège : 10 × 2 % = 20 %, ce n’est pas la bonne réponse.'
    return s

def c5():
    s = Atelier('Le gros tas étalé', table())
    s.mat('Un sinistre, c’est un énorme tas de pièces. Étale-le sur toutes les années.', ('pièce de 1 000 €', piece('k€', 20), 50), ('case « année »', rec(44, 44, '#fff', 3, '#8b9098', relief=False), 50), ('râteau', lig('M0,-40 V20 M-24,20 H24 M-24,20 v14 M-8,20 v14 M8,20 v14 M24,20 v14', BR, 5), 1))
    P = lambda i: (110 + (i % 10) * 46, 60 + (i // 10) * 50)
    s.etape('Les années', 'Aligne cinquante cases', 'Une seule sera touchée par une inondation.', m='p = 1/50'); s.f(''.join(rec(42, 44, '#fff', 3, '#c9ccc6', P(i)[0] - 21, P(i)[1] - 22, relief=False) for i in range(50)), .3)
    s.etape('Le sinistre', 'Pose 50 000 € sur une case', 'Cinquante pièces de 1 000 € d’un coup. Les autres années : rien.', m='coût : 50 000 € ou 0 €')
    k_ = 23
    for i in range(50): x, y = P(k_); s.o(f'c{i}', f'<ellipse rx="15" ry="6" fill="url(#or)" stroke="#8a5d12"/>', x + (i % 3 - 1) * 14, y + 12 - (i // 3) * 6, .4 + i * .05, (0, -60))
    s.etape('Étaler', 'Répartis le tas', 'Donne la même chose à chaque année : une pièce par case.', m='50 000 ÷ 50 = 0,02 × 50 000')
    for i in range(50): s.va(f'c{i}', P(i)[0], P(i)[1] + 4, .5 + i * .05, 1.4)
    s.etape('La prime', 'Lis une case', '1 000 € par an en moyenne : le juste prix du risque. L’assureur ajoute ses frais, environ 150 €.', m='E = p × coût = 1 000 €'); s.o('f', fiche('espérance : 1 000 €, prime : 1 150 €', 380, 44, '#efeafc', 20, C_), 320, 354, .5)
    s.note = 'L’espérance n’arrive jamais vraiment : aucune année ne coûte exactement 1 000 €.'
    return s

def c6():
    import random
    s = Atelier('La cagnotte du village', '<rect width="640" height="400" fill="#dcecf9"/><path d="M0,250 H640 V400 H0Z" fill="#9cc78a"/>')
    s.mat('Une maison seule parie son avenir. Mille maisons partagent la note.', ('maison en papier', maison(), 40), ('pièce', piece('€'), 40), ('coffre commun', boite('coffre', 90, 60), 1), ('dé à 50 faces ou sac de billes', de(5), 1))
    s.etape('Une seule', 'Une maison, dix ans', 'Soit elle ne paie rien, soit elle perd tout. Aucun moyen de savoir.', m='n = 1 : tout peut arriver'); s.o('m', maison(), 90, 210, .4, e=1.3)
    s.etape('Le village', 'Ajoute des maisons', 'Chacune verse 1 150 € par an dans le coffre.', m='n = 24, puis 1 000')
    for i in range(23): s.o(f'h{i}', maison(['#f3d9b8', '#e8e2f5', '#d9ecdf'][i % 3], [R_, C_, O_][i % 3]), 170 + (i % 8) * 60 - (420 if i > 14 else 0) * 0 - (i // 8) * 20, 200 + (i // 8) * 70, .3 + i * .15, e=.55)
    s.o('k', boite('coffre', 110, 76), 90, 330, 3.8)
    s.etape('La proportion', 'Regarde la part de maisons touchées', 'Au début elle saute partout. Plus il y a de maisons, plus elle se cale sur 2 %.', m='loi des grands nombres', d=8)
    rd = random.Random(12); k_, L = 0, []
    for n in range(1, 1501):
        k_ += rd.random() < .02
        if n % 12 == 0: L.append((n, k_ / n))
    s.f(rec(400, 170, '#fff', 8, '#ddd6f3', 220, 14, relief=False) + axes(250, 164, 350, 130, 'maisons', 'part touchée') + lig(f'M250,{164-.02*2200:.0f} H600', V_, 3, 'stroke-dasharray="8 6"') + T(580, 112, '2 %', 16, V_), .1); s.tr('M' + ' L'.join(f'{250+n*.23:.1f},{max(30, 164-p*2200):.1f}' for n, p in L), C_, .8, 5.5, 900, 3)
    s.etape('Le partage', 'Paie les sinistres', '1 000 maisons : 1 150 000 € de primes, environ 20 sinistres à 50 000 €. Le coffre tient.', m='20 × 50 000 = 1 000 000 € < 1 150 000 €')
    for i in range(3): s.o(f'x{i}', piece('€', 15), 90, 290, .5 + i * .8, None); s.va(f'x{i}', 230 + i * 120, 210 + (i % 2) * 70, .7 + i * .8, 1)
    s.note = 'Danger : si tout le village est au bord de la même rivière, les sinistres arrivent tous ensemble.'
    return s

def c7():
    s = Atelier('Le trieur à étiquettes', '')
    s.mat('Une machine transforme chaque histoire en un prix. Rien d’autre.', ('carte « scénario »', fiche('sec', 70, 40), 6), ('boîte à fente', boite('X', 80, 60), 1), ('casier « 0 € »', rec(70, 50, '#fff', 3, V_, relief=False) + T(0, 6, '0 €', 18, V_), 1), ('casier « 50 000 € »', rec(90, 50, '#fff', 3, R_, relief=False) + T(0, 6, '50 000 €', 17, R_), 1))
    S = [('année sèche', '47 %', 0), ('pluie normale', '35 %', 0), ('petite crue', '16 %', 0), ('inondation', '2 %', 1)]
    s.etape('Les histoires', 'Écris les scénarios possibles', 'Chacun avec sa probabilité. Le total fait 100 %.', m='univers Ω et probabilité P')
    for i, (n, p, z) in enumerate(S): s.o(f's{i}', fiche(f'{n}\n{p}', 140, 56, '#fdecec' if z else '#e8f2fd', 17), 95, 60 + i * 76, .3 + i * .5)
    s.etape('La machine', 'Pose la machine X', 'Elle lit l’histoire et n’en garde que le montant à payer.', m='variable aléatoire X : Ω ⟶ euros'); s.o('x', boite('X', 120, 150, '#cbb6f2', 50, C_), 310, 175, .4)
    s.o('z0', rec(150, 170, '#f4fbf6', 6, V_, relief=False) + T(0, -56, '0 €', 24, V_), 530, 110, 1); s.o('z1', rec(150, 120, '#fdf3f3', 6, R_, relief=False) + T(0, -30, '50 000 €', 22, R_), 530, 290, 1.4)
    s.etape('Le tri', 'Fais passer les cartes', 'Trois histoires différentes, mais le même prix : 0 €.', m='X(ω) = 0 ou 50 000')
    for i, (n, p, z) in enumerate(S): s.va(f's{i}', 310, 175, .3 + i * 1.3, .8); s.ech(f's{i}', .5, .3 + i * 1.3, .8); s.ordre.remove(f's{i}'); s.va(f's{i}', 530, (300 if z else 90 + i * 34), 1.2 + i * 1.3, .8)
    s.ordre += [f's{i}' for i in range(4)]; s.ordre.remove('x'); s.ordre.append('x')
    s.etape('La loi', 'Additionne dans chaque casier', '0 € reçoit 47 + 35 + 16 = 98 %. 50 000 € reçoit 2 %. Les probabilités ont voyagé avec les cartes.', m='P_X(B) = P(X⁻¹(B)) : loi image'); s.mot(530, 212, '98 %', .6, V_, 20); s.mot(530, 370, '2 %', 1.4, R_, 20)
    s.note = 'L’assureur peut oublier la météo : il ne travaille plus que sur les deux casiers.'
    return s

def c8():
    s = Atelier('La règle devenue fausse', '')
    s.mat('Une règle qui s’étire en silence donne de mauvaises mesures. Les archives aussi.', ('sablier des années', pol('M-24,-36 H24 L4,0 L24,36 H-24 L-4,0Z', '#dff1fb', '#8a5d12', 3), 1), ('gommette « crue »', goutte(10), 6), ('frise de 100 ans', rec(110, 14, W_, 1, '#8b9098', relief=False), 1), ('feutre', g(-25, 25, feutre()), 1))
    X = lambda a: 60 + a * 5.2; F1, F2 = [14, 47, 88], [8, 19, 33, 52, 61, 84]
    s.etape('Hier', 'Pose les crues du passé', 'Cent ans d’archives, deux ou trois crues : on estime 2 % par an.', m='p estimé = 0,02'); s.f(lig('M60,130 H580', '#5b6880', 6) + T(320, 172, 'hier : 100 ans', 17), .2)
    for i, a in enumerate((23, 71)): s.o(f'a{i}', goutte(13), X(a), 106, .8 + i * .7)
    s.etape('Le prix', 'Calcule la prime', '0,02 × 50 000 = 1 000 €. Tout va bien, tant que rien ne change.', m='prime pure : 1 000 €'); s.o('p', fiche('prime : 1 000 €', 170, 44, '#e9f7ee', 19, V_), 320, 56, .5)
    s.etape('Demain', 'Pose les crues du nouveau climat', 'Air plus chaud, pluies plus fortes : deux fois plus de crues.', m='p réel = 0,04', p='+1 °C : environ 7 % de vapeur d’eau en plus'); s.f(lig('M60,300 H580', '#5b6880', 6) + T(320, 342, 'demain : 100 ans', 17), .2)
    for i, a in enumerate((18, 40, 63, 90)): s.o(f'b{i}', goutte(13), X(a), 276, .8 + i * .6)
    s.etape('L’écart', 'Recalcule', '!0,04 × 50 000 = 2 000 €. L’ancienne prime ne suffit plus : le coffre se vide.', m='estimation valable si le monde est stable'); s.o('q', fiche('il faudrait 2 000 €', 200, 44, '#fdecec', 19, R_), 320, 226, .6)
    s.note = 'D’où l’importance de réviser les cartes d’inondation tous les quelques ans.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
