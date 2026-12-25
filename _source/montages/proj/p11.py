P=dict(ch=11,slug='tournee-livraison',titre='Construire un tableau de bord de livraison',genre='maquette',
but=['Programmation linéaire : profit 40x + 60y sous deux contraintes.'],
quoi='Pas de vrais camions ici. L’équivalent est un <b>tableau de bord de décision</b> : deux potentiomètres choisissent le nombre de colis locaux x et longue distance y. L’écran dessine le polygone des plans possibles, votre plan et son profit. Le bouton montre le meilleur plan : 20 et 10, soit 1 400 €.',
comps=[('pot','LOCAUX','Locaux x'),('pot','LOINTAINS','Lointains y'),('btn','OPTIMUM','Optimum'),('oled',)],
ino='''
const int PLACES = 40, HEURES = 30;       // x + 2y <= 40  et  x + y <= 30
const int GAIN_X = 40, GAIN_Y = 60;       // euros par colis
bool voirOptimum = false;

int profit(int x, int y) { return GAIN_X * x + GAIN_Y * y; }
bool possible(int x, int y) { return x + 2 * y <= PLACES && x + y <= HEURES; }

// Repère : x de 0 à 40, y de 0 à 24 ; le zéro est en bas à gauche.
int ex(int x) { return x * 3 / 2; }
int ey(int y) { return 63 - y * 2; }

void setup() {
  preparer();
}

void loop() {
  if (appui(OPTIMUM)) voirOptimum = !voirOptimum;
  int x = round(40.0 * analogRead(LOCAUX) / 4095);
  int y = round(24.0 * analogRead(LOINTAINS) / 4095);

  if (voirOptimum) {                      // le meilleur plan est à un coin du polygone
    const int COINS[4][2] = {{0, 0}, {30, 0}, {0, 20}, {20, 10}};
    x = y = 0;
    for (auto &c : COINS)
      if (possible(c[0], c[1]) && profit(c[0], c[1]) > profit(x, y)) { x = c[0]; y = c[1]; }
  }
  ecran.clearDisplay();
  ecran.drawLine(ex(0), ey(0), ex(30), ey(0), SSD1306_WHITE);     // les quatre côtés du polygone
  ecran.drawLine(ex(30), ey(0), ex(20), ey(10), SSD1306_WHITE);
  ecran.drawLine(ex(20), ey(10), ex(0), ey(20), SSD1306_WHITE);
  ecran.drawLine(ex(0), ey(20), ex(0), ey(0), SSD1306_WHITE);
  ecran.fillCircle(ex(x), ey(y), 3, SSD1306_WHITE);

  ecrire(0, "x=%d  y=%d", x, y);
  ecran.setCursor(66, 14);  ecran.printf("place %d", PLACES - x - 2 * y);
  ecran.setCursor(66, 24);  ecran.printf("heures %d", HEURES - x - y);
  ecran.setCursor(66, 40);
  if (possible(x, y)) ecran.printf("%d EUR", profit(x, y)); else ecran.print("IMPOSSIBLE");
  if (voirOptimum) { ecran.setCursor(66, 52); ecran.print("maximum"); }
  ecran.display();
}
''',
extrait=['// deux ressources limitées','bool possible(int x, int y) ...','x + 2 * y <= PLACES && x + y <= HEURES ...','// le profit','return GAIN_X * x + GAIN_Y * y; ...','// on teste seulement les coins','... profit(c[0], c[1]) > profit(x, y) ...'],
essai=[('regle','LOCAUX',.825),('regle','LOINTAINS',.6875),('photo','10 colis locaux, 5 lointains : 700 €. Il reste 20 places et 15 heures : on peut faire mieux.'),('regle','LOCAUX',2.0625),('regle','LOINTAINS',1.65),('photo','25 et 12 : le point sort du polygone. Les nombres négatifs montrent ce qui manque.'),('appui','OPTIMUM'),('photo','Bouton « Optimum » : le coin (20, 10), 1 400 €. Les deux ressources sont à zéro, tout est utilisé.')],
prog=('max 40x + 60y ; x + 2y ≤ 40 ; x + y ≤ 30','d = v × t : heures de conduite',''),
prog_t=[('Maths','x + 2y ≤ 40 et x + y ≤ 30','Inéquations à deux inconnues, demi-plans','Seconde'),('Maths','profit = 40x + 60y','Fonction linéaire de deux variables','Lycée'),('Maths','optimum = un sommet du polygone','Théorème fondamental de la programmation linéaire','Supérieur'),('Physique','d = v × t','Vitesse, durée, distance','Cinquième')],
ess=('x + 2y = 40 et x + y = 30 ⟹ (20, 10)','E = P × t : énergie du trajet','combustion : gazole + O₂ → CO₂ + H₂O'),
ess_t=[('Maths','x + 2y = 40 et x + y = 30 ⟹ x = 20, y = 10','Système de deux équations','Seconde'),('Maths','40 × 20 + 30 × 20 = 1 400','Dualité forte : une place et une heure valent chacune 20 €','Supérieur'),('Maths','f convexe ⟹ minimum local = minimum global','Convexité','Terminale, supérieur'),('Physique','E = P × t','Énergie consommée','Troisième'),('Chimie','2 C₁₂H₂₆ + 37 O₂ → 24 CO₂ + 26 H₂O','Combustion du gazole, modélisé par du dodécane','Seconde, première')])
