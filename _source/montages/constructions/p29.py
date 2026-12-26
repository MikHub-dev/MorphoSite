"""Projet 29, le juste prix d'une option."""
from bib import *
Nn = lambda x: .5 * (1 + math.erf(x / math.sqrt(2)))
def BS(S, t, K=100, v=.2, r=.02):
    if t <= 0: return max(S - K, 0)
    d = (math.log(S / K) + (r + v * v / 2) * t) / v / math.sqrt(t); return S * Nn(d) - K * math.exp(-r * t) * Nn(d - v * math.sqrt(t))

def c1():
    s = Atelier('Le ticket de réservation', '<rect width="640" height="400" fill="#f7f3ea"/>')
    s.mat('Tu réserves un vélo à 100 €. Dans six mois, tu l’achètes… ou pas.', ('ticket « achat à 100 € »', fiche('droit d’achat\n100 €', 110, 56, '#efeafc', 16, C_), 1), ('étiquette de prix', fiche('120 €', 70, 38), 3), ('pièce de 5 €', piece('5'), 6))
    X, Y = lambda S: 60 + (S - 60) * 6.6, lambda g_: 330 - g_ * 6
    s.etape('Le ticket', 'Achète un droit, pas une obligation', 'Il permet d’acheter à 100 €, quel que soit le prix du jour.', m='K = 100'); s.o('t', fiche('droit d’achat\n100 €', 170, 76, '#efeafc', 21, C_), 180, 70, .4); s.f(axes(60, 330, 550, 290, '', '') + ''.join(T(X(S), 352, S, 14) for S in (80, 100, 120, 140)) + T(335, 378, 'prix du vélo dans six mois', 15) + T(44, 60, 'gain', 14), .8)
    s.etape('Il vaut 120 €', 'Utilise le ticket', 'Tu paies 100 ce qui vaut 120 : 20 € de gain.', m='120 − 100 = 20'); s.f(lig(f'M{X(120)},330 V{Y(20)}', V_, 3, 'stroke-dasharray="6 5"'), .4); s.o('a', rond(9, V_, '#fff') + T(-34, -10, '+20', 18, V_), X(120), Y(20), 1)
    s.etape('Il vaut 80 €', 'Jette le ticket', 'Tu n’achètes rien. Gain : 0 €, jamais en dessous.', m='max(80 − 100 ; 0) = 0'); s.o('b', rond(9, R_, '#fff') + T(0, -18, '0', 18, R_), X(80), Y(0), .6); s.rot('t', 14, 1.4, .8); s.off('t', dt=2, a=.25)
    s.etape('La crosse', 'Relie tous les cas', 'Une ligne plate, puis une montée : la forme d’une crosse de hockey.', m='gain = max(S − K ; 0)'); s.tr(f'M{X(62)},{Y(0)} H{X(100)} L{X(140)},{Y(40)}', C_, .5, 2.6, 700, 7)
    s.note = 'Le ticket a un prix lui-même : c’est tout l’objet de ce projet.'
    return s

def c2():
    s = Atelier('L’escalier de poupées russes', '')
    s.mat('Des pas deux fois plus petits, quatre fois plus nombreux. Le zigzag devient tremblement.', ('pièce', piece('P'), 1), ('papier quadrillé', feuille(80, 84, True), 3), ('loupe', loupe(), 1))
    import random; rd = random.Random(1); N = 512; W = [0.]
    for _ in range(N): W.append(W[-1] + rd.choice((-1, 1)) / math.sqrt(N))
    def ligne(p, y): return 'M' + ' L'.join(f'{40+i*560/N:.1f},{y-W[i]*62:.1f}' for i in range(0, N + 1, p))
    for i, (p, c, n, t, x) in enumerate(((128, B_, 'Gros pas', 'Quatre pas', 'Une ligne brisée grossière.'), (32, V_, 'Moyens', 'Seize pas', 'Chaque segment se casse en quatre plus petits.'), (4, O_, 'Fins', '128 pas', 'Ça devient nerveux. On reconnaît une vraie courbe de bourse.'))):
        s.etape(n, t, x, m=f'{512//p} pas de taille 1/√{512//p}'); s.f(lig(f'M40,{80+i*120} H600', '#dfe3ea', 2) + T(604, 74 + i * 120, 512 // p, 16, c, a='start'), .1); s.tr(ligne(p, 80 + i * 120), c, .5, 4, 2600, 4 - i * .8)
    s.etape('La loupe', 'Zoome sur un morceau', 'Il ressemble au tout ! Même agrandi mille fois, il tremble encore. C’est le mouvement brownien.', m='limite : mouvement brownien'); s.f(rond(44, 'none', C_, 330, round(320 - W[256] * 62), 5), .5); s.o('l', rond(66, '#fff', C_, w=5) + lig('M' + ' L'.join(f'{-56+i*112/64:.1f},{max(-52,min(52,-(W[240+i]-W[272])*150)):.1f}' for i in range(65)), O_, 3), 540, 90, 1.4)
    s.note = 'On ne sait pas où ira la ligne, mais on connaît très bien l’éventail de toutes les lignes possibles.'
    return s

def c3():
    s = Atelier('L’éventail des futurs', '<rect width="640" height="400" fill="#eef3fb"/>')
    s.mat('Ouvre l’éventail : plus on regarde loin, plus il s’élargit… de moins en moins vite.', ('éventail en papier', pol('M-40,0 L36,-34 Q48,0 36,34Z', '#cfc3f5', C_, 2), 1), ('punaise', punaise(), 1), ('règle graduée', g(-70, -12, regle(300), .47), 1))
    X, Y = lambda m: 70 + m * 42, lambda v: 200 - (v - 100) * 6; sg = lambda m: 20 * math.sqrt(m / 12)
    s.etape('Aujourd’hui', 'Plante la punaise à 100 €', 'Le seul prix certain, c’est celui de maintenant.', m='S₀ = 100'); s.f(axes(70, 370, 540, 340, '', 'prix') + ''.join(T(X(m), 390, m, 14) for m in (3, 6, 9, 12)) + T(590, 360, 'mois', 14) + ''.join(T(58, Y(v) + 5, v, 13, a='end') for v in (80, 100, 120)), .1); s.o('p', punaise(), X(0), Y(100), .6)
    s.etape('L’éventail', 'Ouvre-le', 'Bords arrondis : l’incertitude suit la racine du temps.', m='σ(t) = 20 % × √t'); s.f('<path d="M' + ' L'.join(f'{X(m/4):.0f},{Y(100+sg(m/4)):.0f}' for m in range(49)) + ' L' + ' L'.join(f'{X(m/4):.0f},{Y(100-sg(m/4)):.0f}' for m in range(48, -1, -1)) + f'Z" fill="{C_}" fill-opacity=".22" stroke="{C_}" stroke-width="3"/>', .5)
    s.etape('Six mois', 'Coupe à six mois', 'Pas 10 %, mais 14,1 %.', m='20 % × √0,5 ≈ 14,1 %'); s.f(lig(f'M{X(6)},{Y(114.1):.0f} V{Y(85.9):.0f}', O_, 7) + etiq(X(6), Y(114.1) - 20, '114 €', O_, 17) + etiq(X(6), Y(85.9) + 22, '86 €', O_, 17), .6)
    s.etape('Les chances', 'Lance quelques futurs', 'Environ deux sur trois restent dans l’éventail. Un sur trois en sort.', m='68 % entre −σ et +σ'); import random; rd = random.Random(55)
    for q in range(6):
        v, L = 100., [(X(0), Y(100))]
        for m in range(1, 49): v += rd.gauss(0, 20 / math.sqrt(48)); L.append((X(m / 4), max(20, min(368, Y(v)))))
        s.tr('M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in L), [B_, V_, R_, O_, '#5b6880', '#0f8f8f'][q], .3 + q * .6, 1.8, 1500, 2)
    s.note = 'Une volatilité de 20 % est celle d’une grande entreprise plutôt tranquille.'
    return s

def c4():
    s = Atelier('La balance de l’honnête homme', table())
    s.mat('Si l’on pouvait gagner à coup sûr, tout le monde le ferait… et l’occasion disparaîtrait.', ('balance', g(0, -20, plateaux() + fleau(60), .5), 1), ('jeton « hausse »', jeton('+', V_, 18), 5), ('jeton « baisse »', jeton('−', R_, 18), 5), ('figurine', g(0, -5, perso(O_), .8), 1))
    s.etape('La tentation', 'Imagine une hausse certaine', 'Le prix est à 100 aujourd’hui et vaudrait 110 demain, sûr et certain.', m='gain sans risque ?'); s.o('p', plateaux(), 320, 180, .2); R1 = s.t; s.o('f', lambda: fleau(130, f'<g opacity="0">{appear(R1 + 1.4)}{g(-16, 34, jeton("+", V_, 16))}{g(16, 34, jeton("+", V_, 16))}</g>', f'<g opacity="0">{appear(R2 + 2.4)}{g(-16, 34, jeton("−", R_, 16))}{g(16, 34, jeton("−", R_, 16))}</g>'), 320, 180, .4); s.rot('f', -11, 1.8, .8)
    s.etape('La ruée', 'Tout le monde achète', 'Le prix monte aussitôt à 110. L’occasion a disparu.', m='pas d’arbitrage'); R2 = s.t; [s.o(f'a{i}', perso([O_, B_, V_, C_][i]), 40 + i * 24, 250 + (i % 2) * 24, .3 + i * .3, (-60, 0), e=.8) for i in range(4)]; s.rot('f', 0, 2.8, 1); s.lit(560, 90, [(.3, '100'), (1.2, '104'), (1.8, '108'), (2.4, '110')], 34, C_)
    s.etape('L’équilibre', 'Hausses et baisses se compensent', 'La meilleure prévision de demain, c’est aujourd’hui.', m='martingale : E[demain | aujourd’hui] = aujourd’hui'); s.mot(320, 60, 'demain ≈ aujourd’hui', .8, C_, 22)
    s.etape('La conséquence', 'Range ta boule de cristal', 'Le prix du ticket ne dépend pas de ton avis sur la hausse. Seulement de l’agitation du cours.', m='le prix dépend de σ, pas de la tendance'); s.o('b', bille('#cfe1f8', 34), 560, 270, .4); s.f(lig('M530,240 L590,300 M590,240 L530,300', R_, 7), 1.4)
    s.note = 'On corrige seulement du taux d’intérêt : 100 € dans six mois valent environ 99 € aujourd’hui.'
    return s

def c5():
    s = Atelier('La crosse qui fond', '')
    s.mat('Pose un angle vif au soleil : il s’arrondit. Le prix de l’option fait pareil.', ('chocolat en forme de crosse', lig('M-44,16 H0 L36,-22', '#6b4226', 10), 1), ('lampe chauffante', g(0, 0, ampoule(True), .9), 1), ('horloge à l’envers', horloge(32, 10, 10), 1))
    X, Y = lambda S: 50 + (S - 60) * 7, lambda v: 330 - v * 6.6
    d = lambda t: 'M' + ' L'.join(f'{X(S):.0f},{Y(BS(S, t)):.1f}' for S in range(61, 140, 2))
    s.etape('L’échéance', 'Pose le gain final', 'Au dernier jour, un angle net à 100 €.', m='V(S, T) = max(S − K ; 0)'); s.f(axes(50, 330, 560, 300, 'cours de l’action', 'valeur') + T(X(100), 352, '100 €', 15), .1); T5 = s.t + 7.4
    TT = [0]; s.libre(lambda t: f'<path d="{d(0)}" fill="none" stroke="#6b4226" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" opacity="0">{appear(t + .4)}{anim("d", [(t + .4, d(0)), (TT[0], d(0))] + [(TT[0] + (i + 1) * .5, d(q)) for i, q in enumerate((.02, .05, .1, .16, .23, .3, .37, .44, .5))])}</path>')
    s.etape('Le temps à l’envers', 'Remonte les six mois', 'L’angle s’arrondit, comme si la chaleur diffusait dedans.', m='changement de variable : t ⟼ T − t'); TT[0] = s.t + 1; s.o('l', ampoule(True, 26), 140, 90, .3); [s.o(f'h{i}', horloge(30, 12 - i * 3, 0), 330, 80, .4 + i * 1.3, None) for i in range(4)]
    s.etape('Les équations', 'Compare avec le mur', 'Prends le logarithme du cours : l’équation du prix devient celle du mur de briques.', m='∂V/∂t + ½σ²S² ∂²V/∂S² + rS ∂V/∂S − rV = 0'); s.o('f', fiche('prix de l’option\n= chaleur dans une brique', 280, 64, '#fdf0e2', 18, O_), 195, 175, .6)
    s.etape('L’agitation', 'Chauffe plus fort', 'Plus le cours est agité, plus l’angle s’arrondit : le ticket vaut plus cher.', m='σ joue le rôle de la diffusivité'); s.tr('M' + ' L'.join(f'{X(S):.0f},{Y(BS(S, .5, v=.45)):.1f}' for S in range(61, 128, 2)), R_, .5, 2.4, 700, 4); s.mot(X(116), Y(33), 'très agité', 2.6, R_, 16)
    s.note = 'Black, Scholes et Merton, 1973. L’équation de la chaleur, elle, date de Fourier.'
    return s

def c6():
    s = Atelier('La recette à deux ingrédients', '<rect width="640" height="400" fill="#f7f3ea"/>')
    s.mat('Un peu d’action, un peu d’emprunt : le mélange imite l’option.', ('bol', g(0, -15, bol()), 1), ('part d’action', pol('M0,0 L0,-34 A34,34 0 1 1 -12,32Z', V_), 1), ('emprunt', piece('−'), 1), ('table de la loi normale', feuille(80, 84, True), 1))
    s.etape('Les données', 'Prépare les ingrédients', 'Action 100 €, six mois, agitation 20 %, taux 2 %.', m='S = K = 100, T = 0,5, σ = 0,2, r = 0,02'); [s.o(f'd{i}', fiche(t, 124, 40, '#fff', 17), 85 + i * 157, 50, .3 + i * .4) for i, t in enumerate(('S = K = 100 €', '6 mois', 'σ = 20 %', 'taux 2 %'))]
    s.etape('L’action', 'Prends 55,6 % d’une action', '55,63 €. C’est la part qui suit les mouvements.', m='S₀ N(d₁), d₁ ≈ 0,141, N(d₁) ≈ 0,556'); s.o('a', rec(230, 64, V_, 6) + T(0, 8, '55,63 €', 26, '#fff'), 170, 170, .6); s.lit(470, 170, [(.6, '100 × 0,556')], 24, V_)
    s.etape('L’emprunt', 'Emprunte la moitié de 99 €', '49,50 €. Il sera remboursé dans six mois, si le ticket sert.', m='K e^(−rT) N(d₂), d₂ ≈ 0, N(d₂) = 0,5'); s.o('b', rec(204, 64, R_, 6) + T(0, 8, '− 49,50 €', 26, '#fff'), 157, 250, .6); s.lit(470, 250, [(.6, '99,0 × 0,5')], 24, R_)
    s.etape('Le prix', 'Fais la différence', 'Environ 6,12 €. Sans jamais deviner la hausse.', m='C ≈ 55,63 − 49,50 ≈ 6,12 €'); s.o('c', rec(25, 64, C_, 6), 272, 336, .6); s.o('t', fiche('prix juste : 6,12 €', 220, 54, '#efeafc', 22, C_), 420, 336, 1.4)
    s.note = 'Les banques ajustent ce mélange chaque jour, parfois chaque minute.'
    return s

def c7():
    s = Atelier('Le tremplin en élastique', '')
    s.mat('L’angle du gain final devient un tremplin tout doux. Fais glisser l’action dessus.', ('fil de fer coudé (gain final)', lig('M-44,16 H0 L36,-22', '#7d828a', 5), 1), ('élastique tendu (prix)', lig('M-44,14 C-10,12 10,4 36,-24', C_, 5), 1), ('bille', bille(O_, 13), 1))
    X, Y = lambda S: 50 + (S - 70) * 9, lambda v: 330 - v * 9
    s.etape('Le fil de fer', 'Plie-le à 100 €', 'Ce que rapporte le ticket au dernier jour.', m='max(S − 100 ; 0)'); s.f(axes(50, 330, 560, 300, '', 'prix de l’option') + T(330, 380, 'cours de l’action aujourd’hui', 15) + ''.join(T(X(S), 352, S, 15) for S in (80, 90, 100, 110, 120)), .1); s.tr(f'M{X(72)},{Y(0)} H{X(100)} L{X(128)},{Y(28)}', '#7d828a', .5, 2, 700, 5)
    s.etape('L’élastique', 'Pose l’élastique au-dessus', 'Il reste du temps, donc de l’espoir : le prix passe toujours au-dessus.', m='valeur = gain immédiat + valeur du temps'); s.tr('M' + ' L'.join(f'{X(S)},{Y(BS(S, .5)):.1f}' for S in range(72, 128)), C_, .5, 2.6, 700, 6)
    s.etape('90 et 110', 'Fais rouler la bille', 'À 90 € : 1,99 €. À 100 € : 6,12 €. À 110 € : 12,95 €.', m='C(90), C(100), C(110)'); s.o('b', bille(O_, 13), X(72), Y(BS(72, .5)) - 14, .2); s.suit('b', [(X(S), Y(BS(S, .5)) - 14) for S in range(74, 111, 2)], .6, 4.4)
    for S, t, d_ in ((90, '1,99 €', 2.4), (100, '6,12 €', 3.5), (110, '12,95 €', 4.8)): s.f(lig(f'M{X(S)},330 V{Y(BS(S, .5)):.0f}', O_, 2.5, 'stroke-dasharray="6 5"') + etiq(X(S) - 46, Y(BS(S, .5)) - 26, t, O_, 16), d_)
    s.etape('Le temps passe', 'Regarde l’élastique se plaquer', 'À trois mois, à un mois, à une semaine : il rejoint le fil de fer.', m='T − t ⟶ 0'); [s.tr('M' + ' L'.join(f'{X(S)},{Y(BS(S, t)):.1f}' for S in range(72, 128)), c, .4 + i * 1.7, 1.4, 700, 3) for i, (t, c) in enumerate(((.25, '#9b86e0'), (.083, '#b9abec'), (.02, '#d6cdf5')))]
    s.note = 'Même à 90 €, le ticket vaut presque 2 € : six mois, c’est long, tout peut arriver.'
    return s

def c8():
    s = Atelier('La route supposée plate', '<rect width="640" height="400" fill="#dcecf9"/><path d="M0,300 H640 V400 H0Z" fill="#8b9098"/>')
    s.mat('Une voiture parfaite, pour une route parfaite. Et s’il y a un trou ?', ('petite voiture', voiture(R_), 1), ('route en carton', rec(110, 16, '#8b9098', 2), 1), ('marche (le saut)', rec(40, 34, 'url(#cart)', 2, BR), 1))
    s.etape('Le modèle', 'Roule sur du plat', 'Agitation constante, jamais de saut : tout se passe comme prévu.', m='hypothèses : σ constant, pas de saut'); s.f(lig('M0,340 H640', '#fff', 4, 'stroke-dasharray="26 20"'), .1); s.o('v', voiture(R_), 50, 284, .4, e=1.4); s.va('v', 230, 284, 1.2, 4)
    s.etape('Les bosses', 'La route devient irrégulière', 'Certains jours sont calmes, d’autres très agités.', m='σ variable'); s.f(''.join(f'<path d="M{x},301 q{w/2},{-h} {w},0Z" fill="#8b9098"/>' for x, w, h in ((260, 50, 14), (320, 60, 30), (390, 50, 20))), .2); s.suit('v', [(260, 284), (285, 274), (310, 284), (350, 264), (382, 284), (415, 270), (445, 284)], 1, 3.6)
    s.etape('Le saut', 'Et là, une marche', '!2008 : des chutes que le modèle croyait impossibles. Ceux qui lui faisaient une confiance aveugle ont beaucoup perdu.', m='queues épaisses, sauts'); s.f(rec(150, 110, '#dcecf9', 0, 'none', 500, 299, relief=False) + lig('M500,300 V400', '#5b6068', 5), .2); s.ordre.remove('v'); s.ordre.append('v'); s.va('v', 500, 284, .8, .8); s.va('v', 560, 372, 1.7, .5); s.rot('v', 38, 1.7, .5)
    s.etape('La réparation', 'Garde le châssis, change les ressorts', 'Les modèles d’aujourd’hui ajoutent des sauts et une agitation variable, sur le même socle.', m='un modèle se teste, se corrige'); s.o('f', fiche('vérifier les hypothèses\navant de faire confiance', 280, 64, '#fffdf2', 19), 230, 110, .6)
    s.note = 'Un prix juste dans un monde simplifié n’est pas une promesse dans le monde réel.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
