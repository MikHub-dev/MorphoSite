"""Projet 30, écrire un texte par la pensée."""
from bib import *
import random
def cerveau(k_=1): return f'<g transform="scale({k_})"><path d="M-88,20 C-112,-20 -92,-66 -52,-70 C-34,-96 14,-96 34,-78 C76,-82 104,-46 96,-10 C112,22 84,52 52,46 C30,68 -6,58 -14,44 C-44,62 -84,52 -88,20Z" fill="#f2b8c2" stroke="#b9707f" stroke-width="4"/>' + ''.join(lig(d, '#c98592', 4) for d in ('M-70,-18 q22,-24 40,-2 t36,-6', 'M-60,18 q24,-18 44,0 t40,-4', 'M20,-58 q18,14 6,32', 'M62,-40 q-14,20 6,34', 'M-34,-62 q8,14 -4,26')) + rec(26, 34, '#e39aa8', 8, '#b9707f', x=42, y=44, relief=False) + '</g>'
def spikes(L, x0, y, h=34, col=C_): return lig(f'M{x0},{y} ' + ' '.join(f'H{x:.0f} l3,{-h} l4,{h+8} l3,-8' for x in L) + ' H600', col, 2.5)

def c1():
    s = Atelier('La lampe qui bégaie', nuit())
    s.mat('Toujours le même éclair. Seul le rythme change.', ('lampe rouge', ledr(R_, True, 14), 1), ('bouton-poussoir', rec(50, 24, '#444', 4) + rond(11, R_, y=-8), 1), ('papier qui défile', feuille(100, 50, True), 1))
    s.f(rec(540, 170, '#fdfdf8', 4, '#c9b98a', 70, 205), 0)
    def rythme(n, y, col, nom):
        L = [120 + i * 460 / n for i in range(n)]; t0 = s.t
        s.f(T(82, y - 18, nom, 14, col, a='start'), .2); s.tr(spikes(L, 80, y, 30, col).split('d="')[1].split('"')[0], col, .6, 5, 520 + n * 80, 2.5)
        s.libre(lambda t: f'<g opacity="0">{appear(5)}{g(320, 100, ledr(R_, False, 34))}</g>' + ''.join(f'<g opacity="0">{appear(t + .8 + i * 4.8 / n, t + .8 + i * 4.8 / n + .14, .02)}{g(320, 100, ledr(R_, True, 34))}</g>' for i in range(n)))
    s.etape('Un éclair', 'Appuie une fois', 'Un neurone envoie une décharge d’un millième de seconde. Toujours la même.', p='impulsion électrique ≈ 0,1 volt, 1 ms'); rythme(1, 250, B_, 'un seul')
    s.etape('Lent', 'Appuie doucement, au calme', 'Quatre éclairs : « rien de spécial ».', m='fréquence basse'); rythme(4, 300, V_, 'calme')
    s.etape('Rapide', 'Appuie à toute vitesse', 'Seize éclairs : « bouge ! »', m='information ≈ fréquence'); rythme(16, 350, R_, 'action')
    s.etape('Le code', 'Compare les trois lignes', 'Aucune lumière n’est plus forte qu’une autre. Le message est dans le rythme.', m='fréquence = nombre d’impulsions ÷ durée'); s.o('f', fiche('le rythme parle', 190, 48, '#fffdf2', 21, C_), 500, 60, .6)
    s.note = 'Le morse fonctionne un peu pareil : des signaux identiques, seul le rythme porte le sens.'
    return s

def c2():
    s = Atelier('La toile de ficelles', bois())
    s.mat('Des clous, des ficelles : ton cerveau en miniature.', ('planche', rec(100, 70, 'url(#bois)', 3, '#9a7338', relief=False), 1), ('punaise (un neurone)', punaise(), 40), ('ficelle (une connexion)', ficelle(), 90), ('loupe', loupe(), 1))
    rd = random.Random(8); P = []
    while len(P) < 40:
        x, y = rd.uniform(60, 580), rd.uniform(40, 360)
        if all(math.hypot(x - a, y - b) > 46 for a, b in P): P.append((x, y))
    A = [(i, j) for i in range(40) for j in range(i) if math.hypot(P[i][0] - P[j][0], P[i][1] - P[j][1]) < 104]
    s.etape('Les clous', 'Plante quarante punaises', 'Chaque punaise joue un neurone.', m='sommets du graphe'); [s.f(rond(8, R_, '#fff', round(x), round(y)), .3 + i * .06) for i, (x, y) in enumerate(P)]
    s.etape('Les ficelles', 'Relie les voisines', f'Déjà {len(A)} ficelles pour 40 clous.', m='arêtes du graphe'); s.tr(' '.join(f'M{P[i][0]:.0f},{P[i][1]:.0f} L{P[j][0]:.0f},{P[j][1]:.0f}' for i, j in A), '#8a5d12', .4, 4, 120, 2)
    s.etape('L’échelle', 'Compte les vrais', 'Ton cerveau : 86 milliards de clous. À un par seconde, il te faudrait plus de 2 700 ans pour les planter.', m='86 × 10⁹ s ÷ 31,6 × 10⁶ ≈ 2 700 ans'); s.o('f', fiche('86 000 000 000', 260, 62, '#fffdf2', 28, C_), 320, 200, .6)
    s.etape('L’écoute', 'Pose la loupe sur un coin', 'Impossible de tout écouter. On choisit une petite région.', m='sous-graphe observé'); s.off('f', dt=.2); s.f(f'<circle cx="430" cy="170" r="78" fill="{J_}" fill-opacity=".28" stroke="{C_}" stroke-width="7"/>' + lig('M486,226 L560,300', '#5a3a1e', 14), .8)
    s.note = 'Chaque vrai neurone a des milliers de connexions, pas quatre ou cinq.'
    return s

def c3():
    s = Atelier('Le cerveau en pâte à modeler', table())
    s.mat('Pique au bon endroit : la bande qui commande les mouvements.', ('pâte rose', pate_(), 1), ('pâte violette', pate_(C_), 1), ('petites pointes', ''.join(lig(f'M{x},-16 V16', '#7d828a', 3) for x in range(-18, 19, 9)) + rec(48, 10, '#444', 2, y=-18), 1), ('fils', ficelle(), 4))
    s.etape('Le cerveau', 'Modèle-le', 'Chaque région a son travail : voir, entendre, bouger…', p='régions du cortex'); s.o('c', cerveau(1.7), 240, 195, .4)
    s.etape('La bande', 'Colle la bande violette', 'Le cortex moteur prépare les gestes. Même quand le corps ne répond plus, il continue d’essayer.', p='cortex moteur'); s.f(lig('M236,58 Q222,110 250,164', C_, 24, 'opacity=".75"') + etiq(360, 26, 'cortex moteur', C_, 17), .5)
    s.etape('Les pointes', 'Pose le petit peigne', 'Une centaine de pointes sur quelques millimètres. Chacune écoute les neurones tout près.', p='électrodes ⟶ tension mesurée'); s.o('e', rec(46, 12, '#444', 3) + ''.join(lig(f'M{x},6 V26', '#aab0b8', 3) for x in range(-18, 19, 9)), 236, 74, .5, (0, -80))
    s.etape('Les signaux', 'Branche les fils', 'La personne imagine un geste : les lignes crépitent.', p='plusieurs signaux en même temps'); s.tr('M246,68 C320,40 380,80 440,100', '#333', .3, .8, 260, 4); rd = random.Random(4); s.f(rec(190, 210, '#1b1f2a', 8, 'none', 436, 80, relief=False), .3)
    for i in range(4): s.tr(spikes(sorted(rd.uniform(452, 600) for _ in range(5 + i * 3)), 446, 126 + i * 48, 26).split('d="')[1].split('"')[0].replace('H600', 'H616'), ['#7fe0a8', '#ffd34d', '#8fc4ff', '#ff9aa8'][i], 1.2 + i * .3, 4, 1300, 2)
    s.note = 'C’est une vraie opération, réservée aujourd’hui à des personnes gravement paralysées, dans des essais médicaux.'
    return s

def c4():
    s = Atelier('Le cache à bourdonnement', '')
    s.mat('Le signal est noyé dans un ronron. Range-le par fréquences, puis cache le ronron.', ('bande enregistrée', feuille(100, 40), 1), ('barres (les fréquences)', ''.join(rec(12, h, C_, 2, x=x, y=20 - h, relief=False) for x, h in ((-36, 14), (-16, 26), (4, 60), (24, 18))), 7), ('cache en carton', carton_(50, 60), 1))
    f1 = lambda u: .55 * math.sin(2 * math.pi * 2 * u) + .35 * math.sin(2 * math.pi * 3 * u + 1); br = lambda u: .8 * math.sin(2 * math.pi * 25 * u)
    s.etape('Le brut', 'Regarde l’enregistrement', 'Une forêt de zigzags : l’électricité de la pièce s’est invitée.', p='bruit : 50 Hz du courant'); s.f(T(24, 26, 'signal brut', 15, G_, a='start') + courbe(lambda u: f1(u) + br(u), 0, 1, 30, 84, 580, 32, 400, R_, 2.5), .4)
    s.etape('Fourier', 'Range par fréquences', 'Deux barres à gauche : le vrai signal. Une grande à droite : le ronron.', m='signal ⟶ spectre (Fourier)'); s.f(lig('M80,280 H560', '#5b6880', 3) + T(120, 302, 'lent', 15) + T(530, 302, 'rapide', 15), .2)
    for i, (x, h, c) in enumerate(((140, 70, V_), (185, 45, V_), (500, 102, R_))): s.o(f'b{i}', rec(28, h, c, 3, x=-14, y=-h), x, 280, .5 + i * .5, (0, 30))
    s.etape('Le cache', 'Pose le carton sur le ronron', 'On ne garde que les bonnes fréquences.', m='multiplier par 0 les fréquences gênantes'); s.o('k', carton_(130, 126, 'filtre', 20), 500, 216, .5, (0, -140))
    s.etape('Le propre', 'Reviens en arrière', 'Le ronron a disparu. La vague lente était là depuis le début.', m='spectre filtré ⟶ Fourier inverse ⟶ signal'); s.f(T(24, 330, 'signal propre', 15, V_, a='start'), .2); s.tr('M' + ' L'.join(f'{30+i*5.8:.0f},{362-32*f1(i/100):.1f}' for i in range(101)), V_, .6, 3, 800, 4)
    s.note = 'Un casque antibruit et une photo compressée utilisent la même idée.'
    return s

def c5():
    s = Atelier('Le pupitre aux boutons', table())
    s.mat('Tourne les boutons jusqu’à ce que la bonne lettre s’allume.', ('petites lampes (le motif)', g(0, 0, ''.join(rond(7, C_ if (i * 7) % 3 else '#ddd', x=-20 + i % 3 * 20, y=-20 + i // 3 * 20) for i in range(9))), 9), ('bouton rotatif', cadran(22, []) + g(0, 0, aiguille(16)), 3), ('voyant à lettre', jeton('A', V_, 20), 3))
    M = [(1, 0, 1, 1, 1, 0, 0, 1, 1), (0, 1, 1, 0, 1, 0, 1, 1, 0)]
    mot_ = lambda m: rec(130, 130, '#1b1f2a', 8) + ''.join(rond(14, J_ if v else '#3a4050', 'none', -40 + i % 3 * 40, -40 + i // 3 * 40) for i, v in enumerate(m))
    s.f(''.join(lig(f'M170,190 L320,{y} M320,{y} L520,{z}', '#c3c8d0', 2.5) for y in (90, 190, 290) for z in (90, 190, 290)), 0)
    [s.o(f'k{i}', cadran(30, []), 320, 90 + i * 100, 0, None) for i in range(3)]; [s.o(f'a{i}', aiguille(22), 320, 90 + i * 100, 0, None) for i in range(3)]
    [s.f(g(520, 90 + i * 100, jeton(l, '#c5c9ce', 30, '#fff', 28)), 0) for i, l in enumerate('ABC')]
    s.etape('Le motif', '« Pense à la lettre A »', 'Le patient imagine A. Un motif s’allume dans son cerveau.', m='exemple connu : (motif, « A »)'); s.o('m', mot_(M[0]), 104, 190, .4); s.o('q', fiche('pense : A', 110, 40, '#fff', 18), 104, 80, .8)
    s.etape('Raté', 'La machine répond C', 'Les boutons sont réglés au hasard.', m='erreur = réponse − vérité'); s.f(g(520, 290, jeton('C', R_, 30, '#fff', 28)), .8, 6, nom='c')
    s.etape('Régler', 'Tourne les boutons un peu', 'Chaque erreur dit dans quel sens tourner. Après des milliers d’essais : A !', m='w ⟵ w − pas × gradient'); [(s.rot(f'a{i}', a, .6 + i * .3, 1), s.rot(f'a{i}', b, 2.2 + i * .3, 1)) for i, (a, b) in enumerate(((70, 48), (-90, -60), (150, 120)))]; s.f(g(520, 90, jeton('A', V_, 30, '#fff', 28)), 4.2, 7, nom='a')
    s.etape('Deviner', 'Montre un nouveau motif', 'Les boutons ne bougent plus. La machine reconnaît B toute seule.', m='motif ⟶ réseau ⟶ lettre la plus probable'); s.off('m', 'q', dt=.2); s.o('n', mot_(M[1]), 104, 190, .8); s.f(g(520, 190, jeton('B', V_, 30, '#fff', 28)), 2.4)
    s.note = 'Il faut souvent refaire un petit réglage : les signaux du cerveau changent un peu chaque jour.'
    return s

def c6():
    s = Atelier('Le robinet et le compte-gouttes', table())
    s.mat('Deux façons de remplir un verre. Même niveau, mécanisme différent.', ('robinet', rec(50, 16, 'url(#metal)', 4) + rec(14, 26, 'url(#metal)', 3, x=18, y=4), 1), ('compte-gouttes', tube(70, 14) + g(-40, 0, rond(14, R_)), 1), ('verre', verre(.5), 2))
    rob = rec(110, 26, 'url(#metal)', 6, x=-90, y=-13) + rec(26, 40, 'url(#metal)', 4, x=-6, y=-8) + rec(44, 9, R_, 4, x=-60, y=-30)
    s.etape('Le robinet', 'Ouvre un filet lisse', 'Le neurone artificiel sort un nombre continu : 0,73 par exemple.', m='sortie = σ(w·x + b)'); s.o('r', rob, 170, 90, .2); s.f(rec(12, 158, '#7fc4ee', 3, 'none', 171, 122, relief=False), 1); s.o('v', verre(.6, w=100, h=130), 177, 255, .5); s.f(etiq(177, 350, 'artificiel', B_, 18), .8)
    s.etape('Les gouttes', 'Presse le compte-gouttes', 'Le vrai neurone envoie des impulsions séparées.', p='impulsions : tout ou rien'); s.o('c', '<g transform="rotate(90)">' + tube(110, 22) + g(-66, 0, rond(26, R_)) + '</g>', 460, 100, .2); s.o('w', verre(.6, w=100, h=130), 460, 255, .5); s.f(etiq(460, 350, 'vrai', O_, 18), .8)
    s.libre(lambda t: ''.join(f'<g opacity="0">{appear(t + 1 + i * .7, t + 1.55 + i * .7, .05)}<g><animateTransform attributeName="transform" type="translate" values="460 166;460 240" dur=".7s" repeatCount="indefinite"/>{goutte(9)}</g></g>' for i in range(24)))
    s.etape('Même niveau', 'Compare les verres', 'En moyenne, le résultat se ressemble. C’est pour cela que l’outil est utile.', m='fréquence moyenne ≈ nombre continu'); s.f(lig('M110,242 H530', V_, 4, 'stroke-dasharray="10 8"'), .6)
    s.etape('Pas pareil', 'Ne confonds pas', 'Une analogie aide à calculer. Elle ne dit pas que ton cerveau est un ordinateur.', m='ressemblance ≠ égalité'); s.o('n', T(0, 24, '≠', 80, R_), 320, 130, .5)
    s.note = 'Un avion s’inspire de l’oiseau, mais il ne bat pas des ailes.'
    return s

def c7():
    s = Atelier('La course d’une minute', '<rect width="640" height="400" fill="#e6f2e0"/>' + ''.join(rec(560, 62, '#d9a77a', 6, '#b98456', 50, y, relief=False) for y in (84, 174, 264)))
    s.mat('Trois coureurs, une minute. Combien de mots écrits ?', ('chronomètre', chrono('60 s', 32), 1), ('drapeau', drapeau(), 1), ('piste en carton', rec(110, 24, '#d9a77a', 3), 3), ('figurine', g(0, -5, perso(V_), .8), 3))
    N = [('années 2000', G_, 5, 'quelques mots'), ('2026', V_, 60, 'des dizaines'), ('la parole', B_, 150, '150 mots')]; X = lambda m: 90 + m * 3.1
    s.etape('Le départ', 'Place les coureurs', 'La pensée d’hier, celle d’aujourd’hui, et une conversation normale.', m='vitesse = mots ÷ minutes'); [(s.f(T(56, 77 + i * 90, n, 15, a='start'), .3), s.o(f'p{i}', perso(c), X(0), 118 + i * 90, .4 + i * .3, e=.85)) for i, (n, c, _, _) in enumerate(N)]; s.o('h', chrono('0 s', 26), 590, 42, .4)
    s.etape('Partez', 'Lance le chrono', 'Une minute, montre en main.', m='durée : 1 min'); [s.va(f'p{i}', X(v), 118 + i * 90, .8, 5) for i, (_, _, v, _) in enumerate(N)]; s.off('h', dt=5.8, dur=.1); s.o('h2', chrono('60 s', 26), 590, 42, 5.8, None)
    s.etape('L’arrivée', 'Compte les mots', 'Environ 60 mots pour les meilleurs essais dont on parle ici : plus de dix fois mieux qu’en 2000.', m='60 ÷ 5 = 12 fois plus'); [s.f(etiq(X(v) + (86 if v < 100 else -96), 122 + i * 90, t, c, 16), .4 + i * .7) for i, (_, c, v, t) in enumerate(N)]
    s.etape('Le chemin', 'Mesure ce qui reste', 'Il faut encore aller deux à trois fois plus vite pour rattraper la voix.', m='150 ÷ 60 = 2,5'); s.f(lig(f'M{X(60)},252 H{X(150)}', R_, 4, 'stroke-dasharray="9 7"') + etiq(X(105), 252, '× 2,5', R_, 17), .6)
    s.note = 'Les positions sont des ordres de grandeur : chaque étude donne son propre chiffre.'
    return s

def c8():
    s = Atelier('Le titre de journal passé au tamis', bois())
    s.mat('Un beau chiffre fait un beau titre. Pose-lui trois questions.', ('journal', feuille(90, 100) + T(0, -28, 'INFO', 18) + ''.join(rec(66, 4, '#bbb', 1, 'none', y=y, relief=False) for y in (-8, 4, 16, 28)), 1), ('papillon collant', fiche('?', 44, 44, '#ffe98a', 24), 3), ('stylo rouge', feutre(), 1))
    s.etape('Le titre', 'Découpe-le', '« Il écrit par la pensée, aussi vite que nous ! » Vraiment ?', m='affirmation à vérifier'); s.o('j', feuille(330, 250) + T(0, -80, 'IL ÉCRIT PAR LA PENSÉE', 21) + T(0, -50, 'aussi vite que nous !', 21, R_) + ''.join(rec(290, 6, '#c9ccd2', 1, 'none', y=y, x=-145, relief=False) for y in range(-20, 110, 18)), 210, 200, .3)
    for i, (t, a, x, m) in enumerate((('Combien ?', 'combien de patients ?\nun ou deux', 'Un seul patient ne représente pas tout le monde.', 'taille de l’échantillon'), ('Où ?', 'dans quelles conditions ?\nau laboratoire', 'Au calme, avec des chercheurs et de gros appareils. Pas dans le métro.', 'conditions de l’expérience'), ('Quand ?', 'de quelle date ?\ndécembre 2026', 'Le domaine avance vite. Un chiffre vieillit.', 'résultat = conditions + échantillon + date'))):
        s.etape(t, 'Colle une question', x, m=m); s.o(f'q{i}', fiche(a, 236, 72, '#ffe98a', 17), 500, 80 + i * 110, .5, (120, 0))
    s.note = 'Douter n’est pas refuser : ces résultats sont réels, et magnifiques. Il faut juste dire ce qu’ils mesurent.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
