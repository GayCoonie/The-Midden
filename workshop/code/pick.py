"""pick.py - chooses which symbols are painted whole (whole.py apply does it): solid shapes, triangle-headed arrows, and whatever the pen path still gets wrong. Line drawings stay strokes. Writes out/whole_pick.json."""
import sys,json,re
import numpy as np,cv2
from collections import defaultdict
from ucd import *; from where import table; from store import O,unpack,skb
import mendall as MA, mend as MD
W,_=table(); J=json.load(open(O+'whole.json'))
SYMB={'Arrows','Mathematical Operators','Miscellaneous Technical','Control Pictures','Geometric Shapes','Miscellaneous Symbols','Dingbats','Miscellaneous Mathematical Symbols-A','Miscellaneous Mathematical Symbols-B','Supplemental Arrows-A','Supplemental Arrows-B','Supplemental Mathematical Operators','Miscellaneous Symbols and Arrows','Geometric Shapes Extended','Supplemental Arrows-C','Ornamental Dingbats','Miscellaneous Symbols and Pictographs','Emoticons','Transport and Map Symbols','Alchemical Symbols','Chess Symbols','Supplemental Symbols and Pictographs','Symbols and Pictographs Extended-A','Symbols for Legacy Computing','Musical Symbols','Miscellaneous Symbols Supplement','Aegean Numbers','Ancient Symbols','Phaistos Disc','Counting Rod Numerals','Tai Xuan Jing Symbols','Yijing Hexagram Symbols','Domino Tiles','Mahjong Tiles','Playing Cards'}
PICT={'Miscellaneous Symbols and Pictographs','Emoticons','Transport and Map Symbols','Supplemental Symbols and Pictographs','Symbols and Pictographs Extended-A','Musical Symbols','Phaistos Disc','Ancient Symbols','Counting Rod Numerals'}
FRAMED={'Domino Tiles','Mahjong Tiles','Playing Cards'}
def shape(ps):
    a=np.concatenate([np.asarray([(p[0],p[1]) for p in c],float) for c in ps]); lo=a.min(0)-20; hi=a.max(0)+20; k=min(.35,420/max(hi-lo)); w=int((hi[0]-lo[0])*k)+2; h=int((hi[1]-lo[1])*k)+2; A=MD.raster(ps,lo[0],hi[1],w,h,k); D=cv2.distanceTransform(A,cv2.DIST_L2,5); on=(cv2.dilate(D,np.ones((3,3),np.uint8))==D)&(D>.8); T=float(np.median(D[on])) if on.any() else 1.; r=max(1.5*T,1.6); core=(D>r).astype(np.uint8); op=(cv2.distanceTransform(1-core,cv2.DIST_L2,5)<r).astype(np.uint8)&A if core.any() else core
    return T/k,float(D.max()/T),float(op.sum()/max(1,A.sum()))
# families are treated alike: plain arrows, pointing hands and draughtsmen stay strokes, the four dashed arrows are painted
STROKED=set(range(0x2190,0x21E0))|set(range(0x21E4,0x2200))|{0x2942,0x2943,0x2944}|set(range(0x261C,0x2620))|set(range(0x26C0,0x26C4))|set(range(0x13000,0x13460)); PAINTED={0x21E0,0x21E1,0x21E2,0x21E3}
if __name__=='__main__':
    src={}; P=defaultdict(list); why={}
    for c in GRAPHIC:
        if c not in W or c in STROKED: continue
        s,k=W[c]; r=J.get(s,{}).get(str(k)); sym=block(c) in SYMB
        if not sym and not(r and r[0]+r[2]>=1.5): continue
        if s not in J or s in('xegy',): continue
        if s not in src: src[s]=MA.load(s)[1]
        ps=src[s](k)
        if not ps: continue
        T,ratio,share=shape(ps); bad=(r[0]+r[2]) if r else 0; b=block(c); n=NAME[c]; key=(round(T,1),round(ratio,2),round(share,2),round(bad,2))
        if b.startswith(('Cuneiform','Early Dynastic','Ugaritic','Old Persian','Znamenny')): continue
        if not sym:
            if share>=.6 and bad>=4.6 and b!='Letterlike Symbols': P[s].append(k); why[c]=(*key,'solid')
            continue
        if b in FRAMED: continue
        arrow='ARROW' in n and ratio>=1.38 and T>=48 and not re.search('WHITE|OUTLINE|SHADOWED|CIRCLED|SQUARED|ENVELOPE|HEART|BOW|TWISTED',n)
        lim=.72 if b in PICT else .45
        yes='arrow' if arrow else 'solid' if share>=lim else 'shape' if b=='Geometric Shapes Extended' and T>=24 else 'wrong' if bad>=(1.5 if b in PICT else .7) and share>=.2 else ''
        if c in PAINTED: yes='shape'
        if yes: P[s].append(k); why[c]=(*key,yes)
    json.dump({s:sorted(set(v)) for s,v in P.items()},open(O+'whole_pick.json','w')); json.dump({str(c):v for c,v in why.items()},open(O+'whole_why.json','w')); print({s:len(set(v)) for s,v in P.items()},len(why)); from collections import Counter; print(Counter(block(c) for c in why).most_common(30)); print(Counter(v[4] for v in why.values()))
