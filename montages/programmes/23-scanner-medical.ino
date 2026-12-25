/*
  Construire un mini-scanner à lumière (MorphoSite, projet 23)
  Quatre mesures de lumière, puis on retrouve les quatre cases cachées.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Mesure -> broche 32 (autre patte sur ligne -)
    Source -> broche 33 (puis 330 ohms vers ligne -)
    Lumière -> broche 34 (et 10 kilo-ohms vers ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int MESURE = 32;
const int SOURCE = 33;
const int CAPTEUR = 34;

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
  pinMode(MESURE, INPUT_PULLUP);
  pinMode(SOURCE, OUTPUT);
}

// La grille cachée :   a | b      On vise successivement a+b, c+d, a+c, a+d
//                      c | d      (deux cases l'une derrière l'autre)
const char *VISEES[] = {"lumiere seule", "a puis b", "c puis d", "a puis c", "a puis d"};
int etape = 0;                         // 0 : rien devant, puis 4 mesures
float mesure[5];                       // quantité de lumière reçue, 0 à 1
float epaisseur[5];                    // ln(I0 / I)
const float UNE_COUCHE = 0.35;         // une feuille de calque, à étalonner chez toi

// Lumière de la LED seule : on retire la lumière de la pièce.
float lireLumiere() {
  long avec = 0, sans = 0;
  for (int i = 0; i < 32; i++) {
    digitalWrite(SOURCE, HIGH); delay(20); avec += analogRead(CAPTEUR);
    digitalWrite(SOURCE, LOW);  delay(20); sans += analogRead(CAPTEUR);
  }
  return max((avec - sans) / 32.0 / 4095, 0.0005);
}

void setup() {
  preparer();
}

void loop() {
  if (appui(MESURE)) {
    if (etape == 5) etape = 0;
    else {
      mesure[etape] = lireLumiere();
      epaisseur[etape] = log(mesure[0] / mesure[etape]) / UNE_COUCHE;
      etape++;
    }
  }

  ecran.clearDisplay();
  if (etape < 5) {
    ecrire(0, "Mesure %d sur 5", etape + 1);
    ecrire(12, "%s", VISEES[etape]);
    for (int i = 1; i < etape; i++) ecrire(24 + 10 * (i - 1), "%s : %.1f", VISEES[i], epaisseur[i]);
  } else {
    // Le système : a+b=p, c+d=q, a+c=r, a+d=s
    float p = epaisseur[1], q = epaisseur[2], r = epaisseur[3], s = epaisseur[4];
    float a = (r + s - q) / 2, b = p - a, c = r - a, d = s - a;
    ecrire(0, "Cases trouvees");
    ecran.drawRect(0, 14, 90, 24, SSD1306_WHITE);
    ecran.drawRect(0, 37, 90, 24, SSD1306_WHITE);
    ecran.drawFastVLine(45, 14, 47, SSD1306_WHITE);
    ecran.setCursor(10, 22); ecran.printf("%.1f", a);
    ecran.setCursor(55, 22); ecran.printf("%.1f", b);
    ecran.setCursor(10, 45); ecran.printf("%.1f", c);
    ecran.setCursor(55, 45); ecran.printf("%.1f", d);
  }
  ecran.display();
}
