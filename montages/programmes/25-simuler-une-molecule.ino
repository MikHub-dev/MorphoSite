/*
  Construire un simulateur de deux qubits (MorphoSite, projet 25)
  Deux qubits simulés exactement : portes H et CNOT, état de Bell, mesures.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Porte -> broche 32 (autre patte sur ligne -)
    Mesurer -> broche 33 (autre patte sur ligne -)
    Qubit 1 -> broche 25 (puis 330 ohms vers ligne -)
    Qubit 2 -> broche 26 (puis 330 ohms vers ligne -)
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int PORTE = 32;
const int MESURER = 33;
const int Q1 = 25;
const int Q2 = 26;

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
  pinMode(PORTE, INPUT_PULLUP);
  pinMode(MESURER, INPUT_PULLUP);
  pinMode(Q1, OUTPUT);
  pinMode(Q2, OUTPUT);
}

const char *BASE[] = {"00", "01", "10", "11"};
float etat[4];                         // amplitudes de |00>, |01>, |10>, |11>
int porte = 0;                         // 0 : départ, 1 : après H, 2 : après CNOT
long total = 0, compte[4];

void depart() {
  etat[0] = 1; etat[1] = etat[2] = etat[3] = 0;
  porte = 0;
  total = 0;
  for (long &c : compte) c = 0;
}

// Hadamard sur le premier qubit : mélange les paires (00,10) et (01,11).
void hadamard() {
  for (int i = 0; i < 2; i++) {
    float a = etat[i], b = etat[i + 2];
    etat[i]     = (a + b) / sqrt(2);
    etat[i + 2] = (a - b) / sqrt(2);
  }
}

// CNOT : si le premier qubit vaut 1, on retourne le second.
void cnot() { std::swap(etat[2], etat[3]); }

// On tire un résultat avec les probabilités |amplitude|².
int mesurer() {
  float u = esp_random() / 4294967296.0, somme = 0;
  for (int i = 0; i < 4; i++) {
    somme += etat[i] * etat[i];
    if (u < somme) return i;
  }
  return 3;
}

void setup() {
  preparer();
  depart();
}

void loop() {
  if (appui(PORTE)) {
    if (porte == 0) { hadamard(); porte = 1; }
    else if (porte == 1) { cnot(); porte = 2; }
    else depart();
    total = 0;
    for (long &c : compte) c = 0;
    digitalWrite(Q1, LOW); digitalWrite(Q2, LOW);
  }
  if (appui(MESURER)) {                // on prépare à nouveau le même état, puis on mesure
    int r = mesurer();
    compte[r]++; total++;
    digitalWrite(Q1, r & 2 ? HIGH : LOW);
    digitalWrite(Q2, r & 1 ? HIGH : LOW);
  }

  ecran.clearDisplay();
  ecrire(0, porte == 0 ? "depart" : porte == 1 ? "apres H" : "H puis CNOT : Bell");
  for (int i = 0; i < 4; i++) {
    ecrire(12 + 10 * i, "%s %.2f", BASE[i], etat[i]);
    ecran.fillRect(50, 12 + 10 * i, 40 * etat[i] * etat[i], 7, SSD1306_WHITE);
    ecran.setCursor(100, 12 + 10 * i); ecran.printf("%ld", compte[i]);
  }
  ecrire(55, "mesures : %ld", total);
  ecran.display();
}
