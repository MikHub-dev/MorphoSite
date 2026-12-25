P=dict(ch=14,slug='assurance-inondation',titre='Construire un simulateur d’assurance',genre='simulateur',
but=['Tire au sort des contrats de 10 ans avec 2 % d\'inondation par an.'],
quoi='Une assurance est un calcul, pas un objet. L’équivalent est un <b>simulateur de contrats</b> : chaque appui sur « Un contrat » tire au sort dix années avec 2 % d’inondation par an. « 1 000 contrats » accélère le temps, et vous voyez la loi des grands nombres à l’œuvre.',
comps=[('btn','UN','Un contrat'),('btn','MILLE','1 000 contrats'),('led','INONDATION','Inondation','rouge'),('oled',)],
ino='''
const float P_AN = 0.02;               // une année sur cinquante
const int ANNEES = 10;
const long COUT = 50000;               // euros par sinistre
long contrats = 0, sinistres = 0, touches = 0;
bool dernier[ANNEES];

bool inondationCetteAnnee() {          // vrai avec la probabilité P_AN
  return esp_random() < P_AN * 4294967296.0;
}

bool tirerContrat() {
  int n = 0;
  for (int a = 0; a < ANNEES; a++) {
    dernier[a] = inondationCetteAnnee();
    n += dernier[a];
  }
  contrats++;
  sinistres += n;
  if (n > 0) touches++;                // au moins une inondation
  return n > 0;
}

void setup() {
  preparer();
}

void loop() {
  bool inonde = false;
  if (appui(UN)) { inonde = tirerContrat(); digitalWrite(INONDATION, inonde); }
  if (appui(MILLE)) { for (int i = 0; i < 1000; i++) inonde = tirerContrat(); digitalWrite(INONDATION, inonde); }

  ecran.clearDisplay();
  ecrire(0, "contrats : %ld", contrats);
  for (int a = 0; a < ANNEES && contrats > 0; a++) {      // les dix années du dernier contrat
    ecran.drawRect(a * 12, 11, 10, 10, SSD1306_WHITE);
    if (dernier[a]) ecran.fillRect(a * 12, 11, 10, 10, SSD1306_WHITE);
  }
  if (contrats > 0) {
    ecrire(26, "touches : %.1f %%", 100.0 * touches / contrats);
    ecrire(36, "theorie : %.1f %%", 100 * (1 - pow(1 - P_AN, ANNEES)));
    ecrire(47, "cout moyen par an :");
    ecrire(56, "%ld EUR", sinistres * COUT / (contrats * ANNEES));
  } else ecrire(26, "Appuie sur un bouton");
  ecran.display();
}
''',
extrait=['// une année : 2 chances sur 100','bool inondationCetteAnnee() { ...','// un contrat : dix années','for (int a = 0; a < ANNEES; a++) {','// au moins une inondation ?','if (n > 0) touches++; ...','// théorie : 1 - 0,98 puissance 10','100 * (1 - pow(1 - P_AN, ANNEES)) ...'],
essai=[('photo','Au départ, aucun contrat. Prime juste attendue : 0,02 × 50 000 = 1 000 € par an.'),('appui','UN',3),('photo','Quelques contrats un par un : les dix cases sont les dix années. Avec si peu de tirages, le résultat ne veut encore rien dire.'),('appui','MILLE',1),('photo','Mille contrats de plus : on s’approche de 18,3 % de contrats touchés.'),('appui','MILLE',19),('photo','Vingt mille contrats : presque la théorie, et environ 1 000 € par an. C’est pour cela qu’un assureur a besoin de beaucoup de clients.')],
prog=('P(au moins une) = 1 − 0,98¹⁰ ≈ 0,183','hasard matériel : bruit électronique',''),
prog_t=[('Maths','P(X = k) = C(10, k) × 0,02ᵏ × 0,98¹⁰⁻ᵏ','Loi binomiale','Première, terminale'),('Maths','P(au moins une) = 1 − 0,98¹⁰ ≈ 0,183','Événement contraire, indépendance','Seconde, première'),('Maths','P_X(B) = P(X⁻¹(B))','Loi image d’une variable aléatoire','Licence'),('Physique','agitation des électrons ⟹ bruit','Bruit thermique, source du tirage au sort','Supérieur')],
ess=('E = 0,02 × 50 000 = 1 000 €','crue : volume d’eau = débit × durée','H₂O(l) → H₂O(g) : cycle de l’eau'),
ess_t=[('Maths','E = p × coût = 1 000 €','Espérance','Première'),('Maths','moyenne de n contrats ⟶ E quand n ⟶ ∞','Loi des grands nombres','Terminale'),('Maths','p = 1 ÷ 50 = 0,02','Fréquence, estimation d’une probabilité','Troisième'),('Physique','V = débit × durée','Débit d’une crue, proportionnalité','Collège'),('Chimie','H₂O(l) → H₂O(g) → H₂O(l)','Changements d’état du cycle de l’eau','Cinquième')])
