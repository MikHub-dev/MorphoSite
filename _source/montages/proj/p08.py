def nmea(c):
    k=0
    for x in c: k^=ord(x)
    return f'${c}*{k:02X}'
_G=lambda h,la,lo,n:[('brut','uart '+nmea(f'GPRMC,{h},A,{la},N,{lo},E,0.0,0.0,251226,,,A')),('brut','uart '+nmea(f'GPGGA,{h},{la},N,{lo},E,1,{n:02d},1.1,35.0,M,47.0,M,,'))]
P=dict(ch=8,slug='gps',titre='Construire un récepteur GPS',genre='réel',
but=['Affiche la position, la distance au point de départ, puis l\'erreur sans relativité.'],
quoi='Celui-ci est <b>un vrai récepteur GPS</b>. Le module écoute les satellites et résout l’équation à quatre inconnues ; la carte affiche la position, calcule la distance depuis le départ et montre l’erreur que l’on ferait en oubliant la relativité. Il faut être dehors ou près d’une fenêtre.',
comps=[('gps',),('btn','PAGE','Page'),('oled',)],
ino='''
TinyGPSPlus gps;
bool pageRelativite = false;
bool departConnu = false;
double latDepart, lonDepart;

const double C = 299792458.0;                  // vitesse de la lumière, en m/s
const double AVANCE_PAR_JOUR = 45.7e-6 - 7.2e-6;   // effet de la gravité moins effet de la vitesse

void setup() {
  preparer();
  Serial2.begin(9600, SERIAL_8N1, 26, 25);     // RX = 26 (relié à TXD), TX = 25
}

void pagePosition() {
  if (!gps.location.isValid()) {
    ecrire(0, "Recherche...");
    ecrire(14, "satellites : %d", (int)gps.satellites.value());
    ecrire(34, "Va dehors ou pres");
    ecrire(44, "d'une fenetre.");
    return;
  }
  double lat = gps.location.lat(), lon = gps.location.lng();
  if (!departConnu) { latDepart = lat; lonDepart = lon; departConnu = true; }
  ecrire(0, "lat %.5f", lat);
  ecrire(12, "lon %.5f", lon);
  ecrire(24, "satellites : %d", (int)gps.satellites.value());
  ecrire(40, "depuis le depart :");
  ecrire(52, "%.0f m", TinyGPSPlus::distanceBetween(latDepart, lonDepart, lat, lon));
}

void pageErreur() {
  double jours = millis() / 86400000.0;
  double metres = C * AVANCE_PAR_JOUR * jours;       // d = c x (delta t)
  ecrire(0, "Sans la relativite");
  ecrire(14, "allume : %lu s", millis() / 1000);
  ecrire(26, "erreur : %.1f m", metres);
  ecrire(42, "en un jour :");
  ecrire(54, "%.1f km", C * AVANCE_PAR_JOUR / 1000);
}

void loop() {
  while (Serial2.available()) gps.encode(Serial2.read());
  if (appui(PAGE)) pageRelativite = !pageRelativite;
  ecran.clearDisplay();
  if (pageRelativite) pageErreur(); else pagePosition();
  ecran.display();
}
''',
extrait=['// lire les satellites','gps.encode(Serial2.read()); // ...','// 45,7 us gagnées, 7,2 us perdues par jour','AVANCE_PAR_JOUR = 45.7e-6 - 7.2e-6 ...','// distance = c x durée','double metres = C * AVANCE_PAR_JOUR * jours; // d = c x (delta t)'][:5]+['metres = C * AVANCE_PAR_JOUR * jours ...'],
essai=[('photo','À l’allumage, le module cherche les satellites. Dehors, comptez de quelques dizaines de secondes à quelques minutes.')]+_G('101500.00','4851.5040','00217.6700',8)+[('photo','Huit satellites : la position s’affiche (exemple : la tour Eiffel).')]+_G('101700.00','4851.5700','00217.7600',9)+[('photo','Après une courte marche : 164 m depuis le départ, calculée sur la sphère terrestre.'),('pause',54),('appui','PAGE'),('photo','Bouton « Page » : l’erreur d’un GPS sans relativité. Elle grandit de 13 cm par seconde, soit 11,5 km par jour.')],
prog=('4 inconnues (x, y, z, décalage) ⟹ 4 satellites','d = c × Δt ; 1 µs ⟺ 300 m',''),
prog_t=[('Maths','(x − a)² + (y − b)² + (z − c)² = r²','Équation de la sphère','Terminale'),('Maths','4 équations, 4 inconnues','Système : x, y, z et le décalage d’horloge','Supérieur'),('Physique','d = c × Δt = 3 × 10⁸ × 0,067 ≈ 20 200 km','Vitesse, durée, distance','Seconde'),('Physique','γ = 1 ÷ √(1 − v²/c²)','Relativité restreinte : − 7,2 µs par jour','Terminale, supérieur'),('Physique','+ 45,7 µs par jour en altitude','Relativité générale','Supérieur')],
ess=('d = 2R × arcsin(√…) : distance sur une sphère','c × 38,5 µs ≈ 11,5 km par jour','horloges atomiques : césium, rubidium'),
ess_t=[('Maths','2 sphères ∩ = cercle ; 3 sphères ∩ = 2 points','Intersections dans l’espace','Terminale'),('Maths','distance sur la sphère, rayon 6 372 km','Trigonométrie sphérique','Supérieur'),('Physique','3 × 10⁸ × 38,5 × 10⁻⁶ ≈ 11 500 m par jour','Propagation d’une erreur d’horloge','Seconde'),('Physique','s² = c²t² − x² − y² − z²','Intervalle d’espace-temps, transformation de Lorentz','Supérieur'),('Chimie','atomes de rubidium ou de césium','Transition électronique très stable : horloge des satellites','Supérieur')],
maison='Vérifiez l’embout du câble de votre module : s’il n’a pas de broches mâles, il faut un petit connecteur ou un peu de soudure. Fiez-vous aux noms VCC, GND, TXD et RXD, pas aux couleurs des fils.')
