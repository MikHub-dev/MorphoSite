/*
  Construire un simulateur de satellite (MorphoSite, projet 21)
  Lance un satellite et vérifie que l'énergie et le moment cinétique se conservent.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Vitesse -> broche 34
    Lancer -> broche 32 (autre patte sur ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int VITESSE = 34;
const int LANCER = 32;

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
}

const double GM = 3.986e14;            // Terre, en m^3/s^2
const double R0 = 4.2157e7;            // distance de départ : orbite géostationnaire
const double TERRE = 6.371e6;
const double DT = 20;                  // un pas de calcul = 20 s
const double ECHELLE = 3.0e6;          // mètres par pixel
double x, y, vx, vy, temps;
bool enVol = false;
const char *fin = "";

double distanceCentre() { return sqrt(x * x + y * y); }
double energie() { return (vx * vx + vy * vy) / 2 - GM / distanceCentre(); }   // par kg
double moment() { return x * vy - y * vx; }                                    // par kg

int ex(double m) { return 86 + m / ECHELLE; }
int ey(double m) { return 32 - m / ECHELLE; }

void lancer(double v) {
  x = R0; y = 0; vx = 0; vy = v; temps = 0;
  enVol = true;
  fin = "";
  ecran.clearDisplay();
  ecran.fillCircle(ex(0), ey(0), TERRE / ECHELLE, SSD1306_WHITE);
}

// La gravité change la vitesse, toujours vers le centre de la Terre.
void pousser(double dt) {
  double r = distanceCentre(), a = -GM / (r * r * r);
  vx += a * x * dt;
  vy += a * y * dt;
}

// Un pas : demi-poussée, déplacement, demi-poussée (méthode saute-mouton).
void avancer() {
  pousser(DT / 2);
  x += vx * DT;
  y += vy * DT;
  pousser(DT / 2);
  temps += DT;
  double r = distanceCentre();
  if (r < TERRE) { enVol = false; fin = "ECRASE"; }
  if (r > 4 * R0) { enVol = false; fin = "PARTI"; }
}

void setup() {
  preparer();
  lancer(sqrt(GM / R0));
}

void loop() {
  double v = 1500 + 3500.0 * analogRead(VITESSE) / 4095;
  if (appui(LANCER)) lancer(v);
  for (int i = 0; i < 100 && enVol; i++) {
    avancer();
    if (i % 5 == 0) ecran.drawPixel(ex(x), ey(y), SSD1306_WHITE);
  }
  ecran.fillRect(0, 0, 56, 64, SSD1306_BLACK);
  ecrire(0, "v0=%.2f", v / 1000);
  ecrire(9, "km/s");
  ecrire(22, "E=%.2f", energie() / 1e6);
  ecrire(31, "MJ/kg");
  ecrire(42, "L=%.0f", moment() / 1e9);
  if (enVol) ecrire(54, "%.1f h", temps / 3600); else ecrire(54, "%s", fin);
  ecran.display();
}
