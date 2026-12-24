"""changed.py OLD_FOLDER [NEW_FOLDER] - which characters look different in two builds of the fonts? Compares the outline bytes of every encoded glyph, volume by volume.
Writes out/changed.json: {family: [code points]}. For a glyph that is made of other glyphs, those are compared too."""
import sys,json,struct
from collections import Counter
from fontTools.ttLib import TTFont
from ucd import *
VN=['','Old','HanA','HanB','HanC','Signs']; O='/home/claude/w/out/'
def raw(p):
    f=TTFont(p,lazy=True); o=f.getGlyphOrder(); gid={n:i for i,n in enumerate(o)}; loca=f['loca']; g=f.reader['glyf']; hm=f['hmtx'].metrics
    def get(i,deep=0):
        d=g[loca[i]:loca[i+1]]
        if len(d)<10 or struct.unpack('>h',d[:2])[0]>=0 or deep>3: return d
        out=[d]; p=10
        while True:
            fl,k=struct.unpack('>HH',d[p:p+4]); out.append(get(k,deep+1)); p+=4+(4 if fl&1 else 2)+(2 if fl&8 else 4 if fl&64 else 8 if fl&128 else 0)
            if not fl&32: return b''.join(out)
    return {c:(get(gid[n]).rstrip(b'\0'),hm[n][0]) for c,n in f.getBestCmap().items() if c in GSET}
if __name__=='__main__':
    old=sys.argv[1]; new=sys.argv[2] if len(sys.argv)>2 else '/home/claude/w/fonts'; from where import table; W,_=table(); R={}
    for fam in ('Wodewose','Wuduwasa','Ringmend'):
        L=[]; n=0
        for v in VN:
            a,b=raw(f'{old}/{fam}{v}-Regular.ttf'),raw(f'{new}/{fam}{v}-Regular.ttf'); n+=len(b); L+=[c for c in b if a.get(c)!=b[c]]
        R[fam]=sorted(L); print(fam,'characters',n,'changed',len(L)); print('  ',Counter(W.get(c,('?',))[0] for c in L).most_common(40))
    json.dump(R,open(O+'changed.json','w'))
