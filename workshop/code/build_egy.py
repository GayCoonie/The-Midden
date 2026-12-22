"""build_egy.py - Egyptian Hieroglyphs Extended-A: New Gardiner (OFL) first, Aegyptus 6.17 (free for any use) for the signs it lacks, six composed here."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import json,re,subprocess,sys
import numpy as np
from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen
from outl import *; from skb import *; from ucd import *
from build_extra_rref import rref
O='/home/claude/w/out/'; A='/home/claude/w/src/extra/ancient/x/usr/share/fonts/truetype/ancient-scripts/AegyptusR_hint.ttf'; NG='/home/claude/w/src/eg_newgardiner/fonts/NewGardiner.ttf'; NC='/home/claude/w/src/eg_newgardiner/fonts/NewGardinerNonCore.ttf'
BASE='/home/claude/w/src/noto/megamerge/NotoSansHistorical-Regular.ttf'
def bnd(f):
    gs=f.getGlyphSet(); cm=f.getBestCmap(); k=1000/f['head'].unitsPerEm
    def g(c):
        if c not in cm: return None
        p=BoundsPen(gs); gs[cm[c]].draw(p); return None if not p.bounds else tuple(v*k for v in p.bounds)+(gs[cm[c]].width*k,)
    return g
fb,fn,fa=TTFont(BASE),TTFont(NG),TTFont(A); fnc=TTFont(NC); B,N1,A1=bnd(fb),bnd(fn),bnd(fa)
rn=[];ra=[];ba=[]
for c in range(0x13000,0x13430):
    b,n,a=B(c),N1(c),A1(c)
    if b and n: rn.append(((b[3]-b[1])/max(1,n[3]-n[1]),(b[2]-b[0])/max(1,n[2]-n[0])))
    if b and a: ra.append(((b[3]-b[1])/max(1,a[3]-a[1]),(b[2]-b[0])/max(1,a[2]-a[0])))
    if b: ba.append((b[1],b[3],b[4]-(b[2]-b[0])))
print('scale to base block: NewGardiner',np.median(rn,0).round(3),'Aegyptus',np.median(ra,0).round(3),'base bottom/top/bearing',np.median(ba,0).round(1),len(rn),len(ra))
kn=float(np.median(rn)); ka=float(np.median(ra))
ok={int(k):v for k,v in json.load(open(O+'egy_aeg.json')).items()}; U={}
for l in open('/home/claude/w/data/Unikemet.txt',encoding='utf8'):
    if l.startswith('U+'):
        a=l.rstrip('\r\n').split('\t'); U.setdefault(int(a[0][2:],16),{})[a[1]]=a[2]
go={g.upper():g for g in fa.getGlyphOrder()}
for c in json.load(open(O+'egy_rest.json')):
    h=U[c].get('kEH_HG','').upper()
    if h.startswith('AA') and 'J'+h[2:] in go: ok[c]='J'+h[2:]
xs=in_block('Egyptian Hieroglyphs Extended-A'); recs={'n':[],'a':[]}; how={}; left=[]
def add(f,g,c,k,w):
    gs=f.getGlyphSet() if not hasattr(f,'_gs') else f._gs; f._gs=gs; u=1000/f['head'].unitsPerEm*k; p=polys(gs,g,u); X=[x for q in p for x,_,_ in q]; Y=[y for q in p for _,y,_ in q]
    dy=-min(Y) if min(Y)<0 or min(Y)<40 else 0; dx=70-min(X); recs[w].append((c,[[(x+dx,y+dy,v) for x,y,v in q] for q in p],max(X)-min(X)+140)); how[c]={'n':'New Gardiner','a':'Aegyptus '+g}[w]
cn,cc=fn.getBestCmap(),fnc.getBestCmap()
for c in xs:
    if c in cn: add(fn,cn[c],c,kn,'n')
    elif c in cc: add(fnc,cc[c],c,kn,'n')
    elif c in ok: add(fa,go[ok[c].upper()],c,ka,'a')
    else: left.append(c)
print({k:len(v) for k,v in recs.items()},'left',[hex(c) for c in left])
store={}; raw=[]
for w,r in recs.items():
    rr=rref(r,140); print(w,'rref',round(rr,1)); raw+=[packpoly(c,p,a,rr,2) for c,p,a in r]; write_skb('/tmp/g0.skb',raw[-len(r):]); subprocess.run(['./skel','/tmp/g0.skb','/tmp/g1.skb'],check=True); store.update(read_skb('/tmp/g1.skb'))
write_skb(O+'raw_xegy.skb',raw)
if 'raw' in sys.argv: sys.exit()
write_skb(O+'sk_xegy.skb',[store[c] for c in sorted(store)]); json.dump({str(k):v for k,v in how.items()},open(O+'egy_how.json','w')); print('stored',len(store))
