"""Projet 28, prouver qu'on a 18 ans sans dire son âge."""
from bib import *
def carte_id(w=200, h=126): return rec(w, h, '#e6eef8', 10, '#5b7fa8', relief=False) + rec(48, 60, '#fff', 4, '#9ab', x=-w / 2 + 14, y=-26, relief=False) + g(-w / 2 + 38, 8, perso(B_), .55) + T(0, -h / 2 + 24, 'CARTE D’IDENTITÉ', 13, '#345') + ''.join(T(-22, -10 + i * 24, t, 13, a='start') for i, t in enumerate(('Léo Martin', '12/03/2007', 'Lyon')))

def c1():
    s = Atelier('Le carton à une seule fenêtre', '<rect width="640" height="400" fill="#f3f0fa"/>')
    s.mat('Le vigile n’a besoin que d’un oui. Cache tout le reste.', ('fausse carte d’identité', g(0, 0, carte_id(), .5), 1), ('carton troué', rec(90, 60, 'url(#cart)', 4, BR) + rec(40, 14, '#fff', 2, y=0, relief=False), 1), ('ciseaux', ciseaux(), 1))
    s.etape('La carte', 'Montre ta carte entière', 'Il voulait savoir « majeur ? ». Il connaît maintenant ton nom, ta date et ta ville.', m='information révélée : beaucoup'); s.o('c', carte_id(300, 190).replace('font-size="13"', 'font-size="19"'), 200, 190, .3); s.o('v', perso(N_, nom='vigile'), 560, 240, .8, e=1.4)
    s.etape('Le trop', 'Entoure ce qui ne le regarde pas', 'Trois informations de trop.', m='nécessaire : 1 bit'); s.f(''.join(f'<rect x="{172}" y="{163+i*24}" width="126" height="22" rx="6" fill="none" stroke="{R_}" stroke-width="3"/>' for i in range(3)), .6)
    s.etape('Le cache', 'Pose un carton dessus', 'Tout disparaît, sauf une petite fenêtre.', m='on ne garde que la réponse'); s.o('k', rec(320, 210, 'url(#cart)', 6, BR), 200, 190, .4, (0, -200))
    s.etape('La fenêtre', 'N’affiche que « plus de 18 ans : oui »', 'Mais pourquoi te croirait-il ? C’est tout le problème du projet.', m='un seul bit : oui ou non'); s.o('o', fiche('plus de 18 ans : OUI', 230, 50, '#e9f7ee', 20, V_), 200, 190, .5); s.o('q', fiche('Preuve ?', 100, 40, '#fff', 18), 560, 150, 2)
    s.note = 'Une information donnée ne se reprend jamais : autant en donner le moins possible.'
    return s

def c2():
    s = Atelier('Où est Charlie ?', '<rect width="640" height="400" fill="#eef7ea"/>')
    s.mat('Prouve que tu l’as trouvé, sans montrer où il est.', ('grande image pleine de monde', feuille(90, 70) + ''.join(g(-30 + i * 15, -10 + (i % 2) * 16, perso([B_, V_, O_, C_, J_][i]), .3) for i in range(5)), 1), ('très grand carton', rec(100, 70, 'url(#cart)', 3, BR), 1), ('ciseaux', ciseaux(), 1))
    import random; rd = random.Random(3); P = [(60 + (i % 13) * 42 + rd.randint(-8, 8), 70 + (i // 13) * 58 + rd.randint(-6, 6)) for i in range(65)]; ci = 34
    s.etape('L’image', 'Cherche le bonhomme rouge', 'Soixante-cinq personnages. Tu l’as vu, pas ton ami.', m='P : « je sais où il est »'); s.f(rec(580, 330, '#fff', 4, '#b9bfc9', 30, 30, relief=False) + ''.join(g(x, y, perso(R_ if i == ci else [B_, V_, O_, C_, J_][i % 5]), .5) for i, (x, y) in enumerate(P)), .3)
    s.etape('Preuve bavarde', 'Pointer du doigt', 'Il te croit… mais il connaît la réponse. Le jeu est fini.', m='une démonstration qui dit tout'); s.o('d', main_(), P[ci][0], P[ci][1] + 50, .6, (0, 80)); s.off('d', dt=4.6)
    s.etape('Preuve muette', 'Glisse l’image sous un énorme carton', 'Le carton est bien plus grand que l’image : impossible de savoir où elle se trouve dessous.', m='une autre démonstration de P'); x, y = P[ci]; s.o('k', f'<path d="M-900,-700 H900 V700 H-900Z M-14,-17 V24 H14 V-17Z" fill="#c9a673" fill-rule="evenodd"/><rect x="-14" y="-17" width="28" height="41" fill="none" stroke="#7d5a2a" stroke-width="3"/>', x, y, .4, (0, -420))
    s.etape('Convaincu', 'Montre par le petit trou', 'Il voit le bonhomme, donc tu l’as trouvé. Il ne sait toujours pas où.', m='P ⇒ Q : plusieurs preuves possibles'); s.f(rond(40, 'none', V_, round(x), round(y) + 4, 6), .5); s.o('f', fiche('trouvé, mais où ? mystère', 260, 46, '#e9f7ee', 19, V_), 320, 340, 1.4)
    s.note = 'Cet exemple vient de vrais chercheurs en cryptographie, qui l’utilisent pour expliquer leur métier.'
    return s

def c3():
    s = Atelier('La grotte en boîte à chaussures', '<rect width="640" height="400" fill="#57503f"/>')
    s.mat('Deux couloirs, une porte au fond. Qui connaît le code sort toujours du bon côté.', ('boîte à chaussures', boite('', 90, 56), 1), ('porte à code', rec(12, 44, R_, 2), 1), ('figurine', g(0, -5, perso(C_), .8), 2), ('pièce', piece('P'), 1))
    cx, cy = 280, 190; r = 118
    s.etape('La grotte', 'Fabrique un anneau avec une porte', 'La porte du fond ne s’ouvre qu’avec le code.', m='deux chemins : gauche, droite'); s.f(f'<ellipse cx="{cx}" cy="{cy}" rx="{r+40}" ry="{r+20}" fill="none" stroke="#e9dcc0" stroke-width="62"/>' + rec(60, 90, '#e9dcc0', 0, 'none', cx - 30, cy + 110, relief=False) + T(cx - 200, 30, 'gauche', 17, '#fff') + T(cx + 200, 30, 'droite', 17, '#fff'), .3); s.o('p', rec(12, 62, R_, 2), cx, cy - r - 20, 1); s.o('v', perso(N_, nom=''), 520, 350, 1.4, e=.9); s.f(T(570, 356, 'vérifieur', 15, '#fff'), 1.6)
    G = lambda a: (cx + (r + 40) * math.cos(math.radians(a)), cy + (r + 20) * math.sin(math.radians(a)))
    s.etape('Tu entres', 'Choisis un côté en secret', 'Le vérifieur tourne le dos.', m='choix caché'); s.o('m', perso(C_), cx, 360, .2, e=.7); s.suit('m', [G(90)] + [G(a) for a in range(110, 251, 14)], .8, 3)
    s.etape('L’ordre', '« Ressors à droite ! »', 'Tu ouvres la porte avec le code et tu sors à droite. Sans le code, tu serais coincé une fois sur deux.', m='tricheur : 1 chance sur 2', d=8); s.o('b', fiche('À droite !', 110, 40, '#fff', 18), 540, 270, .3); s.off('p', dt=2, a=.2); s.suit('m', [G(a) for a in range(260, 451, 10)] + [(cx, 362)], 1.4, 4.4); s.off('b', dt=6.4)
    s.etape('Vingt fois', 'Recommencez', 'Un tricheur gagne une fois sur deux, puis sur quatre, puis sur huit… Au bout de 20 essais : une chance sur un million.', m='(1/2)²⁰ ≈ 1 sur 1 000 000'); s.f(rec(96, 180, '#3f3a2e', 6, 'none', 532, 60, relief=False), .2); s.lit(580, 90, [(.4 + i * .5, f'essai {i+1 if i<9 else 20}') for i in range(10)], 17, '#fff'); s.libre(lambda t: ''.join(f'<rect x="{538+i*8.6:.1f}" width="7" y="{225-110*.5**(i)}" height="{110*.5**i:.1f}" fill="{R_}" opacity="0">{appear(t + .4 + i * .5)}</rect>' for i in range(10)))
    s.note = 'Et le code ? Le vérifieur ne l’a jamais entendu. C’est la « grotte d’Ali Baba », imaginée en 1989.'
    return s

def c4():
    s = Atelier('Le tabouret à trois pieds', table())
    s.mat('Enlève un pied : tout s’écroule. Une bonne preuve a exactement trois qualités.', ('assise', rec(90, 14, 'url(#bois)', 4, '#9a7338', relief=False), 1), ('pied', rec(12, 70, 'url(#bois)', 3, '#9a7338', relief=False), 3), ('étiquette', fiche('muette', 74, 34), 3))
    X = [215, 320, 425]; N = [('complète', V_, 'Le vrai passe toujours', 'Si tu as 18 ans, la preuve réussit à chaque fois.', 'complétude'), ('solide', B_, 'Le faux ne passe jamais', 'Si tu ne les as pas, tu échoues, sauf un coup de chance infime.', 'solidité'), ('muette', C_, 'Rien d’autre ne sort', 'Le vérifieur n’apprend ni ton âge, ni ton nom.', 'divulgation nulle')]
    for i, (n, c, t, x, m) in enumerate(N): s.etape(n.capitalize(), t, x, m=m); s.o(f'p{i}', rec(22, 170, c, 5), X[i], 235, .4, (0, 100)); s.o(f'e{i}', fiche(n, 96, 38, '#fff', 18, c), X[i], 240, 1.2)
    s.etape('Debout', 'Pose l’assise', 'Les trois ensemble : une preuve à divulgation nulle de connaissance.', m='complétude + solidité + divulgation nulle'); s.o('a', rec(300, 30, 'url(#bois)', 8, '#9a7338', relief=False), 320, 138, .5, (0, -80)); s.o('p', perso(O_), 320, 76, 1.4, (0, -60), e=1.05)
    s.note = 'Montrer sa carte est complet et solide, mais pas muet du tout.'
    return s

def c5():
    s = Atelier('L’enveloppe au carbone', table())
    s.mat('Pierre, feuille, ciseaux par téléphone : comment jouer sans que l’autre triche ?', ('enveloppe', enveloppe(''), 2), ('papier', fiche('pierre', 70, 40), 2), ('cire à cacheter', rond(16, R_, '#7d1f2c'), 2))
    s.etape('Le choix', 'Écris ton coup en secret', 'Pierre.', m='secret'); s.o('p', fiche('pierre', 110, 56, '#fff', 22, C_), 170, 110, .4); s.o('e', enveloppe('', 190, 120), 170, 250, .9)
    s.etape('Le sceau', 'Enferme-le et scelle', 'Tout le monde voit l’enveloppe. Personne ne peut lire, et toi, tu ne peux plus changer.', m='c = Engager(secret)'); s.va('p', 170, 250, .5, .9); s.off('p', dt=1.4); s.o('s', rond(20, R_, '#7d1f2c') + rond(13, 'none', '#7d1f2c', w=2), 170, 260, 2)
    s.etape('L’autre joue', 'Il annonce « ciseaux »', 'Il ne peut pas profiter de ton choix : il ne le connaît pas.', m='c public, secret caché'); s.o('f', fiche('ciseaux', 120, 56, '#fff', 22, O_), 470, 170, .6, (120, 0))
    s.etape('L’ouverture', 'Ouvre l’enveloppe', 'Pierre ! Il vérifie que le sceau est intact : tu n’as pas triché. Tu gagnes.', m='ouvrir puis vérifier : c = Engager(« pierre »)'); s.off('s', dt=.6); s.o('q', fiche('pierre', 110, 56, '#fff', 22, C_), 170, 250, 1, None); s.va('q', 170, 130, 1.1, 1); s.mot(320, 60, 'pierre gagne', 2.6, V_, 22)
    s.note = 'En informatique, la cire est une fonction de hachage : changer une lettre donne un sceau tout différent.'
    return s

def c6():
    s = Atelier('Le guichet au rideau', '<rect width="640" height="400" fill="#eef3fb"/>')
    s.mat('La carte reste derrière le rideau. Seul un ticket « vrai » passe par la fente.', ('téléphone', g(0, 0, telephone('', 74, 130), .62), 1), ('carte d’identité', g(0, 0, carte_id(), .5), 1), ('rideau', rec(60, 70, C_, 2) + ''.join(lig(f'M{x},-34 V34', '#4b34a0', 2) for x in (-18, 0, 18)), 1), ('ticket', fiche('vrai', 60, 34, '#e9f7ee', 17, V_), 1))
    s.etape('Le coffre', 'Range la carte dans le téléphone', 'Elle n’en sortira pas.', m='donnée privée'); s.o('t', telephone('', 190, 330), 140, 200, .3); s.o('c', g(0, 0, carte_id(), .8), 140, 130, 1.2, (0, -100))
    s.etape('Le calcul', 'Pose la question à la carte', '2007 + 18 = 2025. En décembre 2026, c’est bon.', m='date de naissance ≤ aujourd’hui − 18 ans'); s.lit(140, 240, [(.6, '2007 + 18'), (2.2, '= 2025 ≤ 2026'), (3.8, 'vrai')], 21, C_)
    s.etape('Le rideau', 'Fabrique la preuve', 'Le téléphone transforme le calcul en un objet mathématique que n’importe qui peut vérifier.', m='preuve(« âge ≥ 18 » calculé sur la pièce)'); s.o('r', rec(30, 360, C_, 2) + ''.join(lig(f'M{x},-178 V178', '#4b34a0', 2) for x in (-7, 0, 7)), 310, 200, .4, (0, -380)); s.o('k', fiche('preuve', 100, 46, '#e9f7ee', 19, V_), 140, 310, 1.6)
    s.etape('Le ticket', 'Envoie seulement la preuve', 'Le site vérifie : oui. Il ne reçoit ni ton nom, ni ta date.', m='vérifier(preuve) = oui'); s.va('k', 430, 310, .5, 2); s.o('w', ordi('majeur : oui', 210, 130, 20), 510, 210, .3); s.va('k', 430, 340, 3, .8)
    s.note = 'Le site ne peut même pas savoir si deux visites viennent de la même personne.'
    return s

def c7():
    s = Atelier('L’urne transparente', table())
    s.mat('On voit que ta boule est entrée. On ne voit pas sa couleur.', ('urne transparente', bocal(), 1), ('boule emballée', bille('#c5c9ce', 14), 10), ('ticket numéroté', fiche('n° 4', 60, 34), 10), ('balance', g(0, -20, plateaux() + fleau(60), .5), 1))
    s.etape('Le bulletin', 'Emballe ta boule', 'Rouge ou bleue, personne ne le sait. Garde le numéro.', m='vote chiffré + reçu')
    for i in range(5): s.o(f'b{i}', bille('#b9bfc9', 20) + T(0, 7, i + 1, 17, ENC), 70 + i * 60, 90, .3 + i * .3)
    s.o('u', bocal('', 170, 180), 500, 215, .6)
    s.etape('L’urne', 'Dépose-la', 'Tout le monde compte : cinq boules pour cinq votants.', m='liste publique des bulletins chiffrés'); P = [(455, 284), (500, 284), (545, 284), (478, 246), (522, 246)]; [s.va(f'b{i}', *P[i], .4 + i * .8, .8) for i in range(5)]
    s.etape('Ta boule', 'Vérifie ton numéro', 'La 4 est bien là. Mais même le directeur ignore ce qu’elle contient.', m='vérifiable par chacun'); s.f(rond(28, 'none', V_, *P[3], 5), .6); s.o('t', fiche('mon ticket : n° 4', 180, 44, '#fff', 18), 170, 200, .4)
    s.etape('Le total', 'Ouvre le résultat, pas les boules', '3 rouges, 2 bleues. Une preuve garantit que ce total est juste, sans ouvrir une seule boule.', m='preuve(total = somme des bulletins)'); s.o('r', fiche('3 rouges, 2 bleues\npreuve vérifiée', 220, 66, '#e9f7ee', 19, V_), 170, 290, .6)
    s.note = 'Astuce mathématique : certains chiffrements permettent d’additionner sans déchiffrer.'
    return s

def c8():
    s = Atelier('Deux boîtes noires', table())
    s.mat('Une boîte fermée cache. Une boîte fermée sur une balance prouve.', ('boîte opaque', boite('?', 80, 56, '#5b6880', 26, '#fff'), 2), ('balance', g(0, -20, plateaux() + fleau(60), .5), 1), ('masse d’un kilo', masse('1 kg'), 1))
    bn = lambda: boite('?', 90, 64, '#5b6880', 30, '#fff')
    s.etape('Chiffrer', 'Ferme une boîte', '« Tu ne peux pas lire. » Et si elle était vide ? Tu ne le sauras pas.', m='confidentialité'); s.o('a', bn(), 110, 280, .4); s.mot(110, 214, 'je cache', 1.2, G_, 18)
    s.etape('Le doute', 'Secoue-la', 'Elle peut contenir n’importe quoi. Cacher n’est pas prouver.', m='aucune garantie'); [s.rot('a', a, .4 + i * .3, .25) for i, a in enumerate((8, -8, 8, -8, 0))]; s.mot(110, 370, 'vide ? pleine ?', 2, R_, 18)
    s.etape('Prouver', 'Pose l’autre sur une balance', 'Face à elle, un kilo. La balance est à plat : la boîte pèse exactement un kilo.', m='confidentialité + garantie'); s.o('p', plateaux(), 430, 180, .2); s.o('f', lambda: fleau(130, f'<g transform="translate(0 28)">{g(0, 0, bn(), .75)}</g>', f'<g transform="translate(0 30)">{masse("1 kg", 60, 46)}</g>'), 430, 180, .6); s.rot('f', -8, 1.2, .5); s.rot('f', 4, 1.8, .5); s.rot('f', 0, 2.4, .6)
    s.etape('Sans ouvrir', 'Compare les deux phrases', '« Tu ne peux pas lire » contre « tu ne peux pas lire, mais tu peux être sûr ».', m='chiffrement ≠ preuve à divulgation nulle'); s.mot(430, 60, 'je cache et je prouve', .8, V_, 22)
    s.note = 'Certaines cryptomonnaies l’utilisent : montants cachés, mais comptes justes.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
