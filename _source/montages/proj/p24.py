P=dict(ch=24,slug='hasard-quantique',titre='Construire un dé à la manière quantique',genre='maquette',
but=['Règle de Born : P(1) = amplitude au carré, avec le hasard matériel de la carte.'],
quoi='Un vrai générateur quantique mesure des photons : hors de portée ici. Cette <b>maquette</b> utilise le hasard matériel de l’ESP32, tiré du bruit électronique quand la radio est allumée, et applique la règle de Born. C’est du vrai hasard physique, mais <b>pas un hasard quantique certifié</b>.',
comps=[('btn','TIRER','Tirer'),('btn','CENT','× 100'),('pot','ANGLE','Amplitude'),('oled',)],
inclure=['#include <WiFi.h>               // radio allumée : le générateur de hasard utilise son bruit'],
ino='''
float alpha, beta_;                    // amplitudes de 0 et de 1 : alpha² + beta² = 1
long tirages = 0, uns = 0;
int dernier = -1;
String suite = "";                     // les derniers bits obtenus
float ancienAngle = -10;

// Mesurer : 1 avec la probabilité beta², sinon 0 (règle de Born)
int mesurer() {
  double u = esp_random() / 4294967296.0;
  return u < beta_ * beta_ ? 1 : 0;
}

void tirer() {
  dernier = mesurer();
  tirages++;
  uns += dernier;
  suite += dernier;
  if (suite.length() > 21) suite = suite.substring(1);
}

void setup() {
  WiFi.mode(WIFI_STA);                 // on n'est connecté à aucun réseau
  preparer();
}

void loop() {
  float angle = 5 * round(18.0 * analogRead(ANGLE) / 4095);     // 0 à 90 degrés
  if (angle != ancienAngle) {          // nouvelle préparation : on recommence les comptes
    ancienAngle = angle;
    tirages = uns = 0; suite = ""; dernier = -1;
  }
  alpha = cos(angle * PI / 180);
  beta_ = sin(angle * PI / 180);
  if (appui(TIRER)) tirer();
  if (appui(CENT)) for (int i = 0; i < 100; i++) tirer();

  ecran.clearDisplay();
  ecrire(0, "%.2f|0> + %.2f|1>", alpha, beta_);
  ecrire(11, "%s", suite.c_str());
  ecrire(23, "tirages : %ld", tirages);
  if (tirages > 0) ecrire(33, "part de 1 : %.1f %%", 100.0 * uns / tirages);
  ecrire(43, "Born      : %.1f %%", 100 * beta_ * beta_);
  ecran.drawRect(0, 54, 128, 10, SSD1306_WHITE);
  if (tirages > 0) ecran.fillRect(0, 54, 128 * uns / tirages, 10, SSD1306_WHITE);
  ecran.display();
}
''',
extrait=['// un nombre au hasard entre 0 et 1','double u = esp_random() / 4294967296.0;','// règle de Born : P(1) = beta au carré','return u < beta_ * beta_ ? 1 : 0;','// alpha au carré + beta au carré = 1','alpha = cos(angle * PI / 180);','beta_ = sin(angle * PI / 180);'],
essai=[('regle','ANGLE',1.65),('appui','TIRER',8),('photo','Amplitudes égales (0,71 et 0,71) : huit bits tirés un par un, comme à pile ou face.'),('appui','CENT',10),('photo','Environ mille tirages : la part de 1 se rapproche de 50 %, la valeur prévue par Born.'),('regle','ANGLE',1.1),('appui','CENT',10),('photo','Angle de 30 degrés : amplitude 0,5, donc probabilité 0,5² = 25 %. Le carré change tout !')],
prog=('|α|² + |β|² = 1 ; P(1) = |β|²','radio allumée : bruit électronique',''),
prog_t=[('Maths','P(1) = |⟨1|ψ⟩|² = |β|²','Règle de Born, produit scalaire','Première, supérieur'),('Maths','cos²θ + sin²θ = 1','Trigonométrie, théorème de Pythagore','Seconde, première'),('Maths','2³² = 4 294 967 296 valeurs','Puissances, système binaire','Collège, seconde'),('Physique','bruit thermique et bruit de la radio','Hasard matériel de la carte','Supérieur')],
ess=('fréquence ⟶ P : écart ≈ 1 ÷ √n','photon : E = h f ; lame semi-réfléchissante','puce : silicium dopé'),
ess_t=[('Maths','écart ≈ 1 ÷ √n : 3 % pour 1 000 tirages','Loi des grands nombres, intervalle de fluctuation','Seconde, terminale'),('Maths','sin 30° = 0,5 ⟹ 0,5² = 0,25','Sinus d’un angle, carré','Troisième'),('Physique','E = h f','Photon (Planck, Einstein)','Terminale'),('Physique','la mesure change l’état','Projection de l’état quantique','Master'),('Chimie','silicium (Z = 14) dopé de la puce','Liaisons covalentes, bandes d’énergie','Supérieur')])
