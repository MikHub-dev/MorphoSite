"""Projet 27, protéger ses messages contre l'ordinateur quantique."""
from bib import *
pts = lambda x0, y0, u, a=range(-3, 4), b=range(-3, 4), col='#5b6880', r=4: ''.join(rond(r, col, 'none', x0 + i * u, y0 + j * u) for i in a for j in b)

def c1():
    s = Atelier('Le trou dans le mur du château', '<rect width="640" height="400" fill="#dcecf9"/><path d="M0,330 H640 V400 H0Z" fill="#9cc78a"/>')
    s.mat('La vieille serrure va céder. Il faut une porte d’un tout autre genre.', ('château en carton', rec(70, 60, '#cdb79a', 2) + rec(16, 26, '#5c421a', 6, y=4), 1), ('vieille serrure', cadenas(True), 1), ('nouvelle serrure', rec(44, 44, C_, 6) + pts(0, 0, 13, range(-1, 2), range(-1, 2), '#fff', 3), 1), ('fusée de Shor', g(0, 0, fusee(), .7), 1))
    s.etape('Le château', 'Ferme avec la vieille serrure', 'RSA : multiplier est facile, factoriser est dur.', m='fonction à sens unique'); s.o('c', rec(220, 180, '#cdb79a', 3) + ''.join(rec(30, 24, '#cdb79a', 1, x=-110 + i * 47, y=-114) for i in range(5)) + rec(64, 100, '#7a5a34', 24, y=-10), 330, 240, .3); s.o('k', cadenas(True), 330, 290, 1)
    s.etape('Shor arrive', 'La serrure cède', '!Sur un gros ordinateur quantique, factoriser devient facile.', m='Shor : factoriser en temps polynomial'); s.o('f', fusee(), 70, 120, .3, r=100); s.va('f', 270, 280, 1, 1); s.off('f', dt=2.1); s.off('k', dt=2.1); s.o('ko', cadenas(False), 330, 290, 2.1, None); s.va('ko', 400, 345, 2.6, .5); s.rot('ko', 70, 2.6, .5)
    s.etape('Le cahier des charges', 'Que doit faire la nouvelle ?', 'Facile à ouvrir avec la clé. Dure pour tous les autres, même quantiques.', m='trappe : facile avec la clé seulement'); s.o('l', fiche('avec la clé : facile\nsans la clé : dur\nmême quantique : dur', 210, 92, '#fffdf2', 18), 530, 62, .5)
    s.etape('La candidate', 'Pose une serrure à points', 'Elle ne repose plus sur la multiplication, mais sur un quadrillage de points.', m='réseaux euclidiens'); s.o('n', rec(66, 66, C_, 8) + pts(0, 0, 18, range(-1, 2), range(-1, 2), '#fff', 4), 330, 290, .6)
    s.note = 'Depuis trente ans, personne n’a trouvé de raccourci quantique pour cette serrure-là.'
    return s

def c2():
    s = Atelier('Les pas du carreleur', '<rect width="640" height="400" fill="#f7faf1"/>')
    s.mat('Deux sortes de pas, répétés tant qu’on veut : où peut-on arriver ?', ('flèche rouge', vec(-30, 0, 30, 0, R_, 6), 1), ('flèche bleue', vec(-20, 20, 20, -20, B_, 6), 1), ('gommette', rond(8, '#5b6880', 'none'), 40), ('papier', feuille(80, 84), 1))
    O0 = (300, 220); b1, b2 = (70, 0), (28, -62); P = lambda m, n: (O0[0] + m * b1[0] + n * b2[0], O0[1] + m * b1[1] + n * b2[1])
    s.etape('Les flèches', 'Dessine deux flèches', 'Elles partent du même point.', m='b₁ et b₂'); s.f(rond(8, ENC, '#fff', *O0), .3); s.f(vec(*O0, *P(1, 0), R_, 6), .8); s.f(vec(*O0, *P(0, 1), B_, 6), 1.8)
    s.etape('Un trajet', 'Avance de 2 rouges et 1 bleue', 'Tu arrives sur un point. Pose une gommette.', m='2b₁ + 1b₂'); Q = [P(0, 0), P(1, 0), P(2, 0), P(2, 1)]
    for i in range(3): s.f(vec(*Q[i], *Q[i + 1], '#f0a0a4' if i < 2 else '#9cc3ee', 5), .4 + i * 1); 
    s.o('g', rond(9, C_, '#fff'), *Q[3], 3.6)
    s.etape('Tous les trajets', 'Recommence, avec aussi des pas à l’envers', 'Les gommettes forment un quadrillage régulier, sans fin.', m='{ m b₁ + n b₂ }, m et n entiers'); L = [(m, n) for n in range(-2, 4) for m in range(-5, 6) if 20 < P(m, n)[0] < 625 and 20 < P(m, n)[1] < 385]; [s.f(rond(6, '#5b6880', '#fff', *P(m, n)), .3 + i * .1) for i, (m, n) in enumerate(L)]
    s.etape('Entre les points', 'Essaie d’arriver ailleurs', 'Impossible : pas de demi-pas. Il y a des trous.', m='réseau = ensemble discret'); s.o('x', lig('M-10,-10 L10,10 M10,-10 L-10,10', R_, 6), O0[0] + 49 + 70, O0[1] - 31, .6); s.mot(O0[0] + 210, O0[1] - 31, 'inaccessible', 1.2, R_, 17)
    s.note = 'Les atomes d’un cristal de sel sont rangés exactement comme cela.'
    return s

def c3():
    s = Atelier('Deux cartes du même jardin', bois())
    s.mat('Deux couples de flèches très différents. Et pourtant, les mêmes points.', ('calque « bonne base »', rec(70, 60, '#e9f7ee', 2, V_, relief=False, op=.8) + vec(-16, 14, 12, 14, V_, 4) + vec(-16, 14, -16, -14, V_, 4), 1), ('calque « mauvaise base »', rec(70, 60, '#fdecec', 2, R_, relief=False, op=.8) + vec(-24, 20, 20, -6, R_, 4) + vec(-24, 20, 26, -16, R_, 4), 1), ('gommette', rond(8, '#5b6880', 'none'), 50))
    u = 42; x0, y0 = 90, 330; P = lambda a, b: (x0 + a * u, y0 - b * u)
    s.etape('Le quadrillage', 'Colle des points réguliers', 'Une feuille à petits carreaux.', m='ℤ²'); s.f(rec(430, 330, '#fff', 4, '#b9bfc9', 60, 36, relief=False) + ''.join(rond(5, '#5b6880', 'none', *P(i, j)) for i in range(10) for j in range(8) if P(i, j)[1] > 40), .3)
    s.etape('La bonne base', 'Deux flèches courtes', '(1, 0) et (0, 1) : on voit tout de suite le quadrillage.', m='|b₁| = |b₂| = 1'); s.f(vec(*P(0, 0), *P(1, 0), V_, 6) + vec(*P(0, 0), *P(0, 1), V_, 6), .5)
    s.etape('La mauvaise', 'Deux flèches longues', '(5, 3) et (7, 4) : longues, presque parallèles.', m='(5, 3) et (7, 4)'); s.f(vec(*P(0, 0), *P(5, 3), R_, 5) + T(*[P(5, 3)[0] - 4, P(5, 3)[1] - 14], '(5, 3)', 16, R_), .5); s.f(vec(*P(0, 0), *P(7, 4), R_, 5) + T(P(7, 4)[0] + 34, P(7, 4)[1] - 8, '(7, 4)', 16, R_), 1.6)
    s.etape('La preuve', 'Fabrique une petite flèche avec les longues', '3 fois (5, 3) moins 2 fois (7, 4) donne (1, 1). En continuant, on retrouve tous les points.', m='det = 5 × 4 − 3 × 7 = −1'); s.f(vec(*P(0, 0), *P(1, 1), C_, 6), .8); s.o('f', fiche('3 × (5, 3)\n− 2 × (7, 4)\n= (1, 1)', 124, 92, '#efeafc', 18, C_), 566, 200, 1.4)
    s.note = 'Si le calcul donnait 2 au lieu de −1, un point sur deux serait manqué.'
    return s

def c4():
    s = Atelier('Le plus court chemin dans le noir', '<rect width="640" height="400" fill="#1a2040"/>')
    s.mat('Tu ne vois que deux longues flèches. Un pas minuscule se cache quelque part.', ('lampe de poche', torche(True, 60), 1), ('longue baguette de 5,83 dm', brochette(80), 1), ('très longue baguette de 8,06 dm', brochette(105), 1), ('gommette phosphorescente', rond(9, J_, 'none'), 50))
    u = 34; x0, y0 = 120, 300; P = lambda a, b: (x0 + a * u, y0 - b * u)
    s.etape('Le noir', 'Prends les deux longues baguettes', 'Longueurs : 5,83 et 8,06.', m='√34 et √65'); s.f(rond(7, '#fff', 'none', x0, y0), .2); s.f(vec(x0, y0, *P(5, 3), R_, 6), .6); s.f(vec(x0, y0, *P(7, 4), O_, 6), 1.4)
    s.etape('L’essai', 'Combine au hasard', 'Tu ajoutes, tu retranches… et tu tombes sur des flèches encore longues.', m='m(5, 3) + n(7, 4)')
    for i, (a, b) in enumerate(((12, 7), (2, 1), (9, 5), (-2, -1))): 
        q = P(a, b)
        if q[0] < 625: s.f(vec(x0, y0, *q, '#8f9fd8', 4), .4 + i * 1.3)
    s.etape('Le secret', 'Allume la lumière', 'La flèche la plus courte mesure 1. Rien ne le laissait deviner.', m='plus court vecteur : longueur 1'); s.f(''.join(rond(4, '#ffe27a', 'none', *P(i, j)) for i in range(-3, 15) for j in range(-2, 9) if P(i, j)[1] > 10), .5); s.f(vec(x0, y0, *P(1, 0), '#7ce38b', 8), 2); s.mot(x0 + 20, y0 + 32, 'longueur 1', 2.4, V_, 17)
    s.etape('La recette', 'Il fallait trouver les bons nombres', '3 fois (7, 4) moins 4 fois (5, 3) donne (1, 0). Va le deviner !', m='3 × (7, 4) − 4 × (5, 3) = (1, 0)'); s.o('f', fiche('3 × (7, 4) − 4 × (5, 3) = (1, 0)', 330, 44, '#e9f7ee', 18, V_), 400, 360, .5)
    s.note = 'En dimension 2, Gauss savait déjà le résoudre. En dimension 700, personne ne sait.'
    return s

def c5():
    s = Atelier('Le jardin aux deux plans', '<rect width="640" height="400" fill="#eef7ea"/>')
    s.mat('Tout le monde a le mauvais plan. Toi seul as le bon.', ('mauvais plan (public)', fiche('(5, 3)\n(7, 4)', 80, 56, '#fdecec', 17, R_), 5), ('bon plan (privé)', fiche('(1, 0)\n(0, 1)', 80, 56, '#e9f7ee', 17, V_), 1), ('graine', rond(9, O_), 1), ('gommette', rond(8, '#5b6880', 'none'), 50))
    u = 44; x0, y0 = 60, 330; P = lambda a, b: (x0 + a * u, y0 - b * u); G = ''.join(rond(5, '#5b6880', 'none', *P(i, j)) for i in range(9) for j in range(7))
    s.etape('Les plans', 'Publie le mauvais, cache le bon', 'Le mauvais plan suffit pour poser une graine sur un point.', m='publique : (5, 3), (7, 4). privée : (1, 0), (0, 1)'); s.f(G, .2); s.o('p', fiche('public\n(5, 3) (7, 4)', 140, 62, '#fdecec', 18, R_), 540, 80, .6); s.o('q', fiche('privé\n(1, 0) (0, 1)', 140, 62, '#e9f7ee', 18, V_), 540, 170, 1.4)
    M_ = P(5, 3)
    s.etape('Chiffrer', 'Alice choisit un point, puis décale un peu', 'Le message est le point. Elle ne pose la graine qu’à côté.', m='message + petite erreur'); s.f(vec(*P(0, 0), *M_, R_, 5), .4); s.o('g', rond(10, O_, '#fff'), *M_, 1.6); s.va('g', M_[0] + 13, M_[1] + 9, 2.8, .8)
    s.etape('L’espion', 'Il cherche le point le plus proche', 'Avec ses longues flèches presque parallèles, il se trompe de point.', m='mauvaise base : arrondi raté'); s.f(vec(M_[0] + 13, M_[1] + 9, *P(4, 2), R_, 4) + lig(f'M{P(4,2)[0]-9},{P(4,2)[1]-9} l18,18 m0,-18 l-18,18', R_, 5), .8); s.mot(P(4, 2)[0] + 10, P(4, 2)[1] + 28, 'faux', 1.8, R_, 17)
    s.etape('Bob', 'Avec le bon plan, il arrondit', 'Le point le plus proche saute aux yeux : (5, 3).', m='bonne base : arrondi exact'); s.f(rond(20, 'none', V_, *M_, 5), .6); s.va('g', *M_, 1.2, .8); s.mot(M_[0] - 50, M_[1] - 30, 'trouvé', 1.8, V_, 17)
    s.note = 'Même graine, même jardin : seule la qualité du plan change tout.'
    return s

def c6():
    s = Atelier('Les couloirs qui se multiplient', '')
    s.mat('En deux dimensions, on essaie tout. En cent dimensions, l’Univers n’y suffit pas.', ('rangée de points', ''.join(rond(6, C_, 'none', x) for x in (-24, 0, 24)), 1), ('carré de points', pts(0, 0, 22, range(-1, 2), range(-1, 2), C_, 5), 1), ('cube de points', ''.join(rond(5, C_, 'none', x * 18 + z * 9, y * 18 - z * 7) for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (-1, 0, 1)), 1))
    s.etape('Une dimension', 'Essaie −1, 0 et 1', '3 points à vérifier.', m='3¹ = 3'); s.f(''.join(rond(9, C_, 'none', 100 + (i - 1) * 40, 110) for i in range(3)) + T(100, 200, '3', 28, C_), .4)
    s.etape('Deux', 'Ajoute une direction', '9 points.', m='3² = 9'); s.f(''.join(rond(9, B_, 'none', 290 + (i - 1) * 40, 110 + (j - 1) * 40) for i in range(3) for j in range(3)) + T(290, 200, '9', 28, B_), .4)
    s.etape('Trois', 'Encore une', '27 points.', m='3³ = 27'); s.f(''.join(rond(8, O_, '#fff', 500 + (i - 1) * 40 + k_ * 16, 110 + (j - 1) * 40 - k_ * 13) for k_ in (1, 0, -1) for i in range(3) for j in range(3)) + T(500, 200, '27', 28, O_), .4)
    s.etape('Beaucoup', 'Passe à 700 dimensions', '!Le nombre de points à essayer a plus de 330 chiffres. Même l’ordinateur quantique est perdu.', m='3⁷⁰⁰ ≈ 10³³⁴'); [s.f(rec(w, 22, R_, 2, x=150, y=236 + i * 34) + T(140, 253 + i * 34, n, 15, a='end'), .4 + i * .7) for i, (n, w) in enumerate((('dim 3', 6), ('dim 10', 26), ('dim 50', 130), ('dim 700', 470)))]
    s.note = 'On sait décrire un espace à 700 dimensions sans le voir : ce sont juste des listes de 700 nombres.'
    return s

def c7():
    s = Atelier('Le brouillard sur les additions', '<rect width="640" height="400" fill="#e9eef5"/>')
    s.mat('Des comptes justes trahissent le secret. Des comptes presque justes le protègent.', ('ardoise', rec(90, 60, '#22303a', 5, '#8a5d12') + T(0, 6, 'b = A s', 18, '#fff'), 4), ('dé à petites erreurs', de(1), 1), ('coton (le brouillard)', nuage('#ffffff'), 3))
    L = [('2s + 1t', 11, 1), ('1s + 3t', 13, -1), ('4s + 1t', 19, 1), ('3s + 2t', 18, 0)]
    s.etape('Les comptes', 'Donne des calculs exacts', 'Secret : s = 4, t = 3. On publie les totaux.', m='b = A s')
    for i, (e, v, z) in enumerate(L): s.o(f'l{i}', rec(240, 54, '#22303a', 5, '#8a5d12') + T(-20, 8, e + ' =', 22, '#fff') + '', 170, 64 + i * 74, .3 + i * .4); s.o(f'v{i}', T(0, 8, v, 24, '#ffd84a'), 258, 64 + i * 74, .5 + i * .4)
    s.etape('L’attaque', 'L’espion soustrait deux lignes', 'Quelques lignes suffisent : il trouve s = 4 et t = 3. Système résolu, secret perdu.', m='pivot de Gauss'); s.o('e', perso(N_, nom='espion'), 540, 260, .3, e=1.2); s.mot(480, 120, 's = 4, t = 3', 2, R_, 24, 7.2)
    s.etape('Le brouillard', 'Ajoute −1, 0 ou +1 au hasard', '12 au lieu de 11, 12 au lieu de 13… De toutes petites erreurs.', m='b = A s + e')
    for i, (e, v, z) in enumerate(L): s.off(f'v{i}', dt=.6 + i * .7); s.o(f'w{i}', T(0, 8, v + z, 24, '#ff9d9d' if z else '#ffd84a'), 258, 64 + i * 74, .9 + i * .7, (0, -20)); s.o(f'n{i}', f'<g opacity=".45">{nuage("#fff", .8)}</g>', 336, 60 + i * 74, 1 + i * .7)
    s.etape('L’échec', 'L’espion recommence', 'À chaque soustraction, les erreurs s’ajoutent. Ses résultats se contredisent. Celui qui a la clé, lui, les efface en arrondissant.', m='LWE : apprentissage avec erreurs'); s.mot(480, 120, 's = 4 ? 5 ? 3,6 ?', .8, R_, 24); s.o('f', fiche('avec la clé : on arrondit', 230, 44, '#e9f7ee', 18, V_), 470, 356, 2)
    s.note = 'Rare cas où se tromper exprès, un tout petit peu, rend un système plus sûr.'
    return s

def c8():
    s = Atelier('La porte à deux verrous', table())
    s.mat('Un ancien verrou, un nouveau. Il faut casser les deux pour entrer.', ('verrou classique', cadenas(True), 1), ('verrou ML-KEM', rec(44, 44, C_, 6) + pts(0, 0, 13, range(-1, 2), range(-1, 2), '#fff', 3), 1), ('porte en carton', rec(50, 80, 'url(#cart)', 3, BR), 1))
    s.etape('La porte', 'Pose le verrou classique', 'Éprouvé depuis des dizaines d’années, mais fragile face à Shor.', m='clé 1 : échange classique'); s.o('p', rec(150, 280, 'url(#cart)', 4, BR) + rond(6, J_, '#8a5d12', 54, 20), 180, 180, .2); s.o('k', cadenas(True), 180, 130, .8, e=1.2)
    s.etape('Le nouveau', 'Ajoute ML-KEM', 'Une norme officielle depuis 2024, mais encore jeune.', m='clé 2 : ML-KEM (FIPS 203)'); s.o('n', rec(62, 62, C_, 8) + pts(0, 0, 18, range(-1, 2), range(-1, 2), '#fff', 4), 180, 240, .6)
    s.etape('Le mélange', 'Combine les deux clés', 'La clé finale dépend des deux. En connaître une seule ne sert à rien.', m='clé = combinaison(classique, ML-KEM)'); s.o('a', cle(), 340, 110, .3); s.o('b', cle(C_), 340, 200, .8); s.f(vec(390, 116, 450, 150, C_, 5) + vec(390, 196, 450, 164, C_, 5), 1.4); s.o('c', rond(44, '#e9f7ee', V_, w=4) + cle('url(#or)'), 510, 156, 2, e=1.1)
    s.etape('En vrai', 'Regarde ton navigateur', 'Plusieurs grands navigateurs le font déjà. Tu l’utilises peut-être en ce moment, sans le savoir.', m='chiffrement hybride'); s.o('o', ordi('https, hybride', 180, 110, 17), 470, 330, .5)
    s.note = 'ML-KEM s’appelait Kyber, comme les cristaux des sabres laser.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
