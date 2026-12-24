"""known.py - Duployan: what the steps so far have found, for the later ones. The state of the rest behind every letter of a word, and short names for the forms"""
import re; from look import *
Z=pickle.load(open(WORK+'texts.pkl','rb')); A,B,D=Z['A'],Z['B'],Z['D']; Y=pickle.load(open(WORK+'rest.pkl','rb')); ex,en=pickle.load(open(WORK+'pen.pkl','rb')); g,one,types,states=Y['g'],Y['one'],Y['types'],Y['states']; TY={c:i for i,v in enumerate(types) for c in v}; PK={chr(c):i for i,v in enumerate(Z['pk']) for c in v}; var=set(TY)
like=lambda q: tuple((same[z],ex.get(z),en.get(z)) if isinstance(z,str) else z for z in q)
def rests(s):
    """the state behind every letter of a word"""
    r=[0]*len(s); x=0
    for i in range(len(s)-1,-1,-1): r[i]=x; x=(g[s[i],x] if x else one[s[i]]) if s[i] in var else one[s[i]]
    return r
ang=re.compile(r'\.(\d+)([pn])(\d+)')
GROUP=pickle.load(open(WORK+'askkinds.pkl','rb')) if os.path.exists(WORK+'askkinds.pkl') else types; GR={c:i for i,v in enumerate(GROUP) for c in v}
base=lambda n: '.'.join(n.split('.',2)[:2])
MAIN={}      # letter -> the shape that its glyph names usually start with. Some letters turn into another letter's shape now and then
def mains():
    N=defaultdict(Counter)
    for d in (A,B,D):
        for k,(x,_) in d.items():
            for c,q in zip(k,x):
                if q and not q[0][0].startswith('uni25CC'): N[chr(c)][base(q[0][0])]+=1
    MAIN.update({c:v.most_common(1)[0][0] for c,v in N.items()})
mains()
part=lambda c,n: ('' if base(n)==MAIN.get(c) else base(n)+':')+(n.split('.',2)[2] if n.count('.')>1 else '')
def agree(m,n):
    """the same shape, and the pen comes in and leaves at the same places, as far as texts have shown them"""
    return same[m]==same[n] and all(d.get(m) is None or d.get(n) is None or max(abs(d[m][0]-d[n][0]),abs(d[m][1]-d[n][1]))<=6 for d in (ex,en))
def label(c,q): return part(c,q[0])      # the part of a glyph's name behind the letter, the same for letters of one group
def leave(c,q):
    """how the pen leaves a form, as a guess from its name"""
    if c not in var: return 'f%d'%PK[c]
    m=ang.search(q[0]); return ('d%d'%TY[c] if not m else m[2]+m[3]) 
def old():
    for d in (A,B,D):
        for k,(x,_) in d.items(): yield ''.join(map(chr,k)),tuple(map(form,x))
def split():
    """8,000 of the first questions are kept back for the test"""
    O=list(old()); random.Random(5).shuffle(O); return O[:8000],O[8000:]
