"""polish.py SOURCE:SCRIPT ... - one or two more layers of rules for scripts whose rules still get some real words wrong, or syllables with rarer signs in them. The words and the syllables of common letters are weighed up, and tens of thousands of other texts make sure that nothing else changes for the worse"""
import sys,os,book; from place import *; import learn
def polish(n,sc,rounds=3,say=print):
    s=load(n,sc); p=SOLD+f'{n}_{sc}.json'; d=book.load(p); way=str(d['hist'][0][0]) if d['hist'] else ''; learn.SPLIT='cut apart' in way or sc in KINS; learn.OUT='left as it was' not in way or sc in KINS; learn.KIN.clear(); sc in KINS and kin(s)
    hand=s.layers[-1:] if d.get('hand') else []
    if hand: import hands; s.layers=s.layers[:-1]; s.S=hands.Undone(s.S,hands.Hand(s.S,n,sc)); d['layers']=s.layers
    W=s.words(); R=random.Random(2024); ALL=[]; hard=set()
    if len(W)>16000: ALL=W; aim={w:s.S.v(w) for w in W}; N=s.build(); hard={w for w in W if N.v(w)!=aim[w]}; W=R.sample(W,16000); W=sorted(hard.difference(W))+W
    R=random.Random(2024); RT=random.Random(4711); new=lambda R,n:[t for t in (s.plain(R) if k%2 else s.cluster(R) if s.K['H'] and sc!='Tibt' and k%4 else tib(R) if sc=='Tibt' and k%4 else s.rnd(R) for k in range(n)) if t]
    T=new(R,36000); TE=new(RT,8000); T+=[s.ordered(R) for _ in range(40000)]; TE+=[s.ordered(RT) for _ in range(8000)]; day=lambda R,n: list(dict.fromkeys(t for t in (s.everyday(R) for _ in range(n)) if t)) if W and s.K['H'] else []; D,DE=day(R,40000),day(RT,9000); cutp=s.late=='pres' and sc in INDIC; N=s.build(); z=(lambda v: tuple(g.replace('.narrow','') for g in v)) if sc=='Tibt' else (lambda v: v)      # Tibetan vowel signs have a slightly narrower twin: which one comes out does not matter here
    sco=lambda N,X: sum(z(N.v(t))==z(s.S.v(t)) for t in X)/max(1,len(X)); w,e,q=sco(N,W) if W else 1,sco(N,TE),sco(N,DE) if DE else 1; out=[(round(w,4),round(e,4),round(q,4))]
    if ALL: w=1-len(hard)/len(ALL); out[0]=(len(hard),)+out[0][1:]      # scripts with a dictionary: every word counts, and a word that a new rule breaks joins the next lesson
    no=0
    for it in range(rounds*3 if ALL else rounds):
        if w==e==q==1 or no==3: break
        P=[]; bits=lambda t: s.cut(t) if cutp else [t]
        for X,f in ((W,14),(D,5),(T,1)):
            for t in X:
                for b_ in bits(t):
                    x,g=N.g(b_),s.S.k(b_); ok=z(N.v(b_))==z(s.S.v(b_)); P+=[(x,x)] if ok else [(x,g)]*f
        r=learn.learn(P)
        if not r: break
        old=s.layers; s.layers=old+[r]; M=s.build(); b,c=sco(M,TE),sco(M,DE) if DE else 1
        if ALL: wrong={t for t in ALL if M.v(t)!=aim[t]}; a=1-len(wrong)/len(ALL); W=sorted(wrong-hard-set(W))+W; hard|=wrong
        else: a=sco(M,W) if W else 1
        out.append((len(wrong) if ALL else round(a,4),round(b,4),round(c,4),len(r))); f=20 if ALL else 1      # one word in a thousand weighs as much as twenty odd texts
        if a*f+.5*b+.5*c<=w*f+.5*e+.5*q or b<e-.0015 or a<w-1e-9:
            s.layers=old; no+=1
            if ALL: continue
            break
        N,w,e,q=M,a,b,c
    if len(s.layers)>len(d['layers']): d['layers']=s.layers+hand; book.dump(d,p)
    say(n,sc,len(W),'words; words right, other texts right, everyday syllables right, new rules:',out,flush=True)
if __name__=='__main__':
    with __import__('multiprocessing').Pool(int(os.environ.get('JOBS',4))) as P: P.starmap(polish,[tuple(a.split(':')) for a in sys.argv[1:]],1)
