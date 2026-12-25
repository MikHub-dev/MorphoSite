/*
  Construire la maquette d’un carrefour de Braess (MorphoSite, projet 17)
  Chaque groupe de voitures change de trajet tant qu'il y gagne (équilibre de Nash).

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Voitures -> broche 34
    Route C-D -> broche 32 (autre patte sur ligne -)
    Route ouverte -> broche 33 (puis 330 ohms vers ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int VOITURES = 34;
const int ROUTE = 32;
const int OUVERTE = 33;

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
  pinMode(ROUTE, INPUT_PULLUP);
  pinMode(OUVERTE, OUTPUT);
}

bool ouverte = false;
const int GROUPES = 200;              // les voitures choisissent par petits groupes

// Trajets : 0 = A-C-B, 1 = A-D-B, 2 = A-C-D-B (la nouvelle route)
int nb[3];

// Temps d'un trajet, en minutes, pour v voitures par groupe.
float duree(int trajet, float v) {
  float ac = (nb[0] + nb[2]) * v / 100;       // tronçon qui se bouche
  float db = (nb[1] + nb[2]) * v / 100;       // tronçon qui se bouche
  if (trajet == 0) return ac + 45;
  if (trajet == 1) return 45 + db;
  return ac + 0 + db;
}

// Un groupe change de trajet s'il y gagne ; on s'arrête quand personne ne bouge.
void chercherEquilibre(float v) {
  nb[0] = GROUPES; nb[1] = nb[2] = 0;
  bool bouge = true;
  for (int tour = 0; bouge && tour < 5000; tour++) {
    bouge = false;
    for (int de = 0; de < 3; de++)
      for (int vers = 0; vers < (ouverte ? 3 : 2); vers++) {
        if (de == vers || nb[de] == 0) continue;
        float avant = duree(de, v);
        nb[de]--; nb[vers]++;
        if (duree(vers, v) < avant - 0.001) bouge = true;
        else { nb[de]++; nb[vers]--; }        // pas mieux : il reste
      }
  }
}

void setup() {
  preparer();
}

void loop() {
  if (appui(ROUTE)) ouverte = !ouverte;
  digitalWrite(OUVERTE, ouverte);
  int voitures = 200 * round(40.0 * analogRead(VOITURES) / 4095);    // de 0 à 8000
  float v = (float)voitures / GROUPES;
  chercherEquilibre(v);
  float t = 0;                                // temps du trajet le plus long utilisé
  for (int i = 0; i < 3; i++) if (nb[i] > 0) t = max(t, duree(i, v));

  ecran.clearDisplay();
  ecrire(0, "%d voitures", voitures);
  ecrire(10, "route C-D %s", ouverte ? "OUVERTE" : "fermee");
  ecrire(20, "A-C-B   : %.0f", nb[0] * v);
  ecrire(29, "A-D-B   : %.0f", nb[1] * v);
  ecrire(38, "A-C-D-B : %.0f", nb[2] * v);
  ecran.setTextSize(2);
  ecrire(49, "%.0f min", t);
  ecran.setTextSize(1);
  ecran.display();
}
