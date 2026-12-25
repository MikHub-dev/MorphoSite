/*
  Construire un planificateur de voyage vers Mars (MorphoSite, projet 31)
  Trajet de Hohmann : il faut partir quand Mars a 44 degrés d'avance.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Avance -> broche 34
    Lancer -> broche 32 (autre patte sur ligne -)
    Rendez-vous -> broche 33 (puis 330 ohms vers ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int AVANCE = 34;
const int LANCER = 32;
const int ARRIVE = 33;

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
  pinMode(LANCER, INPUT_PULLUP);
  pinMode(ARRIVE, OUTPUT);
}

const float R_TERRE = 1, R_MARS = 1.524;               // en unités astronomiques
const float A_ = (R_TERRE + R_MARS) / 2;               // demi-grand axe : 1,262
const float EXC = (R_MARS - R_TERRE) / (R_MARS + R_TERRE);
const float VOYAGE = 0.5 * pow(A_, 1.5) * 365.25;      // Kepler : environ 259 jours
const float ANNEE_MARS = pow(R_MARS, 1.5) * 365.25;    // 687 jours
const float PIXELS = 20;                               // 1 UA = 20 pixels
bool enVol = false;
float jour = 0, avanceMars = 0;

// Position angulaire de la sonde après t jours : on résout l'équation de Kepler.
float angleSonde(float t, float &rayon) {
  float moyenne = PI * t / VOYAGE, e = moyenne;
  for (int i = 0; i < 8; i++) e -= (e - EXC * sin(e) - moyenne) / (1 - EXC * cos(e));   // Newton
  rayon = A_ * (1 - EXC * cos(e));
  return 2 * atan2(sqrt(1 + EXC) * sin(e / 2), sqrt(1 - EXC) * cos(e / 2));
}

void placer(float rayon, float angle, int taille) {
  int x = 96 + PIXELS * rayon * cos(angle), y = 32 - PIXELS * rayon * sin(angle);
  if (taille) ecran.fillCircle(x, y, taille, SSD1306_WHITE);
  else ecran.drawPixel(x, y, SSD1306_WHITE);
}

float marsA(float t) { return avanceMars * PI / 180 + TWO_PI * t / ANNEE_MARS; }

void setup() {
  preparer();
}

void loop() {
  if (!enVol && jour == 0) avanceMars = round(120.0 * analogRead(AVANCE) / 4095);
  if (appui(LANCER)) {
    if (jour > 0) { jour = 0; enVol = false; }         // retour au départ
    else enVol = true;
  }
  if (enVol) {
    jour = min(jour + 3, VOYAGE);
    if (jour >= VOYAGE) enVol = false;
    delay(60);
  }
  float rayon, angle = angleSonde(jour, rayon);
  float ecart = (marsA(jour) - angle) * 180 / PI;
  bool fini = jour >= VOYAGE;
  digitalWrite(ARRIVE, fini && fabs(ecart) < 3);

  ecran.clearDisplay();
  ecrire(0, "avance");
  ecrire(9, "%.0f deg", avanceMars);
  ecrire(24, "jour %.0f", jour);
  if (fini) {
    ecrire(38, fabs(ecart) < 3 ? "RENDEZ-VOUS" : "RATE de");
    if (fabs(ecart) >= 3) ecrire(48, "%.0f Mkm", 2 * R_MARS * sin(fabs(ecart) * PI / 360) * 149.6);
  }
  ecran.fillCircle(96, 32, 3, SSD1306_WHITE);          // le Soleil
  for (int d = 0; d < 360; d += 8) placer(R_TERRE, d * PI / 180, 0);
  for (int d = 0; d < 360; d += 6) placer(R_MARS, d * PI / 180, 0);
  for (float t = 0; t < jour; t += 4) { float r, a = angleSonde(t, r); placer(r, a, 0); }
  placer(R_TERRE, TWO_PI * jour / 365.25, 1);
  placer(R_MARS, marsA(jour), 2);
  if (jour > 0) placer(rayon, angle, 1);
  ecran.display();
}
