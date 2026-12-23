"""variants.py SOURCE:SCRIPT ... - language forms and optional sets. It switches a language or a feature on, looks which glyphs of a text come out as others, and notes the pairs.
A set is kept if swapping glyph for glyph explains what is seen. Adds 'langs' and 'opt' to sol/SOURCE_SCRIPT.json"""
from place import *; from langs import ask
LT={'ur':'URD ','sd':'SND ','ks':'KSH ','ku':'KUR ','rhg':'ROH ','mr':'MAR ','ne':'NEP ','ksw':'KSW ','sat':'SAT ','sa':'SAN '}
FE='salt ss01 ss02 ss03 ss04 ss05 ss06 ss07 ss08 ss09 ss10 cv01 cv02 cv03 cv04 cv05 cv06 cv07 cv08 cv09 cv10 dlig pnum case'.split()
def pairs(s,T,base,ch):
    P=defaultdict(Counter); odd=0; n=0
    for t in T:
        a=base[t]; b=[s.o[q[0]] for q in ask(s.S.sh,t,*ch)]
        if a==b: [P[g].update([g]) for g in a]; continue
        n+=1
        if len(a)!=len(b): odd+=1; continue
        for x,y in zip(a,b): P[x][y]+=1
    pairs.seen=P
    if not n: return None
    m={a:c.most_common(1)[0][0] for a,c in P.items()}; m={a:b for a,b in m.items() if a!=b and a in s.ink and b in s.ink}; good=0
    for t in T:
        a=base[t]; b=[s.o[q[0]] for q in ask(s.S.sh,t,*ch)]
        if a!=b: good+=[m.get(g,g) for g in a]==b
    return m,good/n,n
def go(a):
    n,sc=a.split(':'); s=load(n,sc); R=random.Random(3); J='\u200d'; T=[chr(c) for c in s.cs]+[J*i+chr(c)+J*j for c in s.cs for i in(0,1) for j in(0,1) if i+j]+[t for t in s.texts(4000,6000)[:40000]]+[s.plain(R) for _ in range(6000)]; T=[t for t in dict.fromkeys(T) if t]; base={t:[s.o[q[0]] for q in ask(s.S.sh,t,'und')] for t in T}; langs={}; opt={}; say=[]
    for l,tag in LT.items():
        r=pairs(s,T,base,(l,))
        if r and r[1]<.9:      # letters and figures that change by themselves; what else happens round them follows from the source's own gaps
            few=[t for t in T if len(t.strip(J))==1]; all_=pairs.seen; r=pairs(s,few,base,(l,)); had={g for q in base.values() for g in q}
            if r: r[0].update({x:y for x,c in all_.items() for y in c if len(c)==1 and x!=y and y not in had and x in s.ink and y in s.ink})      # half and joined forms that this language always changes
        if r: say.append((l,len(r[0]),round(r[1],3),r[2])); r[0] and langs.__setitem__(tag,r[0])
    for f in FE:
        r=pairs(s,T,base,('und',{f:1}))
        if r: say.append((f,len(r[0]),round(r[1],3),r[2])); r[0] and r[1]>.75 and opt.__setitem__(f,r[0])
    return n,sc,langs,opt,say
if __name__=='__main__':
    from multiprocessing import Pool as MP
    with MP(2) as m:
        for n,sc,langs,opt,say in m.imap_unordered(go,sys.argv[1:],1):
            book.dump(dict(langs=langs,opt=opt),f'/home/claude/w/rules/var/{n}_{sc}.json'); print(n,sc,say,flush=True)
