P=dict(ch=4,slug='moteur-de-recherche',titre='Construire le calcul d’un moteur de recherche',genre='maquette',
but=['Un demi-additionneur à boutons, et la requête chat ET noir SAUF chaton.'],
quoi='On ne construit pas un moteur de recherche avec des fils, mais on construit très bien son <b>calcul de base</b>. Deux boutons donnent deux bits a et b, deux LED montrent leur somme en binaire (le demi-additionneur). Avec les mêmes opérations ET, OU, NON, la carte répond à « chat ET noir SAUF chaton » : la page 5.',
comps=[('btn','BIT_A','a'),('btn','BIT_B','b'),('led','SOMME','Somme','verte'),('led','RETENUE','Retenue','rouge'),('oled',)],
ino='''
// L'index : pour chaque mot, un bit par page (bit n = 1 si le mot est dans la page n).
const uint16_t CHAT   = (1 << 1) | (1 << 5) | (1 << 9);
const uint16_t NOIR   = (1 << 3) | (1 << 5) | (1 << 9);
const uint16_t CHATON = (1 << 9);

// Écrit la liste des pages contenues dans l'ensemble.
void ecrirePages(int y, const char *requete, uint16_t ensemble) {
  ecrire(y, "%s:", requete);
  for (int page = 0; page < 16; page++)
    if (ensemble & (1 << page)) {
      ecran.print(' ');
      ecran.print(page);
    }
}

void setup() {
  preparer();
}

void loop() {
  bool a = digitalRead(BIT_A) == LOW;    // bouton pressé = 1
  bool b = digitalRead(BIT_B) == LOW;
  // somme : OU exclusif ; retenue : ET
  bool somme = a ^ b;
  bool retenue = a && b;
  digitalWrite(SOMME, somme);
  digitalWrite(RETENUE, retenue);

  ecran.clearDisplay();
  ecrire(0, "a=%d  b=%d", a, b);
  ecrire(10, "a+b = %d%d en binaire", retenue, somme);
  ecrire(20, "ET:%d OU:%d NON-ET:%d", a && b, a || b, !(a && b));
  ecran.drawFastHLine(0, 31, 128, SSD1306_WHITE);
  ecrirePages(36, "chat ET noir", CHAT & NOIR);
  ecrirePages(46, "chat OU noir", CHAT | NOIR);
  ecrirePages(56, "SAUF chaton", CHAT & NOIR & ~CHATON);
  ecran.display();
}
''',
extrait=['// un bouton pressé vaut 1','// somme : OU exclusif ; retenue : ET','bool somme = a ^ b;','bool retenue = a && b;','digitalWrite(SOMME, somme);','digitalWrite(RETENUE, retenue);','// la requête : chat ET noir SAUF chaton','... CHAT & NOIR & ~CHATON ...'],
essai=[('photo','Aucun bouton pressé : 0 + 0 = 00. En bas, les réponses aux trois requêtes, calculées d’un coup avec ET, OU et NON.'),('tient','BIT_A'),('photo','Bouton a maintenu : 1 + 0 = 01. La LED « Somme » s’allume.'),('tient','BIT_B'),('photo','Les deux boutons maintenus : 1 + 1 = 10 en binaire, donc 2. La LED « Retenue » remplace la LED « Somme ».'),('lache','BIT_A'),('lache','BIT_B')],
prog=('somme = a ⊕ b ; retenue = a ET b','0 V ⟼ 0 ; 3,3 V ⟼ 1','transistors en silicium dopé'),
prog_t=[('Maths','C ∩ N ∩ T̄ = {5}','Intersection et complémentaire','Seconde'),('Maths','complémentaire de (A ∩ B) = Ā ∪ B̄','Lois de De Morgan','Seconde, licence'),('Maths','a + b = 2 × (a ET b) + (a ⊕ b)','Demi-additionneur, écriture en base 2','NSI'),('Physique','0 V code 0, 3,3 V code 1','Transistor utilisé comme interrupteur','Lycée, supérieur'),('Chimie','Si dopé au phosphore (N) ou au bore (P)','Semi-conducteur : la matière des portes logiques','Supérieur')],
ess=('1 + 1 = 10₂ ; 5₁₀ = 101₂','courant dans une LED : environ 4 mA',''),
ess_t=[('Maths','4 lignes de table : (0,0), (0,1), (1,0), (1,1)','Table de vérité, 2² cas','Seconde'),('Maths','NON a = a NON-ET a','Complétude fonctionnelle : une seule porte suffit','Supérieur'),('Maths','temps ∝ |C| + |N|','Fusion de deux listes triées','NSI'),('Physique','I ≈ 4 mA, sous la limite d’une broche','Loi d’Ohm, intensité maximale','Quatrième')])
