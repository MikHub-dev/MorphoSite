P=dict(ch=20,slug='compresser-musique',titre='Construire un analyseur de sons façon MP3',genre='réduit',
but=['Écoute 32 ms de son, calcule son spectre (FFT) et ne garde que les raies fortes.'],
quoi='Coder un vrai fichier MP3 demande plus que cette carte. Voici <b>son principe, en direct et pour de vrai</b> : le micro écoute, la transformée de Fourier sépare les fréquences, et le potentiomètre fixe le seuil sous lequel on jette. L’écran indique la part de raies gardées.',
comps=[('mic','MICRO','Micro'),('pot','SEUIL','Seuil'),('oled',)],
ino='''
const int N = 256;                    // nombre de mesures (puissance de 2)
const int FREQUENCE = 8000;           // mesures par seconde : on voit jusqu'à 4 000 Hz
float re[N], im[N];

void ecouter() {
  unsigned long prochain = micros();
  float moyenne = 0;
  for (int i = 0; i < N; i++) {
    while ((long)(micros() - prochain) < 0) { }
    prochain += 1000000 / FREQUENCE;
    re[i] = analogRead(MICRO) * 3.3 / 4095;
    im[i] = 0;
    moyenne += re[i] / N;
  }
  for (int i = 0; i < N; i++)         // on centre, puis on adoucit les bords
    re[i] = (re[i] - moyenne) * (0.5 - 0.5 * cos(TWO_PI * i / N));
}

// Transformée de Fourier rapide (Cooley-Tukey).
void fourier() {
  for (int i = 1, j = 0; i < N; i++) {
    int bit = N >> 1;
    for (; j & bit; bit >>= 1) j ^= bit;
    j ^= bit;
    if (i < j) { std::swap(re[i], re[j]); std::swap(im[i], im[j]); }
  }
  for (int long_ = 2; long_ <= N; long_ <<= 1)
    for (int i = 0; i < N; i += long_)
      for (int k = 0; k < long_ / 2; k++) {
        float a = -TWO_PI * k / long_, c = cos(a), s = sin(a);
        int p = i + k, q = p + long_ / 2;
        float x = re[q] * c - im[q] * s, y = re[q] * s + im[q] * c;
        re[q] = re[p] - x; im[q] = im[p] - y;
        re[p] += x;        im[p] += y;
      }
}

void setup() {
  preparer();
}

void loop() {
  ecouter();
  fourier();
  float force[N / 2], maxi = 0;
  int forte = 1;
  force[0] = 0;
  for (int k = 1; k < N / 2; k++) {
    force[k] = 4 * sqrt(re[k] * re[k] + im[k] * im[k]) / N;    // amplitude en volts
    if (force[k] > maxi) { maxi = force[k]; forte = k; }
  }
  float seuil = analogRead(SEUIL) / 4095.0 * maxi;
  int gardees = 0;
  ecran.clearDisplay();
  for (int k = 1; k < N / 2; k++) {
    int h = maxi > 0.02 ? 40 * force[k] / maxi : 0;
    if (h > 0 && force[k] >= seuil) { ecran.drawFastVLine(k, 63 - h, h, SSD1306_WHITE); gardees++; }
    else if (h > 0) ecran.drawPixel(k, 63 - h, SSD1306_WHITE);  // raie jetée : un simple point
  }
  for (int x = 0; x < 128; x += 4) ecran.drawPixel(x, 63 - 40 * seuil / max(maxi, 0.001f), SSD1306_WHITE);
  ecrire(0, "forte : %d Hz", forte * FREQUENCE / N);
  ecrire(10, "gardees : %d sur %d", gardees, N / 2);
  ecran.display();
}
''',
extrait=['// 256 mesures, 8 000 par seconde','re[i] = analogRead(MICRO) * 3.3 / 4095;','// le prisme : Fourier','fourier();','// on garde les raies au-dessus du seuil','if (h > 0 && force[k] >= seuil) { ... }','else if (h > 0) ... // raie jetée'],
essai=[('brut','sonf 0 440'),('brut','sona 0 0.8'),('brut','sonf 1 1800'),('brut','sona 1 0.25'),('brut','sonf 2 3000'),('brut','sona 2 0.12'),('regle','SEUIL',.02),('photo','Trois sons mêlés (440, 1 800 et 3 000 Hz) : Fourier les sépare en trois pics.'),('regle','SEUIL',.7),('photo','Seuil à 20 % du plus fort : le petit pic de droite passe dessous, il est jeté.'),('regle','SEUIL',1.4),('photo','Seuil plus haut : il ne reste que la note grave. Moins de raies gardées, donc moins de place, mais le son change.')],
prog=('s(t) ⟼ S(f) : transformée de Fourier','f mesurable ≤ 8 000 ÷ 2 = 4 000 Hz',''),
prog_t=[('Maths','s(t) = Σ Aₖ sin(2π fₖ t)','Décomposition en sinusoïdes','Première, supérieur'),('Maths','256 × log₂ 256 = 2 048 opérations au lieu de 65 536','Algorithme FFT','Supérieur'),('Maths','force = √(re² + im²)','Module d’un nombre complexe','Terminale (maths expertes)'),('Physique','f max = 8 000 ÷ 2 = 4 000 Hz','Théorème de Nyquist-Shannon','Supérieur'),('Physique','Δf = 8 000 ÷ 256 = 31,25 Hz','Résolution en fréquence','Supérieur')],
ess=('part gardée = raies gardées ÷ 128','son : v ≈ 340 m/s ; λ = v ÷ f','air : N₂ et O₂ qui vibrent'),
ess_t=[('Maths','part gardée = raies gardées ÷ 128','Proportion, compression avec perte','Collège'),('Maths','T = 1 ÷ f = 1 ÷ 440 ≈ 2,3 ms','Période et fréquence, inverse','Seconde'),('Physique','λ = v ÷ f = 340 ÷ 440 ≈ 0,77 m','Longueur d’onde d’un son','Seconde, première'),('Physique','un son fort cache un son faible proche','Masquage auditif','Première'),('Chimie','molécules N₂ et O₂','Le son est une vibration des molécules de l’air','Cinquième, seconde')],
maison='Le module micro est vendu avec un connecteur à souder : un adulte s’en charge (trois points de soudure).')
