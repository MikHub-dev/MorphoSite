P=dict(ch=10,slug='prevision-meteo',titre='Construire une mini-prévision météo',genre='réduit',
but=['Prévoit la température par la tangente, puis montre la diffusion entre trois cases.'],
quoi='Personne n’a de supercalculateur dans sa chambre. Voici une <b>version réduite mais réelle</b> : un capteur mesure la température, la carte calcule sa vitesse de variation et prolonge la tangente pour prévoir la suite. La deuxième page rejoue la diffusion entre trois cases de l’atmosphère, avec le réglage α qui peut tout faire exploser.',
comps=[('tmp','CAPTEUR','TMP36'),('pot','ALPHA','Réglage α'),('btn','PAGE','Page'),('oled',)],
ino='''
const int NB = 60;                       // les 60 dernières mesures
const float PAS = 1.0;                   // une mesure par seconde
const float AVANCE = 60;                 // prévision à 60 secondes
float mesures[NB];
int nb = 0;
unsigned long prochaine = 0;
bool pageDiffusion = false;

float lireTemperature() {
  long somme = 0;
  for (int i = 0; i < 64; i++) somme += analogReadMilliVolts(CAPTEUR);
  return somme / 64.0 / 10.0 - 50;       // T = 100 x U - 50
}

void mesurer() {
  if (millis() < prochaine) return;
  prochaine = millis() + 1000 * PAS;
  if (nb == NB) {
    for (int i = 1; i < NB; i++) mesures[i - 1] = mesures[i];
    nb--;
  }
  mesures[nb++] = lireTemperature();
}

// Pente de la droite la plus proche des 20 dernières mesures (moindres carrés).
float pente() {
  int n = min(nb, 20);
  if (n < 2) return 0;
  float mx = (n - 1) / 2.0, my = 0, haut = 0, bas = 0;
  for (int i = 0; i < n; i++) my += mesures[nb - n + i] / n;
  for (int i = 0; i < n; i++) {
    haut += (i - mx) * (mesures[nb - n + i] - my);
    bas += (i - mx) * (i - mx);
  }
  return haut / bas / PAS;               // degrés par seconde
}

void afficherPrevision() {
  float t = mesures[nb - 1], v = pente();
  float prevision = t + AVANCE * v;      // f(x + h) = f(x) + h f'(x)
  ecrire(0, "T = %.1f C", t);
  ecrire(10, "pente %+.2f C/min", 60 * v);
  ecrire(20, "dans 1 min : %.1f C", prevision);
  for (int i = 0; i < nb; i++)
    ecran.drawPixel(i, constrain(48 - (mesures[i] - t) * 6, 31, 63), SSD1306_WHITE);
  ecran.drawLine(nb, 48, nb + 60, constrain(48 - (prevision - t) * 6, 31, 63), SSD1306_WHITE);
}

void afficherDiffusion() {
  float alpha = analogRead(ALPHA) / 4095.0, milieu = 25;
  ecrire(0, "20 | T | 20  a=%.2f", alpha);
  for (int pas = 0; pas < 6; pas++) {
    int y = 63 - constrain((milieu - 15) * 3, 0, 40);
    ecran.fillRect(4 + pas * 21, y, 14, 63 - y, SSD1306_WHITE);
    if (pas < 4) { ecran.setCursor(pas * 32, 12); ecran.printf("%.1f", milieu); }
    milieu = milieu + alpha * (20 - 2 * milieu + 20);
  }
  ecran.drawFastHLine(0, 63 - 15, 128, SSD1306_WHITE);   // 20 degrés
  ecran.setCursor(80, 22);
  ecran.print(alpha <= 0.5 ? "stable" : "INSTABLE");
}

void setup() {
  preparer();
}

void loop() {
  mesurer();
  if (appui(PAGE)) pageDiffusion = !pageDiffusion;
  ecran.clearDisplay();
  if (pageDiffusion) afficherDiffusion(); else afficherPrevision();
  ecran.display();
}
''',
extrait=['// prévision par la tangente','float t = mesures[nb - 1], v = pente();','float prevision = t + AVANCE * v; // ...','// diffusion entre voisins','milieu = milieu + alpha * (20 - 2 * ...','// stable seulement si alpha <= 0,5'],
essai=[('brut','a 34 0.700'),('pause',8)]+[x for i in range(24) for x in(('brut',f'a 34 {.700+.0004*i:.4f}'),('pause',1))]+[('photo','Réchauffez l’air près du capteur : la courbe monte, la droite prolonge la tendance d’une minute.'),('regle','ALPHA',.66),('appui','PAGE'),('photo','Page « diffusion », α = 0,2 : 25, puis 23, 21,8, 21,1. La case du milieu rejoint ses voisines.'),('regle','ALPHA',2.64),('photo','α = 0,8 : 25, puis 17, 21,8, 18,9… Le calcul oscille : le pas est trop grand.')],
prog=('f(x + h) ≈ f(x) + h × f′(x) : tangente','flux de chaleur du chaud vers le froid',''),
prog_t=[('Maths','f(x + h) ≈ f(x) + h × f′(x)','Nombre dérivé, tangente, méthode d’Euler','Première'),('Maths','pente = Σ(x−x̄)(y−ȳ) ÷ Σ(x−x̄)²','Droite des moindres carrés','Terminale, supérieur'),('Maths','Tᵢ ← Tᵢ + α (Tᵢ₋₁ − 2Tᵢ + Tᵢ₊₁)','Dérivée seconde remplacée par des différences','Supérieur'),('Physique','flux proportionnel à l’écart de température','Conduction, loi de Fourier','Terminale')],
ess=('erreur × (1 − 2α) à chaque pas : stable si α < 1','la température met du temps à suivre l’air','air : 78 % N₂, 21 % O₂'),
ess_t=[('Maths','écart suivant = (1 − 2α) × écart','Suite géométrique de raison 1 − 2α ; elle oscille dès que α > 0,5','Première'),('Maths','α ≤ 0,5','Condition de stabilité d’un maillage (CFL)','Supérieur'),('Maths','7 simulations sur 10 ⟹ 70 %','Fréquence, probabilité','Troisième'),('Physique','l’air chaud monte','Convection, masse volumique','Quatrième, seconde'),('Chimie','air : 78 % de N₂, 21 % de O₂','Mélange de gaz','Quatrième')],
)
P['ess']=('écart suivant = (1 − 2α) × écart',)+P['ess'][1:]
