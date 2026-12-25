#!/usr/bin/env python3
"""Usage : python3 build.py [numéros] ; écrit out/svg et out/programmes."""
import sys, os, glob, importlib.util, html, json
import moteur as M
def fiche(f):
    s=importlib.util.spec_from_file_location('f',f); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.P
def faire(p):
    m=M.Montage(p); src=M.programme(m); nom=p['slug'].replace('-','_'); r=f'{M.ICI}/out'; dd=f'{r}/programmes/{p["ch"]:02d}_{nom}'
    os.makedirs(dd,exist_ok=True); open(f'{dd}/{p["ch"]:02d}_{nom}.ino','w').write(src)
    net=[l.strip() for l in src.split('\n')]
    for l in p['extrait']:
        assert len(l)<=44,(p['ch'],'extrait trop long',l)
        if not l.strip().startswith('//') and '...' not in l and l.strip() not in net: print('  extrait absent du programme',p['ch'],l)
    assert len(p['extrait'])<=11
    e=M.simuler(m,src,f'/tmp/sim/{p["ch"]}'); svg=M.scene(m,e,p['extrait'])
    os.makedirs(f'{r}/svg',exist_ok=True); 
    f=f'{p["ch"]:02d}-{p["slug"]}'; open(f'{r}/svg/{f}.svg','w').write(svg)
    return dict(ch=p['ch'],f=f,titre=p['titre'],genre=p['genre'],ach=m.ach,mm=m.nm,mf=m.nf,etapes=len(m.E),duree=m.T)
if __name__=='__main__':
    n=[int(a) for a in sys.argv[1:]]; R=[]
    for f in sorted(glob.glob(M.ICI+'/proj/p*.py')):
        if n and int(f[-5:-3]) not in n: continue
        R.append(faire(fiche(f)))
    if not n: json.dump(R,open(M.ICI+'/out/resume.json','w'),ensure_ascii=False)
    print(len(R),'montages')
