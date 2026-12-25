/*
  Construire un neurone qui apprend (MorphoSite, projet 12)
  Deux poids, une sigmoïde, une descente de gradient : un appui = un pas d'apprentissage.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Apprendre -> broche 32 (autre patte sur ligne -)
    Oublier -> broche 33 (autre patte sur ligne -)
    Sortie du réseau -> broche 25 (puis 330 ohms vers ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int APPRENDRE = 32;
const int OUBLIER = 33;
const int SORTIE = 25;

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
  pinMode(APPRENDRE, INPUT_PULLUP);
  pinMode(OUBLIER, INPUT_PULLUP);
  pinMode(SORTIE, OUTPUT);
}

const float X = 1.0, CIBLE = 0.8, ETA = 0.5;    // entrée, réponse voulue, taille du pas
float w1, w2;
int pas;
float historique[64];

float sigmoide(float z) { return 1 / (1 + exp(-z)); }

float sortie() { return w2 * sigmoide(w1 * X); }
float erreur() { return pow(sortie() - CIBLE, 2) / 2; }

void oublier() {
  w1 = 0.5;
  w2 = 0.6;
  pas = 0;
  historique[0] = erreur();
}

// Un pas de descente de gradient, avec la règle de la chaîne.
void apprendre() {
  float h = sigmoide(w1 * X);
  float y = w2 * h;
  float dy = y - CIBLE;                 // dL/dy
  float dw2 = dy * h;                   // dL/dw2
  float dw1 = dy * w2 * h * (1 - h) * X;   // dL/dw1 : on remonte d'une couche
  w1 -= ETA * dw1;
  w2 -= ETA * dw2;
  pas++;
  if (pas < 64) historique[pas] = erreur();
}

void setup() {
  preparer();
  oublier();
}

void loop() {
  if (appui(APPRENDRE)) apprendre();
  if (appui(OUBLIER)) oublier();
  analogWrite(SORTIE, constrain(255 * sortie(), 0, 255));

  ecran.clearDisplay();
  ecrire(0, "pas %d", pas);
  ecrire(10, "w1=%.3f w2=%.3f", w1, w2);
  ecrire(20, "sortie %.3f -> %.1f", sortie(), CIBLE);
  ecrire(30, "erreur %.4f", erreur());
  for (int i = 0; i <= min(pas, 63); i++)
    ecran.fillRect(i * 2, 63 - historique[i] * 230, 2, 1 + historique[i] * 230, SSD1306_WHITE);
  ecran.display();
}
