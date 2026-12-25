#!/bin/sh
# Prépare les objets communs du simulateur. ARDUINO_LIBS : dossier des bibliothèques Arduino.
set -e
cd "$(dirname "$0")"
L="${ARDUINO_LIBS:-$HOME/Arduino/libraries}"
G=$(find "$L" -name Adafruit_GFX.cpp | head -1); P=$(find "$L" -name 'TinyGPS++.cpp' -o -name 'TinyGPSPlus.cpp' | head -1)
O="-O1 -w -DARDUINO=10819 -I. -I$(dirname "$G")"
g++ -std=c++17 $O -c main.cpp -o main.o
g++ -std=c++17 $O -c "$G" -o gfx.o
g++ -std=c++17 $O -I"$(dirname "$P")" -c "$P" -o gps.o
gcc $O -c qrgen.c -o qrgen.o
