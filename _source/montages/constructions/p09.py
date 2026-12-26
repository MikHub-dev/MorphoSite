"""Projet 9, une épidémie."""
from bib import *
def sir(n=101, b=.3, g_=.1, h=1.0):
    S, I, R = 990., 10., 0.; L = [(S, I, R)]
    for _ in range(int((n - 1) / h)): a, c = b * S * I / 1000 * h, g_ * I * h; S, I, R = S - a, I + a - c, R + c; L.append((S, I, R))
    return L

def c1():
    s = Atelier('Le mur de jetons', table())
    s.mat('Une colonne par semaine, un jeton pour vingt malades. Les trois réponses sautent aux yeux.', ('jeton rouge', jeton('', R_, 15), 50), ('règle', g(-70, -12, regle(300), .47), 1), ('étiquette de jour', fiche('j 28', 60, 32), 10), ('feutre', g(-25, 25, feutre()), 1))
    L = sir(); H = [round(L[7 * i][1] / 20) for i in range(10)]; X = lambda i: 70 + i * 55
    s.etape('Les colonnes', 'Empile les malades du jour', 'Une colonne tous les 7 jours. Un jeton représente 20 malades en même temps.', m='I(jour) : une suite de nombres', d=8)
    for i, h in enumerate(H): s.o(f'c{i}', ''.join(g(0, -j * 14, '<ellipse rx="20" ry="8" fill="#d9363e" stroke="#7d1f2c"/><ellipse rx="13" ry="4.5" fill="none" stroke="#fff" stroke-opacity=".6"/>') for j in range(h)) + T(0, 36, f'j {7*i}', 14), X(i), 312, .2 + i * .6, (0, -40))
    s.etape('Le pic', 'Trouve la plus haute colonne', 'Environ 316 malades en même temps : c’est le nombre de lits à prévoir.', m='maximum de la fonction I')
    k_ = H.index(max(H)); y = 300 - max(H) * 14; s.f(lig(f'M30,{y} H610', O_, 4, 'stroke-dasharray="10 7"'), .5); s.mot(500, y - 16, '316 malades au pire moment', 1.4, O_)
    s.etape('La date', 'Descends vers le calendrier', 'Le pic arrive vers le jour 28.', m='antécédent du maximum')
    s.f(vec(X(k_), 40, X(k_), y - 4, C_, 6), .4); s.f(f'<rect x="{X(k_)-26}" y="330" width="52" height="28" rx="6" fill="none" stroke="{C_}" stroke-width="4"/>', 1.4)
    s.etape('Le total', 'Compte ceux qui ont été touchés', 'Ce n’est pas la somme des colonnes : un même malade est compté plusieurs jours.\nIl faut suivre les rétablis : environ 940 sur 1 000.', m='R(fin) ≈ 940')
    s.o('t', fiche('touchés au total\n≈ 940 sur 1 000', 200, 60, '#e9f7ee', 18, V_), 500, 200, .6)
    s.note = 'Aplatir la courbe, c’est garder la ligne orange sous le nombre de lits.'
    return s

def c2():
    s = Atelier('L’arbre d’allumettes', bois())
    s.mat('Chaque allumette en touche deux autres. Compte les étages… sans rien allumer !', ('allumette', rec(80, 6, '#e9c891', 2, '#9a7338', relief=False) + rond(6, R_, 'none', 40), 31), ('feuille', feuille(70, 84), 1), ('règle', g(-70, -12, regle(300), .47), 1))
    Y = [350, 280, 215, 155, 100, 50]
    def niv(n): return [(320 + 560 * ((i + .5) / 2 ** n - .5), Y[n]) for i in range(2 ** n)]
    s.etape('Le premier', 'Pose un malade', 'Une allumette debout : le jour 0.', m='u₀ = 1', d=5)
    s.o('z', rond(11, R_, '#7d1f2c'), *niv(0)[0], .4); s.mot(80, 356, 'jour 0 : 1', .8)
    s.etape('Les suivants', 'Il en contamine deux', 'Puis chacun des deux en contamine deux. Trois jours, huit nouveaux.', m='uₙ₊₁ = 2 × uₙ', d=8)
    for n in range(1, 4):
        for i, p in enumerate(niv(n)): a = niv(n - 1)[i // 2]; s.f(lig(f'M{a[0]:.0f},{a[1]-8} L{p[0]:.0f},{p[1]+6}', '#d9b27a', 6) + rond(9, R_, '#7d1f2c', round(p[0]), p[1]), .4 + (n - 1) * 2 + i * .1)
        s.mot(80 if n < 3 else 60, Y[n] + (6 if n < 3 else -30), f'jour {n} : {2**n}', .8 + (n - 1) * 2)
    s.etape('L’emballement', 'Continue deux étages', '16, puis 32. La table est déjà pleine.', m='uₙ = u₀ × qⁿ, ici q = 2')
    for n in (4, 5): s.f(''.join(lig(f'M{niv(n-1)[i//2][0]:.0f},{Y[n-1]-6} L{p[0]:.0f},{p[1]+4}', '#d9b27a', 4) + rond(6 if n == 4 else 5, R_, '#7d1f2c', round(p[0]), p[1]) for i, p in enumerate(niv(n))), .4 + (n - 4) * 2.2)
    s.etape('Dix jours', 'Imagine la suite', 'Jour 10 : 1 024. Jour 20 : plus d’un million.\nIl faut couper les branches au début, pas à la fin.', m='2¹⁰ = 1 024 et 2²⁰ = 1 048 576')
    s.o('f', fiche('jour 10 : 1 024\njour 20 : 1 048 576', 220, 64, '#fdecec', 19, R_), 500, 340, .6)
    s.note = 'Retirer une seule branche au jour 1 évite la moitié de l’arbre : c’est l’effet de l’isolement.'
    return s

def c3():
    s = Atelier('La tirelire qui paie plus souvent', table())
    s.mat('Une tirelire magique ajoute 100 % par an. Et si elle payait tous les mois, toutes les secondes ?', ('pièce de 1 €', piece('1'), 3), ('tirelire', rond(30, ROSE) + rec(22, 5, '#7a2b44', 2, y=-24, relief=False), 1), ('bande de papier quadrillé', feuille(90, 40, True), 4), ('ciseaux', ciseaux(), 1))
    D_ = [(1, 'par an'), (2, 'par semestre'), (12, 'par mois'), (365, 'par jour')]; X = [95, 235, 375, 515]; H = 82
    s.etape('Une fois', 'Paie à la fin de l’année', '1 € devient 2 €. Un seul grand saut.', m='1 + 1 = 2')
    def colonne(i, n):
        o = rec(80, H, '#f1c56a', 2, '#8a5d12', -40, 320 - H); v = 1
        for q in range(min(n, 40)): w = (1 + 1 / n) ** ((q + 1) * n / min(n, 40)); o += rec(80, (w - v) * H, '#d79a34' if q % 2 else '#e8b04c', 0, '#8a5d12', -40, 320 - w * H, .8 if n < 40 else .3, False); v = w
        return o + T(0, 350, D_[i][1], 15) + T(0, 310 - v * H, f'{(1 + 1 / n) ** n:.3f}'.replace('.', ',').rstrip('0').rstrip(',') + ' €', 19, C_)
    s.o('c0', colonne(0, 1), X[0], 0, .4)
    s.etape('Deux fois', 'Paie 50 % deux fois', 'Le second paiement porte aussi sur le premier : 2,25 €.', m='(1 + 1/2)² = 2,25'); s.o('c1', colonne(1, 2), X[1], 0, .4)
    s.etape('Douze fois', 'Paie chaque mois', 'Des marches plus petites, plus nombreuses : 2,613 €.', m='(1 + 1/12)¹² ≈ 2,613'); s.o('c2', colonne(2, 12), X[2], 0, .4)
    s.etape('Sans arrêt', 'Paie chaque jour, chaque instant', 'On n’atteint jamais 3 €. On se rapproche d’un nombre célèbre : 2,718…\nL’escalier est devenu une courbe lisse.', m='(1 + 1/n)ⁿ ⟶ e ≈ 2,718 ; y′ = ay')
    s.o('c3', colonne(3, 365), X[3], 0, .4); y = 320 - math.e * H; s.f(lig(f'M40,{y:.0f} H600', R_, 3, 'stroke-dasharray="9 7"') + T(620, y + 6, 'e', 22, R_), 2.2)
    s.note = 'L’épidémie se comporte pareil : les nouveaux malades contaminent sans attendre minuit.'
    return s

def c4():
    s = Atelier('Les trois bocaux', table())
    s.mat('Mille perles, trois bocaux. On ne crée rien, on ne perd rien : on déplace.', ('bocal', bocal(), 3), ('perle', bille(B_, 14), 100), ('louche', rec(60, 7, G_, 3, x=0) + rond(16, G_, x=-10), 1))
    X = [120, 320, 520]; H = 190; niv = [[], [], []]; C = [B_, R_, V_]
    def fixe(t, a, b, c): [niv[i].append((t, v)) for i, v in enumerate((a, b, c))]
    s.etape('Les groupes', 'Étiquette S, I et R', 'Susceptibles : 990. Infectés : 10. Rétablis : 0.', m='S + I + R = 1 000')
    fixe(s.t, 990, 10, 0)
    perles = lambda col: ''.join(rond(5.5, col, '#0002', -52 + 13 * (i % 9) + (i // 9 % 2) * 6, 94 - (i // 9) * 11) for i in range(162))
    s.libre(lambda t: ''.join(f'<clipPath id="bo{i}"><rect x="-64" width="128" height="{H+20}">{anim("y", [(a, round(100 - H * (v / 1000) ** .75, 1)) for a, v in niv[i]])}</rect></clipPath><g opacity="0">{appear(t + .2 + i * .5)}{g(x, 210, bocal(f"<g clip-path=\"url(#bo{i})\">{perles(C[i])}</g>", 130, 200))}{T(x, 350, ("Susceptibles", "Infectés", "Rétablis")[i], 17, C[i])}</g>' for i, x in enumerate(X)))
    Lz = sir(); 
    def aff(J, d0, pas):
        for i in range(3): s.lit(X[i], 380, [(d0 + q * pas, f'{Lz[j][i]:.0f}') for q, j in enumerate(J)] + [], 20, C[i])
    s.o('n0', T(X[0], 380, 990, 20, B_) + T(X[1], 380, 10, 20, R_) + T(X[2], 380, 0, 20, V_), 0, 0, 2, None)
    s.etape('S vers I', 'Verse des perles bleues', 'Une contamination : une perle passe de S à I et change de couleur.', m='ΔS < 0')
    fixe(s.t + 1, 990, 10, 0); fixe(s.t + 5.5, *Lz[20]); s.off('n0', dt=.8); s.f(vec(200, 100, 240, 100, O_, 7), .5); aff([0, 5, 10, 15, 20], .9, 1.1)
    s.etape('I vers R', 'Verse des perles rouges', 'Une guérison : la perle va dans R. Elle n’en reviendra pas.', m='flèches : S ⟶ I ⟶ R')
    s.f(vec(400, 100, 440, 100, V_, 7), .5); fixe(s.t + .5, *Lz[20]); fixe(s.t + 6, *Lz[45]); s.f(rec(560, 30, '#efe6d6', 0, 'none', 40, 360, relief=False), 0); aff([20, 25, 30, 35, 40, 45], .3, 1.1)
    s.etape('Le compte', 'Additionne les trois bocaux', 'À n’importe quel moment : 1 000. C’est la vérification qui détecte les erreurs de calcul.', m='ΔS + ΔI + ΔR = 0', p='loi de conservation')
    fixe(s.t + .5, *Lz[45]); fixe(s.t + 5, *Lz[80]); s.f(rec(560, 30, '#efe6d6', 0, 'none', 40, 360, relief=False), 0); aff([45, 60, 80], .3, 2); s.mot(320, 50, 'total : 1 000', 2.4, C_, 24)
    s.note = 'On peut ajouter un quatrième bocal pour les vaccinés : le principe ne change pas.'
    return s

def c5():
    s = Atelier('La boîte qu’on secoue', table())
    import random; rd = random.Random(4)
    s.mat('Des billes bleues, quelques rouges, une boîte à secouer. Compte les chocs.', ('couvercle de boîte', rec(100, 60, 'url(#cart)', 4, BR), 1), ('bille bleue', bille(B_, 14), 20), ('bille rouge', bille(R_, 14), 5), ('minuteur', chrono(), 1))
    def boites(nb, nr, x, y, cle, dt):
        s.o(cle, rec(230, 200, 'url(#cart)', 8, BR, relief=False) + rec(210, 180, '#f7efe0', 4, '#0003', relief=False), x, y, dt)
        pt = [(x - 90 + 36 * (i % 6), y - 70 + 34 * (i // 6)) for i in range(30)]; rd.shuffle(pt); N = []
        for i in range(nb + nr): n = f'{cle}{i}'; s.o(n, bille(B_ if i < nb else R_, 11), *pt[i], dt + .5 + i * .04); N.append(n)
        return N
    def secoue(N, x, y, dt, n=7, d=.45):
        for k_ in N: s.suit(k_, [(x - 92 + 184 * rd.random(), y - 78 + 156 * rd.random()) for _ in range(n)], dt, n * d)
    s.etape('La boîte', 'Mets 15 bleues et 2 rouges', 'Un choc rouge-bleu, c’est une rencontre à risque.', m='S = 15, I = 2'); a = boites(15, 2, 160, 190, 'a', .3)
    s.etape('Peu de rouges', 'Secoue dix secondes', 'Peu de rouges, peu de chocs : 30 paires possibles.', m='S × I = 15 × 2 = 30'); secoue(a, 160, 190, .4); s.mot(160, 350, '30 paires', 3.6, O_, 19)
    s.etape('Plus de rouges', 'Refais avec 11 bleues et 6 rouges', 'Beaucoup plus de chocs : 66 paires. Les contaminations dépendent du produit des deux.', m='nouveaux = β × S × I ÷ N'); b = boites(11, 6, 470, 190, 'b', .2); secoue(b, 470, 190, 2, 9); s.mot(470, 350, '66 paires', 5.4, R_, 19)
    s.etape('Les guérisons', 'Retire une rouge sur dix', 'Pour guérir, pas besoin de rencontre : ça ne dépend que du nombre de rouges.', m='guérisons = γ × I = 0,1 × I'); s.va(b[-1], 610, 60, .8, 1.4); s.mot(540, 40, 'guérie', 2.4, V_, 18)
    s.note = 'Avec β = 0,3 : chaque malade rencontre assez de monde pour en contaminer 0,3 par jour, au début.'
    return s

def c6():
    s = Atelier('Le tableur en papier', bois())
    s.mat('Trois formules, une ligne par jour. Remplis à la main, puis laisse la machine finir.', ('feuille quadrillée', feuille(80, 84, True), 1), ('calculatrice', rec(56, 80, N_, 6) + rec(44, 18, '#b9d6bd', 2, y=-32) + ''.join(rec(9, 9, '#c5c9ce', 2, x=-20 + 14 * (i % 3), y=-6 + 14 * (i // 3)) for i in range(9)), 1), ('ordinateur', g(0, 0, ordi('tableur'), .7), 1))
    L = sir(); f = lambda v: f'{v:.0f}' if v >= 100 else f'{v:.1f}'.replace('.', ',').replace(',0', '')
    W = [60, 95, 95, 95]; X = [60, 120, 215, 310]
    ligne = lambda j, v, col='#fff': ''.join(rec(w, 38, col, 1, '#a9a3c8', x - 30, 0, 1.2, False) + T(x - 30 + w / 2, 26, t, 18) for w, x, t in zip(W, X, [j] + v))
    s.etape('Le départ', 'Écris la ligne du jour 0', 'S = 990, I = 10, R = 0.', m='état initial'); s.o('h', ligne('jour', ['S', 'I', 'R'], '#e4def7'), 0, 40, .2); s.o('l0', ligne(0, ['990', '10', '0']), 0, 78, .8)
    s.etape('Les échanges', 'Calcule les deux flux', 'Contaminations : 0,3 × 990 × 10 ÷ 1 000 ≈ 3. Guérisons : 0,1 × 10 = 1.', m='β S I / N ≈ 2,97 et γ I = 1')
    s.o('k', fiche('S vers I : 2,97', 190, 44, '#fdf0e2', 18, O_), 520, 80, .5); s.o('q', fiche('I vers R : 1', 190, 44, '#e9f7ee', 18, V_), 520, 140, 1.8)
    s.etape('Le lendemain', 'Écris la ligne suivante', 'S = 987, I = 12, R = 1. Et tu recommences avec ces nouveaux nombres.', m='état(jour + 1) = état(jour) + variations')
    for j in range(1, 5): s.o(f'l{j}', ligne(j, [f(v) for v in L[j]]), 0, 78 + 38 * j, .5 + (j - 1) * 1.4)
    s.etape('La machine', 'Recopie vers le bas', 'Cent lignes en une seconde. Le pic apparaît vers le jour 28.', m='méthode d’Euler, suite récurrente')
    s.o('o', ordi('', 220, 150), 510, 270, .4); s.libre(lambda t: g(420, 318, f'<g opacity="0">{appear(t + 1)}' + ''.join(courbe(lambda x, i=i: L[int(x)][i] / 1000, 0, 99, 0, 0, 180, 100, 60, c, 3) for i, c in enumerate((B_, R_, V_))) + '</g>'))
    s.note = 'Dans un tableur : = B2 − 0,3*B2*C2/1000, puis étire la formule vers le bas.'
    return s

def c7():
    s = Atelier('Le seau percé', '')
    s.mat('Le robinet contamine, le trou guérit. Qui gagne ?', ('seau percé', gobelet(B_, 64, 74), 1), ('bouteille d’eau', g(0, 45, bouteille(), .6), 1), ('feutre pour le niveau', g(-25, 25, feutre()), 1), ('bassine', g(0, -15, bol()), 1))
    niv = []; jet = lambda x, y0, y1, w, d=0: f'<path d="M{x},{y0} V{y1}" stroke="#4aa8e0" stroke-width="{w}" stroke-dasharray="14 5" stroke-linecap="round"><animate attributeName="stroke-dashoffset" values="19;0" dur=".3s" repeatCount="indefinite"/></path>'
    s.etape('Le seau', 'Perce un petit trou', 'Le niveau d’eau représente le nombre de malades.', p='débit entrant, débit sortant'); niv.append((s.t, 60))
    s.libre(lambda t: f'<g opacity="0">{appear(t + .3)}<clipPath id="se"><path d="M202,90 H418 L390,300 H230Z"/></clipPath><rect clip-path="url(#se)" x="190" width="240" fill="#4aa8e0" fill-opacity=".85" height="260">{anim("y", [(a, 300 - v) for a, v in niv])}</rect><path d="M200,88 L230,302 H390 L420,88" fill="none" stroke="#5b6880" stroke-width="7" stroke-linejoin="round"/></g>')
    s.f(rec(16, 9, '#fff', 0, 'none', 302, 298, relief=False), .3)
    s.etape('R₀ = 3', 'Ouvre fort le robinet', 'Chaque malade en contamine 3 avant de guérir. L’eau entre trois fois plus vite qu’elle ne sort : le niveau grimpe.', m='R₀ = β ÷ γ = 0,3 ÷ 0,1 = 3 > 1'); niv += [(s.t + 1, 60), (s.t + 6.5, 185)]
    s.f(jet(310, 20, 180, 16) + jet(310, 306, 390, 6), .8, 5.6); s.mot(530, 120, 'entrée 3, sortie 1', 2, R_, 19, 4.4)
    s.etape('Le tournant', 'Le robinet faiblit tout seul', 'Il reste moins de personnes à contaminer. Quand l’entrée égale la sortie, c’est le pic.', m='pic quand S = N ÷ R₀ ≈ 333'); niv += [(s.t + .5, 185), (s.t + 3, 200), (s.t + 6.5, 200)]
    s.f(jet(310, 20, 120, 7) + jet(310, 306, 390, 7), .4, 6); s.mot(530, 120, 'entrée 1, sortie 1', 1, O_, 19, 5.4)
    s.etape('R < 1', 'Ferme presque tout', 'Masques, vaccins, aération : l’entrée passe sous la sortie. Le seau se vide.', m='R < 1 : décroissance'); niv += [(s.t + .6, 200), (s.t + 6.4, 20)]
    s.f(jet(310, 20, 200, 3) + jet(310, 306, 390, 8), .5); s.mot(530, 120, 'entrée 0,5, sortie 1', 1, V_, 19)
    s.note = 'R₀ de la rougeole : environ 15. De la grippe : environ 1,3.'
    return s

def c8():
    s = Atelier('La courbe en pailles', '')
    s.mat('Avec de longues pailles, on coupe les virages. Avec des courtes, on suit la route.', ('paille longue', rec(100, 9, O_, 4), 5), ('paille coupée', rec(30, 9, V_, 4), 20), ('ciseaux', ciseaux(), 1), ('corde (la vraie courbe)', ficelle(), 1))
    fin_ = sir(101, h=.05); V = lambda t: fin_[int(round(t / .05))][1]; X, Y = lambda t: 60 + t * 5.4, lambda v: 340 - v * .82
    def poly(h): return 'M' + ' L'.join(f'{X(i*h):.1f},{Y(q[1]):.1f}' for i, q in enumerate(sir(101, h=h)) if i * h <= 100)
    s.etape('La vraie', 'Pose la corde', 'Voici la courbe exacte, celle qu’on ne connaît pas d’avance.', m='solution de l’équation différentielle')
    s.f(axes(60, 340, 550, 310, 'jours', 'malades'), .2); s.tr('M' + ' L'.join(f'{X(t):.0f},{Y(V(t)):.0f}' for t in range(0, 101, 2)), '#b98d58', .8, 3, 1100, 6)
    s.etape('Grand pas', 'Un pas de 10 jours', 'Chaque paille part dans la direction du moment, sans regarder le virage. Elle dépasse le pic, puis tombe sous zéro !', m='Δt = 10 : erreur énorme'); s.tr(poly(10), R_, .5, 3.6, 1500, 5); s.mot(480, 60, 'pas de 10 jours', 3, R_, 18)
    s.etape('Petit pas', 'Un pas de 2 jours', 'Coupe les pailles : la ligne brisée colle bien mieux à la corde.', m='Δt = 2 : erreur 5 fois plus petite'); s.tr(poly(2), V_, .5, 3.6, 1400, 4); s.mot(480, 95, 'pas de 2 jours', 3, V_, 18)
    s.etape('La limite', 'Mais la corde elle-même simplifie', 'Le modèle suppose que tout le monde croise tout le monde. En vrai, on voit surtout ses proches.\nDeux erreurs à ne pas confondre.', m='erreur ⟶ 0 quand Δt ⟶ 0', p='modèle ≠ réalité'); s.o('f', fiche('erreur de calcul\n≠\nerreur de modèle', 180, 84, '#efeafc', 17, C_), 510, 180, .6)
    s.note = 'Les vrais modèles découpent aussi la population par âge, par ville et par habitudes.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
