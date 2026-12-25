/*
  Construire la grotte d’Ali Baba (MorphoSite, projet 28)
  Jeu à deux : prouver que l'on connaît le mot de passe sans le dire.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Gauche -> broche 32 (autre patte sur ligne -)
    Droite -> broche 33 (autre patte sur ligne -)
    Réussi -> broche 25 (puis 330 ohms vers ligne -)
    Raté -> broche 26 (puis 330 ohms vers ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int GAUCHE = 32;
const int DROITE = 33;
const int REUSSI = 25;
const int RATE = 26;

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
  pinMode(GAUCHE, INPUT_PULLUP);
  pinMode(DROITE, INPUT_PULLUP);
  pinMode(REUSSI, OUTPUT);
  pinMode(RATE, OUTPUT);
}

bool connaitLeSecret = true;
int entree = 0, demande = 0;           // 0 : gauche, 1 : droite
int tour = 0;
bool pris = false;

void recommencer() {
  tour = 0; pris = false;
  digitalWrite(REUSSI, LOW); digitalWrite(RATE, LOW);
}

// Un tour : le joueur choisit son entrée sans la montrer, puis la carte demande une sortie.
void jouer(int choix) {
  if (pris) recommencer();
  entree = choix;
  demande = esp_random() & 1;
  bool ok = connaitLeSecret || entree == demande;   // le secret ouvre la porte du fond
  tour++;
  pris = !ok;
  digitalWrite(REUSSI, ok); digitalWrite(RATE, !ok);
}

void dessinerGrotte() {
  ecran.drawCircle(103, 38, 22, SSD1306_WHITE);
  ecran.drawCircle(103, 38, 12, SSD1306_WHITE);
  ecran.fillRect(100, 48, 7, 14, SSD1306_BLACK);          // l'entrée, en bas
  ecran.drawFastVLine(103, 16, 11, SSD1306_WHITE);        // la porte secrète, en haut
  if (tour > 0) {
    ecran.fillCircle(entree ? 120 : 86, 38, 2, SSD1306_WHITE);
    ecran.setCursor(demande ? 114 : 86, 56);
    ecran.print(demande ? ">" : "<");
  }
}

void setup() {
  preparer();
}

void loop() {
  bool g = digitalRead(GAUCHE) == LOW, d = digitalRead(DROITE) == LOW;
  if (g || d) {
    for (int i = 0; i < 15; i++) {                        // 0,15 s pour appuyer sur les deux
      delay(10);
      g = g || digitalRead(GAUCHE) == LOW;
      d = d || digitalRead(DROITE) == LOW;
    }
    if (g && d) { connaitLeSecret = !connaitLeSecret; recommencer(); }
    else if (g || d) jouer(d ? 1 : 0);
    while (digitalRead(GAUCHE) == LOW || digitalRead(DROITE) == LOW) delay(10);
  }

  ecran.clearDisplay();
  ecrire(0, connaitLeSecret ? "Il CONNAIT le secret" : "Il TRICHE");
  ecrire(14, "tour %d", tour);
  if (tour > 0) {
    ecrire(24, "sors a %s", demande ? "droite" : "gauche");
    ecrire(34, pris ? "PRIS !" : "reussi");
  }
  double chance = pow(0.5, tour);
  ecrire(46, "tricher :");
  if (tour < 7) ecrire(56, "%.1f %%", 100 * chance);
  else ecrire(56, "1 sur %.0f", 1 / chance);
  dessinerGrotte();
  ecran.display();
}
