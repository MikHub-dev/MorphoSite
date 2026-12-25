#pragma once
#include "Adafruit_GFX.h"
#include "Wire.h"
#define SSD1306_WHITE 1
#define SSD1306_BLACK 0
#define SSD1306_INVERSE 2
#define SSD1306_SWITCHCAPVCC 2
extern uint8_t VU[64][128];
class Adafruit_SSD1306:public Adafruit_GFX{uint8_t b[64][128]={};public:Adafruit_SSD1306(int w,int h,TwoWire*,int):Adafruit_GFX(w,h){}
 bool begin(int,int){return true;}void clearDisplay(){memset(b,0,sizeof b);}void display(){memcpy(VU,b,sizeof b);avance(23000);}
 void drawPixel(int16_t x,int16_t y,uint16_t c)override{if(x<0||y<0||x>127||y>63)return;if(c==2)b[y][x]^=1;else b[y][x]=c;}};
