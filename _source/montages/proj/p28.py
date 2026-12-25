P=dict(ch=28,slug='prouver-sans-reveler',titre='Construire la grotte d’Ali Baba',genre='maquette',
but=['Jeu à deux : prouver que l\'on connaît le mot de passe sans le dire.'],
quoi='Cette <b>maquette</b> rejoue la preuve de la page. La carte joue le vérificateur : elle crie « gauche » ou « droite ». Appuyez sur les deux boutons ensemble pour changer de rôle : celui qui connaît le mot de passe réussit toujours, le tricheur finit par se faire prendre.',
comps=[('btn','GAUCHE','Gauche'),('btn','DROITE','Droite'),('led','REUSSI','Réussi','verte'),('led','RATE','Raté','rouge'),('oled',)],
ino='''
bool connaitLeSecret = true;
int entree = 0, demande = 0;           // 0 : gauche, 1 : droite
int tour = 0;
bool pris = false;

void recommencer() {
  tour = 0; pris = false;
  digitalWrite(REUSSI, LOW); digitalWrite(RATE, LOW);
}

// Un tour : le joueur choisit son entrée sans la montrer, puis la carte demande une sortie.
void jouer(int choix) {
  if (pris) recommencer();
  entree = choix;
  demande = esp_random() & 1;
  bool ok = connaitLeSecret || entree == demande;   // le secret ouvre la porte du fond
  tour++;
  pris = !ok;
  digitalWrite(REUSSI, ok); digitalWrite(RATE, !ok);
}

void dessinerGrotte() {
  ecran.drawCircle(103, 38, 22, SSD1306_WHITE);
  ecran.drawCircle(103, 38, 12, SSD1306_WHITE);
  ecran.fillRect(100, 48, 7, 14, SSD1306_BLACK);          // l'entrée, en bas
  ecran.drawFastVLine(103, 16, 11, SSD1306_WHITE);        // la porte secrète, en haut
  if (tour > 0) {
    ecran.fillCircle(entree ? 120 : 86, 38, 2, SSD1306_WHITE);
    ecran.setCursor(demande ? 114 : 86, 56);
    ecran.print(demande ? ">" : "<");
  }
}

void setup() {
  preparer();
}

void loop() {
  bool g = digitalRead(GAUCHE) == LOW, d = digitalRead(DROITE) == LOW;
  if (g || d) {
    for (int i = 0; i < 15; i++) {                        // 0,15 s pour appuyer sur les deux
      delay(10);
      g = g || digitalRead(GAUCHE) == LOW;
      d = d || digitalRead(DROITE) == LOW;
    }
    if (g && d) { connaitLeSecret = !connaitLeSecret; recommencer(); }
    else if (g || d) jouer(d ? 1 : 0);
    while (digitalRead(GAUCHE) == LOW || digitalRead(DROITE) == LOW) delay(10);
  }

  ecran.clearDisplay();
  ecrire(0, connaitLeSecret ? "Il CONNAIT le secret" : "Il TRICHE");
  ecrire(14, "tour %d", tour);
  if (tour > 0) {
    ecrire(24, "sors a %s", demande ? "droite" : "gauche");
    ecrire(34, pris ? "PRIS !" : "reussi");
  }
  double chance = pow(0.5, tour);
  ecrire(46, "tricher :");
  if (tour < 7) ecrire(56, "%.1f %%", 100 * chance);
  else ecrire(56, "1 sur %.0f", 1 / chance);
  dessinerGrotte();
  ecran.display();
}
''',
extrait=['// la carte demande une sortie au hasard','demande = esp_random() & 1;','// le secret ouvre la porte du fond','ok = connaitLeSecret || entree==demande...','// chance qu\'un tricheur passe n tours','double chance = pow(0.5, tour);'],
essai=[],
prog=('P(tricher n tours) = (1 ÷ 2)ⁿ','deux boutons = deux signaux 0 ou 1',''),
prog_t=[('Maths','P = ½ × ½ × … = (½)ⁿ','Épreuves indépendantes, suite géométrique','Première, terminale'),('Maths','réussi = connaît OU (entrée = demande)','Logique : ou, égalité','Seconde'),('Maths','log₂(1 000 000) ≈ 20 tours','Logarithme','Terminale'),('Physique','bouton appuyé = 0 V, relâché = 3,3 V','Résistance de rappel interne','Seconde')],
ess=('(½)²⁰ ≈ 1 ÷ 1 048 576','le vérificateur ne voit que la sortie',''),
ess_t=[('Maths','2²⁰ = 1 048 576','Puissances de 2','Quatrième'),('Maths','on peut fabriquer une fausse vidéo sans le secret','Simulateur : ce que l’on voit n’apprend rien','Master'),('Maths','n = p × q','Un exemple de secret : factorisation','Troisième, master'),('Physique','le message va plus vite que le trajet à pied','Causalité : l’entrée est choisie avant la demande','Terminale')])
P['essai']=[('appui','GAUCHE'),('photo','Le joueur connaît le mot de passe. La carte crie une sortie : il réussit toujours, même s’il est entré de l’autre côté.'),('appui','DROITE',4),('appui','GAUCHE',5),('photo','Dix tours réussis : un tricheur n’aurait qu’une chance sur 1 024 d’en faire autant.'),('tient','GAUCHE'),('tient','DROITE'),('pause',.5),('lache','GAUCHE'),('lache','DROITE'),('pause',.3),('appui','DROITE',1),('photo','Deux boutons ensemble : on change de rôle. Le tricheur n’a qu’une chance sur deux à chaque tour.'),('appui','DROITE',1),('photo','Encore un tour. Dès qu’il est pris, la LED rouge s’allume et l’on recommence.')]
