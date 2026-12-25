/*
  Faire bouger un héros en 3D (MorphoSite, projet 5)
  Un petit moteur 3D : écran = Projection x Vue x (T x R) x point.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Tourner -> broche 34
    Avancer -> broche 35
    Ordre -> broche 32 (autre patte sur ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int ANGLE = 34;
const int PAS = 35;
const int ORDRE = 32;

Adafruit_SSD1306 ecran(128, 64, &Wire, -1);

// Écrit une ligne de texte (21 caractères au plus) à la hauteur y.
void ecrire(int y, const char *modele, ...) {
  char texte[40];
  va_list valeurs;
  va_start(valeurs, modele);
  vsnprintf(texte, sizeof(texte), modele, valeurs);
  va_end(valeurs);
  ecran.setCursor(0, y);
  ecran.print(texte);
}

// Vrai une seule fois, quand le bouton est pressé puis relâché.
bool appui(int broche) {
  if (digitalRead(broche) == HIGH) return false;
  delay(20);
  while (digitalRead(broche) == LOW) delay(5);
  return true;
}

void preparer() {
  Serial.begin(115200);
  Wire.begin(27, 14);                       // SDA, SCL
  ecran.begin(SSD1306_SWITCHCAPVCC, 0x3C);
  ecran.setTextColor(SSD1306_WHITE);
  ecran.setTextWrap(false);
  pinMode(ORDRE, INPUT_PULLUP);
}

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
