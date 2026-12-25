P=dict(ch=9,slug='epidemie',titre='Construire un simulateur d’épidémie',genre='simulateur',
but=['Modèle SIR calculé jour par jour par la méthode d\'Euler.'],
quoi='On ne construit évidemment pas une épidémie. L’équivalent est un <b>simulateur de poche</b> : deux potentiomètres règlent la contagion β et la guérison γ, et l’écran retrace aussitôt les 128 jours suivants pour 1 000 personnes.',
comps=[('pot','CONTAGION','Contagion β'),('pot','GUERISON','Guérison γ'),('oled',)],
ino='''
const int N = 1000;              // population
const float MALADES_DEPART = 10;

void setup() {
  preparer();
}

void loop() {
  float beta  = round(100.0 * analogRead(CONTAGION) / 4095) / 100;   // de 0 à 1 par jour
  float gamma_ = round(50.0 * analogRead(GUERISON) / 4095) / 100;    // de 0 à 0,5 par jour

  float S = N - MALADES_DEPART, I = MALADES_DEPART, R = 0;
  float pic = I;
  int jourPic = 0;
  ecran.clearDisplay();
  for (int jour = 0; jour < 128; jour++) {             // un pixel = un jour
    ecran.drawPixel(jour, 63 - I * 44 / N, SSD1306_WHITE);
    ecran.drawFastVLine(jour, 63 - I * 44 / N, I * 44 / N, SSD1306_WHITE);
    if (jour % 4 == 0) ecran.drawPixel(jour, 63 - R * 44 / N, SSD1306_WHITE);
    if (I > pic) { pic = I; jourPic = jour; }

    float contaminations = beta * S * I / N;
    float guerisons = gamma_ * I;
    S -= contaminations;
    I += contaminations - guerisons;
    R += guerisons;
  }
  ecrire(0, "b=%.2f g=%.2f R0=%.1f", beta, gamma_, gamma_ > 0 ? beta / gamma_ : 99.9);
  ecrire(9, "pic %.0f, jour %d", pic, jourPic);
  ecran.display();
  delay(50);
}
''',
extrait=['// un pas d\'un jour (méthode d\'Euler)','float contaminations = beta * S * I / N;','float guerisons = gamma_ * I;','S -= contaminations;','I += contaminations - guerisons;','R += guerisons;','// S + I + R ne change jamais'],
essai=[('regle','CONTAGION',.99),('regle','GUERISON',.66),('photo','β = 0,3 et γ = 0,1, comme sur la page : pic de 316 malades vers le jour 28. En pointillés, les rétablis.'),('regle','CONTAGION',.495),('photo','Contagion divisée par deux : le pic est bien plus bas et bien plus tardif.'),('regle','GUERISON',1.32),('photo','β = 0,15 et γ = 0,2 : R₀ = 0,8, plus petit que 1. L’épidémie s’éteint toute seule.')],
prog=('ΔI = β S I ÷ N − γ I ; S + I + R = N','modèle : une simplification de la réalité',''),
prog_t=[('Maths','ΔS = −β S I ÷ N ; ΔR = γ I','Suites couplées, récurrence','Première, terminale'),('Maths','yₙ₊₁ = yₙ + Δt × y′ₙ','Méthode d’Euler','Terminale'),('Maths','S + I + R = 1 000','Invariant','Collège'),('Physique','β et γ en « par jour »','Grandeur inverse d’une durée','Lycée')],
ess=('R₀ = β ÷ γ = 3 > 1 ⟹ I augmente','1 pixel = 1 jour : échelle de temps','savon : molécules amphiphiles'),
ess_t=[('Maths','uₙ = u₀ × qⁿ au début, avec q = 1 + β − γ ≈ 1,2','Suite géométrique, exponentielle','Première'),('Maths','pic quand S = N ÷ R₀','Maximum : la variation s’annule','Première, terminale'),('Maths','erreur ⟶ 0 quand Δt ⟶ 0','Convergence d’une méthode numérique','Supérieur'),('Physique','1 pixel = 1 jour, 44 pixels = 1 000 personnes','Lecture d’un graphique, échelle','Collège'),('Chimie','une tête qui aime l’eau, une queue qui aime les graisses','Le savon défait l’enveloppe grasse de certains virus : c’est une façon de baisser β','Seconde, première')])
