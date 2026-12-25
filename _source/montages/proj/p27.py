P=dict(ch=27,slug='chiffrement-post-quantique',titre='Construire une maquette de chiffrement bruité',genre='maquette',
but=['LWE miniature (q = 97, n = 4) : on envoie un bit caché dans du bruit. Aucune sécurité réelle.'],
quoi='Le vrai standard ML-KEM utilise des centaines de nombres. Cette <b>maquette</b> en garde quatre pour montrer l’idée : on cache un bit dans un calcul volontairement faux de quelques unités. Le potentiomètre règle ce bruit : trop fort, même le destinataire se trompe.',
comps=[('btn','ENVOYER','Envoyer'),('pot','BRUIT','Bruit'),('led','JUSTE','Bit reçu','verte'),('oled',)],
ino='''
const int Q_ = 97, N_ = 4;             // tout se calcule modulo 97
int secret[N_], a[N_];
int bit_ = 0, erreur = 0, b = 0, reste = 0, lu = 0;
long envois = 0, justes = 0;
int ancienBruit = -1;

int mod(int x) { return ((x % Q_) + Q_) % Q_; }

void envoyer(int bruitMax) {
  int produit = 0;
  for (int i = 0; i < N_; i++) {
    a[i] = esp_random() % Q_;          // vecteur public, tiré au hasard
    produit += a[i] * secret[i];
  }
  bit_ = esp_random() & 1;
  erreur = (int)(esp_random() % (2 * bruitMax + 1)) - bruitMax;
  b = mod(produit + erreur + bit_ * (Q_ / 2));     // ce qui circule : a et b

  // Le destinataire connaît le secret : il retire le produit.
  reste = mod(b - produit);
  lu = (reste > Q_ / 4 && reste < 3 * Q_ / 4) ? 1 : 0;   // plus près de 48 ou de 0 ?
  envois++;
  justes += (lu == bit_);
}

void setup() {
  preparer();
  for (int &s : secret) s = esp_random() % Q_;
}

void loop() {
  int bruit = 1 + round(39.0 * analogRead(BRUIT) / 4095);
  if (bruit != ancienBruit) { ancienBruit = bruit; envois = justes = 0; }
  if (appui(ENVOYER)) envoyer(bruit);
  digitalWrite(JUSTE, envois > 0 && lu == bit_);

  ecran.clearDisplay();
  ecrire(0, "bruit max : %d", bruit);
  if (envois > 0) {
    ecrire(10, "a=%d %d %d %d", a[0], a[1], a[2], a[3]);
    ecrire(19, "b=%d", b);
    ecrire(29, "b - a.s = %d", reste);
    ecran.drawFastHLine(0, 44, 97, SSD1306_WHITE);
    ecran.drawFastVLine(24, 41, 7, SSD1306_WHITE);
    ecran.drawFastVLine(72, 41, 7, SSD1306_WHITE);
    ecran.fillCircle(reste, 44, 2, SSD1306_WHITE);
    ecran.setCursor(102, 41); ecran.print("0-96");
    ecrire(54, "bit %d lu %d  %ld/%ld", bit_, lu, justes, envois);
  } else ecrire(24, "Appuie sur ENVOYER");
  ecran.display();
}
''',
extrait=['// ce qui voyage : a et b, avec du bruit','b = mod(produit + erreur + bit*48) ...','// avec le secret, le produit s\'en va','reste = mod(b - produit);','// reste proche de 48 : bit 1','lu = (reste > Q_ / 4 && ... ) ? 1 : 0;'],
essai=[('regle','BRUIT',.34),('appui','ENVOYER'),('photo','Bruit de 5 au plus : le reste tombe près de 0 (bit 0) ou près de 48 (bit 1). Le bit est lu sans faute.'),('appui','ENVOYER',19),('photo','Vingt envois, vingt bits justes. Sans le secret, a et b ressemblent à des nombres au hasard.'),('regle','BRUIT',2.88),('appui','ENVOYER',20),('photo','Bruit trop fort : le reste franchit les repères et des bits sont mal lus. Tout est dans le dosage.')],
prog=('b = a·s + e + 48 × bit (mod 97)','bruit volontaire, petit devant q ÷ 4',''),
prog_t=[('Maths','a·s = a₁s₁ + a₂s₂ + a₃s₃ + a₄s₄','Produit scalaire en dimension 4','Première, licence'),('Maths','x mod 97','Congruences','Terminale (maths expertes)'),('Maths','|e| < 97 ÷ 4 ⟹ bit bien lu','Inégalité, valeur absolue','Seconde'),('Physique','signal = message + bruit','Rapport signal sur bruit','Supérieur')],
ess=('sans e : 4 équations, 4 inconnues','ML-KEM (FIPS 203) : même idée, en grand',''),
ess_t=[('Maths','sans erreur, le système linéaire se résout','Pivot de Gauss : l’erreur le rend difficile','Licence'),('Maths','réseau L = {points à coordonnées entières}','Plus proche point d’un réseau (problème CVP)','Master'),('Maths','clés possibles : 97⁴ ≈ 8,9 × 10⁷','Dénombrement : trop peu pour être sûr, d’où « maquette »','Terminale'),('Physique','un ordinateur quantique n’a pas de méthode rapide connue contre LWE','État des connaissances, pas une preuve','Supérieur')])
