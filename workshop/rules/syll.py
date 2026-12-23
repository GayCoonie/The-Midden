"""syll.py [SOURCE:SCRIPT ...] - the plainest question: how many single syllables, as people write them, come out right? For scripts that stack or reorder"""
from auto import *; learn.TIGHT=True; learn.LIM=600      # packed as in a finished font
def go(a,n=6000,show=0):
    s=again(*a.split(':')); R=random.Random(99)
    if not s.K['H'] and not s.K['M'] and s.sc!='Tibt': return
    T=list(dict.fromkeys(x for x in (s.cluster(R) if s.sc!='Tibt' else tib(R) for _ in range(n)) if x)); T=[t for t in T if 'uni25CC' not in s.S.v(t)]; bad=[t for t in T if s.N.v(t)!=s.S.v(t)]; sz=Counter(map(len,T)); bz=Counter(map(len,bad))
    print(f"{a} syllables {len(T)} right {1-len(bad)/len(T):.4f}",{k:f'{bz[k]}/{sz[k]}' for k in sorted(sz)},flush=True)
    for t in sorted(bad,key=len)[:show]: print('   ',t.encode('unicode_escape').decode(),'want',s.S.v(t),'got',s.N.v(t))
if __name__=='__main__':
    sh=int(os.environ.get('SHOW',0)); [go(a,show=sh) for a in sys.argv[1:]]
