#pragma once
#include "Arduino.h"
struct TwoWire{bool begin(int,int,uint32_t=0){return true;}void setClock(long){}}; extern TwoWire Wire,Wire1;
