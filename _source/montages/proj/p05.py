P=dict(ch=5,slug='jeu-video-3d',titre='Faire bouger un héros en 3D',genre='réel',
but=['Un petit moteur 3D : écran = Projection x Vue x (T x R) x point.'],
quoi='Ce projet se construit pour de vrai, en miniature : un <b>moteur 3D de poche</b>. Un potentiomètre fait tourner le héros, l’autre le fait avancer. Le bouton échange l’ordre des deux matrices, pour voir que T × R et R × T ne donnent pas la même chose.',
comps=[('pot','ANGLE','Tourner'),('pot','PAS','Avancer'),('btn','ORDRE','Ordre'),('oled',)],
ino='''
struct Matrice { float m[4][4]; };

// Les sommets du héros : (x, y, z), en mètres. Corps, tête, bras, épée.
const float SOMMETS[][3] = {
  {-.4, 0, -.2}, {.4, 0, -.2}, {.4, 0, .2}, {-.4, 0, .2},              // pieds
  {-.4, 1.2, -.2}, {.4, 1.2, -.2}, {.4, 1.2, .2}, {-.4, 1.2, .2},      // épaules
  {0, 1.2, 0}, {-.2, 1.7, 0}, {.2, 1.7, 0}, {0, 1.45, .25},            // tête et nez
  {.8, .8, .3}, {.8, 1.9, .7},                                         // main et pointe de l'épée
};
const int ARETES[][2] = {
  {0,1},{1,2},{2,3},{3,0},{4,5},{5,6},{6,7},{7,4},{0,4},{1,5},{2,6},{3,7},
  {8,9},{9,10},{10,8},{9,11},{10,11},{5,12},{12,13},
};
const int NB_SOMMETS = sizeof(SOMMETS) / sizeof(SOMMETS[0]);
const int NB_ARETES = sizeof(ARETES) / sizeof(ARETES[0]);
bool tournerDabord = true;

Matrice identite() {
  Matrice r = {};
  for (int i = 0; i < 4; i++) r.m[i][i] = 1;
  return r;
}
Matrice produit(const Matrice &a, const Matrice &b) {
  Matrice r = {};
  for (int i = 0; i < 4; i++)
    for (int j = 0; j < 4; j++)
      for (int k = 0; k < 4; k++) r.m[i][j] += a.m[i][k] * b.m[k][j];
  return r;
}
Matrice rotationY(float t) {
  Matrice r = identite();
  r.m[0][0] = cos(t);  r.m[0][2] = sin(t);
  r.m[2][0] = -sin(t); r.m[2][2] = cos(t);
  return r;
}
Matrice translation(float a, float b, float c) {   // le déplacement est dans la dernière colonne
  Matrice r = identite();
  r.m[0][3] = a; r.m[1][3] = b; r.m[2][3] = c;
  return r;
}

void setup() {
  preparer();
}

void loop() {
  if (appui(ORDRE)) tournerDabord = !tournerDabord;
  float angle = TWO_PI * analogRead(ANGLE) / 4095.0;
  float pas = 3.0 * analogRead(PAS) / 4095.0 - 1.5;          // de -1,5 m à +1,5 m

  Matrice R = rotationY(angle), T = translation(pas, 0, 0);
  Matrice modele = tournerDabord ? produit(T, R) : produit(R, T);
  Matrice M = produit(translation(0, -.9, 4), modele);       // la vue : caméra à 4 m

  int px[NB_SOMMETS], py[NB_SOMMETS];
  for (int s = 0; s < NB_SOMMETS; s++) {
    float p[4] = {SOMMETS[s][0], SOMMETS[s][1], SOMMETS[s][2], 1}, q[3] = {};
    for (int i = 0; i < 3; i++)
      for (int k = 0; k < 4; k++) q[i] += M.m[i][k] * p[k];
    px[s] = 64 + 95 * q[0] / q[2];                           // la projection : on divise par z
    py[s] = 36 - 95 * q[1] / q[2];
  }
  ecran.clearDisplay();
  for (int a = 0; a < NB_ARETES; a++) {
    int i = ARETES[a][0], j = ARETES[a][1];
    ecran.drawLine(px[i], py[i], px[j], py[j], SSD1306_WHITE);
  }
  ecrire(0, tournerDabord ? "T x R" : "R x T");
  ecran.setCursor(86, 0);
  ecran.printf("%3.0f deg", degrees(angle));
  ecran.setCursor(98, 56);
  ecran.printf("%+.1fm", pas);
  ecran.display();
}
''',
extrait=['// une matrice 4 x 4 par mouvement','Matrice modele = tournerDabord ? ...','//   produit(T, R)  ou  produit(R, T)','// chaque sommet : (x, y, z, 1)','q[i] += M.m[i][k] * p[k];  // ...','// projection : on divise par z','px[s] = 64 + 95 * q[0] / q[2]; // ...'],
essai=[('regle','ANGLE',0),('regle','PAS',1.65),('photo','Le héros de face, au centre : corps, tête, épée levée.'),('regle','ANGLE',.41),('photo','Potentiomètre « Tourner » : 45° environ. Tous les sommets reçoivent la même matrice, il ne se déforme pas.'),('regle','PAS',2.5),('photo','Potentiomètre « Avancer » : + 0,8 m vers la droite de l’écran. Ordre T × R : on tourne d’abord, on avance ensuite.'),('appui','ORDRE'),('photo','Bouton « Ordre » : R × T. Il avance d’abord, puis tourne autour du centre de la scène : il n’arrive pas au même endroit.')],
prog=('écran = Projection × Vue × (T × R) × point','lumière en ligne droite : perspective',''),
prog_t=[('Maths','(x, y, z, 1) ⟼ (x + a, y + b, z + c, 1)','Coordonnées homogènes : la translation devient linéaire','Supérieur'),('Maths','R : (x, z) ⟼ (x cos θ + z sin θ, −x sin θ + z cos θ)','Rotation, matrice, trigonométrie','Terminale (maths expertes)'),('Maths','M = T × R ≠ R × T','Produit de matrices, non commutatif','Terminale (maths expertes)'),('Maths','X = 95 × x ÷ z','Projection : théorème de Thalès','Quatrième'),('Physique','les rayons vont en ligne droite jusqu’à l’œil','Propagation rectiligne, principe de la chambre noire','Cinquième, seconde')],
ess=('d(f(A), f(B)) = d(A, B) : isométrie','persistance de l’œil : environ 25 images/s',''),
ess_t=[('Maths','d(f(A), f(B)) = d(A, B)','Isométrie : rotation et translation conservent les longueurs','Cinquième, première'),('Maths','cos² θ + sin² θ = 1','Pythagore dans le cercle trigonométrique','Première'),('Maths','360° = 2π rad','Radian, proportionnalité','Première'),('Physique','v = d ÷ Δt entre deux images','Vitesse moyenne','Cinquième, seconde')])
