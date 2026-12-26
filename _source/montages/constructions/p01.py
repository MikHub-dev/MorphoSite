"""Projet 1, le thermomètre connecté."""
from bib import *

def c1():
    s = Atelier('La chaîne des cinq boîtes', table())
    s.mat('Cinq boîtes, cinq règles, un message. Tu fabriques le thermomètre entier en carton avant de l’étudier pièce par pièce.', ('boîte à chaussures', boite(w=90, h=56), 5), ('fiche cartonnée', fiche('règle'), 5), ('jeton de papier', jeton('T', R_, 24), 1), ('feutre', g(-25, 25, feutre()), 1))
    X = [80, 200, 320, 440, 560]; N = ['capteur', 'conver-\ntisseur', 'radio', 'calcul', 'écran']; V = ['21,5 °C', '0,715 V', '222', '222', '21,61', '21,6 °C']
    s.etape('Les boîtes', 'Aligne cinq boîtes', 'Écris un rôle sur chacune : capteur, convertisseur, radio, calcul, écran.\nChaque boîte ne fait qu’une seule chose. C’est plus simple à construire et à réparer.', m='cinq fonctions, une par boîte', p='chaîne de mesure')
    for i, x in enumerate(X): s.o(f'b{i}', boite(N[i], 92, 84, size=15), x, 278, .2 + i * .7)
    s.etape('Les règles', 'Pose une règle devant chaque boîte', 'La sortie d’une boîte doit être ce que la suivante attend.\nUne tension en sortie, une tension en entrée : les boîtes s’emboîtent.', m='ensemble d’arrivée = ensemble de départ suivant')
    for i, r in enumerate(['°C → V', 'V → N', 'N → N', 'N → °C', 'arrondi']): s.o(f'r{i}', fiche(r, 96, 40, size=16), X[i], 356, .2 + i * .8)
    s.etape('Le voyage', 'Fais passer le jeton', 'Entre avec 21,5 °C. À chaque boîte, réécris le jeton selon la règle.\nÀ la sortie : 21,6 °C. La chaleur est devenue un affichage.', m='composition : f₅ ∘ f₄ ∘ f₃ ∘ f₂ ∘ f₁', p='chaleur, tension, bits, lumière', d=11)
    s.o('j', jeton('', R_, 34), 30, 170, .1, None)
    for i, x in enumerate(X): s.va('j', x + 24, 170, 1 + i * 1.7, .9)
    s.libre(lambda t: '<g>' + anim('transform', [(t + .1, '30 176')] + sum([[(t + 1 + i * 1.7, f'{(X[i-1] + 24) if i else 30} 176'), (t + 1.9 + i * 1.7, f'{x + 24} 176')] for i, x in enumerate(X)], []), 'animateTransform', 'type="translate"') + ecrans(0, 0, [(t + .1, t + 1.5, V[0])] + [(t + 1.5 + i * 1.7, t + 3.2 + i * 1.7 if i < 4 else t + 11, V[i + 1]) for i in range(5)], 15, '#fff') + '</g>')
    s.etape('La panne', 'Échange deux boîtes', 'Mets le convertisseur avant le capteur : il attend des volts, tu lui donnes des degrés.\n!La chaîne casse. L’ordre compte.', m='f ∘ g n’est pas g ∘ f')
    for n, x in (('b0', 200), ('b1', 80), ('r0', 200), ('r1', 80)): s.va(n, x, 278 if n[0] == 'b' else 356, .5, 1.4)
    s.off('j', dt=.1); s.mot(140, 170, 'degrés reçus, volts attendus', 2.5, R_)
    s.note = 'À jouer à cinq : chacun tient une boîte et ne connaît que sa propre règle.'
    return s

def c2():
    s = Atelier('Le thermomètre à paille', table())
    s.mat('Un liquide gonfle quand il chauffe. Voilà un capteur que tu peux voir travailler.', ('petite bouteille', g(0, 45, bouteille(), .6), 1), ('paille transparente', tube(100, 12), 1), ('pâte à modeler', pate_(), 1), ('colorant alimentaire', goutte(16, R_), 1), ('bol', g(0, -15, bol()), 2), ('règle graduée', g(-70, -12, regle(300), .47), 1))
    niv = lambda L: (lambda t0: f'<rect x="-4" width="8" fill="{R_}">{anim("y", [(t0 + a, -b) for a, b in L])}{anim("height", [(t0 + a, b) for a, b in L])}</rect>')
    s.etape('Le capteur', 'Remplis, plante la paille, bouche', 'Remplis la bouteille à ras d’eau colorée. Plante la paille et scelle le goulot avec la pâte.\nPas de bulle d’air, et aucune fuite.', p='dilatation : le volume augmente avec la température')
    s.o('b', '<rect x="-34" y="-112" width="68" height="110" rx="6" fill="#f3b0b4"/>' + bouteille().replace('EAU', 'eau'), 180, 318, .2); s.o('p', '<rect x="-6" y="-150" width="12" height="170" fill="#fff" fill-opacity=".75" stroke="#7fa9c4" stroke-width="2"/>', 180, 178, 1.6, (0, -120)); s.o('pm', pate_(w=52, h=26), 180, 172, 3)
    s.o('reg', regle(150), 200, 176, 4.4, (80, 0), r=-90)
    T0 = [0]; s.libre(lambda t: g(180, 170, f'<rect x="-4" width="8" fill="{R_}">{anim("y", [(t, 0), (t + 4, 0), (t + 5, -34)] + H)}{anim("height", [(t, 0), (t + 4, 0), (t + 5, 34)] + [(a, -b) for a, b in H])}</rect>'))
    H = []
    s.etape('L’eau froide', 'Plonge-la dans l’eau froide', 'Attends deux minutes. Le niveau baisse, puis s’arrête.\nMarque-le : c’est ton point froid, 10 °C.', m='un point : (10 ; 20 mm)', p='équilibre thermique')
    t = s.t; H += [(t + 1, -34), (t + 4, -20)]; s.f(g(180, 262, bol('#8fd0f4', 210)) + ''.join(g(x, 268, glacon()) for x in (100, 126, 238, 262)), .3, 6.2); s.mot(320, 154, '20 mm', 4.4, B_)
    s.etape('L’eau chaude', 'Puis dans l’eau chaude', 'Prends de l’eau du robinet à 40 °C.\nLe liquide grimpe : 80 mm. La chaleur est devenue une hauteur.', m='U = 0,5 + 0,01 × T joue le même rôle', p='un capteur change une grandeur en une autre')
    t = s.t; H += [(t + 1, -20), (t + 4.5, -80)]; s.f(g(180, 262, bol('#f4a08f', 210)) + ''.join(lig(f'M{x},250 q8,-12 0,-24 t0,-24', '#c5c9ce', 3) for x in (90, 270)), .3); s.mot(320, 94, '80 mm', 4.8, R_)
    s.etape('La droite', 'Trace la droite', 'Deux points, une règle : tu sais maintenant lire n’importe quelle température.\nDe 10 à 40 °C, 60 mm : soit 2 mm par degré.', m='fonction affine : h = 2 × T', p='sensibilité : 2 mm par °C (10 mV par °C pour le TMP36)')
    s.f(rec(250, 230, '#fff', 8, '#ddd6f3', 375, 40, relief=False) + axes(405, 240, 195, 180, 'T', 'h (mm)'), .2); s.o('a', bille(B_, 7), 445, 204, 1, None); s.o('c', bille(R_, 7), 565, 96, 1.6, None); s.tr('M415,231 L590,73', C_, 2.4, 1.2)
    s.note = 'Sur la vraie carte, le capteur s’appelle TMP36 : il donne 0,5 V à 0 °C, puis 10 mV de plus par degré.'
    return s

def c3():
    s = Atelier('L’escalier à billes', table())
    s.mat('Un convertisseur est un escalier : la bille s’arrête toujours sur une marche, jamais entre deux.', ('brique de construction', lego(3), 15), ('bille', bille(R_, 16), 2), ('étiquette numérotée', fiche('222', 60, 34), 5), ('règle', g(-70, -12, regle(300), .47), 1))
    s.etape('L’escalier', 'Empile cinq marches', 'Une marche de plus à chaque fois, toutes de la même hauteur.\nLa hauteur représente la tension.', m='fonction en escalier', p='pas du convertisseur : 3,3 V ÷ 1 024 ≈ 3,2 mV')
    for i in range(5):
        for j in range(i + 1): s.o(None, lego(4, [R_, O_, J_, V_, B_][i], 22, 30), 130 + i * 90, 302 - j * 34, .2 + i * .9 + j * .12)
    s.etape('Les numéros', 'Numérote les marches', 'La machine ne donne pas la hauteur : elle donne le numéro de la marche.\n220, 221, 222, 223, 224.', m='de ℝ vers ℕ : N = arrondi(310 × U)')
    for i in range(5): s.o(f'n{i}', fiche(220 + i, 52, 28), 130 + i * 90, 356, .2 + i * .6)
    s.etape('Deux billes', 'Lâche deux billes différentes', 'La première vaut 21,5 °C, la seconde 21,6 °C.\nElles partent de deux hauteurs différentes et finissent sur la même marche.', m='21,5 et 21,6 ont la même image : 222')
    s.o('b1', bille(R_, 12), 296, 60, .3); s.o('b2', bille(C_, 12), 326, 44, .8); s.f(T(255, 66, '21,5 °C', 15, R_) + T(372, 48, '21,6 °C', 15, C_), 1); s.va('b1', 298, 200, 2, 1); s.va('b2', 324, 200, 2.6, 1); s.mot(311, 170, '222', 4, V_, 20)
    s.etape('Le retour', 'Essaie de revenir en arrière', 'On te dit seulement « 222 ». Quelle bille est-ce ?\n!Impossible à savoir : l’information est perdue.', m='fonction non injective : pas de réciproque exacte', p='erreur de quantification')
    s.off('b1', 'b2', dt=.5); s.f(T(311, 214, '?', 40, R_), 1); s.mot(311, 100, 'tout l’intervalle 21,45 à 21,77', 2, R_)
    s.note = 'Avec 12 bits au lieu de 10, chaque marche est quatre fois plus basse : la question 7 le montre.'
    return s

def c4():
    s = Atelier('Le message à la lampe', nuit())
    s.mat('Une lampe, huit cartes, et 222 traverse la pièce sans fil.', ('lampe torche', g(-10, 0, torche(True, 70), .8), 1), ('carte recto verso', fiche('128', 50, 66), 8), ('feutre noir', g(-25, 25, feutre(N_)), 1), ('feuille de décodage', feuille(60, 74, True), 1))
    P = [128, 64, 32, 16, 8, 4, 2, 1]; B = '11011110'; X = [66 + i * 72 for i in range(8)]
    s.etape('Les cartes', 'Écris les huit puissances de 2', 'De droite à gauche : 1, 2, 4, 8, 16, 32, 64, 128. Chaque carte vaut le double de la précédente.\nAu dos, ne mets rien.', m='2⁰, 2¹, 2², … 2⁷')
    for i, x in enumerate(X): s.o(f'k{i}', fiche(P[i], 58, 76, size=20), x, 90, .2 + (7 - i) * .45)
    s.etape('Le codage', 'Retourne pour faire 222', 'Garde les cartes dont la somme fait 222 : 128 + 64 + 16 + 8 + 4 + 2.\nCarte visible : 1. Carte retournée : 0.', m='222 = 11011110 en base 2')
    for i, b in enumerate(B):
        if b == '0': s.off(f'k{i}', dt=1 + i * .3); s.o(f'd{i}', dos(58, 76, C_), X[i], 90, 1 + i * .3, None)
        s.f(T(X[i], 160, b, 28, J_ if b == '1' else '#9aa6d8'), 2.5 + i * .3)
    s.etape('L’envoi', 'Allume : 1. Éteins : 0.', 'Un éclair par seconde, dans l’ordre. Long pour 1, rien pour 0.\nLe Bluetooth fait pareil avec des ondes radio, un million de fois plus vite.', p='onde électromagnétique : c = 3 × 10⁸ m/s', m='une suite de 8 bits = 1 octet', d=11)
    s.o('l', torche(False), 110, 280, .1, (-100, 0)); s.o('ph', perso(V_), 560, 270, .3, (100, 0))
    s.libre(lambda t: ''.join(f'<g opacity="0">{anim("opacity", [(t + 1.2 + i * 1.1, 0), (t + 1.25 + i * 1.1, 1), (t + 1.95 + i * 1.1, 1), (t + 2 + i * 1.1, 0)])}<path d="M144,264 L530,215 V345 L144,296Z" fill="#ffe27a" opacity=".5"/></g>' for i, b in enumerate(B) if b == '1'))
    for i, b in enumerate(B): s.f(T(180 + i * 42, 380, b, 24, '#fff'), 1.6 + i * 1.1)
    s.etape('La lecture', 'Additionne à l’arrivée', 'L’ami pose ses propres cartes et additionne : 222, exactement.\nRien ne s’est perdu, contrairement à l’escalier de la question 3.', m='bijection : chaque nombre a une seule écriture binaire')
    s.o('r', fiche('222', 100, 54, size=30), 560, 190, 1.2); s.mot(320, 200, '128 + 64 + 16 + 8 + 4 + 2 = 222', .5, C_)
    s.note = 'Avec huit cartes, tu peux envoyer tous les nombres de 0 à 255.'
    return s

def c5():
    s = Atelier('Le thermomètre à graduer soi-même', table())
    s.mat('Un thermomètre dont on a effacé les chiffres. À toi de les retrouver, comme l’application.', ('thermomètre sans chiffres', g(0, 40, thermo(.4, 100), .8), 1), ('verre d’eau et glaçons', verre(.8) + g(-8, -8, glacon(18)) + g(12, 2, glacon(18)), 1), ('eau bouillante (avec un adulte)', verre(.8, '#f4a08f'), 1), ('feutre fin', g(-25, 25, feutre(N_)), 1), ('règle', g(-70, -12, regle(300), .47), 1))
    TH = lambda: g(0, 0, thermo(0, 250))
    s.etape('Le zéro', 'Plonge-le dans la glace qui fond', 'Un mélange d’eau et de glaçons reste à 0 °C tant qu’il reste de la glace.\nFais un trait au niveau du liquide.', p='changement d’état : 0 °C sous 1 013 hPa', c='H₂O solide et liquide ensemble')
    s.f(g(150, 262, verre(.8, w=110, h=116)) + ''.join(g(x, y, glacon(26)) for x, y in ((118, 228), (182, 232), (150, 246))), .1, 6.4); s.o('t', TH(), 150, 300, .4, (0, -80))
    M = []; s.libre(lambda t: f'<g opacity="0">{appear(t + .5)}{g(150, 300, mercure([(t + 1.3, .4), (t + 4, .2)] + M, 250))}</g>'); s.f(lig('M168,232 H215', B_, 3) + T(250, 238, '0 °C', 18, B_), 4.3)
    s.etape('Le cent', 'Puis dans l’eau qui bout', 'L’eau pure bout à 100 °C au niveau de la mer. Second trait.\nAvec un adulte : la vapeur brûle.', p='ébullition à 100 °C au niveau de la mer', m='deux points : (155 ; 0) et (465 ; 100)')
    M += [(s.t + 1, .2), (s.t + 4.5, .85)]; s.f(g(150, 262, verre(.8, '#f4a08f', 110, 116)) + ''.join(f'<circle cx="{x}" cy="300" r="5" fill="#fff" opacity=".7"><animate attributeName="cy" values="305;225" dur="{d}s" repeatCount="indefinite"/></circle>' for x, d in ((115, .9), (186, 1.2), (172, .7))), .3, 6.4); s.f(lig('M168,89 H215', R_, 3) + T(258, 95, '100 °C', 18, R_), 4.8)
    s.etape('Le partage', 'Divise en dix parts égales', 'Mesure l’écart entre les deux traits et coupe-le en dix. Une part vaut 10 °C.\nTu viens de fabriquer une échelle.', m='division d’un segment, proportionnalité')
    for i in range(1, 10): s.f(lig(f'M168,{232-14.3*i:.1f} h{24 if i == 5 else 16}', '#444', 2) + (T(212, 237 - 14.3 * i, i * 10, 14, '#444', a='start') if i in (2, 5, 8) else ''), .4 + i * .45)
    s.etape('La formule', 'Lis à l’envers', 'L’appareil reçoit N = 222. On cherche la température, donc on inverse la droite.\nOn trouve 21,6 °C.', m='T̂ = N ÷ 3,1 − 50, réciproque de N = 155 + 3,1 × T')
    M += [(s.t + 1, .85), (s.t + 3, .34)]; s.f(rec(290, 250, '#fff', 8, '#ddd6f3', 325, 40, relief=False) + axes(365, 260, 220, 190, 'T', 'N') + lig('M375,240 L575,85', C_, 3) + T(352, 226, '222', 13, R_) + lig('M365,206 H419', R_, 2.5, 'stroke-dasharray="6 5"') + lig('M419,206 V260', R_, 2.5, 'stroke-dasharray="6 5" marker-end="url(#fa)"') + T(421, 280, '21,6', 14, R_), 1)
    s.note = 'Celsius a choisi exactement ces deux points en 1742, mais à l’envers : 0 pour l’ébullition !'
    return s

def c6():
    s = Atelier('Les deux réglettes', '')
    s.mat('Deux bandes de papier collées dos à dos : un convertisseur sans calcul.', ('bande de papier', rec(110, 18, '#fdfdf8', 2, '#999', relief=False), 2), ('règle graduée', g(-70, -12, regle(300), .47), 1), ('feutre bleu et rouge', g(-34, 25, feutre(B_), .8) + g(-10, 30, feutre(R_), .8), 1), ('trombone', lig('M-20,8 H16 A8,8 0 0 0 16,-8 H-14 A5,5 0 0 0 -14,3 H10', G_, 3), 1))
    x = lambda c: 60 + c * 10.4
    s.etape('Les Celsius', 'Gradue la bande bleue', 'Un trait tous les 10 °C, de 0 à 50. Un écart de 10 °C mesure toujours la même longueur.', m='échelle régulière')
    s.o('c', rec(560, 60, '#e8f2fd', 4, B_, 0, 0, relief=False) + ''.join(lig(f'M{x(c)-40},60 v-{18 if c % 10 == 0 else 10}', B_, 2) + (T(x(c) - 40, 30, c, 18, B_) if c % 10 == 0 else '') for c in range(0, 51, 2)) + T(548, 52, '°C', 14, B_, a='end'), 40, 130, .2)
    s.etape('Les Fahrenheit', 'Gradue la bande rouge', '32 se place sous le 0, puis ajoute 18 tous les 10 °C : 50, 68, 86, 104, 122.\nColle les deux bandes bord à bord.', m='F = 1,8 × C + 32', p='l’eau gèle à 32 °F et bout à 212 °F')
    s.o('f', rec(560, 60, '#fdecec', 4, R_, 0, 0, relief=False) + ''.join(lig(f'M{x(c)-40},0 v{18 if c % 10 == 0 else 10}', R_, 2) + (T(x(c) - 40, 38, int(1.8 * c + 32), 18, R_) if c % 10 == 0 else '') for c in range(0, 51, 2)) + T(548, 54, '°F', 14, R_, a='end'), 40, 191, .3, (0, 90))
    s.etape('Le curseur', 'Glisse le trombone sur 21,6', 'Lis juste en dessous : 70,9 °F.\nUne température plus haute reste plus haute : l’ordre est gardé.', m='fonction affine croissante', p='21,6 °C et 70,9 °F : même chaleur, deux noms')
    s.o('cu', lig('M0,-20 V140', '#23262c', 3) + pol('M-9,-34 H9 L0,-18Z', O_), x(0), 130, .3); s.va('cu', x(21.6), 130, 1.4, 2); s.mot(x(21.6), 296, '21,6 °C = 70,9 °F', 3.6, O_, 18, nom='eg')
    s.etape('Le piège', 'Compare 10 et 20', '20 °C, est-ce deux fois plus chaud que 10 °C ? En Fahrenheit : 68 et 50.\n!68 n’est pas le double de 50. Le rapport n’a pas de sens ici.', m='affine n’est pas linéaire : les rapports changent', p='seul le kelvin part du vrai zéro')
    s.off('cu', 'eg', dt=.1); s.f(lig(f'M{x(10)},100 A54,40 0 0 1 {x(20)},100', B_, 4) + T(x(15), 52, '× 2 ?', 20, B_) + lig(f'M{x(10)},280 A54,40 0 0 0 {x(20)},280', R_, 4) + T(x(15), 340, '× 1,36', 20, R_), 1)
    s.note = 'Mais les écarts se convertissent bien : 10 °C d’écart font toujours 18 °F d’écart.'
    return s

def c7():
    s = Atelier('La grosse règle et la fine', table())
    s.mat('Deux règles de carton pour mesurer le même crayon. Une grossière, une fine : qui se trompe le plus ?', ('bande de carton', carton_(110, 22), 2), ('crayon', g(-30, 38, crayon(), .9), 1), ('ciseaux', ciseaux(), 1), ('vraie règle', g(-70, -12, regle(300), .47), 1))
    CR = '<path d="M0,0 L26,-11 V11Z" fill="#f0d3a4"/><path d="M0,0 L9,-4 V4Z" fill="#333"/><rect x="26" y="-11" width="330" height="22" fill="#f2b431" stroke="#a97a13"/><rect x="356" y="-11" width="16" height="22" rx="4" fill="#e58a95"/>'
    r_ = lambda n, h: carton_(520, 50) + ''.join(lig(f'M{-260+i*520/n:.1f},-25 v{h}', '#4a3208', 2.4 if n < 9 else 1.6) for i in range(1, n)) + ''.join(T(-260 + i * 520 / n, 16, i, 13, '#4a3208') for i in range(1, n) if n < 9 or i % 4 == 0)
    s.etape('La grosse', 'Coupe huit grandes marches', 'Une marche vaut 0,32 °C : c’est le convertisseur à 10 bits.\nOn n’a pas le droit de lire entre deux traits.', m='pas p = 1 ÷ 3,1 ≈ 0,32 °C')
    s.o('g', r_(8, 24), 320, 200, .3); s.o('c', g(0, 0, CR), 60, 140, 1.8)
    s.etape('L’erreur', 'Arrondis à la marche la plus proche', 'Le crayon finit entre 5 et 6. Tu dois choisir 6.\nL’erreur ne dépasse jamais une demi-marche.', m='|T̂ − T| ≤ p ÷ 2 ≈ 0,16 °C')
    s.f(lig('M432,120 V180', R_, 3, 'stroke-dasharray="5 4"') + lig('M450,120 V180', B_, 3), .4); s.f(lig('M432,108 H450', R_, 5) + etiq(441, 92, 'erreur', R_), 1.6)
    s.etape('La fine', 'Coupe chaque marche en quatre', 'Plie en deux, encore en deux : 32 petites marches. C’est le passage de 10 à 12 bits.\nUne marche ne vaut plus que 0,08 °C.', m='2 bits de plus : 2² = 4 fois plus de marches')
    s.o('h', r_(32, 16), 320, 292, .4, (0, 60)); s.f(lig('M432,152 V262', R_, 2.5, 'stroke-dasharray="5 4"'), 2); s.mot(440, 348, 'erreur 4 fois plus petite', 3, V_)
    s.etape('Le bilan', 'Compare à ce qu’on affiche', 'L’écran montre des dixièmes. La grosse règle ne les mérite pas : son dernier chiffre est inventé.\nLa fine, si.', m='0,08 < 0,1 < 0,32', p='chiffres significatifs')
    s.o('a', fiche('0,32 °C\npas assez fin', 150, 56, '#fdecec', 15, R_), 130, 60, .3); s.o('b', fiche('0,08 °C\nsuffisant', 150, 56, '#e9f7ee', 15, V_), 320, 60, 1.4)
    s.note = 'Un affichage avec beaucoup de décimales peut mentir : demande toujours le pas de la mesure.'
    return s

def c8():
    s = Atelier('La courbe derrière la grille', '')
    F = lambda x: .5 + .28 * math.sin(x * 1.1) + .14 * math.sin(2.7 * x) + (.42 * math.exp(-((x - 4.62) / .1) ** 2))
    X = lambda i: 60 + i * 65
    s.mat('Une fenêtre à fentes glisse sur une courbe. Que reste-t-il de ce qu’on ne voit pas ?', ('longue bande de papier', rec(110, 40, '#fdfdf8', 2, '#999', relief=False) + g(-45, 0, courbe(lambda x: math.sin(x), 0, 9, 0, 0, 90, 12)), 1), ('carton à fentes', carton_(110, 60) + ''.join(rec(4, 44, '#fff', 1, x=-40 + i * 19, y=-22, relief=False) for i in range(5)), 1), ('gommettes', ''.join(rond(8, R_, 'none', x, 0) for x in (-24, 0, 24)), 9), ('ciseaux', ciseaux(), 1))
    s.etape('La courbe', 'Dessine la vraie température', 'Une ligne continue, avec un pic bref : quelqu’un a ouvert le four une demi-minute.', m='fonction continue du temps', p='la température ne saute jamais d’un coup')
    s.f(rec(600, 300, '#fdfdf8', 4, '#c9ccc6', 20, 40, relief=False) + axes(40, 310, 560, 240, 'temps', 'T'), .1); s.libre(lambda t: f'<clipPath id="cb"><rect y="0" x="60" height="400" width="0">{anim("width", [(t + .6, 0), (t + 4.5, 540)])}</rect></clipPath><g clip-path="url(#cb)">{courbe(F, 0, 8.3, 60, 300, 540, 220, 240, B_, 4)}</g>'); s.mot(362, 74, 'un pic bref', 4.8, O_)
    s.etape('La grille', 'Pose le carton à fentes', 'Une fente par minute. Tout le reste est caché : l’appareil dort entre deux mesures.', m='échantillonnage : t = 0, 1, 2, …', p='il économise ainsi sa pile')
    d = 'M20,40 H620 V340 H20Z' + ''.join(f' M{X(i)-5},50 V330 H{X(i)+5} V50Z' for i in range(9)); s.o('g', f'<path d="{d}" fill="url(#cart)" fill-rule="evenodd" stroke="{BR}"/>', 0, 0, .3, (0, -340))
    s.etape('Les points', 'Colle une gommette par fente', 'Neuf mesures, neuf points. Chacun a aussi sa propre marge : ±1 °C pour un capteur bon marché.', m='une suite finie remplace la fonction', p='incertitude du capteur')
    for i in range(9): s.o(f'p{i}', rond(8, R_), X(i), 300 - 220 * F(i * 65 / 540 * 8.3), .3 + i * .5, (0, -30))
    s.etape('La surprise', 'Enlève les vraies données', 'Relie les gommettes : la courbe semble douce.\n!Le pic a disparu. Personne ne saura que le four a été ouvert.', m='entre deux points, on devine', p='mesurer plus souvent montre plus')
    s.va('g', 0, -380, .4, 1.2); s.f(rec(558, 252, '#fdfdf8', 0, 'none', 46, 52, relief=False), 1.4); s.tr('M' + ' L'.join(f'{X(i)},{300-220*F(i*65/540*8.3):.0f}' for i in range(9)), R_, 2, 2.2, 1200); s.f(''.join(rond(8, R_, x=X(i), y=round(300 - 220 * F(i * 65 / 540 * 8.3))) for i in range(9)), 1.5)
    s.note = 'Règle utile : pour ne pas rater un événement, il faut mesurer au moins deux fois plus vite que lui.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
