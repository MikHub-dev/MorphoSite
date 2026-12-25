/*
  Construire un simulateur d’assurance (MorphoSite, projet 14)
  Tire au sort des contrats de 10 ans avec 2 % d'inondation par an.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Un contrat -> broche 32 (autre patte sur ligne -)
    1 000 contrats -> broche 33 (autre patte sur ligne -)
    Inondation -> broche 25 (puis 330 ohms vers ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int UN = 32;
const int MILLE = 33;
const int INONDATION = 25;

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
  pinMode(UN, INPUT_PULLUP);
  pinMode(MILLE, INPUT_PULLUP);
  pinMode(INONDATION, OUTPUT);
}

const float P_AN = 0.02;               // une année sur cinquante
const int ANNEES = 10;
const long COUT = 50000;               // euros par sinistre
long contrats = 0, sinistres = 0, touches = 0;
bool dernier[ANNEES];

bool inondationCetteAnnee() {          // vrai avec la probabilité P_AN
  return esp_random() < P_AN * 4294967296.0;
}

bool tirerContrat() {
  int n = 0;
  for (int a = 0; a < ANNEES; a++) {
    dernier[a] = inondationCetteAnnee();
    n += dernier[a];
  }
  contrats++;
  sinistres += n;
  if (n > 0) touches++;                // au moins une inondation
  return n > 0;
}

void setup() {
  preparer();
}

void loop() {
  bool inonde = false;
  if (appui(UN)) { inonde = tirerContrat(); digitalWrite(INONDATION, inonde); }
  if (appui(MILLE)) { for (int i = 0; i < 1000; i++) inonde = tirerContrat(); digitalWrite(INONDATION, inonde); }

  ecran.clearDisplay();
  ecrire(0, "contrats : %ld", contrats);
  for (int a = 0; a < ANNEES && contrats > 0; a++) {      // les dix années du dernier contrat
    ecran.drawRect(a * 12, 11, 10, 10, SSD1306_WHITE);
    if (dernier[a]) ecran.fillRect(a * 12, 11, 10, 10, SSD1306_WHITE);
  }
  if (contrats > 0) {
    ecrire(26, "touches : %.1f %%", 100.0 * touches / contrats);
    ecrire(36, "theorie : %.1f %%", 100 * (1 - pow(1 - P_AN, ANNEES)));
    ecrire(47, "cout moyen par an :");
    ecrire(56, "%ld EUR", sinistres * COUT / (contrats * ANNEES));
  } else ecrire(26, "Appuie sur un bouton");
  ecran.display();
}
