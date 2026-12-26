#!/usr/bin/env python3
"""Dessins des composants et animations SMIL, repris du montage du thermomètre (projet 1)."""
import html
P=24; BX,BY=0,0            # pas de 2,54 mm en pixels, coin de la plaque
BW,BH=794,512
T=1.0   # durée totale, fixée par moteur.py
def cx(c): return BX+49+(c-1)*P
ROW={r:BY+P*v for r,v in dict(j=5,i=6,h=7,g=8,f=9,e=12,d=13,c=14,b=15,a=16).items()}
ROW.update({'+h':BY+P*2.45,'-h':BY+P*1.45,'+':BY+P*18.85,'-':BY+P*19.85})
def k(t): return f'{max(0,min(1,t/T)):.5f}'
def anim(attr,pts,tag='animate',extra='',spline=False):
    """pts : liste (temps, valeur) ; complétée de 0 à T."""
    pts=sorted(pts,key=lambda p:p[0])
    if pts[0][0]>0: pts=[(0,pts[0][1])]+pts
    if pts[-1][0]<T: pts=pts+[(T,pts[-1][1])]
    sp=''
    if spline: sp=' calcMode="spline" keySplines="'+';'.join(['.3 0 .3 1']*(len(pts)-1))+'"'
    return f'<{tag} attributeName="{attr}" {extra} dur="{T}s" repeatCount="indefinite"{sp} keyTimes="{";".join(k(t) for t,_ in pts)}" values="{";".join(str(v) for _,v in pts)}"/>'
def appear(t,end=None,fade=.35):
    out=.25
    if end: fade=min(fade,(end-t)/2); out=min(out,(end-t)/2)
    pts=[(0,0),(t,0),(t+fade,1)]
    if end: pts+=[(end-out,1),(end,0)]
    return anim('opacity',pts)
def drop(body,t,dx=0,dy=-150,dur=1.6):
    return (f'<g>{appear(t)}<g>'+anim('transform',[(0,f'{dx} {dy}'),(t+.5,f'{dx} {dy}'),(t+.5+dur,'0 0')],'animateTransform','type="translate"',True)+body+'</g></g>')
def ring(c,r,t,end,col='#ff9d2e'):
    x,y=cx(c),ROW[r]
    return f'<g opacity="0">{appear(t,end,.2)}<circle cx="{x}" cy="{y}" r="9" fill="none" stroke="{col}" stroke-width="3"><animate attributeName="r" values="8;15;8" dur="1s" repeatCount="indefinite"/></circle></g>'
def wire(d,col,dark,t,L,dur=1.6):
    a=lambda: anim('stroke-dashoffset',[(0,L),(t,L),(t+dur,0)],spline=True)
    x=f'stroke-dasharray="{L}" fill="none" stroke-linecap="round"'
    pts=d.replace('M','').replace('C',' ').replace('L',' ').split()
    p0,p1=pts[0].split(','),pts[-1].split(',')
    end=lambda p:f'<circle cx="{p[0]}" cy="{p[1]}" r="6.5" fill="#1d1f24"/><circle cx="{p[0]}" cy="{p[1]}" r="2.5" fill="#d9b24c"/>'
    return (f'<g>{anim("opacity",[(0,0),(t-.01,0),(t,1)])}<path d="{d}" stroke="{dark}" stroke-width="9" {x}>{a()}</path>'
            f'<path d="{d}" stroke="{col}" stroke-width="6" {x}>{a()}</path>{end(p0)}<g>{appear(t+dur-.15,None,.15)}{end(p1)}</g></g>')
def txt(x,y,s,size=16,fill='#23314a',w=400,anchor='start',extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{w}" text-anchor="{anchor}" {extra}>{html.escape(s)}</text>'

# ---------- composants ----------
def breadboard():
    o=[f'<rect x="{BX+4}" y="{BY+7}" width="{BW}" height="{BH}" rx="10" fill="#1b2a44" opacity=".18"/>',
       f'<rect x="{BX}" y="{BY}" width="{BW}" height="{BH}" rx="9" fill="url(#plast)" stroke="#c9ccc6"/>']
    for a,b in ((3.45,3.55),(17.75,17.85)): o.append(f'<rect x="{BX}" y="{BY+P*a:.0f}" width="{BW}" height="2" fill="#cfd1cb"/>')
    o.append(f'<rect x="{BX}" y="{BY+P*10}" width="{BW}" height="{P}" fill="#dcded8"/><rect x="{BX}" y="{BY+P*10}" width="{BW}" height="4" fill="#c5c8c1"/>')
    for r in ('+h','-h','+','-'):
        red=r[0]=='+'; y=ROW[r]; c='#d9363e' if red else '#2d62c4'
        yl=y+(12 if r in('+h','-') else -12)
        o.append(f'<line x1="{BX+34}" x2="{BX+BW-34}" y1="{yl}" y2="{yl}" stroke="{c}" stroke-width="2"/>')
        for x in (BX+18,BX+BW-18): o.append(txt(x,y+7,'+' if red else '−',20,c,700,'middle'))
        o+= [f'<use href="#h" x="{cx(n)}" y="{y:.1f}"/>' for n in range(1,31) if n%6]
    for r in 'abcdefghij':
        o+= [f'<use href="#h" x="{cx(n)}" y="{ROW[r]}"/>' for n in range(1,31)]
        for x in (BX+20,BX+BW-20): o.append(txt(x,ROW[r]+4,r,12,'#8a8f98',400,'middle'))
    for n in [1,5,10,15,20,25,30]:
        o.append(txt(cx(n),ROW['j']-13,str(n),11,'#8a8f98',400,'middle')); o.append(txt(cx(n),ROW['a']+22,str(n),11,'#8a8f98',400,'middle'))
    return ''.join(o)
BAS=['3V3','EN','SVP','SVN','34','35','32','33','25','26','27','14','12','GND','13','SD2','SD3','CMD','5V']
HAUT=['GND','23','22','TX','RX','21','GND','19','18','5','17','16','4','0','2','15','SD1','SD0','CLK']
def esp32():
    """Origine : broche 3V3 (colonne 12, rangée b). Antenne à gauche, USB à droite."""
    x0,y0,w,h=-46,-10*P-17,18*P+78,10*P+34
    o=[f'<rect x="{x0+4}" y="{y0+7}" width="{w}" height="{h}" rx="7" fill="#000" opacity=".25"/>',
       f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="6" fill="url(#pcb)" stroke="#0b0c0f"/>']
    for x,y in ((x0+12,y0+12),(x0+12,y0+h-12),(x0+w-12,y0+12),(x0+w-12,y0+h-12)):
        o.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#e9ebe6" stroke="#b79a4b" stroke-width="2"/>')
    for i in range(19):
        for y,l,yt,an in ((0,BAS[i],-13,'start'),(-10*P,HAUT[i],-10*P+13,'end')):
            o.append(f'<rect x="{i*P-7}" y="{y-7}" width="14" height="14" rx="2" fill="#17181c"/><circle cx="{i*P}" cy="{y}" r="5" fill="#d9b24c"/><circle cx="{i*P}" cy="{y}" r="2.6" fill="#f6e3a1"/>')
            o.append(f'<text transform="translate({i*P+4} {yt}) rotate(-90)" font-size="10.5" fill="#f2f4f7" font-weight="700" text-anchor="{an}">{l}</text>')
    # module WROOM : antenne imprimée + capot métallique
    my,mh=-5*P-74,148
    o.append(f'<rect x="{x0-6}" y="{my}" width="212" height="{mh}" fill="#1c1e23" stroke="#000"/>')
    d=f'M{x0+36},{my+12} H{x0+4} V{my+28} H{x0+30} V{my+44} H{x0+4} V{my+60} H{x0+30} V{my+76} H{x0+4} V{my+92} H{x0+30} V{my+108} H{x0+4} V{my+124} H{x0+36}'
    o.append(f'<path d="{d}" fill="none" stroke="#c9a24a" stroke-width="4"/>')
    o.append(f'<rect x="{x0+46}" y="{my+7}" width="152" height="{mh-14}" rx="4" fill="url(#metal)" stroke="#80858c"/>')
    o.append(txt(x0+122,my+66,'ESP32',20,'#4a4f57',700,'middle')+txt(x0+122,my+86,'WROOM-32',13,'#5b6069',400,'middle')+txt(x0+122,my+104,'WiFi + Bluetooth',10,'#6b7079',400,'middle'))
    # régulateur, puce USB, LED, boutons, prise
    o.append(f'<rect x="196" y="{-5*P-52}" width="26" height="34" fill="#24262b" stroke="#4a4d55"/>')
    o.append(f'<rect x="250" y="{-5*P-20}" width="42" height="42" fill="#26282e" stroke="#8d9096"/>'+txt(271,-5*P+4,'CP2102',9,'#a9adb5',400,'middle'))
    for i in range(6): o.append(f'<rect x="{196+i*9}" y="{-5*P+34}" width="5" height="10" fill="{"#b98d58" if i%2 else "#2f3238"}" stroke="#d8d8d8" stroke-width=".7"/>')
    for y,l in ((-5*P-66,'EN'),(-5*P+66,'BOOT')):
        o.append(f'<rect x="364" y="{y-15}" width="38" height="30" rx="3" fill="#d5d8dc" stroke="#8b9098"/><circle cx="383" cy="{y}" r="9" fill="#26282d"/>'+txt(356,y+4,l,10,'#f2f4f7',700,'end'))
    o.append(f'<rect x="{x0+w-44}" y="{-5*P-26}" width="52" height="52" rx="4" fill="url(#metal)" stroke="#7d828a"/><rect x="{x0+w+2}" y="{-5*P-19}" width="6" height="38" fill="#3a3d43"/>')
    o.append(f'<rect x="318" y="{-5*P-6}" width="14" height="10" rx="2" fill="#5a1d20" stroke="#ddd" stroke-width=".7"/>')
    return ''.join(o)
def tmp36(s=1,legs=30):
    """Boîtier TO-92, face plate devant. Origine : trou de la patte du milieu."""
    b=-legs-52
    o=''.join(f'<path d="M{x*P},0 V{-legs*.45:.0f} L{x*13},{-legs-2}" fill="none" stroke="#a9adb3" stroke-width="4" stroke-linecap="round"/><path d="M{x*P-1},0 V{-legs*.45:.0f} L{x*13-1},{-legs-2}" fill="none" stroke="#eceff2" stroke-width="1.3"/>' for x in(-1,0,1))
    o+=f'<path d="M-29,{b+6} Q-29,{b} -23,{b} H23 Q29,{b} 29,{b+6} V{-legs} H-29 Z" fill="url(#epoxy)" stroke="#000"/><rect x="-23" y="{b+7}" width="46" height="{45-6}" rx="2" fill="#2f3238"/><path d="M-29,{b+6} Q-29,{b} -23,{b} H23 Q29,{b} 29,{b+6} Z" fill="#565b64"/>'
    o+=txt(0,b+24,'TMP36',12.5,'#e3e6ea',700,'middle')+txt(0,b+38,'GT9Z',10,'#c0c4ca',400,'middle')
    return f'<g transform="scale({s})">{o}</g>'
def condo(s=1):
    """Condensateur céramique 104 au pas de 5 mm. Origine : milieu des deux trous."""
    o=''.join(f'<path d="M{x*P},0 V-14 L{x*15},-26" fill="none" stroke="#b4b8be" stroke-width="3.2" stroke-linecap="round"/>' for x in(-1,1))
    o+='<path d="M-19,-20 L-13,-30 H13 L19,-20 Q16,-16 13,-22 H-13 Q-16,-16 -19,-20Z" fill="#b5702a"/><ellipse cx="0" cy="-37" rx="25" ry="18" fill="url(#cer)" stroke="#8d5218"/>'+txt(0,-32,'104',14,'#3d2208',700,'middle')
    return f'<g transform="scale({s})">{o}</g>'
def fiche_usb():
    """Fiche micro-USB, pointe à gauche en 0,0."""
    return ('<rect x="0" y="-15" width="26" height="30" rx="2" fill="url(#metal)" stroke="#7d828a"/><rect x="7" y="-9" width="6" height="4" fill="#5c6067"/><rect x="7" y="5" width="6" height="4" fill="#5c6067"/>'
            '<path d="M24,-23 H66 Q74,-23 78,-12 L98,-9 V9 L78,12 Q74,23 66,23 H24 Q20,23 20,18 V-18 Q20,-23 24,-23Z" fill="#26282d" stroke="#0c0d0f"/>'
            '<path d="M46,-10 V10 M46,-10 L42,-4 M46,-10 L50,-4" stroke="#7b8088" stroke-width="2" fill="none"/>'
            +''.join(f'<rect x="{80+i*5}" y="-9" width="2.5" height="18" fill="#0c0d0f"/>' for i in range(4)))

defs='''<defs>
<g id="h"><rect x="-5" y="-5" width="10" height="10" rx="1.5" fill="#c4c7c0"/><rect x="-3.3" y="-3.3" width="6.6" height="6.6" fill="#34373c"/></g>
<linearGradient id="plast" x2="0" y2="1"><stop stop-color="#fbfbf8"/><stop offset="1" stop-color="#eceee8"/></linearGradient>
<linearGradient id="pcb" x2="1" y2="1"><stop stop-color="#2b2e35"/><stop offset="1" stop-color="#15171b"/></linearGradient>
<linearGradient id="metal" x2="1" y2="1"><stop stop-color="#eef0f2"/><stop offset=".5" stop-color="#b9bec4"/><stop offset="1" stop-color="#dde0e3"/></linearGradient>
<linearGradient id="epoxy" x2="1"><stop stop-color="#17181b"/><stop offset=".5" stop-color="#3a3d44"/><stop offset="1" stop-color="#17181b"/></linearGradient>
<radialGradient id="cer" cx=".35" cy=".3"><stop stop-color="#f0ab5c"/><stop offset="1" stop-color="#c67a2c"/></radialGradient>
<marker id="fl" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10z" fill="#6d4fd0"/></marker>
</defs>'''

