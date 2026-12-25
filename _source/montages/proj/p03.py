P=dict(ch=3,slug='compilateur',titre='Construire un vérificateur de types',genre='maquette',
but=['Refuse somme(3, "cinq") avant de l\'exécuter, comme un compilateur.'],
quoi='Un compilateur est un programme, pas un appareil. L’équivalent est un <b>vérificateur à deux voyants</b> : deux boutons choisissent les arguments de la fonction <code>somme</code>. La carte regarde seulement leurs types. LED verte, le calcul est fait ; LED rouge, il est refusé sans avoir été lancé.',
comps=[('btn','ARGUMENT_A','a'),('btn','ARGUMENT_B','b'),('led','ACCEPTE','Accepté','verte'),('led','REFUSE','Refusé','rouge'),('oled',)],
ino='''
enum Type { ENTIER, TEXTE, BOOLEEN };
const char *NOM_TYPE[] = {"Entier", "Texte", "Booleen"};

struct Valeur {
  const char *ecriture;
  Type type;
  int nombre;        // utile seulement si le type est ENTIER
};
const Valeur VALEURS[] = {
  {"3", ENTIER, 3}, {"\\"cinq\\"", TEXTE, 0}, {"5", ENTIER, 5}, {"vrai", BOOLEEN, 0},
};
const int NB = 4;
int a = 0, b = 1;

// La signature : somme : Entier x Entier -> Entier
const Type ATTENDU_A = ENTIER;
const Type ATTENDU_B = ENTIER;

// Vérifie les types sans jamais faire l'addition.
bool typesCorrects(Valeur x, Valeur y) {
  return x.type == ATTENDU_A && y.type == ATTENDU_B;
}

int somme(int x, int y) {
  return x + y;
}

void setup() {
  preparer();
}

void loop() {
  if (appui(ARGUMENT_A)) a = (a + 1) % NB;
  if (appui(ARGUMENT_B)) b = (b + 1) % NB;
  Valeur x = VALEURS[a], y = VALEURS[b];
  bool ok = typesCorrects(x, y);
  digitalWrite(ACCEPTE, ok);
  digitalWrite(REFUSE, !ok);

  ecran.clearDisplay();
  ecrire(0, "somme(%s,%s)", x.ecriture, y.ecriture);
  ecrire(14, "a : %s", NOM_TYPE[x.type]);
  ecrire(24, "b : %s", NOM_TYPE[y.type]);
  if (ok) {
    ecrire(40, "types corrects");
    ecrire(52, "resultat : %d", somme(x.nombre, y.nombre));
  } else {
    ecrire(40, "type mismatch");
    ecrire(52, "%s n'est pas Entier", x.type != ENTIER ? "a" : "b");
  }
  ecran.display();
}
''',
extrait=['// somme : Entier x Entier -> Entier','const Type ATTENDU_A = ENTIER;','const Type ATTENDU_B = ENTIER;','// on regarde les types, sans calculer','bool ok = typesCorrects(x, y);','digitalWrite(ACCEPTE, ok);','digitalWrite(REFUSE, !ok);'],
essai=[('photo','Au départ : somme(3, "cinq"). Le deuxième argument est un texte. LED rouge : refusé avant tout calcul.'),('appui','ARGUMENT_B'),('photo','Bouton b : le texte "cinq" devient le nombre 5. Les deux types sont corrects, LED verte, et la carte calcule 8.'),('appui','ARGUMENT_A',3),('photo','Bouton a, trois fois : « vrai » est un booléen. Il suffit d’un seul mauvais type pour être refusé.')],
prog=('ok ⇔ (type a = Entier) ET (type b = Entier)','signal logique : 0 V ou 3,3 V',''),
prog_t=[('Maths','somme : ℤ × ℤ → ℤ','Fonction, ensemble de départ, produit cartésien','Seconde, licence'),('Maths','Entier ∧ Entier ⇒ Entier','Implication ; correspondance de Curry-Howard : un type est un énoncé, un programme est sa preuve','Licence, master'),('Maths','(P ⇒ Q) ⇔ (non Q ⇒ non P)','Contraposée : si le type est faux, l’appel est refusé','Seconde'),('Physique','sortie à 1 : 3,3 V ; sortie à 0 : 0 V','Deux niveaux de tension codent vrai et faux','Seconde')],
ess=('(P ⇒ Q) et (Q ⇒ R) ⟹ (P ⇒ R)','rouge : λ ≈ 630 nm ; verte : λ ≈ 565 nm',''),
ess_t=[('Maths','4 × 4 = 16 appels possibles, 2 × 2 = 4 acceptés','Dénombrement, produit cartésien','Collège, première'),('Maths','compile ⇒ types cohérents, et pas plus','Implication sans réciproque : un programme accepté peut encore être faux','Seconde'),('Maths','g ∘ f existe si l’arrivée de f est le départ de g','Composition de fonctions','Terminale'),('Physique','λ rouge ≈ 630 nm, λ vert ≈ 565 nm','Longueur d’onde et couleur','Seconde')])
