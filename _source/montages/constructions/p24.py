"""Projet 24, tirer à pile ou face avec un qubit."""
from bib import *
violet = '<rect width="640" height="400" fill="#f3f0fa"/>'
def cadre_v(cx, cy, r): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="#c9ccd6" stroke-width="2"/>' + vec(cx - r - 14, cy, cx + r + 26, cy, B_, 3) + vec(cx, cy + r + 14, cx, cy - r - 26, O_, 3) + T(cx + r + 44, cy + 7, '|0⟩', 20, B_) + T(cx, cy - r - 34, '|1⟩', 20, O_)
fl = lambda r, col=C_: vec(0, 0, r, 0, col, 7)

def c1():
    s = Atelier('L’interrupteur et la toupie', table())
    s.mat('Un interrupteur est en haut ou en bas. Une pièce qui tourne n’est ni pile ni face.', ('interrupteur', inter(True), 1), ('pièce', piece('P'), 1), ('main (la mesure)', main_(), 1))
    s.etape('Le bit', 'Bascule l’interrupteur', '0 ou 1. Jamais entre les deux.', m='bit ∈ {0, 1}'); s.o('i', rec(110, 60, '#fff', 8, '#8b9098', relief=False), 150, 270, .2); s.o('l', rec(16, 60, R_, 5, y=-60), 150, 262, .5, r=-28); [s.rot('l', a, 1.5 + i * 1.2, .3) for i, a in enumerate((28, -28, 28, -28))]; s.lit(150, 350, [(.5, '0'), (1.6, '1'), (2.8, '0'), (4, '1'), (5.2, '0')], 26, C_)
    s.etape('Le qubit', 'Fais tourner une pièce', 'Pendant qu’elle tourne, elle n’est ni pile, ni face.', m='|ψ⟩ = α|0⟩ + β|1⟩'); s.o('p', '', 0, 0, .3); t0 = s.t; T3 = [0]
    s.libre(lambda t: f'<g transform="translate(460 230)" opacity="0">{appear(t0 + .4, T3[0] + 1)}<g><animateTransform attributeName="transform" type="scale" values="1 1;.06 1;1 1" dur=".5s" repeatCount="indefinite"/>{piece("", 54)}</g></g>'); s.f(T(460, 350, '0 et 1 mêlés', 19, C_), 1, 7.6)
    s.etape('La main', 'Plaque-la sur la table', 'Elle choisit d’un coup : pile, donc 0.', m='mesure : un seul résultat'); T3[0] = s.t; s.o('m', main_(), 560, 130, .2, e=1.6); s.va('m', 470, 210, .6, .5); s.o('q', piece('0', 54), 460, 240, 1.1, None); s.va('m', 560, 120, 1.8, .8)
    s.etape('La différence', 'Attention à l’image', 'Une vraie pièce suit une trajectoire qu’on pourrait calculer. Le qubit, non : son mélange est réel, pas une ignorance.', p='superposition ≠ hasard caché'); s.o('f', fiche('pièce : on ne sait pas\nqubit : ce n’est pas décidé', 260, 60, '#efeafc', 18, C_), 320, 60, .6)
    s.note = 'Les expériences d’Alain Aspect, prix Nobel 2022, montrent qu’aucun réglage caché dans la particule n’explique ces tirages.'
    return s

def c2():
    s = Atelier('L’aiguille de longueur 1', violet)
    s.mat('Une aiguille d’un décimètre. Ses deux ombres au carré font toujours 1.', ('aiguille d’un décimètre', brochette(90), 1), ('équerre', equerre(), 1), ('carrés de papier', rec(40, 40, B_, 2, x=-44) + rec(26, 26, O_, 2, x=14), 2))
    cx, cy, r = 200, 250, 150; a = math.radians(35); c, z = math.cos(a), math.sin(a)
    s.etape('Les axes', 'Trace deux axes', 'Vers la droite, « 0 ». Vers le haut, « 1 ».', m='base |0⟩, |1⟩'); s.f(f'<path d="M{cx},{cy} H{cx+r} A{r},{r} 0 0 0 {cx},{cy-r}Z" fill="#fff" stroke="#c9ccd6" stroke-width="2"/>' + vec(cx, cy, cx + r + 30, cy, B_, 4) + vec(cx, cy, cx, cy - r - 30, O_, 4) + T(cx + r + 48, cy + 7, '|0⟩', 20, B_) + T(cx, cy - r - 40, '|1⟩', 20, O_), .3)
    s.etape('L’aiguille', 'Pose-la en biais', 'Beaucoup de 0, un peu de 1.', m='|ψ⟩ = 0,82|0⟩ + 0,57|1⟩'); s.o('v', fl(r), cx, cy, .4, None, r=0); s.rot('v', -35, .9, 1.6)
    s.etape('Les ombres', 'Projette sur les deux axes', 'α = 0,82 et β = 0,57. Additionnées, elles font plus que 1. Ce n’est pas la bonne règle.', m='α = cos 35°, β = sin 35°'); s.f(lig(f'M{cx+r*c:.0f},{cy-r*z:.0f} V{cy} M{cx+r*c:.0f},{cy-r*z:.0f} H{cx}', '#8b9098', 2.5, 'stroke-dasharray="7 5"') + lig(f'M{cx},{cy} H{cx+r*c:.0f}', B_, 9) + lig(f'M{cx},{cy} V{cy-r*z:.0f}', O_, 9) + T(cx + r * c / 2, cy + 28, 'α = 0,82', 17, B_) + T(cx - 48, cy - r * z / 2, 'β = 0,57', 17, O_), .5)
    s.etape('Les carrés', 'Construis un carré sur chaque ombre', '0,67 + 0,33 = 1. C’est Pythagore !', m='|α|² + |β|² = 1'); u = 120; s.o('a', rec(u * c, u * c, B_, 2, relief=False) + T(0, 7, '0,67', 20, '#fff'), 480, 110, .4); s.f(T(480, 188, '+', 28), 1.2); s.o('b', rec(u * z, u * z, O_, 2, relief=False) + T(0, 7, '0,33', 20, '#fff'), 480, 236, 1.4); s.mot(480, 310, '= 1', 2.4, V_, 26)
    s.note = 'Avec les nombres complexes, l’aiguille vit sur une sphère entière : la sphère de Bloch.'
    return s

def c3():
    s = Atelier('Le toit à 45 degrés', '')
    s.mat('Une goutte tombe pile sur l’arête d’un toit. Droite ou gauche ?', ('feuille pliée en toit', pol('M-44,24 L0,-24 L44,24Z', '#e6b89c'), 1), ('compte-gouttes', rec(12, 50, '#dff1fb', 4, '#7fa9c4', relief=False) + rond(11, B_, y=-32), 1), ('gobelet', gobelet('#cfe9f8'), 2))
    s.etape('Le toit', 'Plie une feuille à 45°', 'Les deux pentes sont parfaitement identiques.', m='α = β = 1/√2 ≈ 0,707'); s.f(pol('M200,250 L320,130 L440,250Z', '#e6b89c', '#8a5030', 3), .3); s.f(T(320, 226, '45°', 20, '#8a5030'), .8); s.o('g', gobelet('#cfe9f8', 90, 90), 150, 320, 1); s.o('d', gobelet('#cfe9f8', 90, 90), 490, 320, 1.3); s.f(T(150, 392, '0', 20, B_) + T(490, 392, '1', 20, O_), 1.6)
    s.etape('Une goutte', 'Laisse tomber', 'À gauche. Aucune raison, aucun moyen de le savoir avant.', m='P(0) = (1/√2)² = 1/2')
    def gt(k_, cote, dt): s.o(k_, goutte(8, '#2d7fd6'), 320, 40, dt, None); s.suit(k_, [(320, 80), (320, 120), (320 + cote * 70, 190), (320 + cote * 125, 246), (320 + cote * 168, 300)], dt + .1, 1.2); s.off(k_, dt=dt + 1.3)
    gt('u', -1, .5); s.lit(150, 160, [(1.8, '1')], 34, B_)
    s.etape('Vingt gouttes', 'Continue', 'Le compte s’équilibre peu à peu.', m='fréquence ⟶ 1/2', d=8); S = [1, -1, 1, 1, -1, 1, -1, -1, 1, -1, 1, -1, -1, 1, 1, -1, 1, -1, 1]; n = [1, 0]; La, Lb = [], []
    for i, c in enumerate(S): gt(f'g{i}', c, .2 + i * .32); n[c > 0] += 1; (Lb if c > 0 else La).append((1.4 + i * .32, str(n[c > 0])))
    s.f(rec(70, 44, '#fff', 0, 'none', 115, 136, relief=False), La[0][0] - .01); s.lit(150, 160, La, 34, B_); s.lit(490, 160, Lb, 34, O_)
    s.etape('La nature', 'Où est la cause ?', 'Pour la goutte : un courant d’air. Pour le qubit : aucune cause cachée. La nature tire au sort.', p='règle de Born'); s.o('f', fiche('50 % et 50 %', 190, 50, '#efeafc', 22, C_), 320, 320, .5)
    s.note = '1/√2 vient de Pythagore : la diagonale d’un carré de côté 1 mesure √2.'
    return s

def c4():
    s = Atelier('La roue truquée', violet)
    s.mat('Tourne l’aiguille, et la roue de loterie change de parts.', ('roue en carton', rond(38, '#cfe1f8', B_) + pol('M0,0 L0,-38 A38,38 0 0 1 38,0Z', O_), 1), ('aiguille', aiguille(34), 1), ('rapporteur', g(0, 14, rapporteur(), .5), 1))
    cx, cy, r = 150, 260, 130
    s.etape('L’équilibre', 'Pars de 45°', 'Deux parts égales.', m='cos² 45° = 1/2'); s.f(f'<path d="M{cx},{cy} H{cx+r} A{r},{r} 0 0 0 {cx},{cy-r}Z" fill="#fff" stroke="#c9ccd6" stroke-width="2"/>' + vec(cx, cy, cx + r + 24, cy, B_, 3) + vec(cx, cy, cx, cy - r - 24, O_, 3) + T(cx + r + 42, cy + 7, '|0⟩', 18, B_) + T(cx, cy - r - 32, '|1⟩', 18, O_), .2); s.o('v', fl(r), cx, cy, .5, None, r=-45)
    def roue_(p): a = 2 * math.pi * p; return rond(95, O_, '#fff', w=3) + pol(f'M0,0 L0,-95 A95,95 0 {int(p>.5)} 1 {95*math.sin(a):.1f},{-95*math.cos(a):.1f}Z', B_, '#fff', 3) + T(46, 24, f'{p*100:.0f} %', 20, '#fff') + T(-50, -24 if p > .6 else 24, f'{100-p*100:.0f} %', 20 if p < .6 else 17, '#fff')
    s.o('r1', roue_(.5), 460, 190, 1); s.o('a', pol('M-11,-120 H11 L0,-92Z', ENC), 460, 190, 1.4)
    s.etape('La triche', 'Baisse l’aiguille à 30°', 'Plus proche de « 0 » : sa part grandit.', m='α = √3/2 et β = 1/2'); s.rot('v', -30, .5, 1.4); s.off('r1', dt=1.6); s.o('r2', roue_(.75), 460, 190, 1.6, None); s.ordre.remove('a'); s.ordre.append('a')
    s.etape('Le tirage', 'Lance la roue', 'Trois fois sur quatre, elle s’arrête sur 0.', m='P(0) = 3/4, P(1) = 1/4'); s.rot('r2', 360 * 4 + 200, .4, 4.6); s.mot(460, 330, 'résultat : 0', 5.2, B_, 20)
    s.etape('La règle', 'Vérifie le total', '3/4 + 1/4 = 1. L’aiguille garde la longueur 1, donc la roue est toujours pleine.', m='|√3/2|² + |1/2|² = 1'); s.o('f', fiche('75 % + 25 % = 100 %', 220, 46, '#e9f7ee', 19, V_), 460, 368, .5)
    s.note = 'En faisant tourner un qubit d’un angle précis, on règle vraiment ses probabilités.'
    return s

def c5():
    s = Atelier('L’œuf cassé', table())
    s.mat('Avant : entier, tout est possible. Après : cassé, et pour toujours.', ('œuf', '<ellipse rx="24" ry="31" fill="#fbead2" stroke="#b08a5a" stroke-width="2"/>', 3), ('assiette', '<ellipse rx="46" ry="14" fill="#fff" stroke="#9aa0a8" stroke-width="2"/>', 3))
    oe = '<ellipse rx="44" ry="57" fill="#fbead2" stroke="#b08a5a" stroke-width="2.5"/><ellipse cx="-14" cy="-20" rx="10" ry="16" fill="#fff" opacity=".6"/>'; pl = '<ellipse rx="86" ry="22" fill="#fff" stroke="#9aa0a8" stroke-width="2.5"/>'; cas = '<ellipse rx="56" ry="13" fill="#fdfdf4" stroke="#d9d5c0"/><ellipse cy="-5" rx="22" ry="11" fill="#f5b52e"/>'
    s.etape('Avant', 'Pose l’œuf', 'Il contient les deux possibilités.', m='|ψ⟩ = (|0⟩ + |1⟩)/√2'); s.o('p1', pl, 120, 300, .2); s.o('o1', oe, 120, 240, .6)
    s.etape('La mesure', 'Casse-le', 'Tu lis 0. L’œuf n’existe plus : il ne reste que ce résultat.', m='mesure = 0 ⟹ |ψ⟩ devient |0⟩'); s.off('o1', dt=1); s.o('c1', cas, 120, 296, 1, None); s.mot(120, 210, '0', 1.6, B_, 34)
    s.etape('Relire', 'Regarde encore, et encore', '0, 0, 0… Toujours 0. Regarder deux fois n’apprend rien de plus.', m='P(0) = 1 maintenant'); [s.mot(120 + 0, 170 - i * 40, '0', .5 + i * 1.2, B_, 26) for i in range(3)]
    s.etape('Recommencer', 'Prends un œuf neuf', 'Impossible de recoller. Pour un nouveau tirage, on prépare un nouveau qubit.', p='réduction de l’état'); s.o('p2', pl, 330, 300, .3); s.o('o2', oe, 330, 240, .6); s.o('p3', pl, 530, 300, 1); s.o('o3', oe, 530, 240, 1.3); s.off('o2', dt=3); s.o('c2', cas, 330, 296, 3, None); s.mot(330, 210, '1', 3.4, O_, 34); s.off('o3', dt=4.6); s.o('c3', cas, 530, 296, 4.6, None); s.mot(530, 210, '0', 5, B_, 34)
    s.note = 'C’est aussi pourquoi un espion quantique se trahit : regarder abîme le message.'
    return s

def c6():
    s = Atelier('Le tampon qui étire', violet)
    s.mat('Une matrice déforme toutes les flèches, sauf quelques-unes qu’elle ne fait qu’étirer.', ('flèche en carton', vec(-34, 0, 34, 0, C_, 7), 8), ('miroir', miroir(), 1), ('papier quadrillé', feuille(80, 84, True), 1))
    cx, cy, r = 200, 200, 120
    s.etape('Les flèches', 'Pose huit flèches en étoile', 'Toutes de longueur 1.', m='vecteurs unitaires'); s.f(f'<circle cx="{cx}" cy="{cy}" r="{r+20}" fill="#fff" stroke="#c9ccd6"/>' + lig(f'M{cx-150},{cy} H{cx+150} M{cx},{cy-150} V{cy+150}', '#c9ccd6', 2), .1)
    A = [0, 45, 90, 135, 180, 225, 270, 315]
    for i, a in enumerate(A): s.o(f'f{i}', vec(0, 0, r, 0, [B_, C_, O_, C_][i % 4], 5), cx, cy, .3 + i * .25, None, r=-a)
    s.etape('Le miroir', 'Applique la matrice Z', 'Elle garde l’horizontale et retourne la verticale.', m='Z = [[1, 0], [0, −1]]'); s.f(lig(f'M{cx-160},{cy} H{cx+160}', '#8cc4e2', 6), .3)
    for i, a in enumerate(A): s.rot(f'f{i}', a - (360 if a > 180 else 0) if a not in (0, 180) else -a, 1, 2.4)
    s.etape('Les spéciales', 'Cherche celles qui n’ont pas tourné', 'L’horizontale : intacte, fois +1. La verticale : retournée, fois −1.', m='valeurs propres : +1 et −1'); s.f(etiq(420, 150, '× (+1)', B_, 22) + etiq(420, 210, '× (−1)', O_, 22), .6); [s.off(f'f{i}', dt=.6, a=.15) for i in (1, 3, 5, 7)]
    s.etape('L’appareil', 'Lis le cadran', 'L’appareil n’affiche que ces deux nombres. Jamais 0,3, jamais un nombre imaginaire.', m='opérateur auto-adjoint ⟹ valeurs propres réelles'); s.o('c', rec(150, 90, N_, 8) + rec(130, 60, '#b9d6bd', 4, y=-36, relief=False), 520, 310, .4); s.lit(520, 316, [(.8, '+1'), (2, '−1'), (3.2, '+1'), (4.4, '+1'), (5.6, '−1')], 34, ENC)
    s.note = 'Changer d’appareil, c’est changer de matrice : on mesure alors une autre grandeur.'
    return s

def c7():
    s = Atelier('Le classeur à tiroirs', '')
    s.mat('N’importe quel état se range dans quelques tiroirs. Chaque tiroir porte un résultat.', ('commode à tiroirs', ''.join(rec(80, 22, 'url(#bois)', 2, '#9a7338', y=-36 + i * 25, relief=False) + rond(3, '#5c421a', 'none', 0, -25 + i * 25) for i in range(3)), 1), ('bandes de papier', rec(80, 12, C_, 2, y=-16) + rec(50, 12, V_, 2, y=2) + rec(30, 12, O_, 2, y=20), 3), ('son à trois notes (chapitre 20)', note_(), 3))
    ck = [(.7, C_, '−1'), (.6, V_, '0'), (.39, O_, '+1')]
    s.etape('L’état', 'Prends une flèche quelconque', 'Dans un espace à trois directions.', m='|ψ⟩'); s.f(vec(90, 300, 240, 300, C_, 4) + vec(90, 300, 90, 130, V_, 4) + vec(90, 300, 30, 360, O_, 4), .2); s.f(vec(90, 300, 170, 180, ENC, 8), 1.2)
    s.etape('Les tiroirs', 'Nomme trois directions propres', 'Le théorème spectral promet qu’elles existent et qu’elles sont à angle droit.', m='base orthonormée |v₁⟩, |v₂⟩, |v₃⟩')
    for i, (c, col, l) in enumerate(ck): s.o(f't{i}', rec(300, 74, 'url(#bois)', 5, '#9a7338', relief=False) + rec(56, 34, '#fff', 3, '#8a5d12', x=-138, y=-17, relief=False) + T(-110, 7, l, 19, col), 450, 80 + i * 100, .3 + i * .5)
    s.etape('Le rangement', 'Range chaque composante', '0,7, puis 0,6, puis 0,39.', m='|ψ⟩ = Σ cₖ |vₖ⟩')
    for i, (c, col, l) in enumerate(ck): s.o(f'b{i}', rec(200 * c, 22, col, 3, x=0) + T(200 * c + 24, 7, str(c).replace('.', ','), 16, ENC), 390, 72 + i * 100, .4 + i * .9, (-240, 60))
    s.etape('Les chances', 'Mets au carré', '49 %, 36 % et 15 %. Le total fait 100 %.', m='P(λₖ) = |cₖ|²')
    for i, (c, col, l) in enumerate(ck): s.f(T(500, 108 + i * 100, f'{c*c*100:.0f} % de chances', 17, ENC), .5 + i * .8)
    s.note = 'Exactement comme un son rangé par fréquences : même théorème.'
    return s

def c8():
    s = Atelier('La loterie à clés secrètes', table())
    s.mat('Huit qubits, huit tirages, une clé que personne ne pouvait prévoir.', ('source de photons', torche(True, 60), 1), ('miroir à moitié transparent', '<g transform="rotate(45)">' + rec(8, 80, '#cfe8f8', 1, '#7fa9c4', relief=False, op=.8) + '</g>', 1), ('détecteur', rec(40, 40, N_, 6) + ledr(V_, True, 8), 2), ('carnet', feuille(60, 76, True), 1))
    s.etape('Le montage', 'Envoie des photons sur le miroir', 'Une chance sur deux de passer, une chance sur deux de rebondir.', p='lame semi-réfléchissante'); s.o('l', torche(False), 60, 200, .2); s.o('m', '<g transform="rotate(-45)">' + rec(10, 110, '#cfe8f8', 1, '#7fa9c4', relief=False, op=.85) + '</g>', 250, 200, .6); s.o('d0', rec(60, 60, N_, 8) + T(0, 9, '0', 26, '#7cc0ff'), 440, 200, 1); s.o('d1', rec(60, 60, N_, 8) + T(0, 9, '1', 26, '#ffb37a'), 250, 50, 1.3)
    K = '10110010'
    s.etape('Les tirages', 'Écris ce que tu lis', 'Même le constructeur de la machine ne peut pas prévoir.', m='P(0) = P(1) = 1/2', d=9)
    for i, b in enumerate(K): s.o(f'p{i}', rond(6, '#ffd84a', '#a87d10'), 100, 200, .2 + i, None); s.suit(f'p{i}', [(175, 200), (250, 200)] + ([(250, 140), (250, 82)] if b == '1' else [(330, 200), (408, 200)]), .25 + i, .7); s.off(f'p{i}', dt=.95 + i, dur=.05); s.f(rec(38, 44, '#fff', 3, '#8b9098', 150 + i * 44, 336, relief=False) + T(169 + i * 44, 366, b, 24, B_ if b == '0' else O_), 1 + i)
    s.etape('La clé', 'Utilise la suite comme clé', 'L’espion n’a aucune prise : il n’y a rien à deviner.', m='2⁸ = 256 clés ici, 2²⁵⁶ en vrai'); s.o('k', cle(), 90, 360, .4, e=1.3)
    s.etape('Le piège', 'Compare avec un ordinateur', 'Un ordinateur classique imite le hasard avec une formule. Qui connaît la formule connaît la suite.', m='pseudo-hasard ≠ hasard'); s.o('o', ordi('x = 7x + 3…', 130, 76, 14), 555, 96, .5); s.f(lig('M495,16 L615,96 M615,16 L495,96', R_, 6, 'opacity=".7"'), 2.4)
    s.note = 'Des puces quantiques de ce type existent déjà dans certains téléphones.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
