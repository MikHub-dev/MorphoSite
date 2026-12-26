"""Projet 23, voir l'intérieur d'un corps sans l'ouvrir."""
from bib import *

def c1():
    s = Atelier('La lampe et les calques gris', '<rect width="640" height="400" fill="#1a2040"/>')
    s.mat('Empile des calques devant une lampe. La lumière qui reste raconte l’épaisseur.', ('lampe de poche', torche(True, 60), 1), ('calque gris', rec(16, 70, '#7f8799', 2, op=.7), 6), ('feuille blanche (capteur)', rec(10, 80, '#fff', 1), 1))
    s.etape('La lampe', 'Éclaire la feuille', 'Rien au milieu : lumière maximale.', p='intensité I₀'); s.o('l', torche(False), 60, 180, .2); s.o('c', rec(14, 200, '#fff', 2), 590, 180, .5); s.f(rec(470, 40, '#ffe27a', 0, 'none', 104, 160, relief=False, op=.85), 1)
    s.etape('La peau', 'Glisse un calque', 'Un peu de lumière est absorbée.', p='absorption'); s.f(rec(250, 40, '#1a2040', 0, 'none', 332, 160, relief=False, op=.3), .8); s.o('k0', rec(30, 130, '#9aa3b5', 3, op=.75), 320, 180, .3)
    s.etape('L’os', 'Ajoute trois calques serrés', 'L’os en absorbe beaucoup plus. Il ne sort presque plus rien.', m='mesure = somme des densités traversées'); s.f(rec(150, 40, '#1a2040', 0, 'none', 432, 160, relief=False, op=.68), 1.2); [s.o(f'k{i}', rec(18, 130, '#e8e4d8', 3, op=.85), 380 + i * 20, 180, .3 + i * .3) for i in range(1, 4)]
    s.etape('Le nombre', 'Lis le capteur', 'Un seul nombre pour tout le trajet. Il ne dit pas où étaient les calques, seulement combien.', m='∫ densité le long du rayon'); s.o('f', fiche('total : 1 + 3 = 4', 190, 48, '#fffdf2', 20), 500, 330, .6)
    s.note = 'Sur une radio, les os paraissent blancs parce que le film y reçoit moins de rayons.'
    return s

def c2():
    s = Atelier('Les ombres chinoises menteuses', '<rect width="640" height="400" fill="#2a2440"/>')
    s.mat('Un cylindre fait une ombre ronde ou carrée. Une seule ombre ne suffit pas.', ('boîte de conserve', rec(50, 60, 'url(#cyl)', 6), 1), ('lampe', torche(True, 60), 2), ('écran de papier', rec(70, 60, '#fbf3df', 2), 2))
    s.etape('L’objet', 'Pose un objet mystère', 'Caché dans une boîte, on ne voit que ses ombres.', m='objet en trois dimensions'); s.o('o', rec(90, 100, '#8b7fb8', 4) + T(0, 12, '?', 42, '#fff'), 300, 190, .4)
    s.etape('Première ombre', 'Éclaire de côté', 'Un carré ! C’est donc un cube ? Pas sûr.', m='projection selon x'); s.o('l1', torche(True, 90), 130, 190, .3); s.o('e1', rec(120, 130, '#fbf3df', 2) + rec(70, 80, '#2a2440', 0), 530, 190, 1)
    s.etape('Deuxième ombre', 'Éclaire d’en haut', 'Un disque ! Ce n’est ni un cube, ni une boule.', m='projection selon z'); s.o('l2', torche(True, 70), 300, 45, .3, r=90); s.o('e2', rec(130, 96, '#fbf3df', 2) + '<circle r="38" fill="#2a2440"/>', 300, 340, 1)
    s.etape('Croiser', 'Combine les deux', 'Carré de côté, rond du dessus : c’est une boîte de conserve.', m='plusieurs angles ⟶ une seule solution'); s.off('o', dt=.6); s.o('c', '<path d="M-38,-40 V40 A38,12 0 0 0 38,40 V-40" fill="url(#cyl)" stroke="#555"/><ellipse cy="-40" rx="38" ry="12" fill="#dfe4ea" stroke="#555"/>', 300, 190, 1, None)
    s.note = 'Un scanner prend environ mille ombres, tout autour du corps.'
    return s

def grille4(v, x0, y0, c=90, col='#fff'): return ''.join(rec(c, c, col, 0, '#5b6880', x0 + (i % 2) * c, y0 + (i // 2) * c, 2.5, False) + T(x0 + (i % 2) * c + c / 2, y0 + (i // 2) * c + c / 2 + 12, t, 34) for i, t in enumerate(v))
def c3():
    s = Atelier('Les quatre boîtes et les fils', bois())
    s.mat('Quatre boîtes fermées. On ne peut peser que des paires.', ('boîte fermée', boite('?', 60, 44), 4), ('balance', g(0, -20, plateaux() + fleau(60), .5), 1), ('fil (un rayon)', ficelle(), 4))
    x0, y0, c = 230, 90, 90; s.etape('Les boîtes', 'Pose quatre boîtes en carré', 'Des poids inconnus : a, b, c et d.', m='4 inconnues'); s.f(grille4('abcd', x0, y0), .3)
    s.etape('En ligne', 'Pèse les deux lignes', 'En haut : 10. En bas : 6.', m='a + b = 10, c + d = 6'); s.f(lig('M190,135 H440', R_, 5, 'opacity=".7"'), .5); s.mot(490, 135, '10', 1.2, R_, 26); s.f(lig('M190,225 H440', O_, 5, 'opacity=".7"'), 2); s.mot(490, 225, '6', 2.8, O_, 26)
    s.etape('En colonne', 'Pèse la colonne de gauche', '9.', m='a + c = 9'); s.f(lig('M275,60 V300', B_, 5, 'opacity=".7"'), .5); s.mot(275, 330, '9', 1.2, B_, 26)
    s.etape('En diagonale', 'Pèse en travers', 'a et d ensemble : 8. Quatre équations pour quatre inconnues.', m='a + d = 8'); s.f(lig('M200,60 L440,300', V_, 5, 'opacity=".7"'), .5); s.mot(480, 330, '8', 1.2, V_, 26)
    s.note = 'Avec seulement les lignes et les colonnes, il manquerait une information : essaie !'
    return s

def c4():
    s = Atelier('Le jeu des masses', table())
    s.mat('Remplace, simplifie, trouve. Puis vérifie avec une mesure de plus.', ('grille de la question 3', grille([['a', 'b'], ['c', 'd']], 30, 16), 1), ('petite carte', fiche('a − 2', 70, 36), 4), ('gomme', rec(50, 26, ROSE, 5), 1))
    x0, y0, c = 50, 60, 90
    def val(i, t, dt, col=C_): s.o(f'v{i}{t}', rec(84, 84, '#efeafc' if col == C_ else '#e9f7ee', 3, 'none', relief=False) + T(0, 11, t, 26, col), x0 + (i % 2) * c + 45, y0 + (i // 2) * c + 45, dt, (120, 0))
    s.etape('d en fonction de a', 'Pars de la diagonale', 'a + d = 8, donc d = 8 − a.', m='d = 8 − a'); s.f(grille4('abcd', x0, y0), .1); val(3, '8 − a', 1.2)
    s.etape('c en fonction de a', 'Utilise la ligne du bas', 'c + d = 6, donc c = 6 − (8 − a) = a − 2.', m='c = a − 2'); val(2, 'a − 2', .8)
    s.etape('Trouver a', 'Utilise la colonne', 'a + c = 9 devient 2a − 2 = 9 : a = 5,5.', m='2a = 11 ⟹ a = 5,5'); s.lit(440, 110, [(.4, 'a + (a − 2) = 9'), (2, '2a = 11'), (3.4, 'a = 5,5')], 28, C_); val(0, '5,5', 4, V_)
    s.etape('Le reste suit', 'Remplis et vérifie', 'b = 4,5, c = 3,5, d = 2,5. La colonne de droite pèse 7 : c’est bien la mesure.', m='4,5 + 2,5 = 7'); val(1, '4,5', .5, V_); val(2, '3,5', 1.4, V_); val(3, '2,5', 2.3, V_); s.f(lig('M185,30 V270', R_, 4, 'opacity=".6"'), 3.4); s.mot(185, 292, '7, exact !', 3.8, R_, 20)
    s.note = 'Un vrai scanner fait la même chose avec plus de 250 000 cases par tranche.'
    return s

def fant(x, y): return 1 if (x / 70) ** 2 + (y / 88) ** 2 < 1 else 0
def c5():
    s = Atelier('La lampe qui tourne', '<rect width="640" height="400" fill="#eef3fb"/>')
    s.mat('Fais tourner la lampe autour de l’objet, et range les ombres les unes sous les autres.', ('objet en pâte à modeler', pate_(), 1), ('lampe', torche(True, 60), 1), ('plateau tournant', '<ellipse rx="46" ry="16" fill="#d7bd92" stroke="#8a5d12" stroke-width="2"/>', 1), ('bande de papier par angle', rec(110, 12, '#fff', 1, '#8b9098', relief=False), 24))
    cx, cy = 180, 200; B = [(-38, 20, 22, 1), (34, -26, 14, 1.4)]
    s.etape('L’objet', 'Pose deux billes dans un disque', 'Une grosse, une petite.', m='image f(x, y)'); s.o('d', rond(100, '#dfe4ea', '#8b9098') + ''.join(rond(r, C_ if d_ == 1 else R_, 'none', x, y) for x, y, r, d_ in B), cx, cy, .4)
    s.etape('Une ombre', 'Éclaire d’un côté', 'Deux bosses sur la bande de papier : une par bille.', m='projection à l’angle 0'); s.o('l', g(-140, 0, torche(True, 70), .7), cx, cy, .3, None)
    def bande(q, y0, h):
        a = math.pi * q / 24; o = ''
        for u in range(-100, 101, 5):
            v = sum(d_ * 2 * math.sqrt(max(0, r * r - (u - (x * -math.sin(a) + y * math.cos(a))) ** 2)) for x, y, r, d_ in B) / 48 + .12 * math.sqrt(max(0, 1 - (u / 100) ** 2))
            g_ = round(255 * (1 - min(1, v))); o += f'<rect x="{490+u*1.1-2.75:.1f}" y="{y0}" width="6" height="{h}" fill="rgb({g_},{g_},{min(255, g_+30)})"/>'
        return o
    s.f(rec(232, 316, '#fff', 3, '#8b9098', 374, 42, relief=False), .2); s.f(bande(0, 46, 13), 1.4)
    s.etape('Le tour', 'Tourne et recommence', 'Chaque angle ajoute une ligne. Les billes dessinent des vagues.', m='transformée de Radon : image ⟼ projections', d=8); s.rot('l', 180, .4, 6.8)
    for q in range(1, 24): s.f(bande(q, 46 + q * 13, 13.4), .4 + q * .29)
    s.etape('Le retour', 'Lis le sinogramme', 'Grosse vague : bille loin du centre. L’image entière est cachée dans ces lignes, et on sait la retrouver.', m='transformée inverse : projections ⟼ image'); s.o('t', fiche('sinogramme', 130, 36, '#fffdf2', 17), 490, 380, .5)
    s.note = 'Radon a publié sa formule en 1917, sans imaginer la médecine. Le premier scanner date de 1971.'
    return s

def c6():
    s = Atelier('Les traînées qui se croisent', '<rect width="640" height="400" fill="#10142c"/>')
    s.mat('Étale chaque ombre à travers la page. Là où tout se croise, l’objet apparaît.', ('bande de papier calque', rec(110, 16, '#cfe0ff', 1, op=.7), 12), ('punaise au centre', punaise(), 1), ('gomme (le filtre)', rec(50, 26, ROSE, 5), 1))
    cx, cy = 320, 200; px, py = 40, -26
    def tr_(q, n, op): a = 180 * q / n; r = math.radians(a); u = -px * math.sin(r) + py * math.cos(r); return f'<g transform="translate({cx} {cy}) rotate({a})"><rect x="-230" y="{u-11:.1f}" width="460" height="22" fill="#9fc3ff" opacity="{op}"/></g>'
    s.etape('Une ombre', 'Étale la première', 'On sait que l’objet est sur cette bande. Mais où ?', m='1 angle'); s.f(tr_(0, 12, .22), .5)
    s.etape('Trois ombres', 'Ajoute deux directions', 'Un croisement apparaît. Et aussi des traînées parasites.', m='3 angles'); s.f(tr_(4, 12, .22), .5); s.f(tr_(8, 12, .22), 2)
    s.etape('Douze ombres', 'Continue tout autour', 'Le point est net au centre, entouré d’un brouillard en étoile.', m='somme sur les angles'); [s.f(tr_(q, 12, .22), .3 + i * .5) for i, q in enumerate(q for q in range(12) if q % 4)]
    s.etape('Le filtre', 'Nettoie chaque bande avant de l’étaler', 'On creuse les bords de chaque ombre : les brouillards s’annulent. Il ne reste que l’objet.', m='rétroprojection filtrée'); s.f('<rect width="640" height="400" fill="#10142c"/>' + ''.join(tr_(q, 12, .04) for q in range(12)) + f'<circle cx="{cx+px}" cy="{cy+py}" r="12" fill="#eaf3ff"/><circle cx="{cx+px}" cy="{cy+py}" r="24" fill="#9fc3ff" opacity=".3"/>', 1); s.mot(cx + px, cy + 40, 'l’objet', 2, V_, 18)
    s.note = 'Ce calcul prend moins d’une seconde sur les scanners actuels.'
    return s

def c7():
    s = Atelier('La baguette en équilibre', '')
    s.mat('Un souffle en bas, un grand écart en haut. Remonter d’un effet à sa cause, c’est instable.', ('grande baguette', '<g transform="rotate(-90)">' + brochette(100) + '</g>', 1), ('doigt', main_(), 1), ('image du scanner', rond(30, '#dfe4ea', '#8b9098') + rond(9, C_, 'none', -8, 4), 2))
    s.etape('L’équilibre', 'Pose la baguette sur ton doigt', 'Tout va bien, tant que rien ne bouge.', p='équilibre instable'); s.o('b', rec(9, 240, 'url(#bois)', 3, '#9a7338', y=-240, relief=False) + bille(R_, 11).replace('<circle', '<circle transform="translate(0 -244)"'), 130, 300, .4); s.o('d', main_(), 134, 334, .2, e=1.2)
    s.etape('Le souffle', 'Bouge d’un millimètre', 'Le haut part de dix centimètres.', m='petite erreur × grand facteur'); [s.rot('b', a, .6 + i * .55, .5) for i, a in enumerate((3, -5, 9, -12, 18, 26))]; s.va('d', 137, 334, .5, .3)
    img = lambda f: rond(78, '#dfe4ea', '#8b9098') + rond(20, C_, 'none', -24, 10) + rond(13, R_, 'none', 30, -26) + f
    s.etape('L’image', 'Ajoute 1 % d’erreur aux mesures', '!Des taches fantômes apparaissent. Un médecin pourrait voir une maladie qui n’existe pas.', m='problème inverse mal posé'); s.o('i', img(''), 340, 130, .3); s.o('j', img(''.join(rond(4 + i % 4 * 3, ['#5b6880', '#fff', C_][i % 3], 'none', round(60 * math.cos(i * 2.4) * (i % 5 + 1) / 5), round(60 * math.sin(i * 2.4) * (i % 5 + 1) / 5)) for i in range(26))), 540, 130, 1.8); s.f(T(340, 236, 'parfait', 16) + T(540, 236, 'avec 1 % d’erreur', 16, R_), 2.2)
    s.etape('Le compromis', 'Floute un peu', 'Les fantômes s’effacent. L’image est moins nette, mais on peut lui faire confiance.', m='régularisation'); s.o('k', '<filter id="fl"><feGaussianBlur stdDeviation="4"/></filter>' + rond(78, '#dfe4ea', '#8b9098') + '<g filter="url(#fl)">' + rond(20, C_, 'none', -24, 10) + rond(13, R_, 'none', 30, -26) + '</g>', 440, 316, .6); s.f(T(560, 322, 'fiable', 18, V_), 1.4)
    s.note = 'Même souci pour deviner le passé d’une météo ou retrouver un son derrière un mur.'
    return s

def c8():
    s = Atelier('La pastèque et les tapes', '<rect width="640" height="400" fill="#f1eadf"/>')
    s.mat('On tape une pastèque pour savoir si elle est mûre. Les séismes tapent la Terre pour nous.', ('pastèque', rond(34, V_, '#1f5e3a') + ''.join(lig(f'M{x},-30 Q{x*1.7:.0f},0 {x},30', '#1f5e3a', 4) for x in (-14, 0, 14)), 1), ('cuillère (le séisme)', rec(70, 7, G_, 3) + '<ellipse cx="38" rx="13" ry="9" fill="#c5c9ce" stroke="#555"/>', 1), ('téléphone (capteur)', g(0, 0, telephone(), .5), 5))
    cx, cy, R = 250, 205, 165; P = lambda a, r=R: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    s.etape('La Terre', 'Coupe-la en imagination', 'Croûte, manteau, noyau. Personne n’est jamais descendu à plus de 12 km.', p='rayon : 6 371 km'); s.f(rond(R, '#d98a4e', '#7a4a2a', cx, cy, 5) + rond(92, '#f0b84c', '#b9822c', cx, cy, 2) + rond(36, '#ffe79a', '#c9a53a', cx, cy, 2), .4)
    s.etape('Les capteurs', 'Pose des capteurs autour', 'Il y en a des milliers dans le monde.', m='plusieurs angles, comme le scanner'); A_ = [-20, 15, 50, 90, 130]; [s.o(f'c{i}', rec(20, 20, B_, 3), *P(a, R + 14), .4 + i * .4, r=a) for i, a in enumerate(A_)]
    s.etape('Le séisme', 'Laisse les ondes traverser', 'Elles ralentissent dans la roche chaude et vont plus vite dans la roche froide.', m='temps = ∫ lenteur le long du chemin', p='ondes sismiques'); e = P(-125); s.o('s', pol('M0,-20 L5,-6 L20,-6 L8,4 L13,19 L0,9 L-13,19 L-8,4 L-20,-6 L-5,-6Z', R_), *e, .2)
    for i, a in enumerate(A_): p = P(a); m_ = ((e[0] + p[0]) / 2 + (cx - (e[0] + p[0]) / 2) * -.0 + (cx - (e[0] + p[0]) / 2) * .35, (e[1] + p[1]) / 2 + (cy - (e[1] + p[1]) / 2) * .35); s.tr(f'M{e[0]:.0f},{e[1]:.0f} Q{m_[0]:.0f},{m_[1]:.0f} {p[0]:.0f},{p[1]:.0f}', C_, .8 + i * .2, 2 + i * .6, 420, 4)
    s.etape('La carte', 'Croise les retards', 'Une zone où toutes les ondes traînent : c’est un panache de roche chaude, sous un volcan.', m='inverser les temps ⟶ image du manteau'); s.f(f'<ellipse cx="{cx+92}" cy="{cy+76}" rx="34" ry="22" fill="{R_}" opacity=".75" transform="rotate(40 {cx+92} {cy+76})"/>', .8); s.o('f', fiche('zone chaude :\nondes en retard', 170, 62, '#fdecec', 18, R_), 535, 330, 1.6)
    s.note = 'C’est ainsi qu’on a découvert que la Terre cache une graine en son centre : Inge Lehmann, 1936.'
    return s

CONSTRUCTIONS = [c1, c2, c3, c4, c5, c6, c7, c8]
