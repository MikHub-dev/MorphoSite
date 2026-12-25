/*
  Construire une mini-prévision météo (MorphoSite, projet 10)
  Prévoit la température par la tangente, puis montre la diffusion entre trois cases.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    TMP36 -> broche 34
    Réglage α -> broche 35
    Page -> broche 32 (autre patte sur ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int CAPTEUR = 34;
const int ALPHA = 35;
const int PAGE = 32;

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
  pinMode(PAGE, INPUT_PULLUP);
}

const int NB = 60;                       // les 60 dernières mesures
const float PAS = 1.0;                   // une mesure par seconde
const float AVANCE = 60;                 // prévision à 60 secondes
float mesures[NB];
int nb = 0;
unsigned long prochaine = 0;
bool pageDiffusion = false;

float lireTemperature() {
  long somme = 0;
  for (int i = 0; i < 64; i++) somme += analogReadMilliVolts(CAPTEUR);
  return somme / 64.0 / 10.0 - 50;       // T = 100 x U - 50
}

void mesurer() {
  if (millis() < prochaine) return;
  prochaine = millis() + 1000 * PAS;
  if (nb == NB) {
    for (int i = 1; i < NB; i++) mesures[i - 1] = mesures[i];
    nb--;
  }
  mesures[nb++] = lireTemperature();
}

// Pente de la droite la plus proche des 20 dernières mesures (moindres carrés).
float pente() {
  int n = min(nb, 20);
  if (n < 2) return 0;
  float mx = (n - 1) / 2.0, my = 0, haut = 0, bas = 0;
  for (int i = 0; i < n; i++) my += mesures[nb - n + i] / n;
  for (int i = 0; i < n; i++) {
    haut += (i - mx) * (mesures[nb - n + i] - my);
    bas += (i - mx) * (i - mx);
  }
  return haut / bas / PAS;               // degrés par seconde
}

void afficherPrevision() {
  float t = mesures[nb - 1], v = pente();
  float prevision = t + AVANCE * v;      // f(x + h) = f(x) + h f'(x)
  ecrire(0, "T = %.1f C", t);
  ecrire(10, "pente %+.2f C/min", 60 * v);
  ecrire(20, "dans 1 min : %.1f C", prevision);
  for (int i = 0; i < nb; i++)
    ecran.drawPixel(i, constrain(48 - (mesures[i] - t) * 6, 31, 63), SSD1306_WHITE);
  ecran.drawLine(nb, 48, nb + 60, constrain(48 - (prevision - t) * 6, 31, 63), SSD1306_WHITE);
}

void afficherDiffusion() {
  float alpha = analogRead(ALPHA) / 4095.0, milieu = 25;
  ecrire(0, "20 | T | 20  a=%.2f", alpha);
  for (int pas = 0; pas < 6; pas++) {
    int y = 63 - constrain((milieu - 15) * 3, 0, 40);
    ecran.fillRect(4 + pas * 21, y, 14, 63 - y, SSD1306_WHITE);
    if (pas < 4) { ecran.setCursor(pas * 32, 12); ecran.printf("%.1f", milieu); }
    milieu = milieu + alpha * (20 - 2 * milieu + 20);
  }
  ecran.drawFastHLine(0, 63 - 15, 128, SSD1306_WHITE);   // 20 degrés
  ecran.setCursor(80, 22);
  ecran.print(alpha <= 0.5 ? "stable" : "INSTABLE");
}

void setup() {
  preparer();
}

void loop() {
  mesurer();
  if (appui(PAGE)) pageDiffusion = !pageDiffusion;
  ecran.clearDisplay();
  if (pageDiffusion) afficherDiffusion(); else afficherPrevision();
  ecran.display();
}
