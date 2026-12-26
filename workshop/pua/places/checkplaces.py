"""checkplaces.py [FONT.ttf] [Script ...] - every short syllable of every living script, set in Fieldhand and in the open font whose behaviour the rules were learned from. Reported: signs that sit somewhere else on their letter, or stand beside it like a letter.
A place is compared as a share of the letter's width and in units of height. checkshapes.py does the same for real words; this one also finds what those words don't contain (Lao ເ◌ັ: the sign stood on the next letter)."""
import sys,os,collections,time; sys.path[:0]=['/home/claude/w/code']; os.chdir('/home/claude/w/code')
import uharfbuzz as hb, numpy as np
from fontTools.ttLib import TTFont
from fontTools import unicodedata as UD
from ucd import CAT
REF='/home/claude/par/out/sub/liv.ttf'; TIB='/home/claude/par/out/sub/NotoSerifTibetan.ttf'
V={'Deva':0x94d,'Beng':0x9cd,'Guru':0xa4d,'Gujr':0xacd,'Orya':0xb4d,'Taml':0xbcd,'Telu':0xc4d,'Knda':0xccd,'Mlym':0xd4d,'Sinh':0xdca,'Khmr':0x17d2,'Lana':0x1a60,'Mymr':0x1039,'Sidd':0x115bf,'Bali':0x1b44,'Java':0xa9c0,'Cakm':0x11133,'Newa':0x11442,'Mtei':0xabed}
PRE={'Laoo':range(0xec0,0xec5),'Thai':range(0xe40,0xe45),'Tavt':(0xaab5,0xaab6,0xaab9,0xaabb,0xaabc)}
class Face:
    def __init__(s,P):
        T=TTFont(P,lazy=True); s.o=T.getGlyphOrder(); s.cm=T.getBestCmap(); g=T['glyf']; s.f=hb.Font(hb.Face(hb.Blob.from_file_path(P))); s.g=g; s.b={}; s.k=1000/T['head'].unitsPerEm
        s.mark=set(); d=T['GDEF'].table.GlyphClassDef.classDefs if 'GDEF' in T else {}; s.cls=d
    def box(s,i):
        if i not in s.b: q=s.g[s.o[i]]; s.b[i]=(q.xMin,q.yMin,q.xMax,q.yMax) if q.numberOfContours else None
        return s.b[i]
    def set(s,t):
        u=hb.Buffer(); u.add_str(t); u.guess_segment_properties(); hb.shape(s.f,u); x=0; r=[]
        for i,p in zip(u.glyph_infos,u.glyph_positions):
            b=s.box(i.codepoint)
            if b: r.append((i.codepoint,(x+p.x_offset+b[0])*s.k,(p.y_offset+b[1])*s.k,(x+p.x_offset+b[2])*s.k,(p.y_offset+b[3])*s.k,p.x_advance,i.cluster))
            x+=p.x_advance
        return r,x*s.k
def texts(cs,sc):
    L=[c for c in cs if CAT.get(c)=='Lo']; M=[c for c in cs if CAT.get(c) in('Mn','Mc') and c!=V.get(sc)]; h=V.get(sc); C=chr
    yield from (C(a)+C(m) for a in L for m in M)
    yield from (C(p)+C(a)+C(m)+(C(k) if k else '') for p in PRE.get(sc,()) for a in L for m in M for k in [0]+M)
    yield from (C(a)+C(m)+C(k) for a in L[:50] for m in M for k in M if m!=k)
    if h: yield from (C(a)+C(h)+C(b)+(C(m) if m else '') for a in L[:45] for b in L[:45] for m in [0]+M[:20])
def compare(sc,A,B,limit=40):
    cs=sorted(c for c in B.cm if c in A.cm and UD.script(chr(c))==sc); t0=time.time(); n=bad=0; W=collections.defaultdict(list); K=.87
    for t in texts(cs,sc):
        if time.time()-t0>limit: break
        n+=1; b,wb=B.set(t)
        if not b or '◌' in t: continue
        a,wa=A.set(t)
        if len(a)!=len(b): W['another number of parts'].append((0,t,len(a),len(b))); continue
        i=max(range(len(b)),key=lambda i:b[i][5]); q,p=b[i],a[i]; w,v=max(q[3]-q[1],60),max(p[3]-p[1],60)
        for j,(x,y) in enumerate(zip(a,b)):
            if j==i or y[5]*B.k>40: continue            # only what stands without a width
            dx=((x[1]+x[3])/2-p[1])-((y[1]+y[3])/2-q[1])*v/w; dy=(x[2]+x[4])/2-(y[2]+y[4])/2*K
            if abs(dx)>150 or abs(dy)>150: W[A.o[x[0]]].append((round(max(abs(dx),abs(dy))),t,round(dx),round(dy))); bad+=1; break
    return n,bad,W
def job(a):
    sc,P,R=a; A,B=Face(P),Face(R); return sc,compare(sc,A,B)
if __name__=='__main__':
    from multiprocessing import Pool
    P=next((a for a in sys.argv[1:] if a.endswith('.ttf')),'/home/claude/par/fonts/FieldhandPen5-Regular.ttf'); ask=[a for a in sys.argv[1:] if not a.endswith('.ttf')]
    cm=set(TTFont(P,lazy=True).getBestCmap()); S=collections.Counter(UD.script(chr(c)) for c in TTFont(REF,lazy=True).getBestCmap() if c in cm and CAT.get(c) in('Mn','Mc')); J=[(s,P,REF) for s in(ask or [s for s,n in S.most_common() if s not in('Zinh','Zyyy','Latn','Grek','Cyrl','Tibt')])]
    if not ask or 'Tibt' in ask: J=[j for j in J if j[0]!='Tibt']+[('Tibt',P,TIB)]
    with Pool(4,maxtasksperchild=4) as p:
        for sc,(n,bad,W) in p.imap_unordered(job,J,chunksize=1):
            print(sc,n,'syllables, somewhere else',bad); 
            for g,l in sorted(W.items(),key=lambda x:-len(x[1]))[:6]: l.sort(reverse=True); print('     ',g,len(l),l[:3],l[len(l)//2])
