/*
  Construire une machine de Bayes (MorphoSite, projet 16)
  Met à jour la probabilité d'être malade après chaque test.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Test + -> broche 32 (autre patte sur ligne -)
    Test − -> broche 33 (autre patte sur ligne -)
    Début -> broche 25 (autre patte sur ligne -)
    > 50 % -> broche 26 (puis 330 ohms vers ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int POSITIF = 32;
const int NEGATIF = 33;
const int DEBUT = 25;
const int PLUTOT_MALADE = 26;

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
  pinMode(POSITIF, INPUT_PULLUP);
  pinMode(NEGATIF, INPUT_PULLUP);
  pinMode(DEBUT, INPUT_PULLUP);
  pinMode(PLUTOT_MALADE, OUTPUT);
}

const double P_MALADE = 0.01;          // la maladie touche 1 % des gens
const double P_POS_MALADE = 0.99;      // test positif chez un malade
const double P_POS_SAIN = 0.05;        // faux positif chez une personne saine

double p = P_MALADE;                   // ce que l'on croit à cet instant
String tests = "";

// Formule de Bayes : nouvelle croyance après un test.
double bayes(double avant, bool positif) {
  double siMalade = positif ? P_POS_MALADE : 1 - P_POS_MALADE;
  double siSain   = positif ? P_POS_SAIN   : 1 - P_POS_SAIN;
  return siMalade * avant / (siMalade * avant + siSain * (1 - avant));
}

void setup() {
  preparer();
}

void loop() {
  if (appui(POSITIF)) { p = bayes(p, true);  tests += "+"; }
  if (appui(NEGATIF)) { p = bayes(p, false); tests += "-"; }
  if (appui(DEBUT))   { p = P_MALADE; tests = ""; }
  digitalWrite(PLUTOT_MALADE, p > 0.5);

  ecran.clearDisplay();
  ecrire(0, "tests : %s", tests.c_str());
  ecrire(14, "P(malade) = %.1f %%", 100 * p);
  ecran.drawRect(0, 26, 128, 12, SSD1306_WHITE);
  ecran.fillRect(0, 26, 128 * p, 12, SSD1306_WHITE);
  long malades = round(10000 * p);
  ecrire(44, "sur 10000 personnes");
  ecrire(54, "comme toi : %ld", malades);
  ecran.display();
}
