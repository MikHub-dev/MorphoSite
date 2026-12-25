P=dict(ch=23,slug='scanner-medical',titre='Construire un mini-scanner à lumière',genre='réduit',
but=['Quatre mesures de lumière, puis on retrouve les quatre cases cachées.'],
quoi='Pas de rayons X à la maison, jamais. La lumière verte les remplace : elle traverse une grille de 2 cases sur 2 faites de couches de <b>papier calque</b>. En mesurant l’ombre sous quatre directions, la carte retrouve combien de couches se cachent dans chaque case. C’est le principe du scanner.',
comps=[('btn','MESURE','Mesure'),('led','SOURCE','Source','verte'),('ldr','CAPTEUR','Lumière'),('oled',)],
ino='''
// La grille cachée :   a | b      On vise successivement a+b, c+d, a+c, a+d
//                      c | d      (deux cases l'une derrière l'autre)
const char *VISEES[] = {"lumiere seule", "a puis b", "c puis d", "a puis c", "a puis d"};
int etape = 0;                         // 0 : rien devant, puis 4 mesures
float mesure[5];                       // quantité de lumière reçue, 0 à 1
float epaisseur[5];                    // ln(I0 / I)
const float UNE_COUCHE = 0.35;         // une feuille de calque, à étalonner chez toi

// Lumière de la LED seule : on retire la lumière de la pièce.
float lireLumiere() {
  long avec = 0, sans = 0;
  for (int i = 0; i < 32; i++) {
    digitalWrite(SOURCE, HIGH); delay(20); avec += analogRead(CAPTEUR);
    digitalWrite(SOURCE, LOW);  delay(20); sans += analogRead(CAPTEUR);
  }
  return max((avec - sans) / 32.0 / 4095, 0.0005);
}

void setup() {
  preparer();
}

void loop() {
  if (appui(MESURE)) {
    if (etape == 5) etape = 0;
    else {
      mesure[etape] = lireLumiere();
      epaisseur[etape] = log(mesure[0] / mesure[etape]) / UNE_COUCHE;
      etape++;
    }
  }

  ecran.clearDisplay();
  if (etape < 5) {
    ecrire(0, "Mesure %d sur 5", etape + 1);
    ecrire(12, "%s", VISEES[etape]);
    for (int i = 1; i < etape; i++) ecrire(24 + 10 * (i - 1), "%s : %.1f", VISEES[i], epaisseur[i]);
  } else {
    // Le système : a+b=p, c+d=q, a+c=r, a+d=s
    float p = epaisseur[1], q = epaisseur[2], r = epaisseur[3], s = epaisseur[4];
    float a = (r + s - q) / 2, b = p - a, c = r - a, d = s - a;
    ecrire(0, "Cases trouvees");
    ecran.drawRect(0, 14, 90, 24, SSD1306_WHITE);
    ecran.drawRect(0, 37, 90, 24, SSD1306_WHITE);
    ecran.drawFastVLine(45, 14, 47, SSD1306_WHITE);
    ecran.setCursor(10, 22); ecran.printf("%.1f", a);
    ecran.setCursor(55, 22); ecran.printf("%.1f", b);
    ecran.setCursor(10, 45); ecran.printf("%.1f", c);
    ecran.setCursor(55, 45); ecran.printf("%.1f", d);
  }
  ecran.display();
}
''',
extrait=['// lumière LED allumée moins LED éteinte','avec - sans ...','// combien de couches traversées ?','log(mesure[0] / mesure[etape]) ...','// 4 équations, 4 inconnues','a = (r + s - q) / 2, b = p - a, ...','c = r - a, d = s - a; ...'],
essai=[('brut','lum 0 1.6'),('appui','MESURE',1),('pause',1.5),('brut','lum 0 0.3945'),('appui','MESURE',1),('pause',1.5),('brut','lum 0 0.5599'),('photo','D’abord la lumière seule, puis la première visée : a et b l’une derrière l’autre, 4 couches.'),('appui','MESURE',1),('pause',1.5),('brut','lum 0 0.5599'),('appui','MESURE',1),('pause',1.5),('brut','lum 0 0.7945'),('photo','On tourne la grille : c puis d donnent 3 couches, a puis c aussi. Encore une visée, en diagonale.'),('appui','MESURE',1),('pause',1.5),('photo','Quatre équations, quatre inconnues : la carte retrouve 1, 3, 2 et 1 couches sans ouvrir la boîte.')],prog=('épaisseur = ln(I₀ ÷ I)','I = I₀ × e^(−μ e) : loi de Beer-Lambert',''),
prog_t=[('Maths','ln(I₀ ÷ I) = μ × e','Logarithme népérien, réciproque de l’exponentielle','Terminale'),('Maths','a + b = p ; c + d = q ; a + c = r ; a + d = s','Système linéaire, matrice inversible','Troisième, licence'),('Maths','a = (r + s − q) ÷ 2','Combinaison linéaire d’équations','Seconde'),('Physique','I = I₀ e^(−μ e)','Loi de Beer-Lambert','Terminale'),('Physique','LED allumée − LED éteinte','Soustraction du fond, détection synchrone','Supérieur')],
ess=('a = (3 + 2 − 3) ÷ 2 = 1','rayon X : atténué par μ × épaisseur','os : calcium, Z = 20, absorbe plus'),
ess_t=[('Maths','a = (3 + 2 − 3) ÷ 2 = 1 ; b = 3 ; c = 2 ; d = 1','Résolution d’un système','Troisième, seconde'),('Maths','image ⟼ ses ombres (transformée de Radon)','Injectivité, problème inverse','Master'),('Maths','avec les lignes et colonnes seules, plusieurs solutions','Noyau d’une application linéaire','Licence'),('Physique','rayons X : λ ≈ 0,01 à 10 nm','Spectre électromagnétique','Seconde'),('Chimie','calcium Z = 20 ; oxygène Z = 8 ; hydrogène Z = 1','Numéro atomique : les gros atomes arrêtent mieux les rayons X','Seconde')],
maison='Placez LED et capteur face à face, à 4 cm, dans une boîte fermée. Étalonnez d’abord « une couche » avec une seule feuille. L’exemple utilise a = 1, b = 3, c = 2, d = 1 couches.')
