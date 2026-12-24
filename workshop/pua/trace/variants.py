"""variants.py - standardized variants (own letter again, or its other form) and the mirrored signs"""
import pickle; from render import *; import parts
from letters2 import MOVED
from ucd import NAME
N={v:k for k,v in NAME.items()}; LG=str.maketrans({'ﬀ':'FF','ﬁ':'FI','ﬂ':'FL','ﬃ':'FFI','ﬄ':'FFL'})
full=lambda c:(ROW[c]['name'].translate(LG).upper(),ROW[c]['note'].translate(LG).upper())
def base(c):
    n,t=full(c)
    for x in (n,(n+' '+t).strip()):
        u=N.get(re.sub(r'^REVERSED ','',x))
        if u: return u
    return {0x101419:0x223F,0x101459:0x22F5,0x10145A:0x22F8,0x10145B:0x22F9,0x101461:0x27D3,0x101462:0x27D4,0x101482:0x2A17,0x101488:0x2A1E,0x10148C:0x2A24,0x10148D:0x2A26,0x10148E:0x2A29,0x101497:0x2A70,0x10149E:0x2A87,0x10149F:0x2A88,0x1014AD:0x2AB1,0x1014AE:0x2AB2,0x1014CF:0x221A,0x10146A:0x29C2,0x10146B:0x29C3,0x10146D:0x29CE}.get(c)
MI=[c for c in sorted(BY) if ROW[c]['block']=='Mirrored Glyphs' and c not in MOVED]
VA=[c for c in sorted(BY) if ROW[c]['block']=='Standardized Variants' and c not in MOVED]
# plain names here need the real character looked at, so these are traced from the chart instead
TR=set(list(range(0xF0000,0xF001A))+list(range(0xF0020,0xF0044)))
OWN={}
MB={c:base(c) for c in MI}; USE={}
CS=VA+MI
VB={c:int(re.search(r'\(U\+([0-9A-F]{4,6})',ROW[c]['note'])[1],16) for c in VA}
def one(st,c):
    if c in OWN: return OWN[c](st)
    if c in VB and c not in TR: return copy(st,VB[c])
    if c in MB and MB[c] and MB[c] in __import__('fam').CM[st] and c not in SUS: return mirrored(st,MB[c])
    return sign(st,c)
SUS=set()
def table(st,cs=None): return {c:one(st,c) for c in (cs or CS)}
if __name__=='__main__':
    P='/tmp/pua/trv.pkl'
    if os.path.exists(P): parts._tr.update(pickle.load(open(P,'rb')))
    presign([c for c in CS if c in TR or (c in MB and not MB[c])]); D={st:table(st) for st in 'WR'}; pickle.dump(parts._tr,open(P,'wb'))
    W=inked('W',D['W'],'vr'); R=inked('R',D['R'],'vr'); pickle.dump((CS,W,R),open('/tmp/pua/v1.pkl','wb')); print(len(CS),['%X'%c for c in MI if not MB[c]])
