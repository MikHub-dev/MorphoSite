P=dict(ch=16,slug='test-medical',titre='Construire une machine de Bayes',genre='maquette',
but=['Met à jour la probabilité d\'être malade après chaque test.'],
quoi='On ne fabrique pas un test médical à la maison. L’équivalent est une <b>machine à interpréter les tests</b> : deux boutons, « Positif » et « Négatif », et la carte met à jour la probabilité avec la formule de Bayes. Les nombres sont ceux de la page, pas ceux d’un vrai test.',
comps=[('btn','POSITIF','Test +'),('btn','NEGATIF','Test −'),('btn','DEBUT','Début'),('led','PLUTOT_MALADE','> 50 %','rouge'),('oled',)],
ino='''
const double P_MALADE = 0.01;          // la maladie touche 1 % des gens
const double P_POS_MALADE = 0.99;      // test positif chez un malade
const double P_POS_SAIN = 0.05;        // faux positif chez une personne saine

double p = P_MALADE;                   // ce que l'on croit à cet instant
String tests = "";

// Formule de Bayes : nouvelle croyance après un test.
double bayes(double avant, bool positif) {
  double siMalade = positif ? P_POS_MALADE : 1 - P_POS_MALADE;
  double siSain   = positif ? P_POS_SAIN   : 1 - P_POS_SAIN;
  return siMalade * avant / (siMalade * avant + siSain * (1 - avant));
}

void setup() {
  preparer();
}

void loop() {
  if (appui(POSITIF)) { p = bayes(p, true);  tests += "+"; }
  if (appui(NEGATIF)) { p = bayes(p, false); tests += "-"; }
  if (appui(DEBUT))   { p = P_MALADE; tests = ""; }
  digitalWrite(PLUTOT_MALADE, p > 0.5);

  ecran.clearDisplay();
  ecrire(0, "tests : %s", tests.c_str());
  ecrire(14, "P(malade) = %.1f %%", 100 * p);
  ecran.drawRect(0, 26, 128, 12, SSD1306_WHITE);
  ecran.fillRect(0, 26, 128 * p, 12, SSD1306_WHITE);
  long malades = round(10000 * p);
  ecrire(44, "sur 10000 personnes");
  ecrire(54, "comme toi : %ld", malades);
  ecran.display();
}
''',
extrait=['// la formule de Bayes','double siMalade = positif ? ...','double siSain   = positif ? ...','return siMalade * avant / (siMalade * ...','// chaque test met à jour la croyance','p = bayes(p, true);  tests += "+"; ...'],
essai=[('photo','Avant tout test : 1 % de malades.'),('appui','POSITIF'),('photo','Un test positif : seulement 16,7 %, pas 99 % ! La LED reste éteinte.'),('appui','POSITIF'),('photo','Un second test positif, indépendant : environ 80 %. La LED s’allume.'),('appui','NEGATIF'),('photo','Puis un négatif : la probabilité retombe à 4 %. Chaque observation compte.')],
prog=('P(M|+) = P(+|M) × P(M) ÷ P(+)','signal et bruit : fausses alertes',''),
prog_t=[('Maths','P(M|+) = P(+|M) × P(M) ÷ P(+)','Formule de Bayes, probabilités conditionnelles','Première, terminale'),('Maths','P(+) = 0,99 × 0,01 + 0,05 × 0,99 = 0,0594','Formule des probabilités totales','Première'),('Maths','croyance ⟼ nouvelle croyance','Suite de mises à jour, noyau de Markov','Licence, master'),('Physique','seuil trop bas ⟹ fausses alertes','Détection d’un signal dans du bruit','Supérieur')],
ess=('99 ÷ (99 + 495) ≈ 16,7 %','bandelette : montée par capillarité','anticorps + antigène ⇌ complexe'),
ess_t=[('Maths','99 ÷ (99 + 495) ≈ 0,167','Tableau d’effectifs, proportion','Collège'),('Maths','cote × 0,99 ÷ 0,05 = cote × 19,8','Rapport de vraisemblance','Supérieur'),('Physique','le liquide monte seul dans le papier','Capillarité d’un test à bandelette','Supérieur'),('Chimie','anticorps + antigène ⇌ complexe','Réaction très sélective, au cœur de nombreux tests','Terminale')])
