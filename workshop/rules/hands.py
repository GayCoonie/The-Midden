"""hands.py - a rule written by hand for the short i of Devanagari and Gujarati. The sign stands before its whole syllable, and in the source it swallows the ra and the dot that belong at the far end of it.
A program that learns from examples gets that wrong now and then, and then a dot is lost. So the examples are written out first (undo): the plain short i in front, ra and dot at the end.
The rules are learned from those, and one last layer (close) lets the short i swallow the signs again, for any row of half letters and a full letter. That the two steps lead back to what the source shows is checked for every syllable of one and two letters."""
import re,os,json; from collections import defaultdict
from learn import Rule,Rules
SETS={('liv','Deva'):dict(i='ि',h='्',ra='र्',C=[*range(0x915,0x93a),*range(0x958,0x960),*range(0x978,0x980)],dots=('ं','ँ'),pat=r'iMatra((?:_\w+)?)-deva((?:\.\d+)?)',name=lambda x,n:f'iMatra{x}-deva{n}',sign=lambda x:x[1:]+'-deva',never=('',),low='\u093c'),
      ('liv','Gujr'):dict(i='િ',h='્',ra='ર્',C=[*range(0xa95,0xaba)],dots=('ં',),pat=r'ivowelsign(default|anusvara|rephanusvara|reph|)(\d*)gujr',name=lambda x,n:f"ivowelsign{x or ('' if n else 'default')}{n}gujr",sign=lambda x:x+'gujr',never=(),low='\u0abc')}
class Hand:
    def __init__(s,S,name,sc):
        d=SETS[name,sc]; s.S=S; s.d=d; s.pat=re.compile(d['pat']); C=[chr(c) for c in d['C'] if S.v(chr(c))]; s.half=set(); s.full=set(); s.ex=defaultdict(set); s.signs={}; s.wide=set(); s.under=set(); W=C+[a+d['h']+b for a in C for b in C]+s.long(sc,C,d['h'])
        for x in C[:6]:
            for e in d['dots']+('',):
                for r in ('',d['ra']):
                    if e+r: m=s.find(S.v(r+x+d['i']+e)); m and m[1] not in('','default') and s.signs.setdefault(m[1],d['sign'](m[1]))
        marks=set(s.signs.values()); s.pairs=[]; alone=set()
        for x in W+[c+d['low'] for c in C]:
            v=S.v(x+d['i']); m=s.find(v)
            if not m: continue
            q=q0=v[m[0]+1:]; s.wide.add(m[2])
            if marks&{*q}: continue
            if len(x)==1 and len(q)==1: alone.add(q[0])
            while len(q)>1 and q[-2] in alone: s.under.add(q[-1]); q=q[:-1]      # a small sign that hangs from the full letter
            s.half|={*q[:-1]}; s.full|={*q[-1:]}; s.pairs.append((x,q0,m[2]))
        s.half-=s.full
        plain={'':'','default':'default'}
        x,y=[c+d['h'] for c in C[:12]],C[:12]; e=d['dots'][0]; ms=[s.find(S.v(a+'\u200d'+b+d['i']+e)) for a in x for b in y]; s.tie={g for a in x for g in S.g(a+'\u200d'+y[0]) if g not in S.ink and 'uni200D' in g} if sum(bool(m) and m[1] in plain for m in ms)>.9*len(ms) else set()      # with an invisible joiner among the letters the signs stay where they are
        for x,q,n in s.pairs:      # rows that the source leaves as they are
            for r,e in [('',e) for e in d['dots']]+[(d['ra'],'')]+[(d['ra'],e) for e in d['dots']]:
                v=S.v(r+x+d['i']+e); m=s.find(v)
                row=v[m[0]+1:] if m else (); at=next((i for i,g in enumerate(row) if g in marks),0)
                if m and m[1] in plain and at and m[2] not in d['never']: s.ex[m[2]].add(tuple(row[:at]))
    @staticmethod
    def long(sc,C,h):
        """groups of three and four letters that words have"""
        W=set(json.load(open('/home/claude/w/rules/words.json')).get(sc,[])); W|=set(json.load(open(os.environ['MORE'])).get(sc,[])) if os.environ.get('MORE') else set(); c='[%s]'%''.join(C); return sorted({m for w in W for m in re.findall(f'{c}(?:{h}{c}){{2,3}}',w)})
    def find(s,v): return next(((i,m[1],m[2]) for i,g in enumerate(v) for m in (s.pat.fullmatch(g),) if m),None)
    def undo(s,v):
        v=list(v); i=0
        while i<len(v):
            m=s.pat.fullmatch(v[i])
            if m and m[1] in s.signs:
                j=i+1
                while j<len(v) and v[j] in s.half: j+=1
                if j<len(v) and v[j] in s.full: j+=1
                if j<len(v) and v[j] in s.under: j+=1
                v[i]=s.d['name']('',m[2]); v.insert(j,s.signs[m[1]])
            i+=1
        return tuple(v)
    def close(s):
        n_=[n for n in s.wide if n not in s.d['never']]; I=lambda x,n:s.d['name'](x,n); half=frozenset(s.half); full=frozenset(s.full); low=frozenset(s.under); out=[]; marks=frozenset(s.signs.values())
        for n in n_:
            by=defaultdict(set)
            for q in s.ex.get(n,()): by[q[:-1]].add(q[-1])
            for a,b in by.items(): out.append(Rule({I('',n):(I('',n),)},(),{**{i+1:frozenset((g,)) for i,g in enumerate(a)},len(a)+1:frozenset(b),len(a)+2:marks}))
        if s.tie: out[:0]=[Rule({I('',n):(I('',n),) for n in n_},(),{**{i+1:half for i in range(k)},k+1:frozenset(s.tie)}) for k in range(5)]
        for x,m in s.signs.items():
            for k in range(5):
                for l in range(1+bool(low)): out.append(Rule({I('',n):(I(x,n),) for n in n_},(),{**{i+1:half for i in range(k)},k+1:full,**({k+2:low} if l else {}),k+l+2:frozenset((m,))}))
        for x,m in s.signs.items():
            for k in range(5):
                for l in range(1+bool(low)): out.append(Rule({g:(g,) for g in (low if l else full)},(m,),{**({-1:full} if l else {}),**{-i-1-l:half for i in range(k)},-k-1-l:frozenset(I(x,n) for n in n_)}))
        return Rules(out)
class Undone:
    """the source as the learner sees it"""
    def __init__(s,S,hand): s.S=S; s.hand=hand; s.mv={}; s.mk={}
    def __getattr__(s,a): return getattr(s.S,a)
    def v(s,t):
        if t not in s.mv: s.mv[t]=s.hand.undo(s.S.v(t))
        return s.mv[t]
    def k(s,t):
        if t not in s.mk: s.mk[t]=s.hand.undo(s.S.k(t))
        return s.mk[t]
