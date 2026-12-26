"""Projet 18, créer un QR code."""
from bib import *
QR = ['111111101101101111111', '100000101100001000001', '101110100111001011101', '101110101101101011101', '101110101010101011101', '100000101110001000001', '111111101010101111111', '000000000001100000000', '000100100110100111011', '110110010101110101111', '000111100111001001101', '001101011010010010100', '110101110010101111010', '000000001110111101011', '111111100000101011100', '100000100101111000100', '101110100111001100101', '101110101110110011011', '101110100101010101101', '100000100010001000001', '111111100101101111000']  # « MORPHOSITE », protection H, relu par un vrai décodeur même avec la tache
CO = {'A': R_, 'B': B_, 'C': J_, 'D': V_}

def c1():
    s = Atelier('Le jeu du « Plus grand que ? »', table())
    s.mat('Trois questions oui/non suffisent pour deviner un nombre parmi huit. Pas une de plus.', ('carte numérotée', fiche('5', 44, 54, size=22), 8), ('cache', dos(44, 54), 8), ('jeton oui/non', jeton('oui', V_, 18, size=12), 3))
    X = lambda i: 75 + i * 70
    s.etape('Huit cartes', 'Ton ami choisit en secret', 'Un nombre de 1 à 8. Il pense à 6.', m='N = 8 messages');
    for i in range(8): s.o(f'c{i}', fiche(i + 1, 56, 76, size=30), X(i), 120, .3 + i * .3)
    s.etape('Question 1', 'Est-il plus grand que 4 ?', 'Oui. La moitié des cartes disparaît d’un coup.', m='8 ÷ 2 = 4'); s.off(*[f'c{i}' for i in range(4)], dt=2, a=.15); s.o('q0', jeton('oui', V_, 26, size=16), 200, 260, 1.2); s.f(T(200, 310, 'bit 1', 16, V_), 1.4)
    s.etape('Question 2', 'Plus grand que 6 ?', 'Non. Il ne reste que 5 et 6.', m='4 ÷ 2 = 2'); s.off('c6', 'c7', dt=2, a=.15); s.o('q1', jeton('non', R_, 26, size=16), 320, 260, 1.2); s.f(T(320, 310, 'bit 0', 16, R_), 1.4)
    s.etape('Question 3', 'Plus grand que 5 ?', 'Oui : c’est 6 ! Trois réponses, donc trois bits : 101.', m='2³ = 8 ⟺ log₂ 8 = 3'); s.off('c4', dt=2, a=.15); s.o('q2', jeton('oui', V_, 26, size=16), 440, 260, 1.2); s.f(T(440, 310, 'bit 1', 16, V_), 1.4); s.ech('c5', 1.25, 2.8, .6); s.mot(320, 366, '6 s’écrit 101', 3.4, C_, 22)
    s.note = 'Avec 20 questions, on distingue plus d’un million de choses.'
    return s

def c2():
    s = Atelier('Les casiers du vestiaire', bois())
    s.mat('Une clé par casier. Deux casiers pour la même clé, et rien ne va plus.', ('étiquette « message »', fiche('oui', 66, 38), 3), ('clé numérotée', cle(), 3), ('laine', ficelle(), 3))
    def cote(noms, x, pre, dt, c): [s.o(f'{pre}{i}', fiche(n, 110, 50, '#fff', 20, c), x, 80 + i * 90, dt + i * .4) for i, n in enumerate(noms)]
    s.etape('Les messages', 'Trois messages possibles', 'Oui, non, peut-être.', m='ensemble de départ'); cote(['oui', 'non', 'peut-être'], 100, 'm', .3, C_)
    s.etape('Mauvais code', 'Donne le même code à deux messages', '!Tu reçois « 1 ». Était-ce oui ou peut-être ? Perdu.', m='pas injectif'); cote(['1', '0'], 320, 'k', .3, R_); s.f(vec(160, 80, 260, 80, G_, 5) + vec(160, 170, 260, 170, G_, 5) + vec(160, 260, 260, 100, R_, 5), 1.6)
    s.etape('Bon code', 'Un code différent pour chacun', '10, 0 et 11. Aucun partage.', m='injection : m ≠ m′ ⟹ code(m) ≠ code(m′)'); s.f(rec(180, 290, '#f4ead8', 0, 'none', 162, 40, relief=False), .2, nom='z'); s.off('k0', 'k1', dt=.2); cote(['10', '0', '11'], 321, 'g', .8, V_); s.f(''.join(vec(160, 80 + i * 90, 260, 80 + i * 90, V_, 5) for i in range(3)), 2)
    s.etape('Le retour', 'Décode', 'Chaque code ramène à son message, exactement.', m='décoder ∘ encoder = identité'); s.f(''.join(vec(380, 80 + i * 90, 480, 80 + i * 90, C_, 5) for i in range(3)), .4); cote(['oui', 'non', 'peut-être'], 545, 'r', 1.4, C_)
    s.note = 'Un code-barres, un numéro de téléphone, une plaque de voiture : ce sont des injections.'
    return s

def c3():
    s = Atelier('L’arbre de Huffman en mobile', '')
    s.mat('Les plus rares descendent en bas du mobile. Les fréquents restent en haut.', ('jeton A (4 sur 8)', jeton('A', R_, 20), 4), ('jeton B (2 sur 8)', jeton('B', B_, 20), 2), ('jetons C et D (1 sur 8)', jeton('C', J_, 20, '#5f3f08'), 2), ('baguette', brochette(90), 3), ('ficelle', ficelle(), 1))
    s.etape('Les fréquences', 'Compte les lettres du message', 'AABACABD : quatre A, deux B, un C, un D.', m='p = ½, ¼, ⅛, ⅛')
    for i, l in enumerate('AABACABD'): s.o(f'j{i}', jeton(l, CO[l], 18, '#5f3f08' if l == 'C' else '#fff'), 60 + i * 44, 50, .3 + i * .3)
    N = {'A': (140, 200), 'B': (270, 280), 'C': (350, 350), 'D': (470, 350)}
    def noeud(l, dt): s.o('n' + l, jeton(l, CO[l], 24, '#5f3f08' if l == 'C' else '#fff'), *N[l], dt)
    br = lambda a, b, t: lig(f'M{a[0]},{a[1]} L{b[0]},{b[1]-22}', '#9a7338', 5) + g((a[0] + b[0]) / 2 + (-16 if t == 0 else 16), (a[1] + b[1]) / 2 - 8, T(0, 0, t, 20, C_))
    s.etape('Les rares', 'Attache ensemble C et D', 'Les deux plus rares forment le premier groupe : 2 sur 8.', m='⅛ + ⅛ = ¼'); noeud('C', .3); noeud('D', .8); s.f(br((410, 280), N['C'], 0) + br((410, 280), N['D'], 1) + rond(7, C_, 'none', 410, 280), 1.6)
    s.etape('On remonte', 'Ajoute B, puis A', 'À chaque fois, on relie les deux groupes les plus légers.', m='arbre binaire optimal'); noeud('B', .3); s.f(br((340, 210), N['B'], 0) + lig('M340,210 L410,280', '#9a7338', 5) + T(392, 238, 1, 20, C_) + rond(7, C_, 'none', 340, 210), 1.2); noeud('A', 2.6); s.f(br((240, 130), N['A'], 0) + lig('M240,130 L340,210', '#9a7338', 5) + T(306, 162, 1, 20, C_) + rond(9, C_, 'none', 240, 130), 3.4)
    s.etape('Les codes', 'Lis le chemin depuis le haut', 'A : 0. B : 10. C : 110. D : 111. Le plus fréquent a le code le plus court.', m='A → 0, B → 10, C → 110, D → 111')
    for i, (l, k_) in enumerate((('A', '0'), ('B', '10'), ('C', '110'), ('D', '111'))): s.o(f'f{i}', fiche(f'{l} = {k_}', 110, 40, size=20), 560, 60 + i * 52, .4 + i * .6, (60, 0))
    s.note = 'Aucun code n’est le début d’un autre : on peut les coller sans espace et tout relire.'
    return s

def c4():
    s = Atelier('La ceinture qui ne serre plus', '')
    s.mat('On serre la valise. À un moment, impossible d’aller plus loin sans rien casser.', ('valise', rec(90, 60, O_, 8) + lig('M-14,-30 v-10 h28 v10', '#5c421a', 5), 1), ('bande de 16 cases', rec(110, 14, W_, 1, '#8b9098', relief=False), 1), ('jetons de la question 3', jeton('A', R_, 18), 8))
    M_ = 'AABACABD'; F = {'A': '00', 'B': '01', 'C': '10', 'D': '11'}; H = {'A': '0', 'B': '10', 'C': '110', 'D': '111'}; u = 34
    def bande(code, y, dt):
        x = 40
        for l in M_: 
            for b in code[l]: s.f(rec(u, 38, CO[l], 0, '#fff', x, y, 2, False) + T(x + u / 2, y + 26, b, 19, '#5f3f08' if l == 'C' else '#fff'), dt); x += u; dt += .16
    s.etape('Sans réfléchir', 'Deux bits par lettre', '8 lettres, 16 cases.', m='2 bits par symbole'); s.f(T(40, 70, 'A A B A C A B D, code fixe', 17, a='start'), .2); bande(F, 84, .6); s.mot(500, 146, '16 bits', 4, ENC, 20)
    s.etape('Huffman', 'Utilise les codes de l’arbre', '14 cases. Deux de gagnées.', m='14 ÷ 8 = 1,75 bit'); s.f(T(40, 194, 'code de Huffman', 17, a='start'), .2); bande(H, 208, .6); s.mot(560, 228, '14 bits', 3.6, V_, 20)
    s.etape('La surprise', 'Pèse chaque lettre', 'Une lettre qui sort une fois sur deux surprend peu : 1 bit. Une fois sur huit : 3 bits.', m='surprise = log₂(1/p)'); s.f(''.join(rec(46, h * 22, CO[l], 3, x=60 + i * 70, y=370 - h * 22) + T(83 + i * 70, 390, l, 16) + T(83 + i * 70, 362 - h * 22, h, 16) for i, (l, h) in enumerate((('A', 1), ('B', 2), ('C', 3), ('D', 3)))), .5)
    s.etape('Le mur', 'Calcule la moyenne', '½ × 1 + ¼ × 2 + ⅛ × 3 + ⅛ × 3 = 1,75. Personne ne fera jamais mieux sans perte.', m='entropie H = −Σ p log₂ p = 1,75'); s.o('m', rec(16, 80, '#7a2b2b', 2) , 400, 320, .5); s.o('f', fiche('limite : 1,75 bit', 180, 50, '#fdecec', 20, R_), 520, 320, 1.2)
    s.note = 'Compresser un fichier déjà compressé ne sert à rien : il est déjà contre le mur.'
    return s

def c5():
    s = Atelier('Le collier qui parle trois fois', '')
    s.mat('Dis chaque bit trois fois. Une tache d’encre ne pourra plus te tromper.', ('perle noire (1)', bille('#23262c', 14), 9), ('perle blanche (0)', bille('#f4f5f7', 14), 9), ('tache de peinture', '<path d="M-22,4 C-30,-18 -4,-26 8,-18 C28,-20 30,8 14,16 C4,30 -18,22 -22,4Z" fill="#d9363e"/>', 1))
    X = lambda i, k_: 60 + i * 200 + k_ * 48; B0 = [0, 1, 0]; pe = lambda b: bille('#23262c' if b else '#f4f5f7', 20) + rond(20, 'none', '#8b9098')
    s.etape('Le message', 'Enfile trois perles', 'Le message : 0, 1, 0.', m='3 bits');
    for i, b in enumerate(B0): s.o(f'm{i}', pe(b) + T(0, 7, b, 18, '#fff' if b else ENC), 108 + i * 200, 70, .3 + i * .5)
    s.etape('Trois fois', 'Répète chaque perle', '000, 111, 000. Trois fois plus long, mais solide.', m='0 ⟶ 000 et 1 ⟶ 111')
    for i, b in enumerate(B0):
        for k_ in range(3): s.o(f'r{i}{k_}', pe(b) + T(0, 7, b, 18, '#fff' if b else ENC), X(i, k_), 180, .3 + i * .7 + k_ * .2, (0, -60))
    s.etape('L’accident', 'Une perle change de couleur', 'Le premier groupe devient 010.', m='une erreur de transmission'); s.o('t', '<path d="M-26,4 C-34,-20 -4,-30 10,-20 C32,-24 34,8 16,18 C4,34 -20,26 -26,4Z" fill="#d9363e" fill-opacity=".8"/>', X(0, 1), 180, .6, (0, -120)); s.o('x', pe(1) + T(0, 7, 1, 18, '#fff'), X(0, 1), 180, 2.4, None); s.off('t', dt=3, a=.25)
    s.etape('Le vote', 'Fais voter chaque groupe', '0, 1, 0 : deux voix contre une. On garde 0. Le message est sauvé !', m='majorité : corrige 1 erreur sur 3')
    for i, b in enumerate(B0): s.f(vec(108 + i * 200, 214, 108 + i * 200, 258, V_, 5), .4 + i * .7); s.o(f'v{i}', pe(b) + T(0, 7, b, 18, '#fff' if b else ENC) + rond(27, 'none', V_, w=4), 108 + i * 200, 296, .9 + i * .7)
    s.note = 'Limite : deux erreurs dans le même groupe, et le vote se trompe.'
    return s

def c6():
    s = Atelier('Le QR code taché', '<rect width="640" height="400" fill="#f1eee8"/>')
    s.mat('Un vrai QR code : pose une tache dessus, il se lit encore. Essaie sur ton écran.', ('papier quadrillé 21 × 21', feuille(84, 84, True), 1), ('feutre noir', g(-25, 25, feutre('#23262c')), 1), ('gommette (la tache)', rond(16, R_), 1), ('téléphone', g(0, 0, telephone('', 74, 130), .62), 1))
    u, x0, y0 = 15, 50, 40; px = lambda f: '<path d="' + ' '.join(f'M{x0+x*u},{y0+y*u}h{u}v{u}h-{u}z' for y, r in enumerate(QR) for x, c in enumerate(r) if c == '1' and f(x, y)) + '" fill="#111"/>'
    coin = lambda x, y: (x < 7 and y < 7) or (x > 13 and y < 7) or (x < 7 and y > 13)
    s.etape('Les repères', 'Dessine les trois grands carrés', 'Ils disent au téléphone où est le haut, même de travers.', m='grille 21 × 21 = 441 cases'); s.f(rec(21 * u + 60, 21 * u + 60, '#fff', 0, 'none', x0 - 30, y0 - 30, relief=False) + px(coin), .4)
    s.etape('Le message', 'Noircis les autres cases', 'Le mot MORPHOSITE, plus des nombres de contrôle calculés à partir du mot.', m='9 octets de message, 17 de contrôle')
    for q in range(6): s.f(px(lambda x, y, q=q: not coin(x, y) and x // 4 == 5 - q), .4 + q * .7)
    s.etape('La tache', 'Colle une grosse gommette', 'Des dizaines de cases disparaissent. Reste sous 30 %, et loin des trois repères.', m='code de Reed et Solomon'); s.o('t', rond(3.3 * u, R_, '#7d1f2c'), x0 + 15.5 * u, y0 + 14.5 * u, .6, (0, -120))
    s.etape('Le scan', 'Vise avec le téléphone', 'Il résout les équations de contrôle et retrouve les cases cachées.', m='polynôme retrouvé malgré les points perdus'); s.o('p', telephone('', 110, 190), 510, 200, .4, (80, 0)); s.f(f'<rect x="464" y="160" width="92" height="40" rx="6" fill="#e9f7ee"/>' + T(510, 185, 'MORPHOSITE', 12.5, V_), 2.8); s.libre(lambda t: f'<rect x="{x0-10}" width="{21*u+20}" height="5" fill="{R_}" opacity="0">{appear(t + 1.2, t + 3)}{anim("y", [(t + 1.2, y0), (t + 2.8, y0 + 21 * u)])}</rect>')
    s.note = 'Ce code a été contrôlé avec un vrai décodeur, tache comprise.'
    return s

def c7():
    s = Atelier('Le chef cuisinier de la musique', table())
    s.mat('Une partition avec des sons que personne n’entend. Enlève-les, et goûte.', ('barre de son forte', rec(18, 70, B_, 2), 6), ('barre de son faible', rec(18, 20, O_, 2), 10), ('passoire (l’oreille)', bol('#c5c9ce', 90) + ''.join(rond(3, '#555', 'none', x, 14) for x in (-20, 0, 20)), 1), ('casque', lig('M-26,6 A26,26 0 0 1 26,6', N_, 7) + rec(12, 24, N_, 5, x=-32) + rec(12, 24, N_, 5, x=20), 1))
    H = [150, 40, 190, 22, 120, 14, 170, 30, 90, 12, 60, 18, 130, 9, 34, 7]; X = lambda i: 50 + i * 35
    s.etape('Les sons', 'Range les fréquences', 'Du grave à gauche à l’aigu à droite. La hauteur, c’est la force.', m='spectre du son')
    for i, h in enumerate(H): s.o(f'b{i}', rec(26, h, B_ if h > 50 else O_, 2, y=-h), X(i), 318, .2 + i * .22, (0, 30))
    s.etape('Sans perte', 'Code court pour les motifs fréquents', 'C’est Huffman, comme dans un fichier ZIP. Tout se retrouve au bit près.', m='décoder ∘ encoder = id'); s.o('z', fiche('sans perte : 100 % intact', 250, 44, '#e9f7ee', 19, V_), 320, 50, .5)
    s.etape('Avec perte', 'Enlève ce que l’oreille n’entend pas', 'Les sons faibles, cachés par un voisin très fort, s’en vont.', m='on garde les grands coefficients'); s.off('z', dt=.2); [s.va(f'b{i}', X(i), 420, .6 + q * .3, .8) or s.off(f'b{i}', dt=1 + q * .3) for q, i in enumerate(i for i, h in enumerate(H) if h < 50)]; s.o('c', lig('M-46,10 A46,46 0 0 1 46,10', N_, 10) + rec(20, 40, N_, 7, x=-56) + rec(20, 40, N_, 7, x=36), 560, 70, .4)
    s.etape('La taille', 'Compare les fichiers', 'Dix fois plus léger, et tu n’entends pas la différence. Mais le signal exact est perdu.', m='décoder ∘ encoder ≈ id'); s.o('g', rec(300, 24, G_, 3, x=0), 60, 40, .4); s.f(T(70, 46, 'original : 40 Mo', 14, '#fff', a='start'), .8); s.o('p', rec(34, 24, V_, 3, x=0), 60, 76, 1.2); s.f(T(104, 82, 'MP3 : 4 Mo', 14, V_, a='start'), 1.6)
    s.note = 'Le projet 20 démonte entièrement un MP3.'
    return s

def c8():
    s = Atelier('Le colis bien emballé', table())
    s.mat('On dégonfle le pull, puis on ajoute du papier bulle. Deux gestes contraires, dans cet ordre.', ('pull gonflé', nuage(ROSE), 1), ('sac sous vide', rec(70, 40, '#dff1fb', 6, '#7fa9c4', relief=False), 1), ('papier bulle', rec(80, 50, '#eaf6fc', 4, '#9cc4da', relief=False) + ''.join(rond(6, '#fff', '#9cc4da', x, y) for x in (-28, -10, 8, 26) for y in (-12, 8)), 1), ('carton', carton_(90, 60), 1))
    s.etape('Le message', 'Pose le pull', 'Beaucoup d’air inutile : la redondance naturelle du message.', m='entropie < taille'); s.o('p', nuage(ROSE, 2.2), 140, 230, .4)
    s.etape('Compresser', 'Aspire l’air', 'Il tient dans un petit paquet. Mais une épingle suffirait à tout gâcher.', m='on retire la redondance inutile'); s.ech('p', .45, .6, 2.4); s.o('s', rec(100, 60, '#dff1fb', 8, '#7fa9c4', relief=False, op=.6), 140, 230, 3); s.mot(140, 170, 'petit, mais fragile', 3.6, O_, 17, 7.5)
    s.etape('Protéger', 'Entoure de papier bulle', 'On rajoute du volume, mais choisi, à la bonne place.', m='on ajoute une redondance organisée'); s.va(['p', 's'], 330, 230, .3, 1); s.o('b', rec(140, 100, '#eaf6fc', 8, '#9cc4da', relief=False, op=.75) + ''.join(rond(7, '#fff', '#9cc4da', -56 + 22 * x, -36 + 24 * y) for x in range(6) for y in range(4) if x in (0, 5) or y in (0, 3)), 330, 230, 1.6)
    s.etape('Envoyer', 'Au bout du voyage, on défait tout', 'Le récepteur répare d’abord, puis regonfle : l’ordre inverse.', m='compresser ⟶ protéger ⟶ envoyer'); s.o('c', carton_(170, 120, 'fragile', 20), 530, 240, .3); s.va(['p', 's', 'b'], 530, 240, 1, 1.2); s.off('p', 's', 'b', dt=2.2); s.ordre.remove('c'); s.ordre.append('c'); s.mot(530, 140, 'prêt !', 2.8, V_, 20)
    s.note = 'Dans l’autre ordre, la compression supprimerait la protection que tu viens d’ajouter.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
