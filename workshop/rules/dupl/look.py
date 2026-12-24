"""look.py - Duployan: asks Noto Sans Duployan how it writes a text, and keeps the answers. Which glyph stands for which letter, and where; which glyphs look the same in a picture"""
import sys,os,pickle,time,random; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from collections import Counter,defaultdict; from multiprocessing import Pool; import freetype; from bb import *
WORK='/home/claude/w/out/duployan/'; MEMO=WORK+'answers.pkl'; JOBS=int(os.environ.get('JOBS','4'))
S,t=source('NotoSansDuployan'); o=t.getGlyphOrder()
def pictures():
    """every glyph drawn 200 pixels high -> {glyph: the first one that looks just like it}, and the ones that leave any ink"""
    f=freetype.Face(t.reader.file.name); f.set_pixel_sizes(200,200); seen={}; same={}; ink=set()
    for i,g in enumerate(o):
        f.load_glyph(i,freetype.FT_LOAD_RENDER|freetype.FT_LOAD_NO_HINTING); b=f.glyph.bitmap; k=(f.glyph.bitmap_left,f.glyph.bitmap_top,b.width,b.rows,bytes(b.buffer)) if b.width else (g,); same[g]=seen.setdefault(k,g)
        if b.width: ink.add(g)
    return same,ink
def looks():
    p=WORK+'pictures.pkl'
    if not os.path.exists(p): os.makedirs(WORK,exist_ok=True); pickle.dump(pictures(),open(p,'wb'))
    return pickle.load(open(p,'rb'))
same,vis=looks()
def raw(s):
    """for every letter: its glyph and the smaller parts that belong to it, as names, with places"""
    r=defaultdict(list); x=0
    for g,k,a,dx,dy in S(s):
        if o[g] in vis: r[k].append((o[g],x+dx,dy))
        x+=a
    return tuple(tuple(r.get(i,())) for i in range(len(s))),x
def form(q):
    if not q: return ()
    g,x,y=q[0]; return (g,*[(h,c-x,e-y) for h,c,e in q[1:] if 'dotted' not in h])      # a dotted line shows where the letter before would be; it is a help for charts
def forms(s): return tuple(map(form,raw(s)[0]))
memo=None
def answers():
    global memo
    if memo is None: memo=pickle.load(open(MEMO,'rb')) if os.path.exists(MEMO) else {}
    return memo
def some(T): return [(s,forms(s)) for s in T]
def many(T,P,size=400):
    """forms of all these texts; the answers are kept"""
    m=answers(); new=[s for s in dict.fromkeys(T) if s not in m]
    for a in P.imap_unordered(some,[new[i:i+size] for i in range(0,len(new),size)]): m.update(a)
    return len(new)
def keep(): pickle.dump(answers(),open(MEMO,'wb'),protocol=4)
