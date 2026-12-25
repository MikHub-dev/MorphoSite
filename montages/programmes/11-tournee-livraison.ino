/*
  Construire un tableau de bord de livraison (MorphoSite, projet 11)
  Programmation linéaire : profit 40x + 60y sous deux contraintes.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Locaux x -> broche 34
    Lointains y -> broche 35
    Optimum -> broche 32 (autre patte sur ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int LOCAUX = 34;
const int LOINTAINS = 35;
const int OPTIMUM = 32;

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
  pinMode(OPTIMUM, INPUT_PULLUP);
}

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
