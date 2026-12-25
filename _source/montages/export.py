"""Écrit les montages dans le site : montages/*.svg, montages/programmes/, assets/composants/ et _source/montages.json.
Usage : python3 export.py <racine du site>   (après python3 build.py)"""
import sys, glob, json, os, re, shutil
import moteur as M, build
from proj01 import P01
R=os.path.abspath(sys.argv[1]); O=M.ICI+'/out'; T1=os.environ.get('THERMO','')   # THERMO : dossier du projet 1, si on veut le reprendre
for d in ('montages/programmes','assets/composants'): os.makedirs(f'{R}/{d}',exist_ok=True)
D={}
def prog(n,src): open(f'{R}/montages/programmes/{n}.ino','w',encoding='utf-8').write(src)
for f in sorted(glob.glob(M.ICI+'/proj/p*.py')):
    p=build.fiche(f); m=M.Montage(p); src=M.programme(m); n=f'{p["ch"]:02d}-{p["slug"]}'
    fils=[(a,b,M.NOMC[q[2]]+(', mâle-femelle' if q[3] else '')) for (a,b),q in zip(m.liens,m.fils)]
    for k in m.comps:
        if 'rq' in k: led=k['t']=='led'; fils.append((f'b{k["c"]+(1 if led else 2)}','ligne −',f'résistance {"330 Ω" if led else "10 kΩ"} ({k["lib"]})'))
        if k['t']=='tmp': fils.append((f'b{k["c"]}',f'b{k["c"]+2}','condensateur 100 nF'))
    M_=M.simuler(m,src,f'/tmp/sim/{p["ch"]}'); M.scene(m,M_,p['extrait'])
    D[p['ch']]=dict(genre=p['genre'],quoi=p['quoi'],svg=n+'.svg',prog=n+'.ino',comp=[(m.nm if k=='mm' else m.nf if k=='mf' else q,k) for k,q in m.ach.items()],fils=fils,libs=m.libs,maison=p.get('maison',''),
        formules=[((f'Étape {i} : ' if i else '')+s['ti'],s['f'][1]) for i,s in enumerate(m.E)])
    shutil.copy(f'{O}/svg/{n}.svg',f'{R}/montages/{n}.svg'); prog(n,src)
n='01-'+P01['slug']; D[1]={k:P01[k] for k in('genre','quoi','comp','fils','libs','maison','formules')}|dict(svg=n+'.svg',prog=n+'.ino')
if T1:
    s=open(T1+'/montage_thermometre.svg',encoding='utf-8').read(); assert '25,90' in s
    open(f'{R}/montages/{n}.svg','w',encoding='utf-8').write(s.replace('Σ (quantité × prix) = 25,90 €','nombre de pièces = Σ quantités = 10'))
    prog(n,open(T1+'/thermometre_connecte/thermometre_connecte.ino',encoding='utf-8').read())
noms={}
for k,(nom,sorte) in M.PIECES.items():
    if sorte=='dessin':
        noms[k]=(nom,k+'.svg'); open(f'{R}/assets/composants/{k}.svg','w',encoding='utf-8').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 114 104"><defs><radialGradient id="cer" cx=".35" cy=".3"><stop stop-color="#f0ab5c"/><stop offset="1" stop-color="#c67a2c"/></radialGradient></defs>{M.vignette(k)}</svg>')
    else: noms[k]=(nom,k+'.jpg'); shutil.copy(f'{M.ICI}/img/{k}.jpg',f'{R}/assets/composants/{k}.jpg')
json.dump(dict(pieces=noms,montages=dict(sorted(D.items()))),open(f'{R}/_source/montages.json','w',encoding='utf-8'),ensure_ascii=False)
print(len(D),'montages exportés')
