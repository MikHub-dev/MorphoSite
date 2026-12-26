"""Projet 19, échanger un secret devant tout le monde (RSA)."""
from bib import *
def horl(r, n, marque=None, col=C_):
    o = rond(r, '#fdfdf8', '#444', w=3)
    for i in range(n): a = 2 * math.pi * i / n; o += T(f'{r*.84*math.sin(a):.1f}', f'{-r*.84*math.cos(a)+5:.1f}', i, 17 if n < 15 else 12, col if i == marque else ENC)
    return o

def c1():
    s = Atelier('La carte postale trop bavarde', '<rect width="640" height="400" fill="#e8f0f6"/>')
    s.mat('Tout ce que tu envoies passe sous les yeux de l’espion. La clé aussi.', ('boîte fermée à clé', boite('secret', 80, 56), 1), ('clé', cle(), 1), ('espion', g(0, -5, perso('#444a55'), .8), 1), ('deux amis', g(-18, -5, perso(C_), .7) + g(18, -5, perso(B_), .7), 1))
    s.etape('La route', 'Place Alice, Bob et l’espion', 'L’espion est au milieu : Wi-Fi public, satellite, tout le monde écoute.', m='canal public'); s.o('a', perso(C_, nom='Alice'), 70, 240, .3, e=1.2); s.o('b', perso(B_, nom='Bob'), 570, 240, .7, e=1.2); s.o('e', perso('#444a55', nom='espion'), 320, 110, 1.1, e=1.1); s.f(lig('M110,300 H530', '#9aa7b8', 5, 'stroke-dasharray="12 9"'), 1.6)
    s.etape('La boîte', 'Alice envoie une boîte fermée', 'L’espion la voit passer, mais il ne peut pas l’ouvrir. Bob non plus.', m='chiffrer'); s.o('c', boite('secret', 80, 56), 130, 270, .3); s.va('c', 480, 270, 1.4, 3)
    s.etape('La clé', 'Alice envoie la clé', '!L’espion la copie au passage. Le secret est fichu.', m='même clé des deux côtés : clé symétrique'); s.o('k', cle(), 130, 220, .3); s.va('k', 320, 220, 1, 1.4); s.o('k2', cle(), 385, 110, 2.8, (-60, 100)); s.va('k', 480, 210, 3.4, 1.4)
    s.etape('L’idée', 'Il faut deux clés différentes', 'Une pour fermer, que tout le monde peut avoir. Une pour ouvrir, qui ne voyage jamais.', m='clé publique ≠ clé privée'); s.off('k', 'k2', 'c', dt=.2); s.o('f', fiche('publique : ferme', 190, 46, '#e9f7ee', 19, V_), 220, 356, .6); s.o('g', fiche('privée : ouvre', 190, 46, '#fdecec', 19, R_), 430, 356, 1.4)
    s.note = 'Cette idée n’a que cinquante ans : 1976. Avant, il fallait toujours se rencontrer.'
    return s

def c2():
    s = Atelier('Les cadenas ouverts de Bob', table())
    s.mat('Fermer un cadenas : un clic. L’ouvrir sans la clé : bonne chance.', ('cadenas ouvert', cadenas(False), 5), ('la seule clé', cle(), 1), ('boîte', boite('', 80, 56), 1), ('lettre', enveloppe('5'), 1))
    s.etape('La distribution', 'Bob donne des cadenas ouverts', 'À tout le monde, même à l’espion. Il garde la clé dans sa poche.', m='clé publique distribuée'); s.o('b', perso(B_, nom='Bob'), 560, 250, .2, e=1.2); s.o('k', cle(), 590, 170, .6)
    for i in range(4): s.o(f'c{i}', cadenas(False), 500, 200, .8 + i * .2, None); s.va(f'c{i}', 90 + i * 100, 70, 1 + i * .5, 1.2)
    s.etape('Le clic', 'Alice ferme la boîte', 'Elle glisse son message, prend un cadenas, clic.', m='chiffrer : facile'); s.o('a', perso(C_, nom='Alice'), 60, 250, .2, e=1.2); s.o('m', enveloppe('5', 60, 40), 190, 190, .6); s.va('m', 190, 280, 1.4, .8); s.o('bo', boite('', 120, 78), 190, 278, .4); s.off('m', dt=2.2); s.va('c0', 190, 262, 2.4, 1); s.off('c0', dt=3.4); s.o('cf', cadenas(True), 190, 262, 3.4, None)
    s.etape('L’impuissance', 'Même Alice ne peut plus l’ouvrir', 'Elle n’a que le cadenas, pas la clé. L’espion non plus.', m='sans la clé : très difficile'); s.o('x', lig('M-22,-22 L22,22 M22,-22 L-22,22', R_, 8), 190, 262, 1); s.off('x', dt=3.5); s.va(['bo', 'cf'], 440, 278, 4, 1.6)
    s.etape('La clé', 'Bob ouvre', 'La seule clé du monde qui marche n’a jamais voyagé.', m='déchiffrer avec la clé : facile'); s.va('k', 440, 200, .4, 1); s.off('cf', dt=1.8); s.o('co', cadenas(False), 440, 262, 1.8, None); s.o('m2', enveloppe('5', 70, 46), 440, 150, 2.8, (0, 60))
    s.note = 'Le petit cadenas de ton navigateur vient de là.'
    return s

def c3():
    s = Atelier('La ficelle autour de l’horloge', '<rect width="640" height="400" fill="#f7f3ea"/>')
    s.mat('Enroule une longue ficelle autour d’une horloge à 33 heures. Seul le bout compte.', ('horloge à 33 heures', horl(40, 12), 1), ('ficelle de 125 cases', ficelle(), 1), ('punaise', punaise(), 1))
    s.etape('L’horloge', 'Dessine 33 heures', 'De 0 à 32. Après 32 vient 0.', m='ℤ/33ℤ'); s.o('h', horl(150, 33, 26, R_), 220, 200, .3); s.o('a', aiguille(100, O_), 220, 200, 1, None)
    s.etape('La ficelle', 'Enroule 125 cases', 'Trois tours complets, et il en reste un bout.', m='125 = 3 × 33 + 26', d=8); s.rot('a', 125 / 33 * 360, .5, 6.4); s.lit(510, 130, [(.5 + i * 6.4 / 25, str(i * 5)) for i in range(26)], 48, C_); s.lit(510, 190, [(.4, 'tour 1'), (2.2, 'tour 2'), (3.9, 'tour 3'), (5.6, 'reste')], 22)
    s.etape('Le reste', 'Lis où tombe le bout', 'Sur 26. On oublie les tours, on garde le reste.', m='125 ≡ 26 (mod 33)'); s.o('p', punaise(), 220 + 126 * math.sin(26 / 33 * 2 * math.pi), 200 - 126 * math.cos(26 / 33 * 2 * math.pi), .5); s.o('f', fiche('125 ≡ 26', 170, 54, '#fdecec', 26, R_), 510, 270, 1.4)
    s.etape('L’oubli', 'Essaie 26, 59, 92 et 125', 'Tous tombent au même endroit. Impossible de deviner d’où l’on vient.', m='même reste ⟺ même classe'); s.lit(510, 350, [(.6, '26'), (1.8, '26, 59'), (3, '26, 59, 92'), (4.2, '26, 59, 92, 125')], 22, C_)
    s.note = 'Tu calcules modulo 12 depuis longtemps : 10 h + 5 h = 3 h.'
    return s

def c4():
    s = Atelier('L’atelier des clés', bois())
    s.mat('Deux nombres premiers secrets, un tableau de carreaux, et une petite recherche.', ('carreau', rec(24, 24, B_, 2), 33), ('étiquette rouge « secret »', fiche('secret', 76, 34, '#fdecec', 16, R_), 3), ('étiquette verte « public »', fiche('public', 76, 34, '#e9f7ee', 16, V_), 2))
    x0, y0, u = 50, 70, 30
    s.etape('Le rectangle', 'Pose 3 rangées de 11', '3 et 11 sont premiers. Le rectangle a 33 carreaux.', m='n = p × q = 3 × 11 = 33'); s.libre(lambda t: ''.join(f'<g opacity="0">{appear(t + .3 + i * .1)}{rec(u - 3, u - 3, B_, 3, x=x0 + (i % 11) * u, y=y0 + (i // 11) * u)}</g>' for i in range(33))); s.mot(215, 46, '11 (secret)', 3.6, R_, 16); s.mot(420, 114, '3 (secret)', 4, R_, 16)
    s.etape('Le secret', 'Enlève une rangée et une colonne', 'Il reste 2 × 10 = 20 carreaux. Ce nombre doit rester caché.', m='φ = (p − 1)(q − 1) = 20'); s.f(rec(11 * u, u, '#f4ead8', 0, 'none', x0 - 1, y0 + 2 * u - 1, relief=False, op=.8) + rec(u, 2 * u, '#f4ead8', 0, 'none', x0 + 10 * u - 1, y0 - 1, relief=False, op=.8), .6); s.mot(215, 190, 'φ = 20 (secret)', 1.8, R_, 18)
    s.etape('L’inverse', 'Trouve 3 × ? qui fait 1 sur l’horloge de 20', '3, 6, 9, 12, 15, 18, 21 : et 21, c’est 1 ! Donc d = 7.', m='3 × 7 = 21 ≡ 1 (mod 20)'); s.o('h', horl(78, 20, 1, R_), 530, 170, .2); s.o('a', aiguille(50, O_), 530, 170, .5, None, r=0)
    for i in range(1, 8): s.rot('a', 54 * i, .6 + i * .7, .5)
    s.etape('Les étiquettes', 'Sépare public et privé', 'Tout le monde reçoit 33 et 3. Bob garde 7, et brûle le brouillon.', m='publique (33 ; 3), privée (33 ; 7)'); s.o('p', fiche('public\nn = 33, e = 3', 190, 68, '#e9f7ee', 20, V_), 160, 310, .5); s.o('q', fiche('privé\nd = 7', 190, 68, '#fdecec', 20, R_), 430, 310, 1.4)
    s.note = 'En vrai, p et q ont plus de 300 chiffres chacun.'
    return s

def c5():
    s = Atelier('Le cube de 125 dés', '')
    s.mat('Construis 5 × 5 × 5, puis range par paquets de 33. Le reste est le message chiffré.', ('petit cube', cube(36, C_), 125), ('sachet de 33', rec(56, 60, '#dff1fb', 6, '#7fa9c4', relief=False) + T(0, 8, '33', 20, B_), 3), ('enveloppe', enveloppe('26'), 1))
    s.etape('Le message', 'Aligne 5 cubes', 'Le message secret, c’est 5.', m='m = 5')
    q = lambda i, j, k_: (150 + (i - j) * 17, 260 + (i + j) * 10 - k_ * 21)
    for i in range(5): s.o(f'a{i}', cube(38, C_), *q(i, 4, 0), .3 + i * .3)
    s.etape('La puissance', 'Construis un cube de côté 5', '5 × 5 × 5 = 125 petits cubes.', m='5³ = 125')
    s.off(*[f'a{i}' for i in range(5)], dt=.6)
    s.libre(lambda t: ''.join(f'<g opacity="0">{appear(t + .4 + k_ * .9 + j * .15)}' + ''.join(g(*q(i, j, k_), cube(38, C_)) for i in range(5)) + '</g>' for k_ in range(5) for j in range(5)))
    s.etape('Les paquets', 'Range par 33', 'Trois sachets pleins, il reste 26 cubes.', m='125 − 3 × 33 = 26')
    for i in range(3): s.o(f's{i}', rec(76, 84, '#dff1fb', 8, '#7fa9c4', relief=False) + ''.join(rec(9, 9, C_, 1, x=-32 + (k_ % 6) * 11, y=-24 + (k_ // 6) * 11, relief=False) for k_ in range(33)) + T(0, 60, '33', 18, B_), 330 + i * 100, 90, .4 + i * .7)
    s.o('r', ''.join(rec(14, 14, O_, 2, x=-68 + (k_ % 9) * 16, y=-24 + (k_ // 9) * 16, relief=False) for k_ in range(26)) + T(0, 48, 'reste : 26', 20, O_), 430, 230, 2.8)
    s.etape('L’envoi', 'Envoie 26', 'L’espion voit 26, il connaît 33 et 3. Revenir à 5 ? Il est coincé.', m='c = 5³ mod 33 = 26'); s.o('e', enveloppe('26', 120, 76), 430, 340, .6); s.va('e', 560, 340, 2, 1.4)
    s.note = 'Avec 33, on peut encore essayer les 33 possibilités. Avec 600 chiffres, non.'
    return s

def c6():
    s = Atelier('Les sauts de Bob', '<rect width="640" height="400" fill="#eef3fb"/>')
    s.mat('26 à la puissance 7 ? Quatre petites multiplications suffisent.', ('carte nombre', fiche('26', 60, 44, size=22), 6), ('tampon « carré »', rec(40, 40, C_, 6) + T(0, 8, 'x²', 20, '#fff'), 1), ('horloge à 33 heures', horl(40, 12), 1))
    s.etape('Le carré', 'Mets 26 au carré', '26 × 26 = 676. Sur l’horloge de 33 : 16.', m='676 = 20 × 33 + 16'); s.o('a', fiche('26', 100, 60, '#fff', 30, O_), 90, 90, .3); s.f(vec(150, 90, 240, 90, C_, 6) + T(195, 74, 'au carré', 15, C_), 1.2); s.o('b', fiche('26² : 16', 130, 60, '#fff', 26, B_), 320, 90, 2)
    s.etape('Encore', 'Mets 16 au carré', '16 × 16 = 256. Sur l’horloge : 25.', m='256 = 7 × 33 + 25'); s.f(vec(392, 90, 470, 90, C_, 6) + T(430, 74, 'au carré', 15, C_), .4); s.o('c', fiche('26⁴ : 25', 130, 60, '#fff', 26, V_), 548, 90, 1.2)
    s.etape('L’assemblage', '7 = 4 + 2 + 1', 'Multiplie 25, 16 et 26, en réduisant à chaque fois : 25 × 16 donne 4, puis 4 × 26 = 104 donne 5.', m='26⁷ = 26⁴ × 26² × 26'); s.f(''.join(lig(f'M{x},124 L320,220', '#9aa7b8', 4) for x in (90, 320, 548)), .3); s.lit(320, 256, [(.8, '25 × 16 = 400 : 4'), (3, '4 × 26 = 104 : 5')], 28, C_)
    s.etape('Le retour', 'Bob lit 5', 'Exactement le message d’Alice. Ce n’est pas un hasard, c’est un théorème.', m='(mᵉ)ᵈ ≡ m : Fermat et Euler'); s.o('r', fiche('5', 90, 80, '#e9f7ee', 48, V_), 320, 336, .6)
    s.note = 'Même avec un exposant de 600 chiffres, cette astuce ne demande que quelques milliers d’étapes.'
    return s

def c7():
    s = Atelier('Les peintures impossibles à démêler', table())
    s.mat('Mélanger deux couleurs : une seconde. Les séparer : jamais.', ('pot de peinture bleue', gobelet(B_, 56, 60), 1), ('pot de peinture jaune', gobelet(J_, 56, 60), 1), ('cuillère', rec(70, 7, G_, 3) + '<ellipse cx="38" rx="13" ry="9" fill="#c5c9ce" stroke="#555"/>', 1), ('carreau (pour vérifier)', rec(24, 24, B_, 2), 91))
    s.etape('À l’endroit', 'Mélange', 'Bleu et jaune donnent du vert. Comme 3 × 11 = 33 : immédiat.', m='multiplier : facile', d=6); s.o('b', gobelet(B_, 70, 76, '3'), 90, 270, .2); s.o('j', gobelet(J_, 70, 76, '11'), 190, 270, .5); s.f(vec(240, 270, 290, 270, C_, 6), 1.2); s.o('v', gobelet(V_, 80, 84, '33'), 350, 266, 1.8)
    s.etape('À l’envers', 'Retrouve les deux couleurs', 'Quels nombres ont donné 91 ? Essaie de ranger 91 carreaux en rectangle parfait.', m='factoriser : essais successifs'); s.o('q', gobelet('#7aa05a', 80, 84, '91'), 560, 266, .3); s.lit(320, 60, [(.6, '91 ÷ 2 ? non'), (1.8, '91 ÷ 3 ? non'), (3, '91 ÷ 5 ? non'), (4.2, '91 ÷ 7 = 13 !')], 28, C_)
    s.etape('En grand', 'Allonge les nombres', 'Chaque chiffre de plus multiplie les essais.', m='nombre d’essais ≈ √n'); 
    for i, (n, t) in enumerate((('4 chiffres', 26), ('10 chiffres', 110), ('20 chiffres', 330))): s.o(f't{i}', rec(t, 22, R_, 3, x=0), 200, 96 + i * 30, .4 + i * .9, (-60, 0)); s.f(T(190, 113 + i * 30, n, 15, a='end'), .4 + i * .9)
    s.etape('600 chiffres', 'Imagine', '!Tous les ordinateurs classiques de la Terre n’y arriveraient pas en un temps raisonnable. C’est là-dessus que repose le secret.', m='sécurité = difficulté de factoriser'); s.o('f', fiche('600 chiffres : hors de portée', 290, 46, '#fdecec', 20, R_), 320, 358, .6)
    s.note = 'Une machine d’un autre genre pourrait changer la donne : c’est le projet 26.'
    return s

def c8():
    s = Atelier('Les deux petites horloges', '')
    s.mat('Une grande horloge à 33 heures, ou deux petites à 3 et 11 heures : c’est pareil, en plus rapide.', ('horloge à 3 heures', horl(40, 3), 1), ('horloge à 11 heures', horl(40, 11), 1), ('horloge à 33 heures', horl(40, 12), 1))
    s.etape('Découper', 'Coupe 26 en deux restes', '26 donne 2 sur l’horloge de 3, et 4 sur celle de 11.', m='26 ≡ 2 (mod 3), 26 ≡ 4 (mod 11)'); s.o('h3', horl(80, 3), 120, 130, .3); s.o('h11', horl(100, 11), 370, 130, .7); s.o('a3', aiguille(44, R_), 120, 130, 1, None); s.o('a11', aiguille(60, B_), 370, 130, 1, None); s.rot('a3', 240, 1.6, 1.2); s.rot('a11', 4 / 11 * 360, 3, 1.4)
    s.etape('Calculer', 'Fais tourner les petites', '2⁷ donne 2 sur la première. 4⁷ donne 5 sur la seconde. De tout petits nombres !', m='2⁷ = 128 ≡ 2 (mod 3), 4⁷ ≡ 5 (mod 11)'); s.rot('a3', 240 + 360 * 2, .6, 2); s.rot('a11', 5 / 11 * 360 + 360 * 2, 2.8, 2.4)
    s.etape('Chercher', 'Quel nombre donne 2 et 5 ?', 'Un seul entre 0 et 32 : c’est 5.', m='x ≡ 2 (mod 3) et x ≡ 5 (mod 11)'); s.f(''.join(rec(17, 26, '#e9f7ee' if x == 5 else ('#e8f2fd' if x % 11 == 5 else ('#fdecec' if x % 3 == 2 else '#fff')), 2, '#b9bfc9', 38 + x * 17, 270, relief=False) + T(46.5 + x * 17, 288, x, 11) for x in range(33)), .4); s.f(T(320, 322, 'rouge : reste 2 sur 3, bleu : reste 5 sur 11', 14, '#5b6880'), 1.2); s.f(vec(38 + 5.5 * 17, 344, 38 + 5.5 * 17, 300, V_, 5), 2.6)
    s.etape('Le gain', 'Compare', 'Deux calculs avec des nombres deux fois plus courts : environ quatre fois plus rapide.', m='théorème chinois : ℤ/33ℤ ≅ ℤ/3ℤ × ℤ/11ℤ'); s.o('f', fiche('4 fois\nplus rapide', 120, 70, '#efeafc', 20, C_), 560, 130, .6)
    s.note = 'Le nom vient d’un problème de comptage de soldats, posé en Chine il y a plus de 1 500 ans.'
    return s

def c9():
    s = Atelier('Le sceau de cire', table())
    s.mat('À l’envers, la serrure devient une signature : seul Bob peut faire ce sceau, tout le monde peut le vérifier.', ('lettre', enveloppe(''), 1), ('sceau de Bob (clé privée)', rec(16, 44, 'url(#bois)', 4, '#9a7338', y=-40, relief=False) + rond(18, R_, y=8) + T(0, 14, 'B', 16, '#fff'), 1), ('loupe publique', loupe(), 1), ('bougie de cire', g(0, 0, bougie(), .8), 1))
    sc = rond(24, R_, '#7d1f2c') + rond(17, 'none', '#7d1f2c', w=2) + T(0, 8, 'B', 24, '#ffd9d9')
    s.etape('Signer', 'Bob presse son sceau', 'Il transforme le message 5 avec sa clé privée 7 : cela donne 14.', m='s = 5⁷ mod 33 = 14'); s.o('b', perso(B_, nom='Bob'), 70, 250, .2, e=1.2); s.o('l', enveloppe('5', 180, 116), 270, 210, .5); s.o('t', rec(20, 60, 'url(#bois)', 4, '#9a7338', y=-64, relief=False) + rond(24, R_), 270, 90, 1.2); s.va('t', 270, 218, 2, .7); s.o('s', sc, 270, 222, 2.8, None); s.va('t', 270, 60, 3, .8); s.off('t', dt=4)
    s.etape('Envoyer', 'Le message part avec son sceau', 'N’importe qui peut le lire. Ce n’est pas le but de le cacher.', m='on envoie (5 ; 14)'); s.va(['l'], 450, 210, .5, 1.6); s.va('s', 450, 222, .5, 1.6)
    s.etape('Vérifier', 'Regarde avec la clé publique', '14³ redonne 5 : seul Bob a pu fabriquer ce 14.', m='14³ = 2 744 ≡ 5 (mod 33)'); s.o('v', perso(V_, nom='tout le monde'), 590, 250, .2, e=1.1); s.o('p', loupe(34, '#cfeaf988'), 590, 150, .8); s.va('p', 460, 222, 1.4, 1.2); s.mot(450, 110, '14³ donne 5 : c’est bien Bob', 3, V_, 18)
    s.etape('Falsifier ?', 'L’espion change 5 en 6', '!Le sceau ne correspond plus : 14³ donne toujours 5, pas 6. La fraude saute aux yeux.', m='sᵉ ≢ 6'); s.o('x', fiche('6 ?', 70, 40, '#fdecec', 22, R_), 380, 290, .6); s.mot(450, 350, 'signature refusée', 1.8, R_, 19)
    s.note = 'En pratique, on signe un résumé du message, appelé empreinte.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8, c9]
