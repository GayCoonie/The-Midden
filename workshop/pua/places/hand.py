"""hand.py - letters that Fieldhand writes in a way of its own, because blind readers took the stored shape for another letter, or because people write them differently by hand.
lines(store, where): {number in the store: record}, laid over the stored paths by fhink.py.   PENS: {(store, number): name of the pen's settings}
Each module gives LET (letters), SIGN (signs, at their stored places), ZIG (letters written leg by leg), OWN and ALT (other shapes, by the names of glyphs), PEN (another pen, by the names of glyphs)."""
import sys,struct,re; sys.path[:0]=['/home/claude/par/fam','/home/claude/w/code']
import numpy as np
from skb import parse,pack,densify,S
import zig
USE={'thai':'LOO','lao':'LOO'}      # so many small loops that the whole script is written with the thinner pen
PENS={}; MODULES=['thai','lao','bits']
def strokes(b):
    ns,=struct.unpack_from('<H',b,18); o=20; R=[]
    for _ in range(ns):
        kind,s,e,fl,n,a=struct.unpack_from('<BBBBHf',b,o); o+=10; R.append((kind,np.frombuffer(b[o:o+12*n],'<f4').reshape(-1,3))); o+=12*n
    return R
def points(b): return np.concatenate([q for _,q in strokes(b)])
def box(b): p=points(b); return p[:,0].min(),p[:,1].min(),p[:,0].max(),p[:,1].max()
def pts(ss):
    """points of all strokes, with some in between where a straight line has only its two ends"""
    return np.array([v[:2] for q in ss for v in (densify(q.p,20) if len(q.p)>1 else q.p)],float)
def right(P,lo=200,hi=440):
    """x of the right stem: the signs above a letter hang on it"""
    m=(P[:,1]>lo)&(P[:,1]<hi); return P[m,0].max() if m.any() else P[:,0].max()
def lines(store,where,SK=None,G=None):
    if store!='liv': return {}
    import importlib; from fontTools.ttLib import TTFont
    if SK is None:
        from outl import read_skb; SK=read_skb('/home/claude/par/out/sk_liv.skb')
    I={n:i for i,n in enumerate(TTFont('/home/claude/par/out/sub/liv.ttf',lazy=True).getGlyphOrder())}; out={}
    def put(k,ss,z=False):
        if z: ss=zig.split(ss)
        if z or USE.get(m): PENS[store,k]=USE.get(m) or 'ZIG'
        out[k]=pack(k,ss,struct.unpack_from('<f',SK[k],12)[0])
    for m in MODULES:
        M=importlib.import_module(m); A=getattr(M,'ALT',{}); own=getattr(M,'OWN',{}); Z=getattr(M,'ZIG',())
        for ch,r in M.LET.items():
            k=where[ord(ch)][1]; ss=parse(r); d=right(points(SK[k]))-right(pts(ss)); put(k,[q.map(lambda x,y:(x+d,y)) for q in ss],ch in Z)
        for ch,r in getattr(M,'SIGN',{}).items(): put(where[ord(ch)][1],parse(r))
        for n,r in own.items():
            k=I[n]; ss=parse(r); d=right(points(SK[k]))-right(pts(ss)); put(k,[q.map(lambda x,y:(x+d,y)) for q in ss],A.get(n) in Z)
        for n,ch in A.items():
            if n in own: continue
            k=I[n]; b=where[ord(ch)][1]; B,C=box(SK[b]),box(SK[k])
            if ch in M.LET:         # .short: what hangs below the line is shorter
                ss=parse(M.LET[ch]); d=right(points(SK[k]))-right(pts(ss)); f=C[1]/B[1] if B[1]<-20 else 1; put(k,[q.map(lambda x,y:(x+d,y*f if y<0 else y)) for q in ss],ch in Z)
            else: s=(C[2]-C[0])/(B[2]-B[0]); put(k,[q.map(lambda x,y:(C[0]+(x-B[0])*s,C[1]+(y-B[1])*s)) for q in parse(M.SIGN[ch])])
        if hasattr(M,'extra'): M.extra(put,where,SK,I)
        for rx,p in getattr(M,'PEN',{}).items(): PENS.update({(store,k):p for n,k in I.items() if re.match(rx,n)})
    return out
