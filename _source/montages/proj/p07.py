P=dict(ch=7,slug='reseau-vasculaire',titre='Construire un compteur de boucles',genre='maquette',
but=['Relie des points de plus en plus éloignés et compte morceaux et boucles (Betti 0 et 1).'],
quoi='Il n’est pas question d’imager de vrais vaisseaux à la maison. L’équivalent est la <b>deuxième moitié de l’outil</b> : douze points déjà relevés sur une image fictive. Le potentiomètre fait grandir le rayon ε, l’écran relie les points et compte les morceaux et les boucles. Ce n’est pas un outil médical.',
comps=[('pot','RAYON','Rayon ε'),('oled',)],
ino='''
// Points fictifs relevés sur une image : un grand anneau, un petit, un point isolé.
const int NB = 12;
const int X[NB] = {14, 26, 42, 50, 42, 26, 14,  66, 78, 78, 66,  92};
const int Y[NB] = {30, 18, 18, 34, 50, 52, 42,  28, 28, 40, 40,  56};
const int PETIT_RAYON = 3, GRAND_RAYON = 20;

typedef uint32_t Bits;
bool relie[NB][NB];

// Rang modulo 2 d'une liste de lignes de bits (pivot de Gauss avec OU exclusif).
int rang(Bits lignes[][3], int n) {
  int r = 0;
  for (int col = 0; col < 66 && r < n; col++) {
    int mot = col / 32; Bits bit = (Bits)1 << (col % 32);
    int p = r;
    while (p < n && !(lignes[p][mot] & bit)) p++;
    if (p == n) continue;
    for (int m = 0; m < 3; m++) std::swap(lignes[p][m], lignes[r][m]);
    for (int i = 0; i < n; i++)
      if (i != r && (lignes[i][mot] & bit))
        for (int m = 0; m < 3; m++) lignes[i][m] ^= lignes[r][m];
    r++;
  }
  return r;
}

int numeroArete[NB][NB];
Bits triangles[220][3];

void setup() {
  preparer();
  int n = 0;
  for (int i = 0; i < NB; i++)
    for (int j = i + 1; j < NB; j++) numeroArete[i][j] = n++;
}

void loop() {
  float rayon = PETIT_RAYON + (GRAND_RAYON - PETIT_RAYON) * analogRead(RAYON) / 4095.0;
  int aretes = 0, morceaux = NB, groupe[NB];
  for (int i = 0; i < NB; i++) groupe[i] = i;
  for (int i = 0; i < NB; i++)
    for (int j = i + 1; j < NB; j++) {
      relie[i][j] = hypot(X[i] - X[j], Y[i] - Y[j]) <= 2 * rayon;   // d(i, j) <= 2 epsilon
      if (!relie[i][j]) continue;
      aretes++;
      int a = groupe[i], b = groupe[j];
      if (a != b) {
        morceaux--;
        for (int k = 0; k < NB; k++) if (groupe[k] == b) groupe[k] = a;
      }
    }
  // Un triangle est rempli quand ses trois côtés sont tracés : il bouche un trou.
  int t = 0;
  for (int i = 0; i < NB; i++)
    for (int j = i + 1; j < NB; j++)
      for (int k = j + 1; k < NB; k++)
        if (relie[i][j] && relie[j][k] && relie[i][k]) {
          triangles[t][0] = triangles[t][1] = triangles[t][2] = 0;
          int cotes[3] = {numeroArete[i][j], numeroArete[j][k], numeroArete[i][k]};
          for (int c : cotes) triangles[t][c / 32] |= (Bits)1 << (c % 32);
          t++;
        }
  // cycles = arêtes - (points - morceaux) ; on retire les cycles bouchés par des triangles
  int boucles = aretes - (NB - morceaux) - rang(triangles, t);

  ecran.clearDisplay();
  ecran.setCursor(0, 0);
  ecran.printf("eps=%.1f  tr:%d b:%d", rayon, morceaux, boucles);
  for (int i = 0; i < NB; i++) {
    ecran.fillCircle(X[i], Y[i], 2, SSD1306_WHITE);
    for (int j = i + 1; j < NB; j++)
      if (relie[i][j]) ecran.drawLine(X[i], Y[i], X[j], Y[j], SSD1306_WHITE);
  }
  ecran.setCursor(104, 20); ecran.print("tr=");
  ecran.setCursor(104, 30); ecran.print(morceaux);
  ecran.display();
}
''',
extrait=['// relier si d(i, j) <= 2 epsilon','relie[i][j] = hypot(... ) <= 2 * rayon;','// un triangle complet bouche un trou','// boucles = arêtes - (points - morceaux)','//           - triangles indépendants','int boucles = aretes - (NB - morceaux) ...'],
essai=[],prog=('b₁ = E − (V − b₀) − rang ∂₂','image = pixels : positions mesurées',''),
prog_t=[('Maths','relier i et j si d(i, j) ≤ 2ε','Distance, théorème de Pythagore','Quatrième'),('Maths','cycles = E − V + b₀','Graphe : nombre de cycles indépendants (formule d’Euler)','Supérieur'),('Maths','b₁ = E − (V − b₀) − rang ∂₂','Homologie modulo 2, pivot de Gauss','Master'),('Physique','position = numéro du pixel × taille du pixel','Échelle d’une image, proportionnalité','Collège')],
ess=('ε₁ < ε₂ ⟹ dessin(ε₁) ⊂ dessin(ε₂)','bruit de mesure : petites boucles brèves','vaisseaux : fer de l’hémoglobine'),
ess_t=[('Maths','ε₁ < ε₂ ⟹ dessin(ε₁) ⊂ dessin(ε₂)','Suite croissante d’ensembles (filtration)','Master'),('Maths','durée de vie = ε(mort) − ε(naissance)','Homologie persistante','Master'),('Maths','π₁(cercle) = ℤ ; π₁(disque) = {0}','Groupe fondamental','Master'),('Physique','une boucle brève vient souvent du bruit','Incertitude de mesure','Lycée'),('Chimie','hémoglobine : 4 atomes de fer Fe²⁺ par molécule','Ce qui transporte le dioxygène dans les vaisseaux','Lycée, supérieur')])
_v=lambda e:3.3*(e-3)/17
P['ino']=P['ino'].replace('''  ecran.printf("eps=%.1f  tr:%d b:%d", rayon, morceaux, boucles);''','''  ecran.printf("rayon epsilon = %.1f", rayon);''').replace('''  ecran.setCursor(104, 20); ecran.print("tr=");
  ecran.setCursor(104, 30); ecran.print(morceaux);''','''  ecran.setCursor(100, 14); ecran.printf("m=%d", morceaux);   // morceaux
  ecran.setCursor(100, 26); ecran.printf("b=%d", boucles);    // boucles''')
P['essai']=[('regle','RAYON',_v(4)),('photo','ε = 4 : aucun point n’est relié. 12 morceaux (m), 0 boucle (b).'),('regle','RAYON',_v(7)),('photo','ε = 7 : les quatre points de droite se ferment en un petit carré. Une boucle apparaît.'),('regle','RAYON',_v(9.4)),('photo','ε = 9,4 : le grand anneau se ferme aussi ; la boucle du petit carré est déjà bouchée. La grande boucle, elle, va durer.'),('regle','RAYON',_v(19)),('photo','ε = 19 : tout est relié et rempli. Un seul morceau, plus de boucle.')]
