"""polish.py SOURCE:SCRIPT ... - one or two more layers of rules for scripts whose rules still get some real words wrong, or syllables with rarer signs in them. The words are weighed up, and tens of thousands of other texts make sure that nothing else changes for the worse"""
import sys,os,book; from place import *; import learn
def polish(n,sc,rounds=3,say=print):
    s=load(n,sc); p=SOLD+f'{n}_{sc}.json'; d=book.load(p); way=str(d['hist'][0][0]) if d['hist'] else ''; learn.SPLIT='cut apart' in way or sc in KINS; learn.OUT='left as it was' not in way or sc in KINS; learn.KIN.clear(); sc in KINS and kin(s)
    W=s.words(); R=random.Random(2024); RT=random.Random(4711); new=lambda R,n:[t for t in (s.plain(R) if k%2 else s.cluster(R) if s.K['H'] and sc!='Tibt' and k%4 else tib(R) if sc=='Tibt' and k%4 else s.rnd(R) for k in range(n)) if t]
    T=new(R,36000); TE=new(RT,8000); T+=[s.ordered(R) for _ in range(40000)]; TE+=[s.ordered(RT) for _ in range(8000)]; cutp=s.late=='pres' and sc in INDIC; N=s.build(); z=(lambda v: tuple(g.replace('.narrow','') for g in v)) if sc=='Tibt' else (lambda v: v)      # Tibetan vowel signs have a slightly narrower twin: which one comes out does not matter here
    sco=lambda N,X: sum(z(N.v(t))==z(s.S.v(t)) for t in X)/max(1,len(X)); w,e=sco(N,W) if W else 1,sco(N,TE); out=[(round(w,4),round(e,4))]
    for it in range(rounds):
        if w==e==1: break
        P=[]; bits=lambda t: s.cut(t) if cutp else [t]
        for X,f in ((W,1),(T,0)):
            for t in X:
                for q in bits(t):
                    x,g=N.g(q),s.S.k(q); ok=z(N.v(q))==z(s.S.v(q)); P+=[(x,x)] if ok else [(x,g)]*(14 if f else 1)
        r=learn.learn(P)
        if not r: break
        old=s.layers; s.layers=old+[r]; M=s.build(); a,b=sco(M,W) if W else 1,sco(M,TE); out.append((round(a,4),round(b,4),len(r)))
        if a+.5*b<=w+.5*e or b<e-.0015: s.layers=old; break
        N,w,e=M,a,b
    if len(s.layers)>len(d['layers']): d['layers']=s.layers; book.dump(d,p)
    say(n,sc,len(W),'words; words right, other texts right, new rules:',out,flush=True)
if __name__=='__main__':
    with __import__('multiprocessing').Pool(int(os.environ.get('JOBS',4))) as P: P.starmap(polish,[tuple(a.split(':')) for a in sys.argv[1:]],1)
