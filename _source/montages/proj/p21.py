P=dict(ch=21,slug='satellite',titre='Construire un simulateur de satellite',genre='simulateur',
but=['Lance un satellite et vérifie que l\'énergie et le moment cinétique se conservent.'],
quoi='On ne met pas un satellite en orbite depuis le salon. L’équivalent est un <b>simulateur de lancement</b> : le potentiomètre règle la vitesse, le bouton lance. L’écran trace l’orbite et affiche l’énergie et le moment cinétique, qui ne bougent pas moteur éteint.',
comps=[('pot','VITESSE','Vitesse'),('btn','LANCER','Lancer'),('oled',)],
ino='''
const double GM = 3.986e14;            // Terre, en m^3/s^2
const double R0 = 4.2157e7;            // distance de départ : orbite géostationnaire
const double TERRE = 6.371e6;
const double DT = 20;                  // un pas de calcul = 20 s
const double ECHELLE = 3.0e6;          // mètres par pixel
double x, y, vx, vy, temps;
bool enVol = false;
const char *fin = "";

double distanceCentre() { return sqrt(x * x + y * y); }
double energie() { return (vx * vx + vy * vy) / 2 - GM / distanceCentre(); }   // par kg
double moment() { return x * vy - y * vx; }                                    // par kg

int ex(double m) { return 86 + m / ECHELLE; }
int ey(double m) { return 32 - m / ECHELLE; }

void lancer(double v) {
  x = R0; y = 0; vx = 0; vy = v; temps = 0;
  enVol = true;
  fin = "";
  ecran.clearDisplay();
  ecran.fillCircle(ex(0), ey(0), TERRE / ECHELLE, SSD1306_WHITE);
}

// La gravité change la vitesse, toujours vers le centre de la Terre.
void pousser(double dt) {
  double r = distanceCentre(), a = -GM / (r * r * r);
  vx += a * x * dt;
  vy += a * y * dt;
}

// Un pas : demi-poussée, déplacement, demi-poussée (méthode saute-mouton).
void avancer() {
  pousser(DT / 2);
  x += vx * DT;
  y += vy * DT;
  pousser(DT / 2);
  temps += DT;
  double r = distanceCentre();
  if (r < TERRE) { enVol = false; fin = "ECRASE"; }
  if (r > 4 * R0) { enVol = false; fin = "PARTI"; }
}

void setup() {
  preparer();
  lancer(sqrt(GM / R0));
}

void loop() {
  double v = 1500 + 3500.0 * analogRead(VITESSE) / 4095;
  if (appui(LANCER)) lancer(v);
  for (int i = 0; i < 100 && enVol; i++) {
    avancer();
    if (i % 5 == 0) ecran.drawPixel(ex(x), ey(y), SSD1306_WHITE);
  }
  ecran.fillRect(0, 0, 56, 64, SSD1306_BLACK);
  ecrire(0, "v0=%.2f", v / 1000);
  ecrire(9, "km/s");
  ecrire(22, "E=%.2f", energie() / 1e6);
  ecrire(31, "MJ/kg");
  ecrire(42, "L=%.0f", moment() / 1e9);
  ecrire(54, enVol ? "%.1f h" : "%s", enVol ? temps / 3600 : 0.0);
  if (!enVol) { ecran.fillRect(0, 54, 56, 10, SSD1306_BLACK); ecrire(54, "%s", fin); }
  ecran.display();
}
''',
extrait=['// la gravité change la vitesse','double r = distanceCentre(), ...','vx += a * x * dt;','vy += a * y * dt;','// la vitesse change la position','x += vx * DT;','y += vy * DT;','// E et L doivent rester constants','return x * vy - y * vx; ...'],
essai=[],prog=('F = GMm ÷ r² ; deux intégrations successives','a = −GM ÷ r² vers le centre',''),
prog_t=[('Maths','vₙ₊₁ = vₙ + a Δt ; xₙ₊₁ = xₙ + v Δt','Méthode saute-mouton (Euler amélioré), vecteurs','Terminale, supérieur'),('Physique','F = G M m ÷ r²','Loi de la gravitation universelle','Seconde'),('Physique','Σ F = m a','Deuxième loi de Newton','Terminale'),('Physique','E = ½ m v² − GMm ÷ r','Énergie mécanique','Première, supérieur')],
ess=('T = 2πr ÷ v ≈ 86 100 s ≈ 23 h 56 min','E et L constants : théorème de Noether','propulsion : hydrazine N₂H₄'),
ess_t=[('Maths','v = √(GM ÷ r) ≈ 3 075 m/s','Racine carrée, équation','Terminale'),('Maths','orbite = conique (cercle, ellipse, hyperbole)','Coniques','Supérieur'),('Physique','T² ÷ r³ = 4π² ÷ GM','Troisième loi de Kepler','Terminale'),('Physique','symétrie dans le temps ⟼ énergie ; rotation ⟼ moment cinétique','Théorème de Noether','Master'),('Chimie','N₂H₄ → N₂ + 2 H₂ (bilan simplifié)','Décomposition de l’hydrazine : petits moteurs de correction','Supérieur')])
_v=lambda k:3.3*(k-1.5)/3.5
P['ino']=P['ino'].replace('''  ecrire(54, enVol ? "%.1f h" : "%s", enVol ? temps / 3600 : 0.0);
  if (!enVol) { ecran.fillRect(0, 54, 56, 10, SSD1306_BLACK); ecrire(54, "%s", fin); }''','''  if (enVol) ecrire(54, "%.1f h", temps / 3600); else ecrire(54, "%s", fin);''')
P['essai']=[('regle','VITESSE',_v(3.075)),('appui','LANCER'),('photo','3,07 km/s : orbite circulaire géostationnaire. E et L sont affichés pendant le vol.',2.5),('regle','VITESSE',_v(2.5)),('appui','LANCER'),('photo','2,5 km/s : l’orbite devient une ellipse, plus près de la Terre d’un côté. L’énergie est plus basse mais toujours constante.',2.5),('regle','VITESSE',1.5*0+0.0),('appui','LANCER'),('photo','1,5 km/s : trop lent, l’ellipse coupe la Terre. Le satellite s’écrase.',2.5),('regle','VITESSE',_v(4.6)),('appui','LANCER'),('photo','4,6 km/s : plus vite que la vitesse de libération (4,35 km/s à cette distance). Il ne reviendra pas.',4)]
