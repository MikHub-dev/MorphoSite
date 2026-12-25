P=dict(ch=29,slug='prix-d-une-option',titre='Construire une calculette de prix d’option',genre='simulateur',
but=['Formule de Black-Scholes : droit d\'acheter à 100 € dans six mois, taux 2 %.'],
quoi='Une option est un contrat : l’équivalent est une <b>calculette à deux boutons tournants</b>, cours et volatilité. L’écran donne le prix de la page (6,12 €) et trace la courbe, qui arrondit la cassure du gain final. Ce modèle simplifié n’est pas un conseil de placement.',
comps=[('pot','COURS','Cours'),('pot','VOLATILITE','Volatilité'),('oled',)],
ino='''
const float K = 100, R = 0.02, T_ = 0.5;    // prix convenu, taux, durée (6 mois)

// Aire sous la courbe en cloche, à gauche de x.
double repartition(double x) { return 0.5 * erfc(-x / sqrt(2)); }

double black_scholes(double s, double sigma) {
  double d1 = (log(s / K) + (R + sigma * sigma / 2) * T_) / (sigma * sqrt(T_));
  double d2 = d1 - sigma * sqrt(T_);
  return s * repartition(d1) - K * exp(-R * T_) * repartition(d2);
}

int ex(double s) { return (s - 80) * 127 / 40; }        // cours de 80 à 120
int ey(double prix) { return 63 - prix * 1.45; }

void setup() {
  preparer();
}

void loop() {
  double s = 80 + round(40.0 * analogRead(COURS) / 4095);
  double sigma = (5 + round(45.0 * analogRead(VOLATILITE) / 4095)) / 100;
  double prix = black_scholes(s, sigma);

  ecran.clearDisplay();
  ecrire(0, "S=%.0f sigma=%.0f%%", s, 100 * sigma);
  ecrire(11, "prix : %.2f EUR", prix);
  ecrire(22, "gain si fin : %.0f", max(s - K, 0.0));
  for (int x = 0; x < 128; x++) {
    double cours = 80 + x * 40.0 / 127;
    int y = ey(black_scholes(cours, sigma));
    if (y >= 31) ecran.drawPixel(x, y, SSD1306_WHITE);                        // prix aujourd'hui
    if (x % 3 == 0) ecran.drawPixel(x, ey(max(cours - K, 0.0)), SSD1306_WHITE); // gain à la fin
  }
  if (ey(prix) >= 31) ecran.fillCircle(ex(s), ey(prix), 2, SSD1306_WHITE);
  ecran.display();
}
''',
extrait=['// N(x) : aire sous la courbe en cloche','return 0.5 * erfc(-x / sqrt(2)); ...','// d1 et d2, puis le prix','double d2 = d1 - sigma * sqrt(T_);','s * repartition(d1) ...','  - K * exp(-R * T_) * repartition(d2) ...'],
essai=[('regle','COURS',1.65),('regle','VOLATILITE',1.1),('photo','Cours 100 €, volatilité 20 % : 6,12 €, comme sur la page. En pointillés, le gain le jour de l’échéance.'),('regle','COURS',2.475),('photo','Cours 110 € : l’option vaut 12,95 €, plus que les 10 € de gain immédiat.'),('regle','COURS',.825),('photo','Cours 90 € : elle vaut encore 1,99 €, car le cours peut remonter.'),('regle','COURS',1.65),('regle','VOLATILITE',2.567),('photo','Volatilité 40 % : le même droit coûte presque deux fois plus. Plus d’incertitude, plus de valeur.')],
prog=('C = S N(d₁) − K e^(−rT) N(d₂)','prix qui diffuse comme la chaleur',''),
prog_t=[('Maths','C = S N(d₁) − K e^(−rT) N(d₂)','Formule de Black-Scholes, loi normale','Master'),('Maths','gain = max(S − K ; 0)','Fonction affine par morceaux','Seconde'),('Maths','log(S ÷ K), e^(−rT)','Logarithme, exponentielle : actualisation','Terminale'),('Physique','∂V/∂τ = ½σ² ∂²V/∂x² (après changement de variables)','Équation de la chaleur','Supérieur')],
ess=('σ sur 6 mois = 20 % × √0,5 ≈ 14,1 %','même loi en √t que la diffusion',''),
ess_t=[('Maths','20 % × √0,5 ≈ 14,1 %','Racine carrée, écart-type','Seconde, première'),('Maths','E[prix actualisé demain | aujourd’hui] = prix aujourd’hui','Martingale, espérance conditionnelle','Master'),('Maths','la pente ∂C/∂S = N(d₁)','Nombre dérivé : couverture en delta','Première, master'),('Physique','distance typique ∝ √t','Mouvement brownien, marche au hasard','Supérieur')])
