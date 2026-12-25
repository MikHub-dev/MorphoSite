#pragma once
#include "Arduino.h"
struct Servo{int p=0;int attach(int q,int=0,int=0){p=q;return 1;}void setPeriodHertz(int){}void write(int a){DOUT[p]=a;}};
