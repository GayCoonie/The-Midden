"""everyword.py WORDS.json DIRECTORY [SCRIPT ...] - every word of the dictionaries, one by one: which ones come out in another form than in the source? Writes those to DIRECTORY/SCRIPT.json. prune.py reads them when WRONG=DIRECTORY stands in front of its command"""
import sys,json,os; from place import *; from multiprocessing import Pool
HOME={'Tibt':'NotoSerifTibetan'}; WJ=json.load(open('/home/claude/w/rules/words.json')); A=json.load(open(sys.argv[1])) if len(sys.argv)>2 else {}
def go(a):
    sc,k,n=a; s=load(HOME.get(sc,'liv'),sc); N=s.build(); W=[w for w in sorted({*A.get(sc,[]),*WJ.get(sc,[])}) if all(ord(c) in s.cm for c in w)][k::n]; r=[]
    for w in W:
        x,y=N.v(w),s.S.v(w)
        if x!=y: r.append((w,len(x)!=len(y)))
    return sc,len(W),r
if __name__=='__main__':
    J=[(sc,k,n) for sc in sys.argv[3:] or sorted(A) for n in [max(1,(len(A.get(sc,[]))+20000)//25000)] for k in range(n)]; os.makedirs(sys.argv[2],exist_ok=True); T={}
    with Pool(4) as P:
        for sc,n,r in P.imap_unordered(go,J,1): q=T.setdefault(sc,[0,[]]); q[0]+=n; q[1]+=r
    for sc,(n,r) in sorted(T.items()): json.dump(sorted(w for w,_ in r),open(f'{sys.argv[2]}/{sc}.json','w')); print(sc,'words',n,'wrong form',len(r),'a sign too many or too few',sum(d for _,d in r),flush=True)
    print('all','words',sum(n for n,_ in T.values()),'wrong form',sum(len(r) for _,r in T.values()))
