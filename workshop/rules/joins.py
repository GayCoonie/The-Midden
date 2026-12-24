"""joins.py WORDS.json OUT.json [SOURCE:SCRIPT ...] - texts with an invisible joiner in them. Two signs, U+200D and U+200C, tie letters together or keep them apart, and rules that were learned without them can go wrong there. This takes words from the list, and made-up texts, and puts one of the two into each: mostly behind the sign that joins consonants, where people write it, else anywhere.
everyword.py, relearn.py and mend.sh take them like words. SEED=NUMBER gives other texts"""
import sys,os,json,glob; from place import *; from multiprocessing import Pool
def joins(n,sc,W,seed,many=8000):
    s=load(n,sc)
    if not{0x200c,0x200d}<=set(s.cm): return sc,[]
    R=random.Random(f'{seed}{sc}'); H={h[0] for h in s.K['H']}; W=[w for w in W if len(w)>1 and all(ord(c) in s.cm for c in w)]; T=R.sample(W,min(len(W),many)); S=set()
    for _ in range(many):
        try: T.append(s.ordered(R))
        except IndexError: T.append(s.plain(R))      # a script without consonants
    for k,t in enumerate(T):
        if len(t or '')<2: continue
        v=[i+1 for i,c in enumerate(t[:-1]) if c in H]; i=R.choice(v) if v and k%3 else R.randrange(1,len(t)); S.add(t[:i]+R.choice('\u200c\u200d')+t[i:])
    return sc,sorted(S)
if __name__=='__main__':
    A=json.load(open(sys.argv[1])); N=[a.split(':') for a in sys.argv[3:]] or [os.path.basename(f)[:-5].rsplit('_',1) for f in sorted(glob.glob(SOLD+'*_????.json')) if f[-9:-5] not in('Sgnw','Tibt')]; O={}
    with Pool(int(os.environ.get('JOBS',4))) as P:
        for sc,t in P.starmap(joins,[(n,sc,A.get(sc,[]),os.environ.get('SEED','1')) for n,sc in N if HOME.get(sc,n)==n],1): O[sc]=sorted({*O.get(sc,[]),*t})
    json.dump(O,open(sys.argv[2],'w'),ensure_ascii=False); print(len(O),'scripts,',sum(map(len,O.values())),'texts')
