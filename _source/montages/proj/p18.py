P=dict(ch=18,slug='qr-code',titre='Construire un afficheur de QR codes taché',genre='réel',
but=['Fabrique un QR code, puis y pose une tache de plus en plus grande.'],
quoi='Celui-ci est <b>un vrai générateur de QR codes</b> : l’écran affiche un code que votre téléphone lit. Un bouton change le message, l’autre agrandit une tache. Plus le message est court, plus il reste de place pour le protéger. Vous cherchez vous-même à partir de quand le téléphone ne lit plus.',
comps=[('btn','MESSAGE','Message'),('btn','TACHE','Tache'),('oled',)],
inclure=['#include <qrcode.h>             // fourni avec les cartes « esp32 »'],
ino='''
const char *MESSAGES[] = {"MORPHOSITE", "TASSE ET DONUT", "LES MATHS PARTOUT", "MIKAEL PILOTE LE DRONE"};
int message = 0, tache = 0;                 // tache : côté de la tache, en carrés
int taille = 0, abimes = 0;
bool aRefaire = true;                       // on ne redessine que si un bouton a servi

// La place est fixe (21 x 21). La bibliothèque donne au code correcteur tout ce que
// le message laisse libre : plus le message est court, mieux il est protégé.
const char *niveau(int lettres) {
  return lettres <= 10 ? "H 30%" : lettres <= 16 ? "Q 25%" : lettres <= 20 ? "M 15%" : "L 7%";
}

// La tache part du coin en bas à droite, loin des trois grands carrés de repérage.
bool sousLaTache(int x, int y) {
  return x >= taille - tache && y >= taille - tache;
}

// Appelée par la bibliothèque quand le code est prêt.
void dessiner(esp_qrcode_handle_t code) {
  taille = esp_qrcode_get_size(code);
  abimes = 0;
  int bord = (64 - 2 * taille) / 2;
  ecran.fillRect(0, 0, 64, 64, SSD1306_WHITE);
  for (int y = 0; y < taille; y++)
    for (int x = 0; x < taille; x++) {
      bool noir = esp_qrcode_get_module(code, x, y);
      if (sousLaTache(x, y)) { noir = !noir; abimes++; }      // couleur inversée : carré faux
      if (noir) ecran.fillRect(bord + 2 * x, bord + 2 * y, 2, 2, SSD1306_BLACK);
    }
}

void setup() {
  preparer();
}

void loop() {
  if (appui(MESSAGE)) { message = (message + 1) % 4; aRefaire = true; }
  if (appui(TACHE))   { tache = (tache + 1) % 10; aRefaire = true; }
  if (!aRefaire) return;
  aRefaire = false;

  ecran.clearDisplay();
  esp_qrcode_config_t reglages = {};
  reglages.display_func = dessiner;
  reglages.max_qrcode_version = 1;           // le plus petit : 21 x 21 carrés
  reglages.qrcode_ecc_level = ESP_QRCODE_ECC_LOW;   // au moins L, plus si possible
  esp_qrcode_generate(&reglages, MESSAGES[message]);

  String texte = MESSAGES[message];
  for (int i = 0; i < (int)texte.length(); i++) {            // 10 lettres par ligne
    ecran.setCursor(68 + 6 * (i % 10), 1 + 9 * (i / 10));
    ecran.print(texte[i]);
  }
  ecran.setCursor(68, 32); ecran.print(niveau(texte.length()));
  ecran.setCursor(68, 42); ecran.printf("tache %dx%d", tache, tache);
  ecran.setCursor(68, 54); ecran.printf("%d faux", abimes);
  ecran.display();
}
''',
extrait=['// place fixe : 21 x 21 carrés','reglages.max_qrcode_version = 1; ...','esp_qrcode_generate(&reglages, ... );','// une tache carrée dans un coin','x >= taille - tache && y >= ...','// sous la tache, la couleur est fausse','noir = !noir; abimes++; ...'],
essai=[('photo','Un QR code propre et un message court : protection H. Approchez le téléphone, il lit « MORPHOSITE ».',1),('appui','TACHE',8),('photo','Tache de 8 sur 8 : 64 carrés sont faux. Un décodeur d’ordinateur a quand même relu le message sur cet écran simulé.',1),('appui','MESSAGE',3),('photo','Message long, même tache : il ne reste presque plus de place pour la protection (L). Cette fois, plus rien n’est lu.',1),('appui','TACHE',6),('photo','Avec une tache de 4 sur 4, le message long est relu. À vous de trouver la limite des deux autres messages.',1)],
prog=('décoder ∘ encoder = identité','contraste : pixel allumé ou éteint',''),
prog_t=[('Maths','n bits ⟷ 2ⁿ messages','Puissances de 2, logarithme en base 2','Première, terminale'),('Maths','message = polynôme ; redondance = reste de la division','Codes de Reed-Solomon, corps fini à 256 éléments','Master'),('Maths','décoder ∘ encoder = id','Injection, réciproque à gauche','Licence'),('Physique','clair ⟼ 0, sombre ⟼ 1','Contraste mesuré par l’appareil photo','Collège')],
ess=('21 × 21 = 441 carrés','taille de l’image ∝ 1 ÷ distance','encre noire : carbone C'),
ess_t=[('Maths','21 × 21 = 441 carrés','Aire d’un quadrillage','Collège'),('Maths','2 symboles de secours corrigent 1 symbole faux','Distance minimale d’un code','Master'),('Maths','H = −Σ pᵢ log₂ pᵢ','Entropie de Shannon : limite de la compression','Supérieur'),('Physique','taille image ÷ taille objet = d′ ÷ d','Grandissement, théorème de Thalès','Seconde'),('Chimie','noir de carbone (C) dans l’encre d’un code imprimé','Pigment qui absorbe la lumière','Collège')],
maison='Le téléphone doit pouvoir faire la mise au point de près : l’écran est petit. La lecture a été vérifiée sur l’écran simulé, pas avec un téléphone.')
