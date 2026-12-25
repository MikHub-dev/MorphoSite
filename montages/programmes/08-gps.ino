/*
  Construire un récepteur GPS (MorphoSite, projet 8)
  Affiche la position, la distance au point de départ, puis l'erreur sans relativité.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    GPS : VCC -> ligne +, GND -> ligne -, TXD -> 26, RXD -> 25
    Page -> broche 32 (autre patte sur ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX, TinyGPSPlus.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <TinyGPSPlus.h>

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

TinyGPSPlus gps;
bool pageRelativite = false;
bool departConnu = false;
double latDepart, lonDepart;

const double C = 299792458.0;                  // vitesse de la lumière, en m/s
const double AVANCE_PAR_JOUR = 45.7e-6 - 7.2e-6;   // effet de la gravité moins effet de la vitesse

void setup() {
  preparer();
  Serial2.begin(9600, SERIAL_8N1, 26, 25);     // RX = 26 (relié à TXD), TX = 25
}

void pagePosition() {
  if (!gps.location.isValid()) {
    ecrire(0, "Recherche...");
    ecrire(14, "satellites : %d", (int)gps.satellites.value());
    ecrire(34, "Va dehors ou pres");
    ecrire(44, "d'une fenetre.");
    return;
  }
  double lat = gps.location.lat(), lon = gps.location.lng();
  if (!departConnu) { latDepart = lat; lonDepart = lon; departConnu = true; }
  ecrire(0, "lat %.5f", lat);
  ecrire(12, "lon %.5f", lon);
  ecrire(24, "satellites : %d", (int)gps.satellites.value());
  ecrire(40, "depuis le depart :");
  ecrire(52, "%.0f m", TinyGPSPlus::distanceBetween(latDepart, lonDepart, lat, lon));
}

void pageErreur() {
  double jours = millis() / 86400000.0;
  double metres = C * AVANCE_PAR_JOUR * jours;       // d = c x (delta t)
  ecrire(0, "Sans la relativite");
  ecrire(14, "allume : %lu s", millis() / 1000);
  ecrire(26, "erreur : %.1f m", metres);
  ecrire(42, "en un jour :");
  ecrire(54, "%.1f km", C * AVANCE_PAR_JOUR / 1000);
}

void loop() {
  while (Serial2.available()) gps.encode(Serial2.read());
  if (appui(PAGE)) pageRelativite = !pageRelativite;
  ecran.clearDisplay();
  if (pageRelativite) pageErreur(); else pagePosition();
  ecran.display();
}
