"""relearn.py SOURCE:SCRIPT ... - when whole kinds of text come out wrong that auto.py had no lessons for, such as letters with an invisible joiner between them, single small rules don't get far. This learns up to three more layers of general rules for them, in the way auto.py does, and keeps those that help. MORE=FILE has the texts. Run prune.py and fixup.py after it"""
import sys,os,book; from place import *; import learn
def relearn(n,sc,say=print):
    t0=time.time(); s=load(n,sc); p=SOLD+f'{n}_{sc}.json'; d=book.load(p); way=str(d['hist'][0][0]) if d['hist'] else ''; learn.SPLIT='cut apart' in way or sc in KINS; learn.KIN.clear(); sc in KINS and kin(s)
    hand=s.layers[-1:] if d.get('hand') else []
    if hand: import hands; s.layers=s.layers[:-1]; s.S=hands.Undone(s.S,hands.Hand(s.S,n,sc))
    R=random.Random(61); W=s.words(); odd=[w for w in W if '\u200c' in w or '\u200d' in w]; rest=[w for w in W if not('\u200c' in w or '\u200d' in w)]; most=int(os.environ.get('MOST','40000')); test=set(R.sample(odd,len(odd)//5))      # a fifth is only for judging
    T=[w for w in odd if w not in test]+R.sample(rest,min(len(rest),most))+[s.ordered(R) for _ in range(12000)]; cutp=s.late=='pres' and sc in INDIC; bits=list(dict.fromkeys(q for t in T for q in (s.cut(t) if cutp else [t]))); held=sorted(test)+R.sample(rest,min(len(rest),8000)); s.layers=list(s.layers)
    aim={t:(s.S.k(t),s.S.v(t)) for t in bits}; best=None; first=len(s.layers)
    for turn in range(4):
        N=s.build(); bad=sum(N.v(t)!=aim[t][1] for t in bits); w=sum(N.v(t)!=s.S.v(t) for t in held); say(n,sc,'turn',turn,'texts',len(bits),'wrong',bad,', held back',len(held),'wrong',w,'rules',sum(len(l[0] if isinstance(l,tuple) else l) for l in s.layers[first:]),round(time.time()-t0),'s',flush=True)
        if best is None or (w,bad)<best[0]: best=((w,bad),len(s.layers))
        if turn==3 or not bad: break
        r=learn.learn([(x,x) if N.v(t)==aim[t][1] else (x,aim[t][0]) for t in bits for x in [N.g(t)]])
        if not r: break
        s.layers.append(r)
    if best[1]>first: d['layers']=s.layers[:best[1]]+hand; book.dump(d,p); say(n,sc,'layers added',best[1]-first,flush=True)
if __name__=='__main__':
    with __import__('multiprocessing').Pool(int(os.environ.get('JOBS',4))) as P: P.starmap(relearn,[tuple(a.split(':')) for a in sys.argv[1:]],1)
