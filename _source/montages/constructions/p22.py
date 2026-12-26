"""Projet 22, l'épaisseur d'un mur bien isolé."""
from bib import *
def coul(v): v = max(0, min(1, v)); return '#%02x%02x%02x' % tuple(round(a + (b - a) * v) for a, b in zip((74, 144, 217), (226, 74, 51)))

def c1():
    s = Atelier('L’encre dans l’eau', table())
    s.mat('Une goutte d’encre s’étale toute seule, sans qu’on remue. La chaleur fait pareil.', ('verre d’eau immobile', verre(.8, '#dff1fb'), 1), ('compte-gouttes d’encre', rec(12, 50, '#dff1fb', 4, '#7fa9c4', relief=False) + rond(11, C_, y=-32), 1), ('rangée de camarades', ''.join(g(x, 0, perso([B_, V_, O_][i]), .5) for i, x in enumerate((-30, 0, 30))), 1))
    s.etape('Le calme', 'Laisse reposer l’eau', 'Rien ne bouge… en apparence. Les molécules, elles, s’agitent sans arrêt.', p='agitation thermique'); s.f(rec(240, 230, '#e6f5fc', 4, '#7fa9c4', 60, 86, 5, False), .3)
    s.etape('La goutte', 'Dépose une goutte d’encre', 'Très foncée au centre, rien ailleurs.', m='u(x, 0) : un pic'); s.o('g', goutte(9, C_), 180, 60, .3); s.va('g', 180, 190, 1, .8); s.off('g', dt=1.9)
    import random; rd = random.Random(4); P = [(rd.gauss(0, 1), rd.gauss(0, 1)) for _ in range(70)]; T0 = s.t + 1.9
    cl = lambda v, a, b: max(a, min(b, v))
    s.libre(lambda t: ''.join(f'<circle r="5" fill="{C_}" fill-opacity=".7" opacity="0">{appear(T0)}{anim("cx", [(T0, 180), (T0 + 4.5, round(cl(180 + a * 26, 70, 290), 1)), (T0 + 12, round(cl(180 + a * 62, 70, 290), 1)), (T0 + 18, round(cl(180 + a * 95, 70, 290), 1))])}{anim("cy", [(T0, 190), (T0 + 4.5, round(cl(190 + b * 26, 96, 306), 1)), (T0 + 12, round(cl(190 + b * 62, 96, 306), 1)), (T0 + 18, round(cl(196 + b * 95, 96, 306), 1))])}</circle>' for a, b in P))
    s.etape('L’étalement', 'Attends', 'Personne ne pousse l’encre. Le hasard des chocs suffit à l’étaler.', p='diffusion : du concentré vers le dilué', m='flux ∝ −pente')
    s.etape('Le mur', 'Bousculez-vous en rangée', 'Le premier s’agite, bouscule son voisin, qui bouscule le suivant : la chaleur traverse le mur.', p='conduction')
    for i in range(6): s.o(f'p{i}', perso(coul(1 - i / 5)), 350 + i * 50, 240, .3 + i * .15, e=.8); s.suit(f'p{i}', [(350 + i * 50 + (6 if k_ % 2 else -4), 240) for k_ in range(10)] + [(350 + i * 50, 240)], 1.4 + i * .5, 2)
    s.note = 'Le vide n’a pas de molécules : voilà pourquoi une bouteille thermos isole si bien.'
    return s

def c2():
    s = Atelier('La nappe qu’on lisse', '')
    s.mat('Les bosses descendent, les creux remontent. Toute l’équation est là.', ('ruban souple', lig('M-46,0 Q-30,-30 -14,0 T18,0 T46,0', O_, 6), 1), ('punaises aux bords', punaise(), 2), ('flèches rouges et bleues', vec(-14, -20, -14, 20, R_, 5) + vec(14, 20, 14, -20, B_, 5), 6))
    X = lambda x: 40 + x * 5.6; f0 = lambda x, t: 60 * math.sin(math.pi * x / 100) * math.exp(-.35 * t) + 70 * math.sin(3 * math.pi * x / 100) * math.exp(-3.15 * t * .35)
    d = lambda t: 'M' + ' L'.join(f'{X(x):.0f},{230-f0(x, t):.1f}' for x in range(0, 101, 2))
    s.etape('Le ruban', 'Pose un ruban plein de bosses', 'La hauteur, c’est la température à chaque endroit du mur.', m='u(x, t) : hauteur au point x, à l’instant t'); s.f(lig('M40,230 H600', '#c9ccd6', 2) + T(66, 252, 'dedans', 14) + T(574, 252, 'dehors', 14), .1)
    TT = [s.t + .4]; s.libre(lambda t: f'<path d="{d(0)}" fill="none" stroke="{O_}" stroke-width="8" stroke-linecap="round" opacity="0">{appear(t + .4)}{anim("d", [(TT[0], d(0)), (TT[1], d(0))] + [(TT[1] + i * .6, d(i * .22)) for i in range(1, 22)])}</path>'); s.o('a', punaise(), 40, 230, 1); s.o('b', punaise(), 600, 230, 1.2)
    s.etape('La courbure', 'Repère bosses et creux', 'Bosse : plus chaud que la moyenne des voisins. Creux : plus froid.', m='∂²u/∂x² < 0 sur une bosse, > 0 dans un creux')
    s.f(etiq(X(17), 88, 'bosse', R_, 17) + etiq(X(50), 288, 'creux', B_, 17) + etiq(X(83), 88, 'bosse', R_, 17), .5, 6.8); s.f(vec(X(17), 100, X(17), 122, R_, 6) + vec(X(83), 100, X(83), 122, R_, 6) + vec(X(50), 268, X(50), 246, B_, 6), 1.8, 6.8)
    TT.append(s.t + 7)
    s.etape('Le lissage', 'Laisse faire le temps', 'Les bosses descendent, les creux remontent. Les petits plis partent en premier.', m='∂u/∂t = α ∂²u/∂x²')
    s.etape('Le calme', 'Attends encore', 'Il ne reste qu’une seule bosse, large et douce, qui s’aplatit lentement.', m='u ⟶ équilibre')
    s.note = 'α, la diffusivité, dit si le matériau lisse vite (métal) ou lentement (bois).'
    return s

def c3():
    s = Atelier('La corde aux trois vagues', '<rect width="640" height="400" fill="#f3f0fa"/>')
    s.mat('Un profil compliqué se fabrique avec trois cordes toutes simples.', ('corde à sauter', ficelle(), 3), ('camarade', g(0, -5, perso(B_), .8), 2), ('papier calque', rec(70, 50, '#e8eef6', 2, '#a5b4c8', relief=False, op=.7), 3))
    X = lambda x: 60 + x * 5.2; C3 = [50, 24, 16]; K = [B_, V_, O_]; w = lambda k_, y, a=1: 'M' + ' L'.join(f'{X(x):.0f},{y-a*math.sin(k_*math.pi*x/100):.1f}' for x in range(0, 101, 2)); tot = lambda y: 'M' + ' L'.join(f'{X(x):.0f},{y-sum(c*math.sin((i+1)*math.pi*x/100) for i, c in enumerate(C3)):.1f}' for x in range(0, 101, 2))
    s.etape('Le profil', 'Dessine la température du mur', 'Une forme bizarre, impossible à prévoir d’un coup.', m='u(x, 0)'); s.f(lig('M60,96 H580', '#c9ccd6', 2), .1); s.tr(tot(96), C_, .4, 2.6, 800, 6)
    s.etape('Les vagues', 'Retrouve les trois cordes', 'Une bosse, puis deux, puis trois. Chacune tient bien aux deux bouts.', m='sin(πx/L), sin(2πx/L), sin(3πx/L)')
    for i, k_ in enumerate((1, 2, 3)): s.f(lig(f'M60,{190+i*66} H580', '#c9ccd6', 1.5), .1); s.tr(w(k_, 190 + i * 66, C3[i]), K[i], .4 + i * 1.6, 1.4, 800, 5)
    s.etape('L’addition', 'Vérifie en empilant', '50 de la première, 24 de la deuxième, 16 de la troisième.', m='u(x, 0) = Σ cₖ sin(kπx/L)'); s.f(''.join(T(606, 196 + i * 66, c, 18, K[i]) for i, c in enumerate(C3)), .5); s.tr(tot(96), '#f2c230', 1.6, 2.6, 800, 3)
    s.etape('L’indépendance', 'Agite une seule corde', 'Les autres ne la sentent pas. Au lieu d’un gros problème mêlé, trois petits, séparés.', m='chaque mode évolue seul'); s.libre(lambda t: f'<g opacity="0">{appear(t + .4)}<path fill="none" stroke="{V_}" stroke-width="5" opacity=".5"><animate attributeName="d" values="{w(2, 256, 24)};{w(2, 256, -24)};{w(2, 256, 24)}" dur="1.2s" repeatCount="indefinite"/></path></g>')
    s.note = 'Joseph Fourier a inventé cette idée en 1807… justement pour étudier la chaleur.'
    return s

def c4():
    s = Atelier('Trois glaçons, trois vitesses', table())
    s.mat('Plus la vague est serrée, plus elle fond vite. Quatre fois, neuf fois plus vite.', ('gros glaçon', glacon(40), 1), ('glaçon moyen', glacon(28), 1), ('petit glaçon', glacon(18), 1), ('minuteur', chrono(), 1))
    X = [130, 320, 510]; K = [1, 4, 9]; Cc = [B_, V_, O_]; h = 170
    s.etape('Le départ', 'Trois barres de même hauteur', 'Vague 1, vague 2, vague 3.', m='cₖ(0)')
    TT = s.t + 7.6; s.libre(lambda t: ''.join(f'<rect x="{x-40}" width="80" rx="5" fill="{Cc[i]}" fill-opacity=".85" stroke="#0004" y="{316-h}" height="{h}" opacity="0">{appear(t + .3 + i * .5)}{anim("y", [(T1 + q * .5, round(316 - h * math.exp(-K[i] * q * .055), 1)) for q in range(29)])}{anim("height", [(T1 + q * .5, round(h * math.exp(-K[i] * q * .055), 1)) for q in range(29)])}</rect>' for i, x in enumerate(X))); s.f(''.join(T(x, 348, f'vague {i+1}', 18, Cc[i]) + g(x, 100, courbe(lambda z, i=i: math.sin((i + 1) * math.pi * z), 0, 1, -40, 0, 80, 16, 40, Cc[i], 3)) for i, x in enumerate(X)), .4)
    s.etape('Le chronomètre', 'Laisse passer un peu de temps', 'La troisième a presque disparu !', m='e^(−k² k₁ t)'); T1 = s.t + .5; s.o('c', chrono('', 32), 590, 50, .2)
    s.etape('Les vitesses', 'Compare', 'La vague 2 meurt 4 fois plus vite que la première. La vague 3, 9 fois plus vite.', m='1, 4, 9 : des carrés'); s.f(''.join(T(x, 376, f'vitesse × {k_}', 17, Cc[i]) for i, (x, k_) in enumerate(zip(X, K))), .5)
    s.etape('Il en reste une', 'Attends encore', 'Bientôt, le mur ne garde que la vague 1. Elle seule décide du temps d’attente.', m='u ≈ c₁(t) sin(πx/L)'); s.f(rond(0, 'none', 'none') + f'<rect x="80" y="70" width="100" height="250" rx="10" fill="none" stroke="{C_}" stroke-width="4" stroke-dasharray="9 7"/>', .6)
    s.note = 'Même loi que la radioactivité : chaque durée égale enlève la même proportion.'
    return s

def c5():
    s = Atelier('La brique et le chronomètre', '')
    s.mat('Une face au chaud, un thermomètre de l’autre côté. Combien de temps avant qu’il bouge vraiment ?', ('brique de 20 cm', rec(84, 46, '#b5533c', 3), 1), ('lampe chauffante', g(0, 0, ampoule(True), .9), 1), ('thermomètre', g(0, 40, thermo(.3, 100), .8), 1), ('chronomètre', chrono(), 1))
    s.etape('Le mur', 'Dresse un mur de 20 cm', 'Vu en coupe.', m='L = 0,2 m', p='α de la brique ≈ 10⁻⁶ m²/s'); s.o('m', rec(200, 250, '#b5533c', 3) + ''.join(lig(f'M-100,{-125+i*50} h200', '#e6c9bd', 3) for i in range(1, 5)), 300, 165, .3); s.f(vec(300, 320, 204, 320, C_, 4) + vec(300, 320, 396, 320, C_, 4) + T(300, 346, '20 cm', 18, C_), 1)
    s.etape('La chaleur', 'Chauffe la face gauche', 'La couleur avance lentement dans la brique.', p='conduction'); s.o('l', ampoule(True, 26), 110, 160, .3)
    s.libre(lambda t: ''.join(f'<rect x="{200+i*20}" y="40" width="20" height="250" fill="#ff8a3c" opacity="0">{anim("opacity", [(t + .8 + i * .55, 0), (t + 2.6 + i * .9, round(.75 - i * .055, 2))])}</rect>' for i in range(10)))
    niv = [(s.t, .18), (s.t + 6, .22), (s.t + 13, .55), (s.t + 20, .62)]; s.libre(lambda t: f'<g opacity="0">{appear(t + .3)}{g(440, 280, thermo(0, 200) + mercure(niv, 200))}</g>')
    s.etape('Le calcul', 'Calcule sans attendre', '0,2 au carré, divisé par π² et par un millionième : 4 053 secondes.', m='τ = L² ÷ (α π²) ≈ 0,04 ÷ (10⁻⁶ × 9,87)'); s.lit(550, 110, [(.4, 'L² = 0,04'), (2, 'α π² = 0,00000987'), (3.8, 'τ = 4 053 s')], 16, C_)
    s.etape('La réponse', 'Lis l’heure', 'Environ 1 h 08. Une vague de froid dehors met plus d’une heure à se faire sentir.', m='4 053 s ≈ 68 min'); s.o('h', horloge(50, 1, 8), 550, 210, .5); s.mot(550, 290, '1 h 08', 1, V_, 22)
    s.note = 'Avec de la laine de verre, le calcul change : elle isole surtout parce qu’elle laisse passer très peu de chaleur.'
    return s

def c6():
    s = Atelier('Le tapis de carreaux', bois())
    s.mat('Double le côté d’un carré : il ne faut pas deux, mais quatre fois plus de carreaux.', ('carreau', rec(34, 34, O_, 2), 5), ('brique', rec(84, 46, '#b5533c', 3), 2), ('sablier', pol('M-24,-36 H24 L4,0 L24,36 H-24 L-4,0Z', '#dff1fb', '#8a5d12', 3), 5))
    u = 78
    s.etape('Un mur', 'Un carreau pour 20 cm', 'Côté 1, aire 1. Temps : 1 h 08.', m='τ = 4 053 s'); s.o('a', rec(u, u, O_, 3), 120, 230, .3); s.f(T(120, 296, '20 cm', 17), .8); s.mot(120, 150, '1 h 08', 1.4, C_)
    s.etape('Le double', 'Double l’épaisseur', '40 cm de mur. On pourrait croire que le temps double.', m='L × 2'); s.f(rec(2 * u, 8, C_, 2, x=300, y=304) + T(300 + u, 332, '40 cm', 17), .5); s.o('b0', rec(u, u, O_, 3), 300 + u / 2, 260, .8); s.o('b1', rec(u, u, O_, 3), 300 + 1.5 * u, 260, 1.4)
    s.etape('Le carré', 'Complète le carré', 'Il en faut quatre ! Le temps est multiplié par 4 : 4 h 30.', m='2² = 4 ⟹ τ ≈ 16 200 s'); s.o('b2', rec(u, u, O_, 3), 300 + u / 2, 260 - u, .5); s.o('b3', rec(u, u, O_, 3), 300 + 1.5 * u, 260 - u, 1.1); s.mot(300 + u, 118, '4 × 1 h 08, environ 4 h 30', 2, C_)
    s.etape('Le triple', 'Et trois fois plus épais ?', 'Neuf carreaux : plus de dix heures. La chaleur du jour n’arrive que la nuit, quand on en a besoin.', m='τ ∝ L²'); s.f(''.join(rec(24, 24, V_, 2, x=520 + i * 26, y=60 + j * 26) for i in range(3) for j in range(3)) + T(558, 158, '10 h', 18, V_), .6)
    s.note = 'Voilà pourquoi les vieilles maisons aux murs épais restent fraîches en été.'
    return s

def c7():
    s = Atelier('La foule qui titube', '<rect width="640" height="400" fill="#f7faf1"/>')
    s.mat('Chacun avance au hasard, à pile ou face. Personne ne décide, et pourtant une forme apparaît.', ('camarade', g(0, -5, perso(B_), .8), 40), ('pièce', piece('P'), 40), ('craie (lignes au sol)', rec(60, 14, W_, 5), 1))
    import random; rd = random.Random(21); n = 40; W = []
    for i in range(n):
        x, L = 0, [0]
        for _ in range(16): x += rd.choice((-1, 1)); L.append(x)
        W.append(L)
    X = lambda v: 320 + v * 19; vus = [{}, {}]
    s.etape('Le départ', 'Tout le monde sur la ligne', 'Quarante personnes au même endroit.', m='x = 0 pour tous'); s.f(''.join(lig(f'M{X(v)},30 V330', '#d5dfc5' if v else C_, 2 if v else 5) for v in range(-14, 15, 2)), .1)
    for i in range(n): s.o(f'p{i}', rond(5.5, [B_, O_, V_, C_, R_][i % 5], '#fff'), 320, 40 + i * 7, .3 + i * .03, None)
    s.etape('Quelques pas', 'Pile à droite, face à gauche', 'Suis une seule personne : trajet absurde, imprévisible.', m='pas de ±1 au hasard')
    for i in range(n): s.suit(f'p{i}', [(X(v), 40 + i * 7) for v in W[i][1:8]], .4, 5.6)
    s.etape('La foule', 'Continue, et regarde l’ensemble', 'La foule s’étale en douceur, comme l’encre.', m='écart moyen ∝ √t')
    for i in range(n): s.suit(f'p{i}', [(X(v), 40 + i * 7) for v in W[i][8:]], .3, 5.8)
    s.etape('La cloche', 'Tasse tout le monde vers le bas', 'Des milliards de hasards donnent une loi parfaitement régulière : l’équation de la chaleur.', m='micro (hasard) ⟶ macro (loi)')
    cnt = {}
    for i in range(n): v = W[i][16]; cnt[v] = cnt.get(v, 0) + 1; s.va(f'p{i}', X(v), 336 - cnt[v] * 12, .4 + i * .04, 1.2)
    s.f(f'<path d="M' + ' L'.join(f'{X(v/2):.0f},{334-n*2*12*math.exp(-(v/2)**2/32)/math.sqrt(32*math.pi):.0f}' for v in range(-28, 29)) + f'" fill="none" stroke="{C_}" stroke-width="5"/>', 3.6)
    s.note = 'Dans un gramme d’air, il y a environ vingt mille milliards de milliards de molécules.'
    return s

def c8():
    s = Atelier('La course des parfums', '')
    s.mat('Encre, parfum, chaleur, sucre : une seule équation, quatre cuisines.', ('sucre au fond du café', gobelet('#7a4a2a', 60, 60), 1), ('parfum', rec(30, 40, ROSE, 6, y=-10) + rec(14, 10, J_, 2, y=-36), 1), ('cuillère chaude', rec(70, 7, G_, 3) + '<ellipse cx="38" rx="13" ry="9" fill="#c5c9ce" stroke="#555"/>', 1), ('patch de médicament', rec(60, 34, '#f0c9a0', 8), 1))
    P = [('chaleur dans le métal', R_, 'α ≈ 10⁻⁴', 250), ('parfum dans l’air', ROSE, '≈ 10⁻⁵', 170), ('chaleur dans la brique', O_, '≈ 10⁻⁶', 90), ('sucre dans l’eau', '#7a4a2a', '≈ 5 × 10⁻¹⁰', 7)]
    N = ['La chaleur', 'Le parfum', 'La brique', 'Le sucre']; Tx = ['Une cuillère en métal chauffe jusqu’au manche en une minute.', 'Il traverse la pièce, surtout si l’air bouge un peu.', 'Une heure pour 20 centimètres : tu connais.', 'Des semaines pour monter seul dans la tasse ! Voilà pourquoi on remue.']
    Ti = ['Piste 1 : le métal', 'Piste 2 : l’air', 'Piste 3 : la brique', 'Piste 4 : l’eau']; Ma = ['∂u/∂t = α ∂²u/∂x², u = température', 'u = quantité de parfum', 'α change, l’équation non', 'u = quantité de sucre']
    for i, (n, c, a, l) in enumerate(P):
        s.etape(N[i], Ti[i], Tx[i], m=Ma[i], p='diffusivité ' + a + ' m²/s'); y = 50 + i * 90
        s.f(rec(560, 44, '#f4f5f9', 6, '#c9ccd6', 40, y, relief=False) + T(50, y - 8, n, 16, c, a='start'), .2)
        s.libre(lambda t, y=y, c=c, l=l: f'<rect x="42" y="{y+2}" height="40" rx="5" fill="{c}" fill-opacity=".75" width="0">{anim("width", [(t + .8, 0)] + [(t + .8 + q * .5, round(l * 2.1 * math.sqrt(q / 10), 1)) for q in range(1, 11)])}</rect>'); s.f(T(590, y + 28, a, 16, a='end'), 1.6)
    s.note = 'Toutes avancent en racine carrée du temps : très vite au début, puis de plus en plus lentement.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
