"""narrow.py - the narrow twins of the Tibetan vowel signs, by a rule written by hand. Signs that reach over to the right, such as o and au, come close to the sign of the next syllable, and then both take a narrower form.
The learner looks at each sign on its own, so it could not see that the source goes on behind the pair: of three such syllables in a row the first two are a pair, and the third stays wide.
What was found by asking: letters of the tsa group carry a narrow sign always; a pair may have a syllable mark and one stack between its signs. Run it last. It makes every sign wide again and then sets the narrow ones, so it can be run twice.
Usage: narrow.py"""
import sys,os,book; from place import *; from learn import Rules,Rule,Spans,Span
N,SC='NotoSerifTibetan','Tibt'
def rules(s):
    f='\u0f40\u0f7c'; T='\u0f0b'; v=s.S.v; thin={g.replace('.narrow',''):g for g in s.ink if g.endswith('.narrow')}; any_={*thin,*thin.values()}; form=lambda t: ''.join('n' if g in thin.values() else 'w' for g in v(t) if g in any_)
    base=[c for c in map(chr,s.cs) if CAT[ord(c)]=='Lo' and 0xf40<=ord(c)<=0xf6c]; low=[c for c in s.K['D'] if NAME[ord(c)].startswith('TIBETAN SUBJOINED')]; R=random.Random(2)
    st=base+[a+b for a in base for b in low]+[R.choice(base)+R.choice(low)+R.choice(low) for _ in range(40000)]+[c+z for c in base for z in '\u0f71\u0f74']+[c+l+z for c in base for l in low for z in '\u0f71\u0f74']; row=defaultdict(set)
    for x in dict.fromkeys(st):      # a stack is one glyph, or two or three that hang together
        g=v(x+'\u0f7c'); i=next((i for i,q in enumerate(g) if q in any_),0)
        if i and not any('25CC' in q for q in g): row[form(x+'\u0f7c'),form(f+T+x+'\u0f7c'),form(f+x+'\u0f7c')].add(g[:i])
    tsa={g for k,q in row.items() if k[0]=='n' for g in q}; wide={g for k,q in row.items() if k[1]=='ww' for g in q}; usual={g for k,q in row.items() if k[1]=='nn' for g in q}; s.log('kinds of stacks',{k:len(q) for k,q in row.items()})
    alone={}
    for a in s.K['M']+['\u0f71'+c for c in s.K['M']]:
        for b in ['']+s.K['S']+s.K['M']:
            g=v('\u0f40'+a+b)
            if len(g)==2 and g[1] in thin: alone.setdefault(g[1],a+b)
    A={g for g,t in alone.items() if form('\u0f40'+t+T+f)=='nn'}; B={g for g,t in alone.items() if form(f+T+'\u0f40'+t)=='nn'}; s.log('first of a pair',sorted(A),'second',sorted(B),'never typed alone',sorted(set(thin)-set(alone)))
    def rows(Q):      # sets of glyphs for each place of a stack, as few as cover it: only stacks that were seen, sorted by the glyph on top
        by=defaultdict(lambda:defaultdict(set))
        for g in Q: by[len(g)][g[0]].add(g[1:])
        out=[]
        for n,d in sorted(by.items()):
            if n==1: out.append([set(d)]); continue
            out.append([set(d)]+[{r[i] for q in d.values() for r in q} for i in range(n-1)])
        return out
    na=lambda G: {g:thin[g] for g in G}; mark={v(f+T+'\u0f40')[2]}
    one=Rules([Rule({thin[g]:(g,) for g in thin},(),{})]); after=Spans([Span(r,[set(thin)],[],{0:na(thin)}) for r in rows(tsa)])
    pair=Spans([Span([],[A,mark,*r,B],[],{0:na(A),2+len(r):na(B)}) for r in rows(usual)]); near=Spans([Span([],[A],[*r,B],{0:na(A)}) for r in rows(usual|wide|tsa)]); near2=Spans([Span([A|{thin[g] for g in A},*r],[B],[],{0:na(B)}) for r in rows(usual|wide|tsa)])
    return [one,after,pair,near,near2]
if __name__=='__main__':
    s=load(N,SC); s.log=print; p=SOLD+f'{N}_{SC}.json'; d=book.load(p); k=d.get('narrow',0); L=s.layers[:len(s.layers)-k]; old=s.build(); s.layers=L+rules(s); new=s.build(); W=s.words(); R=random.Random(8)
    for nm,T in (('words',W),('syllables',[t for t in (tib(R)+tib(R) for _ in range(6000)) if t]),('typed',[s.ordered(R) for _ in range(6000)]),('wild',[t for t in (s.rnd(R) for _ in range(6000)) if t])):
        x=[t for t in T if new.v(t)!=s.S.v(t)]; print(nm,len(T),'wrong before',sum(old.v(t)!=s.S.v(t) for t in T),'now',len(x),[(t,[(a,b) for a,b in zip(s.S.v(t),new.v(t)) if a!=b][:2]) for t in x[:5]])
    if '--try' not in sys.argv: d['layers']=s.layers; d['narrow']=len(s.layers)-len(L); book.dump(d,p)
