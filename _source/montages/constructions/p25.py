"""Projet 25, simuler une molécule avec des qubits."""
from bib import *
violet = '<rect width="640" height="400" fill="#f3f0fa"/>'

def c1():
    s = Atelier('Les deux robinets en série', '')
    s.mat('L’eau coule seulement si les deux robinets sont ouverts. Mais si elle ne coule pas… lequel est fermé ?', ('robinet', rond(22, 'url(#metal)', '#555') + rec(8, 34, G_, 3, x=-4, y=-34), 2), ('tuyau', tube(90, 24), 3), ('verre', verre(.5), 1))
    s.etape('Le tuyau', 'Pose deux robinets', 'C’est une porte ET : 1 et 1 donnent 1.', m='ET(1, 1) = 1'); s.f(rec(420, 34, '#dff1fb', 4, '#7fa9c4', 50, 110, 3, False), .2); s.o('a', rond(24, 'url(#metal)', '#555') + rec(9, 44, R_, 4, x=-4.5, y=-44), 180, 112, .6, r=90); s.o('b', rond(24, 'url(#metal)', '#555') + rec(9, 44, R_, 4, x=-4.5, y=-44), 340, 112, 1, r=90); s.o('v', verre(.6), 490, 220, 1.4)
    s.f(lig('M54,127 H466 Q490,127 490,170', '#4aa8e0', 14), 2, 7); s.f(T(180, 60, '1', 24, V_) + T(340, 60, '1', 24, V_) + T(560, 226, '1', 26, V_), 2.4, 7)
    s.etape('Trois échecs', 'Ferme l’un, l’autre, puis les deux', 'Trois situations différentes, un même résultat : 0.', m='ET(0, 0) = ET(0, 1) = ET(1, 0) = 0'); s.rot('a', 0, .4, .5); s.lit(180, 60, [(.5, '0'), (2.5, '1'), (4.5, '0')], 24, R_); s.rot('a', 90, 2.4, .5); s.rot('b', 0, 2.4, .5); s.rot('a', 0, 4.4, .5); s.lit(340, 60, [(.5, '1'), (2.5, '0'), (4.5, '0')], 24, R_); s.lit(560, 226, [(.5, '0')], 26, R_); s.off('v', dt=.3); s.o('v0', verre(.02), 490, 220, .3, None)
    s.etape('L’enquête', 'Regarde seulement le verre', 'Pas d’eau. Impossible de savoir ce qui s’est passé.', m='fonction non injective'); s.o('c', rec(400, 150, 'url(#cart)', 4, BR) + T(0, 14, '?', 44, '#5c421a'), 260, 86, .5, (0, -120))
    s.etape('La perte', 'Compte ce qui a disparu', '4 entrées, 2 sorties. L’information perdue devient un peu de chaleur : ton ordinateur chauffe aussi pour cela.', p='effacer un bit coûte de l’énergie (Landauer)'); s.o('f', fiche('4 entrées ⟶ 2 sorties', 250, 48, '#fdecec', 20, R_), 260, 320, .5)
    s.note = 'Une porte réversible doit avoir autant de sorties différentes que d’entrées différentes.'
    return s

def c2():
    s = Atelier('La carte qu’on retourne', table())
    s.mat('Une porte quantique est un geste : tourner, retourner. Un geste, une matrice.', ('carte à deux faces', fiche('|0⟩', 60, 76, '#e8f2fd', 22, B_), 1), ('miroir', miroir(), 1), ('tableau 2 × 2', grille([[0, 1], [1, 0]], 30, 16), 1))
    def carte(l, c, f): return rec(90, 120, f, 8, c, relief=False, tw=3) + T(0, 12, l, 36, c)
    z, u = carte('|0⟩', B_, '#e8f2fd'), carte('|1⟩', O_, '#fdf0e2')
    s.etape('La carte', 'Pose la face |0⟩', 'Un qubit bien rangé.', m='|0⟩ = (1, 0)'); s.o('a', z, 120, 220, .4)
    s.etape('La porte NON', 'Retourne-la', '|0⟩ devient |1⟩.', m='X|0⟩ = |1⟩'); s.o('x', grille([[0, 1], [1, 0]], 46, 22) + T(0, -62, 'X', 24, C_), 300, 200, .3); s.f(vec(180, 200, 232, 200, C_, 6) + vec(368, 200, 420, 200, C_, 6), .8); s.o('b', u, 490, 220, 1.6)
    s.etape('La recette', 'Lis la matrice', 'Première colonne : où part |0⟩. Seconde colonne : où part |1⟩.', m='colonnes = images de la base'); s.f(f'<rect x="254" y="154" width="46" height="92" fill="none" stroke="{B_}" stroke-width="4" rx="4"/>', .5); s.f(f'<rect x="300" y="154" width="46" height="92" fill="none" stroke="{O_}" stroke-width="4" rx="4"/>', 2)
    s.etape('Deux gestes', 'Retourne deux fois', 'On revient à |0⟩. Enchaîner les gestes, c’est multiplier les matrices.', m='X × X = I'); s.off('b', dt=.8); s.o('c', z, 490, 220, .9, None); s.mot(300, 290, 'X puis X : rien', 1.6, V_, 18)
    s.note = 'Un programme quantique, c’est une longue liste de rotations.'
    return s

def c3():
    s = Atelier('Le disque et la pâte écrasée', violet)
    s.mat('Tourner se défait. Écraser, non.', ('disque avec un dessin', rond(34, '#fff', C_) + coeur(R_, .8), 1), ('punaise au centre', punaise(), 1), ('boule de pâte', rond(28, ROSE), 1), ('livre lourd', livre(B_), 1))
    d = rond(80, '#fff', C_, w=4) + coeur(R_, 1.8) + rond(5, ENC, 'none', 0, -66)
    s.etape('Tourner', 'Fais pivoter le disque', 'Le dessin change de direction, pas de taille.', m='U : rotation'); s.o('d', d, 170, 170, .4, None); s.rot('d', 130, 1.4, 2)
    s.etape('Défaire', 'Tourne dans l’autre sens', 'Retour exact au départ. Rien n’a été perdu.', m='U⁻¹ = U†'); s.rot('d', 0, .6, 2.4); s.mot(170, 290, 'réversible', 3.2, V_, 20)
    s.etape('Écraser', 'Pose le livre sur la pâte', 'Impossible de retrouver la forme de départ.', m='projection : pas d’inverse'); s.o('p', rond(48, ROSE) + rond(6, '#fff', 'none', -14, -12), 470, 190, .3); s.o('l', '<g transform="rotate(90)">' + livre(B_, '', 60, 150) + '</g>', 470, 60, .6); s.va('l', 470, 206, 1.4, .6); s.off('p', dt=1.8); s.o('q', '<ellipse rx="78" ry="12" fill="#e0567a" stroke="#00000055"/>', 470, 246, 1.8, None); s.va('l', 470, 80, 3, 1); s.mot(470, 290, 'perdu', 4, R_, 20)
    s.etape('La loi', 'Compare les longueurs', 'Une porte quantique garde toujours la longueur 1 : les probabilités font toujours 100 %.', m='U†U = I ⟺ longueurs conservées'); s.f(vec(170, 170, 170, 96, ENC, 6), .4); s.o('f', fiche('porte quantique = rotation', 280, 46, '#efeafc', 19, C_), 320, 350, .8)
    s.note = 'Seule la mesure écrase : c’est la seule étape sans retour.'
    return s

def c4():
    s = Atelier('Le diapason à 45 degrés', violet)
    cx, cy, r = 200, 230, 130
    s.mat('Le même geste, deux fois : la première fois il mélange, la seconde il démêle.', ('flèche en carton', vec(-34, 0, 34, 0, C_, 7), 1), ('miroir', miroir(), 1), ('rapporteur', g(0, 14, rapporteur(), .5), 1))
    s.etape('Le départ', 'Pointe la flèche vers |0⟩', 'Un qubit bien sage.', m='|0⟩'); s.f(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="#c9ccd6" stroke-width="2"/>' + lig(f'M{cx-r},{cy} H{cx+r} M{cx},{cy-r} V{cy+r}', '#c9ccd6', 2) + T(cx + r + 24, cy + 7, '|0⟩', 20, B_) + T(cx, cy - r - 14, '|1⟩', 20, O_), .1); s.o('v', vec(0, 0, r - 4, 0, C_, 8), cx, cy, .6, None)
    s.etape('Le miroir', 'Pose un miroir à 22,5°', 'La porte de Hadamard est un miroir, placé à mi-chemin.', m='H = réflexion d’axe 22,5°'); a = math.radians(22.5); s.f(lig(f'M{cx-150*math.cos(a):.0f},{cy+150*math.sin(a):.0f} L{cx+150*math.cos(a):.0f},{cy-150*math.sin(a):.0f}', '#6fb6dd', 7), .5)
    s.etape('Hadamard', 'Regarde le reflet', 'La flèche saute à 45° : autant de 0 que de 1.', m='H|0⟩ = (|0⟩ + |1⟩)/√2'); s.rot('v', -45, .6, 1.6); s.o('p', ''.join(rec(56, 90, c, 3, y=-90, x=x) + T(x + 28, 24, l, 19, c) + T(x + 28, -100, '50 %', 17, c) for x, c, l in ((-70, B_, '0'), (14, O_, '1'))), 510, 210, 2)
    s.etape('Encore', 'Refais le même geste', 'Le reflet du reflet : retour à |0⟩, à 100 %. Un pile ou face qu’on a défait !', m='H × H = I'); s.rot('v', 0, .6, 1.6); s.off('p', dt=1.6); s.o('q', rec(56, 180, B_, 3, x=-70, y=-180) + rec(56, 3, O_, 1, x=14, y=-3) + T(-42, 24, '0', 19, B_) + T(42, 24, '1', 19, O_) + T(-42, -190, '100 %', 17, B_), 510, 300, 1.8)
    s.note = 'Avec de vraies pièces, deux lancers ne ramènent jamais au départ : voilà ce qui est quantique.'
    return s

def c5():
    s = Atelier('Les serrures qui doublent', bois())
    s.mat('Chaque qubit de plus double le nombre de cases à remplir.', ('case (une amplitude)', rec(30, 30, C_, 3), 1024), ('ruban plié', rec(80, 16, O_, 2), 1), ('feutre', g(-25, 25, feutre()), 1))
    def bl(n, u, col): w = 2 ** ((n + 1) // 2); return ''.join(rec(u - 2, u - 2, col, 2, 'none', (i % w) * u, (i // w) * u, relief=False) for i in range(2 ** n))
    s.etape('Un, deux, trois', 'Range les cases', '1 qubit : 2 cases. 2 qubits : 4. 3 qubits : 8.', m='2¹, 2², 2³')
    for i, n in enumerate((1, 2, 3)): s.o(f'a{n}', bl(n, 24, [B_, V_, C_][i]) + T(0, -14, f'{n} : {2**n} cases', 16, a='start'), 40 + i * 140, 60, .4 + i * 1.2)
    s.etape('Ça grandit', 'Six qubits', '64 cases. Et chaque étape double encore.', m='2⁶ = 64'); s.o('a6', bl(6, 18, O_) + T(0, -14, '6 : 64 cases', 16, a='start'), 470, 60, .5)
    s.etape('Ça déborde', 'Dix qubits', '1 024 cases : la table est pleine. Attention, ce n’est pas 2 × 10.', m='2ⁿ et non 2n'); s.o('a10', bl(10, 5, R_) + T(0, -14, '10 : 1 024 cases', 16, a='start'), 60, 200, .5)
    s.etape('Cinquante', 'Imagine 50 qubits', 'Plus d’un million de milliards de nombres. Aucun ordinateur ordinaire ne les range tous.', m='2⁵⁰ ≈ 1,1 × 10¹⁵'); s.o('f', fiche('50 qubits :\n1 125 899 906 842 624 cases', 310, 70, '#efeafc', 19, C_), 440, 300, .6)
    s.note = 'Plier une feuille 50 fois donnerait une épaisseur comparable à la distance Terre-Soleil : même doublement.'
    return s

def c6():
    s = Atelier('Les dés jumeaux', violet)
    s.mat('On fabrique une paire : une pièce qui hésite, puis un miroir qui copie.', ('carte |0⟩', fiche('|0⟩', 60, 60, '#e8f2fd', 22, B_), 2), ('porte H', rec(46, 46, C_, 6) + T(0, 10, 'H', 26, '#fff'), 1), ('porte CNOT', rond(8, ENC, 'none', 0, -20) + lig('M0,-20 V20', ENC, 4) + rond(16, '#fff', ENC, 0, 20, 4) + lig('M-16,20 H16 M0,4 V36', ENC, 4), 1))
    s.etape('Les fils', 'Tire deux fils', 'Un par qubit. Les deux commencent à |0⟩.', m='|00⟩'); s.f(lig('M90,110 H600 M90,230 H600', '#5b6880', 4) + T(56, 118, '|0⟩', 24, B_) + T(56, 238, '|0⟩', 24, B_), .3)
    s.etape('Hésiter', 'Mets H sur le premier', 'Le premier devient mi-0, mi-1. Le second attend.', m='(|00⟩ + |10⟩)/√2'); s.o('h', rec(66, 66, C_, 8) + T(0, 14, 'H', 38, '#fff'), 210, 110, .5)
    s.etape('Copier', 'Relie-les avec CNOT', 'Si le premier vaut 1, le second se retourne. Sinon, il ne bouge pas.', m='CNOT|10⟩ = |11⟩'); s.o('c', rond(11, ENC, 'none') + lig('M0,0 V120', ENC, 5) + rond(24, '#fff', ENC, 0, 120, 5) + lig('M-24,120 H24 M0,96 V144', ENC, 5), 370, 110, .5)
    s.etape('La paire', 'Lis le résultat', 'Seulement 00 ou 11. Les deux autres cas ont disparu.', m='(|00⟩ + |11⟩)/√2 : paire de Bell'); 
    for i, (l, p) in enumerate((('00', 1), ('01', 0), ('10', 0), ('11', 1))): s.o(f'b{i}', (rec(56, 70, V_, 3, y=-70) if p else rec(56, 3, G_, 1, y=-3)) + T(0, 22, l, 18, V_ if p else '#8b9098') + T(0, -80 if p else -12, '50 %' if p else '0 %', 15, V_ if p else '#8b9098'), 200 + i * 80, 362, .4 + i * .5, (0, 30))
    s.note = 'Deux portes suffisent : c’est le « Bonjour » de tout programme quantique.'
    return s

def c7():
    s = Atelier('Les gants dans deux valises', nuit())
    s.mat('Deux valises aux deux bouts du monde. Ouvre l’une, tu connais l’autre.', ('valise', rec(80, 50, O_, 8) + lig('M-12,-25 v-10 h24 v10', '#5c421a', 5), 2), ('gant', main_(), 2), ('avion en papier', pol('M-40,6 L40,-14 L6,16 L-2,4Z', W_), 1))
    va = lambda c: rec(120, 76, c, 10) + lig('M-18,-38 v-14 h36 v14', '#5c421a', 7) + rec(14, 12, J_, 2, y=-6)
    s.etape('La paire', 'Prépare la paire', 'Deux qubits fabriqués ensemble.', m='(|00⟩ + |11⟩)/√2'); s.o('a', va(C_), 260, 200, .3); s.o('b', va(C_), 390, 200, .6)
    s.etape('Le voyage', 'Éloigne-les', 'Paris et Tokyo. Aucun fil entre les deux.', p='à 9 700 km l’un de l’autre'); s.va('a', 110, 200, .5, 2); s.va('b', 530, 200, .5, 2); s.f(T(110, 280, 'Paris', 18, '#fff') + T(530, 280, 'Tokyo', 18, '#fff'), 2.4)
    s.etape('Ouvrir', 'Ouvre celle de Paris', 'Tu lis 1. Au même instant, celle de Tokyo vaut 1.', m='P(11) = P(00) = 1/2'); s.o('ra', fiche('1', 60, 60, '#fdf0e2', 34, O_), 110, 110, .8); s.o('rb', fiche('1', 60, 60, '#fdf0e2', 34, O_), 530, 110, 1.4)
    s.etape('La nuance', 'Ce ne sont pas de vrais gants', 'Un gant était déjà gauche ou droit. Le qubit n’avait rien décidé. Et pourtant, ils sont toujours d’accord.\nOn ne peut pas s’en servir pour envoyer un message.', m='P(01) = P(10) = 0'); s.o('f', fiche('toujours d’accord, jamais prévisible', 330, 46, '#efeafc', 18, C_), 320, 350, .6)
    s.note = 'Einstein parlait d’« action fantôme à distance ». L’expérience lui a donné tort.'
    return s

def c8():
    s = Atelier('La molécule en pâte à modeler', '')
    s.mat('Des électrons, des places libres, et un nombre de rangements qui explose.', ('boule d’oxygène', bille(R_, 24), 1), ('boule d’hydrogène', bille('#f4f5f7', 16), 2), ('cure-dent', brochette(60), 2), ('jeton électron', jeton('e⁻', B_, 15, size=12), 10))
    s.etape('La molécule', 'Fabrique une molécule d’eau', 'Trois boules, deux bâtons, un angle de 104,5°.', c='H₂O'); s.f(lig('M150,150 L90,230 M150,150 L210,230', 'url(#bois)', 9).replace('url(#bois)', '#c9a56a'), .6); s.o('o', bille(R_, 40) + T(0, 9, 'O', 26, '#fff'), 150, 140, .3); s.o('h1', bille('#f4f5f7', 26) + T(0, 7, 'H', 19), 86, 236, .9); s.o('h2', bille('#f4f5f7', 26) + T(0, 7, 'H', 19), 214, 236, 1.2)
    s.etape('Les places', 'Dessine les places des électrons', 'Chaque place est vide ou occupée : 0 ou 1. Comme un qubit !', m='1 place = 1 qubit', c='orbitales'); s.f(''.join(rec(38, 38, '#fff', 4, '#5b6880', 330 + i * 46, 60, relief=False) for i in range(6)), .4)
    import random; R = ['101100', '010110', '110001', '001011', '100110', '011010']
    s.libre(lambda t: ''.join(f'<g opacity="0">{appear(t + .8 + q * 1, t + 1.7 + q * 1 if q < 5 else None, .1)}' + ''.join(g(349 + i * 46, 79, jeton('', B_, 13)) for i, b in enumerate(r) if b == '1') + '</g>' for q, r in enumerate(R)))
    s.etape('L’explosion', 'Compte les rangements', '6 places : 64 rangements. 50 places : un million de milliards. Un ordinateur classique doit tous les noter.', m='2⁶ = 64, 2⁵⁰ ≈ 10¹⁵'); [s.f(rec(h_, 24, R_, 2, x=330, y=130 + i * 34) + T(322, 148 + i * 34, n, 15, a='end'), .5 + i * .8) for i, (n, h_) in enumerate((('6', 8), ('10', 34), ('20', 120), ('50', 290)))]
    s.etape('L’échange', 'Remplace la molécule par des qubits', '50 qubits intriqués portent ces rangements naturellement. On imite la nature avec la nature.', m='50 places ⟷ 50 qubits'); s.o('q', ''.join(rond(9, C_, '#fff', -108 + (i % 10) * 24, -48 + (i // 10) * 24) for i in range(50)) + T(0, 72, '50 qubits', 19, C_), 470, 312, .5)
    s.note = 'But : de meilleurs médicaments, engrais et batteries. Les machines actuelles n’en sont qu’aux toutes petites molécules.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
