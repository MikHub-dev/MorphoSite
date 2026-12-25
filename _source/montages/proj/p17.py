P=dict(ch=17,slug='route-braess',titre='Construire la maquette d’un carrefour de Braess',genre='maquette',
but=['Chaque groupe de voitures change de trajet tant qu\'il y gagne (équilibre de Nash).'],
quoi='On n’ouvre pas une route pour essayer. L’équivalent est une <b>maquette de circulation</b> : le potentiomètre règle le nombre de voitures, le bouton ouvre ou ferme la route rapide C → D. Les conducteurs simulés changent de trajet tant qu’ils y gagnent, puis l’écran affiche le temps de chacun.',
comps=[('pot','VOITURES','Voitures'),('btn','ROUTE','Route C-D'),('led','OUVERTE','Route ouverte','jaune'),('oled',)],
ino='''
bool ouverte = false;
const int GROUPES = 200;              // les voitures choisissent par petits groupes

// Trajets : 0 = A-C-B, 1 = A-D-B, 2 = A-C-D-B (la nouvelle route)
int nb[3];

// Temps d'un trajet, en minutes, pour v voitures par groupe.
float duree(int trajet, float v) {
  float ac = (nb[0] + nb[2]) * v / 100;       // tronçon qui se bouche
  float db = (nb[1] + nb[2]) * v / 100;       // tronçon qui se bouche
  if (trajet == 0) return ac + 45;
  if (trajet == 1) return 45 + db;
  return ac + 0 + db;
}

// Un groupe change de trajet s'il y gagne ; on s'arrête quand personne ne bouge.
void chercherEquilibre(float v) {
  nb[0] = GROUPES; nb[1] = nb[2] = 0;
  bool bouge = true;
  for (int tour = 0; bouge && tour < 5000; tour++) {
    bouge = false;
    for (int de = 0; de < 3; de++)
      for (int vers = 0; vers < (ouverte ? 3 : 2); vers++) {
        if (de == vers || nb[de] == 0) continue;
        float avant = duree(de, v);
        nb[de]--; nb[vers]++;
        if (duree(vers, v) < avant - 0.001) bouge = true;
        else { nb[de]++; nb[vers]--; }        // pas mieux : il reste
      }
  }
}

void setup() {
  preparer();
}

void loop() {
  if (appui(ROUTE)) ouverte = !ouverte;
  digitalWrite(OUVERTE, ouverte);
  int voitures = 200 * round(40.0 * analogRead(VOITURES) / 4095);    // de 0 à 8000
  float v = (float)voitures / GROUPES;
  chercherEquilibre(v);
  float t = 0;                                // temps du trajet le plus long utilisé
  for (int i = 0; i < 3; i++) if (nb[i] > 0) t = max(t, duree(i, v));

  ecran.clearDisplay();
  ecrire(0, "%d voitures", voitures);
  ecrire(10, "route C-D %s", ouverte ? "OUVERTE" : "fermee");
  ecrire(20, "A-C-B   : %.0f", nb[0] * v);
  ecrire(29, "A-D-B   : %.0f", nb[1] * v);
  ecrire(38, "A-C-D-B : %.0f", nb[2] * v);
  ecran.setTextSize(2);
  ecrire(49, "%.0f min", t);
  ecran.setTextSize(1);
  ecran.display();
}
''',
extrait=['// le tronçon A-C dépend du trafic','float ac = (nb[0] + nb[2]) * v / 100; ...','if (trajet == 0) return ac + 45;','if (trajet == 1) return 45 + db;','return ac + 0 + db;','// chacun change s\'il y gagne','if (duree(vers, v) < avant ...) ...'],
essai=[('regle','VOITURES',1.65),('photo','4 000 voitures, route fermée : elles se partagent en deux, 65 minutes pour tout le monde.'),('appui','ROUTE'),('photo','Bouton « Route C-D » : tout le monde prend le raccourci. 80 minutes ! C’est le paradoxe de Braess.'),('regle','VOITURES',.825),('photo','Avec 2 000 voitures, la même route est utile : 40 minutes au lieu de 55. Tout dépend du trafic.')],
prog=('meilleure réponse(s*) = s* : point fixe','v = d ÷ t : plus de voitures, moins vite',''),
prog_t=[('Maths','t(A-C) = n ÷ 100 ; t(C-B) = 45','Fonction linéaire, fonction constante','Troisième'),('Maths','meilleure réponse(s*) = s*','Équilibre de Nash, point fixe','Supérieur'),('Maths','un trajet utilisé n’est jamais plus long qu’un autre','Principe de Wardrop (équilibre de trafic)','Master'),('Physique','v = d ÷ t','Vitesse moyenne','Cinquième')],
ess=('n ÷ 200 + 45 contre n ÷ 50 : égaux à 3 000','ressorts : même paradoxe avec un poids','moteur au ralenti : CO₂ rejeté'),
ess_t=[('Maths','2 000 ÷ 100 + 45 = 65 ; 4 000 ÷ 100 × 2 = 80','Calcul de deux équilibres','Troisième'),('Maths','n ÷ 200 + 45 = n ÷ 50 ⟹ n = 3 000','Équation : au-delà, la route devient nuisible','Troisième'),('Maths','équilibre de Nash ≠ optimum collectif','Théorie des jeux','Supérieur'),('Physique','un poids suspendu à deux ressorts remonte si l’on coupe un lien','Version mécanique du paradoxe, loi de Hooke','Supérieur'),('Chimie','carburant + O₂ → CO₂ + H₂O','Combustion : les bouchons augmentent les rejets','Quatrième')])
