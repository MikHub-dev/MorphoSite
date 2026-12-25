/*
  Construire un analyseur de sons façon MP3 (MorphoSite, projet 20)
  Écoute 32 ms de son, calcule son spectre (FFT) et ne garde que les raies fortes.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Micro -> broche 34 (OUT), VCC -> ligne +, GND -> ligne -
    Seuil -> broche 35
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int MICRO = 34;
const int SEUIL = 35;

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

void preparer() {
  Serial.begin(115200);
  Wire.begin(27, 14);                       // SDA, SCL
  ecran.begin(SSD1306_SWITCHCAPVCC, 0x3C);
  ecran.setTextColor(SSD1306_WHITE);
  ecran.setTextWrap(false);
}

const int N = 256;                    // nombre de mesures (puissance de 2)
const int FREQUENCE = 8000;           // mesures par seconde : on voit jusqu'à 4 000 Hz
float re[N], im[N];

void ecouter() {
  unsigned long prochain = micros();
  float moyenne = 0;
  for (int i = 0; i < N; i++) {
    while ((long)(micros() - prochain) < 0) { }
    prochain += 1000000 / FREQUENCE;
    re[i] = analogRead(MICRO) * 3.3 / 4095;
    im[i] = 0;
    moyenne += re[i] / N;
  }
  for (int i = 0; i < N; i++)         // on centre, puis on adoucit les bords
    re[i] = (re[i] - moyenne) * (0.5 - 0.5 * cos(TWO_PI * i / N));
}

// Transformée de Fourier rapide (Cooley-Tukey).
void fourier() {
  for (int i = 1, j = 0; i < N; i++) {
    int bit = N >> 1;
    for (; j & bit; bit >>= 1) j ^= bit;
    j ^= bit;
    if (i < j) { std::swap(re[i], re[j]); std::swap(im[i], im[j]); }
  }
  for (int long_ = 2; long_ <= N; long_ <<= 1)
    for (int i = 0; i < N; i += long_)
      for (int k = 0; k < long_ / 2; k++) {
        float a = -TWO_PI * k / long_, c = cos(a), s = sin(a);
        int p = i + k, q = p + long_ / 2;
        float x = re[q] * c - im[q] * s, y = re[q] * s + im[q] * c;
        re[q] = re[p] - x; im[q] = im[p] - y;
        re[p] += x;        im[p] += y;
      }
}

void setup() {
  preparer();
}

void loop() {
  ecouter();
  fourier();
  float force[N / 2], maxi = 0;
  int forte = 1;
  force[0] = 0;
  for (int k = 1; k < N / 2; k++) {
    force[k] = 4 * sqrt(re[k] * re[k] + im[k] * im[k]) / N;    // amplitude en volts
    if (force[k] > maxi) { maxi = force[k]; forte = k; }
  }
  float seuil = analogRead(SEUIL) / 4095.0 * maxi;
  int gardees = 0;
  ecran.clearDisplay();
  for (int k = 1; k < N / 2; k++) {
    int h = maxi > 0.02 ? 40 * force[k] / maxi : 0;
    if (h > 0 && force[k] >= seuil) { ecran.drawFastVLine(k, 63 - h, h, SSD1306_WHITE); gardees++; }
    else if (h > 0) ecran.drawPixel(k, 63 - h, SSD1306_WHITE);  // raie jetée : un simple point
  }
  for (int x = 0; x < 128; x += 4) ecran.drawPixel(x, 63 - 40 * seuil / max(maxi, 0.001f), SSD1306_WHITE);
  ecrire(0, "forte : %d Hz", forte * FREQUENCE / N);
  ecrire(10, "gardees : %d sur %d", gardees, N / 2);
  ecran.display();
}
