"""Projet 3, un programme que la machine vérifie."""
from bib import *
def forme(k_, r=22, col=B_):
    d = dict(rond=f'<circle r="{r}" fill="{col}" stroke="#0005" stroke-width="2"/>', carre=rec(r * 2, r * 2, col, 3), etoile=pol('M' + ' L'.join(f'{(r*1.15 if i%2==0 else r*.55)*math.sin(i*math.pi/5):.1f},{-(r*1.15 if i%2==0 else r*.55)*math.cos(i*math.pi/5):.1f}' for i in range(10)) + 'Z', col), tri=pol(f'M0,{-r*1.1} L{r*1.1},{r*.85} H{-r*1.1}Z', col))
    return d[k_]

def c1():
    s = Atelier('La boîte à formes qui dit non', table())
    s.mat('Le jouet du tout-petit fait exactement le travail du compilateur : il refuse ce qui n’a pas la bonne forme.', ('boîte en carton', boite(w=90, h=56), 1), ('forme ronde (nombre)', forme('rond'), 2), ('forme en étoile (mot)', forme('etoile', col=O_), 1), ('cutter (avec un adulte)', ciseaux(), 1))
    s.etape('Les trous', 'Découpe deux trous ronds', 'La fonction additionner attend deux nombres. Rond veut dire « nombre » : deux trous ronds, rien d’autre.', m='domaine : Entier × Entier')
    s.o('b', boite('', 300, 120), 320, 258, .2); s.f(g(250, 250, rond(30, '#3a2608')) + g(390, 250, rond(30, '#3a2608')) + T(320, 308, 'additionner', 20, '#4a3208'), 1.6)
    s.etape('Le bon', 'Glisse le 3', 'Le jeton 3 est rond : il passe. Premier argument accepté.', m='3 ∈ Entier')
    s.o('t', forme('rond', 26, V_) + T(0, 8, '3', 24, '#fff'), 250, 90, .3); s.va('t', 250, 250, 2, 1.2); s.mot(130, 250, 'accepté', 3.6, V_)
    s.etape('Le mauvais', 'Essaie d’enfoncer « cinq »', 'C’est un mot, donc une étoile. Elle ne passe pas, même en forçant.\n!Refusé avant même d’appuyer sur « lancer ».', m='« cinq » ∉ Entier')
    s.o('e', forme('etoile', 34, O_) + T(0, 6, 'cinq', 15, '#fff'), 390, 90, .3); s.va('e', 390, 222, 1.6, .8); s.rot('e', 18, 2.4, .2); s.rot('e', -18, 2.7, .2); s.rot('e', 0, 3, .2); s.va('e', 520, 150, 3.4, .8); s.mot(520, 215, 'erreur de type', 4.2, R_)
    s.etape('La correction', 'Remplace par le chiffre 5', 'Un rond marqué 5, et tout s’emboîte. La boîte peut enfin calculer : 8.', m='additionner(3, 5) = 8')
    s.o('c', forme('rond', 26, V_) + T(0, 8, '5', 24, '#fff'), 390, 90, .3); s.va('c', 390, 250, 1.6, 1.1); s.o('r', jeton('8', C_, 28), 320, 360, 3.4, (0, -60))
    s.note = 'La boîte ne sait pas compter : elle vérifie seulement la forme. C’est déjà beaucoup.'
    return s

def c2():
    s = Atelier('Les pièces de puzzle étiquetées', bois())
    pz = lambda t, a, b, col, w=150: pol(f'M{-w/2},-40 H{w/2} V-12 ' + ('l16,0 v24 l-16,0' if b == 'c' else 'a14,14 0 1 1 0,24' if b == 'r' else '') + f' V40 H{-w/2} V12 ' + ('l16,0 v-24 l-16,0' if a == 'c' else 'a14,14 0 1 0 0,-24' if a == 'r' else '') + ' Z', col) + T(0, 6, t, 17, '#fff')
    s.mat('Chaque pièce annonce ce qu’elle accepte à gauche et ce qu’elle rend à droite.', ('pièce de carton', g(0, 0, pz('f', 'r', 'c', B_, 80), .9), 4), ('étiquettes de type', fiche('Entier', 74, 30, '#e8f2fd', 15), 6), ('ciseaux', ciseaux(), 1), ('feutre', g(-25, 25, feutre()), 1))
    s.etape('Les types', 'Choisis une forme par type', 'Encoche ronde : Entier. Encoche carrée : Texte.\nLa forme est l’étiquette de nature de la valeur.', m='types = ensembles : Entier, Texte, Booléen')
    s.o('a', fiche('Entier', 120, 44, '#e8f2fd', 20) + g(90, 0, forme('rond', 16, B_)), 200, 60, .3); s.o('b', fiche('Texte', 120, 44, '#fdf0e2', 20) + g(90, 0, forme('carre', 14, O_)), 420, 60, 1.2)
    s.etape('Les pièces', 'Découpe trois fonctions', '« doubler » : Entier vers Entier. « écrire » : Entier vers Texte. « crier » : Texte vers Texte.', m='f : E → F, départ et arrivée')
    for i, (n, a, b, c) in enumerate((('doubler', 'r', 'r', B_), ('écrire', 'r', 'c', V_), ('crier', 'c', 'c', O_))): s.o(n, pz(n, a, b, c), [130, 320, 510][i], 330 - (i % 2) * 20, .3 + i * 1)
    s.etape('L’assemblage', 'Emboîte de gauche à droite', 'doubler, puis écrire, puis crier : chaque sortie a la forme de l’entrée suivante.', m='arrivée de f = départ de g')
    for i, n in enumerate(('doubler', 'écrire', 'crier')): s.va(n, 150 + i * 150, 190, .4 + i * 1.3, 1)
    s.f(T(40, 198, '7', 30, B_) + T(596, 198, '« 14 ! »', 19, O_), 4.4, 2.2)
    s.etape('L’erreur', 'Essaie un autre ordre', 'crier avant doubler : un carré face à un rond.\n!Les pièces ne s’emboîtent pas. Le compilateur s’arrête là.', m='composition impossible')
    s.off('écrire', dt=.2); s.va('crier', 170, 290, .6, 1); s.va('doubler', 400, 290, 1, 1); s.f(lig('M276,262 L300,318 M300,262 L276,318', R_, 6), 2.6)
    s.note = 'Dans un vrai programme, les étiquettes s’écrivent après deux-points : a: Entier.'
    return s

def c3():
    s = Atelier('Le distributeur logique', table())
    s.mat('Si je mets une pièce et encore une pièce, alors j’obtiens un jus. C’est une phrase logique, et une machine.', ('boîte haute', boite(w=66, h=80), 1), ('pièce', piece('E', 22), 2), ('petite brique de jus', rec(34, 50, O_, 3) + T(0, 6, 'jus', 14, '#fff'), 1), ('carton pour la rampe', carton_(90, 20), 1))
    s.etape('La machine', 'Fabrique la façade', 'Deux fentes en haut, une sortie en bas. Écris la promesse dessus :\n« un entier et un entier donnent un entier ».', m='Entier ∧ Entier ⇒ Entier')
    s.o('m', rec(230, 260, 'url(#cart)', 8, BR, relief=False) + rec(50, 9, '#3a2608', 3, x=-80, y=-96, relief=False) + rec(50, 9, '#3a2608', 3, x=30, y=-96, relief=False) + g(0, -30, fiche('Entier et Entier\ndonnent Entier', 180, 56)) + rec(90, 50, '#3a2608', 5, x=-45, y=62, relief=False), 320, 190, .2)
    s.etape('Un seul', 'Mets une seule pièce', 'Rien ne sort. La promesse demande les deux.\nL’oubli d’un argument est une erreur que le compilateur voit.', m='P ∧ Q est vrai si P et Q le sont')
    s.o('p1', piece('3', 22), 265, 30, .3); s.va('p1', 265, 92, 1.4, .6); s.off('p1', dt=2); s.mot(510, 280, 'il manque un entier', 2.8, R_, fin=3.8)
    s.etape('Les deux', 'Ajoute la seconde', 'Le corps de la machine montre comment on obtient le résultat : a + b.\nLa machine est la démonstration de sa phrase.', m='preuve constructive : on exhibe le résultat')
    s.o('p2', piece('5', 22), 375, 30, .3); s.va('p2', 375, 92, 1.4, .6); s.off('p2', dt=2); s.o('r', piece('8', 26), 320, 276, 3, (0, -30)); s.va('r', 320, 356, 3.9, .8)
    s.etape('La phrase', 'Lis la signature à voix haute', 'additionner(a : Entier, b : Entier) → Entier.\n« Si j’ai un entier et un entier, alors j’ai un entier. »', m='la flèche → se lit « alors »')
    s.o('f', fiche('→  se lit  « alors »', 220, 46, '#efeafc', 20, C_), 140, 345, .5)
    s.note = 'Une machine qui promettrait un éléphant contre deux pièces serait impossible à construire : sa phrase est fausse.'
    return s

def c4():
    s = Atelier('L’enquête de la route mouillée', '<rect width="640" height="230" fill="#e6f2fb"/><rect y="230" width="640" height="170" fill="#8b9098"/><path d="M0,315 H640" stroke="#fff" stroke-width="6" stroke-dasharray="40 30"/>')
    s.mat('Un arrosoir suffit à démontrer qu’une phrase ne se lit pas à l’envers.', ('bac ou plateau', rec(100, 40, '#8b9098', 6), 1), ('arrosoir', pol('M-24,-14 H14 V26 H-24Z M14,10 L40,-14', V_) + lig('M14,8 L38,-14', V_, 7) + lig('M-24,-8 q-18,16 0,30', V_, 5), 1), ('coton pour le nuage', nuage(), 1), ('fiche', fiche('P ⇒ Q', 80, 40), 4))
    pluie = ''.join(f'<path d="M{x},120 l-6,16" stroke="{B_}" stroke-width="3" stroke-linecap="round"><animate attributeName="d" values="M{x},110 l-6,16;M{x-40},228 l-6,16" dur=".{6+x%3}s" repeatCount="indefinite"/></path>' for x in range(210, 480, 22))
    s.etape('La règle', 'Fais pleuvoir', 'S’il pleut (P), la route est mouillée (Q). Vrai à tous les coups.', m='P ⇒ Q')
    s.f(g(340, 80, nuage('#aab6c6', 2.6)) + pluie, .3, 6.2, 'pl'); s.f('<ellipse cx="320" cy="290" rx="200" ry="30" fill="#5fa8d8" opacity=".55"/>', 1.5, None, 'fl'); s.o('r1', fiche('s’il pleut, alors c’est mouillé', 280, 38, '#e9f7ee', 18, V_), 320, 370, 1.5)
    s.etape('L’envers', 'Arrose sans pluie', 'La route est mouillée, le ciel est bleu.\n!« Si c’est mouillé, il pleut » est faux. Un seul contre-exemple suffit.', m='la réciproque Q ⇒ P peut être fausse')
    s.o('a', pol('M-34,-20 H20 V36 H-34Z', V_) + lig('M20,14 L58,-18', V_, 9) + lig('M-34,-12 q-24,20 0,42', V_, 6) + ''.join(lig(f'M{62+i*6},{-8+i*4} l10,22', B_, 3) for i in range(3)), 180, 170, .4, (-90, 0)); s.off('r1', dt=.3); s.o('r2', fiche('si c’est mouillé, il pleut', 260, 38, '#fdecec', 18, R_) + lig('M-120,0 H120', R_, 3), 320, 370, 2.4)
    s.etape('La route sèche', 'Laisse sécher', 'Route sèche ? Alors il ne pleut pas. Impossible autrement.', m='non Q ⇒ non P : la contraposée')
    s.off('a', 'fl', dt=.4, dur=1.4); s.o('so', soleil(28), 540, 70, 1.2); s.off('r2', dt=.3); s.o('r3', fiche('si c’est sec, il ne pleut pas', 280, 38, '#e9f7ee', 18, V_), 320, 370, 2)
    s.etape('Les jumelles', 'Retourne la fiche', 'Au recto, la règle. Au verso, la contraposée. C’est la même information, dite autrement.', m='(P ⇒ Q) ⇔ (non Q ⇒ non P)')
    s.o('r4', fiche('s’il pleut, alors c’est mouillé', 280, 38, '#e9f7ee', 18, V_), 320, 270, .6); s.o('q', jeton('⇕', V_, 20), 320, 320, 1.8)
    s.note = 'En maths, on prouve souvent la contraposée parce qu’elle est plus facile.'
    return s

def c5():
    s = Atelier('Les tuyaux qui se raccordent', table())
    tu = lambda n, d1, d2, col: pol(f'M-70,{-d1} H-20 L20,{-d2} H70 V{d2} H20 L-20,{d1} H-70Z', col) + pol(f'M-70,{-d1} H-20 L20,{-d2} H70 V{d2} H20 L-20,{d1} H-70Z', 'url(#rel)', 'none') + rec(10, d1 * 2 + 10, col, 2, x=-75) + rec(10, d2 * 2 + 10, col, 2, x=65) + T(0, 6, n, 16, '#fff')
    s.mat('Le diamètre joue le rôle du type. Deux tuyaux de même diamètre : la bille passe.', ('tube de carton large', tube(90, 44), 2), ('tube de carton fin', tube(90, 20), 2), ('réducteur en papier', g(0, 0, tu('', 24, 12, O_), .6), 2), ('bille', bille(R_, 14), 1), ('ruban adhésif', adhesif(), 1))
    s.etape('Les tuyaux', 'Prépare deux raccords', 'f va de P vers Q, g va de Q vers R. Q est le diamètre commun.', m='f : P → Q et g : Q → R')
    s.o('f', tu('f', 34, 20, B_), 150, 100, .3); s.o('g', tu('g', 20, 28, V_), 480, 100, 1.2); s.f(T(66, 108, 'P', 22) + T(244, 108, 'Q', 22) + T(388, 108, 'Q', 22) + T(574, 108, 'R', 22), 2.4, 4.2)
    s.etape('Le raccord', 'Emboîte f et g', 'Même diamètre des deux côtés : un tour de ruban, et c’est étanche.', m='arrivée de f = départ de g')
    s.va('f', 240, 200, .5); s.va('g', 385, 200, .5); s.f(rec(26, 60, '#e8d9a8', 3, '#b59d56', 300, 170, relief=False), 2)
    s.etape('La bille', 'Lance la bille', 'Elle entre en P et sort en R, sans qu’on voie le passage par Q.\nLe tuyau entier est une nouvelle fonction.', m='g ∘ f : P → R')
    s.o('b', bille(R_, 13), 60, 200, .4, (-60, 0)); s.va('b', 170, 200, 1.2, .7); s.off('b', dt=1.8, dur=.1); s.on('b', dt=3, dur=.1); s.va('b', 520, 200, 3, .1); s.va('b', 585, 200, 3.2, .7); s.mot(312, 280, 'g ∘ f', 4, C_, 22)
    s.etape('Le mauvais', 'Force un autre diamètre', '!Une fuite au raccord : ici le programme serait refusé.\nDeux preuves aussi ne s’enchaînent que si la conclusion de l’une est l’hypothèse de l’autre.', m='(P ⇒ Q) et (Q ⇒ R) donnent (P ⇒ R)')
    s.o('h', tu('h', 40, 24, O_), 385, 345, .4, (120, 0)); s.o('f2', tu('f', 34, 20, B_), 238, 345, .4, (-100, 0)); s.f(''.join(g(311 + d, y, goutte(6)) for d, y in ((-6, 316), (4, 380), (8, 306))), 2)
    s.note = 'L’ordre d’écriture surprend : dans g ∘ f, c’est f qui agit en premier.'
    return s

def c6():
    s = Atelier('Le tampon du correcteur', bois())
    s.mat('Joue le compilateur : tu lis une copie ligne par ligne, tampon en main.', ('copie à vérifier', feuille(66, 84) + ''.join(lig(f'M-24,{y} H20', '#999', 2) for y in (-24, -10, 4, 18)), 1), ('tampon « OK »', rec(16, 30, BR, 6, y=-34) + rec(44, 16, BR, 4, y=-6), 1), ('tampon « erreur »', rec(16, 30, R_, 6, y=-34) + rec(44, 16, R_, 4, y=-6), 1), ('liste des types', fiche('3 : Entier\nx : Texte', 92, 54, size=14), 1))
    L = ['a : Entier', 'b : Entier', 'a + b : Entier', 'total = additionner(3, 5)', 'total = additionner(3, "cinq")']
    s.etape('La copie', 'Écris un programme sur la feuille', 'Une ligne, une affirmation. Chaque ligne doit découler des précédentes, comme dans une démonstration.', m='une preuve = une suite de lignes justifiées')
    s.o('p', feuille(330, 300) + ''.join(T(-145, -98 + i * 50, l, 18, '#23314a', 500, 'start') for i, l in enumerate(L)), 200, 200, .2); s.o('t', fiche('mes types\n3, 5 : Entier\n"cinq" : Texte\n+ : E × E → E', 190, 120, size=17), 500, 100, 1.6)
    s.etape('La lecture', 'Tamponne ligne par ligne', 'a est un entier, b aussi, donc a + b aussi. Tu ne calcules rien : tu vérifies.', m='inférence : des prémisses à la conclusion')
    for i in range(4): s.f(g(385, 98 + i * 50, f'<g transform="rotate(-8)">{fiche("OK", 54, 32, "#e9f7ee", 19, V_, V_)}</g>'), .5 + i * 1.4)
    s.etape('Le refus', 'La dernière ligne', '"cinq" est du texte. L’addition exige un entier.\n!Refusé, avec le numéro de la ligne.', m='"cinq" n’est pas une preuve du type Entier')
    s.f(g(400, 300, f'<g transform="rotate(-8)">{fiche("ERREUR", 104, 34, "#fdecec", 19, R_, R_)}</g>') + lig('M52,316 H350', R_, 3), .8)
    s.etape('Le miroir', 'Relis avec deux paires de lunettes', 'Côté logique : énoncé, démonstration. Côté programme : type, programme.\nLes deux colonnes disent la même chose.', m='Curry, Howard, Lambek : proposition ↔ type, preuve ↔ programme')
    s.o('m', fiche('énoncé  ↔  type\npreuve  ↔  programme', 205, 76, '#efeafc', 17, C_), 530, 215, .5)
    s.note = 'Vérifier une preuve est facile, la trouver est difficile : c’est pourquoi la machine vérifie et l’humain cherche.'
    return s

def c7():
    s = Atelier('Le pont solide qui va au mauvais endroit', '<rect width="640" height="400" fill="#e6f2fb"/><path d="M0,230 H190 V400 H0Z M450,230 H640 V400 H450Z" fill="#7bb86f"/><path d="M190,360 H450 V400 H190Z" fill="#5fa8d8"/>')
    s.mat('Un pont en bâtonnets peut réussir tous les tests de solidité et ne servir à rien.', ('bâtonnet de bois', ''.join(g(0, y, rec(96, 10, 'url(#bois)', 5, '#9a7338', relief=False)) for y in (-16, 0, 16)), 20), ('attache parisienne', piece('', 11), 12), ('petite voiture', voiture(), 1), ('poids', masse('1 kg'), 1))
    pont = lig('M-150,0 H150 M-150,-60 H150 M-150,0 L-100,-60 L-50,0 L0,-60 L50,0 L100,-60 L150,0', '#c79a55', 11) + ''.join(rond(5, '#8a5d12', 'none', x, y) for x, y in ((-150, 0), (-100, -60), (-50, 0), (0, -60), (50, 0), (100, -60), (150, 0)))
    s.etape('Le pont', 'Assemble des triangles', 'Chaque jonction est vérifiée : pas d’attache oubliée, pas de bâton trop court.\nC’est le contrôle des types.', p='le triangle ne se déforme pas', m='cohérence de l’assemblage')
    s.o('p', pont, 320, 232, .3, (0, -90))
    s.etape('Le test', 'Pose le poids', 'Il tient. Le compilateur dit « tout va bien ».', p='chaque barre travaille en traction ou en compression')
    s.o('m', masse('1 kg', 60, 50), 320, 198, .5, (0, -120)); s.mot(320, 60, 'compile : OK', 2.6, V_, 20)
    s.etape('Le bug', 'Fais rouler la voiture', 'Elle traverse sans souci, puis tombe sur une pancarte.\n!On voulait aller à l’école, pas à la piscine.', m='type correct n’implique pas programme correct')
    s.off('m', dt=.2); s.o('v', voiture(), 60, 212, .5, (-80, 0)); s.va('v', 540, 212, 1.6, 2.6); s.f(rec(8, 60, BR, 2, x=580, y=170) + g(580, 158, fiche('piscine', 92, 34, '#fdf0e2', 17)), .3)
    s.etape('La leçon', 'Écris aussi ce que tu veux', 'Ajoute une fiche « le pont mène à l’école » et teste-la.\nLes types garantissent la solidité, pas la destination.', m='compile ⇒ types cohérents, et rien de plus')
    s.o('f', fiche('solide : garanti\nbon endroit : à tester', 230, 66, '#fffdf2', 19), 320, 110, .6)
    s.note = 'additionner(a, b) qui rendrait a − b compile parfaitement : les types sont bons, le calcul non.'
    return s

def c8():
    s = Atelier('L’aiguillage qui interdit l’accident', '<rect width="640" height="400" fill="#dfeccf"/>')
    s.mat('Deux trains, une seule voie. Fabrique un verrou qui rend la collision impossible, pas seulement rare.', ('rail en carton', carton_(100, 16) + lig('M-46,-3 H46 M-46,3 H46', G_, 2), 6), ('petit train', voiture(B_), 2), ('jeton unique', jeton('voie', J_, 24, N_, 13), 1), ('fiche de règles', fiche('règle 1', 80, 40), 2))
    ra = lambda d: lig(d, '#7a6248', 20) + lig(d, '#dfeccf', 12) + lig(d, '#5b6068', 14, 'stroke-dasharray="3 9"') + lig(d, '#c5c9ce', 3)
    s.etape('La voie', 'Pose les rails', 'Deux voies se rejoignent en une seule, puis repartent. L’accident n’est possible qu’au milieu.', m='états du système')
    s.f(ra('M0,120 H130 C190,120 190,200 250,200 H400 C460,200 460,120 520,120 H640'), .3); s.f(ra('M0,280 H130 C190,280 190,200 250,200 H400 C460,200 460,280 520,280 H640'), 1.2)
    s.etape('Les règles', 'Écris deux règles', 'Un : il n’existe qu’un seul jeton.\nDeux : sans jeton, on n’entre pas sur la voie commune.', m='axiomes : les règles de départ')
    s.o('r1', fiche('1. un seul jeton', 190, 40, size=18), 130, 40, .3); s.o('r2', fiche('2. pas de jeton,\npas de passage', 190, 56, size=18), 130, 355, 1.4); s.o('j', jeton('voie', J_, 26, N_, 14), 325, 130, 2.6)
    s.etape('Le jeu', 'Fais rouler les deux trains', 'Le bleu prend le jeton et passe. Le rouge attend, car le jeton n’est plus là.\nPuis on échange.', m='invariant : au plus un train au milieu', d=9)
    s.o('b', voiture(B_), 60, 112, .2, None); s.o('t', voiture(R_), 60, 272, .2, None); s.va('j', 120, 60, 1, .6); s.suit('b', [(130, 112), (190, 150), (250, 192), (400, 192), (460, 150), (520, 112), (600, 112)], 1.8, 2.6); s.va('t', 125, 272, 1.6, .8); s.va('j', 325, 130, 4.4, .5); s.va('j', 255, 345, 5, .6); s.suit('t', [(190, 235), (250, 192), (400, 192), (460, 235), (520, 272), (600, 272)], 5.8, 2.5)
    s.etape('La preuve', 'Déduis, sans essayer', 'Un seul jeton, donc un seul train au milieu, donc jamais de collision.\nOn n’a pas testé mille cas : on les a tous couverts.', m='règles ⟹ théorème')
    s.o('p', fiche('collision impossible :\ndémontré', 230, 66, '#e9f7ee', 20, V_), 420, 345, .8)
    s.note = 'La ligne 14 du métro parisien a été construite ainsi, avec une méthode de preuve appelée B.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
