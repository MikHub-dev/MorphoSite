P=dict(ch=22,slug='isoler-un-mur',titre='Construire un comparateur d’isolation',genre='réel',
but=['Deux températures en direct : dedans et dehors, courbes et amortissement.'],
quoi='Celui-ci est <b>réel</b> : deux capteurs, un de chaque côté d’un petit « mur » (une boîte en carton doublée de laine, de polystyrène ou de papier). On chauffe dehors avec une bouteille d’eau tiède, et l’écran trace les deux courbes : on voit la chaleur arriver en retard et affaiblie.',
comps=[('tmpd','DEDANS','Dedans'),('tmpd','DEHORS','Dehors'),('btn','DEPART','Départ'),('oled',)],
ino='''
const int COLONNES = 128;
const unsigned long PAS_MS = 5000;      // un point toutes les 5 s : l'écran dure 10 min 40 s
float dedans[COLONNES], dehors[COLONNES];
int n = 0;                              // nombre de points enregistrés
unsigned long dernier = 0;
float minDedans, maxDedans, minDehors, maxDehors;

float lire(int broche) {
  long somme = 0;
  for (int i = 0; i < 128; i++) somme += analogReadMilliVolts(broche);
  return somme / 128.0 / 10.0 - 50;     // TMP36 : 10 mV par degré, 500 mV à 0 °C
}

void recommencer() {
  n = 0;
  minDedans = minDehors = 1000;
  maxDedans = maxDehors = -1000;
}

int hauteur(float t) { return constrain(63 - (t - 15) * 38 / 30, 25, 63); }  // de 15 à 45 °C

void setup() {
  preparer();
  recommencer();
}

void loop() {
  if (appui(DEPART)) recommencer();
  if (n > 0 && millis() - dernier < PAS_MS) return;
  dernier = millis();

  float ti = lire(DEDANS), te = lire(DEHORS);
  if (n == COLONNES) {                  // l'écran est plein : on décale tout
    for (int i = 1; i < COLONNES; i++) { dedans[i - 1] = dedans[i]; dehors[i - 1] = dehors[i]; }
    n--;
  }
  dedans[n] = ti; dehors[n] = te; n++;
  minDedans = min(minDedans, ti); maxDedans = max(maxDedans, ti);
  minDehors = min(minDehors, te); maxDehors = max(maxDehors, te);
  float ampDedans = maxDedans - minDedans, ampDehors = maxDehors - minDehors;

  ecran.clearDisplay();
  ecrire(0, "in %.1f  out %.1f C", ti, te);
  if (ampDehors > 1) ecrire(10, "passe : %.0f %%", 100 * ampDedans / ampDehors);
  else ecrire(10, "chauffe dehors...");
  for (int i = 0; i < n; i++) {
    ecran.drawPixel(i, hauteur(dedans[i]), SSD1306_WHITE);
    if (i % 3 != 2) ecran.drawPixel(i, hauteur(dehors[i]), SSD1306_WHITE);
    if (i > 0) ecran.drawLine(i - 1, hauteur(dedans[i - 1]), i, hauteur(dedans[i]), SSD1306_WHITE);
  }
  ecran.display();
}
''',
extrait=['// 10 mV par degré, 500 mV à 0 °C','return somme / 128.0 / 10.0 - 50; ...','// amplitude de chaque côté','ampDedans = maxDedans - minDedans ...','ampDehors = maxDehors - minDehors ...','// part de la variation qui traverse','100 * ampDedans / ampDehors ...'],
essai=[('regle','DEDANS',.7),('regle','DEHORS',.7),('appui','DEPART'),('photo','Les deux côtés à 20 °C. On attend quelques minutes que tout se stabilise.',10)]
+[x for k in range(24) for x in (('brut','a 35 %.4f'%(.7+.2*(1-2.718**(-(k+1)/5)))),('brut','a 34 %.4f'%(.7+.05*max(0,(k-5)/18)**1.2)),('pause',12.5))]
+[('photo','La bouteille tiède chauffe le côté « dehors » (pointillés). Cinq minutes plus tard, le dedans bouge à peine : le mur retarde et amortit. Exemple simulé.',1),('appui','DEPART'),('photo','On change d’isolant et on recommence avec « Départ ». Le meilleur isolant laisse passer le plus petit pourcentage.',6)],
prog=('A(x) = A₀ × e^(−x ÷ δ)','flux = λ × S × ΔT ÷ e : loi de Fourier',''),
prog_t=[('Maths','∂T/∂t = D ∂²T/∂x²','Équation de la chaleur, dérivées partielles','Supérieur'),('Maths','T(x,t) = Σ aₙ(t) sin(nπx ÷ L)','Séries de Fourier, vecteurs propres','Supérieur'),('Maths','A(x) = A₀ e^(−x ÷ δ)','Fonction exponentielle décroissante','Terminale'),('Physique','flux = λ S ΔT ÷ e','Loi de Fourier, résistance thermique R = e ÷ λ','Terminale')],
ess=('part = amplitude dedans ÷ amplitude dehors','τ = L² ÷ (π² D) ; brique 20 cm : 4 053 s','laine de verre : silice SiO₂ + air'),
ess_t=[('Maths','part = ampDedans ÷ ampDehors','Proportion, quotient','Collège'),('Maths','20² ÷ 10² = 4 : deux fois plus épais, 4 fois plus lent','Fonction carré','Seconde'),('Physique','τ = L² ÷ (π² D) = 0,04 ÷ (π² × 10⁻⁶) ≈ 4 053 s','Temps caractéristique de diffusion','Supérieur'),('Physique','l’air immobile conduit très mal','Conduction, convection, rayonnement','Terminale'),('Chimie','laine de verre : SiO₂ et beaucoup d’air','Matériau composite, gaz isolant','Collège')],
maison='Utilisez de l’eau tiède du robinet, jamais bouillante, et gardez la bouteille fermée loin de la carte.')
