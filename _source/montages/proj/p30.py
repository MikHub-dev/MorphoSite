P=dict(ch=30,slug='ecrire-par-la-pensee',titre='Construire une machine à écrire sans clavier',genre='maquette',
but=['Des ombres de la main sur un capteur deviennent des lettres (code Morse).'],
quoi='Lire le cerveau demande un implant et une équipe médicale. Cette <b>maquette ne lit aucune pensée</b> : elle garde la chaîne « impulsions, puis motif, puis lettre ». Votre main fait de l’ombre au-dessus du capteur, courte ou longue, et la carte reconnaît la lettre.',
comps=[('ldr','LUMIERE','Lumière'),('btn','EFFACER','Effacer'),('led','IMPULSION','Impulsion','jaune'),('oled',)],
ino='''
const char *MORSE[] = {".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---",
  "-.-", ".-..", "--", "-.", "---", ".--.", "--.-", ".-.", "...", "-", "..-", "...-",
  ".--", "-..-", "-.--", "--.."};                        // de A à Z
const unsigned long LONG_MS = 400;     // au-delà, l'ombre est un trait
const unsigned long LETTRE_MS = 1000;  // après cette pause, la lettre est finie
float ambiance = -1;                   // lumière habituelle, suivie lentement
bool ombre = false;
unsigned long depuis = 0;
String motif = "", texte = "";
int trace[128];

char reconnaitre(const String &m) {
  for (int i = 0; i < 26; i++)
    if (m == MORSE[i]) return 'A' + i;
  return '?';
}

void setup() {
  preparer();
}

void loop() {
  float lumiere = 0;
  for (int i = 0; i < 16; i++) lumiere += analogRead(LUMIERE) / 16.0;   // moyenne : moins de bruit
  if (ambiance < 0) ambiance = lumiere;
  if (!ombre) ambiance = 0.98 * ambiance + 0.02 * lumiere;

  // Deux seuils différents pour ne pas hésiter.
  bool nouvelle = ombre ? lumiere < 0.85 * ambiance : lumiere < 0.70 * ambiance;
  unsigned long duree = millis() - depuis;
  if (nouvelle != ombre) {
    if (ombre && duree > 40) motif += duree > LONG_MS ? "-" : ".";      // fin d'une ombre
    ombre = nouvelle;
    depuis = millis();
  } else if (!ombre && motif.length() > 0 && duree > LETTRE_MS) {
    texte += reconnaitre(motif);
    motif = "";
    if (texte.length() > 10) texte = texte.substring(1);
  }
  if (appui(EFFACER)) { texte = ""; motif = ""; }
  digitalWrite(IMPULSION, ombre);

  for (int i = 1; i < 128; i++) trace[i - 1] = trace[i];
  trace[127] = constrain(30 - 18 * lumiere / max(ambiance, 1.0f), 8, 30);
  ecran.clearDisplay();
  ecrire(0, "motif : %s", motif.c_str());
  for (int i = 1; i < 128; i++) ecran.drawLine(i - 1, trace[i - 1], i, trace[i], SSD1306_WHITE);
  ecran.setTextSize(2);
  ecrire(42, "%s", texte.c_str());
  ecran.setTextSize(1);
  ecran.display();
}
''',
extrait=['// ombre courte : point ; longue : trait','motif += duree > LONG_MS ? "-" : "."; ...','// après une seconde sans ombre','texte += reconnaitre(motif);','// comparer aux 26 modèles','if (m == MORSE[i]) return \'A\' + i;'],
essai=[('regle','LUMIERE',2.0),('pause',4),('photo','La courbe suit la lumière du capteur. Rien ne s’écrit tant qu’il n’y a pas d’ombre.',1)]+[('brut','a 34 0.8'),('pause',.7),('brut','a 34 2.0'),('pause',.3)]*2+[('photo','Deux ombres longues, deux traits. La lettre n’est pas encore finie.',.05),('pause',1.6)]+[('brut','a 34 0.8'),('pause',.2),('brut','a 34 2.0'),('pause',.3),('brut','a 34 0.8'),('pause',.7),('brut','a 34 2.0'),('pause',1.8)]+[('photo','Pause d’une seconde : la carte reconnaît « M », puis « A » avec point, trait.',.1)]+[('brut','a 34 0.8'),('pause',.2),('brut','a 34 2.0'),('pause',.3),('brut','a 34 0.8'),('pause',.7),('brut','a 34 2.0'),('pause',.3),('brut','a 34 0.8'),('pause',.2),('brut','a 34 2.0'),('pause',1.8)]+[('brut','a 34 0.8'),('pause',.7),('brut','a 34 2.0'),('pause',.3),('brut','a 34 0.8'),('pause',.2),('brut','a 34 2.0'),('pause',.3)]*1+[('brut','a 34 0.8'),('pause',.7),('brut','a 34 2.0'),('pause',.3),('brut','a 34 0.8'),('pause',.2),('brut','a 34 2.0'),('pause',1.8),('photo','Quelques ombres de plus : MARC est écrit, sans clavier. Un vrai décodeur fait pareil avec des neurones et un réseau entraîné.',.1)],
prog=('motif ⟼ lettre : application','durée d’une ombre = information',''),
prog_t=[('Maths','motif ⟼ lettre','Application injective : deux lettres, deux motifs','Licence'),('Maths','moyenne de 16 mesures : bruit ÷ 4','Écart-type d’une moyenne (÷ √16)','Terminale'),('Maths','A ← 0,98 A + 0,02 L','Suite récurrente, moyenne mobile exponentielle','Première'),('Physique','ombre si L < 0,70 A ; fin si L > 0,85 A','Hystérésis à deux seuils','Supérieur')],
ess=('6 lettres par minute = 1 mot environ','neurone : impulsion ≈ 0,1 V, 1 ms','Na⁺ entre, K⁺ sort : potentiel d’action'),
ess_t=[('Maths','vitesse = nombre de lettres ÷ durée','Débit, proportionnalité','Collège'),('Maths','σ(w·x + b)','Neurone artificiel : analogie, pas copie','Supérieur'),('Physique','−70 mV ⟶ +30 mV : amplitude 0,1 V','Tension électrique, signal','Quatrième, seconde'),('Physique','garder les bonnes fréquences','Filtrage, analyse de Fourier','Supérieur'),('Chimie','Na⁺ entre, K⁺ sort','Ions, potentiel d’action','Troisième, spécialité SVT')])
