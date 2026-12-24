"""nudge.py SOURCE:SCRIPT ... - run it after place.py and joiner.py. One place for each kind of mark on each letter is not always enough: a Telugu letter that hangs under a u belongs to the letter before the u, and three marks in a pile stand closer than two.
This looks where our marks still stand off, in thousands of texts, and what stands beside them then: the letter and the marks before it, the glyph before that, the mark behind. Where the same neighbours always go with the same distance, the mark gets a push by that much.
It takes up to four rounds, because a push moves the marks that hang on that mark too. The first one looks at whole kinds of marks, the others at single marks. For marks behind a vowel sign that takes room of its own, as in Grantha, it lays out every letter with every such sign. 'nudge' in sol/SOURCE_SCRIPT.json has the answer, a list of rounds, each a list of (glyphs before, marks, glyphs behind, distance)"""
import sys,os,book; from place import *
VIEWS=[lambda c: (c[1],c[2],c[3],None,None),lambda c: (c[0],c[1],c[2],c[3],None),lambda c: (None,c[1],c[2],c[3],c[4]),lambda c: (c[0],c[1],c[2],c[3],c[4])]
def rows(s,T,tol=3):
    """(glyph before the letter, letter, marks before, mark, glyph behind) and how far off the mark stands; in every pile only up to the first mark that is off"""
    out=[]; S0=s.S
    for t in T:
        if s.S.v(t)!=s.N.v(t): continue
        a=split(s,t); s.S=s.N; b=split(s,t); s.S=S0; before='|'
        for i,((g,p,M),(_,u,V)) in enumerate(zip(a,b)):
            for j,((m,q),(_,w)) in enumerate(zip(M,V)):
                d=(round(q[0]-p[0]-w[0]+u[0]),round(q[1]-p[1]-w[1]+u[1])); off=abs(d[0])>tol or abs(d[1])>tol
                out.append(((before,g,tuple(x for x,_ in M[:j]),m,M[j+1][0] if j+1<len(M) else a[i+1][0] if i+1<len(a) else '|'),d if off else (0,0)))
                if off: break
            before=M[-1][0] if M else g
    return out
def learn(X,words=0):
    """rules for these rows: (glyph before the letter or None, letter, marks before, mark, glyph behind or None) -> distance"""
    by=defaultdict(list); rules={}; common=Counter(d for _,d in X); like={}
    for d,_ in common.most_common(): like[d]=next((e for e in like.values() if near(d,e,2)),d)      # distances that differ by a hair are one distance
    for c,d in X: by[c[1],c[2],c[3]].append((c,like[d]))
    def best(q): v=Counter(d for _,d in q).most_common(1)[0][0]; n=sum(near(d,v,3) for _,d in q); return v,n
    for (b,M,m),q in by.items():
        if all(d==(0,0) for _,d in q): continue
        v,n=best(q)
        if n>=.985*len(q): rules[None,b,M,m,None]=v; continue
        def split_(q,ways):
            f=ways[0]; G=defaultdict(list); [G[f(c)].append((c,d)) for c,d in q]
            for k,g in G.items():
                v,n=best(g)
                if n>=.97*len(g) or len(ways)==1 and n>=.6*len(g):
                    if not near(v,rest,3) and len(g)>=3: rules[k]=v      # one or two odd texts make no rule
                elif len(ways)>1: split_(g,ways[1:])
        one=[lambda c: (c[0],b,M,m,None),lambda c: (c[0],b,M,m,c[4])]; two=[lambda c: (None,b,M,m,c[4]),lambda c: (c[0],b,M,m,c[4])]
        cost=lambda f: sum(len(g)-best(g)[1] for g in (lambda G:[G[f(c)].append((c,d)) for c,d in q] and G.values())(defaultdict(list)))
        k=0 if cost(one[0])<=cost(two[0]) else 4; e=[z for z in q if z[0][k]=='|']      # a rule can't ask for the edge of a text. So what holds there is the rule without neighbours, and the others get rules of their own
        rest=best(e)[0] if e else v if n>=.5*len(q) else (0,0)
        if rest!=(0,0): rules[None,b,M,m,None]=rest
        split_(q,one if k==0 else two)
    return rules
def pack(rules):
    """neighbours that ask for the same push share a rule; the rules with more neighbours come first"""
    R=[([frozenset([p])] if p else [],[frozenset([b])]+[frozenset([x]) for x in M],frozenset([m]),[frozenset([a])] if a else [],d) for (p,b,M,m,a),d in rules.items()]; flat=lambda r: (*r[0],*r[1],r[2],*r[3])
    for turn in range(3):
        for i in range(-1,8):
            G=defaultdict(list)
            for r in R:
                q=[*r[0],*r[1],r[2],*r[3]]; k=(len(r[0]),len(r[1]),len(r[3]),r[4]); i_=i if i>=0 else len(q)-1
                if i_<len(q): G[k,i_,tuple(q[:i_]+q[i_+1:])].append((q,r))
                else: G[k,None,tuple(q)].append((q,r))
            R=[]
            for (k,i_,_),v in G.items():
                q=list(v[0][0]); 
                if i_ is not None: q[i_]=frozenset().union(*[w[i_] for w,_ in v])
                a,b,c,d=k; R.append((q[:a],q[a:a+b],q[a+b],q[a+b+1:],d))
    return sorted(R,key=lambda r:(-len(r[0])-len(r[3]),-len(r[1]),sorted(r[2]),r[4],str([sorted(x) for x in r[1]])))
def drill(s,R,most=24000):
    """every letter with every vowel sign that takes room of its own, and one mark of each kind behind them"""
    CM={ord(c) if isinstance(c,str) else c:s.cm[c] for c in s.cs if c in s.cm}; CM.update(s.CM); own=s.place['own']; cat=lambda c: __import__('unicodedata').category(chr(c)); C=[c for c in CM if cat(c)=='Lo']; V=[c for c in CM if cat(c)=='Mc' and CM[c] not in own]; k={}; [k.setdefault(own[CM[c]][0],c) for c in CM if CM[c] in own]
    T=[chr(c)+chr(v)+chr(m) for c in C for v in V for m in k.values()]; T=R.sample(T,most//3) if len(T)>most//3 else T; return [t+z for t in T for z in ('',chr(R.choice(C)),chr(R.choice(C)))]
def nudge(n,sc,say=print):
    p=SOLD+f'{n}_{sc}.json'; s=load(n,sc)
    if not s.place or not s.place.get('own'): return
    s.place.pop('nudge',None); R=random.Random(41); RT=random.Random(43); W=s.words(); W=R.sample(W,20000) if len(W)>20000 else W; some=lambda R,k: list(dict.fromkeys(t for t in [s.rnd(R) for _ in range(k)]+[s.plain(R) for _ in range(k)]+([s.everyday(R) for _ in range(k)] if s.K['H'] and W else []) if t))
    T=W*3+some(R,25000); TE=some(RT,4000); s.N=s.build(pos=lambda L,q:put(s,L,q)); rate=lambda: tuple(check(s,s.N,X)[0] if X else 1 for X in (W,TE)); first=now=rate(); new=[]; s.place['nudge']=new; out=[first]
    own=s.place['own']; fam=defaultdict(set); [fam['kind:%d'%i].add(m) for m,(i,_) in own.items()]; T+=drill(s,R); TE+=drill(s,RT,1500); first=now=rate(); out=[first]
    for turn in range(4):      # first whole kinds of marks, then single ones
        if now==(1,1): break
        X=rows(s,T); X=X if turn else [((b,g,M,'kind:%d'%own[m][0] if m in own else m,a),d) for (b,g,M,m,a),d in X]
        r=pack(learn(X)); r=[(b,o,frozenset().union(*[fam.get(m,{m}) for m in M]),a,d) for b,o,M,a,d in r]
        if not r: break
        new.append(r); N=s.N; s.N=s.build(pos=lambda L,q:put(s,L,q)); a=rate()
        if sum(a)<=sum(now):
            new.pop(); s.N=N
            if turn: break
            continue
        now=a; out.append((*a,len(r)))
    if new: d=book.load(p); d['place']['nudge']=new; book.dump(d,p)
    say(n,sc,'words in place, other texts in place, rules:',out,round(time.time()-s.t0,1),flush=True); return s
def main(*a): nudge(*a)
if __name__=='__main__':
    with __import__('multiprocessing').Pool(int(os.environ.get('JOBS',4))) as P: P.starmap(main,[tuple(a.split(':')) for a in sys.argv[1:]],1)
