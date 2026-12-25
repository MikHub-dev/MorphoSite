/*
  Construire une maquette de chiffrement bruité (MorphoSite, projet 27)
  LWE miniature (q = 97, n = 4) : on envoie un bit caché dans du bruit. Aucune sécurité réelle.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Envoyer -> broche 32 (autre patte sur ligne -)
    Bruit -> broche 34
    Bit reçu -> broche 33 (puis 330 ohms vers ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int ENVOYER = 32;
const int BRUIT = 34;
const int JUSTE = 33;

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
  pinMode(ENVOYER, INPUT_PULLUP);
  pinMode(JUSTE, OUTPUT);
}

const int Q_ = 97, N_ = 4;             // tout se calcule modulo 97
int secret[N_], a[N_];
int bit_ = 0, erreur = 0, b = 0, reste = 0, lu = 0;
long envois = 0, justes = 0;
int ancienBruit = -1;

int mod(int x) { return ((x % Q_) + Q_) % Q_; }

void envoyer(int bruitMax) {
  int produit = 0;
  for (int i = 0; i < N_; i++) {
    a[i] = esp_random() % Q_;          // vecteur public, tiré au hasard
    produit += a[i] * secret[i];
  }
  bit_ = esp_random() & 1;
  erreur = (int)(esp_random() % (2 * bruitMax + 1)) - bruitMax;
  b = mod(produit + erreur + bit_ * (Q_ / 2));     // ce qui circule : a et b

  // Le destinataire connaît le secret : il retire le produit.
  reste = mod(b - produit);
  lu = (reste > Q_ / 4 && reste < 3 * Q_ / 4) ? 1 : 0;   // plus près de 48 ou de 0 ?
  envois++;
  justes += (lu == bit_);
}

void setup() {
  preparer();
  for (int &s : secret) s = esp_random() % Q_;
}

void loop() {
  int bruit = 1 + round(39.0 * analogRead(BRUIT) / 4095);
  if (bruit != ancienBruit) { ancienBruit = bruit; envois = justes = 0; }
  if (appui(ENVOYER)) envoyer(bruit);
  digitalWrite(JUSTE, envois > 0 && lu == bit_);

  ecran.clearDisplay();
  ecrire(0, "bruit max : %d", bruit);
  if (envois > 0) {
    ecrire(10, "a=%d %d %d %d", a[0], a[1], a[2], a[3]);
    ecrire(19, "b=%d", b);
    ecrire(29, "b - a.s = %d", reste);
    ecran.drawFastHLine(0, 44, 97, SSD1306_WHITE);
    ecran.drawFastVLine(24, 41, 7, SSD1306_WHITE);
    ecran.drawFastVLine(72, 41, 7, SSD1306_WHITE);
    ecran.fillCircle(reste, 44, 2, SSD1306_WHITE);
    ecran.setCursor(102, 41); ecran.print("0-96");
    ecrire(54, "bit %d lu %d  %ld/%ld", bit_, lu, justes, envois);
  } else ecrire(24, "Appuie sur ENVOYER");
  ecran.display();
}
