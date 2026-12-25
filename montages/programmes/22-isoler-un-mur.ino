/*
  Construire un comparateur d’isolation (MorphoSite, projet 22)
  Deux températures en direct : dedans et dehors, courbes et amortissement.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Dedans -> broche 34
    Dehors -> broche 35
    Départ -> broche 32 (autre patte sur ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int DEDANS = 34;
const int DEHORS = 35;
const int DEPART = 32;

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
  pinMode(DEPART, INPUT_PULLUP);
}

const int COLONNES = 128;
const unsigned long PAS_MS = 5000;      // un point toutes les 5 s : l'écran dure 10 min 40 s
float dedans[COLONNES], dehors[COLONNES];
int n = 0;                              // nombre de points enregistrés
unsigned long dernier = 0;
float minDedans, maxDedans, minDehors, maxDehors;

float lire(int broche) {
  long somme = 0;
  for (int i = 0; i < 128; i++) somme += analogReadMilliVolts(broche);
  return somme / 128.0 / 10.0 - 50;     // TMP36 : 10 mV par degré, 500 mV à 0 °C
}

void recommencer() {
  n = 0;
  minDedans = minDehors = 1000;
  maxDedans = maxDehors = -1000;
}

int hauteur(float t) { return constrain(63 - (t - 15) * 38 / 30, 25, 63); }  // de 15 à 45 °C

void setup() {
  preparer();
  recommencer();
}

void loop() {
  if (appui(DEPART)) recommencer();
  if (n > 0 && millis() - dernier < PAS_MS) return;
  dernier = millis();

  float ti = lire(DEDANS), te = lire(DEHORS);
  if (n == COLONNES) {                  // l'écran est plein : on décale tout
    for (int i = 1; i < COLONNES; i++) { dedans[i - 1] = dedans[i]; dehors[i - 1] = dehors[i]; }
    n--;
  }
  dedans[n] = ti; dehors[n] = te; n++;
  minDedans = min(minDedans, ti); maxDedans = max(maxDedans, ti);
  minDehors = min(minDehors, te); maxDehors = max(maxDehors, te);
  float ampDedans = maxDedans - minDedans, ampDehors = maxDehors - minDehors;

  ecran.clearDisplay();
  ecrire(0, "in %.1f  out %.1f C", ti, te);
  if (ampDehors > 1) ecrire(10, "passe : %.0f %%", 100 * ampDedans / ampDehors);
  else ecrire(10, "chauffe dehors...");
  for (int i = 0; i < n; i++) {
    ecran.drawPixel(i, hauteur(dedans[i]), SSD1306_WHITE);
    if (i % 3 != 2) ecran.drawPixel(i, hauteur(dehors[i]), SSD1306_WHITE);
    if (i > 0) ecran.drawLine(i - 1, hauteur(dedans[i - 1]), i, hauteur(dedans[i]), SSD1306_WHITE);
  }
  ecran.display();
}
