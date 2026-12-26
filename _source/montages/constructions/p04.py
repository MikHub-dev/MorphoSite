"""Projet 4, un moteur de recherche."""
from bib import *

def c1():
    s = Atelier('Le tiroir à fiches', table())
    s.mat('Tu prépares le travail avant la question : c’est tout le secret d’un moteur de recherche.', ('boîte de rangement', boite(w=90, h=50), 1), ('intercalaire', pol('M-40,24 V-12 H-20 V-24 H14 V-12 H40 V24Z', '#f7d98a', '#b8921c'), 4), ('magazine', livre(B_, 'page 5'), 5), ('fiche', fiche('5, 9', 60, 34), 4))
    pages = [('2', 'chat\nblanc'), ('5', 'chat\nnoir'), ('7', 'chaton\nnoir'), ('9', 'chat\nnoir\nchaton')]
    s.etape('Les pages', 'Lis chaque page une fois', 'Quatre pages, quelques mots chacune. C’est long, mais on ne le fera plus jamais.', m='collection de pages')
    for i, (n, t) in enumerate(pages): s.o(f'p{i}', feuille(100, 120) + g(0, -8, lignes(t, 18)) + g(0, 46, jeton(n, B_, 14)), 90 + i * 150, 90, .3 + i * .7)
    s.etape('Les mots', 'Un intercalaire par mot', 'Range-les dans l’ordre alphabétique : blanc, chat, chaton, noir.', m='un ensemble par mot')
    for i, (m, l) in enumerate((('blanc', '2'), ('chat', '2, 5, 9'), ('chaton', '7, 9'), ('noir', '5, 7, 9'))):
        s.o(f'i{i}', pol(f'M-75,60 V-30 H{-70} V-56 H20 V-30 H75 V60Z', ['#f7d98a', '#bfe3c8', '#f5c6cf', '#c9d9f5'][i], '#8b7a50') + T(-25, -37, m, 17), 92 + i * 152, 262, .3 + i * .7, (0, -70))
    s.etape('Les listes', 'Note où se trouve chaque mot', 'Sous « chat », écris 2, 5, 9. Sous « noir », écris 5, 7, 9.\nC’est l’index à la fin d’un livre.', m='C = {2, 5, 9} et N = {5, 7, 9}')
    for i, l in enumerate(('2', '2, 5, 9', '7, 9', '5, 7, 9')): s.o(None, fiche(l, 110, 40, size=21), 92 + i * 152, 278, .3 + i * .9)
    s.etape('La recherche', 'Cherche « chat »', 'Tu ouvres un seul intercalaire et tu lis trois numéros. Les pages n’ont pas bougé.', m='lire C, sans parcourir tout le web')
    s.off('p0', 'p1', 'p2', 'p3', dt=.3, a=.18); s.va('i1', 244, 232, .6, .6); s.o('l', loupe(36), 244, 270, 1.2, (120, -60)); s.on('p0', 'p1', 'p3', dt=3)
    s.note = 'Google relit le web en permanence, mais jamais pendant que tu attends ta réponse.'
    return s

def c2():
    s = Atelier('Les deux cerceaux', '<rect width="640" height="400" fill="#dfeccf"/>')
    s.mat('Deux cerceaux qui se chevauchent : la zone commune fait le tri toute seule.', ('cerceau ou ficelle', '<circle r="34" fill="none" stroke="#d9363e" stroke-width="6"/>', 2), ('plot numéroté', jeton('5', B_, 20), 6), ('étiquette', fiche('chat', 70, 32), 2))
    P = {2: (150, 170), 4: (165, 260), 5: (320, 170), 9: (320, 250), 7: (490, 170), 1: (590, 350)}
    s.etape('Les plots', 'Six pages, six plots', 'Pages 1, 2, 4, 5, 7 et 9. Pose-les en ligne.', m='univers : toutes les pages')
    for i, n in enumerate(P): s.o(f'n{n}', jeton(n, B_, 22), 90 + i * 92, 365, .3 + i * .5)
    s.etape('Le premier', 'Cerceau rouge : « chat »', 'Pousse dedans les pages qui contiennent « chat » : 2, 4, 5 et 9.', m='C = {2, 4, 5, 9}')
    s.tr('M390,205 A145,145 0 1 0 390,206', R_, .3, 1.4, 1000, 9); s.o('ec', fiche('chat', 80, 34, size=19), 170, 48, 1.4)
    for i, n in enumerate((2, 4, 5, 9)): s.va(f'n{n}', *P[n], 2 + i * .7, .7)
    s.etape('Le second', 'Cerceau bleu : « noir »', 'Il doit contenir 5, 7 et 9. Fais-le chevaucher le rouge, sinon 5 et 9 seraient mal placés.', m='N = {5, 7, 9}')
    s.tr('M540,205 A145,145 0 1 0 540,206', B_, .3, 1.4, 1000, 9); s.o('en', fiche('noir', 80, 34, size=19), 480, 48, 1.4); s.va('n7', *P[7], 2.4, .8); s.va('n1', *P[1], 3.4, .6)
    s.etape('Le milieu', 'Lis la zone commune', 'Dans les deux cerceaux à la fois : 5 et 9. Voilà la réponse à « chat ET noir ».', m='C ∩ N = {5, 9}')
    s.f('<path d="M320,85 A145,145 0 0 1 320,326 A145,145 0 0 1 320,85Z" fill="#f2c230" opacity=".4"/>', .5); s.ech('n5', 1.35, 1.2); s.ech('n9', 1.35, 1.8); s.mot(320, 376, 'chat ET noir', 2.6, C_, 19)
    s.note = 'La page 1 reste dehors : elle ne parle ni de chat, ni de noir.'
    return s

def c3():
    s = Atelier('Le seau et l’aimant', table())
    s.mat('OU, c’est verser. SAUF, c’est retirer. Un seau et un aimant font les deux.', ('bocal', bocal(), 2), ('grand bol', g(0, -15, bol()), 1), ('bille en verre', bille(B_, 14), 3), ('bille en acier', bille(G_, 14), 2), ('aimant', aimant(), 1))
    bi = lambda n, m=False: bille(G_ if m else B_, 19) + T(0, 6, n, 16, '#fff')
    s.etape('Les bocaux', 'Un bocal par mot', 'Bocal « chat » : pages 2, 5, 9. Bocal « noir » : pages 5, 7, 9.\nLes pages qui parlent aussi de « chaton » sont en acier : 7 et 9.', m='C, N et T = {7, 9}')
    s.o('b1', bocal(g(-24, 24, bi(2)) + g(22, 26, bi(5)) + g(0, -8, bi(9, 1)), 116, 120), 130, 256, .3); s.o('b2', bocal(g(-24, 24, bi(5)) + g(22, 26, bi(7, 1)) + g(0, -8, bi(9, 1)), 116, 120), 290, 256, 1.4); s.mot(130, 350, 'chat', 2, ENC, 18); s.mot(290, 350, 'noir', 2.6, ENC, 18)
    s.etape('OU', 'Verse les deux dans le bol', 'On jette les doublons : il reste 2, 5, 7 et 9.', m='réunion : C ∪ N = {2, 5, 7, 9}')
    s.va('b1', 380, 120, .4, 1); s.rot('b1', 100, 1.2, .8); s.off('b1', dt=2.4); s.va('b2', 400, 120, 2.6, 1); s.rot('b2', 100, 3.4, .8); s.off('b2', dt=4.4)
    B = {2: (445, 262), 5: (490, 272), 7: (535, 262), 9: (490, 232)}
    for i, (n, p) in enumerate(B.items()): s.o(f'k{n}', bi(n, n in (7, 9)), *p, 1.8 + i * .7, (-40, -110))
    s.f(g(490, 250, bol('#7fc4ee', 200)).replace('fill="#7fc4ee"', 'fill="#7fc4ee" fill-opacity=".6"'), .1)
    s.etape('SAUF', 'Passe l’aimant', 'L’acier s’envole : 7 et 9 partent. C’est « SAUF chaton ».', m='complémentaire : on garde T̄', p='l’aimant attire l’acier, pas le verre')
    s.o('a', aimant(), 510, 60, .3, (0, -60), 1.5); s.va('a', 512, 190, 1.2, .9); s.va('k9', 495, 206, 1.9, .3); s.va('k7', 530, 206, 1.9, .3); s.va('a', 512, 70, 2.6, 1.2); s.va('k9', 495, 100, 2.6, 1.2); s.va('k7', 530, 100, 2.6, 1.2)
    s.etape('La requête', 'chat ET noir SAUF chaton', 'Refais-le en gardant seulement les pages communes aux deux bocaux : 5 et 9.\nL’aimant enlève 9. Il reste la page 5.', m='C ∩ N ∩ T̄ = {5}')
    s.va('k2', 445, 190, .6, .7); s.off('k2', dt=1.3); s.ech('k5', 1.7, 2); s.mot(180, 180, 'réponse : page 5', 3, V_, 22)
    s.note = 'Dans la vie courante, « ou » exclut souvent les deux à la fois. En maths, non : OU garde aussi ce qui est commun.'
    return s

def c4():
    s = Atelier('Les pochoirs de lumière', nuit())
    s.mat('Deux ronds de papier sur une vitre éclairée : l’ombre calcule la négation.', ('papier calque', g(-45, -40, '<path d="M0,0 H90 V70 L75,82 H0Z" fill="#e6eef5" stroke="#9fb3c5"/>'), 2), ('compas', compas(), 1), ('crayon violet', g(-30, 38, crayon(), .9), 1), ('lampe', ampoule(), 1))
    V = lambda x, y, corps, t: g(x, y, '<rect x="-125" y="-80" width="250" height="160" rx="8" fill="#fff6cf"/>' + corps + f'<circle cx="-38" r="58" fill="none" stroke="{R_}" stroke-width="4"/><circle cx="38" r="58" fill="none" stroke="{B_}" stroke-width="4"/>' + T(-72, 6, 'A', 20, R_) + T(72, 6, 'B', 20, B_)) + T(x, y + 104, t, 17, '#fff')
    G = 'fill="#6d4fd0" fill-opacity=".6"'; lent = 'M0,-44 A58,58 0 0 1 0,44 A58,58 0 0 1 0,-44Z'; plein = 'M-125,-80 H125 V80 H-125Z'; ca, cb = 'M-96,0 a58,58 0 1 0 116,0 a58,58 0 1 0 -116,0Z', 'M-20,0 a58,58 0 1 0 116,0 a58,58 0 1 0 -116,0Z'
    s.etape('Les ronds', 'Trace A et B sur la vitre', 'A : les pages « chat ». B : les pages « noir ».\nLa partie claire est « vraie », la partie violette sera ce que l’on garde.', m='deux ensembles dans un univers')
    s.f(V(320, 110, '', 'A et B'), .3, 6.2)
    s.etape('Gauche', 'Colorie tout sauf la zone commune', 'C’est « pas (chat ET noir) » : tout, sauf la lentille du milieu.', m='complémentaire de A ∩ B')
    s.f(V(165, 110, f'<path d="{plein} {lent}" {G} fill-rule="evenodd"/>', 'pas (A ET B)'), .4)
    s.etape('Droite', 'Superpose deux calques', 'Premier calque : tout sauf A. Second : tout sauf B. Pose-les l’un sur l’autre.\nLe violet couvre la même zone !', m='complémentaire de (A ∩ B) = Ā ∪ B̄')
    s.o('ca', f'<path d="{plein} {ca}" {G} fill-rule="evenodd"/>', 475, 285, 1.2, (-160, 0)); s.o('cb', f'<path d="{plein} {cb}" {G} fill-rule="evenodd"/>', 475, 285, 2.8, (160, 0)); s.f(V(475, 285, '', ''), .3); s.off('ca', 'cb', dt=4.6); s.f(V(475, 110, f'<path d="{plein} {lent}" {G} fill-rule="evenodd"/>', 'pas A OU pas B'), 4.6)
    s.etape('L’autre', 'Échange ET et OU', '« pas (chat OU noir) » colorie seulement l’extérieur des deux ronds : « ni chat, ni noir ».', m='complémentaire de (A ∪ B) = Ā ∩ B̄')
    s.f(rec(330, 210, '#10163a', 0, 'none', 310, 200, relief=False), .2); s.f(V(165, 285, f'<path d="M-125,-80 H125 V80 H-125Z M0,-44 A58,58 0 1 0 0,44 A58,58 0 1 0 0,-44Z" {G} fill-rule="evenodd"/>', 'pas (A OU B)'), .8); s.o('f', fiche('la barre coupe,\nle signe se retourne', 230, 64, '#fffdf2', 19), 475, 300, 2.4)
    s.note = 'Le moteur choisit l’écriture la plus rapide à calculer : les deux donnent la même réponse.'
    return s

def c5():
    s = Atelier('Les deux doigts sur deux colonnes', bois())
    s.mat('Deux listes triées, deux doigts, un seul passage : chronomètre-toi.', ('bande de papier', rec(24, 90, '#fdfdf8', 2, '#999', relief=False), 2), ('pion', pol('M-12,20 H12 L6,-4 A9,9 0 1 0 -6,-4Z', R_), 2), ('chronomètre', chrono(), 1))
    A, B = [2, 5, 9, 14, 20, 31], [3, 5, 7, 9, 20, 26]; Y = lambda i: 70 + i * 52
    s.etape('Les listes', 'Écris les pages dans l’ordre', 'Colonne « chat », colonne « noir ». Triées de la plus petite à la plus grande.', m='listes triées')
    for x, n, L in ((200, 'chat', A), (440, 'noir', B)): s.o(n, rec(90, 330, '#fdfdf8', 3, '#c9ccc6', relief=False) + ''.join(T(0, Y(i) - 195 + 7, v, 22) for i, v in enumerate(L)), x, 200, .3 if x < 300 else 1.2); s.mot(x, 24, n, 1.6, ENC, 18)
    s.etape('La règle', 'Avance toujours le plus petit', '2 et 3 : avance la gauche. 5 et 3 : avance la droite. 5 et 5 : trouvé !', m='si a < b, avancer dans A')
    s.o('d', '<g transform="rotate(90)">' + g(0, 0, main_(), .8) + '</g>', 120, Y(0), .3, (-60, 0)); s.o('e', '<g transform="scale(-1 1) rotate(90)">' + g(0, 0, main_(), .8) + '</g>', 520, Y(0), .3, (60, 0)); s.va('d', 120, Y(1), 1.6, .6); s.va('e', 520, Y(1), 2.8, .6); s.f(lig(f'M250,{Y(1)} H390', V_, 6) + g(320, Y(1), jeton(5, V_, 19)), 3.8)
    s.etape('Jusqu’au bout', 'Continue sans jamais remonter', '9 et 9, puis 20 et 20. Tes doigts ne reviennent jamais en arrière.', m='trois pages communes : 5, 9, 20', d=10)
    t = .4
    for w, i in (('d', 2), ('e', 2), ('e', 3), ('d', 3), ('e', 4), ('d', 4)): s.va(w, 120 if w == 'd' else 520, Y(i), t, .6); t += 1.2
    s.f(lig(f'M250,{Y(2)} L390,{Y(3)}', V_, 6) + g(320, (Y(2) + Y(3)) / 2, jeton(9, V_, 19)), 4); s.f(lig(f'M250,{Y(4)} H390', V_, 6) + g(320, Y(4), jeton(20, V_, 19)), 7.4)
    s.etape('Le compte', 'Compte les gestes', 'Dix gestes environ pour 6 + 6 pages. Comparer chaque paire en aurait demandé 36.\nAvec 10 milliards de pages, la différence est immense.', m='6 + 6 = 12 au plus, contre 6 × 6 = 36')
    s.o('c', chrono('12 / 36', 44), 320, 70, .5)
    s.note = 'C’est aussi la moitié du « tri fusion », inventé par John von Neumann en 1945.'
    return s


def c6():
    s = Atelier('Deux interrupteurs à la file', bois())
    s.mat('Le courant doit passer par les deux portes. S’il en manque une, rien ne s’allume.', ('support et 2 piles AA', g(-62, -30, piles(), .95), 1), ('interrupteur', inter(), 2), ('LED rouge', g(0, -10, ledr(R_, False)), 1), ('résistance 220 Ω', '<path d="M-44,0 H44" stroke="#a9adb3" stroke-width="3"/>' + rec(44, 16, '#e3c79a', 7) + ''.join(rec(4, 16, c, 0, 'none', x, -8, relief=False) for x, c in ((-14, R_), (-6, R_), (2, '#7a4a22'), (12, '#d79a34'))), 1), ('fil', fil('M-40,10 C-10,-40 10,40 40,-8', '#d9363e', '#8c1d23'), 5))
    s.etape('La boucle', 'Relie tout en file', 'Pile, interrupteur a, interrupteur b, résistance, LED, retour à la pile.\nLa patte longue de la LED va du côté du +.', p='circuit en série : un seul chemin', m='a et b valent 0 ou 1')
    s.f(fil('M130,300 V110 H190', R_, '#8c1d23') + fil('M250,110 H350', R_, '#8c1d23') + fil('M410,110 H520 V176', R_, '#8c1d23') + fil('M510,250 V340 H200 V320', '#3a3d44', '#111'), 2.6); s.o('p', piles(), 90, 285, .2)
    for i, x in enumerate((220, 380)): s.o(f'i{i}', inter(), x, 108, .8 + i * .5); s.mot(x, 156, 'ab'[i], 1 + i * .5, ENC, 20)
    s.o('r', rec(16, 44, '#e3c79a', 7) + ''.join(rec(16, 4, c, 0, 'none', -8, y, relief=False) for y, c in ((-14, R_), (-6, R_), (2, '#7a4a22'), (12, '#d79a34'))), 520, 150, 1.8); s.o('l', ledr(R_, False, 20), 515, 215, 2.2)
    s.etape('Un seul', 'Ferme a', 'La LED reste éteinte : le chemin est coupé en b.\n1 ET 0 = 0.', m='1 ET 0 = 0')
    s.off('i0', dt=1); s.o('j0', inter(True), 220, 108, 1, None); s.mot(515, 300, 'éteinte', 2, G_, 16, 4.4)
    s.etape('Les deux', 'Ferme aussi b', 'Le courant fait enfin le tour : la LED s’allume.\n1 ET 1 = 1.', m='a ET b = 1 seulement si a = b = 1', p='I = (3 − 2) ÷ 220 ≈ 4,5 mA')
    s.off('i1', dt=1); s.o('j1', inter(True), 380, 108, 1, None); s.o('l1', ledr(R_, True, 20), 515, 215, 1.4, None)
    s.etape('La table', 'Remplis la table de vérité', 'Lis 1 comme « la page est dans la liste » : c’est exactement l’intersection.', m='même table que ∩')
    s.o('t', grille([['a', 'b', 'a ET b'], [0, 0, 0], [0, 1, 0], [1, 0, 0], [1, 1, 1]], 32, 15, lambda i, j, v: '#efeafc' if i == 0 else '#dff5e6' if i == 4 else '#fff').replace('a ET b', 'ET'), 320, 240, .5)
    s.note = 'Dans un processeur, les interrupteurs sont des transistors : des milliards, commandés par d’autres signaux.'
    return s

def c7():
    s = Atelier('La bascule à billes', '')
    s.mat('Une planchette qui bascule compte en binaire toute seule, sans pile.', ('planche de bois', rec(80, 60, 'url(#bois)', 4, '#9a7338', relief=False), 1), ('bascule en T', lig('M0,20 V-24 M-24,20 H24', R_, 9), 2), ('bille', bille(B_, 14), 3), ('vis', rond(7, 'url(#metal)', '#555') + lig('M-4,0 H4', '#555', 2), 2), ('gobelet', gobelet(), 1))
    ba = lig('M0,34 V-36 M-40,34 H40', R_, 12) + rond(7, 'url(#metal)', '#555', 0, 26)
    s.etape('La planche', 'Visse deux bascules', 'Chaque T penche à gauche ou à droite. À gauche : 0. À droite : 1.\nCelle du haut est l’unité, celle du bas la retenue.', m='deux chiffres binaires')
    s.f(rec(300, 380, 'url(#bois)', 8, '#9a7338', 130, 10, relief=False) + lig('M252,20 V56 M308,20 V56', '#8a5d12', 8), .1); s.o('u', ba, 280, 140, .5, r=-28); s.o('r', ba, 220, 270, 1.3, r=-28); s.lit(500, 170, [(2, '0 0')], 60, C_); s.mot(500, 90, 'retenue, unité', 2, ENC, 17)
    s.etape('Une bille', 'Lâche la première bille', 'Elle roule du côté ouvert, pousse le T en passant et tombe à droite.\nL’unité passe à 1.', m='0 + 1 = 1')
    s.f(rec(150, 70, '#fff', 0, 'none', 440, 120, relief=False), 2.2); s.lit(500, 170, [(2.3, '0 1')], 60, C_)
    s.o('b1', bille(B_, 13), 280, 30, .3, None); s.suit('b1', [(284, 80), (318, 118), (335, 165), (345, 250), (350, 372)], .9, 2.2); s.rot('u', 28, 1.7, .5); s.off('b1', dt=3.6)
    s.etape('Deux billes', 'Lâche la seconde', 'Cette fois elle part à gauche : l’unité revient à 0, et la bille tombe sur le T du bas.\nLa retenue passe à 1.', m='1 + 1 = 10 en binaire, soit 2')
    s.f(rec(150, 70, '#fff', 0, 'none', 440, 120, relief=False), 3.2); s.lit(500, 170, [(3.3, '1 0')], 60, C_)
    s.o('b2', bille(B_, 13), 280, 30, .3, None); s.suit('b2', [(276, 80), (242, 118), (222, 165), (224, 210), (256, 250), (276, 300), (282, 372)], .9, 3); s.rot('u', -28, 1.7, .5); s.rot('r', 28, 3, .5); s.off('b2', dt=4.4)
    s.etape('Les portes', 'Traduis en portes logiques', 'L’unité vaut 1 si une seule des deux entrées vaut 1 : OU exclusif.\nLa retenue vaut 1 si les deux valent 1 : ET.', m='somme = a ⊕ b, retenue = a ET b')
    s.o('t', grille([['a', 'b', 'ret.', 'unité'], [0, 0, 0, 0], [0, 1, 0, 1], [1, 0, 0, 1], [1, 1, 1, 0]], 40, 14, lambda i, j, v: '#efeafc' if i == 0 else '#dff5e6' if v == 1 and j > 1 else '#fff'), 520, 300, .5)
    s.note = 'Ajoute des bascules en dessous et tu obtiens un compteur : 3 bascules comptent jusqu’à 7.'
    return s

def c8():
    s = Atelier('La porte qui fait toutes les autres', bois())
    s.mat('La LED est allumée au repos. Il faut appuyer sur les deux boutons pour l’éteindre : c’est NON-ET.', ('support et 2 piles AA', g(-62, -30, piles(), .95), 1), ('interrupteur', inter(), 2), ('LED verte', g(0, -10, ledr(V_, False)), 1), ('résistance 220 Ω', '<path d="M-44,0 H44" stroke="#a9adb3" stroke-width="3"/>' + rec(44, 16, '#e3c79a', 7), 1), ('fil', fil('M-40,10 C-10,-40 10,40 40,-8', '#d9363e', '#8c1d23'), 6))
    s.etape('Le détour', 'Mets les interrupteurs à côté de la LED', 'Le courant traverse la résistance, puis la LED. À côté, un raccourci avec a et b à la file, encore ouvert.', p='circuit en dérivation')
    s.f(fil('M110,70 H200', R_, '#8c1d23') + fil('M260,70 H330 V130', R_, '#8c1d23') + fil('M330,70 H480 V120', R_, '#8c1d23') + fil('M480,170 V215', R_, '#8c1d23') + fil('M480,265 V350 H110', '#3a3d44', '#111') + fil('M325,200 V350', '#3a3d44', '#111') + fil('M110,70 V160', R_, '#8c1d23') + fil('M110,240 V350', '#3a3d44', '#111'), 2); s.o('p', '<g transform="rotate(90)">' + g(-65, -31, piles()) + '</g>', 110, 200, .2)
    s.o('r', rec(60, 18, '#e3c79a', 8), 230, 70, .8); s.o('l0', ledr(V_, False, 20), 330, 160, 1.2); s.o('l', ledr(V_, True, 20), 330, 160, 3, None)
    V = lambda on: '<g transform="rotate(90)">' + inter(on) + '</g>'
    s.o('a', V(False), 480, 145, 1.4); s.o('b', V(False), 480, 240, 1.7); s.mot(540, 150, 'a', 1.6, ENC, 20); s.mot(540, 246, 'b', 1.9, ENC, 20)
    s.etape('NON-ET', 'Ferme a, puis b', 'Un seul : la LED reste allumée. Les deux : le courant prend le raccourci et la LED s’éteint.', m='a NON-ET b = 0 seulement si a = b = 1', p='le courant choisit le chemin sans résistance')
    s.off('a', dt=1); s.o('a1', V(True), 480, 145, 1, None); s.off('b', dt=3.4); s.o('b1', V(True), 480, 240, 3.4, None); s.off('l', dt=3.6)
    s.etape('NON', 'Attache a et b ensemble', 'Une tige relie les deux leviers : ils bougent en même temps.\nAppuyé : éteint. Relâché : allumé. C’est la porte NON.', m='NON a = a NON-ET a')
    s.f(lig('M505,145 V240', O_, 10), .4); s.off('a1', 'b1', dt=2); s.on('a', 'b', 'l', dt=2)
    s.etape('Tout le reste', 'Empile des NON-ET', 'NON-ET suivi de NON donne ET. NON sur chaque entrée puis NON-ET donne OU.\nAvec une seule sorte de brique, on construit tout.', m='complétude fonctionnelle')
    s.f(rec(300, 150, '#fffdf2', 8, '#c9b98a', 180, 225, relief=False) + g(190, 255, lignes('', 1)) + T(200, 262, 'ET', 19, a='start') + T(200, 302, 'OU', 19, a='start') + T(200, 342, 'NON', 19, a='start') + ''.join(g(270 + i * 62, y, fiche('N-ET', 54, 28, '#efeafc', 14, C_)) for y, n in ((256, 2), (296, 3), (336, 1)) for i in range(n)), .5)
    s.note = 'L’ordinateur qui a guidé Apollo vers la Lune était construit avec une seule sorte de porte.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
