// Drone, question 6 : lire l'inclinaison avec un MPU6050
#include <Wire.h>

const int MPU = 0x68;      // adresse du capteur sur le bus I2C
float angle = 0;           // inclinaison retenue, en degrés
unsigned long avant;

int16_t lire16() {         // deux octets forment un nombre de 16 bits
  int haut = Wire.read();
  int bas = Wire.read();
  return (int16_t)((haut << 8) | bas);
}

void setup() {
  Serial.begin(115200);
  Wire.begin(33, 32);      // SDA sur 33, SCL sur 32
  Wire.beginTransmission(MPU);
  Wire.write(0x6B);        // registre de veille
  Wire.write(0);           // 0 : le capteur se réveille
  Wire.endTransmission();
  avant = micros();
}

void loop() {
  Wire.beginTransmission(MPU);
  Wire.write(0x3B);        // premier registre de mesure
  Wire.endTransmission(false);
  Wire.requestFrom(MPU, 14);
  if (Wire.available() < 14) {
    Serial.println("Capteur introuvable");
    delay(500);
    return;
  }
  lire16();                               // accélération x, inutile ici
  float ay = lire16() / 16384.0;          // accélération y, en g
  float az = lire16() / 16384.0;          // accélération z, en g
  lire16();                               // température, inutile ici
  float gx = lire16() / 131.0;            // vitesse de rotation, en degrés/s
  lire16();
  lire16();

  unsigned long maintenant = micros();
  float dt = (maintenant - avant) / 1e6;  // durée depuis la dernière mesure
  avant = maintenant;

  float parPesanteur = atan2(ay, az) * 180 / PI;  // l'angle vu par le poids
  float parRotation = angle + gx * dt;            // l'angle vu par la rotation
  angle = 0.98 * parRotation + 0.02 * parPesanteur;

  Serial.print("inclinaison : ");
  Serial.print(angle, 1);
  Serial.println(" degres");
  delay(10);
}
