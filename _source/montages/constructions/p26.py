"""Projet 26, évaluer la menace quantique."""
from bib import *

def c1():
    s = Atelier('Le puzzle renversé', table())
    s.mat('Renverser la boîte : une seconde. Refaire le puzzle : tout l’après-midi.', ('pièce de puzzle', rec(34, 34, B_, 4) + rond(8, B_, '#00000055', 18), 24), ('boîte de puzzle', boite('puzzle', 90, 56), 1), ('minuteur', chrono(), 1), ('cadenas', cadenas(True), 1))
    import random; rd = random.Random(6); G = [(70 + (i % 6) * 34, 110 + (i // 6) * 34) for i in range(24)]
    s.etape('Fini', 'Pose le puzzle terminé', 'Deux nombres premiers bien rangés : p et q.', m='p et q connus')
    for i, p in enumerate(G): s.o(f'p{i}', rec(33, 33, [B_, V_, O_, C_][(i % 6 + i // 6) % 4], 3), *p, .2 + i * .04)
    s.etape('Facile', 'Mélange', 'Une seconde. Multiplier, c’est pareil.', m='p × q = n : immédiat')
    for i in range(24): s.va(f'p{i}', 340 + rd.random() * 270, 60 + rd.random() * 230, .5 + i * .02, .8); s.rot(f'p{i}', rd.randint(-160, 160), .5 + i * .02, .8)
    s.o('c1', chrono('1 s', 34), 160, 360, 2)
    s.etape('Difficile', 'Remets tout en place', 'Pièce après pièce… Retrouver p et q à partir de n est encore bien pire.', m='n ⟶ p, q : extrêmement long', d=9)
    for i in range(9): s.va(f'p{i}', *G[i], .6 + i * .85, .6); s.rot(f'p{i}', 0, .6 + i * .85, .6)
    s.etape('Le cadenas', 'Voilà ce qui protège tes achats', 'Le https de ton navigateur parie sur cette difficulté. Si quelqu’un trouve un raccourci, le pari est perdu.', m='sécurité de RSA = factoriser est dur'); s.o('k', cadenas(True), 480, 356, .5); s.f(T(560, 364, 'https', 22, V_), 1)
    s.note = 'Personne n’a jamais prouvé que ce raccourci n’existe pas pour un ordinateur classique.'
    return s

def c2():
    s = Atelier('Le labyrinthe aux portes doubles', '<rect width="640" height="400" fill="#f1eadf"/>')
    s.mat('À chaque porte, gauche ou droite. Dix portes seulement, et déjà 1 024 chemins.', ('flèche en carton', vec(-34, 0, 34, 0, C_, 7), 20), ('laine', ficelle(), 1), ('jeton 0 ou 1', jeton('0', B_, 18), 20), ('trésor', boite('', 60, 40, 'url(#or)'), 1))
    N = lambda n, i: (320 + 580 * ((i + .5) / 2 ** n - .5), 40 + n * 62)
    ar = lambda n: ''.join(lig('M%.0f,%.0f L%.0f,%.0f' % (*N(n - 1, i // 2), *N(n, i)), '#b98d58', max(2, 7 - n)) for i in range(2 ** n)) + ''.join(rond(max(4, 11 - n * 1.5), B_ if i % 2 == 0 else O_, '#fff', round(N(n, i)[0]), N(n, i)[1]) for i in range(2 ** n))
    s.etape('Une porte', 'Choisis 0 ou 1', 'Deux chemins.', m='1 bit : 2'); s.f(ar(1) + rond(12, C_, '#fff', 320, 40), .4); s.mot(570, 60, '2 chemins', 1, C_)
    s.etape('Cinq portes', 'Continue', '4, 8, 16, 32 chemins.', m='5 bits : 2⁵ = 32'); [s.f(ar(n), .4 + (n - 2) * 1.3) for n in range(2, 6)]
    s.etape('Un essai', 'Suis un seul chemin', 'Mauvaise clé. Il faut revenir et tout recommencer.', m='une clé = un chemin'); ch = [(320, 40)] + [N(n, 21 >> (5 - n)) for n in range(1, 6)]; s.tr('M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in ch), R_, .5, 2.4, 600, 6); s.mot(400, 380, 'raté', 3.2, R_, 18)
    s.etape('128 portes', 'Imagine', '!Le nombre de chemins a 39 chiffres. Un milliard d’essais par seconde depuis la naissance de l’Univers : on en aurait à peine commencé l’exploration.', m='2¹²⁸ ≈ 3,4 × 10³⁸'); s.o('f', fiche('2¹²⁸ : 39 chiffres', 200, 44, '#fdecec', 19, R_), 112, 44, .6)
    s.note = 'Ajouter une seule porte double le travail de l’espion, mais ne coûte presque rien au gardien.'
    return s

def c3():
    s = Atelier('La balançoire de Grover', '')
    s.mat('Pousse au bon rythme : la bonne réponse monte, les autres s’effacent.', ('barre de papier', rec(14, 50, B_, 2), 16), ('barre rouge (la bonne)', rec(14, 50, R_, 2), 1), ('règle (la moyenne)', g(-70, -12, regle(300), .47), 1))
    n = 16; k0 = 10; X = lambda i: 60 + i * 34; y0 = 230
    s.etape('Au départ', 'Seize barres égales', 'Toutes les réponses ont la même chance : 1 sur 16.', m='amplitude 1/√16 = 0,25')
    A = [.25] * n; et = [[(s.t, a)] for a in A]
    s.f(lig(f'M36,{y0} H604', '#5b6880', 2.5), .1)
    def tour(dt):
        A[k0] = -A[k0]; [et[i].append((s.t + dt, et[i][-1][1])) or et[i].append((s.t + dt + .9, A[i])) for i in range(n)]
        m_ = sum(A) / n; [A.__setitem__(i, 2 * m_ - A[i]) for i in range(n)]; [et[i].append((s.t + dt + 1.3, et[i][-1][1])) or et[i].append((s.t + dt + 2.4, A[i])) for i in range(n)]
    s.libre(lambda t: ''.join(f'<rect x="{X(i)-12}" width="24" rx="2" fill="{R_ if i == k0 else B_}" opacity="0" y="{y0-40}" height="40">{appear(t + .3 + i * .08)}{anim("y", [(a, round(y0 - max(0, v) * 185, 1)) for a, v in et[i]])}{anim("height", [(a, round(abs(v) * 185 + .5, 1)) for a, v in et[i]])}</rect>' for i in range(n)))
    s.etape('Le geste', 'Retourne la bonne, puis fais le miroir', 'On la bascule vers le bas, puis on retourne tout autour de la moyenne. Elle ressort plus haute.', m='réflexion autour de la moyenne'); tour(.6); s.mot(X(k0), 300, 'la bonne', 1.6, R_, 16, 3.4)
    s.etape('Encore', 'Refais-le deux fois', 'Trois gestes en tout : 0,98 d’amplitude, 96 % de chances.', m='≈ π/4 × √16 ≈ 3 gestes'); tour(.3); tour(3.3)
    s.etape('En grand', 'Compte pour un million', 'Classique : 500 000 essais en moyenne. Grover : environ 1 000 gestes.', m='√1 000 000 = 1 000'); s.f(rec(520, 26, G_, 3, x=60, y=300) + T(70, 319, 'classique : 500 000', 15, '#fff', a='start'), .5); s.f(rec(8, 26, V_, 2, x=60, y=344) + T(80, 363, 'Grover : 1 000', 15, V_, a='start'), 1.6)
    s.note = 'Un geste de trop, et la bonne réponse redescend : il faut s’arrêter au bon moment.'
    return s

def c4():
    s = Atelier('La muraille deux fois plus haute', '<rect width="640" height="400" fill="#dcecf9"/><path d="M0,330 H640 V400 H0Z" fill="#9cc78a"/>')
    s.mat('L’attaquant a une échelle magique. Il suffit de doubler le mur.', ('brique', rec(50, 24, '#b5533c', 2), 40), ('échelle', lig('M-14,-40 V40 M14,-40 V40' + ''.join(f' M-14,{y} H14' for y in range(-30, 40, 14)), '#a9782f', 5), 1), ('figurine', g(0, -5, perso(N_), .8), 1))
    mur = lambda n: ''.join(rec(50, 22, '#b5533c' if (i + j) % 2 else '#a84a35', 1, '#e6c9bd', x=j * 50 - 75, y=-22 * (i + 1), relief=False) for i in range(n) for j in range(3))
    s.etape('Le mur', 'Construis 6 rangées', 'Une clé de 128 bits. Personne ne grimpe.', m='2¹²⁸ essais'); s.o('m', mur(6), 220, 330, .3); s.o('a', perso(N_, nom=''), 70, 290, 1); s.f(T(220, 358, '128 bits', 18), 1)
    s.etape('L’échelle', 'Donne-lui Grover', 'Pour lui, c’est comme si le mur n’avait que 3 rangées.', m='√(2¹²⁸) = 2⁶⁴'); s.f(rec(150, 66, '#dcecf9', 0, 'none', 145, 198, relief=False, op=.75) + lig('M130,264 H310', R_, 4, 'stroke-dasharray="9 7"') + T(338, 270, '64', 20, R_), .8)
    s.etape('La parade', 'Double le mur', 'Une clé de 256 bits : 12 rangées.', m='√(2²⁵⁶) = 2¹²⁸'); s.o('m2', mur(12), 480, 330, .4); s.f(T(480, 358, '256 bits', 18), .8)
    s.etape('Le résultat', 'Mesure ce qui reste', 'Même avec l’échelle, il reste 6 rangées : la sécurité d’avant.', m='gain quadratique : on compense en doublant'); s.f(lig('M390,198 H570', V_, 4, 'stroke-dasharray="9 7"') + T(600, 204, '128', 20, V_), .6)
    s.note = 'C’est pour cela que beaucoup d’outils chiffrent déjà avec des clés de 256 bits.'
    return s

def c5():
    s = Atelier('Le rythme caché dans la frise', bois())
    s.mat('Une suite de nombres se répète. Trouve son rythme, et le coffre s’ouvre.', ('carreau numéroté', rec(34, 34, '#fff', 3, '#8b9098', relief=False) + T(0, 7, '7', 18), 12), ('papier calque', rec(70, 40, '#e8eef6', 2, '#a5b4c8', relief=False, op=.7), 1), ('coffre « 15 »', boite('15', 60, 50), 1))
    L = [pow(7, k_, 15) for k_ in range(12)]; Cc = {1: B_, 7: O_, 4: V_, 13: C_}
    s.etape('La suite', 'Multiplie par 7, garde le reste par 15', '1, 7, 4, 13, puis encore 1, 7, 4, 13…', m='7ᵏ mod 15')
    for i, v in enumerate(L): s.o(f'c{i}', rec(42, 50, Cc[v], 4) + T(0, 8, v, 22, '#fff'), 55 + i * 48, 90, .3 + i * .35)
    s.etape('Le rythme', 'Glisse un calque', 'Tout retombe pile en décalant de 4.', m='période r = 4'); s.o('k', rec(186, 60, '#fff', 5, R_, tw=5, relief=False, op=.35), 127, 90, .3); s.va('k', 319, 90, 1.4, 1); s.va('k', 511, 90, 3.4, 1); s.mot(320, 150, 'période 4', 4.4, R_, 19)
    s.etape('Fourier', 'Écoute la suite comme un son', 'Un ordinateur quantique la joue toute d’un coup. Sa transformée de Fourier fait ressortir le rythme.', m='transformée de Fourier quantique'); s.f(axes(60, 300, 240, 110, '', '') + ''.join(rec(12, 90 if i % 4 == 0 else 5, C_, 1, x=74 + i * 17, y=300 - (90 if i % 4 == 0 else 5)) for i in range(13)) + T(180, 326, 'pics réguliers', 15, C_), .5)
    s.etape('Le coffre', 'Utilise la période', '7² = 49. 49 − 1 = 48 partage 3 avec 15, et 49 + 1 = 50 partage 5. Donc 15 = 3 × 5 !', m='pgcd(7² ± 1 ; 15) = 3 et 5'); s.o('b', boite('15', 100, 80, size=28), 400, 290, .4); s.f(vec(460, 290, 500, 290, V_, 6), 1.4); s.o('f', fiche('3 × 5', 110, 54, '#e9f7ee', 26, V_), 566, 290, 1.8)
    s.note = 'Peter Shor a trouvé cette recette en 1994. Pour 15, des laboratoires l’ont déjà vérifiée.'
    return s

def c6():
    s = Atelier('Le vélo et la fusée', '<rect width="640" height="400" fill="#eef3fb"/>')
    s.mat('Aller deux fois plus vite, ou changer de monde.', ('vélo en fil de fer', rond(14, 'none', N_, -20, 10, 4) + rond(14, 'none', N_, 20, 10, 4) + lig('M-20,10 L-4,-12 L12,-12 L20,10 M-4,-12 L4,10 L-20,10', R_, 4), 1), ('fusée en papier', g(0, 0, fusee(), .8), 1), ('papier quadrillé', feuille(80, 84, True), 1))
    X = lambda b: 60 + b * 1.05; ax = axes(60, 350, 540, 320, 'taille de la clé', 'temps pour casser')
    s.etape('Le classique', 'Trace le temps d’un ordinateur ordinaire', 'La courbe décolle : casser devient vite impossible.', m='exponentiel'); s.f(ax, .1); s.tr('M' + ' L'.join(f'{60+x},{350-min(320, 6*math.exp(x/45)-6):.0f}' for x in range(0, 181, 5)), G_, .4, 2.4, 700, 6); s.mot(300, 50, 'classique', 2.6, G_, 17)
    s.etape('Le vélo', 'Ajoute Grover', 'La courbe décolle aussi, un peu plus loin. Agrandir la clé suffit à le semer.', m='N ⟶ √N : quadratique'); s.tr('M' + ' L'.join(f'{60+x},{350-min(320, 6*math.exp(x/90)-6):.0f}' for x in range(0, 361, 5)), O_, .4, 2.4, 800, 6); s.mot(490, 90, 'Grover', 2.6, O_, 17)
    s.etape('La fusée', 'Ajoute Shor', 'Presque plate ! Une clé deux fois plus longue ne l’arrête pas.', m='polynomial : exponentiel battu'); s.tr('M' + ' L'.join(f'{60+x},{350-x*x/5200:.0f}' for x in range(0, 521, 10)), R_, .4, 2.4, 800, 6); s.mot(530, 274, 'Shor', 2.6, R_, 17)
    s.etape('La conclusion', 'Range tes défenses', 'Contre Grover, une clé plus longue. Contre Shor, une autre serrure.', m='gain quadratique ≠ gain exponentiel'); s.o('f', fiche('contre Shor :\nchanger de serrure', 200, 64, '#fdecec', 18, R_), 510, 185, .5)
    s.note = 'RSA tombe devant Shor ; le chiffrement symétrique, lui, n’a affaire qu’à Grover.'
    return s

def c7():
    s = Atelier('Les marches de l’escalier', '')
    s.mat('Chaque marche est dix fois plus haute que la précédente. Où en sommes-nous ?', ('marche en carton', rec(60, 18, 'url(#cart)', 2, BR), 7), ('drapeau rouge', lig('M0,30 V-30', '#555', 4) + pol('M0,-30 L30,-20 L0,-10Z', R_), 1), ('figurine', g(0, -5, perso(B_), .8), 1))
    X = lambda k_: 50 + k_ * 80; Y = lambda k_: 330 - k_ * 42; N = ['10', '100', '1 000', '10 000', '100 000', '1 million', '10 millions']
    s.etape('L’escalier', 'Construis sept marches', '10, 100, 1 000, et ainsi de suite.', m='échelle logarithmique : puissances de 10')
    for i in range(7): s.o(f'm{i}', rec(80, 370 - Y(i), 'url(#cart)', 0, BR, x=0, y=0, relief=False) + T(40, 22, N[i], 13, '#4a3208'), X(i), Y(i), .2 + i * .4, (0, 60))
    s.etape('Aujourd’hui', 'Monte jusqu’en 2026', 'Quelques centaines à quelques milliers de qubits.', m='≈ 10² à 10³'); s.o('p', perso(B_), X(0) + 40, Y(0) - 32, .3, e=.75); s.suit('p', [(X(1) + 40, Y(1) - 32), (X(2) + 40, Y(2) - 32)], 1, 2); s.mot(X(2) + 40, Y(2) - 92, '2026', 3.2, B_, 19)
    s.etape('Le but', 'Plante le drapeau', 'Presque un million de qubits pour casser RSA-2048 en une semaine. Vingt millions pour le faire en 8 heures.', m='≈ 10⁶ à 2 × 10⁷'); s.o('d', lig('M0,0 V-56', '#555', 5) + pol('M0,-56 L46,-42 L0,-28Z', R_), X(5) + 40, Y(5), .5); s.o('d2', lig('M0,0 V-46', '#555', 4) + pol('M0,-46 L34,-34 L0,-22Z', O_), X(6) + 50, Y(6), 1.4)
    s.etape('L’écart', 'Compte les marches', 'Environ trois marches : mille fois plus de qubits. Et il faut aussi corriger leurs erreurs.', m='10⁶ ÷ 10³ = 1 000'); s.f(lig(f'M{X(2)+80},{Y(2)-60} Q{X(3)+60},{Y(5)-90} {X(5)+20},{Y(5)-66}', C_, 5, 'stroke-dasharray="10 8"'), .5); s.mot(X(3) - 30, 90, '× 1 000 encore', 1.6, C_, 20)
    s.note = 'Entre 2021 et 2025, le nombre estimé a été divisé par vingt : les progrès viennent aussi des mathématiques.'
    return s

def c8():
    s = Atelier('Le parapluie du matin', '<rect width="640" height="400" fill="#dfe9f3"/>')
    s.mat('Tu ne sais pas s’il va pleuvoir. Tu prends quand même le parapluie : il ne coûte presque rien.', ('parapluie', pol('M-40,0 A40,40 0 0 1 40,0Z', C_) + lig('M0,0 V36 q0,8 -9,8', '#555', 5), 1), ('nuage', nuage('#9aa7b8'), 1), ('enveloppe à garder 20 ans', enveloppe('20 ans'), 1), ('calendrier', fiche('?', 50, 50, size=26), 1))
    s.etape('Le nuage', 'Regarde l’horizon', 'La théorie est solide depuis 1994. La date de l’averse : inconnue.', m='risque = gravité × probabilité'); s.o('n', nuage('#8895a8', 1.7), 540, 80, .4); s.o('q', fiche('quand ?', 90, 40, '#fff', 18), 580, 160, 1)
    s.etape('Les voleurs patients', 'Certains gardent tes messages', 'Ils copient aujourd’hui ce qu’ils liront peut-être dans quinze ans.', m='récolter maintenant, déchiffrer plus tard'); s.o('v', perso(N_, nom='espion'), 90, 290, .3, e=1.1); [(s.o(f'e{i}', enveloppe('', 60, 40), 330, 290, .8 + i * .9, None), s.va(f'e{i}', 170 + i * 6, 316 - i * 12, 1 + i * .9, .9)) for i in range(4)]
    s.etape('Le parapluie', 'Ouvre-le avant la pluie', 'De nouveaux codes résistants existent. On les installe dès maintenant, à côté des anciens.', m='cryptographie post-quantique'); s.o('t', perso(B_, nom='toi'), 420, 290, .2, e=1.2); s.o('p', pol('M-84,0 A84,84 0 0 1 84,0 q-14,-14 -28,0 q-14,-14 -28,0 q-14,-14 -28,0 q-14,-14 -28,0 q-14,-14 -28,0 q-14,-14 -28,0Z', C_) + lig('M0,-4 V70', '#555', 6), 440, 220, .8)
    s.etape('L’averse', 'Il pleut', 'Ou pas. Dans les deux cas, tu es au sec.', m='décider sous incertitude'); s.va('n', 440, 60, .4, 1.6); s.off('q', dt=.4)
    s.libre(lambda t: f'<g opacity="0">{appear(t + 1.8)}' + ''.join(f'<path d="M{x},96 v12" stroke="#4aa8e0" stroke-width="3"><animateTransform attributeName="transform" type="translate" values="0 0;0 {(108 - math.sqrt(84**2 - (x-440)**2)) if abs(x-440) < 84 else 220:.0f}" dur=".7s" begin="{(i*.23)%.7:.2f}s" repeatCount="indefinite"/></path>' for i, x in enumerate(range(338, 545, 17))) + '</g>')
    s.note = 'La suite au projet 27 : fabriquer ce parapluie.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
