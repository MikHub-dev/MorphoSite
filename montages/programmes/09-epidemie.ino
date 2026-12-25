/*
  Construire un simulateur d’épidémie (MorphoSite, projet 9)
  Modèle SIR calculé jour par jour par la méthode d'Euler.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Contagion β -> broche 34
    Guérison γ -> broche 35
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int CONTAGION = 34;
const int GUERISON = 35;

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

const int N = 1000;              // population
const float MALADES_DEPART = 10;

void setup() {
  preparer();
}

void loop() {
  float beta  = round(100.0 * analogRead(CONTAGION) / 4095) / 100;   // de 0 à 1 par jour
  float gamma_ = round(50.0 * analogRead(GUERISON) / 4095) / 100;    // de 0 à 0,5 par jour

  float S = N - MALADES_DEPART, I = MALADES_DEPART, R = 0;
  float pic = I;
  int jourPic = 0;
  ecran.clearDisplay();
  for (int jour = 0; jour < 128; jour++) {             // un pixel = un jour
    ecran.drawPixel(jour, 63 - I * 44 / N, SSD1306_WHITE);
    ecran.drawFastVLine(jour, 63 - I * 44 / N, I * 44 / N, SSD1306_WHITE);
    if (jour % 4 == 0) ecran.drawPixel(jour, 63 - R * 44 / N, SSD1306_WHITE);
    if (I > pic) { pic = I; jourPic = jour; }

    float contaminations = beta * S * I / N;
    float guerisons = gamma_ * I;
    S -= contaminations;
    I += contaminations - guerisons;
    R += guerisons;
  }
  ecrire(0, "b=%.2f g=%.2f R0=%.1f", beta, gamma_, gamma_ > 0 ? beta / gamma_ : 99.9);
  ecrire(9, "pic %.0f, jour %d", pic, jourPic);
  ecran.display();
  delay(50);
}
