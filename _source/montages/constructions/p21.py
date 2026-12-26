"""Projet 21, garder un satellite en orbite."""
from bib import *

def orb(cx, cy, r, a0, tours, n): return [(cx + r * math.cos(a0 + 2 * math.pi * tours * i / n), cy + r * math.sin(a0 + 2 * math.pi * tours * i / n)) for i in range(n + 1)]
sat = rec(20, 16, 'url(#or)', 2, '#8a5d12', relief=False) + rec(20, 10, B_, 1, x=-34, y=-5) + rec(20, 10, B_, 1, x=14, y=-5)

def c1():
    s = Atelier('Le canon sur la montagne', nuit())
    s.mat('Lance de plus en plus fort. Un jour, la balle rate la Terre.', ('ballon (la Terre)', ballon(B_, 28), 1), ('petite boule', bille(R_, 8), 3), ('canon en carton', rec(50, 16, G_, 4) + rond(10, BR, y=12), 1), ('ficelle (trajectoires)', ficelle(), 3))
    cx, cy, R = 320, 230, 110; y0 = cy - R - 26
    s.etape('La montagne', 'Pose le canon très haut', 'Au-dessus de l’air, pour que rien ne freine.', p='sans frottement'); s.o('t', terre(R), cx, cy, .2); s.f(pol(f'M{cx-26},{cy-R+6} L{cx},{y0+6} L{cx+26},{cy-R+6}Z', '#8a7a68'), .6); s.o('c', rec(34, 12, '#c5c9ce', 3, x=-6), cx, y0, 1)
    def tir(v, n=900):
        x, y, vx, vy, L = 0., R + 26., v, 0., []
        for _ in range(n):
            r = math.hypot(x, y); g_ = 1 / r ** 2 * 1e4
            vx -= g_ * x / r * .1; vy -= g_ * y / r * .1; x += vx * .1; y += vy * .1; L.append((cx + x, cy - y))
            if math.hypot(x, y) < R: break
        return L
    vc = math.sqrt(1e4 / (R + 26))
    def tire(k_, v, col, dt, dur, n=900): L = tir(v, n)[::6]; s.o(f'b{k_}', rond(6, col, '#fff'), cx, y0, dt, None); s.suit(f'b{k_}', L[::max(1, len(L) // 50)] + [L[-1]], dt + .2, dur); s.tr('M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in L), col, dt + .2, dur, 1200, 2.5)
    s.etape('Doucement', 'Tire deux fois', 'La balle tombe. Plus fort, elle tombe plus loin.', p='chute libre + vitesse sur le côté'); tire(0, vc * .45, R_, .4, 1.8); tire(1, vc * .78, O_, 3, 2.6)
    n = int(2 * math.pi * (R + 26) / vc / .1)
    s.etape('Très fort', 'Tire à la bonne vitesse', 'Elle tombe toujours, mais le sol se dérobe à la même allure. Elle fait le tour !', m='a = v² ÷ r', d=8); tire(2, vc, '#7ce38b', .4, 7, n)
    s.etape('L’orbite', 'Et elle recommence', 'Être en orbite, c’est tomber sans jamais toucher.', p='7,9 km/s au ras du sol'); s.suit('b2', orb(cx, cy, R + 26, -math.pi / 2, 1.5, 60), .2, 6.4)
    s.note = 'Newton a dessiné ce canon en 1687, près de trois siècles avant Spoutnik.'
    return s

def c2():
    s = Atelier('La balle au bout de la ficelle', '')
    s.mat('Tu tires la balle vers toi, elle file sur le côté : l’équilibre a une vitesse précise.', ('balle de mousse', rond(18, O_), 1), ('ficelle', ficelle(), 1), ('tube en carton', tube(70, 18, '#e0c08a'), 1), ('masse (la gravité)', masse('200 g'), 1))
    cx, cy = 210, 150
    s.etape('Le montage', 'Passe la ficelle dans le tube', 'En bas, la masse tire toujours avec la même force.', p='la masse joue le rôle de la gravité'); s.f(rec(16, 120, '#e0c08a', 5, BR, cx - 8, cy) + lig(f'M{cx},{cy+120} V{cy+170}', '#b98d58', 3), .3); s.o('m', masse('200 g', 60, 44), cx, cy + 196, .8)
    s.libre(lambda t: f'<g opacity="0">{appear(t + 1.6)}<g transform="translate({cx} {cy}) scale(1 .42)"><circle r="150" fill="none" stroke="#c9ccd6" stroke-width="3" stroke-dasharray="8 8"/><g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="2.4s" repeatCount="indefinite"/><path d="M0,0 H150" stroke="#b98d58" stroke-width="4"/><circle cx="150" r="20" fill="{O_}" stroke="#7d4a10"/></g></g></g>')
    s.etape('Trop lent', 'Ralentis', 'La masse gagne : la ficelle rentre, la balle se rapproche.', m='v² ÷ r < gravité'); s.f(etiq(510, 90, 'lent : elle descend', B_, 17), .5); s.va('m', cx, cy + 216, .8, 2)
    s.etape('Trop vite', 'Accélère', 'La balle gagne : elle s’éloigne et soulève la masse.', m='v² ÷ r > gravité'); s.f(etiq(510, 140, 'vite : elle s’éloigne', R_, 17), .5); s.va('m', cx, cy + 176, .8, 2)
    s.etape('Juste', 'Trouve la bonne vitesse', 'Pour un satellite à 42 157 km du centre : 3,07 km/s, soit 11 000 km/h.', m='v = √(GM ÷ r) ≈ 3 075 m/s'); s.va('m', cx, cy + 196, .4, 1.4); s.o('f', fiche('v = √(GM ÷ r)\n≈ 3,07 km/s', 200, 74, '#e9f7ee', 22, V_), 510, 240, 1)
    s.note = 'La masse du satellite ne compte pas : une plume et un camion orbitent à la même vitesse.'
    return s

def c3():
    s = Atelier('Le manège vu du centre', nuit())
    s.mat('Quelqu’un tourne autour de toi, tu tournes aussi vite : il ne bouge plus.', ('ballon (la Terre)', ballon(B_, 28), 1), ('antenne en carton', lig('M0,20 V-4', G_, 5) + pol('M-22,-20 Q0,12 22,-20Z', '#dfe4ea', '#666'), 1), ('satellite en allumettes', sat, 1))
    cx, cy = 230, 200
    def rot(t, r, corps, d=7): return f'<g opacity="0">{appear(t + .3)}<g transform="translate({cx} {cy})"><g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="{d}s" repeatCount="indefinite"/>{corps}</g></g></g>'
    T0 = s.t; s.etape('La Terre', 'Fais-la tourner', 'Un tour en 23 h 56 min.', p='rotation de la Terre'); s.libre(lambda t: rot(t, 0, terre(62) + g(62, 0, g(0, 0, lig('M0,14 V-2', '#fff', 4) + pol('M-14,-14 Q0,8 14,-14Z', '#fff', '#666'), .8), 1, 90)))
    s.etape('Le satellite', 'Mets-le en orbite', 'L’orbite mesure 265 000 km. À 3,07 km/s, il faut 86 100 secondes.', m='T = 2πr ÷ v ≈ 86 100 s ≈ 23 h 56'); dep = s.t; s.libre(lambda t: f'<g opacity="0">{appear(t + .3)}<circle cx="{cx}" cy="{cy}" r="165" fill="none" stroke="#6f7fb8" stroke-width="2" stroke-dasharray="7 7"/></g>' + rot(t, 0, g(165, 0, sat, 1, 90)))
    s.etape('Ensemble', 'Relie l’antenne au satellite', 'Même durée pour le tour : ils restent face à face.', m='période orbitale = période de rotation'); s.libre(lambda t: rot(t, 0, lig('M80,0 H148', '#7ce38b', 4, 'stroke-dasharray="8 6"'))); s.o('f', fiche('un tour : 23 h 56 min', 200, 46, '#e9f7ee', 18, V_), 515, 80, .6)
    s.etape('Vu du sol', 'Lève les yeux', 'Le satellite semble cloué dans le ciel. L’antenne du toit n’a jamais besoin de bouger.', p='orbite géostationnaire, à 36 000 km'); s.o('v', rec(190, 180, '#2a3566', 6, '#6f7fb8', relief=False) + g(0, 56, maison(), .9) + g(26, 18, lig('M0,14 V-2', '#fff', 4) + pol('M-12,-12 Q0,8 12,-12Z', '#fff', '#666'), .8, 20) + g(52, -60, sat, .8) + lig('M34,2 L48,-44', '#7ce38b', 3, 'stroke-dasharray="6 5"'), 520, 250, .5)
    s.note = 'Pourquoi 23 h 56 et pas 24 h ? Parce que la Terre avance aussi autour du Soleil.'
    return s

def c4():
    s = Atelier('Les deux vases d’énergie', '')
    s.mat('Un skateur dans un bol : ce qu’il perd en hauteur, il le gagne en vitesse.', ('rampe en carton', lig('M-44,-24 Q0,50 44,-24', BR, 6), 1), ('bille', bille(R_, 13), 1), ('vase « hauteur »', verre(.8, C_), 1), ('vase « vitesse »', verre(.2, O_), 1))
    F = lambda x: 300 - 220 * (x / 150) ** 2; n = 72; xs = [150 * math.cos(2 * math.pi * i / 24) for i in range(n + 1)]
    s.etape('La rampe', 'Lâche la bille en haut', 'Arrêtée, tout en haut : toute son énergie est en hauteur.', p='énergie potentielle', m='E = ½mv² + énergie de hauteur'); s.f(lig('M' + ' L'.join(f'{190+x},{F(x)+13:.0f}' for x in range(-155, 156, 10)), BR, 9), .2); s.o('b', bille(R_, 13), 340, 80, .5)
    vv, vh = [], []
    def bal(dt, dur, a=0): s.suit('b', [(190 + x, F(x)) for x in xs[1:]], dt, dur); [(vh.append((s.t + dt + i * dur / n, .9 * (x / 150) ** 2 + .04)), vv.append((s.t + dt + i * dur / n, .9 * (1 - (x / 150) ** 2) + .04))) for i, x in enumerate(xs)]
    s.etape('Les vases', 'Pose deux vases à côté', 'À gauche la hauteur, à droite la vitesse.', p='½mv² d’un côté, hauteur de l’autre')
    s.libre(lambda t: ''.join(f'<g opacity="0">{appear(t + .4 + i * .6)}<path d="M{x-40},110 V300 H{x+40} V110" fill="none" stroke="#5b6880" stroke-width="5"/><rect x="{x-37}" width="74" fill="{c}" fill-opacity=".8" y="116" height="181">{anim("y", [(a, 297 - 181 * v) for a, v in L])}{anim("height", [(a, 181 * v) for a, v in L])}</rect>{T(x, 326, nom, 17, c)}</g>' for i, (x, c, nom, L) in enumerate(((430, C_, 'hauteur', vh), (550, O_, 'vitesse', vv))))); vh.append((s.t, .94)); vv.append((s.t, .04))
    s.etape('L’échange', 'Lâche', 'Quand l’un se vide, l’autre se remplit. Le total ne bouge jamais.', m='somme constante', d=8); bal(.6, 7.2)
    s.etape('Le satellite', 'Remplace la rampe par l’espace', 'Plus près de la Terre, il va vite. Plus loin, il ralentit. Sans air pour freiner, cela dure des siècles.', m='E = ½mv² − GMm ÷ r', d=8); bal(.3, 7.2)
    s.note = 'Sur une vraie rampe, la bille finit par s’arrêter : un troisième vase, invisible, se remplit de chaleur.'
    return s

def c5():
    s = Atelier('L’expérience du lundi et du mardi', '<rect width="640" height="400" fill="#f3f0fa"/>')
    s.mat('Refais la même expérience demain. Si le résultat change, l’énergie n’est plus gardée.', ('bille', bille(R_, 13), 2), ('règle verticale', '<g transform="rotate(-90)">' + g(-45, -8, regle(300), .3) + '</g>', 2), ('calendrier', fiche('lundi', 70, 44), 2), ('chronomètre', chrono(), 1))
    def exp(x, jour, dt, k_): s.o('j' + k_, fiche(jour, 110, 40, '#fff', 20), x, 40, dt); s.f(rec(22, 270, 'url(#bois)', 2, '#9a7338', x - 60, 80, relief=False) + ''.join(lig(f'M{x-60},{80+i*27} h10', '#5b4a22', 2) for i in range(11)) + lig(f'M{x-70},352 H{x+70}', BR, 6), dt + .2); s.o('b' + k_, bille(R_, 13), x, 92, dt + .5); s.suit('b' + k_, [(x, 92 + 246 * (i / 10) ** 2) for i in range(1, 11)], dt + 1.4, 1.6)
    s.etape('Lundi', 'Lâche la bille d’un mètre', 'Elle arrive en bas à 4,4 m/s.', p='v = √(2gh)'); exp(110, 'lundi', .2, 'a'); s.mot(110, 382, '4,4 m/s', 3.4, R_, 18)
    s.etape('Mardi', 'Recommence', 'Même hauteur, même vitesse. Les lois n’ont pas changé pendant la nuit.', m='symétrie : t ⟼ t + 1 jour'); exp(300, 'mardi', .2, 'b'); s.mot(300, 382, '4,4 m/s', 3.4, R_, 18)
    s.etape('Imagine', 'Et si la gravité baissait la nuit ?', 'Tu montes une pierre la nuit, sans effort. Tu la lâches le jour : énergie gratuite, à l’infini !', p='machine à énergie gratuite : impossible'); s.o('n', rec(180, 130, '#10163a', 8) + g(-50, 20, vec(0, 30, 0, -20, '#fff', 5)) + T(20, 6, 'monter : facile', 15, '#fff'), 520, 110, .4); s.o('d', rec(180, 130, '#ffe9a8', 8, '#c9a53a') + g(-50, -10, vec(0, -20, 0, 34, R_, 9)) + T(22, 6, 'tomber : fort', 15), 520, 262, 1.8)
    s.etape('Noether', 'Retourne le raisonnement', 'Puisque les lois sont les mêmes tous les jours, l’énergie ne peut pas apparaître. Emmy Noether l’a démontré en 1918.', m='symétrie dans le temps ⟹ énergie conservée'); s.f(lig('M436,50 L604,170 M604,50 L436,170', R_, 8) + lig('M436,200 L604,324 M604,200 L436,324', R_, 8), .6)
    s.note = 'Chaque symétrie de la nature cache une grandeur conservée : c’est l’un des plus beaux théorèmes de la physique.'
    return s

def c6():
    s = Atelier('Les parts de pizza égales', nuit())
    s.mat('Le fil entre la Terre et le satellite balaie la même surface chaque jour.', ('ellipse (deux punaises, une ficelle)', '<ellipse rx="42" ry="28" fill="none" stroke="#6d4fd0" stroke-width="3"/>' + g(-22, 0, punaise()) + g(22, 0, punaise()), 1), ('papier de couleur', rec(50, 50, O_, 2), 1), ('ciseaux', ciseaux(), 1), ('balance de cuisine', rec(84, 14, G_, 5, y=6) + rec(60, 10, '#dfe4ea', 3, y=-6) + T(0, 17, '0 g', 10, '#fff'), 1))
    a, e = 230, .62; b = a * math.sqrt(1 - e * e); cx, cy = 320, 200; fx = cx + a * e
    def pos(M): 
        E = M
        for _ in range(30): E = M + e * sin_(E)
        return (cx + a * math.cos(E), cy + b * math.sin(E))
    sin_ = math.sin
    s.etape('L’orbite', 'Trace une ellipse', 'La Terre n’est pas au centre, mais à un foyer.', m='première loi de Kepler'); s.f(f'<ellipse cx="{cx}" cy="{cy}" rx="{a}" ry="{b:.0f}" fill="none" stroke="#8f9fd8" stroke-width="3"/>', .3); s.o('t', terre(26), fx, cy, 1); s.o('s', sat, *pos(0), 1.6, e=.8); 
    s.etape('Le tour', 'Regarde-le filer', 'Rapide tout près, lent tout loin.', p='force dirigée vers le centre', d=8); s.suit('s', [pos(2 * math.pi * i / 70) for i in range(1, 71)], .4, 7.4)
    part = lambda m0, col: f'<path d="M{fx:.0f},{cy} L' + ' L'.join('%.0f,%.0f' % pos(m0 + 2 * math.pi / 8 * i / 14) for i in range(15)) + f'Z" fill="{col}" fill-opacity=".75" stroke="#fff" stroke-width="2"/>'
    s.etape('Les parts', 'Colorie deux parts d’une même durée', 'L’une est courte et large, l’autre longue et fine.', m='même durée Δt'); s.f(part(-math.pi / 8, O_), .5); s.f(part(math.pi - math.pi / 8, '#7ce38b'), 2)
    s.etape('La pesée', 'Découpe et pèse', 'Exactement la même surface ! La gravité ne préfère aucune direction, et cela suffit à le prouver.', m='L = m r v constant (moment cinétique)'); s.o('f', fiche('même aire', 140, 44, '#fffdf2', 20), 320, 200, .6)
    s.note = 'Un patineur qui replie les bras tourne plus vite : c’est la même loi.'
    return s

def c7():
    s = Atelier('Le palet sur trois sols', '<rect width="640" height="400" fill="#eef3f8"/>')
    s.mat('Même poussée, trois sols. Qui s’arrête, et pourquoi ?', ('palet', rec(50, 14, R_, 5), 3), ('serviette', rec(90, 40, '#e8b8a0', 4, relief=False), 1), ('plateau lisse', rec(90, 40, '#c9d6e4', 4, relief=False), 1), ('élastique lanceur', lig('M-36,-20 Q10,0 -36,20', '#7a4a2a', 5), 1))
    P = [('serviette', '#e8b8a0', 90), ('table lisse', '#c9d6e4', 210), ('coussin d’air', '#dff3fb', 330)]
    s.etape('Les pistes', 'Installe trois pistes', 'Une rugueuse, une lisse, une sans contact.', p='frottements décroissants')
    for i, (n, c, y) in enumerate(P): s.f(rec(560, 44, c, 4, '#8b9098', 40, y - 8, relief=False) + T(560, y - 18, n, 16, a='end'), .2 + i * .4); s.o(f'p{i}', rec(50, 20, R_, 6), 76, y, .8 + i * .4)
    s.etape('La poussée', 'Lance les trois pareil', 'La première s’arrête tout de suite. La deuxième plus loin. La troisième file.', p='E mécanique décroît avec les frottements')
    for i, d_ in enumerate((110, 290)): s.suit(f'p{i}', [(76 + d_ * (1 - (1 - q / 12) ** 2), P[i][2]) for q in range(1, 13)], .6, 1.4 + i * 1.6)
    s.suit('p2', [(76 + 480 * q / 12, 330) for q in range(1, 13)], .6, 4)
    s.etape('La trace', 'Touche la serviette', 'Elle est tiède. L’énergie n’a pas disparu : elle est devenue chaleur.', p='½mv² ⟶ chaleur'); s.f(f'<ellipse cx="150" cy="94" rx="90" ry="18" fill="{R_}" opacity=".35"/>' + ''.join(lig(f'M{100+i*36},76 q6,-10 0,-20 t0,-18', R_, 4) for i in range(4)), .6)
    s.etape('L’espace', 'Retire l’air et la route', 'Le satellite est sur la troisième piste, sans fin. La voiture est sur la serviette.', m='symétrie brisée ⟹ grandeur non conservée'); s.o('s', sat, 556, 270, .5); s.o('v', voiture(B_), 420, 78, 1.2)
    s.note = 'La station spatiale, à 400 km, frôle encore un peu d’air : il faut la remonter régulièrement.'
    return s

def c8():
    s = Atelier('Les deux coups de pouce', nuit())
    s.mat('Deux petites poussées, et la nature fait tout le reste du trajet.', ('petit cerceau (orbite basse)', rond(24, 'none', B_, w=4), 1), ('grand cerceau (orbite haute)', rond(40, 'none', V_, w=4), 1), ('ficelle (ellipse de passage)', ficelle(), 1), ('satellite', sat, 1))
    cx, cy, r1, r2 = 300, 200, 70, 165
    s.etape('L’orbite basse', 'Il tourne, moteur coupé', 'Rien à dépenser : E et L ne changent pas.', m='E₁ et L₁ constants'); s.f(f'<circle cx="{cx}" cy="{cy}" r="{r1}" fill="none" stroke="#6fb1f0" stroke-width="3"/>' + g(cx, cy, terre(34)), .2); s.o('s', sat, cx + r1, cy, .6, None, e=.8); s.suit('s', orb(cx, cy, r1, 0, 2, 60)[1:], .8, 5.8)
    a, c = (r1 + r2) / 2, (r2 - r1) / 2; b = math.sqrt(a * a - c * c)
    s.etape('Poussée 1', 'Un coup vers l’avant', 'L’orbite s’étire en ellipse. Le moteur s’éteint, le satellite monte tout seul.', m='E et L augmentent d’un coup'); s.f(g(cx + r1, cy - 12, flamme(.9)), .3, 1.4); s.tr(f'M{cx+r1},{cy} A{a},{b:.0f} 0 0 1 {cx-r2},{cy}', O_, .6, 4, 700, 3); s.suit('s', [(cx - c + a * math.cos(math.pi * i / 24), cy + b * math.sin(math.pi * i / 24)) for i in range(1, 25)], .8, 5)
    s.etape('Poussée 2', 'Un autre coup, au sommet', 'Il arrondit l’orbite tout en haut.', m='nouvelles valeurs E₂ et L₂'); s.f(f'<circle cx="{cx}" cy="{cy}" r="{r2}" fill="none" stroke="#7ce38b" stroke-width="3"/>', .8); s.f(g(cx - r2, cy + 12, flamme(.9), 1, 180), .3, 1.4); s.suit('s', orb(cx, cy, r2, math.pi, .75, 40)[1:], 1.2, 5.2)
    s.etape('Le compte', 'Regarde le réservoir', 'Deux poussées courtes, des heures de vol gratuit. On ne pilote pas la position, on pilote ce qui se conserve.', m='poussée ⟹ (E, L) ⟹ orbite'); s.o('r', rec(60, 130, '#fff', 6, '#8b9098', relief=False) + rec(52, 90, V_, 3, x=-26, y=-30, relief=False) + T(0, 90, 'carburant', 15, '#fff'), 570, 180, .5); s.suit('s', orb(cx, cy, r2, 2.5 * math.pi, .7, 40)[1:], .3, 6)
    s.note = 'Ce trajet s’appelle un transfert de Hohmann, imaginé en 1925.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
