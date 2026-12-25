"""python3 voir.py sortie.png chapitres... : planche des écrans simulés"""
import sys; from PIL import Image,ImageDraw
import glob,build,moteur as M
W=[]
for c in sys.argv[2:]:
    p=build.fiche(f'proj/p{int(c):02d}.py'); m=M.Montage(p); W.append((c,M.simuler(m,M.programme(m),f'/tmp/sim/{c}')))
n=max(len(e) for _,e in W); I=Image.new('RGB',(n*268,len(W)*150),'#446'); d=ImageDraw.Draw(I)
for y,(c,E) in enumerate(W):
    for x,e in enumerate(E):
        im=Image.new('L',(128,64)); im.putdata([255*(ch=='1') for l in e['img'] for ch in l]); I.paste(im.resize((256,128)),(x*268+6,y*150+16)); d.text((x*268+6,y*150+2),f"{c}.{x+1} {({k:v for k,v in e['sorties'].items()})}",fill='white')
I.save(sys.argv[1])
