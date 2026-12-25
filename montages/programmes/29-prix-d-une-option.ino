/*
  Construire une calculette de prix d’option (MorphoSite, projet 29)
  Formule de Black-Scholes : droit d'acheter à 100 € dans six mois, taux 2 %.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Cours -> broche 34
    Volatilité -> broche 35
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int COURS = 34;
const int VOLATILITE = 35;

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

void preparer() {
  Serial.begin(115200);
  Wire.begin(27, 14);                       // SDA, SCL
  ecran.begin(SSD1306_SWITCHCAPVCC, 0x3C);
  ecran.setTextColor(SSD1306_WHITE);
  ecran.setTextWrap(false);
}

const float K = 100, R = 0.02, T_ = 0.5;    // prix convenu, taux, durée (6 mois)

// Aire sous la courbe en cloche, à gauche de x.
double repartition(double x) { return 0.5 * erfc(-x / sqrt(2)); }

double black_scholes(double s, double sigma) {
  double d1 = (log(s / K) + (R + sigma * sigma / 2) * T_) / (sigma * sqrt(T_));
  double d2 = d1 - sigma * sqrt(T_);
  return s * repartition(d1) - K * exp(-R * T_) * repartition(d2);
}

int ex(double s) { return (s - 80) * 127 / 40; }        // cours de 80 à 120
int ey(double prix) { return 63 - prix * 1.45; }

void setup() {
  preparer();
}

void loop() {
  double s = 80 + round(40.0 * analogRead(COURS) / 4095);
  double sigma = (5 + round(45.0 * analogRead(VOLATILITE) / 4095)) / 100;
  double prix = black_scholes(s, sigma);

  ecran.clearDisplay();
  ecrire(0, "S=%.0f sigma=%.0f%%", s, 100 * sigma);
  ecrire(11, "prix : %.2f EUR", prix);
  ecrire(22, "gain si fin : %.0f", max(s - K, 0.0));
  for (int x = 0; x < 128; x++) {
    double cours = 80 + x * 40.0 / 127;
    int y = ey(black_scholes(cours, sigma));
    if (y >= 31) ecran.drawPixel(x, y, SSD1306_WHITE);                        // prix aujourd'hui
    if (x % 3 == 0) ecran.drawPixel(x, ey(max(cours - K, 0.0)), SSD1306_WHITE); // gain à la fin
  }
  if (ey(prix) >= 31) ecran.fillCircle(ex(s), ey(prix), 2, SSD1306_WHITE);
  ecran.display();
}
