P=dict(ch=13,slug='thermostat',titre='Construire un thermostat',genre='réduit',
but=['Régulation tout ou rien avec un écart de 0,5 degré autour de la consigne.'],
quoi='C’est <b>un vrai thermostat, sans le chauffage</b> : le capteur mesure, le potentiomètre règle la consigne, la LED rouge s’allume quand le chauffage devrait marcher. Ne le reliez jamais à un vrai radiateur ni au secteur : ce serait dangereux. Vos doigts sur le capteur font office de chauffage.',
comps=[('tmp','CAPTEUR','TMP36'),('pot','CONSIGNE','Consigne'),('led','CHAUFFAGE','Chauffage','rouge'),('oled',)],
ino='''
const float ECART = 0.5;             // tout ou rien, à 0,5 degré près
const float K = 0.05, T_MAX = 25;    // la pièce de la page : k par minute, équilibre à 25 °C
bool chauffe = false;
float lisse = -100;                  // température lissée

float lireTemperature() {
  long somme = 0;
  for (int i = 0; i < 64; i++) somme += analogReadMilliVolts(CAPTEUR);
  return somme / 64.0 / 10.0 - 50;
}

// Durée pour passer de t à la consigne c : T(t) = 25 - (25 - t0) e^(-k t)
float minutesPour(float t, float c) {
  return log((T_MAX - t) / (T_MAX - c)) / K;
}

void setup() {
  preparer();
}

void loop() {
  float t = lireTemperature();
  lisse = lisse < -50 ? t : 0.8 * lisse + 0.2 * t;
  float consigne = 15 + round(20.0 * analogRead(CONSIGNE) / 4095) / 2;   // de 15 à 25 par demi-degré

  if (lisse < consigne - ECART) chauffe = true;
  if (lisse > consigne + ECART) chauffe = false;
  digitalWrite(CHAUFFAGE, chauffe);

  ecran.clearDisplay();
  ecrire(0, "mesure   %5.1f C", lisse);
  ecrire(10, "consigne %5.1f C", consigne);
  ecrire(20, "ecart    %+5.1f C", consigne - lisse);
  ecrire(34, chauffe ? "CHAUFFAGE ALLUME" : "chauffage eteint");
  if (chauffe && lisse < consigne && consigne < T_MAX)
    ecrire(46, "atteint en %.1f min", minutesPour(lisse, consigne));
  int x = constrain((lisse - 15) * 12.7, 0, 127), xc = constrain((consigne - 15) * 12.7, 0, 127);
  ecran.fillRect(0, 58, x, 5, SSD1306_WHITE);
  ecran.drawFastVLine(xc, 55, 9, SSD1306_WHITE);
  ecran.display();
  delay(50);
}
''',
extrait=['// la boucle : mesurer, comparer, agir','if (lisse < consigne - ECART) chauffe = ...','if (lisse > consigne + ECART) chauffe = ...','digitalWrite(CHAUFFAGE, chauffe);','// durée prévue : logarithme népérien','log((T_MAX - t) / (T_MAX - c)) / K ...'],
essai=[('regle','CAPTEUR',.65),('regle','CONSIGNE',1.65),('photo','Pièce à 15 °C, consigne 20 °C : la LED s’allume. Temps prévu : 13,9 minutes, comme sur la page.',4),('regle','CAPTEUR',.702),('photo','À 20,2 °C, le chauffage reste allumé : il ne s’éteint qu’au-dessus de 20,5 °C.',4),('regle','CAPTEUR',.71),('photo','À 21 °C : la LED s’éteint. Posez deux doigts sur le capteur pour le vérifier.',4),('regle','CAPTEUR',.698),('photo','À 19,8 °C, elle reste éteinte : elle attend 19,5 °C. Cet écart évite de clignoter sans arrêt.',4)],
prog=('T(t) = 25 − 10 e^(−0,05 t)','écart = consigne − mesure : rétroaction',''),
prog_t=[('Maths','T′ + k T = k Tf','Équation différentielle linéaire du premier ordre','Terminale'),('Maths','t = ln((25 − T₀) ÷ (25 − c)) ÷ k','Logarithme népérien, réciproque de l’exponentielle','Terminale'),('Maths','L{f′} = s F(s) − f(0)','Transformée de Laplace : dériver devient multiplier','Supérieur'),('Physique','écart = consigne − mesure','Boucle de rétroaction, hystérésis','Supérieur')],
ess=('t = ln 2 ÷ 0,05 ≈ 13,9 min','perte ∝ T pièce − T dehors (Newton)','chaudière à gaz : CH₄ + 2 O₂ → CO₂ + 2 H₂O'),
ess_t=[('Maths','e^(−0,05 t) = 0,5 ⟹ t = ln 2 ÷ 0,05 ≈ 13,9 min','Équation avec une exponentielle','Terminale'),('Maths','allumé si T < 19,5 ; éteint si T > 20,5','Intervalles, inéquations','Seconde'),('Physique','flux = h × S × (T − T dehors)','Loi de Newton','Terminale'),('Physique','E = P × t','Énergie de chauffage','Troisième'),('Chimie','CH₄ + 2 O₂ → CO₂ + 2 H₂O','Combustion du méthane dans une chaudière à gaz','Quatrième, seconde')])
