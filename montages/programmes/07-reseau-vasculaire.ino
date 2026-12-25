/*
  Construire un compteur de boucles (MorphoSite, projet 7)
  Relie des points de plus en plus éloignés et compte morceaux et boucles (Betti 0 et 1).

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    Rayon ε -> broche 34
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int RAYON = 34;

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

// Points fictifs relevés sur une image : un grand anneau, un petit, un point isolé.
const int NB = 12;
const int X[NB] = {14, 26, 42, 50, 42, 26, 14,  66, 78, 78, 66,  92};
const int Y[NB] = {30, 18, 18, 34, 50, 52, 42,  28, 28, 40, 40,  56};
const int PETIT_RAYON = 3, GRAND_RAYON = 20;

typedef uint32_t Bits;
bool relie[NB][NB];

// Rang modulo 2 d'une liste de lignes de bits (pivot de Gauss avec OU exclusif).
int rang(Bits lignes[][3], int n) {
  int r = 0;
  for (int col = 0; col < 66 && r < n; col++) {
    int mot = col / 32; Bits bit = (Bits)1 << (col % 32);
    int p = r;
    while (p < n && !(lignes[p][mot] & bit)) p++;
    if (p == n) continue;
    for (int m = 0; m < 3; m++) std::swap(lignes[p][m], lignes[r][m]);
    for (int i = 0; i < n; i++)
      if (i != r && (lignes[i][mot] & bit))
        for (int m = 0; m < 3; m++) lignes[i][m] ^= lignes[r][m];
    r++;
  }
  return r;
}

int numeroArete[NB][NB];
Bits triangles[220][3];

void setup() {
  preparer();
  int n = 0;
  for (int i = 0; i < NB; i++)
    for (int j = i + 1; j < NB; j++) numeroArete[i][j] = n++;
}

void loop() {
  float rayon = PETIT_RAYON + (GRAND_RAYON - PETIT_RAYON) * analogRead(RAYON) / 4095.0;
  int aretes = 0, morceaux = NB, groupe[NB];
  for (int i = 0; i < NB; i++) groupe[i] = i;
  for (int i = 0; i < NB; i++)
    for (int j = i + 1; j < NB; j++) {
      relie[i][j] = hypot(X[i] - X[j], Y[i] - Y[j]) <= 2 * rayon;   // d(i, j) <= 2 epsilon
      if (!relie[i][j]) continue;
      aretes++;
      int a = groupe[i], b = groupe[j];
      if (a != b) {
        morceaux--;
        for (int k = 0; k < NB; k++) if (groupe[k] == b) groupe[k] = a;
      }
    }
  // Un triangle est rempli quand ses trois côtés sont tracés : il bouche un trou.
  int t = 0;
  for (int i = 0; i < NB; i++)
    for (int j = i + 1; j < NB; j++)
      for (int k = j + 1; k < NB; k++)
        if (relie[i][j] && relie[j][k] && relie[i][k]) {
          triangles[t][0] = triangles[t][1] = triangles[t][2] = 0;
          int cotes[3] = {numeroArete[i][j], numeroArete[j][k], numeroArete[i][k]};
          for (int c : cotes) triangles[t][c / 32] |= (Bits)1 << (c % 32);
          t++;
        }
  // cycles = arêtes - (points - morceaux) ; on retire les cycles bouchés par des triangles
  int boucles = aretes - (NB - morceaux) - rang(triangles, t);

  ecran.clearDisplay();
  ecran.setCursor(0, 0);
  ecran.printf("rayon epsilon = %.1f", rayon);
  for (int i = 0; i < NB; i++) {
    ecran.fillCircle(X[i], Y[i], 2, SSD1306_WHITE);
    for (int j = i + 1; j < NB; j++)
      if (relie[i][j]) ecran.drawLine(X[i], Y[i], X[j], Y[j], SSD1306_WHITE);
  }
  ecran.setCursor(100, 14); ecran.printf("m=%d", morceaux);   // morceaux
  ecran.setCursor(100, 26); ecran.printf("b=%d", boucles);    // boucles
  ecran.display();
}
