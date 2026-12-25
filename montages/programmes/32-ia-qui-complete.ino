/*
  Construire une mini-IA qui complète une phrase (MorphoSite, projet 32)
  Attention (softmax) puis choix du mot suivant, avec un réglage de température.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Mot suivant -> broche 32 (autre patte sur ligne -)
    Vue -> broche 33 (autre patte sur ligne -)
    Température -> broche 34
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int MOT = 32;
const int VUE = 33;
const int TEMPERATURE = 34;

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
  pinMode(MOT, INPUT_PULLUP);
  pinMode(VUE, INPUT_PULLUP);
}

// Vue 1 : que regarde le mot « mange » ? Scores requête-clé de la page.
const char *PHRASE[] = {"Le", "chat", "mange", "la", "souris"};
const float SCORES[] = {0.5, 3.0, 1.0, 0.4, 2.8};

// Vue 2 : un petit modèle. Score de chaque mot suivant, selon le mot actuel.
const int NB = 8;
const char *MOTS[NB] = {"Le", "chat", "chien", "mange", "voit", "la", "souris", "pomme"};
const float X = -20;                    // suite interdite
const float SUITE[NB][NB] = {
  {X, 2.5, 2.0, X, X, X, X, X},         // après « Le »
  {X, X, X, 2.0, 1.5, X, X, X},         // après « chat »
  {X, X, X, 2.0, 1.0, X, X, X},         // après « chien »
  {X, X, X, X, X, 2.0, X, X},           // après « mange »
  {X, X, X, X, X, 2.0, X, X},           // après « voit »
  {X, X, X, X, X, X, 2.5, 1.5},         // après « la »
  {2.0, X, X, X, X, X, X, X},           // après « souris » : on recommence
  {2.0, X, X, X, X, X, X, X},           // après « pomme »
};
int vue = 0, mot = 0;
String phrase = "Le";

// Des scores quelconques deviennent des parts positives dont la somme vaut 1.
void softmax(const float *score, float *part, int n, float temperature) {
  float somme = 0;
  for (int i = 0; i < n; i++) { part[i] = exp(score[i] / temperature); somme += part[i]; }
  for (int i = 0; i < n; i++) part[i] /= somme;
}

int tirer(const float *part, int n) {
  float u = esp_random() / 4294967296.0;
  for (int i = 0; i < n; i++) { u -= part[i]; if (u < 0) return i; }
  return n - 1;
}

void setup() {
  preparer();
}

void loop() {
  float t = 0.2 + round(28.0 * analogRead(TEMPERATURE) / 4095) / 10;    // de 0,2 à 3
  if (appui(VUE)) vue = 1 - vue;
  ecran.clearDisplay();
  if (vue == 0) {
    float part[5];
    softmax(SCORES, part, 5, 1);        // température 1 : les nombres de la page
    ecrire(0, "attention de 'mange'");
    for (int i = 0; i < 5; i++) {
      ecrire(13 + 10 * i, "%-6s %4.1f%%", PHRASE[i], 100 * part[i]);
      ecran.fillRect(82, 13 + 10 * i, 46 * part[i] / 0.5, 7, SSD1306_WHITE);
    }
  } else {
    float part[NB];
    softmax(SUITE[mot], part, NB, t);
    if (appui(MOT)) {
      int suivant = tirer(part, NB);
      if (suivant == 0) phrase = "Le"; else phrase = phrase + (mot == 5 ? "\n" : " ") + MOTS[suivant];   // à la ligne après « la »
      mot = suivant;
      softmax(SUITE[mot], part, NB, t);
    }
    ecrire(0, "%s ...", phrase.c_str());
    ecrire(20, "temperature %.1f", t);
    int y = 32;
    for (int i = 0; i < NB; i++)
      if (part[i] > 0.0005 && y < 60) {
        ecrire(y, "%-6s %4.1f%%", MOTS[i], 100 * part[i]);
        ecran.fillRect(82, y, 46 * part[i], 7, SSD1306_WHITE);
        y += 11;
      }
  }
  ecran.display();
}
