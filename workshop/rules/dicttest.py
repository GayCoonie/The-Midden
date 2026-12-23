"""dicttest.py TEST.json [SCRIPT ...] - how many words of the spelling dictionaries come out with a form or a place that the source does not have (see dicts.py). At most 60,000 words a script"""
import sys,json; from place import *
HOME={'Tibt':'NotoSerifTibetan'}
def go(q):
    sc,W=q; s=load(HOME.get(sc,'liv'),sc); W=[w for w in W if all(ord(c) in s.cm for c in w)]; W=random.Random(1).sample(W,min(60000,len(W))); N=s.build(pos=(lambda L,q:put(s,L,q)) if s.place else None)
    bad=[t for t in W if N.v(t)!=s.S.v(t)]; k=check(s,N,W) if s.place and s.place.get('own') else (1.,); print(sc,'words',len(W),'wrong form',len(bad),'%.3f%%'%(100*len(bad)/max(1,len(W))),'marks in place %.4f'%k[0],' '.join(bad[:8]),flush=True)
if __name__=='__main__':
    D=json.load(open(sys.argv[1])); D={k:v for k,v in D.items() if (k in sys.argv[2:] or not sys.argv[2:]) and k!='Armn'}
    with __import__('multiprocessing').Pool(4) as P: P.map(go,sorted(D.items()),1)
