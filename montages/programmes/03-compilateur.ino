/*
  Construire un vérificateur de types (MorphoSite, projet 3)
  Refuse somme(3, "cinq") avant de l'exécuter, comme un compilateur.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    a -> broche 32 (autre patte sur ligne -)
    b -> broche 33 (autre patte sur ligne -)
    Accepté -> broche 25 (puis 330 ohms vers ligne -)
    Refusé -> broche 26 (puis 330 ohms vers ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int ARGUMENT_A = 32;
const int ARGUMENT_B = 33;
const int ACCEPTE = 25;
const int REFUSE = 26;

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
  pinMode(ARGUMENT_A, INPUT_PULLUP);
  pinMode(ARGUMENT_B, INPUT_PULLUP);
  pinMode(ACCEPTE, OUTPUT);
  pinMode(REFUSE, OUTPUT);
}

enum Type { ENTIER, TEXTE, BOOLEEN };
const char *NOM_TYPE[] = {"Entier", "Texte", "Booleen"};

struct Valeur {
  const char *ecriture;
  Type type;
  int nombre;        // utile seulement si le type est ENTIER
};
const Valeur VALEURS[] = {
  {"3", ENTIER, 3}, {"\"cinq\"", TEXTE, 0}, {"5", ENTIER, 5}, {"vrai", BOOLEEN, 0},
};
const int NB = 4;
int a = 0, b = 1;

// La signature : somme : Entier x Entier -> Entier
const Type ATTENDU_A = ENTIER;
const Type ATTENDU_B = ENTIER;

// Vérifie les types sans jamais faire l'addition.
bool typesCorrects(Valeur x, Valeur y) {
  return x.type == ATTENDU_A && y.type == ATTENDU_B;
}

int somme(int x, int y) {
  return x + y;
}

void setup() {
  preparer();
}

void loop() {
  if (appui(ARGUMENT_A)) a = (a + 1) % NB;
  if (appui(ARGUMENT_B)) b = (b + 1) % NB;
  Valeur x = VALEURS[a], y = VALEURS[b];
  bool ok = typesCorrects(x, y);
  digitalWrite(ACCEPTE, ok);
  digitalWrite(REFUSE, !ok);

  ecran.clearDisplay();
  ecrire(0, "somme(%s,%s)", x.ecriture, y.ecriture);
  ecrire(14, "a : %s", NOM_TYPE[x.type]);
  ecrire(24, "b : %s", NOM_TYPE[y.type]);
  if (ok) {
    ecrire(40, "types corrects");
    ecrire(52, "resultat : %d", somme(x.nombre, y.nombre));
  } else {
    ecrire(40, "type mismatch");
    ecrire(52, "%s n'est pas Entier", x.type != ENTIER ? "a" : "b");
  }
  ecran.display();
}
