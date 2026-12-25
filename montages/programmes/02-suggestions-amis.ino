/*
  Construire un moteur de suggestions d’amis (MorphoSite, projet 2)
  Calcule A x A pour proposer des amis d'amis, classés par nombre d'amis communs.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Personne -> broche 32 (autre patte sur ligne -)
    Vue -> broche 33 (autre patte sur ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int PERSONNE = 32;
const int VUE = 33;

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
  pinMode(PERSONNE, INPUT_PULLUP);
  pinMode(VUE, INPUT_PULLUP);
}

const int NB = 6;
const char *NOM[NB] = {"Vous", "Alice", "Bob", "Chloe", "David", "Lea"};

// Matrice d'adjacence : 1 si les deux personnes sont amies.
const int A[NB][NB] = {
  {0, 1, 1, 1, 0, 0},   // Vous
  {1, 0, 0, 0, 0, 1},   // Alice
  {1, 0, 0, 0, 1, 1},   // Bob
  {1, 0, 0, 0, 0, 1},   // Chloé
  {0, 0, 1, 0, 0, 0},   // David
  {0, 1, 1, 1, 0, 0},   // Léa
};
int A2[NB][NB];
int moi = 0;
bool voirMatrice = false;

// (A²)ij = nombre de chemins de longueur 2 = nombre d'amis communs
void calculerCarre() {
  for (int i = 0; i < NB; i++)
    for (int j = 0; j < NB; j++) {
      A2[i][j] = 0;
      for (int k = 0; k < NB; k++)
        A2[i][j] += A[i][k] * A[k][j];
    }
}

void afficherSuggestions() {
  ecrire(0, "Pour %s :", NOM[moi]);
  int y = 16;
  for (int score = NB; score >= 1; score--)      // du plus grand score au plus petit
    for (int j = 0; j < NB; j++)
      if (j != moi && A[moi][j] == 0 && A2[moi][j] == score) {
        ecrire(y, "%s: %d ami%s commun%s", NOM[j], score, score > 1 ? "s" : "", score > 1 ? "s" : "");
        y += 12;
      }
  if (y == 16) ecrire(y, "aucune suggestion");
}

void afficherMatrice() {
  ecrire(0, "A x A");
  for (int i = 0; i < NB; i++) {
    ecrire(12 + 8 * i, "%c", NOM[i][0]);
    for (int j = 0; j < NB; j++) {
      ecran.setCursor(20 + 16 * j, 12 + 8 * i);
      ecran.print(A2[i][j]);
    }
  }
  ecran.drawFastVLine(123, 12 + 8 * moi, 7, SSD1306_WHITE);   // repère de la ligne « moi »
  ecran.drawFastVLine(124, 12 + 8 * moi, 7, SSD1306_WHITE);
}

void setup() {
  preparer();
  calculerCarre();
}

void loop() {
  if (appui(PERSONNE)) moi = (moi + 1) % NB;
  if (appui(VUE)) voirMatrice = !voirMatrice;
  ecran.clearDisplay();
  if (voirMatrice) afficherMatrice(); else afficherSuggestions();
  ecran.display();
}
