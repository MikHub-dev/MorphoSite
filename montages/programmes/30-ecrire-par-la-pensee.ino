/*
  Construire une machine à écrire sans clavier (MorphoSite, projet 30)
  Des ombres de la main sur un capteur deviennent des lettres (code Morse).

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Lumière -> broche 34 (et 10 kilo-ohms vers ligne -)
    Effacer -> broche 32 (autre patte sur ligne -)
    Impulsion -> broche 33 (puis 330 ohms vers ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int LUMIERE = 34;
const int EFFACER = 32;
const int IMPULSION = 33;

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
  pinMode(EFFACER, INPUT_PULLUP);
  pinMode(IMPULSION, OUTPUT);
}

const char *MORSE[] = {".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---",
  "-.-", ".-..", "--", "-.", "---", ".--.", "--.-", ".-.", "...", "-", "..-", "...-",
  ".--", "-..-", "-.--", "--.."};                        // de A à Z
const unsigned long LONG_MS = 400;     // au-delà, l'ombre est un trait
const unsigned long LETTRE_MS = 1000;  // après cette pause, la lettre est finie
float ambiance = -1;                   // lumière habituelle, suivie lentement
bool ombre = false;
unsigned long depuis = 0;
String motif = "", texte = "";
int trace[128];

char reconnaitre(const String &m) {
  for (int i = 0; i < 26; i++)
    if (m == MORSE[i]) return 'A' + i;
  return '?';
}

void setup() {
  preparer();
}

void loop() {
  float lumiere = 0;
  for (int i = 0; i < 16; i++) lumiere += analogRead(LUMIERE) / 16.0;   // moyenne : moins de bruit
  if (ambiance < 0) ambiance = lumiere;
  if (!ombre) ambiance = 0.98 * ambiance + 0.02 * lumiere;

  // Deux seuils différents pour ne pas hésiter.
  bool nouvelle = ombre ? lumiere < 0.85 * ambiance : lumiere < 0.70 * ambiance;
  unsigned long duree = millis() - depuis;
  if (nouvelle != ombre) {
    if (ombre && duree > 40) motif += duree > LONG_MS ? "-" : ".";      // fin d'une ombre
    ombre = nouvelle;
    depuis = millis();
  } else if (!ombre && motif.length() > 0 && duree > LETTRE_MS) {
    texte += reconnaitre(motif);
    motif = "";
    if (texte.length() > 10) texte = texte.substring(1);
  }
  if (appui(EFFACER)) { texte = ""; motif = ""; }
  digitalWrite(IMPULSION, ombre);

  for (int i = 1; i < 128; i++) trace[i - 1] = trace[i];
  trace[127] = constrain(30 - 18 * lumiere / max(ambiance, 1.0f), 8, 30);
  ecran.clearDisplay();
  ecrire(0, "motif : %s", motif.c_str());
  for (int i = 1; i < 128; i++) ecran.drawLine(i - 1, trace[i - 1], i, trace[i], SSD1306_WHITE);
  ecran.setTextSize(2);
  ecrire(42, "%s", texte.c_str());
  ecran.setTextSize(1);
  ecran.display();
}
