"""Projet 12, apprendre à une IA à lire un chiffre."""
from bib import *
SEPT = ['..........', '.########.', '.########.', '......###.', '.....###..', '....###...', '...###....', '..###.....', '..##......', '..........']

def c1():
    s = Atelier('Le chiffre en carreaux', table())
    s.mat('Pour une machine, une image est une liste de nombres. Fabrique la liste à la main.', ('papier à carreaux', feuille(80, 84, True), 1), ('gommette noire', rec(24, 24, N_, 3), 30), ('crayon', g(-30, 38, crayon(), .9), 1), ('longue bande de papier', rec(110, 14, W_, 1, '#8b9098', relief=False), 1))
    c = 26; x0, y0 = 60, 30
    s.etape('Le modèle', 'Écris un 7 au crayon', 'Un simple trait sur une grille de 10 × 10.', m='grille = tableau à deux entrées')
    s.f(rec(10 * c, 10 * c, '#fff', 0, '#8b9098', x0, y0, 2) + ''.join(lig(f'M{x0+i*c},{y0} v{10*c} M{x0},{y0+i*c} h{10*c}', '#d5d9e4', 1.2) for i in range(1, 10)), .2); s.tr(f'M{x0+30},{y0+52} H{x0+215} L{x0+80},{y0+228}', B_, 1, 2.4, 500, 9, nom='t')
    s.etape('Les pixels', 'Noircis les carreaux touchés', 'Touché : 1. Vide : 0. Un carreau à moitié touché vaut 0,5.', m='pixel ∈ [0 ; 1]'); s.off('t', dt=3.4, a=.0)
    k_ = 0
    for j, l in enumerate(SEPT):
        for i, v in enumerate(l):
            if v == '#': s.f(rec(c - 2, c - 2, N_, 2, 'none', x0 + i * c + 1, y0 + j * c + 1, relief=False), .4 + k_ * .1); k_ += 1
    s.etape('La liste', 'Lis ligne par ligne', 'Mets les lignes bout à bout : ta grille devient une longue bande de 0 et de 1.', m='tableau 10 × 10 ⟶ 100 nombres')
    for q, j in enumerate((1, 3, 6)):
        s.f(f'<rect x="{x0}" y="{y0+j*c}" width="{10*c}" height="{c}" fill="none" stroke="{O_}" stroke-width="4"/>', .4 + q * 1.8, 1.9); s.o(f'l{q}', ''.join(rec(22, 26, '#fff', 0, '#8b9098', i * 22, 0, 1.2, False) + T(i * 22 + 11, 19, int(v == '#'), 16) for i, v in enumerate(SEPT[j])), 370, 70 + q * 50, .8 + q * 1.8, (-60, 0)); s.f(T(480, 110 + q * 50, '…', 18), 1.4 + q * 1.8)
    s.etape('En vrai', 'Compte pour une vraie image', '28 lignes de 28 pixels : 784 nombres. Voilà tout ce que l’IA verra jamais du chiffre.', m='28 × 28 = 784 : un vecteur'); s.o('f', fiche('28 × 28 = 784 nombres', 230, 46, '#efeafc', 20, C_), 480, 270, .5)
    s.note = 'Décale le 7 d’un carreau : toute la liste change. C’est ce qui rend le problème difficile.'
    return s

def c2():
    s = Atelier('Le neurone à verres d’eau', table())
    s.mat('Des entrées plus ou moins importantes, un total, une réponse entre 0 et 1.', ('verre d’eau (entrée)', verre(.6), 3), ('robinet réglable (poids)', rond(22, 'url(#metal)', '#555') + rec(8, 34, G_, 3, x=-4, y=-34), 3), ('grand récipient', gobelet('#cfe9f8', 74, 70), 1), ('jauge en S', feuille(84, 60) + g(-36, 20, courbe(lambda x: 1 / (1 + math.exp(-x)), -5, 5, 0, 0, 72, 40)), 1))
    X = [90, 190, 290]; E_ = [.9, .5, .7]; W = [.8, .1, .5]
    s.etape('Les entrées', 'Remplis trois verres', 'Trois pixels : 0,9, puis 0,5, puis 0,7.', m='x₁, x₂, x₃')
    for i, x in enumerate(X): s.o(f'v{i}', verre(E_[i], '#4aa8e0', 56, 80) + T(0, -52, str(E_[i]).replace('.', ','), 18, B_), x, 80, .3 + i * .7)
    s.etape('Les poids', 'Ouvre plus ou moins les robinets', 'Grand ouvert : cette entrée compte. Presque fermé : on l’ignore.', m='poids w₁ = 0,8, w₂ = 0,1, w₃ = 0,5')
    for i, x in enumerate(X): s.o(f'r{i}', rond(13, 'url(#metal)', '#555') + rec(6, 24, R_, 2, x=-3, y=-24), x, 150, .3 + i * .4); s.rot(f'r{i}', 90 * W[i], 1.6 + i * .6, .6); s.f(T(x + 44, 156, str(W[i]).replace('.', ','), 17, R_), 2 + i * .6)
    s.etape('Le total', 'Laisse couler et additionne', '0,9 × 0,8 + 0,5 × 0,1 + 0,7 × 0,5 = 1,12.', m='somme pondérée : z = Σ wᵢxᵢ + b')
    s.o('g', rec(260, 90, '#eaf6fc', 6, '#7fa9c4', x=-130, y=0, relief=False), 190, 230, 0); s.libre(lambda t: f'<g opacity="0">{appear(t + .5, t + 4.6)}' + ''.join(lig(f'M{x},166 V300', '#4aa8e0', 1.5 + 12 * w) for x, w in zip(X, W)) + f'</g><rect x="62" width="256" fill="#4aa8e0" fill-opacity=".8" y="318" height="0">{anim("y", [(t + .8, 318), (t + 4.6, 262)])}{anim("height", [(t + .8, 0), (t + 4.6, 56)])}</rect>')
    s.mot(190, 350, 'total : 1,12', 4.4, C_, 20)
    s.etape('La jauge', 'Écrase entre 0 et 1', 'Très petit total : presque 0. Très grand : presque 1. Ici : 0,75.', m='σ(z) = 1 ÷ (1 + e⁻ᶻ), σ(1,12) ≈ 0,75')
    sg = lambda x: 1 / (1 + math.exp(-x)); s.f(g(380, 280, axes(0, 0, 225, 190, 'total', 'réponse') + courbe(sg, -5, 5, 0, 0, 210, 160, col=C_, lw=5)), .3); px, py = 380 + 210 * 6.12 / 10, 280 - 160 * sg(1.12); s.f(lig(f'M{px:.0f},280 V{py:.0f} H380', O_, 3, 'stroke-dasharray="7 5"'), 1.6); s.o('p', rond(9, O_, '#fff') + T(-46, -14, '0,75', 19, O_), px, py, 2.2)
    s.note = 'Un neurone ne « comprend » rien : il multiplie, additionne, écrase. Tout vient des réglages.'
    return s

def c3():
    s = Atelier('Les filtres superposés', '<rect width="640" height="400" fill="#f3f0ea"/>')
    s.mat('Trois équipes à la chaîne : traits, formes, chiffre. Chacune ne lit que le papier de la précédente.', ('camarade « traits »', g(0, -5, perso(B_), .8), 3), ('camarade « formes »', g(0, -5, perso(V_), .8), 2), ('camarade « chiffre »', g(0, -5, perso(O_), .8), 1), ('laine (connexions)', ficelle().replace('#b98d58', '#c2527a'), 1))
    A = [(180, 80), (180, 200), (180, 320)]; B = [(350, 135), (350, 265)]; Cc = (520, 200)
    s.etape('Couche 1', 'Placez les chercheurs de traits', 'L’un voit les barres horizontales, l’autre les obliques, le dernier les courbes.', m='f₁ : image ⟶ traits')
    s.o('im', rec(70, 70, '#fff', 2, '#8b9098') + ''.join(rec(7, 7, N_, 0, 'none', -35 + i * 7, -35 + j * 7, relief=False) for j, l in enumerate(SEPT) for i, v in enumerate(l) if v == '#'), 60, 200, .2)
    for i, (p, n) in enumerate(zip(A, ('horizontal', 'oblique', 'courbe'))): s.o(f'a{i}', perso(B_, nom=n), *p, .8 + i * .5, e=.8)
    fils = lambda P, Q, c: ''.join(lig(f'M{p[0]+24},{p[1]} L{q[0]-26},{q[1]}', c, 2.5, 'opacity=".6"') for p in P for q in Q)
    s.etape('Couche 2', 'Placez les assembleurs', 'Ils n’ont pas vu l’image ! Ils combinent seulement les réponses des trois premiers.', m='f₂ : traits ⟶ formes'); s.f(fils(A, B, '#c2527a'), .2); 
    for i, (p, n) in enumerate(zip(B, ('angle en haut', 'boucle'))): s.o(f'b{i}', perso(V_, nom=n), *p, .8 + i * .5, e=.8)
    s.etape('La sortie', 'Un seul décide', 'Il choisit le chiffre à partir de deux papiers.', m='f₃ : formes ⟶ chiffre'); s.f(fils(B, [Cc], '#c2527a'), .2); s.o('c', perso(O_, nom='chiffre ?'), *Cc, .8, e=.9)
    s.etape('En marche', 'Fais passer un 7', 'Le message traverse les trois équipes, dans l’ordre.', m='sortie = f₃(f₂(f₁(image))) : composition')
    for q, (i, d) in enumerate(((0, .4), (1, .6))): s.o(f'k{q}', jeton('oui', V_, 14, size=11), 100, 200, d, None); s.suit(f'k{q}', [A[i], B[0], Cc], d + .2, 4)
    s.off('k0', 'k1', dt=4.8); s.o('r', fiche('7', 60, 60, '#fdf0e2', 40, O_), 590, 90, 5)
    s.note = 'Dans la vraie IA, personne n’a dit « cherche les traits » : elle a trouvé seule ces étapes utiles.'
    return s

def c4():
    s = Atelier('L’erreur en carton', '')
    s.mat('L’erreur n’est pas une longueur, c’est la surface d’un carré. Les grosses fautes coûtent très cher.', ('bande graduée de 0 à 1', g(-70, -12, regle(300), .47), 1), ('punaise verte (cible)', punaise(V_), 1), ('punaise rouge (réponse)', punaise(R_), 1), ('carré de carton', rec(50, 50, O_, 2), 2))
    X = lambda v: 60 + v * 520; y = 330
    s.etape('La règle', 'Gradue de 0 à 1', 'La réponse du réseau est toujours entre 0 et 1.', m='sortie y ∈ ]0 ; 1['); s.f(rec(540, 26, 'url(#bois)', 2, '#9a7338', 50, y, relief=False) + ''.join(lig(f'M{X(i/10):.0f},{y} v10', '#5b4a22', 2) + (T(X(i / 10), y + 48, f'{i/10:.1f}'.replace('.', ','), 15) if i % 2 == 0 else '') for i in range(11)), .3)
    s.etape('L’écart', 'Plante la cible et la réponse', 'On voulait 0,8. Le réseau répond 0,3735. Écart : 0,4265.', m='écart = y − cible'); s.o('c', punaise(V_) , X(.8), y, .4); s.mot(X(.8), y - 26, 'cible 0,8', .8, V_); s.o('r', punaise(R_), X(.3735), y, 1.4); s.mot(X(.3735), y - 26, 'réponse 0,3735', 1.8, R_)
    s.etape('Le carré', 'Construis un carré sur l’écart', 'Son aire, 0,182. La moitié : 0,091. C’est la note d’erreur.', m='L = (y − cible)² ÷ 2 ≈ 0,0910'); w = X(.8) - X(.3735); s.f(rec(w, w, O_, 2, '#7d4a10', X(.3735), y - 48 - w) + rec(w / 2, w, '#fff', 0, 'none', X(.3735) + w / 2, y - 48 - w, relief=False, ).replace('/>', ' fill-opacity=".45"/>') + T(X(.3735) + w / 4, y - 48 - w / 2, '0,091', 24, '#fff'), .6)
    s.etape('Pourquoi au carré ?', 'Compare avec un écart deux fois plus petit', 'Écart divisé par 2, erreur divisée par 4. Le signe ne compte plus : trop haut ou trop bas, c’est faux pareil.', m='(a/2)² = a² / 4'); s.f(rec(w / 2, w / 2, C_, 2, '#36246f', 60, y - 48 - w / 2) + T(60 + w / 4, y - 42 - w / 4, '÷ 4', 22, '#fff'), .6)
    s.note = 'Apprendre veut dire une seule chose : rendre ce carré le plus petit possible.'
    return s

def c5():
    s = Atelier('La descente les yeux bandés', '<rect width="640" height="400" fill="#dcecf9"/>')
    F = lambda x: 330 - 235 * ((x - 400) / 330) ** 2; pente = lambda x: -(F(x + 1) - F(x - 1)) / 2
    s.mat('Tu es sur une colline dans le noir. Tu sens la pente sous tes pieds : ça suffit.', ('bâton pour sentir la pente', brochette(100), 1), ('bandeau', rec(90, 18, N_, 8), 1), ('jardin en pente', pol('M-50,30 C-20,28 0,24 50,-30 V30Z', V_), 1), ('figurine', g(0, -5, perso(R_), .8), 1))
    s.etape('La cuvette', 'Place-toi n’importe où', 'La hauteur, c’est l’erreur. La position, c’est la valeur d’un poids.', m='erreur L en fonction du poids w'); s.f('<path d="M0,400 L0,-15 ' + ' '.join(f'L{x},{F(x):.0f}' for x in range(0, 641, 10)) + ' L640,400Z" fill="#8fbf6b" stroke="#4e7d33" stroke-width="4"/>', .1); s.o('m', perso(R_), 130, F(130) - 24, .6, e=.6); s.f(T(560, 385, 'poids w', 16, '#fff') + T(400, 372, 'erreur minimale', 15, '#fff'), 1)
    s.etape('La pente', 'Touche le sol avec le bâton', 'Ça descend vers la droite : il faut augmenter le poids.', m='dérivée ∂L/∂w < 0 ⟹ augmenter w'); s.o('b', rec(110, 7, 'url(#bois)', 3, '#9a7338', relief=False), 150, F(150), .5, r=math.degrees(math.atan(-pente(150)))); s.f(vec(190, 120, 250, 160, O_, 6), 1.4, 6.6)
    s.etape('Les pas', 'Descends, pas après pas', 'Grande pente, grand pas. Petite pente, petit pas : tu ralentis tout seul près du fond.', m='w ← w − η × ∂L/∂w'); s.off('b', dt=.2); L = [130.]; [L.append(L[-1] + .26 * (400 - L[-1])) for _ in range(12)]
    s.suit('m', [(x, F(x) - 24) for x in L[1:]], .5, 6); s.f(''.join(rond(4, '#fff', '#4e7d33', round(x), round(F(x))) for x in L), .5)
    s.etape('Trop vite', 'Et avec des pas de géant ?', '!Tu sautes d’un bord à l’autre sans jamais t’arrêter. Le pas η se choisit avec soin.', m='η trop grand : ça diverge'); s.o('g', perso(C_), 200, F(200) - 24, .2, e=.6); L = [200.]; [L.append(400 - 1.03 * (L[-1] - 400)) for _ in range(8)]; s.suit('g', [q for a, b in zip(L, L[1:]) for q in (((a + b) / 2, 60), (b, F(b) - 24))], .6, 4.6)
    s.note = 'Avec des milliards de poids, la colline a des milliards de directions, mais la règle est la même.'
    return s

def c6():
    s = Atelier('Les engrenages à l’envers', '')
    s.mat('Tourne un peu la première roue : de combien bouge la dernière ? On multiplie les rapports.', ('grande roue dentée', engrenage(34, 24, C_), 1), ('roue moyenne', engrenage(24, 16, O_), 1), ('petite roue', engrenage(10, 16, V_), 1), ('axe (crayon)', rec(80, 8, 'url(#bois)', 3, '#9a7338', relief=False), 3))
    P = [(130, 180, 24, 78, C_), (252, 180, 12, 39, O_), (330, 180, 12, 39, B_)]
    s.etape('La chaîne', 'Monte trois roues', 'Poids, neurone caché, sortie. 24 dents, 12 dents, 8 dents.', m='fonctions emboîtées : f ∘ g')
    s.o('a', engrenage(78, 24, C_), 150, 190, .3); s.o('b', engrenage(39, 12, O_), 270, 190, 1, r=15); s.o('c', engrenage(26, 8, V_), 338, 190, 1.7)
    s.f(T(150, 300, 'w₁', 20, C_) + T(270, 262, 'caché', 17, O_) + T(345, 250, 'sortie', 17, V_), 2.2)
    s.etape('À l’endroit', 'Tourne la première d’un quart', 'La deuxième fait un demi-tour, la troisième trois quarts de tour. Les effets se multiplient.', m='rapports : 2 × 1,5 = 3'); s.rot('a', 90, .5, 3); s.rot('b', -165, .5, 3); s.rot('c', 270, .5, 3); s.mot(480, 100, '¼ de tour devient ¾', 3.6, C_, 18)
    s.etape('À l’envers', 'Pars de la fin', 'On connaît l’erreur à la sortie. On remonte : effet de la sortie, fois effet du neurone, fois effet du poids.', m='(f ∘ g)′ = (f′ ∘ g) × g′')
    s.f(vec(400, 340, 330, 340, R_, 6) + vec(300, 340, 230, 340, R_, 6) + vec(200, 340, 130, 340, R_, 6), .6); s.rot('a', 0, .8, 3.4); s.rot('b', 15, .8, 3.4); s.rot('c', 0, .8, 3.4)
    s.etape('Les nombres', 'Lis le résultat', 'Pour w₂ : −0,2655. Pour w₁, plus loin, l’effet est plus faible : −0,0601. Les deux sont négatifs, il faut augmenter.', m='∂L/∂w₂ ≈ −0,2655 et ∂L/∂w₁ ≈ −0,0601'); s.o('f', fiche('w₂ : −0,2655\nw₁ : −0,0601', 190, 66, '#fdecec', 20, R_), 510, 200, .6)
    s.note = 'Une seule remontée donne l’effet de tous les poids à la fois : c’est ce qui rend l’apprentissage possible.'
    return s

def c7():
    s = Atelier('Les deux boutons de réglage', '<rect width="640" height="400" fill="#e9e7f2"/>')
    s.mat('Deux boutons, un écran d’erreur. Un petit tour dans le bon sens, et on regarde.', ('gros bouton', rond(34, N_, '#111') + rec(5, 26, '#fff', 2, x=-2.5, y=-30, relief=False), 2), ('disque gradué', cadran(38, []), 2), ('ardoise d’erreur', rec(90, 60, '#22303a', 5, '#8a5d12') + T(0, 8, '0,091', 20, '#fff'), 1))
    def bt(n, x, nom, dt): s.o(n + 'd', rond(66, '#fff', '#555') + ''.join(g(0, 0, rec(3, 10, '#555', 0, 'none', -1.5, -62, relief=False), 1, a) for a in range(-135, 136, 27)) + T(0, 96, nom, 19), x, 130, dt); s.o(n, rond(46, N_, '#111') + rec(6, 34, '#fff', 2, x=-3, y=-42, relief=False), x, 130, dt + .3)
    val = lambda x, y, L: s.lit(x, y, L, 26, C_)
    aff = lambda dt: s.f(rec(560, 44, '#e9e7f2', 0, 'none', 30, 236, relief=False), dt)
    s.etape('Le départ', 'Règle w₁ sur 0,5 et w₂ sur 0,6', 'Le réseau répond 0,374. On voulait 0,8.', m='erreur = 0,0910'); bt('a', 130, 'poids w₁', .2); bt('b', 330, 'poids w₂', .6); s.rot('b', 27, 1.4, .5); val(130, 268, [(1.4, '0,500')]); val(330, 268, [(2, '0,600')])
    s.o('e', rec(170, 150, '#22303a', 8, '#8a5d12') + T(0, -46, 'erreur', 17, '#cfd6dd'), 535, 130, 1); s.lit(535, 150, [(2.4, '0,091')], 36, '#ffd84a')
    s.etape('Le calcul', 'Calcule chaque petit tour', 'Pas η = 0,5. Pour w₂ : 0,5 × 0,2655 = 0,133. Pour w₁ : 0,5 × 0,0601 = 0,030.', m='Δw = −η × ∂L/∂w'); s.mot(330, 320, '+ 0,133', .8, V_, 22); s.mot(130, 320, '+ 0,030', 2, V_, 22)
    s.etape('Le tour', 'Tourne les deux boutons', 'w₂ passe à 0,733 et w₁ à 0,530.', m='0,6 + 0,133 = 0,733'); s.rot('b', 63, .8, 1.2); s.rot('a', 8, 2.4, 1); aff(.7); val(330, 268, [(1, '0,733')]); val(130, 268, [(1, '0,500'), (2.6, '0,530')])
    s.etape('Le contrôle', 'Relance le réseau', 'Il répond 0,461 : on se rapproche de 0,8. L’erreur tombe à 0,057.\nRecommence des milliers de fois.', m='0,091 ⟶ 0,057 : −37 %'); s.f(rec(130, 60, '#22303a', 0, 'none', 470, 108, relief=False), .6); s.lit(535, 150, [(.9, '0,057')], 36, '#7ce38b')
    s.note = 'Un seul exemple ne suffit pas : il faut des milliers de chiffres écrits par des mains différentes.'
    return s

def c8():
    s = Atelier('La même boucle, en plus grand', '')
    s.mat('Une roue à quatre cases. Petite ou immense, elle tourne de la même façon.', ('disque en carton', rond(40, '#e9e2ff', C_), 1), ('attache parisienne', rond(9, J_, '#8a5d12'), 1), ('flèche en carton', aiguille(34), 1), ('jeton « réglage »', jeton('w', O_, 18), 20))
    s.etape('Les cases', 'Partage le disque en quatre', 'Aller, erreur, retour, mise à jour.', m='un algorithme en 4 temps')
    N = ['aller', 'erreur', 'retour', 'mise à jour']; Cl = [B_, R_, C_, V_]
    for i in range(4): a = math.radians(-90 + 90 * i); b = a + math.pi / 2; m_ = a + math.pi / 4; s.o(f's{i}', pol(f'M0,0 L{130*math.cos(a):.0f},{130*math.sin(a):.0f} A130,130 0 0 1 {130*math.cos(b):.0f},{130*math.sin(b):.0f}Z', Cl[i], '#fff', 3) + T(82 * math.cos(m_), 82 * math.sin(m_) + 6, N[i], 16, '#fff'), 180, 190, .3 + i * .5, None)
    s.etape('La roue', 'Fais tourner la flèche', 'Un tour, un petit progrès. Mille tours, un réseau entraîné.', m='itération'); s.o('f', aiguille(112, N_), 180, 190, .2, None); s.rot('f', 1080, .8, 5.4)
    s.etape('Deux réglages', 'Notre petit réseau', 'Deux jetons, une seconde à la main.', m='2 paramètres'); s.o('j0', jeton('w₁', O_, 20), 440, 80, .5); s.o('j1', jeton('w₂', O_, 20), 500, 80, .9)
    s.etape('Des milliards', 'Une très grande IA', 'La même roue, exactement. Seul le nombre de réglages change, et la facture d’électricité.', m='10² ⟶ 10¹¹ paramètres', p='énergie : des millions de kWh')
    s.f(''.join(rond(4.5, [O_, J_, B_, V_, C_][(i * 7 + j * 3) % 5], 'none', 370 + i * 12, 140 + j * 12) for i in range(21) for j in range(18)), .5); s.mot(490, 370, 'et cette image, des milliards de fois', 2, C_, 15)
    s.note = 'Ce que tu viens de faire à la main avec deux poids est vraiment l’algorithme des grandes IA.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
