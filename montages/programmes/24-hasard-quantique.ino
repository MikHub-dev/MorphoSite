/*
  Construire un dé à la manière quantique (MorphoSite, projet 24)
  Règle de Born : P(1) = amplitude au carré, avec le hasard matériel de la carte.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Tirer -> broche 32 (autre patte sur ligne -)
    × 100 -> broche 33 (autre patte sur ligne -)
    Amplitude -> broche 34
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <WiFi.h>               // radio allumée : le générateur de hasard utilise son bruit

const int TIRER = 32;
const int CENT = 33;
const int ANGLE = 34;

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
  pinMode(TIRER, INPUT_PULLUP);
  pinMode(CENT, INPUT_PULLUP);
}

float alpha, beta_;                    // amplitudes de 0 et de 1 : alpha² + beta² = 1
long tirages = 0, uns = 0;
int dernier = -1;
String suite = "";                     // les derniers bits obtenus
float ancienAngle = -10;

// Mesurer : 1 avec la probabilité beta², sinon 0 (règle de Born)
int mesurer() {
  double u = esp_random() / 4294967296.0;
  return u < beta_ * beta_ ? 1 : 0;
}

void tirer() {
  dernier = mesurer();
  tirages++;
  uns += dernier;
  suite += dernier;
  if (suite.length() > 21) suite = suite.substring(1);
}

void setup() {
  WiFi.mode(WIFI_STA);                 // on n'est connecté à aucun réseau
  preparer();
}

void loop() {
  float angle = 5 * round(18.0 * analogRead(ANGLE) / 4095);     // 0 à 90 degrés
  if (angle != ancienAngle) {          // nouvelle préparation : on recommence les comptes
    ancienAngle = angle;
    tirages = uns = 0; suite = ""; dernier = -1;
  }
  alpha = cos(angle * PI / 180);
  beta_ = sin(angle * PI / 180);
  if (appui(TIRER)) tirer();
  if (appui(CENT)) for (int i = 0; i < 100; i++) tirer();

  ecran.clearDisplay();
  ecrire(0, "%.2f|0> + %.2f|1>", alpha, beta_);
  ecrire(11, "%s", suite.c_str());
  ecrire(23, "tirages : %ld", tirages);
  if (tirages > 0) ecrire(33, "part de 1 : %.1f %%", 100.0 * uns / tirages);
  ecrire(43, "Born      : %.1f %%", 100 * beta_ * beta_);
  ecran.drawRect(0, 54, 128, 10, SSD1306_WHITE);
  if (tirages > 0) ecran.fillRect(0, 54, 128 * uns / tirages, 10, SSD1306_WHITE);
  ecran.display();
}
