P=dict(ch=31,slug='voyage-vers-mars',titre='Construire un planificateur de voyage vers Mars',genre='simulateur',
but=['Trajet de Hohmann : il faut partir quand Mars a 44 degrés d\'avance.'],
quoi='La fusée reste à inventer : l’équivalent est un <b>simulateur de fenêtre de tir</b>. Le potentiomètre règle l’avance de Mars au départ, le bouton lance la sonde sur sa demi-ellipse. Si la date est bonne, elle arrive en même temps que Mars, 259 jours plus tard.',
comps=[('pot','AVANCE','Avance'),('btn','LANCER','Lancer'),('led','ARRIVE','Rendez-vous','verte'),('oled',)],
ino='''
const float R_TERRE = 1, R_MARS = 1.524;               // en unités astronomiques
const float A_ = (R_TERRE + R_MARS) / 2;               // demi-grand axe : 1,262
const float EXC = (R_MARS - R_TERRE) / (R_MARS + R_TERRE);
const float VOYAGE = 0.5 * pow(A_, 1.5) * 365.25;      // Kepler : environ 259 jours
const float ANNEE_MARS = pow(R_MARS, 1.5) * 365.25;    // 687 jours
const float PIXELS = 20;                               // 1 UA = 20 pixels
bool enVol = false;
float jour = 0, avanceMars = 0;

// Position angulaire de la sonde après t jours : on résout l'équation de Kepler.
float angleSonde(float t, float &rayon) {
  float moyenne = PI * t / VOYAGE, e = moyenne;
  for (int i = 0; i < 8; i++) e -= (e - EXC * sin(e) - moyenne) / (1 - EXC * cos(e));   // Newton
  rayon = A_ * (1 - EXC * cos(e));
  return 2 * atan2(sqrt(1 + EXC) * sin(e / 2), sqrt(1 - EXC) * cos(e / 2));
}

void placer(float rayon, float angle, int taille) {
  int x = 96 + PIXELS * rayon * cos(angle), y = 32 - PIXELS * rayon * sin(angle);
  if (taille) ecran.fillCircle(x, y, taille, SSD1306_WHITE);
  else ecran.drawPixel(x, y, SSD1306_WHITE);
}

float marsA(float t) { return avanceMars * PI / 180 + TWO_PI * t / ANNEE_MARS; }

void setup() {
  preparer();
}

void loop() {
  if (!enVol && jour == 0) avanceMars = round(120.0 * analogRead(AVANCE) / 4095);
  if (appui(LANCER)) {
    if (jour > 0) { jour = 0; enVol = false; }         // retour au départ
    else enVol = true;
  }
  if (enVol) {
    jour = min(jour + 3, VOYAGE);
    if (jour >= VOYAGE) enVol = false;
    delay(60);
  }
  float rayon, angle = angleSonde(jour, rayon);
  float ecart = (marsA(jour) - angle) * 180 / PI;
  bool fini = jour >= VOYAGE;
  digitalWrite(ARRIVE, fini && fabs(ecart) < 3);

  ecran.clearDisplay();
  ecrire(0, "avance");
  ecrire(9, "%.0f deg", avanceMars);
  ecrire(24, "jour %.0f", jour);
  if (fini) {
    ecrire(38, fabs(ecart) < 3 ? "RENDEZ-VOUS" : "RATE de");
    if (fabs(ecart) >= 3) ecrire(48, "%.0f Mkm", 2 * R_MARS * sin(fabs(ecart) * PI / 360) * 149.6);
  }
  ecran.fillCircle(96, 32, 3, SSD1306_WHITE);          // le Soleil
  for (int d = 0; d < 360; d += 8) placer(R_TERRE, d * PI / 180, 0);
  for (int d = 0; d < 360; d += 6) placer(R_MARS, d * PI / 180, 0);
  for (float t = 0; t < jour; t += 4) { float r, a = angleSonde(t, r); placer(r, a, 0); }
  placer(R_TERRE, TWO_PI * jour / 365.25, 1);
  placer(R_MARS, marsA(jour), 2);
  if (jour > 0) placer(rayon, angle, 1);
  ecran.display();
}
''',
extrait=['// demi-grand axe du transfert','A_ = (R_TERRE + R_MARS) / 2; ...','// 3e loi de Kepler, demi-tour : 259 jours','VOYAGE = 0.5 * pow(A_, 1.5) * 365.25; ...','// équation de Kepler, méthode de Newton','e -= (e - EXC * sin(e) - moyenne) / ...'],
essai=[('regle','AVANCE',1.21),('photo','Mars a 44 degrés d’avance sur la Terre : c’est la bonne fenêtre de tir.'),('appui','LANCER',1),('pause',2),('photo','Moteur éteint, la sonde glisse sur sa demi-ellipse pendant que les planètes avancent.',.1),('pause',7),('photo','Jour 259 : la sonde et Mars sont au même endroit, à l’opposé du départ. La LED verte s’allume.'),('appui','LANCER',1),('regle','AVANCE',2.475),('appui','LANCER',1),('pause',8),('photo','Départ avec 90 degrés d’avance : Mars est déjà loin. Il faut attendre la bonne date, tous les 26 mois environ.')],
prog=('M = E − e sin E, résolue par Newton','T² = a³ (années, UA) : Kepler',''),
prog_t=[('Maths','xₙ₊₁ = xₙ − f(xₙ) ÷ f′(xₙ)','Méthode de Newton, dérivée','Terminale, supérieur'),('Maths','x = r cos θ ; y = r sin θ','Coordonnées polaires, trigonométrie','Première'),('Physique','T² ÷ a³ = constante','Troisième loi de Kepler','Terminale'),('Physique','une planète va plus vite près du Soleil','Deuxième loi de Kepler (loi des aires)','Terminale')],
ess=('180° − 360° × 259 ÷ 687 ≈ 44°','t = ½ × 1,262^1,5 an ≈ 259 jours','2 H₂ + O₂ → 2 H₂O : moteur-fusée'),
ess_t=[('Maths','180 − 360 × 258,9 ÷ 687 ≈ 44,3°','Proportionnalité, angles','Collège'),('Maths','a = (1 + 1,524) ÷ 2 = 1,262 UA','Moyenne ; grand axe d’une ellipse','Collège, supérieur'),('Maths','1 ÷ (1 ÷ 365,25 − 1 ÷ 687) ≈ 780 jours','Période synodique : une fenêtre tous les 26 mois','Seconde'),('Physique','v/Soleil = v/planète + v planète/Soleil','Composition des vitesses, référentiel','Seconde, terminale'),('Chimie','2 H₂ + O₂ → 2 H₂O','Combustion dans un moteur-fusée','Quatrième, seconde')])
