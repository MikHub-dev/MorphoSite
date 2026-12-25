/*
  Thermomètre connecté (MorphoSite, projet 1)
  Chaleur -> tension -> nombre entier -> Bluetooth -> température

  Matériel : carte NodeMCU ESP32 + capteur TMP36
    TMP36 gauche (+Vs)   -> 3V3
    TMP36 milieu (Vout)  -> broche 34
    TMP36 droite (GND)   -> GND
    condensateur 100 nF entre +Vs et GND

  Logiciel : Arduino IDE, cartes « esp32 » d'Espressif version 4.0.0 ou plus.
*/

#include <Arduino.h>
#include <BLE.h>

// ----- Réglages que tu peux changer -----
const int BROCHE_CAPTEUR = 34;
const int SECONDES_ENTRE_MESURES = 2;   // 60 = une fois par minute, comme sur la page

// 10 bits : 310 marches par volt (question 3).
// 12 bits : mets 1241 pour des marches quatre fois plus fines (question 7).
const float MARCHES_PAR_VOLT = 310.0;

// Étalonnage (question 5) : le nombre N lu dans la glace et dans l'eau bouillante.
// Remplace ces valeurs par celles que TU mesures.
// En 12 bits, les valeurs de départ sont 620.5 et 1861.5.
const float N_GLACE      = 155.0;       // à 0 °C
const float N_EBULLITION = 465.0;       // à 100 °C
// ----------------------------------------

BLEStream bluetooth;

// Étape 1 : chaleur -> tension (en volts). Moyenne de 64 lectures contre le bruit.
float lireTension() {
  long somme = 0;
  for (int i = 0; i < 64; i++) {
    somme += analogReadMilliVolts(BROCHE_CAPTEUR);
    delay(1);
  }
  return somme / 64.0 / 1000.0;
}

// Étape 2 : tension -> nombre entier (l'arrondi fait perdre de l'information)
int convertirEnEntier(float tension) {
  return round(MARCHES_PAR_VOLT * tension);
}

// Étape 4 : nombre entier -> température (la droite passant par deux points)
float retrouverTemperature(int n) {
  return 100.0 * (n - N_GLACE) / (N_EBULLITION - N_GLACE);
}

void setup() {
  Serial.begin(115200);
  if (!bluetooth.begin("Thermometre")) {
    Serial.println("Le Bluetooth n'a pas demarre : appuie sur EN.");
  }
}

void loop() {
  float tension = lireTension();
  int n = convertirEnEntier(tension);

  // Étape 5 : affichage arrondi au dixième, en °C puis en °F
  float celsius = round(10 * retrouverTemperature(n)) / 10.0;
  float fahrenheit = 1.8 * celsius + 32;

  char message[48];
  snprintf(message, sizeof(message), "N=%d  %.1f C  %.1f F\n", n, celsius, fahrenheit);

  // Sur l'ordinateur (moniteur série, 115200 bauds)
  Serial.printf("U=%.3f V  %s", tension, message);

  // Étape 3 : envoi au téléphone par Bluetooth
  if (bluetooth.isConnected()) {
    bluetooth.print(message);
  }

  delay(SECONDES_ENTRE_MESURES * 1000);
}
