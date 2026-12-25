/*
  Construire une boîte à messages secrets RSA (MorphoSite, projet 19)
  RSA miniature : n = 33, e = 3, d = 7. Clé jouet, aucune sécurité réelle.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Message m -> broche 34
    Étape -> broche 32 (autre patte sur ligne -)
    Retrouvé -> broche 33 (puis 330 ohms vers ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int CHOIX = 34;
const int ETAPE = 32;
const int RETROUVE = 33;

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
  pinMode(ETAPE, INPUT_PULLUP);
  pinMode(RETROUVE, OUTPUT);
}

const int P_ = 3, Q_ = 11;            // les deux nombres premiers secrets de Bob
const int N_ = P_ * Q_;               // 33, public
const int PHI = (P_ - 1) * (Q_ - 1);  // 20, secret
const int E_ = 3;                     // exposant public
int d;                                // exposant secret, calculé au démarrage
int etape = 0;

// base puissance exposant, modulo n, par carrés successifs
long puissance(long base, int exposant, int n) {
  long r = 1;
  base %= n;
  while (exposant > 0) {
    if (exposant & 1) r = r * base % n;
    base = base * base % n;
    exposant >>= 1;
  }
  return r;
}

void setup() {
  preparer();
  for (d = 1; E_ * d % PHI != 1; d++);   // l'inverse de e modulo phi : 7
}

void loop() {
  if (appui(ETAPE)) etape = (etape + 1) % 4;
  int m = round(32.0 * analogRead(CHOIX) / 4095);
  long c = puissance(m, E_, N_);
  long retour = puissance(c, d, N_);
  digitalWrite(RETROUVE, etape == 3 && retour == m);

  ecran.clearDisplay();
  if (etape == 0) {
    ecrire(0, "ALICE ecrit");
    ecrire(20, "message m = %d", m);
    ecrire(40, "cadenas de Bob :");
    ecrire(50, "n = %d, e = %d", N_, E_);
  } else if (etape == 1) {
    ecrire(0, "ALICE chiffre");
    ecrire(20, "c = m^e mod n");
    ecrire(32, "  = %d^%d mod %d", m, E_, N_);
    ecrire(48, "c = %ld", c);
  } else if (etape == 2) {
    ecrire(0, "L'ESPION voit");
    ecrire(20, "n=%d e=%d c=%ld", N_, E_, c);
    ecrire(36, "Il lui manque d.");
    ecrire(48, "Il faut factoriser n");
  } else {
    ecrire(0, "BOB dechiffre");
    ecrire(20, "m = c^d mod n");
    ecrire(32, "  = %ld^%d mod %d", c, d, N_);
    ecrire(48, "m = %ld", retour);
  }
  ecran.display();
}
