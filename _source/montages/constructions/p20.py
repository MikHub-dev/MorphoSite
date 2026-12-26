"""Projet 20, compresser une chanson en MP3."""
from bib import *
sin = math.sin

def c1():
    s = Atelier('La règle qui dessine sa vibration', table())
    s.mat('Coince une règle au bord de la table, fais-la vibrer, et attrape son mouvement.', ('règle plate', g(-70, -12, regle(300), .47), 1), ('serre-joint ou main', main_(), 1), ('feutre scotché au bout', g(-25, 25, feutre()), 1), ('bande de papier', rec(110, 24, W_, 1, '#8b9098', relief=False), 1))
    s.etape('La règle', 'Fais-la vibrer', 'Elle pousse l’air, l’air pousse ton tympan : tu entends un son.', p='vibration, onde sonore'); s.f(rec(70, 24, '#8a5d12', 3, x=20, y=196), .2); s.o('r', rec(150, 8, 'url(#bois)', 2, '#9a7338', x=0, relief=False), 80, 196, .5); [s.rot('r', a, 1.4 + i * .22, .2) for i, a in enumerate([7, -7] * 10 + [0])]
    s.etape('La bande', 'Tire le papier devant le feutre', 'Le feutre dessine une vague : la courbe du son.', m='s(t) = A sin(2π f t)'); s.f(rec(360, 150, '#fff', 2, '#b9bfc9', 250, 120, relief=False) + lig('M250,195 H610', '#c4d9ec', 2), .2); s.tr('M250,195 ' + ' '.join(f'L{250+x},{195-46*sin(x/18):.1f}' for x in range(0, 361, 4)), R_, .6, 5, 900, 5); [s.rot('r', a, .6 + i * .25, .23) for i, a in enumerate([7, -7] * 10 + [0])]
    s.etape('Les mesures', 'Relève la hauteur à intervalles réguliers', 'Chaque trait devient un nombre.', m='échantillonnage : 44 100 mesures par seconde', d=7)
    for i in range(25): x = 8 + i * 14.5; y = 195 - 46 * sin(x / 18); s.f(lig(f'M{250+x:.0f},195 V{y:.0f}', C_, 2.5) + rond(4, C_, '#fff', round(250 + x), round(y)), .4 + i * .2)
    s.etape('La liste', 'Écris les nombres', 'Une seconde de musique, c’est déjà 44 100 nombres. Une chanson en stéréo : plus de 15 millions.', m='180 s × 44 100 × 2 ≈ 16 millions'); s.o('l', rec(560, 40, '#fff', 3, '#8b9098', relief=False) + T(0, 7, '  '.join(f'{46*sin((8+i*14.5)/18):+.0f}'.replace('-', '−') for i in range(13)) + '  …', 17), 320, 360, .6)
    s.note = 'Raccourcis la règle : elle vibre plus vite, la note devient plus aiguë.'
    return s

def c2():
    s = Atelier('La grande vague et le frisson', '<rect width="640" height="400" fill="#eaf4fb"/>')
    s.mat('Une houle et des ridules : la mer additionne tout sans rien demander.', ('bassine d’eau', g(0, -15, bol()), 1), ('planche (grosse vague)', rec(80, 30, 'url(#bois)', 3, '#9a7338', relief=False), 1), ('paille (petites rides)', rec(90, 8, R_, 4), 1), ('calque', rec(70, 50, '#e8eef6', 2, '#a5b4c8', relief=False, op=.7), 2))
    W = lambda f, y, A: 'M30,' + str(y) + ' ' + ' '.join(f'L{x},{y-f(x)*A:.1f}' for x in range(30, 611, 3)); a_ = lambda x: 3 * sin((x - 30) / 46); b_ = lambda x: .05 * sin((x - 30) / 1.9)
    s.etape('Le grave', 'Trace la grosse vague', '100 vibrations par seconde, très fort.', m='3 sin(2π · 100 t)'); s.f(lig('M30,80 H610', '#b9c8d8', 1.5), .1); s.tr(W(a_, 80, 18), B_, .4, 3, 900, 5); s.mot(90, 24, 'grave, fort : 3', 2, B_, 16)
    s.etape('L’aigu', 'Trace le petit frisson', '8 000 vibrations par seconde, à peine audible (dessiné très agrandi ici).', m='0,05 sin(2π · 8 000 t)'); s.f(lig('M30,190 H610', '#b9c8d8', 1.5), .1); s.tr(W(b_, 190, 160), O_, .4, 3, 4200, 2); s.mot(100, 160, 'aigu, faible : 0,05', 2, O_, 16)
    s.etape('L’addition', 'Superpose les calques', 'À chaque instant, on ajoute les deux hauteurs.', m='s(t) = somme des deux'); s.f(''.join(vec(320, y, 320, y + 26, '#8b9098', 5) for y in (118, 220)), .3); s.tr(W(lambda x: a_(x) + b_(x), 320, 18), C_, .8, 4, 3000, 3.5)
    s.etape('Le regard', 'Cherche l’aigu dans le total', 'On ne voit que la grosse vague. Le frisson y est, mais invisible à l’œil nu.', m='3 contre 0,05 : 60 fois plus faible'); s.o('l', loupe(34, 'none'), 420, 300, .5); s.mot(500, 380, 'où est-il ?', 1.4, R_, 18)
    s.note = 'Ton tympan n’a qu’une seule position à la fois : lui aussi ne reçoit que la somme.'
    return s

def c3():
    s = Atelier('Le prisme à sons', '<rect width="640" height="400" fill="#1a2040"/>')
    s.mat('Un prisme sépare les couleurs. Des verres accordés séparent les notes.', ('prisme', pol('M0,-32 L36,28 H-36Z', '#dff1fb', '#7fa9c4', 2), 1), ('lampe', torche(True, 60), 1), ('verre plus ou moins rempli', verre(.6), 4), ('feuille noire', rec(70, 60, '#1a2040', 2), 1))
    s.etape('La lumière', 'Éclaire le prisme', 'La lumière blanche entre, les couleurs sortent rangées.', p='dispersion de la lumière'); s.o('l', torche(False), 60, 100, .2); s.f(lig('M96,100 L262,100', '#fff', 7), .8); s.o('p', pol('M0,-56 L64,48 H-64Z', '#dff1fb', '#9fc4da', 3).replace('<path', '<path fill-opacity=".45"'), 300, 100, .4)
    for i, c in enumerate(('#e63946', '#f08a3c', '#f2d230', '#39b26a', '#2d7fd6', '#7a4fd0')): s.f(lig(f'M338,100 L620,{50+i*20}', c, 7), 1.6 + i * .15)
    s.etape('Le son', 'Remplace la lumière par un son', 'Le mélange entre d’un côté, tout emmêlé.', m='signal(t)'); s.f('<path d="M20,300 ' + ' '.join(f'L{20+x},{300-34*sin(x/22)-3*sin(x/2):.1f}' for x in range(0, 230, 2)) + f'" fill="none" stroke="#fff" stroke-width="3"/>', .4); s.o('q', pol('M0,-56 L64,48 H-64Z', '#cbb6f2', '#fff', 3) + T(0, 26, 'Fourier', 16, '#36246f'), 320, 300, 1.4)
    s.etape('Les notes', 'Regarde sortir les barres', 'Une grande barre à 100 Hz, une minuscule à 8 000 Hz. Plus rien d’emmêlé.', m='spectre(f)'); s.f(axes(420, 360, 200, 150, '', '').replace('#5b6880', '#fff') + T(462, 382, '100 Hz', 14, '#fff') + T(576, 382, '8 000 Hz', 14, '#fff'), .4); s.o('b1', rec(24, 120, B_, 2, y=-120), 462, 360, 1, (0, 60)); s.o('b2', rec(24, 5, O_, 1, y=-5), 576, 360, 2, (0, 60)); s.f(T(462, 230, '3', 18, '#fff') + T(576, 346, '0,05', 16, '#fff'), 2.6)
    s.etape('À la main', 'Chante près des verres', 'Chaque verre ne vibre que pour sa propre note. Quatre verres, quatre détecteurs de fréquence.', p='résonance'); s.o('v', ''.join(g(i * 44, 0, verre(.2 + i * .13, '#8fd0f2', 36, 60)) for i in range(4)), 64, 366, .5); s.ordre.remove('v'); s.ordre.append('v')
    s.note = 'Ton oreille fait vraiment cela : chaque zone de la cochlée répond à une fréquence.'
    return s

def c4():
    s = Atelier('La bougie devant le phare', '<rect width="640" height="400" fill="#141a33"/>')
    s.mat('À côté d’un phare, la flamme d’une bougie disparaît. Un son fort fait pareil.', ('grosse lampe (son fort)', torche(True, 60), 1), ('petite bougie (son faible)', g(0, 0, bougie(), .8), 1), ('drap noir', rec(80, 50, '#141a33', 3), 1), ('barres de spectre', rec(14, 60, B_, 2, x=-20, y=-30) + rec(14, 8, O_, 1, x=8, y=22), 1))
    s.etape('La bougie', 'Regarde la bougie seule', 'Dans le noir, on la voit très bien.', p='seuil de perception'); s.o('b', bougie(True, 70), 420, 170, .4); s.f('<circle cx="420" cy="140" r="70" fill="url(#halo)" opacity=".6"/>', .6, 7.4)
    s.etape('Le phare', 'Allume le phare juste à côté', 'La flamme n’a pas changé, mais tu ne la vois plus.', p='masquage'); s.f('<circle cx="250" cy="150" r="210" fill="url(#halo)"/><circle cx="250" cy="150" r="60" fill="#fffbe0"/>', .6); s.off('b', dt=.8, a=.12)
    s.etape('Le spectre', 'Trace la zone de silence', 'Autour d’un son fort, tout ce qui passe sous la ligne est inaudible.', m='seuil d’audibilité S(f)'); s.f(rec(600, 130, '#fff', 8, 'none', 20, 262, relief=False) + lig('M40,376 H600', '#5b6880', 3) + rec(24, 92, B_, 2, x=120, y=284) + rec(24, 8, O_, 1, x=250, y=368), .4); s.tr('M60,366 C100,330 116,292 132,292 C170,292 260,340 600,356', R_, 1.4, 2, 700, 4); s.mot(480, 330, 'inaudible sous la ligne', 3, R_, 16)
    s.etape('Le ménage', 'Jette la petite barre', 'Elle est sous la ligne : personne ne remarquera rien.', m='garder si amplitude > seuil'); s.f(lig('M244,356 L280,384 M280,356 L244,384', R_, 6), .8); s.o('p', gobelet('#8b9098', 40, 44), 330, 352, .5)
    s.note = 'Le masquage dépend de la distance entre les notes : une note voisine cache mieux.'
    return s

def c5():
    s = Atelier('Le tamis à musique', '')
    s.mat('Cent billes de toutes tailles. On ne garde que celles qui restent dans le tamis.', ('bille (une fréquence)', bille(B_, 14), 100), ('tamis', rec(90, 16, '#c9a56a', 3) + ''.join(lig(f'M{x},-8 V8', '#7d5a22', 1.5) for x in range(-40, 41, 8)), 1), ('boîte', boite('', 60, 44), 2))
    rd = __import__('random').Random(9); BI = [(60 + (i % 20) * 27, 60 + (i // 20) * 26, 11 if i in (3, 17, 28, 41, 55, 62, 70, 84, 91, 97) else 2.5 + rd.random() * 3) for i in range(100)]
    s.etape('L’instant', 'Étale les fréquences d’un instant', 'Cent billes : quelques grosses, beaucoup de minuscules.', m='100 coefficients')
    for q in range(5): s.o(f'q{q}', ''.join(rond(round(r, 1), O_ if r < 9 else B_, '#0003', x, y) for x, y, r in BI[q * 20:q * 20 + 20] if r < 9), 0, 0, .3 + q * .7); s.o(f'g{q}', ''.join(bille(B_, 11).replace('<circle', f'<circle transform="translate({x} {y})"') for x, y, r in BI[q * 20:q * 20 + 20] if r > 9), 0, 0, .3 + q * .7)
    s.etape('Le tamis', 'Secoue au-dessus du seuil', 'Les petites passent à travers : l’oreille ne les entendait pas.', m='seuil'); s.o('t', rec(580, 14, '#c9a56a', 3) + ''.join(lig(f'M{x},-7 V7', '#7d5a22', 2) for x in range(-280, 281, 12)), 320, 200, .3); [s.va(f'q{q}', 0, 330, 1 + q * .3, 2.4) or s.off(f'q{q}', dt=2.6 + q * .3, dur=.8) for q in range(5)]
    s.etape('Ce qui reste', 'Range les grosses', 'Dix billes sur cent.', m='10 ÷ 100'); [s.off(f'g{q}', dt=.4 + q * .1) for q in range(5)]; s.f(''.join(g(70 + i * 30, 175, bille(B_, 11)) for i in range(10)), 1)
    s.etape('Le fichier', 'Pèse les deux boîtes', 'Avant : 40 Mo. Après : 4 Mo. Dix fois plus léger, presque aucune différence à l’écoute.', m='taille MP3 ≈ taille brute ÷ 10'); s.o('a', boite('40 Mo', 200, 130, size=26), 170, 310, .5); s.o('b', boite('4 Mo', 74, 48, size=18), 440, 350, 1.4)
    s.note = 'Écouté sur de très bonnes enceintes, un MP3 trop compressé s’entend sur les cymbales.'
    return s

def c6():
    s = Atelier('Le dessin recopié à grosses gommettes', '<rect width="640" height="400" fill="#f7f3ea"/>')
    s.mat('Agrandis ton dessin à partir de sa copie : les détails ne reviennent jamais.', ('dessin original', feuille(70, 70) + rond(20, J_) + rond(3, N_, 'none', -7, -5) + rond(3, N_, 'none', 7, -5) + lig('M-9,7 Q0,14 9,7', N_, 2), 1), ('gommettes carrées', rec(20, 20, J_, 0), 36), ('papier calque', rec(70, 50, '#e8eef6', 2, '#a5b4c8', relief=False, op=.7), 1))
    vis = rond(80, J_, '#a87d10') + rond(9, N_, 'none', -28, -20) + rond(9, N_, 'none', 28, -20) + lig('M-38,24 Q0,60 38,24', N_, 6) + rond(4, R_, 'none', -48, 10) + rond(4, R_, 'none', 48, 10)
    s.etape('L’original', 'Dessine un visage', 'Avec deux petites taches de rousseur.', m='s'); s.o('o', rec(200, 200, '#fff', 4, '#b9bfc9') + vis, 130, 170, .4); s.mot(130, 300, 'original', 1, ENC)
    s.etape('Coder', 'Résume en gros carrés', 'Chaque carré reçoit une seule couleur. Les taches de rousseur disparaissent.', m='coder(s)')
    def cel(i, j):
        x, y = -87.5 + i * 25, -87.5 + j * 25; return N_ if (i, j) in ((2, 2), (5, 2)) else ('#8a6a20' if (j == 5 and i in (3, 4)) or (j == 4 and i in (2, 5)) else (J_ if math.hypot(x, y) < 82 else '#fff'))
    s.f(vec(238, 170, 262, 170, C_, 6), .3); s.o('c', ''.join(rec(25, 25, cel(i, j), 0, '#0001', -100 + i * 25, -100 + j * 25, .5, False) for i in range(8) for j in range(8)), 366, 170, .8); s.mot(366, 300, 'MP3 : léger', 1.6, C_)
    s.etape('Décoder', 'Redessine à partir des carrés', 'Très ressemblant. Mais pas de taches de rousseur : l’information n’existe plus.', m='décoder(coder(s)) ≈ s'); s.f(vec(472, 170, 490, 170, C_, 6), .3); s.o('d', g(0, 0, rec(200, 200, '#fff', 4, '#b9bfc9') + vis.replace(rond(4, R_, 'none', -48, 10), '').replace(rond(4, R_, 'none', 48, 10), ''), .62), 562, 170, .8); s.mot(562, 256, 'copie', 1.4, ENC)
    s.etape('Le ZIP', 'Compare avec un fichier ZIP', 'Le ZIP plie sans rien jeter : on déplie, tout est là. Il sert pour les textes, les notes, les programmes.', m='ZIP : décoder(coder(s)) = s'); s.o('z', fiche('MP3 : proche, mais différent.\nZIP : identique.', 320, 62, '#efeafc', 18, C_), 320, 356, .6)
    s.note = 'Réenregistrer un MP3 en MP3, encore et encore, l’abîme un peu plus chaque fois.'
    return s

def c7():
    s = Atelier('L’écho dans la cage d’escalier', '')
    s.mat('Ajoute de l’écho en décalant des copies… ou en tournant quelques boutons.', ('bande de papier (le son)', feuille(90, 40, True), 1), ('calques pour les copies', rec(80, 40, '#e8eef6', 2, '#a5b4c8', relief=False, op=.7), 5), ('boutons (égaliseur)', ''.join(lig(f'M{x},-26 V26', '#8b9098', 4) + rec(16, 10, C_, 2, x=x - 8, y=y) for x, y in ((-30, -14), (0, 6), (30, -4))), 1))
    P = [0, .9, .3, 1, .2, .1, 0, 0]
    b = lambda x0, y0, k_, c, op=1: ''.join(rec(16, 60 * p * k_, c, 1, x=x0 + i * 20, y=y0 - 60 * p * k_, relief=False, op=op) for i, p in enumerate(P) if p)
    s.etape('Le clap', 'Tape dans tes mains', 'Un son court.', m='f(t)'); s.f(lig('M40,110 H330', '#5b6880', 2) + b(50, 110, 1, B_), .4)
    s.etape('Les copies', 'Ajoute les échos un par un', 'Une copie plus faible, puis une autre, puis une autre. Et il faut tout additionner, à chaque instant.', m='convolution f ∗ g : N × N opérations')
    for i in range(3): s.f(g(0, 0, b(50 + 40 * (i + 1), 170 + i * 56, .7 ** (i + 1), O_)) + lig(f'M40,{170+i*56} H330', '#c9ccd6', 1.5), .5 + i * 1.3)
    s.mot(185, 330, 'long : 1 million × 1 million', 4.6, R_, 16)
    s.etape('Les fréquences', 'Passe de l’autre côté', 'Dans le monde des fréquences, l’écho n’est qu’un réglage par barre.', m='F(f ∗ g) = F(f) × F(g)'); H = [80, 120, 60, 95, 40]; K = [.9, .5, 1, .3, .7]
    for i, h in enumerate(H): s.o(f'b{i}', rec(30, h, B_, 2, y=-h), 400 + i * 46, 160, .4 + i * .25); s.f(T(400 + i * 46, 184, '× ' + str(K[i]).replace('.', ','), 14, C_), 1.8 + i * .2)
    s.f(lig('M376,161 H608', '#5b6880', 2), .2)
    s.etape('Le produit', 'Multiplie, c’est tout', 'Cinq multiplications au lieu de vingt-cinq. Avec un million de points : des dizaines de milliers de fois plus vite.', m='FFT : N log N au lieu de N²')
    for i, h in enumerate(H): s.o(f'r{i}', rec(30, h * K[i], V_, 2, y=-h * K[i]), 400 + i * 46, 320, .5 + i * .5)
    s.f(lig('M376,321 H608', '#5b6880', 2), .2)
    s.note = 'L’algorithme FFT, publié en 1965, a rendu possible le son et l’image numériques.'
    return s

def c8():
    s = Atelier('Les calques d’une photo', bois())
    s.mat('Une image de 8 × 8 carreaux se fabrique en empilant des motifs, du plus large au plus fin.', ('calque « uni »', rec(60, 60, '#cfc3f5', 2), 1), ('calque « larges bandes »', ''.join(rec(15, 60, C_ if i % 2 else '#e8e0fa', 0, 'none', -30 + i * 15, -30, relief=False) for i in range(4)), 1), ('calque « fines rayures »', ''.join(rec(7.5, 60, C_ if i % 2 else '#e8e0fa', 0, 'none', -30 + i * 7.5, -30, relief=False) for i in range(8)), 1), ('loupe', loupe(), 1))
    n = 8; c = 15
    base = lambda u, v: [[math.cos((2 * x + 1) * u * math.pi / 16) * math.cos((2 * y + 1) * v * math.pi / 16) for x in range(n)] for y in range(n)]
    gris = lambda z: '#%02x%02x%02x' % ((int(max(0, min(255, 128 + 120 * z))),) * 3)
    bloc = lambda M, c=c: ''.join(rec(c, c, gris(M[y][x]), 0, 'none', (x - 4) * c, (y - 4) * c, relief=False) for y in range(n) for x in range(n)) + f'<rect x="{-4*c}" y="{-4*c}" width="{8*c}" height="{8*c}" fill="none" stroke="#5b6880" stroke-width="2"/>'
    L = [(.35, 0, 0), (.6, 1, 0), (.35, 0, 1), (.12, 3, 2), (.06, 7, 7)]
    som = lambda k_: [[sum(a * base(u, v)[y][x] for a, u, v in L[:k_]) for x in range(n)] for y in range(n)]
    s.etape('Le carré', 'Zoome sur 8 × 8 pixels', 'Toute la photo est découpée en petits carrés comme celui-ci.', m='bloc 8 × 8'); s.o('b', bloc(som(5), 22), 130, 130, .4)
    s.etape('Les motifs', 'Décompose-le en calques', 'Un fond uni, des dégradés larges, puis des damiers de plus en plus fins.', m='bloc = Σ cₖ × motifₖ')
    for i, (a, u, v) in enumerate(L): s.o(f'm{i}', bloc(base(u, v), 9), 280 + i * 78, 90, .4 + i * .8); s.f(T(280 + i * 78, 154, str(a).replace('.', ','), 17, C_ if i < 3 else R_), .8 + i * .8)
    s.etape('Le tri', 'Jette les motifs trop faibles', 'L’œil remarque peu les détails très fins.', m='on garde les grands cₖ'); s.f(''.join(lig(f'M{280+i*78-34},56 l68,68 m0,-68 l-68,68', R_, 6) for i in (3, 4)), .6)
    s.etape('Le résultat', 'Recompose avec trois calques', 'Presque pareil, avec 3 nombres au lieu de 64.', m='64 ⟶ 3 coefficients'); s.o('r', bloc(som(3), 22), 420, 280, .6); s.f(T(130, 246, 'original', 17) + T(256, 290, 'avec 3 motifs', 17), 1)
    s.note = 'Zoome très fort sur une photo JPEG : tu verras apparaître ces petits carrés.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
