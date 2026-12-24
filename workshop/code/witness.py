"""witness.py - for every character: what was its finished drawing held against? Reads the results of the comparing scripts and writes out/witness.json {code point: number in KIND}. pagedata.py puts it into the coverage table."""
import json,pickle
from collections import Counter
from ucd import *; from where import table,isproc
O='/home/claude/w/out/'
KIND=['Unifont by eye','Unifont by program','Unifont or regional forms or parts by program','Noto Serif Tangut by program','Unicode chart by program','only its own source outline by program','nothing','nothing (drawn by rule)','nothing (blank by definition)']
def build():
    W,_=table(); w={}; L=lambda f: json.load(open(O+f+'.json')); seal=L('seal_how'); jur={int(k):v for k,v in L('jur_how').items()}
    for r in L('unicheck'): w[r[2]]=1
    for r in L('eastcheck'): w[r[0]]=1 if r[3]=='hangul' else 3
    for r in L('egycheck'): w[r[2]]=4 if r[3]!='composed' else 6
    for f in ('/tmp/hanqa.pkl','/tmp/hanqa30000.pkl'):
        cnt,reg,pred,far=pickle.load(open(f,'rb'))
        for c in {*reg,*pred,*far}: w[c]=2
    for r in L('corecheck'): w[r[2]]=0
    traced={'liv','his','sealx','xegy','xkhi','xMusic','xScheh','xKirat','xGurung','xOlOnal','xBeria','xfLeg','xfSym','xfChess','Shorthand'}
    for c in GRAPHIC:
        if c not in W or c in(0x2800,0x13441,0x13442) or CAT[c]=='Zs' and c!=0x1680: w[c]=8; continue
        s,k=W[c]
        if s=='proc': w[c]=7; continue
        if s=='xpx' or s=='xjur' and jur[c]=='Unifont' or s=='sealx' and str(c) in seal: w[c]=6; continue       # Unifont's own dots are no second opinion
        if c not in w: w[c]=5 if s in traced or s.startswith('Noto') else 6
    json.dump(w,open(O+'witness.json','w')); return w,W
if __name__=='__main__':
    w,W=build(); n=Counter(w[c] for c in GRAPHIC); print(len(GRAPHIC),sum(n.values()))
    for k,m in sorted(n.items()): print(f'{m:7d}  {KIND[k]:58s}',Counter(block(c) for c in GRAPHIC if w[c]==k).most_common(7))
