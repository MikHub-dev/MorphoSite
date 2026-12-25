/*
  Construire un thermostat (MorphoSite, projet 13)
  Régulation tout ou rien avec un écart de 0,5 degré autour de la consigne.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    TMP36 -> broche 34
    Consigne -> broche 35
    Chauffage -> broche 32 (puis 330 ohms vers ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int CAPTEUR = 34;
const int CONSIGNE = 35;
const int CHAUFFAGE = 32;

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
  pinMode(CHAUFFAGE, OUTPUT);
}

const float ECART = 0.5;             // tout ou rien, à 0,5 degré près
const float K = 0.05, T_MAX = 25;    // la pièce de la page : k par minute, équilibre à 25 °C
bool chauffe = false;
float lisse = -100;                  // température lissée

float lireTemperature() {
  long somme = 0;
  for (int i = 0; i < 64; i++) somme += analogReadMilliVolts(CAPTEUR);
  return somme / 64.0 / 10.0 - 50;
}

// Durée pour passer de t à la consigne c : T(t) = 25 - (25 - t0) e^(-k t)
float minutesPour(float t, float c) {
  return log((T_MAX - t) / (T_MAX - c)) / K;
}

void setup() {
  preparer();
}

void loop() {
  float t = lireTemperature();
  lisse = lisse < -50 ? t : 0.8 * lisse + 0.2 * t;
  float consigne = 15 + round(20.0 * analogRead(CONSIGNE) / 4095) / 2;   // de 15 à 25 par demi-degré

  if (lisse < consigne - ECART) chauffe = true;
  if (lisse > consigne + ECART) chauffe = false;
  digitalWrite(CHAUFFAGE, chauffe);

  ecran.clearDisplay();
  ecrire(0, "mesure   %5.1f C", lisse);
  ecrire(10, "consigne %5.1f C", consigne);
  ecrire(20, "ecart    %+5.1f C", consigne - lisse);
  ecrire(34, chauffe ? "CHAUFFAGE ALLUME" : "chauffage eteint");
  if (chauffe && lisse < consigne && consigne < T_MAX)
    ecrire(46, "atteint en %.1f min", minutesPour(lisse, consigne));
  int x = constrain((lisse - 15) * 12.7, 0, 127), xc = constrain((consigne - 15) * 12.7, 0, 127);
  ecran.fillRect(0, 58, x, 5, SSD1306_WHITE);
  ecran.drawFastVLine(xc, 55, 9, SSD1306_WHITE);
  ecran.display();
  delay(50);
}
