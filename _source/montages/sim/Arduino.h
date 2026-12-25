// Banc d'essai sur ordinateur : remplace la carte par une horloge et des entrées simulées.
#pragma once
#include <cstdint>
#include <cstdio>
#include <cstdarg>
#include <cstring>
#include <cstdlib>
#include <cmath>
#include <string>
#include <vector>
#include <algorithm>
#define ARDUINO 10800
#define PROGMEM
#define pgm_read_byte(a) (*(const unsigned char*)(a))
#define pgm_read_word(a) (*(const unsigned short*)(a))
#define pgm_read_dword(a) (*(const unsigned long*)(a))
#define F(x) (x)
#define HIGH 1
#define LOW 0
#define INPUT 1
#define OUTPUT 3
#define INPUT_PULLUP 5
#define PI 3.1415926535897932384626433832795
#define TWO_PI 6.283185307179586
#define radians(d) ((d)*PI/180.0)
#define degrees(r) ((r)*180.0/PI)
#define sq(x) ((x)*(x))
#define IRAM_ATTR
#define SERIAL_8N1 0
typedef bool boolean; typedef uint8_t byte;
using std::min; using std::max; using std::isnan;
#define constrain(a,l,h) ((a)<(l)?(l):((a)>(h)?(h):(a)))
class String:public std::string{public:String&operator+=(int v){append(std::to_string(v));return *this;}String&operator+=(const char*c){append(c);return *this;}String&operator+=(const String&c){append(c);return *this;}String&operator+=(char c){push_back(c);return *this;}String substring(unsigned a)const{return String(this->substr(a).c_str());}String(){}String(const char*s):std::string(s){}String(const std::string&s):std::string(s){}String(int v):std::string(std::to_string(v)){}String(char c):std::string(1,c){}
 String(double v,int d){char b[40];snprintf(b,40,"%.*f",d,v);assign(b);}};
class __FlashStringHelper;
class Print{public:virtual size_t write(uint8_t)=0;virtual size_t write(const uint8_t*b,size_t n){for(size_t i=0;i<n;i++)write(b[i]);return n;}
 size_t print(const char*s){while(*s)write((uint8_t)*s++);return 0;}size_t print(const String&s){return print(s.c_str());}size_t print(char c){return write((uint8_t)c);}
 size_t print(int v){return print(std::to_string(v).c_str());}size_t print(long v){return print(std::to_string(v).c_str());}size_t print(unsigned v){return print(std::to_string(v).c_str());}size_t print(unsigned long v){return print(std::to_string(v).c_str());}
 size_t print(double v,int d=2){char b[40];snprintf(b,40,"%.*f",d,v);return print(b);}
 template<class T>size_t println(T v){print(v);return write('\n');}size_t println(){return write('\n');}
 size_t printf(const char*f,...){char b[400];va_list a;va_start(a,f);vsnprintf(b,400,f,a);va_end(a);return print(b);}};
extern unsigned long T_US; void avance(unsigned long us);
inline unsigned long micros(){avance(1);return T_US;} inline unsigned long millis(){avance(1);return T_US/1000;}
inline void delay(unsigned long ms){avance(ms*1000);} inline void delayMicroseconds(unsigned us){avance(us);} inline void yield(){}
extern int DIN[50],DOUT[50]; extern double AIN[50]; extern bool SIM_S[50];
inline void pinMode(int p,int m){if(m==OUTPUT)SIM_S[p]=true;}
inline int digitalRead(int p){avance(5);return DIN[p];}
inline void digitalWrite(int p,int v){DOUT[p]=v?255:0;} inline void analogWrite(int p,int v){DOUT[p]=v;}
double volts(int p);
inline int analogRead(int p){avance(20);return constrain((int)lround(volts(p)/3.3*4095),0,4095);}
inline uint32_t analogReadMilliVolts(int p){avance(20);return constrain((int)lround(volts(p)*1000),0,3300);}
uint32_t alea(); inline uint32_t esp_random(){return alea();}
inline long random(long n){return n>0?alea()%n:0;} inline long random(long a,long b){return a+random(b-a);} inline void randomSeed(unsigned long){}
inline long map(long x,long a,long b,long c,long d){return (x-a)*(d-c)/(b-a)+c;}
struct SerialSim:Print{void begin(long,int=0,int=0,int=0){}size_t write(uint8_t)override{return 1;}int available();int read();};
extern SerialSim Serial,Serial2;
