P=dict(ch=32,slug='ia-qui-complete',titre='Construire une mini-IA qui complète une phrase',genre='réduit',
but=['Attention (softmax) puis choix du mot suivant, avec un réglage de température.'],
quoi='Un vrai assistant a des milliards de réglages. Cette <b>version réduite</b> tient dans la carte : elle calcule les parts d’attention de la page, puis complète une phrase à partir d’un petit tableau de scores <b>écrits à la main</b>, sans apprentissage. Le potentiomètre règle la « température ».',
comps=[('btn','MOT','Mot suivant'),('btn','VUE','Vue'),('pot','TEMPERATURE','Température'),('oled',)],
ino='''
// Vue 1 : que regarde le mot « mange » ? Scores requête-clé de la page.
const char *PHRASE[] = {"Le", "chat", "mange", "la", "souris"};
const float SCORES[] = {0.5, 3.0, 1.0, 0.4, 2.8};

// Vue 2 : un petit modèle. Score de chaque mot suivant, selon le mot actuel.
const int NB = 8;
const char *MOTS[NB] = {"Le", "chat", "chien", "mange", "voit", "la", "souris", "pomme"};
const float X = -20;                    // suite interdite
const float SUITE[NB][NB] = {
  {X, 2.5, 2.0, X, X, X, X, X},         // après « Le »
  {X, X, X, 2.0, 1.5, X, X, X},         // après « chat »
  {X, X, X, 2.0, 1.0, X, X, X},         // après « chien »
  {X, X, X, X, X, 2.0, X, X},           // après « mange »
  {X, X, X, X, X, 2.0, X, X},           // après « voit »
  {X, X, X, X, X, X, 2.5, 1.5},         // après « la »
  {2.0, X, X, X, X, X, X, X},           // après « souris » : on recommence
  {2.0, X, X, X, X, X, X, X},           // après « pomme »
};
int vue = 0, mot = 0;
String phrase = "Le";

// Des scores quelconques deviennent des parts positives dont la somme vaut 1.
void softmax(const float *score, float *part, int n, float temperature) {
  float somme = 0;
  for (int i = 0; i < n; i++) { part[i] = exp(score[i] / temperature); somme += part[i]; }
  for (int i = 0; i < n; i++) part[i] /= somme;
}

int tirer(const float *part, int n) {
  float u = esp_random() / 4294967296.0;
  for (int i = 0; i < n; i++) { u -= part[i]; if (u < 0) return i; }
  return n - 1;
}

void setup() {
  preparer();
}

void loop() {
  float t = 0.2 + round(28.0 * analogRead(TEMPERATURE) / 4095) / 10;    // de 0,2 à 3
  if (appui(VUE)) vue = 1 - vue;
  ecran.clearDisplay();
  if (vue == 0) {
    float part[5];
    softmax(SCORES, part, 5, 1);        // température 1 : les nombres de la page
    ecrire(0, "attention de 'mange'");
    for (int i = 0; i < 5; i++) {
      ecrire(13 + 10 * i, "%-6s %4.1f%%", PHRASE[i], 100 * part[i]);
      ecran.fillRect(82, 13 + 10 * i, 46 * part[i] / 0.5, 7, SSD1306_WHITE);
    }
  } else {
    float part[NB];
    softmax(SUITE[mot], part, NB, t);
    if (appui(MOT)) {
      int suivant = tirer(part, NB);
      if (suivant == 0) phrase = "Le"; else phrase = phrase + (mot == 5 ? "\\n" : " ") + MOTS[suivant];   // à la ligne après « la »
      mot = suivant;
      softmax(SUITE[mot], part, NB, t);
    }
    ecrire(0, "%s ...", phrase.c_str());
    ecrire(20, "temperature %.1f", t);
    int y = 32;
    for (int i = 0; i < NB; i++)
      if (part[i] > 0.0005 && y < 60) {
        ecrire(y, "%-6s %4.1f%%", MOTS[i], 100 * part[i]);
        ecran.fillRect(82, y, 46 * part[i], 7, SSD1306_WHITE);
        y += 11;
      }
  }
  ecran.display();
}
''',
extrait=['// softmax : scores vers probabilités','part[i] = exp(score[i] / temperature);...','for (int i=0; i<n; i++) part[i] /= somme;...','// tirer le mot suivant au hasard','int suivant = tirer(part, NB);','// l\'ajouter, puis recommencer','phrase = phrase + ... + MOTS[suivant];'],
essai=[('regle','TEMPERATURE',.943),('photo','« mange » regarde surtout chat (47,4 %) et souris (38,8 %) : les nombres de la page.'),('appui','VUE',1),('photo','Seconde vue : après « Le », chat 62 % et chien 38 %.'),('appui','MOT',4),('photo','Mot après mot, une phrase se construit. Chaque mot est tiré au sort selon sa probabilité.'),('appui','MOT',2),('regle','TEMPERATURE',0.0),('photo','Température basse : le mot le plus probable gagne presque toujours. Haute : les surprises reviennent.')],
prog=('pᵢ = e^(sᵢ ÷ T) ÷ Σ e^(sⱼ ÷ T)','même loi que Boltzmann en physique',''),
prog_t=[('Maths','pᵢ = e^(sᵢ) ÷ Σ e^(sⱼ)','Fonction softmax, exponentielle','Terminale, supérieur'),('Maths','Σ pᵢ = 1','Loi de probabilité','Seconde'),('Maths','P(mot suivant | mot actuel)','Probabilité conditionnelle, chaîne de Markov','Première, terminale'),('Physique','p ∝ e^(−E ÷ kT)','Distribution de Boltzmann : d’où le mot « température »','Supérieur')],
ess=('nouveau = Σ poidsⱼ × valeurⱼ','une puce chauffe : P = U × I','puce : silicium, Z = 14'),
ess_t=[('Maths','score(i, j) = requêteᵢ · cléⱼ','Produit scalaire','Première'),('Maths','nouveau = Σ poidsⱼ × valeurⱼ','Moyenne pondérée','Cinquième, seconde'),('Maths','probable ≠ vrai','Esprit critique : hallucinations','Tous niveaux'),('Physique','P = U × I','Puissance électrique des centres de calcul','Troisième'),('Chimie','silicium, Z = 14','Semi-conducteur, tableau périodique','Seconde')])
