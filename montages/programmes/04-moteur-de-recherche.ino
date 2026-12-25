/*
  Construire le calcul d’un moteur de recherche (MorphoSite, projet 4)
  Un demi-additionneur à boutons, et la requête chat ET noir SAUF chaton.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    a -> broche 32 (autre patte sur ligne -)
    b -> broche 33 (autre patte sur ligne -)
    Somme -> broche 25 (puis 330 ohms vers ligne -)
    Retenue -> broche 26 (puis 330 ohms vers ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int BIT_A = 32;
const int BIT_B = 33;
const int SOMME = 25;
const int RETENUE = 26;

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
  pinMode(BIT_A, INPUT_PULLUP);
  pinMode(BIT_B, INPUT_PULLUP);
  pinMode(SOMME, OUTPUT);
  pinMode(RETENUE, OUTPUT);
}

// L'index : pour chaque mot, un bit par page (bit n = 1 si le mot est dans la page n).
const uint16_t CHAT   = (1 << 1) | (1 << 5) | (1 << 9);
const uint16_t NOIR   = (1 << 3) | (1 << 5) | (1 << 9);
const uint16_t CHATON = (1 << 9);

// Écrit la liste des pages contenues dans l'ensemble.
void ecrirePages(int y, const char *requete, uint16_t ensemble) {
  ecrire(y, "%s:", requete);
  for (int page = 0; page < 16; page++)
    if (ensemble & (1 << page)) {
      ecran.print(' ');
      ecran.print(page);
    }
}

void setup() {
  preparer();
}

void loop() {
  bool a = digitalRead(BIT_A) == LOW;    // bouton pressé = 1
  bool b = digitalRead(BIT_B) == LOW;
  // somme : OU exclusif ; retenue : ET
  bool somme = a ^ b;
  bool retenue = a && b;
  digitalWrite(SOMME, somme);
  digitalWrite(RETENUE, retenue);

  ecran.clearDisplay();
  ecrire(0, "a=%d  b=%d", a, b);
  ecrire(10, "a+b = %d%d en binaire", retenue, somme);
  ecrire(20, "ET:%d OU:%d NON-ET:%d", a && b, a || b, !(a && b));
  ecran.drawFastHLine(0, 31, 128, SSD1306_WHITE);
  ecrirePages(36, "chat ET noir", CHAT & NOIR);
  ecrirePages(46, "chat OU noir", CHAT | NOIR);
  ecrirePages(56, "SAUF chaton", CHAT & NOIR & ~CHATON);
  ecran.display();
}
