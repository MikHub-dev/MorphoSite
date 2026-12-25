/*
  Construire le stabilisateur d’un drone (MorphoSite, projet 6)
  Une nacelle : le servo compense l'inclinaison mesurée, comme un drone se redresse.

  Branchements :
    3V3 -> ligne +    GND -> ligne -
    MPU6050 : VCC -> ligne +, GND -> ligne -, SCL -> 26, SDA -> 25
    servo : marron -> ligne -, rouge -> 5V, orange -> 13
    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27

  À installer dans Arduino IDE : cartes « esp32 » 4.0.0 ou plus, Adafruit SSD1306, Adafruit GFX, Adafruit MPU6050, ESP32Servo.
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <Adafruit_MPU6050.h>
#include <ESP32Servo.h>

const int SERVO = 13;

Adafruit_SSD1306 ecran(128, 64, &Wire, -1);

// Écrit une ligne de texte (21 caractères au plus) à la hauteur y.
void ecrire(int y, const char *modele, ...) {
  char texte[40];
  va_list valeurs;
  va_start(valeurs, modele);
  vsnprintf(texte, sizeof(texte), modele, valeurs);
  va_end(valeurs);
  ecran.setCursor(0, y);
  ecran.print(texte);
}

void preparer() {
  Serial.begin(115200);
  Wire.begin(27, 14);                       // SDA, SCL
  ecran.begin(SSD1306_SWITCHCAPVCC, 0x3C);
  ecran.setTextColor(SSD1306_WHITE);
  ecran.setTextWrap(false);
}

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
