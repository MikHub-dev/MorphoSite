P=dict(ch=25,slug='simuler-une-molecule',titre='Construire un simulateur de deux qubits',genre='simulateur',
but=['Deux qubits simulés exactement : portes H et CNOT, état de Bell, mesures.'],
quoi='La carte n’est <b>pas</b> un ordinateur quantique : elle calcule ce qu’il ferait. Pour deux qubits, quatre nombres suffisent. Vous appliquez les portes une à une jusqu’à l’état de Bell, puis vous mesurez : les deux LED sont toujours d’accord.',
comps=[('btn','PORTE','Porte'),('btn','MESURER','Mesurer'),('led','Q1','Qubit 1','verte'),('led','Q2','Qubit 2','rouge'),('oled',)],
ino='''
const char *BASE[] = {"00", "01", "10", "11"};
float etat[4];                         // amplitudes de |00>, |01>, |10>, |11>
int porte = 0;                         // 0 : départ, 1 : après H, 2 : après CNOT
long total = 0, compte[4];

void depart() {
  etat[0] = 1; etat[1] = etat[2] = etat[3] = 0;
  porte = 0;
  total = 0;
  for (long &c : compte) c = 0;
}

// Hadamard sur le premier qubit : mélange les paires (00,10) et (01,11).
void hadamard() {
  for (int i = 0; i < 2; i++) {
    float a = etat[i], b = etat[i + 2];
    etat[i]     = (a + b) / sqrt(2);
    etat[i + 2] = (a - b) / sqrt(2);
  }
}

// CNOT : si le premier qubit vaut 1, on retourne le second.
void cnot() { std::swap(etat[2], etat[3]); }

// On tire un résultat avec les probabilités |amplitude|².
int mesurer() {
  float u = esp_random() / 4294967296.0, somme = 0;
  for (int i = 0; i < 4; i++) {
    somme += etat[i] * etat[i];
    if (u < somme) return i;
  }
  return 3;
}

void setup() {
  preparer();
  depart();
}

void loop() {
  if (appui(PORTE)) {
    if (porte == 0) { hadamard(); porte = 1; }
    else if (porte == 1) { cnot(); porte = 2; }
    else depart();
    total = 0;
    for (long &c : compte) c = 0;
    digitalWrite(Q1, LOW); digitalWrite(Q2, LOW);
  }
  if (appui(MESURER)) {                // on prépare à nouveau le même état, puis on mesure
    int r = mesurer();
    compte[r]++; total++;
    digitalWrite(Q1, r & 2 ? HIGH : LOW);
    digitalWrite(Q2, r & 1 ? HIGH : LOW);
  }

  ecran.clearDisplay();
  ecrire(0, porte == 0 ? "depart" : porte == 1 ? "apres H" : "H puis CNOT : Bell");
  for (int i = 0; i < 4; i++) {
    ecrire(12 + 10 * i, "%s %.2f", BASE[i], etat[i]);
    ecran.fillRect(50, 12 + 10 * i, 40 * etat[i] * etat[i], 7, SSD1306_WHITE);
    ecran.setCursor(100, 12 + 10 * i); ecran.printf("%ld", compte[i]);
  }
  ecrire(55, "mesures : %ld", total);
  ecran.display();
}
''',
extrait=['// porte H : 1 devient un mélange','etat[i]     = (a + b) / sqrt(2);','etat[i + 2] = (a - b) / sqrt(2);','// CNOT : échange deux amplitudes','void cnot() { std::swap(etat[2], ... }','// mesurer : probabilité = carré','somme += etat[i] * etat[i];'],
essai=[('photo','Départ : l’état 00 est certain, son amplitude vaut 1.'),('appui','PORTE'),('photo','Porte H : 00 et 10 ont la même amplitude 0,71, donc une chance sur deux chacun.'),('appui','PORTE'),('appui','MESURER',1),('photo','Porte CNOT : il ne reste que 00 et 11. Les deux LED sont allumées ou éteintes ensemble.'),('appui','MESURER',29),('photo','Trente mesures : jamais 01, jamais 10. C’est l’intrication de l’état de Bell.')],
prog=('H = 1/√2 × [1 1 ; 1 −1] ; H H = I','calcul classique d’un état quantique',''),
prog_t=[('Maths','U Uᵀ = I','Matrice orthogonale (unitaire si complexe)','Licence'),('Maths','|ψ⟩ = Σ aᵢ |i⟩ dans ℂ² ⊗ ℂ²','Produit tensoriel, 4 amplitudes','Master'),('Maths','Σ aᵢ² = 1','Loi de probabilité, norme conservée','Seconde, licence'),('Physique','même circuit rejoué avant chaque mesure','Préparation et mesure','Supérieur')],
ess=('n qubits : 2ⁿ amplitudes','(|00⟩ + |11⟩) ÷ √2 : état intriqué','H₂ : deux électrons partagés'),
ess_t=[('Maths','2¹⁰ = 1 024 ; 2⁵⁰ ≈ 10¹⁵','Croissance exponentielle : pourquoi la simulation devient impossible','Terminale'),('Maths','(|00⟩ + |11⟩) ÷ √2 ≠ a ⊗ b','Tenseur non décomposable','Master'),('Physique','iℏ dψ/dt = Hψ','Équation de Schrödinger','Supérieur'),('Chimie','H–H : 2 électrons partagés, liaison ≈ 0,074 nm','Liaison covalente','Seconde'),('Chimie','énergie de la liaison H–H ≈ 436 kJ/mol','Énergie de liaison : ce que l’on veut calculer','Première')])
