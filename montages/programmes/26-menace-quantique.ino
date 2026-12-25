/*
  Construire une démonstration de Grover (MorphoSite, projet 26)
  Compare une recherche au hasard et l'algorithme de Grover, simulé.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Bits -> broche 34
    Un tour -> broche 32 (autre patte sur ligne -)
    > 90 % -> broche 33 (puis 330 ohms vers ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int BITS = 34;
const int CHERCHER = 32;
const int TROUVE = 33;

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
  pinMode(CHERCHER, INPUT_PULLUP);
  pinMode(TROUVE, OUTPUT);
}

int bits = 0, N_ = 8, secret, tour = 0;
float amplitude[128];

void nouveau(int b) {
  bits = b;
  N_ = 1 << b;                         // 2 puissance b possibilités
  secret = esp_random() % N_;
  tour = 0;
  for (int i = 0; i < N_; i++) amplitude[i] = 1 / sqrt(N_);   // toutes égales
}

// Un tour de Grover : retourner la bonne réponse, puis symétrie par la moyenne.
void grover() {
  amplitude[secret] = -amplitude[secret];
  float moyenne = 0;
  for (int i = 0; i < N_; i++) moyenne += amplitude[i] / N_;
  for (int i = 0; i < N_; i++) amplitude[i] = 2 * moyenne - amplitude[i];
  tour++;
}

void setup() {
  preparer();
}

void loop() {
  int b = 3 + round(4.0 * analogRead(BITS) / 4095);
  if (b != bits) nouveau(b);
  if (appui(CHERCHER)) grover();
  float chance = amplitude[secret] * amplitude[secret];
  digitalWrite(TROUVE, chance > 0.9);

  int ideal = floor(PI / 4 * sqrt(N_));
  ecran.clearDisplay();
  ecrire(0, "%d bits : %d codes", bits, N_);
  ecrire(9, "tour %d (ideal %d)", tour, ideal);
  ecrire(18, "Grover   %.0f %%", 100 * chance);
  ecrire(27, "hasard   %.0f %%", 100.0 * min(tour, N_) / N_);
  int large = max(1, 128 / N_);
  ecran.drawFastHLine(0, 52, 128, SSD1306_WHITE);
  for (int i = 0; i < N_; i++) {
    int h = round(15 * amplitude[i]);
    int l = large > 2 ? large - 1 : large;
    if (h > 0) ecran.fillRect(i * large, 52 - h, l, h, SSD1306_WHITE);
    if (h < 0) ecran.fillRect(i * large, 53, l, min(-h, 11), SSD1306_WHITE);
  }
  ecran.display();
}
