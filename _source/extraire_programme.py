#!/usr/bin/env python3
"""Extrait du livre les tableaux « Station 2 — Ouverture » (lycée, licence, master) de chaque chapitre.

Écrit _source/programme.json, lu par build.py (section « Au programme » de chaque projet).
À relancer à chaque nouvelle version du livre : python3 extraire_programme.py (depuis _source/).
Nécessite pdfplumber (pip install pdfplumber).
"""
import collections, html, json, logging, pathlib, re

import pdfplumber

logging.disable(logging.WARNING)
SRC = pathlib.Path(__file__).resolve().parent
import importlib.util
_spec = importlib.util.spec_from_file_location("build", SRC / "build.py")
build = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(build)
PDF = SRC.parent / "livre" / build.LIVRE
t11 = [0] + [build.CHAPTERS[n][1] for n in sorted(build.CHAPTERS)] + [build.CHAPTERS[32][2] + 2]
pdf = pdfplumber.open(str(PDF))
HDR={'Seconde':'lycee','L1':'licence','M1':'master'}
STARTS=('Algèbre','Logique','Analyse','Géométrie','Mesure','Morphisme')
def page_lines(page):
    ws=page.extract_words(extra_attrs=['size'],keep_blank_chars=False)
    ws=[w for w in ws if w['top']<page.height-45]
    lines=[]
    for w in sorted(ws,key=lambda w:w['bottom']):
        for L in lines:
            if abs(L['b']-w['bottom'])<1.0 and abs(L['s']-w['size'])<1.2: L['w'].append(w); break
        else: lines.append({'b':w['bottom'],'w':[w],'s':w['size']})
    for L in lines: L['s']=max(x['size'] for x in L['w'])
    mains=[]; smalls=[]
    for L in lines:
        sup=[M for M in lines if M is not L and 0<M['b']-L['b']<=5 and L['s']<0.92*M['s']]
        sub=[M for M in lines if M is not L and 0<L['b']-M['b']<=3.5 and L['s']<0.92*M['s']]
        if sup: smalls.append((L,'sup',min(sup,key=lambda M:M['b']-L['b'])))
        elif sub: smalls.append((L,'sub',min(sub,key=lambda M:L['b']-M['b'])))
        else: mains.append(L)
    for L in mains:
        for w in L['w']: w['line']=L['b']
    for L,kind,M in smalls:
        while M not in mains:
            M=next((m for (l,k,m) in smalls if l is M),None)
            if M is None: break
        if M is None: continue
        for w in L['w']:
            w['kind']=kind; w['line']=M['b']; M['w'].append(w)
    for L in mains: L['w'].sort(key=lambda w:w['x0'])
    mains.sort(key=lambda L:L['b'])
    return mains
def cell_text(ws):
    out=''; prev=None
    for w in ws:
        t=html.escape(w['text'],quote=False)
        if w.get('kind'): t=f"<{w['kind']}>{t}</{w['kind']}>"
        glue = '' if prev is not None and prev['line']==w['line'] and w['x0']-prev['x1']<1.0 else ' '
        out += ('' if not out else glue) + t
        prev=w
    return out
res={}
for ch in range(1,33):
    inside=False; sec=None; cols=None; tables={}; titre=None; ferme=False; dernier=(0,0)
    for pi in range(t11[ch],t11[ch+1]):
        for L in page_lines(pdf.pages[pi]):
            lw=L['w']; s=' '.join(w['text'] for w in lw)
            if s.startswith('Station 2'): inside=True; titre=s.split('—',1)[1].strip(); taille=L['s']; intro=[]; page=pi; continue
            if inside and sec is None and s != 'Lycée' and not s.startswith('Thème'):
                if abs(L['s']-taille)<0.3 and not intro: titre+=' '+s
                else: intro.append(s)
                continue
            if s.startswith('Station 3'): inside=False; continue
            if not inside: continue
            if lw[0]['text']=='Thème' and len(lw)>1 and lw[1]['text'] in ('Seconde','L1','L2','M1'):
                key=HDR.get(lw[1]['text'],'licence')
                if lw[1]['text']=='L2':
                    l1=[w for L2 in page_lines(pdf.pages[pi]) for w in L2['w'] if w['text']=='L1' and abs(L2['b']-L['b'])<14]
                    lw=[lw[0]]+l1[:1]+lw[1:]
                starts=[lw[0]['x0']]; names=[[lw[0]['text']]]
                for a,b in zip(lw,lw[1:]):
                    if b['x0']-a['x1']>8: starts.append(b['x0']); names.append([b['text']])
                    else: names[-1].append(b['text'])
                cols=starts
                if key!=sec: sec=key; tables[sec]={'cols':[' '.join(n) for n in names],'rows':[]}
                if key=='licence': tables[sec]['cols'][1]='L1 ou prépa 1re année'
                ferme=False; dernier=(pi,None)
                continue
            if lw[0]['text']=='Thème': continue
            if s in ('L1 ou prépa 1re','année','L1 ou prépa 1re année','L1 ou prépa 1re année L2 L3'): continue
            if re.match(r'^(Lycée|Licence \(|Master \()',s): continue
            if sec is None or ferme: continue
            rows=tables[sec]['rows']
            # fin du tableau : grand blanc après la ligne « Morphisme » (le texte qui suit n'en fait pas partie)
            if rows and ' '.join(w['text'] for w in rows[-1][0]).startswith('Morphisme') and dernier[0]==pi and dernier[1] is not None and L['b']-dernier[1]>16:
                ferme=True; continue
            dernier=(pi,L['b'])
            cells=[[] for _ in cols]
            for w in lw:
                ci=0
                for i,x in enumerate(cols):
                    if w['x0']>=x-4: ci=i
                cells[ci].append(w)
            rows=tables[sec]['rows']
            first=' '.join(w['text'] for w in cells[0])
            if first.startswith(STARTS) or not rows: rows.append([[] for _ in cols])
            for i,c in enumerate(cells): rows[-1][i]+=c
    for k,t in tables.items():
        t['rows']=[[cell_text(c) for c in r] for r in t['rows']]
        for r in t['rows']:
            for i,c in enumerate(r):
                c=re.sub(r'</(sup|sub)>\s?<\1>','',c)
                r[i]=c
    res[ch]={'titre':titre,'page':page,'intro':' '.join(intro),'tables':tables}
(SRC / "programme.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(res), "chapitres extraits dans programme.json")
