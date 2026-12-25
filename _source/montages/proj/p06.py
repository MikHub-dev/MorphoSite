P=dict(ch=6,slug='drone',titre='Construire le stabilisateur d’un drone',genre='réduit',
but=['Une nacelle : le servo compense l\'inclinaison mesurée, comme un drone se redresse.'],
quoi='Un vrai drone (moteurs, batterie lithium, hélices) est dangereux sans expérience et sa télécommande demande un autre matériel. Voici sa <b>partie la plus intéressante, sans risque</b> : la centrale de capteurs et la boucle qui redresse. Penchez la plaque : le bras du servo reste horizontal. L’écran affiche l’angle et le quaternion.',
comps=[('mpu',),('servo','SERVO','Servo'),('oled',)],
ino='''
Adafruit_MPU6050 centrale;
Servo servo;
float angle = 0;                 // roulis estimé, en degrés
unsigned long avant = 0;
const float CONFIANCE = 0.96;    // part du gyroscope : filtre le tremblement des moteurs
const float K = 1.0;             // gain de la correction : 1 = compensation exacte

void setup() {
  preparer();
  Wire1.begin(25, 26);           // SDA, SCL du capteur
  if (!centrale.begin(0x68, &Wire1)) {
    ecrire(0, "MPU6050 absent");
    ecran.display();
    while (true) delay(100);
  }
  centrale.setFilterBandwidth(MPU6050_BAND_21_HZ);
  servo.setPeriodHertz(50);
  servo.attach(SERVO, 500, 2400);
  avant = millis();
}

void loop() {
  sensors_event_t a, g, t;
  centrale.getEvent(&a, &g, &t);
  float dt = (millis() - avant) / 1000.0;
  avant = millis();

  // L'accéléromètre donne le bas, le gyroscope la vitesse de rotation.
  float parLePoids = degrees(atan2(a.acceleration.y, a.acceleration.z));
  float parLeGyro = angle + degrees(g.gyro.x) * dt;
  angle = CONFIANCE * parLeGyro + (1 - CONFIANCE) * parLePoids;

  float ecart = 0 - angle;                          // consigne : 0 degré
  int commande = constrain(lround(90 + K * ecart), 0, 180); // 90 = bras au centre
  servo.write(commande);

  float demi = radians(angle) / 2;                  // quaternion de la rotation autour de x
  ecran.clearDisplay();
  ecrire(0, "angle   %6.1f deg", angle);
  ecrire(10, "servo   %6d deg", commande);
  ecrire(20, "q=%.2f%+.2f i", cos(demi), sin(demi));
  float c = 30 * cos(radians(angle)), s = 14 * sin(radians(angle));
  ecran.drawLine(64 - c, 46 + s, 64 + c, 46 - s, SSD1306_WHITE);   // la plaque penche
  ecran.drawFastHLine(44, 45, 40, SSD1306_WHITE);                  // le bras reste horizontal
  ecran.display();
}
''',
extrait=['// le poids donne le bas (bruité)','float parLePoids = degrees(atan2(...','// le gyroscope donne la rotation','float parLeGyro = angle + ...','// on mélange les deux','angle = CONFIANCE * parLeGyro + ...','// correction = K x écart','float ecart = 0 - angle; // ...'],
essai=[('brut','incl 0 0'),('photo','Plaque à plat : angle 0°, servo au centre (90°).',3),('brut','incl 0 20'),('photo','Penchez la plaque de 20° : le servo passe à 70° et son bras reste horizontal.',5),('brut','incl 0 -30'),('photo','Dans l’autre sens, − 30° : le servo passe à 120°. Un drone fait pareil avec ses moteurs, des centaines de fois par seconde.',6)],
prog=('q = cos(θ/2) + sin(θ/2) i','correction = K × écart : boucle fermée',''),
prog_t=[('Maths','θ = atan2(aᵧ, a_z)','Trigonométrie, fonction réciproque','Troisième, supérieur'),('Maths','q = cos(θ/2) + sin(θ/2) i','Quaternion de longueur 1','Supérieur'),('Maths','θₙ₊₁ = 0,96 (θₙ + ω Δt) + 0,04 θ poids','Moyenne pondérée, suite récurrente (filtre complémentaire)','Première, supérieur'),('Physique','θ = ∫ ω dt','Vitesse angulaire, primitive','Terminale'),('Physique','correction = K × (consigne − mesure)','Boucle de régulation proportionnelle','Supérieur')],
ess=('servo = 90 − θ : fonction affine','P₁ + P₂ + P₃ + P₄ + Poids = 0 (vol stationnaire)','vrai drone : batterie lithium-ion'),
ess_t=[('Maths','servo = 90 − θ','Fonction affine de pente −1, symétrie','Troisième'),('Physique','Σ F = 0 ⟹ immobile en l’air','Première loi de Newton (principe d’inertie)','Seconde'),('Physique','F = K × écart : trop grand, ça oscille','Stabilité d’une boucle','Supérieur'),('Physique','signal = lent (inclinaison) + rapide (vibrations)','Filtrage, transformée de Fourier','Supérieur'),('Chimie','Li⁺ + e⁻ + accepteur → composé inséré','Oxydoréduction dans une batterie lithium-ion de drone (absente de ce montage)','Première, terminale')],
maison='À prévoir aussi : de l’adhésif double face pour fixer le module MPU6050 à plat sur la plaque.')
