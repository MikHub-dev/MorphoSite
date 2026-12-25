P=dict(ch=15,slug='risque-boursier',titre='Construire un simulateur de risque boursier',genre='simulateur',
but=['Marche au hasard de 25 jours, histogramme et perte à craindre (VaR 95 %).'],
quoi='Pas de vrai marché, pas de vrai argent : l’équivalent est une <b>machine à rejouer le hasard</b>. Un appui dessine 25 jours de bourse à pile ou face. L’autre bouton en rejoue 1 000 et dessine la cloche. Ce n’est pas un conseil de placement.',
comps=[('btn','JOUER','25 jours'),('btn','MILLE','× 1 000'),('led','HAUSSE','Gain','verte'),('led','BAISSE','Perte','rouge'),('oled',)],
ino='''
const int JOURS = 25;
const float PAS = 1.0;                         // plus ou moins 1 % par jour
const float VAR95 = 1.645 * PAS * sqrt(JOURS); // 8,2 %
int cours[JOURS + 1];                          // en % par rapport au départ
long essais = 0, dessous = 0, compte[2 * JOURS + 1];
double sommeCarres = 0;
bool voirCloche = false;

int jouer() {
  cours[0] = 0;
  for (int j = 1; j <= JOURS; j++)
    cours[j] = cours[j - 1] + (esp_random() & 1 ? 1 : -1);   // pile : +1, face : -1
  int fin = cours[JOURS];
  essais++;
  compte[fin + JOURS]++;
  sommeCarres += fin * fin;
  if (fin < -VAR95) dessous++;
  return fin;
}

void afficherMarche() {
  ecran.drawFastHLine(0, 37, 128, SSD1306_WHITE);
  for (int j = 1; j <= JOURS; j++)
    ecran.drawLine((j - 1) * 5, 37 - 2 * cours[j - 1], j * 5, 37 - 2 * cours[j], SSD1306_WHITE);
  ecrire(0, "25 jours : %+d %%", cours[JOURS]);
}

void afficherCloche() {
  long plusGrand = 1;
  for (long c : compte) plusGrand = max(plusGrand, c);
  for (int i = 0; i <= JOURS; i++) {           // seules les valeurs impaires sont possibles
    int h = compte[2 * i] * 34 / plusGrand;
    ecran.fillRect(i * 5, 63 - h, 4, h, SSD1306_WHITE);
  }
  int seuil = (JOURS - VAR95) / 2 * 5;
  for (int y = 28; y < 64; y += 3) ecran.drawPixel(seuil, y, SSD1306_WHITE);
  ecrire(0, "%ld essais s=%.1f%%", essais, sqrt(sommeCarres / essais));
  ecrire(10, "sous -%.1f%% : %.1f%%", VAR95, 100.0 * dessous / essais);
}

void setup() {
  preparer();
  jouer();
}

void loop() {
  if (appui(JOUER)) { jouer(); voirCloche = false; }
  if (appui(MILLE)) { for (int i = 0; i < 1000; i++) jouer(); voirCloche = true; }
  digitalWrite(HAUSSE, cours[JOURS] > 0);
  digitalWrite(BAISSE, cours[JOURS] < 0);
  ecran.clearDisplay();
  if (voirCloche) afficherCloche(); else afficherMarche();
  ecran.display();
}
''',
extrait=['// chaque jour : pile ou face','cours[j] = cours[j-1] + 1 ou -1  // ...','sommeCarres += fin * fin;','// perte dépassée 1 fois sur 20','VAR95 = 1.645 * PAS * sqrt(JOURS); // ...','if (fin < -VAR95) dessous++;'],
essai=[('photo','Une marche au hasard de 25 jours. La LED dit si l’on finit en gain ou en perte.'),('appui','JOUER'),('photo','Un autre appui, une autre histoire : on ne peut rien prévoir d’un seul essai.'),('appui','MILLE'),('photo','1 000 marches de plus : une cloche se dessine. L’écart-type s est proche de 5 %, pas de 25 %.'),('appui','MILLE',9),('photo','Environ 10 000 marches : la perte dépasse 8,2 % à peu près une fois sur vingt (ligne pointillée).')],
prog=('σ(25 jours) = 1 % × √25 = 5 %','hasard répété : mouvement brownien',''),
prog_t=[('Maths','Sₙ = X₁ + … + Xₙ, avec Xᵢ = ±1 %','Marche aléatoire','Terminale, supérieur'),('Maths','Var(S₂₅) = 25 × 0,0001 = 0,0025','Additivité des variances (tirages indépendants)','Terminale'),('Maths','σ = √0,0025 = 5 %','Écart-type, racine carrée','Première'),('Physique','distance typique ∝ √t','Mouvement brownien, diffusion','Supérieur')],
ess=('VaR = 1,645 × 5 % ≈ 8,2 %','pollen dans l’eau : même marche au hasard','molécules H₂O en agitation permanente'),
ess_t=[('Maths','Sₙ ≈ N(0 ; 5 %)','Théorème central limite, loi normale','Supérieur'),('Maths','P(S < −1,645 σ) ≈ 5 %','Valeur à risque, quantile','Supérieur'),('Maths','avec 25 pièces, P = 5,4 % exactement','Loi binomiale : l’écart à 5 % vient de l’approximation','Terminale'),('Physique','un grain de pollen bousculé par l’eau','Mouvement brownien','Supérieur'),('Chimie','molécules H₂O en agitation','Modèle particulaire d’un liquide','Cinquième')])
