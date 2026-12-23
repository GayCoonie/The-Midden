"""for every script in the six files: how often two characters together give something else than side by side"""
from bb import *; import json,random,time; from multiprocessing import Pool; from ucd import *
INV=json.load(open('/home/claude/w/rules/inv.json')); _c={}
def src(n):
    if n not in _c: _c[n]=source(n)
    return _c[n]
def job(a):
    s,v,sc,cs=a; S,t=src(s); R=random.Random(1); blank={t.getGlyphID(g) for c,g in t.getBestCmap().items() if CAT.get(c) in('Cf','Mn') and c in(0x200c,0x200d,0x200b,0xfe00,0x34f)}
    hm=t['hmtx'].metrics; o=t.getGlyphOrder(); k=1000/t['head'].unitsPerEm; adv=[round(hm[g][0]*k) for g in o]
    X=[(x,y) for x in cs for y in cs] if len(cs)<=130 else [(R.choice(cs),R.choice(cs)) for _ in range(16000)]
    one={c:S(chr(c)) for c in cs}; g1={c:[q[0] for q in r] for c,r in one.items()}; sub=pos=kern=0; seen=set()
    for x,y in X:
        r=S(chr(x)+chr(y)); g=[q[0] for q in r]; seen.update(g)
        sub+=g!=g1[x]+g1[y] and g!=g1[y]+g1[x]; pos+=any(abs(q[3])+abs(q[4])>0 for q in r); kern+=any(q[2]!=adv[q[0]] and adv[q[0]]>0 for q in r)
    m=sum(CAT.get(c,'')[0]=='M' for c in cs); own=sum(len(g)!=1 for g in g1.values())
    return s,v,sc,len(cs),m,round(100*sub/len(X),1),round(100*pos/len(X),1),round(100*kern/len(X),1),len(seen),own
if __name__=='__main__':
    t0=time.time(); J=[(k.split('|')[0],int(k.split('|')[1]),sc,cs) for k,d in INV.items() for sc,cs in d.items() if not k.startswith('NotoSansDupl') and not k.startswith('NotoSansSignW')]; J.sort(key=lambda j:-len(j[3]))
    with Pool(4) as p: R=p.map(job,J,1)
    json.dump(R,open('/home/claude/w/rules/probe.json','w')); print('source, volume, script, characters, marks, % pairs that change shape, % moved, % kerned, glyphs seen'); 
    for r in sorted(R,key=lambda r:(r[5]>0,r[6]>0,r[7]>0,r[5])): print(*r)
    print(round(time.time()-t0,1))
