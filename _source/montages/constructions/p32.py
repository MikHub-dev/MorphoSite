"""Projet 32, comment une IA complète une phrase."""
from bib import *
MOTS = ['Le', 'chat', 'mange', 'la', 'souris']; SC = [.5, 3.0, 1.0, .4, 2.8]; COL = [G_, O_, C_, '#9aa0a8', B_]
EX = [math.exp(v) for v in SC]; PO = [e / sum(EX) for e in EX]
pc = lambda v: f'{v*100:.1f} %'.replace('.', ',')

def c1():
    s = Atelier('Le train des mots', table())
    s.mat('Un wagon par mot. À chaque arrêt, on tire le wagon suivant.', ('locomotive', rec(60, 34, C_, 5) + rec(18, 20, C_, 3, x=8, y=-36) + ''.join(rond(8, '#333', x=x, y=20) for x in (-18, 18)), 1), ('wagon-mot', fiche('chat', 80, 40), 8), ('roue de loterie', cadran(34, []) + aiguille(24), 1))
    w = lambda t, c='#fffdf2': fiche(t, 92, 50, c, 20) + rond(9, '#333', '#999', -26, 32) + rond(9, '#333', '#999', 26, 32)
    s.etape('Le début', 'Accroche les premiers mots', '« Le chat mange la… »', m='mots précédents'); [s.o(f'w{i}', w(t), 62 + i * 102, 280, .3 + i * .4, (-80, 0)) for i, t in enumerate(MOTS[:4])]
    s.etape('Les candidats', 'Pèse chaque suite possible', 'Une machine a lu des milliards de phrases. Elle donne une chance à chaque mot.', m='P(mot suivant | mots précédents)'); [s.f(T(150, 62 + i * 40, t, 18, a='end') + rec(v * 5, 26, c, 4, 'none', 162, 43 + i * 40, relief=False) + T(172 + v * 5, 62 + i * 40, f'{v} %', 16, a='start'), .4 + i * .5) for i, (t, v, c) in enumerate((('souris', 52, B_), ('pâtée', 31, V_), ('salade', 6, O_), ('Lune', 1, G_)))]
    s.etape('Le tirage', 'Choisis et accroche', '« souris » gagne cette fois. Une autre fois, ce sera « pâtée ».', m='tirage selon les probabilités'); s.o('w4', w('souris', '#dfeefe'), 470, 280, 1, (0, -170))
    s.etape('On recommence', 'Et le mot d’après ?', 'Le même jeu, avec un wagon de plus. Une page entière s’écrit ainsi.', m='répéter : prédire, ajouter, prédire'); s.o('w5', w('.', '#e9f7ee'), 572, 280, 1.2, (0, -170)); s.lit(570, 110, [(.4, '?'), (1.2, '.'), (3.4, 'Puis'), (4.4, 'il'), (5.4, 'dort')], 26, C_)
    s.note = 'Les pourcentages de cette construction sont inventés pour l’exemple.'
    return s

def c2():
    s = Atelier('La carte au trésor des mots', '<rect width="640" height="400" fill="#f5ecd4"/>' + ''.join(lig(f'M{x},20 V380', '#e4d6b2', 1.5) for x in range(40, 640, 50)) + ''.join(lig(f'M20,{y} H620', '#e4d6b2', 1.5) for y in range(30, 400, 50)))
    s.mat('Range les mots sur une carte : ceux qui se ressemblent habitent côte à côte.', ('carte quadrillée', feuille(90, 80, True), 1), ('punaise', punaise(), 7), ('étiquette', fiche('chat', 60, 32), 7), ('ficelle', ficelle(), 2))
    P = {'chat': (140, 280), 'chien': (210, 230), 'souris': (90, 200), 'voiture': (520, 90), 'vélo': (440, 140), 'pomme': (470, 320), 'pain': (560, 280)}
    s.etape('Les animaux', 'Plante chat, chien, souris', 'Même famille : même quartier.', m='mot ⟼ (2 ; 2,4)'); [s.o(k_, fiche(k_, 84, 34, '#fff', 17, O_) + g(0, 26, punaise()), *P[k_], .4 + i * .6) for i, k_ in enumerate(('chat', 'chien', 'souris'))]
    s.etape('Les autres', 'Plante voiture, vélo, pomme, pain', 'Chaque sujet a son coin.', m='un point = une liste de nombres'); [s.o(k_, fiche(k_, 88, 34, '#fff', 17, c) + g(0, 26, punaise()), *P[k_], .4 + i * .6) for i, (k_, c) in enumerate((('voiture', B_), ('vélo', B_), ('pomme', V_), ('pain', V_)))]
    d = lambda a, b: math.hypot(P[a][0] - P[b][0], P[a][1] - P[b][1])
    s.etape('Les ficelles', 'Mesure deux distances', f'Chat–chien : {d("chat","chien")/50:.1f} carreaux. Chat–voiture : {d("chat","voiture")/50:.1f}.'.replace('.', ',').replace('carreaux,', 'carreaux.')[:-1] + '.', m='distance petite ⟺ sens proche'); [s.tr(f'M{P[a][0]},{P[a][1]+26} L{P[b][0]},{P[b][1]+26}', c, .5 + i * 1.6, 1.4, 460, 5) for i, (a, b, c) in enumerate((('chat', 'chien', V_), ('chat', 'voiture', R_)))]
    s.etape('En grand', 'Imagine des milliers de directions', 'Une carte a deux nombres par point. Un vrai modèle en utilise des milliers.', m='vecteur de ℝᵈ, d ≈ plusieurs milliers'); s.o('v', fiche('chat = (0,12 ; −0,80 ; 0,33 ; … )', 330, 50, '#fffdf2', 19, C_), 320, 355, .6)
    s.note = 'Personne n’a placé ces mots à la main : le modèle a trouvé la carte en lisant.'
    return s

def c3():
    s = Atelier('La chaîne de moules', '<rect width="640" height="400" fill="#f2f0f7"/>')
    s.mat('Une boule de pâte entre, quatre presses la transforment, une étoile sort.', ('tapis roulant', rec(110, 18, '#444', 9) + ''.join(rond(6, '#99a', x=x) for x in (-44, 0, 44)), 1), ('presse', rec(60, 34, 'url(#metal)', 4, y=-30) + rec(14, 24, '#7d828a', 2, x=-7, y=4), 4), ('pâte à modeler', pate_(), 1))
    F = [rond(22, ROSE), rec(42, 42, ROSE, 4), pol('M0,-26 L25,20 H-25Z', ROSE, '#00000055'), pol('M0,-26 L23,-13 V13 L0,26 L-23,13 V-13Z', '#e08bd0', '#00000055'), pol(' '.join(('M' if i == 0 else 'L') + f'{(28 if i%2==0 else 12)*math.sin(i*math.pi/5):.1f},{-(28 if i%2==0 else 12)*math.cos(i*math.pi/5):.1f}' for i in range(10)) + 'Z', J_, '#8a5d12')]
    X = [150, 270, 390, 510]; s.f(rec(610, 26, '#3b4048', 13, x=15, y=280) + ''.join(rond(8, '#9aa0a8', x=x, y=293) for x in range(36, 620, 48)), 0)
    for i, x in enumerate(X): s.f(rec(96, 40, 'url(#metal)', 6, x=x - 48, y=60) + T(x, 87, f'f{"₁₂₃₄"[i]}', 21), 0); s.o(f'p{i}', rec(16, 70, '#7d828a', 3, y=-60) + rec(64, 18, '#5b6068', 3, y=8), x, 160, 0, None)
    s.o('b0', F[0], 50, 254, 0, None)
    def passe(i, t): s.va(f'b{i}', X[i], 254, t, .8); s.va(f'p{i}', X[i], 205, t + .9, .3); s.off(f'b{i}', dt=t + 1.15, dur=.1); s.o(f'b{i+1}', F[i + 1], X[i], 254, t + 1.15, None); s.va(f'p{i}', X[i], 160, t + 1.5, .4)
    s.etape('L’entrée', 'Pose la boule', 'C’est la liste de nombres du mot.', m='entrée x'); s.mot(50, 200, 'mot', .5, ROSE, 17, 6.6)
    s.etape('Une presse', 'Passe sous la première', 'Elle change un peu la forme, puis la passe à la suivante.', m='f₁(x)'); passe(0, .5)
    s.etape('Les autres', 'Continue', 'Aucune presse ne fait tout. C’est leur suite qui est puissante.', m='f₃ ∘ f₂ ∘ f₁ (x)'); passe(1, .4); passe(2, 3.2)
    s.etape('La sortie', 'Récupère l’étoile', 'Un vrai modèle : des dizaines de presses, des milliards de petites vis à régler.', m='sortie = f_L ∘ … ∘ f₂ ∘ f₁ (entrée)'); passe(3, .4); s.va('b4', 596, 254, 2.6, 1.2)
    s.note = 'Changer l’ordre des presses changerait le résultat : la composition n’est pas commutative.'
    return s

def c4():
    s = Atelier('La ronde aux ficelles', '<rect width="640" height="400" fill="#eef7f0"/>')
    s.mat('Cinq enfants, cinq mots. Chacun tient une ficelle vers tous les autres.', ('enfant avec étiquette', g(0, -5, perso(O_), .8), 5), ('ficelle fine', ficelle(), 10), ('grosse corde', corde(-45, 0, 45, 0, 16, w=9), 2))
    P = [(320 + 200 * math.cos(math.radians(a)), 195 + 128 * math.sin(math.radians(a))) for a in (198, 270, 342, 54, 126)]
    s.etape('La ronde', 'Un mot par enfant', 'Le, chat, mange, la, souris.', m='5 sommets'); O_R = [s.o(f'p{i}', perso(COL[i], nom=''), *P[i], .3 + i * .3, e=1.05) for i in range(5)]; [s.f(etiq(P[i][0], P[i][1] + 60 if P[i][1] < 300 else P[i][1] + 60, m, COL[i], 17), .5 + i * .3) for i, m in enumerate(MOTS)]
    s.etape('Les ficelles', 'Relie tout le monde', 'Dix ficelles : personne n’est oublié.', m='5 × 4 ÷ 2 = 10 arêtes'); s.tr(' '.join(f'M{P[i][0]:.0f},{P[i][1]:.0f} L{P[j][0]:.0f},{P[j][1]:.0f}' for i in range(5) for j in range(i)), '#b98d58', .4, 3, 400, 2.5)
    s.etape('« mange » demande', 'Qui m’intéresse ?', 'Qui mange ? Le chat. Quoi ? La souris. Ces deux ficelles grossissent.', m='poids w(i, j)'); [s.tr(f'M{P[2][0]:.0f},{P[2][1]:.0f} L{P[j][0]:.0f},{P[j][1]:.0f}', COL[j], .8 + n * 1.4, 1.2, 420, w_) for n, (j, w_) in enumerate(((1, 13), (4, 11)))]
    s.etape('Les autres', 'Laisse les fines', '« Le » et « la » comptent, mais très peu.', m='chaque mot refait ce choix pour lui-même'); s.o('q', fiche('chat et souris\nsurtout !', 160, 62, '#fff', 19, C_), 550, 56, .6)
    s.note = 'Une page de 500 mots : déjà 125 000 paires. Voilà pourquoi ces machines consomment tant.'
    return s

def c5():
    s = Atelier('La serrure et les cinq clés', table())
    s.mat('« mange » a une serrure. Chaque mot tend sa clé. Plus elle colle, plus le score est haut.', ('serrure', rec(70, 60, 'url(#or)', 6) + rond(9, '#333', y=-6) + rec(8, 22, '#333', 1, x=-4, y=-2, relief=False), 1), ('clé', cle(), 5), ('jauge', rec(20, 70, V_, 4), 5))
    PR = [18, 34, 12, 40, 24]  # profil de la serrure
    import random; rd = random.Random(5); CL = [[max(4, min(46, p + rd.choice((-1, 1)) * e)) for p in PR] for e in (17, 2, 13, 18, 4)]
    kp = lambda pr, col: rond(20, 'none', col, -42, 6, 9) + pol('M-22,0 ' + ' '.join(f'V{-h} H{-22+(i+1)*22}' for i, h in enumerate(pr)) + ' V14 H-22Z', col, '#00000055')
    s.f(pol('M352,60 H474 V100 ' + ' '.join(f'V{150-h} H{462-(i+1)*22}' for i, h in enumerate(PR[::-1])) + ' H352Z', 'url(#or)', '#8a5d12', 2) + T(413, 82, 'mange', 20, '#4a3208') + T(560, 86, 'la serrure :', 15) + T(560, 106, 'sa « requête »', 15), 0)
    def essai(i, dt, garde=False): s.o(f'k{i}', kp(CL[i], COL[i]), 110, 230, dt, (-100, 0)); s.f(etiq(110, 290, MOTS[i], COL[i], 18), dt, dt + 3.2 if not garde else None); s.va(f'k{i}', 374, 154, dt + .6, .8); s.off(f'k{i}', dt=dt + 2.7, dur=.3); s.o(f's{i}', rec(44, SC[i] * 26, COL[i], 3, x=-22, y=-SC[i] * 26) + T(0, -SC[i] * 26 - 8, str(SC[i]).replace('.', ','), 17, COL[i]), 200 + i * 95, 370, dt + 1.7, (0, 30))
    s.f(''.join(T(200 + i * 95, 390, m, 15, COL[i]) for i, m in enumerate(MOTS)), 0)
    s.etape('« Le »', 'Essaie la première clé', 'Elle colle mal : 0,5.', m='score = requête · clé'); essai(0, .4)
    s.etape('« chat »', 'Essaie la suivante', 'Presque parfaite : 3,0 !', m='3,0'); essai(1, .4)
    s.etape('« mange », « la »', 'Essaie les deux suivantes', '1,0, puis 0,4. Bof.', m='1,0 et 0,4', d=8); essai(2, .3); essai(3, 3.7)
    s.etape('« souris »', 'Et la dernière', '2,8 : elle colle très bien aussi.', m='produit scalaire grand ⟺ directions proches'); essai(4, .4)
    s.note = 'En vrai, clé et serrure sont deux listes de nombres : on les multiplie case par case, puis on additionne.'
    return s

def c6():
    s = Atelier('L’amplificateur et la tarte', '')
    s.mat('On gonfle les scores, puis on partage la tarte.', ('briques de score', lego(3), 5), ('pompe (exponentielle)', rec(24, 60, 'url(#metal)', 4) + rec(50, 9, '#333', 3, y=-40), 1), ('tarte', rond(34, '#e8b96a', '#b07a2a') + rond(26, '#f3cf8a', 'none'), 1))
    X = [70 + i * 62 for i in range(5)]
    s.f(lig('M36,340 H360', '#5b6880', 3) + ''.join(T(x, 362, m, 16, c) for x, m, c in zip(X, MOTS, COL)), 0); TT = {}
    s.libre(lambda t: ''.join(f'<rect x="{x-20}" width="40" rx="3" fill="{c}" opacity="0">{appear(t0_ + .4)}{anim("y", [(t0_ + .4, 340 - v * 22), (TT[0] + .6, 340 - v * 22), (TT[0] + 3, 340 - e * 13.5)])}{anim("height", [(t0_ + .4, v * 22), (TT[0] + .6, v * 22), (TT[0] + 3, e * 13.5)])}</rect>' for x, c, v, e in zip(X, COL, SC, EX)))
    s.etape('Les scores', 'Aligne les cinq briques', 'Chat 3,0 et souris 2,8 dépassent un peu.', m='0,5 ; 3,0 ; 1,0 ; 0,4 ; 2,8'); t0_ = s.t; s.f(''.join(T(x, 340 - v * 22 - 8, str(v).replace('.', ','), 16, c) for x, v, c in zip(X, SC, COL)), .6, 6.8)
    s.etape('La pompe', 'Gonfle avec l’exponentielle', 'Les grands s’envolent, les petits restent petits.', m='e³ ≈ 20,1 ; e^0,5 ≈ 1,6'); TT[0] = s.t; s.f(''.join(T(x, 340 - e * 13.5 - 8, f'{e:.1f}'.replace('.', ','), 16, c) for x, e, c in zip(X, EX, COL)), 3.2)
    s.etape('La somme', 'Additionne tout', '42,4 : c’est la tarte entière.', m='Σ e^score ≈ 42,4'); s.o('t', rond(108, '#e8b96a', '#b07a2a', w=4), 505, 190, .5); s.mot(505, 40, 'total 42,4', .9, ENC, 18)
    s.etape('Les parts', 'Coupe les parts', 'Chat 47,4 %, souris 38,8 %. Le reste se partage les miettes.', m='part = e^score ÷ Σ'); a = -math.pi / 2; ordre = [1, 4, 2, 0, 3]
    for n, i in enumerate(ordre):
        b = a + 2 * math.pi * PO[i]; L = [(505 + 100 * math.cos(u), 190 + 100 * math.sin(u)) for u in (a, b)]; mi = (a + b) / 2
        s.f(f'<path d="M505,190 L{L[0][0]:.1f},{L[0][1]:.1f} A100,100 0 0 1 {L[1][0]:.1f},{L[1][1]:.1f}Z" fill="{COL[i]}" stroke="#fff" stroke-width="2"/>' + (T(505 + 56 * math.cos(mi), 190 + 56 * math.sin(mi), pc(PO[i]), 17, '#fff') if PO[i] > .1 else ''), .4 + n * .7)
        if PO[i] < .1: s.f(T((422, 508, 588)[n - 2], 330, f'{MOTS[i]} {pc(PO[i])}', 14, COL[i]), .4 + n * .7)
        a = b
    s.note = '47,4 + 38,8 + 6,4 + 3,9 + 3,5 = 100. Rien ne se perd.'
    return s

def c7():
    s = Atelier('Le sirop de « mange »', table())
    s.mat('Cinq sirops, une recette en pourcentages, un seul verre.', ('petite bouteille', bocal(rec(50, 40, O_, 3, y=0, relief=False), 60, 74), 5), ('grand verre', verre(0, w=60, h=90), 1), ('cuillère', rond(12, 'url(#metal)', x=-28) + rec(60, 6, 'url(#metal)', 2, x=-18, y=-3), 1))
    X = [70 + i * 84 for i in range(5)]
    s.etape('Les sirops', 'Aligne les cinq mots', 'Chacun a sa couleur : son sens, sa « valeur ».', m='valeurs v₁ … v₅'); [s.o(f'b{i}', bocal(rec(46, 50, COL[i], 3, y=-14, relief=False), 62, 78) + T(0, 62, MOTS[i], 16, COL[i]), X[i], 90, .3 + i * .3) for i in range(5)]; s.o('v', verre(0, w=130, h=190), 540, 222, .8)
    s.etape('La recette', 'Colle les pourcentages', 'Ceux de la tarte.', m='poids : somme = 100 %'); [s.f(etiq(X[i], 184, pc(PO[i]), COL[i], 14), .4 + i * .4) for i in range(5)]
    s.etape('Verser', 'Verse selon la recette', 'Beaucoup de chat, beaucoup de souris, une goutte du reste.', m='nouveau = Σ poids × valeur', d=8); y = 312
    for n, i in enumerate((1, 4, 2, 0, 3)): h = PO[i] * 160; y -= h; s.o(f'c{i}', rec(98, h + .6, COL[i], 0, 'none', x=-49, y=0, relief=False), 540, y, .6 + n * 1.3, None); s.va(f'b{i}', 470, 90 if n > 1 else 84, .1 + n * 1.3, .4); s.rot(f'b{i}', 60, .4 + n * 1.3, .2); s.rot(f'b{i}', 0, .9 + n * 1.3, .2); s.va(f'b{i}', X[i], 90, 1 + n * 1.3, .4)
    s.etape('Mélanger', 'Remue', 'Le nouveau « mange » a un goût de chat et de souris. Dans une autre phrase, la recette changerait.', m='poids recalculés à chaque phrase'); mix = '#%02x%02x%02x' % tuple(round(sum(p * int((c.lstrip('#') if c.startswith('#') else 'cccccc')[k_:k_ + 2], 16) for p, c in zip(PO, COL))) for k_ in (0, 2, 4)); s.f(rec(98, 160.5, mix, 0, 'none', x=491, y=152, relief=False), .8); s.o('e', fiche('mange', 100, 40, '#fff', 20, C_), 540, 235, 2)
    s.note = '« Mange » dans « la rouille mange le fer » n’aurait pas du tout le même goût.'
    return s

def c8():
    s = Atelier('Le perroquet très sûr de lui', '<rect width="640" height="400" fill="#eaf5fb"/>')
    s.mat('Il dit le vrai et le faux sur le même ton. À toi d’ouvrir le dictionnaire.', ('perroquet en papier', g(0, 0, perroquet(), .8), 1), ('jauge d’assurance', cadran(30, []) + aiguille(22), 1), ('dictionnaire', livre(V_, 'Dico'), 1), ('tampons', jeton('✓', V_, 17) + g(26, 12, jeton('✗', R_, 17)), 2))
    s.o('r', perroquet(), 90, 230, 0, None, 1.5); s.o('c', cadran(56, []), 90, 80, 0, None); s.f(T(90, 160, 'assurance', 15), 0); s.o('a', aiguille(42), 90, 80, 0, None); s.rot('a', -70, 0, .01)
    s.etape('Une phrase', '« La tour Eiffel est à Paris. »', 'Aiguille au maximum.', m='phrase très probable'); s.o('p', fiche('La tour Eiffel est à Paris.', 330, 62, '#fff', 21), 390, 80, .5, (-100, 60)); s.rot('a', 66, .9, .8)
    s.etape('Une autre', '« Elle mesure 500 mètres. »', 'Aiguille au maximum aussi. Même ton, même aplomb.', m='probable ≠ vrai'); s.rot('a', -20, .2, .4); s.o('q', fiche('Elle mesure 500 mètres.', 330, 62, '#fff', 21), 390, 170, .5, (-100, 0)); s.rot('a', 66, .9, .8)
    s.etape('Vérifier', 'Ouvre le dictionnaire', 'Paris : oui. 500 mètres : non, elle en mesure 330.', m='vérifier = comparer au réel'); s.o('d', livre(V_, 'Dico', 100, 124), 300, 310, .3); s.o('n', fiche('330 mètres', 150, 48, '#e9f7ee', 21, V_), 460, 310, 1.2); s.o('v', jeton('✓', V_, 24), 585, 80, 1.8); s.o('x', jeton('✗', R_, 24), 585, 170, 2.6)
    s.etape('La règle', 'Garde la main', 'Une phrase bien tournée n’est pas une preuve. Lui faire toujours respecter ce qu’on veut reste une question ouverte.', m='hallucination ; alignement'); s.o('m', main_(), 390, 230, .6, (0, 80)); s.mot(520, 378, 'je vérifie', 1.4, C_, 20)
    s.note = 'Astuce : demande-lui ses sources, puis va vraiment les lire.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
