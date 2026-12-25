P=dict(ch=19,slug='rsa',titre='Construire une boîte à messages secrets RSA',genre='maquette',
but=['RSA miniature : n = 33, e = 3, d = 7. Clé jouet, aucune sécurité réelle.'],
quoi='Voici <b>un vrai RSA, avec des nombres de jouet</b>. Le potentiomètre choisit un message de 0 à 32, le bouton fait avancer l’échange : Alice chiffre, l’espion regarde, Bob déchiffre. Avec n = 33, n’importe qui peut casser la clé : ne l’utilisez pas pour de vrais secrets.',
comps=[('pot','CHOIX','Message m'),('btn','ETAPE','Étape'),('led','RETROUVE','Retrouvé','verte'),('oled',)],
ino='''
const int P_ = 3, Q_ = 11;            // les deux nombres premiers secrets de Bob
const int N_ = P_ * Q_;               // 33, public
const int PHI = (P_ - 1) * (Q_ - 1);  // 20, secret
const int E_ = 3;                     // exposant public
int d;                                // exposant secret, calculé au démarrage
int etape = 0;

// base puissance exposant, modulo n, par carrés successifs
long puissance(long base, int exposant, int n) {
  long r = 1;
  base %= n;
  while (exposant > 0) {
    if (exposant & 1) r = r * base % n;
    base = base * base % n;
    exposant >>= 1;
  }
  return r;
}

void setup() {
  preparer();
  for (d = 1; E_ * d % PHI != 1; d++);   // l'inverse de e modulo phi : 7
}

void loop() {
  if (appui(ETAPE)) etape = (etape + 1) % 4;
  int m = round(32.0 * analogRead(CHOIX) / 4095);
  long c = puissance(m, E_, N_);
  long retour = puissance(c, d, N_);
  digitalWrite(RETROUVE, etape == 3 && retour == m);

  ecran.clearDisplay();
  if (etape == 0) {
    ecrire(0, "ALICE ecrit");
    ecrire(20, "message m = %d", m);
    ecrire(40, "cadenas de Bob :");
    ecrire(50, "n = %d, e = %d", N_, E_);
  } else if (etape == 1) {
    ecrire(0, "ALICE chiffre");
    ecrire(20, "c = m^e mod n");
    ecrire(32, "  = %d^%d mod %d", m, E_, N_);
    ecrire(48, "c = %ld", c);
  } else if (etape == 2) {
    ecrire(0, "L'ESPION voit");
    ecrire(20, "n=%d e=%d c=%ld", N_, E_, c);
    ecrire(36, "Il lui manque d.");
    ecrire(48, "Il faut factoriser n");
  } else {
    ecrire(0, "BOB dechiffre");
    ecrire(20, "m = c^d mod n");
    ecrire(32, "  = %ld^%d mod %d", c, d, N_);
    ecrire(48, "m = %ld", retour);
  }
  ecran.display();
}
''',
extrait=['// la clé secrète : 3 x 7 = 21 = 1 mod 20','for (d = 1; E_ * d % PHI != 1; d++); ...','// chiffrer : m puissance e modulo n','long c = puissance(m, E_, N_);','// déchiffrer : c puissance d modulo n','long retour = puissance(c, d, N_);'],
essai=[('regle','CHOIX',.5156),('photo','Alice choisit le message 5. Elle connaît seulement la clé publique de Bob.'),('appui','ETAPE'),('photo','Elle chiffre : 5³ = 125, et 125 modulo 33 = 26. C’est 26 qui voyage.'),('appui','ETAPE'),('photo','L’espion voit 33, 3 et 26. Pour trouver d, il devrait décomposer n en facteurs premiers.'),('appui','ETAPE'),('photo','Bob calcule 26⁷ modulo 33 et retrouve 5. La LED verte confirme.')],
prog=('c = mᵉ mod n ; m = cᵈ mod n','un nombre = une suite de bits en tension',''),
prog_t=[('Maths','a ≡ b (mod n) ⇔ même reste dans la division par n','Congruences','Terminale (maths expertes)'),('Maths','3 × 7 = 21 ≡ 1 (mod 20)','Inverse modulaire, théorème de Bézout','Terminale (maths expertes)'),('Maths','mᵉᵈ ≡ m (mod n)','Petit théorème de Fermat, théorème d’Euler','Terminale (maths expertes)'),('Physique','26 = 11010₂, transmis en 0 V et 3,3 V','Signal numérique','Seconde')],
ess=('125 = 3 × 33 + 26 : division euclidienne','message par radio : tout le monde l’entend',''),
ess_t=[('Maths','125 = 3 × 33 + 26','Division euclidienne','Sixième, terminale'),('Maths','33 = 3 × 11','Décomposition en facteurs premiers : facile ici, hors de portée pour 600 chiffres','Troisième'),('Maths','ℤ/33ℤ ≅ ℤ/3ℤ × ℤ/11ℤ','Théorème chinois des restes','Terminale (maths expertes), licence'),('Maths','signer : s = mᵈ ; vérifier : sᵉ ≡ m','Signature numérique','Supérieur'),('Physique','une onde radio part dans toutes les directions','Propagation : d’où le besoin de chiffrer','Seconde')])
