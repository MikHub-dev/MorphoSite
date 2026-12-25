P=dict(ch=2,slug='suggestions-amis',titre='Construire un moteur de suggestions d’amis',genre='maquette',
but=['Calcule A x A pour proposer des amis d\'amis, classés par nombre d\'amis communs.'],
quoi='Un réseau social est un logiciel : il n’y a rien à souder. L’équivalent est une <b>boîte à suggestions</b> : la carte garde six personnes en mémoire, calcule la matrice A² et affiche qui proposer à chacun. Vous retrouvez « Léa, amie de 3 de vos amis ».',
comps=[('btn','PERSONNE','Personne'),('btn','VUE','Vue'),('oled',)],
ino='''
const int NB = 6;
const char *NOM[NB] = {"Vous", "Alice", "Bob", "Chloe", "David", "Lea"};

// Matrice d'adjacence : 1 si les deux personnes sont amies.
const int A[NB][NB] = {
  {0, 1, 1, 1, 0, 0},   // Vous
  {1, 0, 0, 0, 0, 1},   // Alice
  {1, 0, 0, 0, 1, 1},   // Bob
  {1, 0, 0, 0, 0, 1},   // Chloé
  {0, 0, 1, 0, 0, 0},   // David
  {0, 1, 1, 1, 0, 0},   // Léa
};
int A2[NB][NB];
int moi = 0;
bool voirMatrice = false;

// (A²)ij = nombre de chemins de longueur 2 = nombre d'amis communs
void calculerCarre() {
  for (int i = 0; i < NB; i++)
    for (int j = 0; j < NB; j++) {
      A2[i][j] = 0;
      for (int k = 0; k < NB; k++)
        A2[i][j] += A[i][k] * A[k][j];
    }
}

void afficherSuggestions() {
  ecrire(0, "Pour %s :", NOM[moi]);
  int y = 16;
  for (int score = NB; score >= 1; score--)      // du plus grand score au plus petit
    for (int j = 0; j < NB; j++)
      if (j != moi && A[moi][j] == 0 && A2[moi][j] == score) {
        ecrire(y, "%s: %d ami%s commun%s", NOM[j], score, score > 1 ? "s" : "", score > 1 ? "s" : "");
        y += 12;
      }
  if (y == 16) ecrire(y, "aucune suggestion");
}

void afficherMatrice() {
  ecrire(0, "A x A");
  for (int i = 0; i < NB; i++) {
    ecrire(12 + 8 * i, "%c", NOM[i][0]);
    for (int j = 0; j < NB; j++) {
      ecran.setCursor(20 + 16 * j, 12 + 8 * i);
      ecran.print(A2[i][j]);
    }
  }
  ecran.drawFastVLine(123, 12 + 8 * moi, 7, SSD1306_WHITE);   // repère de la ligne « moi »
  ecran.drawFastVLine(124, 12 + 8 * moi, 7, SSD1306_WHITE);
}

void setup() {
  preparer();
  calculerCarre();
}

void loop() {
  if (appui(PERSONNE)) moi = (moi + 1) % NB;
  if (appui(VUE)) voirMatrice = !voirMatrice;
  ecran.clearDisplay();
  if (voirMatrice) afficherMatrice(); else afficherSuggestions();
  ecran.display();
}
''',
extrait=['// amis communs = chemins de longueur 2','for (int i = 0; i < NB; i++)','  for (int j = 0; j < NB; j++) {','    A2[i][j] = 0;','    for (int k = 0; k < NB; k++)','      A2[i][j] += A[i][k] * A[k][j];','  }','// on ne propose pas un ami déjà ami','if (A[moi][j] == 0) ...'],
essai=[('photo','Au départ, « Vous ». Léa n’est pas votre amie, mais trois amis vous relient : elle arrive en tête, David suit avec un seul ami commun.'),('appui','VUE'),('photo','Bouton « Vue » : la matrice A². Ligne V (Vous, repérée à droite), dernière colonne (Léa) : on lit bien 3.'),('appui','VUE'),('appui','PERSONNE',2),('photo','Bouton « Personne », deux fois : pour Bob, Alice et Chloé ont chacune deux amis communs avec lui.'),('appui','PERSONNE',2),('photo','Pour David : deux suggestions à égalité, toutes les deux grâce à Bob, son seul ami.')],
prog=('(A²)ij = Σ Aik × Akj','information : 1 bit par case, 36 cases',''),
prog_t=[('Maths','Aij = 1 si i et j sont amis, 0 sinon','Graphe, matrice d’adjacence symétrique','Terminale (maths expertes)'),('Maths','(A²)ij = Σ Aik × Akj','Produit de matrices ; théorème : (Aⁿ)ij compte les chemins de longueur n','Terminale (maths expertes)'),('Maths','score(j) = (A²)ij si Aij = 0','Tri décroissant selon un score','NSI'),('Physique','36 cases de 0 ou 1','Codage binaire de l’information','Seconde (SNT)')],
ess=('A(Vous, Léa) = 0 et A²(Vous, Léa) = 3','écran rafraîchi environ 40 fois par seconde',''),
ess_t=[('Maths','A²(Vous, Léa) = 1 + 1 + 1 = 3','Dénombrement des chemins par Alice, Bob et Chloé','Terminale'),('Maths','A²(i, i) = nombre d’amis de i','Degré d’un sommet, lu sur la diagonale','Terminale'),('Maths','i ~ j s’il existe un chemin de i à j','Relation d’équivalence, composantes connexes','Licence'),('Physique','23 ms environ pour envoyer une image','Débit : 1 024 octets par I2C à 400 kbit/s','Lycée')])
