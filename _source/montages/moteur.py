#!/usr/bin/env python3
"""Moteur commun des montages MorphoSite (projets 2 à 32).
Une fiche (proj/pXX.py) décrit les composants ; le moteur choisit les trous et les fils, contrôle le câblage,
écrit l'en-tête du programme, joue le programme sur un banc d'essai et dessine le montage animé."""
import html, subprocess, os, re, math
import dessins as d
from dessins import txt, cx, ROW, P, appear, anim, ring, breadboard, esp32, tmp36, condo, fiche_usb
ICI=os.path.dirname(os.path.abspath(__file__)); HOME=os.path.expanduser('~')
PX,PW=960,400; ECH=.78; OX,OY=40,152           # panneau, échelle et origine de l'établi
ESP={'3V3':12,'34':16,'35':17,'32':18,'33':19,'25':20,'26':21,'27':22,'14':23,'GND':25,'13':26,'5V':30}
R=('#e23b43','#9d1f26'); N=('#33363d','#0b0c0e'); J=('#f3c021','#a97e00'); V=('#2fa866','#1b6b40'); B=('#3b82e0','#1f4f94'); O=('#f0883a','#a5551a'); VI=('#9b6be0','#5f3aa0'); BL=('#e9ebee','#9aa0a8')
SIG=[J,V,B,O,VI,BL]; NOMC={R:'rouge',N:'noir',J:'jaune',V:'vert',B:'bleu',O:'orange',VI:'violet',BL:'blanc'}
LED={'rouge':('#ff3b30','#7a1a16',2.0,630),'verte':('#35d06a','#14592c',2.1,565),'jaune':('#ffc92e','#7a5b08',2.1,590)}
PIECES={ # nom ; image : photo, illustration ou dessin
'esp':('Carte ESP32 à 38 broches (NodeMCU-32S ou DevKitC)','photo'),'plaque':('Plaque de montage 400 points','illustration'),'mm':('Câbles de connexion mâle-mâle','illustration'),'mf':('Câbles de connexion mâle-femelle','illustration'),'usb':('Câble USB vers micro-USB (données)','illustration'),
'oled':('Écran OLED 0,96" I2C, 128 × 64 (SSD1306)','photo'),'btn':('Bouton-poussoir à 4 broches','illustration'),'pot':('Potentiomètre ajustable 10 kΩ, 3 broches en ligne','dessin'),'rouge':('LED rouge 5 mm','illustration'),'verte':('LED verte 5 mm','illustration'),'jaune':('LED jaune 5 mm','illustration'),
'r330':('Résistance 330 Ω (orange, orange, marron)','illustration'),'r10k':('Résistance 10 kΩ (marron, noir, orange)','illustration'),'ldr':('Photorésistance (LDR) 5 mm','illustration'),'tmp':('Capteur de température TMP36','illustration'),'c100':('Condensateur céramique 100 nF (« 104 »)','dessin'),
'mpu':('Module MPU6050 (accéléromètre et gyroscope)','photo'),'gps':('Module GPS série (UART, 9 600 bauds)','photo'),'mic':('Micro amplifié MAX4466','photo'),'servo':('Servomoteur 9 g (SG90 ou FS90)','illustration')}
import base64
def image64(k): return 'data:image/jpeg;base64,'+base64.b64encode(open(f'{ICI}/img/{k}.jpg','rb').read()).decode()
# ---------- dessins des nouveaux composants (origine : premier trou) ----------
def pattes(xs,y1): return ''.join(f'<path d="M{x},0 V{y1}" stroke="#b4b8be" stroke-width="3.4" stroke-linecap="round"/>' for x in xs)
def btn(lettre=''):
    """À cheval sur la rainure : trous (0,0)=e et (0,-3P)=f, colonnes 0 et 2."""
    o=''.join(f'<path d="M{x*2*P},{y} v{-10 if y==0 else 10}" stroke="#b4b8be" stroke-width="4" stroke-linecap="round"/>' for x in(0,1) for y in(0,-3*P))
    o+=f'<rect x="-6" y="{-3*P+6}" width="{2*P+12}" height="{3*P-12}" rx="4" fill="#c9cdd2" stroke="#7d828a"/><rect x="-2" y="{-3*P+10}" width="{2*P+4}" height="{3*P-20}" rx="3" fill="#24262b"/><circle cx="{P}" cy="{-1.5*P}" r="15" fill="#3b3f47" stroke="#0c0d0f"/><circle cx="{P-4}" cy="{-1.5*P-4}" r="5" fill="#6a6f79" opacity=".6"/>'
    return o+(txt(P,-1.5*P+5,lettre,14,'#fff',700,'middle') if lettre else '')
def led(col):
    c,k,_,_=LED[col]
    return (f'<path d="M0,0 V-20 L4,-26 M{P},0 V-26" fill="none" stroke="#b4b8be" stroke-width="3.2" stroke-linecap="round"/><rect x="-6" y="-34" width="{P+12}" height="9" rx="2" fill="{c}" stroke="{k}"/>'
            f'<path d="M-3,-34 V-56 A15,15 0 0 1 {P+3},-56 V-34Z" fill="{c}" fill-opacity=".85" stroke="{k}" stroke-width="1.3"/><path d="M3,-38 V-54 A9,9 0 0 1 9,-62" stroke="#fff" stroke-opacity=".75" stroke-width="3" fill="none"/>')
def resist(L,bandes):
    """Verticale, du trou (0,0) vers le bas sur L."""
    m=L/2; b=''.join(f'<rect x="-8" y="{m-20+i*10}" width="16" height="5" fill="{c}"/>' for i,c in enumerate(bandes))
    return f'<path d="M0,0 V{L}" stroke="#b4b8be" stroke-width="3.2" stroke-linecap="round"/><rect x="-8" y="{m-28}" width="16" height="56" rx="7" fill="#e3c48f" stroke="#a5854c"/>{b}'
R330=('#e8862a','#e8862a','#6b3f1d','#c9a227'); R10K=('#6b3f1d','#1d1f24','#e8862a','#c9a227')
def pot():
    return pattes((0,P,2*P),-14)+f'<rect x="-22" y="-62" width="{2*P+44}" height="50" rx="3" fill="#2f6fd0" stroke="#173f7d"/><circle cx="{P*2+4}" cy="-46" r="10" fill="#d9b24c" stroke="#8a6a1c"/><path d="M{P*2-3},-46 H{P*2+11}" stroke="#5c4510" stroke-width="3"/>'+txt(P-14,-36,'10 kΩ',13,'#fff',700,'middle')+txt(P,-20,'103',10,'#cfe0fb',400,'middle')
def ldr():
    return (f'<path d="M0,0 V-22 L{P-8},-34 M{2*P},0 V-22 L{P+8},-34" fill="none" stroke="#b4b8be" stroke-width="3.2" stroke-linecap="round"/><circle cx="{P}" cy="-50" r="22" fill="#e9d9b8" stroke="#a5854c" stroke-width="2"/>'
            f'<path d="M{P-14},-60 H{P+14} V-54 H{P-14} V-48 H{P+14} V-42 H{P-14}" fill="none" stroke="#c4512d" stroke-width="3"/>')
def module(w,h,col,titre,broches,dessin='',bord='#0c0d0f'):
    """Module déporté, broches en haut. Origine : coin haut gauche."""
    x0=(w-(len(broches)-1)*P)/2
    o=f'<rect x="4" y="6" width="{w}" height="{h}" rx="7" fill="#000" opacity=".18"/><rect width="{w}" height="{h}" rx="6" fill="{col}" stroke="{bord}"/>'
    for i,b in enumerate(broches): o+=f'<circle cx="{x0+i*P}" cy="13" r="6" fill="#d9b24c"/><circle cx="{x0+i*P}" cy="13" r="2.8" fill="#7a5c14"/>'+txt(x0+i*P,33,b,10,'#fff',700,'middle')
    return o+dessin+(txt(w/2,h-9,titre,11,'#fff',700,'middle') if titre else '')
def m_oled(): return module(196,196,'#1c3f8f','OLED 0,96" I2C',['GND','VCC','SCL','SDA'],'<rect x="10" y="42" width="176" height="128" rx="3" fill="#0a0c10" stroke="#3b4660"/>')
def m_mpu(): return module(180,120,'#2456b8','MPU6050',['VCC','GND','SCL','SDA'],'<rect x="68" y="52" width="40" height="40" rx="2" fill="#17181c" stroke="#8d9096"/><circle cx="76" cy="60" r="2.5" fill="#ddd"/><path d="M130,86 h28 m-6,-5 l6,5 l-6,5 M130,86 v-28 m-5,6 l5,-6 l5,6" stroke="#fff" stroke-width="2" fill="none"/>')
def m_gps(): return module(180,160,'#1f7a4d','Module GPS',['VCC','GND','TXD','RXD'],'<rect x="38" y="44" width="104" height="92" rx="4" fill="#cdbb98" stroke="#8a7748"/><rect x="56" y="58" width="68" height="64" fill="#dfe2e5" stroke="#9aa0a8"/><circle cx="96" cy="86" r="4" fill="#7d828a"/>')
def m_mic(): return module(130,140,'#2b2e35','Micro MAX4466',['OUT','GND','VCC'],'<circle cx="65" cy="82" r="30" fill="#c5c9ce" stroke="#7d828a" stroke-width="2"/><circle cx="65" cy="82" r="22" fill="#24262b"/>'+''.join(f'<circle cx="{65+10*math.cos(a)}" cy="{82+10*math.sin(a)}" r="2.6" fill="#6a6f79"/>' for a in(0,1.26,2.51,3.77,5.03)))
def m_servo(): return ('<rect x="4" y="66" width="170" height="86" rx="6" fill="#000" opacity=".18"/><rect x="0" y="60" width="170" height="86" rx="5" fill="#2f7fd6" stroke="#174a86"/><rect x="-16" y="84" width="202" height="16" rx="3" fill="#2a72c2" stroke="#174a86"/><circle cx="48" cy="100" r="34" fill="#3b8ce4" stroke="#174a86"/>'
    +txt(120,132,'FS90',14,'#fff',700,'middle')+''.join(f'<path d="M{100+i*P},14 C{100+i*P},50 {110+i*14},40 {112+i*14},62" fill="none" stroke="{c}" stroke-width="6"/><rect x="{88+i*P}" y="0" width="22" height="18" rx="2" fill="#1d1f24"/>' for i,c in enumerate(('#7a3f1a','#d9363e','#f0883a'))))
def bras(): return '<rect x="-9" y="-60" width="18" height="72" rx="9" fill="#f7f8fa" stroke="#8b9098"/><circle r="7" fill="#c5c9ce" stroke="#7d828a"/>'
def m_tmp(): return f'<g transform="translate(45 14) rotate(180) scale(1 1)"><g transform="translate(0 0)">{tmp36()}</g></g>'
MOD={'oled':(m_oled,196,['GND','VCC','SCL','SDA'],500),'mpu':(m_mpu,180,['VCC','GND','SCL','SDA'],225),'gps':(m_gps,180,['VCC','GND','TXD','RXD'],225),'mic':(m_mic,130,['OUT','GND','VCC'],250),'servo':(m_servo,170,None,800),'tmpd':(None,120,['GND','OUT','VCC'],0)}
BROCHES_SORTIE=['32','33','25','26','13']; BROCHES_ANA=['34','35']

class Montage:
    def __init__(s,p):
        s.p=p; s.col=1; s.rails={'+':set(),'-':set()}; s.trous=set(); s.fils=[]; s.liens=[]; s.nets=[]; s.comps=[]; s.consts=[]
        s.sortie=list(BROCHES_SORTIE); s.ana=list(BROCHES_ANA); s.isig=0; s.dep=60
        s.fil_esp('3V3','+',R); s.fil_esp('GND','-',N); s.nalim=len(s.fils)
        types=[c[0] for c in p['comps']]
        if 'mpu' in types or 'gps' in types: [s.sortie.remove(b) for b in('25','26')]
        if 'servo' in types: s.sortie.remove('13')
        for c in p['comps']: s.pose(*c)
        s.verifier()
    # --- trous et fils
    def rail(s,r,x):
        c=min((c for c in range(1,31) if c%6 and c not in s.rails[r]),key=lambda c:abs(cx(c)-x)); s.rails[r].add(c); return c
    def pris(s,t):
        assert t not in s.trous,(s.p['ch'],'trou déjà pris',t); s.trous.add(t); return t
    def fil(s,a,b,col,desc,mf=False): s.fils.append((a,b,col,mf)); s.liens.append(desc); return len(s.fils)-1
    def pt(s,h):
        if h[0]=='M': return h[1],h[2]
        r,c=h; return cx(c),ROW[r]
    def fil_esp(s,br,r,col):
        s.pris(('a',ESP[br])); c=s.rail(r,cx(ESP[br])); s.fil(('a',ESP[br]),(r,c),col,(f'a{ESP[br]} ({br})',f'ligne {r.replace("-","−")}'))
    def vers_rail(s,c,r):
        s.pris(('a',c)); q=s.rail(r,cx(c)); s.fil(('a',c),(r,q),R if r=='+' else N,(f'a{c}',f'ligne {r.replace("-","−")}'))
    def signal(s,c,br):
        s.pris(('a',c)); s.pris(('a',ESP[br])); col=SIG[s.isig%6]; s.isig+=1; s.fil(('a',c),('a',ESP[br]),col,(f'a{c}',f'a{ESP[br]} (broche {br})'))
    def mod_fil(s,comp,nom,x,y,cible):
        m=('M',x,y,comp,nom)
        if cible in('+','-'): q=s.rail(cible,x); a=(cible,q); col=R if cible=='+' else N; da=f'ligne {cible.replace("-","−")}'
        else: s.pris(('a',ESP[cible])); a=('a',ESP[cible]); col=R if cible=='5V' else SIG[s.isig%6]; s.isig+=cible!='5V'; da=f'a{ESP[cible]} (broche {cible})' if cible!='5V' else 'a30 (5V)'
        s.fil(a,m,col,(da,nom),comp!='servo'); s.nets.append((a,{'+':'3V3','-':'GND'}.get(cible,cible)))
    def const(s,nom,br): s.consts.append((nom,br))
    # --- composants : (type, NOM, libellé, option)
    def pose(s,t,nom='',lib='',opt=None):
        if t=='vide': s.col+=nom; return
        i0=len(s.fils); c=s.col; k=dict(t=t,nom=nom,lib=lib,opt=opt,c=c,i0=i0,x=cx(c))
        if t=='btn':
            for q in(c,c+2): s.pris(('e',q)); s.pris(('f',q))
            br=s.sortie.pop(0); s.signal(c,br); s.vers_rail(c+2,'-'); s.nets+=[(('e',c),br),(('e',c+2),'GND')]; s.col+=3; s.const(nom,br)
        elif t=='led':
            s.pris(('e',c)); s.pris(('e',c+1)); s.pris(('b',c+1)); br=s.sortie.pop(0); s.signal(c,br); q=s.rail_exact('-',c+1); k['rq']=q; s.nets+=[(('e',c),br)]; s.col+=2; s.const(nom,br)
        elif t=='pot':
            [s.pris(('e',c+i)) for i in range(3)]; br=s.ana.pop(0); s.vers_rail(c,'+'); s.signal(c+1,br); s.vers_rail(c+2,'-'); s.nets+=[(('e',c),'3V3'),(('e',c+1),br),(('e',c+2),'GND')]; s.col+=4; s.const(nom,br)
        elif t=='ldr':
            s.pris(('e',c)); s.pris(('e',c+2)); s.pris(('b',c+2)); br=s.ana.pop(0); s.vers_rail(c,'+'); s.signal(c+2,br); k['rq']=s.rail_exact('-',c+2); s.nets+=[(('e',c),'3V3'),(('e',c+2),br)]; s.col+=3; s.const(nom,br)
        elif t=='tmp':
            [s.pris(('e',c+i)) for i in range(3)]; s.pris(('b',c)); s.pris(('b',c+2)); br=s.ana.pop(0); s.vers_rail(c,'+'); s.signal(c+1,br); s.vers_rail(c+2,'-'); s.nets+=[(('e',c),'3V3'),(('e',c+1),br),(('e',c+2),'GND')]; s.col+=3; s.const(nom,br)
        elif t=='tmpd':
            x=s.dep; s.dep+=200; y=600; br=s.ana.pop(0); k.update(x=x,y=y)
            for j,(b,cib) in enumerate((('GND','-'),('OUT',br),('VCC','+'))): s.mod_fil(lib,b,x+21+j*P,y+13,cib)
            s.const(nom,br)
        else:
            f,w,bs,x=MOD[t]; y=590; k.update(x=x,y=y)
            cib={'oled':['-','+','14','27'],'mpu':['+','-','26','25'],'gps':['+','-','26','25'],'mic':['34','-','+']}.get(t)
            if t=='servo':
                for j,(b,ci) in enumerate((('fil marron','-'),('fil rouge','5V'),('fil orange','13'))): s.mod_fil('servo',b,x+99+j*P,y+6,ci)
                s.const(nom or 'SERVO','13')
            else:
                x0=x+(w-(len(bs)-1)*P)/2
                for j,b in enumerate(bs): s.mod_fil({'oled':'écran','mpu':'MPU6050','gps':'GPS','mic':'micro'}[t],b,x0+j*P,y+13,cib[j])
                if t=='mic': s.ana.remove('34'); s.const(nom,'34')
        k['i1']=len(s.fils); s.comps.append(k)
        assert s.col<=12,(s.p['ch'],'plaque pleine')
    def rail_exact(s,r,c):
        q=s.rail(r,cx(c)); return q
    # --- contrôle électrique : union des trous reliés
    def verifier(s):
        par={}
        def f(a):
            par.setdefault(a,a)
            while par[a]!=a: a=par[a]
            return a
        def u(a,b): par[f(a)]=f(b)
        n=lambda h:('R',h[0]) if h[0] in'+-' else (h if h[0]=='M' else ('bas' if h[0] in'abcde' else 'haut',h[1]))
        for a,b,_,_ in s.fils: u(n(a),n(b))
        src={br:n(('a',c)) for br,c in ESP.items()}
        for h,br in s.nets: assert f(n(h))==f(src[br]),(s.p['ch'],'liaison fausse',h,br)
        used=[br for br,c in ESP.items() if ('a',c) in s.trous]
        assert len({f(src[b]) for b in used})==len(used),(s.p['ch'],'court-circuit')
        # après les composants passifs : la cathode de LED et le pied de LDR ne touchent la masse que par une résistance
        for k in s.comps:
            if k['t'] in('led','ldr'): assert f(n(('e',k['c']+(1 if k['t']=='led' else 2))))!=f(src['GND'])
    # --- achats
    def achats(s):
        q={'esp':1,'plaque':1,'usb':1}; add=lambda k,n=1:q.__setitem__(k,q.get(k,0)+n)
        for k in s.comps:
            t=k['t']
            if t=='led': add(k['opt']); add('r330')
            elif t=='ldr': add('ldr'); add('r10k')
            elif t=='tmp': add('tmp'); add('c100')
            elif t=='tmpd': add('tmp')
            else: add(t)
        nm=sum(not f[3] for f in s.fils); nf=sum(f[3] for f in s.fils)
        q['mm']=math.ceil(nm/10); 
        if nf: q['mf']=math.ceil(nf/10)
        s.nm,s.nf=nm,nf
        return {k:q[k] for k in PIECES if k in q}

# ---------- programme ----------
def programme(m):
    p=m.p; t=[c[0] for c in p['comps']]; o=['/*',f'  {p["titre"]} (MorphoSite, projet {p["ch"]})']
    o+=['  '+l for l in p['but']]+['','  Branchements :','    3V3 -> ligne +    GND -> ligne -']
    for k in m.comps:
        if k['t']=='oled': o.append('    écran OLED : GND -> ligne -, VCC -> ligne +, SCL -> 14, SDA -> 27')
        elif k['t']=='mpu': o.append('    MPU6050 : VCC -> ligne +, GND -> ligne -, SCL -> 26, SDA -> 25')
        elif k['t']=='gps': o.append('    GPS : VCC -> ligne +, GND -> ligne -, TXD -> 26, RXD -> 25')
        elif k['t']=='servo': o.append('    servo : marron -> ligne -, rouge -> 5V, orange -> 13')
        else:
            br=dict(m.consts)[k['nom']]; o.append(f'    {k["lib"]} -> broche {br}'+{'led':' (puis 330 ohms vers ligne -)','btn':' (autre patte sur ligne -)','ldr':' (et 10 kilo-ohms vers ligne -)','mic':' (OUT), VCC -> ligne +, GND -> ligne -'}.get(k['t'],''))
    libs=['cartes « esp32 » 4.0.0 ou plus']+(['Adafruit SSD1306','Adafruit GFX'] if 'oled' in t else [])+(['Adafruit MPU6050'] if 'mpu' in t else [])+(['TinyGPSPlus'] if 'gps' in t else [])+(['ESP32Servo'] if 'servo' in t else [])
    m.libs=libs; o+=['','  À installer dans Arduino IDE : '+', '.join(libs)+'.','*/','']
    if 'oled' in t: o+=['#include <Wire.h>','#include <Adafruit_GFX.h>','#include <Adafruit_SSD1306.h>']
    if 'mpu' in t: o.append('#include <Adafruit_MPU6050.h>')
    if 'gps' in t: o.append('#include <TinyGPSPlus.h>')
    if 'servo' in t: o.append('#include <ESP32Servo.h>')
    o+=p.get('inclure',[])+['']
    o+=[f'const int {n} = {b};' for n,b in m.consts]+['']
    if 'oled' in t:
        o+=['Adafruit_SSD1306 ecran(128, 64, &Wire, -1);','','// Écrit une ligne de texte (21 caractères au plus) à la hauteur y.','void ecrire(int y, const char *modele, ...) {','  char texte[40];','  va_list valeurs;','  va_start(valeurs, modele);','  vsnprintf(texte, sizeof(texte), modele, valeurs);','  va_end(valeurs);','  ecran.setCursor(0, y);','  ecran.print(texte);','}','']
    if 'btn' in t: o+=['// Vrai une seule fois, quand le bouton est pressé puis relâché.','bool appui(int broche) {','  if (digitalRead(broche) == HIGH) return false;','  delay(20);','  while (digitalRead(broche) == LOW) delay(5);','  return true;','}','']
    o+=['void preparer() {','  Serial.begin(115200);']
    if 'oled' in t: o+=['  Wire.begin(27, 14);                       // SDA, SCL','  ecran.begin(SSD1306_SWITCHCAPVCC, 0x3C);','  ecran.setTextColor(SSD1306_WHITE);','  ecran.setTextWrap(false);']
    for k in m.comps:
        if k['t']=='btn': o.append(f'  pinMode({k["nom"]}, INPUT_PULLUP);')
        if k['t']=='led': o.append(f'  pinMode({k["nom"]}, OUTPUT);')
    return '\n'.join(o+['}',''])+'\n'+p['ino'].strip('\n')+'\n'
def simuler(m,src,dossier):
    """Compile le programme pour l'ordinateur et rejoue le scénario ; renvoie les écrans et l'état des sorties."""
    os.makedirs(dossier,exist_ok=True); f=f'{dossier}/essai.cpp'; open(f,'w').write('#include "Arduino.h"\n'+src)
    S=f'{ICI}/sim'; L=os.environ.get('ARDUINO_LIBS',HOME+'/Arduino/libraries')
    c=subprocess.run(['g++','-O1','-std=c++17','-w',f'-I{S}',f'-I{L}/Adafruit-GFX-Library/src',f'-I{L}/Adafruit_GFX_Library',f'-I{L}/TinyGPSPlus/src',f,*[f'{S}/{x}.o' for x in('main','gfx','gps','qrgen')],'-o',f'{dossier}/essai'],capture_output=True,text=True)
    if c.returncode: raise SystemExit(f'projet {m.p["ch"]}\n{c.stderr[:2500]}')
    br=dict(m.consts); ev=[]; t=0.3; phot=[]; press=[]
    for e in m.p['essai']:
        if e[0]=='pause': t+=e[1]
        elif e[0]=='appui':
            for _ in range(e[2] if len(e)>2 else 1): ev+= [f'{t:.3f} d {br[e[1]]} 0',f'{t+.08:.3f} d {br[e[1]]} 1']; t+=e[3] if len(e)>3 else .35
            press.append(e[1])
        elif e[0]=='tient': ev.append(f'{t:.3f} d {br[e[1]]} 0'); press.append(e[1])
        elif e[0]=='lache': ev.append(f'{t:.3f} d {br[e[1]]} 1'); t+=.3
        elif e[0]=='regle': ev.append(f'{t:.3f} a {br[e[1]]} {e[2]}'); press.append(e[1]); t+=.05
        elif e[0]=='brut': ev.append(f'{t:.3f} {e[1]}')
        elif e[0]=='photo': t+=e[2] if len(e)>2 else .6; ev.append(f'{t:.3f} photo'); phot.append((e[1],press)); press=[]
    ev.append(f'{t+.1:.3f} fin')
    r=subprocess.run([f'{dossier}/essai'],input='\n'.join(ev)+'\n',capture_output=True,text=True,timeout=60).stdout.split('\n'); im=[]; i=0
    while i<len(r):
        if r[i].startswith('S '): im.append((dict((int(a),int(b)) for a,b in(x.split('=') for x in r[i].split()[2:])),r[i+1:i+65])); i+=65
        else: i+=1
    assert len(im)==len(phot),(m.p['ch'],len(im),len(phot))
    return [dict(txt=c,press=pr,sorties=s,img=g) for (c,pr),(s,g) in zip(phot,im)]
def chemin(img):
    o=[]
    for y,l in enumerate(img): o+= [f'M{a.start()},{y}h{len(a.group())}v1h-{len(a.group())}z' for a in re.finditer('1+',l)]
    return ''.join(o)

# ---------- texte des étapes communes ----------
DOM=('Maths','Physique','Chimie')
FT={ # type : (boîte maths, physique, chimie), lignes du tableau
'btn':(('appui ⟼ 0, relâché ⟼ 1 : fonction','tirage interne : I = U ÷ R ≈ 0,07 mA','contact métal sur métal : conducteur'),
 [('Maths','appui ⟼ 0 ; relâché ⟼ 1','Fonction à deux valeurs, variable booléenne','Collège, seconde'),('Physique','I = 3,3 ÷ 45 000 ≈ 73 µA','Loi d’Ohm dans la résistance de tirage interne de la carte (45 kΩ environ)','Quatrième'),('Chimie','électrons libres du métal','Conducteur : le contact ferme le circuit','Collège')]),
'pot':(('U = 3,3 × x : fonction linéaire','pont diviseur : U = 3,3 × R₂ ÷ (R₁ + R₂)','cermet : céramique + métal'),
 [('Maths','U = 3,3 × x, avec 0 ≤ x ≤ 1','Fonction linéaire, proportionnalité','Troisième'),('Maths','N = arrondi(4 095 × U ÷ 3,3)','Arrondi : 2¹² = 4 096 valeurs possibles','Seconde'),('Physique','U = 3,3 × R₂ ÷ (R₁ + R₂)','Pont diviseur de tension','Seconde'),('Chimie','cermet : céramique et métal','Matériau composite conducteur','Supérieur')]),
'oled':(('128 × 64 = 8 192 pixels = 2¹³','I2C : 2 fils, une horloge, des données','OLED : molécules organiques (C, H, N)'),
 [('Maths','128 × 64 = 2⁷ × 2⁶ = 2¹³ = 8 192 pixels','Puissances de 2, produit','Quatrième'),('Maths','pixel = (x, y), avec 0 ≤ x ≤ 127 et 0 ≤ y ≤ 63','Repérage dans le plan (axe y vers le bas)','Collège'),('Physique','un bit de donnée à chaque battement d’horloge','Signal numérique, transmission série I2C','Lycée'),('Chimie','couche organique : carbone, hydrogène, azote','Molécules qui émettent de la lumière sous tension','Supérieur')]),
'ldr':(('U = 3,3 × 10 ÷ (10 + R) : homographique','plus de lumière ⟹ R baisse ⟹ U monte','CdS : semi-conducteur'),
 [('Maths','U = 3,3 × 10 ÷ (10 + R), R en kΩ','Fonction décroissante de R, quotient','Seconde, première'),('Physique','la lumière libère des électrons : R diminue','Photoconductivité, pont diviseur','Première, supérieur'),('Chimie','CdS (sulfure de cadmium), matériau courant','Semi-conducteur ; à rapporter en déchetterie, car le cadmium est toxique','Lycée')]),
'tmp':(('U = 0,5 + 0,01 × T : fonction affine','P = U × I ; équilibre thermique','Si dopé : jonctions PN'),
 [('Maths','U = 0,5 + 0,01 × T ; T = 100 × U − 50','Fonction affine et sa réciproque','Troisième, seconde'),('Physique','T capteur = T air, après un temps d’attente','Équilibre thermique','Lycée'),('Physique','Q = C × U, avec C = 100 nF','Condensateur : réserve de charge contre les parasites','Terminale'),('Chimie','Si : 4 électrons de valence, dopage P ou N','Semi-conducteur','Seconde, supérieur')]),
'mpu':(('angle = atan2(aᵧ, a_z) : trigonométrie','poids ⟹ a = 9,81 m/s² vers le bas','Si gravé : puce MEMS'),
 [('Maths','θ = atan2(aᵧ, a_z)','Trigonométrie : tangente et sa réciproque','Troisième, supérieur'),('Maths','‖a‖ = √(aₓ² + aᵧ² + a_z²)','Norme d’un vecteur, Pythagore','Seconde, terminale'),('Physique','au repos, le capteur mesure 9,81 m/s²','Poids, réaction du support','Lycée'),('Chimie','silicium gravé (MEMS)','Cristal covalent : solide et élastique','Supérieur')]),
'gps':(('d² = Δx² + Δy² + Δz² : Pythagore','d = c × Δt ; f = 1 575,42 MHz','quartz SiO₂ : horloge du récepteur'),
 [('Maths','d² = (x−a)² + (y−b)² + (z−c)²','Théorème de Pythagore, équation de la sphère','Terminale'),('Physique','λ = c ÷ f = 3 × 10⁸ ÷ 1,575 × 10⁹ ≈ 19 cm','Onde radio du GPS (bande L1)','Seconde'),('Physique','9 600 bits par seconde','Liaison série : débit','Lycée'),('Chimie','SiO₂ (quartz)','Cristal piézoélectrique : il vibre à fréquence fixe','Supérieur')]),
'mic':(('s(t) = A sin(2πft) : sinusoïde','pression de l’air ⟼ tension','électret : polymère chargé'),
 [('Maths','s(t) = A × sin(2π f t)','Fonction sinus, période T = 1 ÷ f','Première'),('Physique','U = 1,65 + variation du son','Le micro transforme une pression en tension autour de 1,65 V','Seconde'),('Chimie','film polymère chargé (électret)','Isolant qui garde sa charge électrique','Supérieur')]),
'servo':(('angle ⟼ durée : fonction affine','impulsion de 1,5 ms au centre, 50 fois/s','Cu : bobine ; Fe : aimant du moteur'),
 [('Maths','durée = 1,5 ms + angle ÷ 90 × 0,5 ms environ','Fonction affine','Troisième'),('Physique','un moteur, un réducteur et une boucle interne','Couple × vitesse conservé aux pertes près','Lycée, supérieur'),('Chimie','cuivre des bobines, alliage de fer de l’aimant','Métaux conducteurs et ferromagnétiques','Lycée')]),
'tmpd':(('T = 100 × U − 50 : fonction affine','flux de chaleur : du chaud vers le froid','Si dopé : jonctions PN'),
 [('Maths','T = 100 × U − 50 pour chaque capteur','Fonction affine, réciproque','Troisième, seconde'),('Maths','ΔT = T₁ − T₂','Différence, nombres relatifs','Quatrième'),('Physique','la chaleur va du chaud vers le froid','Deuxième principe de la thermodynamique','Lycée'),('Chimie','Si dopé','Semi-conducteur','Supérieur')])}
def f_led(col,n):
    _,_,v,l=LED[col]; i=(3.3-v)/330*1000; e=1239.84/l; fr=lambda x,k=1:f'{x:.{k}f}'.replace('.',',')
    return ((f'I = (3,3 − {fr(v)}) ÷ 330 ≈ {fr(i)} mA',f'photon : E = h·c ÷ λ ≈ {fr(e,2)} eV','LED : composés de gallium'),
     [('Maths',f'I = (3,3 − {fr(v)}) ÷ 330 ≈ {fr(i)} mA','Équation du premier degré','Quatrième'),('Physique','U = R × I dans la résistance de 330 Ω','Loi des mailles et loi d’Ohm : la résistance protège la LED','Seconde'),('Physique',f'E = h·c ÷ λ ≈ {fr(e,2)} eV pour λ ≈ {l} nm','Photon : l’électricité devient lumière','Première'),('Chimie','composés de gallium (Ga, As, P…)','Semi-conducteur ; sa composition fixe la couleur','Supérieur')])
F0=(('trous alignés tous les 2,54 mm','trous reliés : même potentiel','Cu : liaison métallique'),
 [('Maths','xₙ = x₁ + (n − 1) × 2,54 mm','Suite arithmétique','Première'),('Maths','« être relié à » : réflexive, symétrique, transitive','Relation d’équivalence : 5 trous reliés = une classe','Licence'),('Physique','deux trous reliés : U = 0 V entre eux','Équipotentielle','Lycée'),('Chimie','Cu : cations dans un nuage d’électrons libres','Liaison métallique','Lycée')])
FA=(('U(AC) = U(AB) + U(BC) : Chasles','lois des nœuds et des mailles','conservation de la charge'),
 [('Maths','U(AC) = U(AB) + U(BC)','Même règle que la relation de Chasles','Seconde'),('Physique','V(ligne +) = 3,3 V ; V(ligne −) = 0 V','Potentiels, choix d’une référence','Lycée'),('Physique','Σ I entrants = Σ I sortants','Loi des nœuds','Quatrième'),('Chimie','les électrons ne se créent ni ne se perdent','Conservation de la charge','Lycée')])
FU=(('3,3 ÷ 5 = 66 % : proportion','P = U × I ; E = P × t','Cu : fils du câble'),
 [('Maths','3,3 ÷ 5 = 0,66 = 66 %','Proportion, pourcentage','Cinquième'),('Physique','P perdue = (5 − 3,3) × I ; 0,17 W pour 100 mA','Régulateur de la carte, effet Joule','Troisième, première'),('Physique','E = P × t','Énergie électrique','Troisième'),('Chimie','cuivre des fils, plastique de la gaine','Conducteur et isolant','Collège')])
VIDE='(pas de chimie dans cette étape)'
NOMT={'btn':'Bouton','led':'LED','pot':'Réglage','oled':'Écran','ldr':'Lumière','tmp':'Capteur','mpu':'Gyro','gps':'GPS','mic':'Micro','servo':'Servo','tmpd':'Capteurs'}

def coupe(s,n):
    o=[''] 
    for w in s.split():
        if len(o[-1])+len(w)+1>n: o.append(w)
        else: o[-1]=(o[-1]+' '+w).strip()
    return o
def dessin_comp(k):
    t=k['t']
    if t=='btn': return btn(k.get('lettre',''))
    if t=='led': return led(k['opt'])
    if t=='tmp': return f'<g transform="translate({P} 0)">{tmp36()}</g>'
    return {'pot':pot,'ldr':ldr}[t]()
GROS={'btn':(lambda k:btn(),110,215,2.9),'led':(lambda k:led(k['opt']),145,250,3),'pot':(lambda k:pot(),118,215,2.6),'ldr':(lambda k:ldr(),118,235,2.7),'tmp':(lambda k:tmp36(),180,245,2.5),'tmpd':(lambda k:tmp36(),180,245,2.5),
 'oled':(lambda k:m_oled(),62,20,1.2),'mpu':(lambda k:m_mpu(),45,60,1.5),'gps':(lambda k:m_gps(),54,30,1.4),'mic':(lambda k:m_mic(),76,20,1.6),'servo':(lambda k:m_servo()+f'<g transform="translate(48 100)">{bras()}</g>',44,30,1.5)}
def vignette(k):
    """Dessin réduit dans une carte de 114 × 104."""
    g=lambda s,x,y,e:f'<g transform="translate({x} {y}) scale({e})">{s}</g>'
    if PIECES[k][1]!='dessin': return f'<use href="#im-{k}" x="15" y="6"/>'
    if k=='c100': return g(condo(),57,72,1.1)
    return g(pot(),37,68,.8)
def scene(m,ecrans,extrait):
    """Construit la liste des étapes puis le SVG complet."""
    p=m.p; ach=m.achats(); tot=sum(q for k,q in ach.items() if k not in('mm','mf'))+m.nm+m.nf; m.total=tot; m.ach=ach
    G=[]  # groupes de composants de même type
    for k in m.comps:
        if G and G[-1][0]['t']==k['t']: G[-1].append(k)
        else: G.append([k])
    E=[dict(tab='Pièces',ti='Rassemble les pièces',d=6,f=((f'nombre de pièces = Σ quantités = {tot}','grandeurs et unités : V, A, Ω','Cu conducteur, Si semi-conducteur'),
        [('Maths',f'nombre de pièces = Σ quantités = {tot} (fils compris)','Somme, dénombrement','Collège'),('Physique','U en volts, I en ampères, R en ohms','Grandeurs et unités','Collège'),('Chimie','Cu (fils), Si (puces)','Symboles des éléments, conducteur et semi-conducteur','Collège, lycée')])),
       dict(tab='Carte',ti='Enfonce la carte ESP32',d=7,f=F0,li=['Antenne à gauche, prise USB à droite.','Broche 3V3 dans la colonne 12.','La rangée « a » doit rester libre','sous la carte.']),
       dict(tab='3,3 V',ti='Alimente les deux lignes',d=7.5,f=FA,fils=(0,m.nalim),li=['1. Fil rouge : a12 (3V3) vers la ligne +','2. Fil noir : a25 (GND) vers la ligne −','!Lis les noms imprimés sur ta carte','!avant de brancher.'])]
    for g in G:
        t=g[0]['t']; i0,i1=g[0]['i0'],g[-1]['i1']; n=len(g); li=[]
        for k in g:
            for (a,b),(_,_,col,_) in zip(m.liens[k['i0']:k['i1']],m.fils[k['i0']:k['i1']]): li.append((col,f'{a} → {b}'))
        tete={'btn':'À cheval sur la rainure du milieu.','led':'Patte longue à gauche (côté du fil de couleur).','pot':'Trois pattes en ligne, vis vers le haut.','oled':'Fils mâle-femelle : femelle sur l’écran.','ldr':'Pas de sens. La résistance va à la ligne −.','tmp':'Face plate vers toi. À l’envers, il brûle !','mpu':'À plat, puce vers le haut.','gps':'Antenne céramique vers le ciel.','mic':'Soude d’abord le connecteur fourni.','servo':'Fil rouge du servo sur 5V, pas sur 3V3.','tmpd':'Face plate vers toi, isole les trois pattes.'}[t]
        ti={'btn':'Pose le bouton' if n==1 else f'Pose les {n} boutons','led':'Pose la LED et sa résistance' if n==1 else f'Pose les {n} LED et résistances','pot':'Pose le potentiomètre' if n==1 else f'Pose les {n} potentiomètres','oled':'Relie l’écran','ldr':'Pose la photorésistance','tmp':'Pose le capteur TMP36','mpu':'Relie le capteur de mouvement','gps':'Relie le module GPS','mic':'Relie le micro','servo':'Relie le servomoteur','tmpd':'Relie les deux TMP36'}[t]
        E.append(dict(tab=NOMT[t]+('s' if n>1 and t in('btn','led') and t!='led' else ''),ti=ti,d=max(7,2.4+.6*n+1.25*(i1-i0)),g=g,fils=(i0,i1),lf=li,tete=tete,f=f_led(g[0]['opt'],n) if t=='led' else FT[t],t=t))
    E+= [dict(tab='USB',ti='Branche le câble USB',d=7,f=FU,li=['En dernier, après avoir revérifié','tous les fils.','!Odeur ou composant brûlant ?','!Débranche tout de suite.'],usb=1),
         dict(tab='Programme',ti='Envoie le programme',d=13,f=(p['prog'],p['prog_t']),prog=1),
         dict(tab='Essai',ti=p.get('essai_ti','Fais l’essai'),d=max(8,4.2*len(ecrans)),f=(p['ess'],p['ess_t']),fin=1)]
    m.E=E; n=len(E); S=[sum(e['d'] for e in E[:i]) for i in range(n)]; T=sum(e['d'] for e in E); d.T=T; A=ROW['a']
    tw=1320/n; fini=S[-1]; pas=E[-1]['d']/len(ecrans)
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 860" font-family="Segoe UI, Helvetica, Arial, sans-serif" role="img" aria-labelledby="t d"><title id="t">{html.escape(p["titre"])} : montage pas à pas</title><desc id="d">Animation en {n} étapes : {html.escape(", ".join(e["tab"] for e in E))}.</desc>',
     '<style>.tab,.cmd{cursor:pointer}.tab:focus,.cmd:focus{outline:none}.tab:focus-visible rect:first-child,.cmd:focus-visible rect{stroke:#ff9d2e;stroke-width:3}.cmd text,.tab text{pointer-events:none;user-select:none}.mono{font-family:Consolas,Menlo,monospace}</style>',d.defs]
    o.append('<defs>'+''.join(f'<path id="e{i}" d="{chemin(e["img"])}"/>' for i,e in enumerate(ecrans))+''.join(f'<image id="im-{k}" width="84" height="84" href="{image64(k)}"/>' for k in ach if PIECES[k][1]!='dessin')+f'<clipPath id="zone"><rect x="0" y="144" width="952" height="686"/></clipPath></defs>')
    o+=['<rect width="1400" height="860" fill="#f3f1fb"/>',txt(40,52,p['titre'],30 if len(p['titre'])<44 else 25,'#2b2150',700)]
    for i,e in enumerate(E):
        x=40+i*tw; a,b=S[i],S[i]+e['d']; der=i==n-1
        on=([(a,'#fff'),(a+.01,'#6d4fd0')] if i else [(0,'#6d4fd0')])+([] if der else [(b-.01,'#6d4fd0'),(b,'#fff')]); inv=[(t,'#fff' if v!='#fff' else '#4a3f78') for t,v in on]
        lb=(f'{i}. ' if i else '')+e['tab']
        o.append(f'<g class="tab" data-t="{a}" data-e="{b}" tabindex="0" role="button" aria-label="Étape {i} : {e["tab"]}"><rect x="{x:.1f}" y="78" width="{tw-8:.1f}" height="42" rx="10" fill="#fff" stroke="#cfc6ee">{anim("fill",on)}</rect><text x="{x+(tw-8)/2:.1f}" y="105" font-size="{15 if tw>125 else 14}" font-weight="700" text-anchor="middle" fill="#4a3f78">{anim("fill",inv)}{lb}</text>'
         f'<rect x="{x:.1f}" y="127" width="{tw-8:.1f}" height="9" rx="4.5" fill="#ddd6f3"/><rect x="{x:.1f}" y="127" height="9" rx="4.5" width="0" fill="#ff9d2e">{anim("width",[(a,0),(b,tw-8)] if der else [(a,0),(b-.02,tw-8),(b,0)])}</rect></g>')
    o.append('<rect id="barre" x="36" y="121" width="1328" height="22" fill="#fff" fill-opacity="0" style="display:none;cursor:pointer;touch-action:none"><title>Clique ou glisse pour avancer ou reculer</title></rect>')
    for ident,x,l,lab in (('retour',976,'◀ Retour','Étape précédente'),('pause',1104,'❚❚ Pause','Pause ou lecture'),('avance',1232,'Avance ▶','Étape suivante')):
        o.append(f'<g id="{ident}" class="cmd" tabindex="0" role="button" aria-label="{lab}" style="display:none"><title>{lab}</title><rect x="{x}" y="22" width="120" height="42" rx="10" fill="{"#6d4fd0" if ident=="pause" else "#2b2150"}"/><text x="{x+60}" y="49" font-size="16" font-weight="700" text-anchor="middle" fill="#fff">{l}</text></g>')
    # ---- établi
    o.append(f'<g clip-path="url(#zone)"><g transform="translate({OX} {OY}) scale({ECH})">'); o.append(breadboard())
    ex,ey=cx(12),ROW['b']
    o.append(d.drop(f'<g transform="translate({ex} {ey})">{esp32()}</g>',S[1]+.3)); o+=[ring(12,'b',S[1]+2.6,S[2]),ring(30,'b',S[1]+2.6,S[2])]
    fils=[]; nb=[0]
    def trace(i,t):
        a,b,col,mf=m.fils[i]; (x1,y1),(x2,y2)=m.pt(a),m.pt(b)
        if a[0]=='a' and b[0]=='a':
            y=A+22+9*(nb[0]%5); nb[0]+=1; w=min(70,abs(x2-x1)/2); D=f'M{x1},{y1} C{x1+4},{y+10} {x1+w*.6:.0f},{y} {x1+w:.0f},{y} L{x2-w:.0f},{y} C{x2-w*.4:.0f},{y} {x2-3},{y+6} {x2},{y1}'
        elif b[0]=='M': D=f'M{x1},{y1:.0f} C{x1},{y1+60:.0f} {x2},{y2-80:.0f} {x2},{y2:.0f}'
        else: D=f'M{x1},{y1} C{x1+7},{(y1*2+y2)/3:.0f} {x2+7},{(y1+2*y2)/3:.0f} {x2},{y2:.0f}'
        z=lambda:anim('stroke-dashoffset',[(0,100),(t,100),(t+.95,0)],spline=True); X='pathLength="100" stroke-dasharray="100" fill="none" stroke-linecap="round"'
        bout=lambda x,y,f:f'<circle cx="{x}" cy="{y:.0f}" r="{8 if f else 6.5}" fill="#1d1f24"/><circle cx="{x}" cy="{y:.0f}" r="2.5" fill="{"#5c6067" if f else "#d9b24c"}"/>'
        fils.append(f'<g>{anim("opacity",[(0,0),(t-.01,0),(t,1)])}<path d="{D}" stroke="{col[1]}" stroke-width="9" {X}>{z()}</path><path d="{D}" stroke="{col[0]}" stroke-width="6" {X}>{z()}</path>{bout(x1,y1,0)}<g>{appear(t+.85,None,.1)}{bout(x2,y2,mf)}</g></g>')
        for h in(a,b):
            x,y=m.pt(h); fils.append(f'<g opacity="0">{appear(t-.35,t+1.2,.15)}<circle cx="{x}" cy="{y:.0f}" r="12" fill="none" stroke="#ff9d2e" stroke-width="3"/></g>')
    val=lambda br:[e['sorties'].get(int(br),0) for e in ecrans]; brs=dict(m.consts)
    suite=lambda f:[(fini,f(0))]+[x for i in range(1,len(ecrans)) for x in((fini+i*pas,f(i-1)),(fini+i*pas+.3,f(i)))]
    for e,a in zip(E,S):
        if 'g' in e:
            for j,k in enumerate(e['g']):
                t0=a+.3+j*.6; t=k['t']
                if t in MOD:
                    x,y=k['x'],k['y']
                    dess={'tmpd':lambda:f'<g transform="translate({21+P} 13) rotate(180)">{tmp36()}</g>'+txt(21+P,130,k['lib'],16,'#2b2150',700,'middle')}.get(t) or MOD[t][0]
                    corps=dess()
                    if t=='oled': corps+='<g transform="translate(16 44) scale(1.28 1.9)" fill="#dff3ff">'+''.join(f'<use href="#e{i}" opacity="0">{appear(fini+i*pas,fini+(i+1)*pas if i<len(ecrans)-1 else None,.15)}</use>' for i in range(len(ecrans)))+'</g>'
                    if t=='servo':
                        an=[(v or 90)-90 for v in val('13')]; corps+=f'<g transform="translate(48 100)"><g>{anim("transform",[(0,0)]+suite(lambda i:an[i]),"animateTransform",chr(116)+"ype=\"rotate\"")}{bras()}</g></g>'
                    o.append(d.drop(f'<g transform="translate({x} {y})">{corps}</g>',t0,0,120,.9))
                else:
                    x=cx(k['c']); y=ROW['e']; corps=dessin_comp(k)
                    if t=='led':
                        c=LED[k['opt']][0]; v=[z/255 for z in val(brs[k['nom']])]
                        corps+=f'<circle cx="{P/2}" cy="-50" r="34" fill="{c}" opacity="0">{anim("opacity",[(0,0)]+suite(lambda i:f"{.6*v[i]:.2f}"))}</circle>'
                    if 'rq' in k:
                        c0=k['c']+(1 if t=='led' else 2); dx=cx(k['rq'])-cx(c0); L=ROW['-']-ROW['b']; q=math.degrees(math.atan2(-dx,L))
                        o.append(d.drop(f'<g transform="translate({cx(c0)} {ROW["b"]}) rotate({q:.1f})">{resist(math.hypot(dx,L),R330 if t=="led" else R10K)}</g>',t0+.4,0,-90,.8))
                    if t=='tmp': o.append(d.drop(f'<g transform="translate({x+P} {ROW["b"]})">{condo()}</g>',t0+.4,0,-90,.8))
                    o.append(d.drop(f'<g transform="translate({x} {y})">{corps}</g>',t0,0,-130,.9))
                    if t in('btn','pot'):
                        yy=y-1.5*P if t=='btn' else y-46; xx=x+(P if t=='btn' else 2*P+4)
                        for i,ec in enumerate(ecrans):
                            if k['nom'] in ec['press']: o.append(f'<g opacity="0">{appear(fini+i*pas,fini+(i+1)*pas-.1,.15)}<circle cx="{xx}" cy="{yy}" r="20" fill="none" stroke="#ff9d2e" stroke-width="5"><animate attributeName="r" values="14;26;14" dur="1s" repeatCount="indefinite"/></circle></g>')
        if 'fils' in e:
            i0,i1=e['fils']; deb=a+(1.7+.6*(len(e['g'])-1) if 'g' in e else .8); q=(e['d']-(deb-a)-1)/max(1,i1-i0)
            for i in range(i0,i1): trace(i,deb+(i-i0)*q)
        if 'usb' in e:
            cab='<path d="M96,0 C170,0 200,70 420,70" fill="none" stroke="#0c0d0f" stroke-width="13"/><path d="M96,0 C170,0 200,70 420,70" fill="none" stroke="#33363c" stroke-width="9"/>'
            o.append(d.drop(f'<g transform="translate({ex+18*P+36} {ey-5*P})">{cab}{fiche_usb()}</g>',a+.6,110,0,1.4)); lx,ly=ex+325,ey-5*P-1
            o.append(f'<g opacity="0">{appear(a+2.8,None,.1)}<circle cx="{lx}" cy="{ly}" r="15" fill="#ff3b30" opacity=".35"/><rect x="{lx-7}" y="{ly-5}" width="14" height="10" rx="2" fill="#ff6a5f"/></g>')
    # étiquettes des boutons et réglages, au-dessus de la plaque
    for e,a in zip(E,S):
        for k in e.get('g',[]):
            if k['t'] in('btn','pot','led') and k['lib']:
                x=cx(k['c'])+(P if k['t']!='led' else P/2); w=len(k['lib'])*8.4+14; y=ROW['f']-30-(24*(k['c']%3) if k['t']!='led' else 52)
                fils.append(f'<g>{appear(a+1.6)}<rect x="{max(4,x-w/2):.0f}" y="{y:.0f}" width="{w:.0f}" height="22" rx="6" fill="#2b2150" opacity=".9"/>{txt(max(4+w/2,x),y+16,k["lib"],14,"#fff",700,"middle")}</g>')
    o+=fils+['</g></g>']
    # ---- panneau
    o.append(f'<rect x="{PX}" y="150" width="{PW}" height="670" rx="18" fill="#fff" stroke="#d9d1f3"/>')
    for i,(e,a) in enumerate(zip(E,S)):
        b=a+e['d']; der=i==n-1; pts=[(0,1),(b-.25,1),(b,0)] if i==0 else [(0,0),(a,0),(a+.3,1)]+([] if der else [(b-.25,1),(b,0)]); x=PX+20
        g=[f'<g{" opacity=%s0%s"%(chr(34),chr(34)) if not der else ""}>{anim("opacity",pts)}',txt(x,190,(f'{i}. ' if i else '')+e['ti'],21 if len(e['ti'])>30 else 23,'#2b2150',700)]
        if i==0:
            for j,(k,q) in enumerate(ach.items()):
                X,Y=x+(j%3)*121,206+(j//3)*122; court={'esp':'Carte ESP32','plaque':'Plaque 400 pts','mm':'Fils mâle-mâle','mf':'Fils mâle-fem.','usb':'Câble micro-USB','oled':'Écran OLED','btn':'Bouton','pot':'Potentiomètre','rouge':'LED rouge','verte':'LED verte','jaune':'LED jaune','r330':'330 Ω','r10k':'10 kΩ','ldr':'Photorésistance','tmp':'TMP36','c100':'100 nF','mpu':'MPU6050','gps':'Module GPS','mic':'Micro','servo':'Servo FS90'}[k]
                nq=m.nm if k=='mm' else m.nf if k=='mf' else q
                g.append(f'<g transform="translate({X} {Y})"><rect width="114" height="115" rx="10" fill="#f7f6fc" stroke="#e4def7"/>{vignette(k)}{txt(57,106,(f"{nq} × " if nq>1 else "")+court,12,anchor="middle",w=700)}</g>')
        elif i==1: g.append(f'<g transform="translate({x+60} {212+268}) scale(.61)">{esp32()}</g>')
        elif 'g' in e:
            f,X,Y,z=GROS[e['t']]; g.append(f'<g transform="translate({x+X} {212+Y}) scale({z})">{f(e["g"][0])}</g>')
            ph={'led':e['g'][0]['opt'],'tmpd':'tmp'}.get(e['t'],e['t'])
            if PIECES[ph][1]!='dessin': g.append(f'<g transform="translate({x+268} 206)"><rect width="96" height="96" rx="8" fill="#fff" stroke="#d9d1f3"/><use href="#im-{ph}" x="6" y="6"/></g>')
            g.append(txt(x,500,e['tete'],16,'#b3261e' if e['t'] in('tmp','servo','mic') else '#23314a',700))
            for j,(col,l) in enumerate(e['lf']):
                deux=len(e['lf'])>6; X,Y=(x+(j%2)*184,524+(j//2)*24) if deux else (x,526+j*27); g.append(f'<rect x="{X}" y="{Y-10}" width="22" height="7" rx="3.5" fill="{col[0]}" stroke="{col[1]}"/>'+txt(X+28,Y,l.replace(' (broche ',' (') if deux else l,12.5 if deux else 16))
        elif 'usb' in e: g.append(f'<g transform="translate({x+60} 362) scale(2.1)"><animateTransform attributeName="transform" type="translate" additive="sum" values="0 0;-10 0;0 0" dur="2s" repeatCount="indefinite"/>{fiche_usb()}</g>')
        elif i==2:
            for j,(col,l) in enumerate(((R,'3V3 → ligne +'),(N,'GND → ligne −'))): g.append(f'<g transform="translate({x} {250+j*110})"><path d="M60,60 C130,0 230,130 300,60" fill="none" stroke="{col[1]}" stroke-width="17"/><path d="M60,60 C130,0 230,130 300,60" fill="none" stroke="{col[0]}" stroke-width="12"/><rect x="28" y="49" width="44" height="22" rx="3" fill="#1d1f24" transform="rotate(-22 50 60)"/><rect x="288" y="49" width="44" height="22" rx="3" fill="#1d1f24" transform="rotate(-22 310 60)"/>{txt(180,24,l,17,"#23314a",700,"middle")}</g>')
        elif 'prog' in e:
            q=['<rect width="360" height="306" rx="12" fill="#2b2d33"/><rect x="10" y="10" width="340" height="286" rx="4" fill="#141a26"/><rect x="10" y="10" width="340" height="26" fill="#00878f"/>',txt(20,28,p['slug'].replace('-','_')+'.ino',13,'#fff',700)]
            for j,l in enumerate(extrait):
                t=a+.5+j*.62; q.append(f'<clipPath id="k{j}"><rect x="18" y="{42+j*21}" height="22" width="340">{anim("width",[(0,0),(t,0),(t+.55,340)])}</rect></clipPath><text class="mono" xml:space="preserve" x="20" y="{58+j*21}" font-size="12.6" fill="{"#7fbf8a" if l.strip().startswith("//") else "#fff"}" clip-path="url(#k{j})">{html.escape(l)}</text>')
            t=a+8; q.append(f'<g>{appear(t)}<rect x="20" y="268" width="320" height="22" rx="5" fill="#26324a"/><rect x="20" y="268" width="320" height="22" rx="5" fill="#2aa876">{anim("width",[(0,0),(t+.2,0),(t+3,320)])}</rect><text x="180" y="284" font-size="13" fill="#fff" font-weight="700" text-anchor="middle">{anim("opacity",[(0,0),(t+3,0),(t+3.2,1)])}Programme envoyé ✓</text></g>')
            g.append(f'<g transform="translate({x} 208)">{"".join(q)}</g>')
            for j,l in enumerate(['1. Ouvre le fichier .ino dans Arduino IDE.','2. Installe les cartes « esp32 » (4.0.0 ou +)']+(['   et les bibliothèques citées en tête.'] if len(m.libs)>1 else [])+['3. Choisis NodeMCU-32S et le bon port.','4. Clique sur Téléverser (flèche →).','Si l’envoi ne démarre pas, maintiens BOOT.']): g.append(txt(x,546+j*27,l,17,'#5b6880' if l[0]=='S' else '#23314a'))
        elif 'fin' in e:
            g.append(f'<rect x="{x}" y="206" width="360" height="200" rx="12" fill="#1c3f8f"/><rect x="{x+12}" y="216" width="336" height="180" rx="5" fill="#0a0c10"/>')
            for j,ec in enumerate(ecrans):
                s0,s1=fini+j*pas,(fini+(j+1)*pas if j<len(ecrans)-1 else None); g.append(f'<g opacity="0">{appear(s0,s1,.2)}<use href="#e{j}" fill="#dff3ff" transform="translate({x+20} 224) scale(2.5 2.56)"/>')
                L=coupe(ec['txt'],42); assert len(L)<=9,(p['ch'],'texte long',ec['txt'])
                for q,l in enumerate(L): g.append(txt(x,440+q*25,l,17))
                g.append(txt(x,700,f'{j+1} / {len(ecrans)}',13,'#5b6880')+'</g>')
        if 'li' in e:
            for j,l in enumerate(e['li']): w=l[0]=='!'; g.append(txt(x,550+j*29,l.lstrip('!'),18,'#b3261e' if w else '#23314a',700 if w else 400))
        g.append(f'<rect x="{PX+14}" y="722" width="{PW-28}" height="88" rx="10" fill="#f7f6fc" stroke="#e4def7"/>')
        for j,(l,c,t) in enumerate(zip(DOM,('#6d4fd0','#1f66b8','#1f7a4d'),e['f'][0])):
            t=t or VIDE; sz=15 if len(t)<=38 else 13.5 if len(t)<=43 else 12; g.append(txt(PX+24,747+j*25,l,14,c,700)+txt(PX+92,747+j*25,t,sz))
            if len(t)>50: print('  boîte longue',p['ch'],len(t),t)
        o.append(''.join(g)+'</g>')
    o.append(txt(40,842,'Dessin non contractuel. L’ordre des broches peut changer selon la version : fie-toi toujours aux noms imprimés sur ta carte.',14,'#5b6880'))
    nav=open(ICI+'/nav.js',encoding='utf-8').read().replace('(p.x-40)/132',f'(p.x-40)/{tw}').replace('(p.x-40-i*132)/124',f'(p.x-40-i*{tw})/{tw-8}')
    assert '132' not in nav.replace(str(tw),'')
    o.append('<script><![CDATA[\n'+nav+'\n]]></script></svg>')
    m.T=T; return '\n'.join(o)
