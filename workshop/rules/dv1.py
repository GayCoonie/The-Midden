from bb import *; from ucd import *; from collections import Counter,defaultdict
S,t=source('liv'); o=t.getGlyphOrder(); cm=t.getBestCmap(); J='\u200d'; H='\u094d'; NU='\u093c'; blank={t.getGlyphID(cm[0x200d]),t.getGlyphID(cm[0x200c])}
out=lambda s,**k: [o[g] for g,*_ in S(s,**k) if g not in blank]
C=[chr(c) for c in list(range(0x915,0x93a))+list(range(0x958,0x960))+list(range(0x978,0x980)) if c in cm]; print(len(C))
print('C',Counter(len(out(c)) for c in C),[ (c,out(c)) for c in C if out(c)!=[cm[ord(c)]]][:10]); print('nukta',[(c,out(c+NU)) for c in C[:6]]); print('half',[(c,out(c+H+J)) for c in C[:6]],Counter(len(out(c+H+J)) for c in C)); print('halant',[out(c+H) for c in C[:3]])
print('reph',out('र्क'),'rakar',[out(c+H+'र') for c in C[:12]]); n=Counter(); ex=defaultdict(list)
for a in C:
    for b in C:
        r=out(a+H+b); h=out(a+H+J); k='lig' if len(r)==1 else 'half+C' if r==h+out(b) else 'reph' if a=='र' else 'other'; n[k]+=1; ex[k].append((a+b,r))
print(n,{k:v[:8] for k,v in ex.items()})
M=[chr(c) for c in list(range(0x93e,0x94d))+[0x93a,0x93b,0x94e,0x94f,0x955,0x956,0x957,0x962,0x963,0x902,0x901,0x903,0x900]]; 
for m in M: 
    v=Counter(tuple(g for g in out(c+m) if g!=out(c)[0]) for c in C); print('%X'%ord(m),v.most_common(5))
