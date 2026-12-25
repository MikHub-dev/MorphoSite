/*
  Construire un simulateur de risque boursier (MorphoSite, projet 15)
  Marche au hasard de 25 jours, histogramme et perte à craindre (VaR 95 %).

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    25 jours -> broche 32 (autre patte sur ligne -)
    × 1 000 -> broche 33 (autre patte sur ligne -)
    Gain -> broche 25 (puis 330 ohms vers ligne -)
    Perte -> broche 26 (puis 330 ohms vers ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int JOUER = 32;
const int MILLE = 33;
const int HAUSSE = 25;
const int BAISSE = 26;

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
  pinMode(JOUER, INPUT_PULLUP);
  pinMode(MILLE, INPUT_PULLUP);
  pinMode(HAUSSE, OUTPUT);
  pinMode(BAISSE, OUTPUT);
}

const int JOURS = 25;
const float PAS = 1.0;                         // plus ou moins 1 % par jour
const float VAR95 = 1.645 * PAS * sqrt(JOURS); // 8,2 %
int cours[JOURS + 1];                          // en % par rapport au départ
long essais = 0, dessous = 0, compte[2 * JOURS + 1];
double sommeCarres = 0;
bool voirCloche = false;

int jouer() {
  cours[0] = 0;
  for (int j = 1; j <= JOURS; j++)
    cours[j] = cours[j - 1] + (esp_random() & 1 ? 1 : -1);   // pile : +1, face : -1
  int fin = cours[JOURS];
  essais++;
  compte[fin + JOURS]++;
  sommeCarres += fin * fin;
  if (fin < -VAR95) dessous++;
  return fin;
}

void afficherMarche() {
  ecran.drawFastHLine(0, 37, 128, SSD1306_WHITE);
  for (int j = 1; j <= JOURS; j++)
    ecran.drawLine((j - 1) * 5, 37 - 2 * cours[j - 1], j * 5, 37 - 2 * cours[j], SSD1306_WHITE);
  ecrire(0, "25 jours : %+d %%", cours[JOURS]);
}

void afficherCloche() {
  long plusGrand = 1;
  for (long c : compte) plusGrand = max(plusGrand, c);
  for (int i = 0; i <= JOURS; i++) {           // seules les valeurs impaires sont possibles
    int h = compte[2 * i] * 34 / plusGrand;
    ecran.fillRect(i * 5, 63 - h, 4, h, SSD1306_WHITE);
  }
  int seuil = (JOURS - VAR95) / 2 * 5;
  for (int y = 28; y < 64; y += 3) ecran.drawPixel(seuil, y, SSD1306_WHITE);
  ecrire(0, "%ld essais s=%.1f%%", essais, sqrt(sommeCarres / essais));
  ecrire(10, "sous -%.1f%% : %.1f%%", VAR95, 100.0 * dessous / essais);
}

void setup() {
  preparer();
  jouer();
}

void loop() {
  if (appui(JOUER)) { jouer(); voirCloche = false; }
  if (appui(MILLE)) { for (int i = 0; i < 1000; i++) jouer(); voirCloche = true; }
  digitalWrite(HAUSSE, cours[JOURS] > 0);
  digitalWrite(BAISSE, cours[JOURS] < 0);
  ecran.clearDisplay();
  if (voirCloche) afficherCloche(); else afficherMarche();
  ecran.display();
}
