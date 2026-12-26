"""Projet 2, les suggestions d'amis."""
from bib import *
NOMS = ['Alice', 'Bob', 'Chloé', 'David', 'Léa']
def grd(vals, lig_, col, c=44, coul=None):
    n = len(vals); w = len(vals[0]); return grille(vals, c, 19, coul, 0, 0) + ''.join(T(-16, (i + .5) * c + 6, a, 15, a='end') for i, a in enumerate(lig_)) + ''.join(T((j + .5) * c, -10, a, 15) for j, a in enumerate(col))

def c1():
    s = Atelier('La planche à punaises', bois() + rec(600, 370, 'url(#cart)', 8, BR, 20, 15, relief=False))
    s.mat('Une planche, cinq punaises et des élastiques : ton premier réseau social.', ('planche de liège', carton_(100, 66), 1), ('punaise de couleur', punaise(), 5), ('élastique', '<ellipse rx="38" ry="14" fill="none" stroke="#d9873c" stroke-width="6"/>', 5), ('étiquette', fiche('Bob', 66, 30), 5))
    P = [(130, 110), (300, 90), (330, 270), (510, 110), (520, 290)]; C = [R_, B_, V_, O_, C_]
    s.etape('Les personnes', 'Une punaise par personne', 'Colle une étiquette à côté de chacune. La place n’a aucune importance : seul compte qui est relié à qui.', m='sommets du graphe : A, B, C, D, L')
    for i, p in enumerate(P): s.o(f'p{i}', punaise(C[i]) + g(0, 34, fiche(NOMS[i], 66, 28, size=15)), *p, .2 + i * .8)
    s.etape('Les amitiés', 'Un élastique par amitié', 'Alice et Bob, Alice et Chloé, Bob et Chloé, Bob et David, Chloé et Léa : cinq élastiques.', m='5 arêtes', p='un élastique tendu tire autant des deux côtés')
    for k_, (a, b) in enumerate([(0, 1), (0, 2), (1, 2), (1, 3), (2, 4)]): s.tr(f'M{P[a][0]},{P[a][1]} L{P[b][0]},{P[b][1]}', '#c0621a', .3 + k_ * 1, .8, 500, 6, nom=f'e{k_}')
    s.etape('Les amis', 'Compte les élastiques', 'Bob en a trois : il a trois amis. Alice en a deux.\nEn tout, 2 + 3 + 3 + 1 + 1 = 10, le double des élastiques.', m='somme des degrés = 2 × nombre d’arêtes')
    for i, (p, d) in enumerate(zip(P, (2, 3, 3, 1, 1))): s.o(f'd{i}', jeton(d, N_, 15), p[0] + 26, p[1] - 22, .4 + i * .8)
    s.etape('Déplace', 'Bouge une punaise', 'Le dessin change, mais les amitiés restent. C’est le même graphe.', m='isomorphisme de graphes : même relations, autre dessin')
    s.f(g(510, 200, fiche('même réseau', 130, 34, '#e9f7ee', 16, V_)), 2.2); s.off('e3', dt=.3); s.va('p3', 575, 70, .5, 1.3); s.va('d3', 575, 38, .5, 1.3); s.tr(f'M{P[1][0]},{P[1][1]} L575,70', '#c0621a', 1.6, .6, 400, 6)
    s.note = 'Essaie avec ta classe : qui a le plus d’élastiques ?'
    return s

def c2():
    s = Atelier('La boîte à œufs des amitiés', table())
    s.mat('Un ordinateur ne voit pas les élastiques. Donne-lui des cases vides ou pleines.', ('plateau à cases', grille([[''] * 4] * 3, 24), 1), ('haricot ou jeton', jeton('', V_, 14), 10), ('étiquettes', fiche('Bob', 66, 30), 10), ('planche de la question 1', carton_(90, 60) + lig('M-30,-16 L0,16 L30,-12', '#c0621a', 4), 1))
    A = [[0, 1, 1, 0, 0], [1, 0, 1, 1, 0], [1, 1, 0, 0, 1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0]]; x0, y0, c = 170, 60, 50
    s.etape('La grille', 'Une ligne et une colonne par personne', 'Les noms sont dans le même ordre en ligne et en colonne.\nCinq personnes, vingt-cinq cases.', m='tableau 5 × 5', d=6)
    s.o('g', rec(270, 270, 'url(#cart)', 8, BR, -10, -10, relief=False) + grd([[''] * 5] * 5, NOMS, ['A', 'B', 'C', 'D', 'L'], c), x0, y0, .2)
    s.etape('Les jetons', 'Un jeton là où il y a une amitié', 'Bob et Chloé sont amis : un jeton dans la case (Bob, Chloé), un autre dans (Chloé, Bob).\nDix jetons pour cinq amitiés.', m='Aᵢⱼ = 1 si amis, 0 sinon', d=8)
    k_ = 0
    for i in range(5):
        for j in range(5):
            if A[i][j]: s.o(None, jeton('', V_, 15), x0 + (j + .5) * c, y0 + (i + .5) * c, .3 + k_ * .55, (0, -40)); k_ += 1
    s.etape('La somme', 'Additionne une ligne', 'La ligne de Bob contient trois jetons : Bob a trois amis.\nPlus besoin de regarder le dessin.', m='degré = somme de la ligne : 1 + 0 + 1 + 1 + 0 = 3')
    s.f(f'<rect x="{x0}" y="{y0+c}" width="{5*c}" height="{c}" fill="none" stroke="{O_}" stroke-width="5"/>', .4)
    for i in range(5): s.f(g(x0 + 5 * c + 45, y0 + (i + .5) * c, jeton(sum(A[i]), N_, 17)), 1 + i * .5)
    s.etape('Le miroir', 'Plie selon la diagonale', 'Chaque jeton tombe sur un autre jeton : l’amitié marche dans les deux sens.\nLa diagonale est vide : on n’est pas ami de soi-même.', m='matrice symétrique : Aᵢⱼ = Aⱼᵢ')
    s.f(lig(f'M{x0-6},{y0-6} L{x0+5*c+6},{y0+5*c+6}', R_, 4, 'stroke-dasharray="10 8"'), .5); s.mot(520, 350, 'même dessin des deux côtés', 1.8, R_)
    s.note = 'Pour un vrai réseau, le tableau a des milliards de lignes, presque toutes vides : on ne garde que les jetons.'
    return s

def c3():
    s = Atelier('Les jetons qui sautent deux fois', bois())
    s.mat('Chacun recopie ce qu’il reçoit et le passe à tous ses amis. Deux sauts suffisent.', ('figurine', g(0, -5, perso(B_), .8), 6), ('jeton', jeton('', J_, 16), 8), ('ficelle', ficelle(), 6))
    P = dict(V=(90, 200), A=(300, 90), B=(300, 200), C=(300, 310), L=(530, 150), D=(530, 270)); E = [('V', 'A'), ('V', 'B'), ('V', 'C'), ('A', 'L'), ('B', 'L'), ('C', 'L'), ('B', 'D')]
    s.etape('Le réseau', 'Place les personnages', 'Toi à gauche. Tes amis Alice, Bob et Chloé au milieu. Léa et David à droite : ce ne sont pas tes amis.', m='7 arêtes')
    for a, b in E: s.f(corde(*P[a], *P[b]), .3)
    for i, (n, nom, col) in enumerate((('V', 'toi', C_), ('A', 'Alice', B_), ('B', 'Bob', B_), ('C', 'Chloé', B_), ('L', 'Léa', V_), ('D', 'David', V_))): s.o(n, perso(col), *P[n], .6 + i * .6, e=.85); s.mot(P[n][0], P[n][1] + 58, nom, .9 + i * .6)
    s.etape('Saut 1', 'Donne un jeton à chaque ami', 'Trois amis, trois jetons.', m='ligne « toi » de A : 1, 1, 1, 0, 0', d=6)
    for n in 'ABC': s.o('j' + n, jeton('', J_, 14), P['V'][0], P['V'][1] - 6, .3, None); s.va('j' + n, P[n][0] + 26, P[n][1] - 16, 1, 1.4)
    s.etape('Saut 2', 'Chacun fait passer', 'Alice donne à Léa. Bob donne à Léa et à David. Chloé donne à Léa.\nCompte les jetons à l’arrivée.', m='chaque jeton est un chemin de longueur 2')
    for i, (a, b, dx, dy) in enumerate((('A', 'L', 28, -34), ('B', 'L', 28, -4), ('C', 'L', 28, 26), ('B', 'D', 28, -4))): s.o(f'k{i}', jeton('', O_, 14), P[a][0] + 26, P[a][1] - 16, .5, None); s.va(f'k{i}', P[b][0] + dx, P[b][1] + dy, 1.2, 1.8)
    s.f(T(600, 160, '3', 34, V_) + T(600, 280, '1', 34, V_), 3.6)
    s.etape('Le calcul', 'Multiplie le tableau par lui-même', 'Le résultat du jeu, c’est la ligne « toi » de A × A.\n3 pour Léa, 1 pour David : le nombre d’amis communs.', m='(A²)ᵢⱼ = Σₖ Aᵢₖ × Aₖⱼ')
    s.o('f', fiche('A × A : Léa 3, David 1', 250, 44, '#e9f7ee', 19, V_), 300, 30, .4)
    s.note = 'Avec trois sauts, tu calcules A³ : les amis des amis de tes amis.'
    return s

def c4():
    s = Atelier('Le mobile à trois ficelles', '<path d="M0,26 H640" stroke="#c7ab7c" stroke-width="14"/>')
    s.mat('Toi et Léa n’êtes pas reliés directement. Alors pourquoi ça tient ?', ('bouchon ou perle', bille(B_, 16), 5), ('ficelle', ficelle(), 6), ('ciseaux', ciseaux(), 1), ('punaise', punaise(), 1))
    H, M, L = (320, 70), [(170, 200), (320, 200), (470, 200)], (320, 335); N3 = ['Alice', 'Bob', 'Chloé']
    s.etape('Toi', 'Accroche ta perle en haut', 'Puis suspends tes trois amis à la même hauteur : Alice, Bob et Chloé.', m='A(toi, ami) = 1, trois fois', p='chaque ficelle porte une part du poids')
    s.f(lig('M320,26 V60', '#b98d58', 4), .1); s.o('h', bille(C_, 22), *H, .3)
    for i, p in enumerate(M): s.tr(f'M{H[0]},{H[1]+18} L{p[0]},{p[1]-14}', '#b98d58', 1 + i * .9, .7, 300, 4, nom=f'u{i}'); s.o(f'm{i}', bille(B_, 18), *p, 1.6 + i * .9, (0, 30))
    s.f(etiq(390, 76, 'toi', C_) + ''.join(etiq(p[0] - 56 if i < 2 else p[0] + 56, p[1] + 6, n, B_) for i, (p, n) in enumerate(zip(M, N3)) if i), 4.6); s.mot(114, 206, 'Alice', 4.6, B_, 15, nom='al')
    s.etape('Léa', 'Attache Léa sous les trois', 'Aucune ficelle ne va de toi à Léa. Pourtant elle tient : par trois chemins.', m='A(toi, Léa) = 0 mais A²(toi, Léa) = 3')
    for i, p in enumerate(M): s.tr(f'M{p[0]},{p[1]+18} L{L[0]},{L[1]-14}', '#b98d58', .4 + i * .7, .7, 300, 4, nom=f'v{i}')
    s.o('l', bille(V_, 22), *L, 2.6, (0, 30)); s.mot(388, 341, 'Léa', 3, V_)
    s.etape('Compte', 'Suis chaque chemin du doigt', 'Toi, Alice, Léa : un. Toi, Bob, Léa : deux. Toi, Chloé, Léa : trois.', m='1 × 1 + 1 × 1 + 1 × 1 = 3', d=8)
    for i, p in enumerate(M): s.o(f'd{i}', rond(9, O_, '#fff'), *H, .4 + i * 2, None); s.suit(f'd{i}', [p, L], .6 + i * 2, 1.4); s.off(f'd{i}', dt=2.1 + i * 2); s.f(g(530 + i * 34, 335, jeton(i + 1, O_, 15)), 2 + i * 2)
    s.etape('La coupe', 'Coupe une ficelle', 'Alice n’est plus ton amie : Léa pend encore, mais il ne reste que deux chemins.\nLa mention devient « amie de 2 de vos amis ».', m='la case passe de 3 à 2')
    s.off('u0', dt=1.3); s.o('c', ciseaux(), 240, 128, .3, (-80, -40), .8); s.off('c', dt=2.4); s.va('m0', 214, 300, 1.4, .9); s.off('v0', dt=1.3); s.tr('M214,314 L304,336', '#b98d58', 2.2, .4, 200, 4); s.off('al', dt=1.3); s.mot(500, 380, 'amie de 2 de vos amis', 2.8, V_)
    s.note = 'Plus il y a de chemins courts entre deux personnes, plus elles ont de chances de se connaître vraiment.'
    return s

def c5():
    s = Atelier('Les tours de suggestions', table())
    s.mat('Pour choisir qui proposer, on empile des briques et on regarde la plus haute tour.', ('brique', lego(3, V_), 9), ('étiquette de nom', fiche('Léa', 66, 30), 6), ('croix rouge', lig('M-16,-16 L16,16 M16,-16 L-16,16', R_, 8), 3))
    Q = [('Bob', 2, 1), ('Hugo', 1, 0), ('Léa', 3, 0), ('Alice', 1, 1), ('Inès', 2, 0)]; X = [80, 200, 320, 440, 560]
    s.etape('Les tours', 'Une brique par ami commun', 'Lis la ligne « toi » du tableau A². Chaque nombre devient une tour.', m='score(j) = (A²) de toi à j')
    k_ = 0
    for i, (n, h, a) in enumerate(Q):
        s.o(f'n{i}', fiche(n, 80, 32), X[i], 352, .2 + i * .3)
        s.o(f't{i}', ''.join(g(0, -j * 34, lego(4, [B_, O_, V_, B_, ROSE][i], 20, 30)) for j in range(h)), X[i], 303, 1.6 + i * .7, (0, -120))
    s.etape('Le tri', 'Barre ceux que tu connais déjà', 'Bob et Alice sont déjà tes amis. Les proposer n’aurait aucun sens.', m='condition : A(toi, j) = 0')
    for i in (0, 3): s.f(g(X[i], 280, lig('M-32,-32 L32,32 M32,-32 L-32,32', R_, 9)), .6 + i * .4, 4.6); s.off(f't{i}', f'n{i}', dt=4 + i * .2)
    s.etape('Le podium', 'Range les tours par hauteur', 'Trois amis communs, puis deux, puis un.', m='tri décroissant : 3 > 2 > 1')
    for i, x in ((2, 320), (4, 440), (1, 560)): s.va(f't{i}', x, 303, .6, 1.4); s.va(f'n{i}', x, 352, .6, 1.4)
    for i, x in enumerate((320, 440, 560)): s.f(g(x, 170, piece(i + 1, 20)), 2.6 + i * .6)
    s.etape('L’écran', 'Affiche la première', 'La plus haute tour devient la première suggestion.\nLes égalités se départagent avec d’autres indices : école, ville, photos.', m='maximum d’une liste')
    s.o('ph', telephone('Léa\n3 amis en\ncommun\n\n+ Ajouter', 130, 190, 17), 130, 210, .4, (-80, 0))
    s.note = 'Un ami commun très populaire compte moins : il connaît tout le monde.'
    return s

def c6():
    s = Atelier('Les verres qui partagent', table())
    N4 = ['Alice', 'Bob', 'Chloé', 'David', 'Léa']; A = [[1, 2], [0, 2, 3], [0, 1, 4], [1], [2]]
    v = [[.2] * 5]
    for _ in range(14):
        w = [0] * 5
        for i in range(5):
            for j in A[i]: w[j] += v[-1][i] / len(A[i])
        v.append([(a + b) / 2 for a, b in zip(w, v[-1])])
    X = [80, 200, 320, 440, 560]
    s.mat('L’importance coule comme de l’eau : chacun donne la sienne à ses amis. Où s’accumule-t-elle ?', ('verre gradué', verre(.5), 5), ('eau colorée', goutte(18, C_), 1), ('pipette', rec(12, 60, '#dff1fb', 4, '#7fa9c4', relief=False) + rond(12, R_, y=-34), 1), ('étiquette', fiche('Bob', 66, 30), 5))
    s.etape('Égalité', 'Cinq verres, même niveau', 'Au départ, tout le monde a la même importance : un cinquième.', m='x₀ = (1/5, 1/5, 1/5, 1/5, 1/5)')
    piste = [[] for _ in X]
    for i, x in enumerate(X): s.o(f'n{i}', fiche(N4[i], 80, 30), x, 356, .3 + i * .2)
    s.libre(lambda t: ''.join(f'<g opacity="0">{appear(t + .6 + i * .3)}{g(x, 226, "<rect x=\"-37\" width=\"74\" fill=\"" + C_ + "\" fill-opacity=\".7\">" + anim("y", [(a, 88 - 430 * b) for a, b in piste[i]]) + anim("height", [(a, 430 * b) for a, b in piste[i]]) + "</rect>" + verre(0, w=80, h=180))}</g>' for i, x in enumerate(X)))
    for i in range(5): piste[i].append((s.t, .2))
    s.etape('Un tour', 'Chacun partage avec ses amis', 'Bob a trois amis : il verse un tiers à chacun. David n’a que Bob : il lui verse tout.\nOn garde la moitié de l’ancien niveau pour ne pas éclabousser.', m='x₁ = M × x₀ : colonnes de somme 1', p='le volume total est conservé')
    for i in range(5): piste[i] += [(s.t + 1, v[0][i]), (s.t + 4, v[1][i])]
    s.f(''.join(f'<path d="M{X[a]},120 Q{(X[a]+X[b])/2},{70-abs(a-b)*8} {X[b]},120" fill="none" stroke="{O_}" stroke-width="3" marker-end="url(#fa)"/>' for a in (1, 3) for b in A[a]), .6, 4)
    s.etape('Encore', 'Recommence dix fois', 'Les niveaux bougent de moins en moins, puis s’arrêtent.', m='suite xₙ₊₁ = M × xₙ qui converge', d=9)
    for i in range(5): piste[i] += [(s.t + 1 + q * .7, v[1 + q][i]) for q in range(11)]
    for q in range(10): s.f(rec(110, 34, '#fff', 0, 'none', 265, 60, relief=False) + T(320, 84, f'tour {q+2}', 22, C_), 1 + q * .7)
    s.etape('Le classement', 'Lis le résultat', 'Bob et Chloé en tête : 30 % chacun. Ce niveau redonne le même niveau.\nUn point fixe donne le classement.', m='f(x) = x ; ici x = (2, 3, 3, 1, 1) ÷ 10')
    for i, q in enumerate((20, 30, 30, 10, 10)): s.f(etiq(X[i], 120, f'{q} %', O_ if q == 30 else ENC, 18), .4 + i * .4)
    s.note = 'C’est l’idée de PageRank, le premier classement de Google. Avec des amitiés réciproques, l’importance finit proportionnelle au nombre d’amis.'
    return s

def c7():
    s = Atelier('La grille pliée en deux', '')
    N3 = ['toi', 'star', 'Zoé', 'Tom']; A = [[0, 1, 1, 0], [0, 0, 0, 0], [0, 1, 0, 1], [1, 1, 0, 0]]
    s.mat('Suivre n’est pas être suivi. Un simple pli de papier le révèle.', ('papier calque', g(-45, -40, '<path d="M0,0 H90 V70 L75,82 H0Z" fill="#e6eef5" stroke="#9fb3c5"/>'), 1), ('gommette', rond(11, R_, 'none'), 6), ('flèche en carton', pol('M-36,-7 H10 V-17 L36,0 L10,17 V7 H-36Z', 'url(#cart)', BR), 6), ('figurine', g(0, -5, perso(B_), .8), 4))
    P = [(90, 100), (230, 210), (90, 310), (240, 60)]
    s.etape('Les flèches', 'Une flèche par abonnement', 'La flèche part de celui qui suit et arrive chez celui qui est suivi.\nTout le monde suit la star. Elle ne suit personne.', m='graphe orienté : 6 arcs')
    for i, p in enumerate(P): s.o(f'p{i}', perso([C_, O_, B_, V_][i], nom=N3[i]), *p, .2 + i * .3, e=.8)
    k_ = 0
    for i in range(4):
        for j in range(4):
            if A[i][j]: a, b = P[i], P[j]; d = math.dist(a, b); u = ((b[0] - a[0]) / d, (b[1] - a[1]) / d); s.f(vec(a[0] + 30 * u[0], a[1] + 30 * u[1], b[0] - 32 * u[0], b[1] - 32 * u[1], C_, 4), 1.6 + k_ * .7); k_ += 1
    s.etape('La grille', 'Colle une gommette par flèche', 'Ligne : qui suit. Colonne : qui est suivi.\nLa colonne de la star est pleine, sa ligne est vide.', m='Aᵢⱼ = 1 si i suit j')
    x0, y0, c = 390, 80, 52
    s.o('g', rec(4 * c + 16, 4 * c + 16, '#e6eef5', 4, '#9fb3c5', -8, -8, relief=False) + grd([[''] * 4] * 4, N3, N3, c), x0, y0, .2, (60, 0))
    for q, (i, j) in enumerate((i, j) for i in range(4) for j in range(4) if A[i][j]): s.f(rond(13, R_, x=x0 + (j + .5) * c, y=y0 + (i + .5) * c), 1.2 + q * .7)
    s.etape('Le pli', 'Plie le long de la diagonale', 'Si suivre était réciproque, chaque gommette tomberait sur une autre.\n!Ici, aucune ne trouve sa jumelle.', m='A n’est pas égale à sa transposée : Aᵢⱼ ≠ Aⱼᵢ')
    s.f(lig(f'M{x0-8},{y0-8} L{x0+4*c+8},{y0+4*c+8}', C_, 4, 'stroke-dasharray="9 7"'), .4)
    for q, (i, j) in enumerate((i, j) for i in range(4) for j in range(4) if A[i][j]): s.f(f'<circle cx="{x0+(i+.5)*c}" cy="{y0+(j+.5)*c}" r="13" fill="none" stroke="{R_}" stroke-width="3" stroke-dasharray="5 4"/>', 1.6 + q * .5)
    s.etape('La célébrité', 'Compte par colonne', 'On additionne les colonnes, pas les lignes : la star reçoit trois flèches.\nGoogle classe les pages ainsi : par les liens reçus.', m='degré entrant 3, degré sortant 0')
    for j, q in enumerate((1, 3, 1, 1)): s.f(g(x0 + (j + .5) * c, y0 + 4 * c + 36, jeton(q, O_ if q == 3 else N_, 17)), .5 + j * .6)
    s.note = 'Suivre mille comptes ne rend pas célèbre : seules les flèches qui arrivent comptent.'
    return s

def c8():
    s = Atelier('Le filet qu’on soulève', table())
    s.mat('Tire sur une perle : tout ce qui vient avec elle fait partie de son île.', ('perle', bille(B_, 14), 9), ('fil', ficelle(), 7), ('gobelet', gobelet(), 3))
    P = [(90, 290), (150, 260), (210, 296), (160, 306), (330, 280), (390, 300), (360, 252), (520, 290), (580, 268)]; E = [(0, 1), (1, 2), (1, 3), (4, 5), (4, 6), (7, 8)]; I = [range(0, 4), range(4, 7), range(7, 9)]; K = [R_, B_, V_]
    U = lambda q: (sum(P[i][0] for i in I[q]) / len(I[q]), 0)
    s.etape('En vrac', 'Relie les perles et mélange', 'Une perle par personne, un fil par amitié. Étale tout sur la table.\nCombien y a-t-il de groupes ?', m='9 sommets, 6 arêtes')
    for q in range(3): s.o(f'i{q}', ''.join(lig(f'M{P[a][0]},{P[a][1]} L{P[b][0]},{P[b][1]}', '#b98d58', 4) for a, b in E if a in I[q]) + ''.join(g(*P[i], bille(G_, 14)) for i in I[q]), 0, 0, .3 + q * .6, (0, -50))
    s.etape('Soulève', 'Tire une perle vers le haut', 'Quatre perles se lèvent ensemble. Les autres restent sur la table.\nPeinds-les en rouge : c’est une île.', m='atteignable par un chemin')
    s.va('i0', 0, -150, .6, 1.6); s.o('m', main_(), 146, 60, .3, (0, -60)); s.f(''.join(g(P[i][0], P[i][1] - 150, bille(R_, 14)) for i in I[0]), 2.8)
    s.etape('Les autres', 'Recommence avec le reste', 'Une île de trois, une île de deux.', m='composantes connexes : 4 + 3 + 2 = 9')
    s.off('m', dt=.1); s.va('i1', 0, -150, .5, 1.3); s.f(''.join(g(P[i][0], P[i][1] - 150, bille(B_, 14)) for i in I[1]), 2); s.va('i2', 0, -150, 2.4, 1.3); s.f(''.join(g(P[i][0], P[i][1] - 150, bille(V_, 14)) for i in I[2]), 3.9)
    s.etape('Les gobelets', 'Un gobelet par île', 'Oublie les détails : deux personnes sont reliées si elles sont dans le même gobelet.\nTrois gobelets résument neuf personnes.', m='relation d’équivalence, puis quotient')
    for q in range(3): s.o(f'g{q}', gobelet(K[q], 90, 90, ['4', '3', '2'][q]), [150, 360, 550][q], 270, .4 + q * .7)
    s.note = 'Sur les vrais réseaux, une île géante contient presque tout le monde.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
