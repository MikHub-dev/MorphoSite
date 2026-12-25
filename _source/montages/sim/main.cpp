#include "Arduino.h"
#include "Wire.h"
#include <Adafruit_MPU6050.h>
unsigned long T_US=0;int DIN[50],DOUT[50];double AIN[50];bool SIM_S[50];uint8_t VU[64][128];SerialSim Serial,Serial2;TwoWire Wire,Wire1;
static uint32_t G=2463534242u;uint32_t alea(){G^=G<<13;G^=G>>17;G^=G<<5;return G;}
struct Ev{double t;std::string c;int p;double v;std::string s;};static std::vector<Ev> E_;static size_t ie=0;double INCL=0;static double sonF[4],sonA[4];static double LUMI=-1;static std::string uart;static size_t iu=0;
double volts(int p){if(p==34&&sonF[0]>0){double s=1.65;for(int i=0;i<4;i++)s+=sonA[i]*sin(2*PI*sonF[i]*T_US*1e-6);return s;}if(p==34&&LUMI>=0)return .1+(DOUT[33]?LUMI:0);return AIN[p];}
bool Adafruit_MPU6050::getEvent(sensors_event_t*a,sensors_event_t*g,sensors_event_t*t){double r=INCL*PI/180;a->acceleration={0,(float)(9.81*sin(r)),(float)(9.81*cos(r))};g->gyro={0,0,0};t->temperature=25;avance(1000);return true;}
int SerialSim::available(){return this==&Serial2?(int)(uart.size()-iu):0;} int SerialSim::read(){return iu<uart.size()?(unsigned char)uart[iu++]:-1;}
static void sortie(){printf("S %lu",T_US/1000);for(int i=0;i<50;i++)if(SIM_S[i]||DOUT[i])printf(" %d=%d",i,DOUT[i]);printf("\n");for(int y=0;y<64;y++){for(int x=0;x<128;x++)putchar(VU[y][x]?'1':'0');putchar('\n');}}
void avance(unsigned long us){unsigned long fin=T_US+us;while(ie<E_.size()&&E_[ie].t*1e6<=fin){Ev&e=E_[ie++];if(e.t*1e6>T_US)T_US=(unsigned long)(e.t*1e6);
 if(e.c=="d")DIN[e.p]=(int)e.v;else if(e.c=="a")AIN[e.p]=e.v;else if(e.c=="lum")LUMI=e.v;else if(e.c=="incl")INCL=e.v;else if(e.c=="sonf")sonF[e.p]=e.v;else if(e.c=="sona")sonA[e.p]=e.v;else if(e.c=="uart"){uart+=e.s;uart+="\r\n";}else if(e.c=="photo")sortie();else if(e.c=="fin"){fflush(stdout);_Exit(0);}}
 if(fin>T_US)T_US=fin;}
void setup();void loop();
int main(){for(int&i:DIN)i=1;char l[400];while(fgets(l,400,stdin)){Ev e;char c[20];int n=0;e.p=0;e.v=0;if(sscanf(l,"%lf %19s %n",&e.t,c,&n)<2)continue;e.c=c;if(e.c=="uart"){e.s=l+n;while(e.s.size()&&(e.s.back()=='\n'||e.s.back()=='\r'))e.s.pop_back();}else sscanf(l+n,"%d %lf",&e.p,&e.v);E_.push_back(e);}
 std::stable_sort(E_.begin(),E_.end(),[](const Ev&a,const Ev&b){return a.t<b.t;});avance(1);setup();for(;;){loop();avance(50);}}
