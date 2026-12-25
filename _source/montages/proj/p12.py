P=dict(ch=12,slug='ia-qui-apprend',titre='Construire un neurone qui apprend',genre='réel',
but=['Deux poids, une sigmoïde, une descente de gradient : un appui = un pas d\'apprentissage.'],
quoi='Reconnaître un chiffre demande des milliers de réglages. Ce montage construit <b>la vraie brique de base</b> : le réseau à deux poids de la page. Chaque appui fait un pas d’apprentissage, et la LED, dont la luminosité est la sortie du réseau, se rapproche de la cible.',
comps=[('btn','APPRENDRE','Apprendre'),('btn','OUBLIER','Oublier'),('led','SORTIE','Sortie du réseau','verte'),('oled',)],
ino='''
const float X = 1.0, CIBLE = 0.8, ETA = 0.5;    // entrée, réponse voulue, taille du pas
float w1, w2;
int pas;
float historique[64];

float sigmoide(float z) { return 1 / (1 + exp(-z)); }

float sortie() { return w2 * sigmoide(w1 * X); }
float erreur() { return pow(sortie() - CIBLE, 2) / 2; }

void oublier() {
  w1 = 0.5;
  w2 = 0.6;
  pas = 0;
  historique[0] = erreur();
}

// Un pas de descente de gradient, avec la règle de la chaîne.
void apprendre() {
  float h = sigmoide(w1 * X);
  float y = w2 * h;
  float dy = y - CIBLE;                 // dL/dy
  float dw2 = dy * h;                   // dL/dw2
  float dw1 = dy * w2 * h * (1 - h) * X;   // dL/dw1 : on remonte d'une couche
  w1 -= ETA * dw1;
  w2 -= ETA * dw2;
  pas++;
  if (pas < 64) historique[pas] = erreur();
}

void setup() {
  preparer();
  oublier();
}

void loop() {
  if (appui(APPRENDRE)) apprendre();
  if (appui(OUBLIER)) oublier();
  analogWrite(SORTIE, constrain(255 * sortie(), 0, 255));

  ecran.clearDisplay();
  ecrire(0, "pas %d", pas);
  ecrire(10, "w1=%.3f w2=%.3f", w1, w2);
  ecrire(20, "sortie %.3f -> %.1f", sortie(), CIBLE);
  ecrire(30, "erreur %.4f", erreur());
  for (int i = 0; i <= min(pas, 63); i++)
    ecran.fillRect(i * 2, 63 - historique[i] * 230, 2, 1 + historique[i] * 230, SSD1306_WHITE);
  ecran.display();
}
''',
extrait=['// aller : la sortie du réseau','float h = sigmoide(w1 * X);','float y = w2 * h;','// retour : la règle de la chaîne','float dw2 = dy * h; // ...','float dw1 = dy * w2 * h * (1 - h) * X; ...','// un pas vers le bas','w1 -= ETA * dw1;','w2 -= ETA * dw2;'],
essai=[('photo','Avant tout apprentissage : la sortie vaut 0,373 (0,3735 arrondi) au lieu de 0,8. Erreur : 0,0910.'),('appui','APPRENDRE'),('photo','Un appui : w₂ passe à 0,733, w₁ à 0,530, la sortie monte à 0,461. Les nombres de la page.'),('appui','APPRENDRE',9),('photo','Dix pas : l’erreur s’effondre et la LED brille plus fort.'),('appui','APPRENDRE',20),('photo','Trente pas : la sortie touche presque 0,8. Le réseau a appris.')],
prog=('w ← w − η × ∂L/∂w : descente de gradient','LED : luminosité par largeur d’impulsion',''),
prog_t=[('Maths','σ(z) = 1 ÷ (1 + e⁻ᶻ)','Fonction exponentielle, sigmoïde','Terminale'),('Maths','L = (y − cible)² ÷ 2','Fonction carré, erreur','Seconde'),('Maths','(f ∘ g)′ = (f′ ∘ g) × g′','Règle de la chaîne, rétropropagation','Terminale'),('Physique','luminosité moyenne = durée allumée ÷ période','Modulation de largeur d’impulsion (PWM), rapport cyclique','Supérieur')],
ess=('0,0910 → 0,0574 → … → 0 : suite décroissante','P moyenne = rapport cyclique × P max','vrai neurone : ions Na⁺ et K⁺'),
ess_t=[('Maths','w₂ = 0,6 + 0,5 × 0,2655 ≈ 0,733','Calcul d’un pas, substitution','Lycée'),('Maths','L ⟶ 0','Suite décroissante minorée, limite','Terminale'),('Physique','P moyenne = rapport cyclique × P maximale','Puissance, valeur moyenne','Lycée'),('Chimie','Na⁺ entre, K⁺ sort','Ions : le signal d’un neurone biologique (analogie seulement)','Lycée')])
