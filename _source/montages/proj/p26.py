P=dict(ch=26,slug='menace-quantique',titre='Construire une démonstration de Grover',genre='simulateur',
but=['Compare une recherche au hasard et l\'algorithme de Grover, simulé.'],
quoi='Aucune vraie clé n’est attaquée ici. Ce <b>simulateur</b> cache un code court (3 à 7 bits) et montre comment l’algorithme de Grover fait monter la bonne réponse. À côté, une recherche classique essaie les codes un par un.',
comps=[('pot','BITS','Bits'),('btn','CHERCHER','Un tour'),('led','TROUVE','> 90 %','verte'),('oled',)],
ino='''
int bits = 0, N_ = 8, secret, tour = 0;
float amplitude[128];

void nouveau(int b) {
  bits = b;
  N_ = 1 << b;                         // 2 puissance b possibilités
  secret = esp_random() % N_;
  tour = 0;
  for (int i = 0; i < N_; i++) amplitude[i] = 1 / sqrt(N_);   // toutes égales
}

// Un tour de Grover : retourner la bonne réponse, puis symétrie par la moyenne.
void grover() {
  amplitude[secret] = -amplitude[secret];
  float moyenne = 0;
  for (int i = 0; i < N_; i++) moyenne += amplitude[i] / N_;
  for (int i = 0; i < N_; i++) amplitude[i] = 2 * moyenne - amplitude[i];
  tour++;
}

void setup() {
  preparer();
}

void loop() {
  int b = 3 + round(4.0 * analogRead(BITS) / 4095);
  if (b != bits) nouveau(b);
  if (appui(CHERCHER)) grover();
  float chance = amplitude[secret] * amplitude[secret];
  digitalWrite(TROUVE, chance > 0.9);

  int ideal = floor(PI / 4 * sqrt(N_));
  ecran.clearDisplay();
  ecrire(0, "%d bits : %d codes", bits, N_);
  ecrire(9, "tour %d (ideal %d)", tour, ideal);
  ecrire(18, "Grover   %.0f %%", 100 * chance);
  ecrire(27, "hasard   %.0f %%", 100.0 * min(tour, N_) / N_);
  int large = max(1, 128 / N_);
  ecran.drawFastHLine(0, 52, 128, SSD1306_WHITE);
  for (int i = 0; i < N_; i++) {
    int h = round(15 * amplitude[i]);
    int l = large > 2 ? large - 1 : large;
    if (h > 0) ecran.fillRect(i * large, 52 - h, l, h, SSD1306_WHITE);
    if (h < 0) ecran.fillRect(i * large, 53, l, min(-h, 11), SSD1306_WHITE);
  }
  ecran.display();
}
''',
extrait=['// 1. marquer la bonne réponse','amplitude[secret] = -amplitude[secret];','// 2. symétrie par rapport à la moyenne','amplitude[i] = 2*moyenne - amplitude[i]...','// nombre idéal de tours','floor(PI / 4 * sqrt(N_)) ...'],
essai=[('regle','BITS',2.475),('photo','6 bits, 64 codes possibles : toutes les barres sont égales, aucune préférence.'),('appui','CHERCHER',2),('photo','Après 2 tours, une barre sort du lot : c’est le bon code. Au hasard, on aurait 3 % de chances.'),('appui','CHERCHER',4),('photo','6 tours, le nombre idéal : presque 100 %. Au hasard, 6 essais sur 64 donnent 9 %.'),('appui','CHERCHER',4),('photo','Trop de tours : la chance redescend ! Il faut s’arrêter au bon moment.')],
prog=('nouvelle amplitude = 2 × moyenne − a','la carte simule, sans calcul quantique',''),
prog_t=[('Maths','aᵢ ⟼ 2m − aᵢ','Symétrie axiale par rapport à la moyenne','Collège, licence'),('Maths','deux symétries = une rotation','Composition de symétries','Licence'),('Maths','N = 2ᵇ','Puissances de 2 : taille d’un espace de clés','Quatrième'),('Physique','signe retourné = phase de π','Interférences constructives et destructives','Terminale')],
ess=('tours ≈ (π ÷ 4) √N, contre N ÷ 2','Shor casse RSA ; Grover affaiblit AES',''),
ess_t=[('Maths','P(k tours) = sin²((2k + 1) θ), sin θ = 1 ÷ √N','Trigonométrie, rotation','Terminale, supérieur'),('Maths','√(2¹²⁸) = 2⁶⁴ ; √(2²⁵⁶) = 2¹²⁸','Racine carrée d’une puissance : AES-256 reste solide','Quatrième, seconde'),('Maths','aˣ mod n est périodique','Shor : trouver la période pour factoriser','Master'),('Physique','amplitudes qui s’ajoutent ou s’annulent','Interférences','Terminale')])
