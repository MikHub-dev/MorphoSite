/*
  Construire un afficheur de QR codes taché (MorphoSite, projet 18)
  Fabrique un QR code, puis y pose une tache de plus en plus grande.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Message -> broche 32 (autre patte sur ligne -)
    Tache -> broche 33 (autre patte sur ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <qrcode.h>             // fourni avec les cartes « esp32 »

const int MESSAGE = 32;
const int TACHE = 33;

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
  pinMode(MESSAGE, INPUT_PULLUP);
  pinMode(TACHE, INPUT_PULLUP);
}

const char *MESSAGES[] = {"MORPHOSITE", "TASSE ET DONUT", "LES MATHS PARTOUT", "MIKAEL PILOTE LE DRONE"};
int message = 0, tache = 0;                 // tache : côté de la tache, en carrés
int taille = 0, abimes = 0;
bool aRefaire = true;                       // on ne redessine que si un bouton a servi

// La place est fixe (21 x 21). La bibliothèque donne au code correcteur tout ce que
// le message laisse libre : plus le message est court, mieux il est protégé.
const char *niveau(int lettres) {
  return lettres <= 10 ? "H 30%" : lettres <= 16 ? "Q 25%" : lettres <= 20 ? "M 15%" : "L 7%";
}

// La tache part du coin en bas à droite, loin des trois grands carrés de repérage.
bool sousLaTache(int x, int y) {
  return x >= taille - tache && y >= taille - tache;
}

// Appelée par la bibliothèque quand le code est prêt.
void dessiner(esp_qrcode_handle_t code) {
  taille = esp_qrcode_get_size(code);
  abimes = 0;
  int bord = (64 - 2 * taille) / 2;
  ecran.fillRect(0, 0, 64, 64, SSD1306_WHITE);
  for (int y = 0; y < taille; y++)
    for (int x = 0; x < taille; x++) {
      bool noir = esp_qrcode_get_module(code, x, y);
      if (sousLaTache(x, y)) { noir = !noir; abimes++; }      // couleur inversée : carré faux
      if (noir) ecran.fillRect(bord + 2 * x, bord + 2 * y, 2, 2, SSD1306_BLACK);
    }
}

void setup() {
  preparer();
}

void loop() {
  if (appui(MESSAGE)) { message = (message + 1) % 4; aRefaire = true; }
  if (appui(TACHE))   { tache = (tache + 1) % 10; aRefaire = true; }
  if (!aRefaire) return;
  aRefaire = false;

  ecran.clearDisplay();
  esp_qrcode_config_t reglages = {};
  reglages.display_func = dessiner;
  reglages.max_qrcode_version = 1;           // le plus petit : 21 x 21 carrés
  reglages.qrcode_ecc_level = ESP_QRCODE_ECC_LOW;   // au moins L, plus si possible
  esp_qrcode_generate(&reglages, MESSAGES[message]);

  String texte = MESSAGES[message];
  for (int i = 0; i < (int)texte.length(); i++) {            // 10 lettres par ligne
    ecran.setCursor(68 + 6 * (i % 10), 1 + 9 * (i / 10));
    ecran.print(texte[i]);
  }
  ecran.setCursor(68, 32); ecran.print(niveau(texte.length()));
  ecran.setCursor(68, 42); ecran.printf("tache %dx%d", tache, tache);
  ecran.setCursor(68, 54); ecran.printf("%d faux", abimes);
  ecran.display();
}
