"""trim.py SOURCE:SCRIPT ... - rules that reach too far. A learned rule can name more neighbours than it should. One in Siddham left every letter alone between any of 220 signs and another letter, and so 𑖐𑖹𑖜 lost half of its vowel sign.
For each text that comes out wrong, this looks at the rules that act there. It takes one neighbour, or one of the first glyphs, out of such a rule and keeps the change when more texts come out right and no word gets lost"""
import sys,os,book; from place import *; from quick import Quick; from prune import opened; from fixup import Fix; from putback import texts; import learn
from collections import Counter
def less(r,p,g):
    """the rule without this neighbour, or None when nothing is left of it"""
    if p=='first': f={a:y for a,y in r.first.items() if a!=g}; return learn.Rule(f,r.rest,r.co) if f else None
    c=r.co[p]-{g}; return learn.Rule(r.first,r.rest,{**r.co,p:frozenset(c)}) if c else None
def trim(n,sc,say=print):
    t0=time.time(); s,p,d,hand=opened(n,sc)
    if not s.layers or not all(map(Quick.able,s.layers)): say(n,sc,'has rules of another kind, left as it is',flush=True); return
    T,wt=texts(s,sc); t=Fix(s,T); q=t.q; T=t.T; wrong=lambda: [x for x in T if x not in t.right]; words=lambda z: sum(wt[x]>1 for x in z); w=wrong(); w0,o0=words(w),len(w)-words(w); new=0; tried={}
    for turn in range(3):
        n0=new
        for i in range(len(q.L)):
            if type(q.rules(q.L[i])).__name__!='Rules': continue
            told={u for x in wrong() for u in t.cut[x]}; now={id(r):r for r in q.rules(q.L[i])}; C=Counter()
            for u in sorted(told):
                G=set(t.path[u][i])
                for k in t.fired[u][i]:
                    r=now.get(k)
                    if r: C.update([(k,p_,g) for p_,c in r.co.items() for g in c&G]+[(k,'first',g) for g in r.first.keys()&G])
            gone=set()
            for (k,p_,g),m in sorted(C.items(),key=lambda c:(-c[1],str(c[0][1]),c[0][2])):
                if m<2 or k in gone or time.time()-t0>float(os.environ.get('LIMIT','240')): continue
                r=now[k]; key=(k,p_,g)
                if tried.get(key)==(m,new): continue
                tried[key]=(m,new); N=less(r,p_,g); e=dict(q.at[i])
                for a in r.first: e[a]=[(q.entry(N,N.first[a]) if z[4] is r else z) for z in e[a] if z[4] is not r or N and a in N.first]
                U=t.by[i].get(k,set())
                if not t.gain(t.ask(i,e,[u for u in U if u in told]),wt)[1]: continue
                U=list(U); b,up,down=t.gain(t.ask(i,e,U),wt)
                if b>1 and words(down)<=words(up): t.take(i,q.like(q.L[i],[z for z in [N if z is r else z for z in q.rules(q.L[i])] if z]),U,up,down); gone.add(k); new+=1      # what is left of this rule gets its turn next time
        if new==n0: break
    w=wrong(); off=0
    if new:
        s.layers=q.L; M=s.build(); far=[x for x in T if M.v(x)!=t.view(x)]; off=len(far); more=[x for x in far if x in t.right]
        if len(w)+len(more)<w0+o0 and words(w)+words(more)<=w0: d['layers']=q.L+hand; book.dump(d,p)
    say(n,sc,len(T),'texts, wrong words',w0,'->',words(w),', other texts',o0,'->',len(w)-words(w),'; rules cut down',new,'; a font differs in',off,round(time.time()-t0),'s',flush=True)
if __name__=='__main__':
    with __import__('multiprocessing').Pool(int(os.environ.get('JOBS',4))) as P: P.starmap(trim,[tuple(a.split(':')) for a in sys.argv[1:]],1)
