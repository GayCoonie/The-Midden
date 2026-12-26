"""prep.py - what happens to a stored pen path just before it is inked (called by reink.py).
Solid signs are written with the pen (written.py), cuneiform gets its wedges back (wedges.py), and in arrows and signs of mathematics the scribe turns the nib for a straight stroke that would run along it and come out as a hairline."""
import sys,json,math,pickle,struct; sys.path[:0]=['/home/claude/w/pua/written','/home/claude/w/pua/repair','/home/claude/w/code']
import written,wedges,zig
from skb import pack,STROKE,CLOSED
from ucd import CAT,block
W=pickle.load(open('/home/claude/w/out/where.pkl','rb')); SC=json.load(open('/home/claude/w/pua/repair/scriptof.json')); INV={}
for c,(s,k) in W.items(): INV.setdefault(s,{}).setdefault(k,c)
WHOLE={'NotoEmoji','xfChess','xMusic','xcomp'}      # every glyph is a picture
SIGNS={'NotoEmoji','NotoMusic','NotoSansSymbols','NotoSansSymbols2','xMusic','xfSym','xgeo','xcomp','xfChess','liv','his','lgcx'}
EXACT=('Box Drawing','Block Elements','Symbols for Legacy','Braille','Sutton','Ideographic Desc','Control Pictures','Znamenny','Byzantine','Counting Rod','Yijing','Tai Xuan','Khitan','Tangut','Egyptian','Anatolian','Linear','Cuneiform')      # signs that have to meet others, or have a hand of their own
def exact(c): return (block(c) or '').startswith(EXACT) or 0x239b<=c<=0x23b7 or 0x23d0==c or 0x25e2<=c<=0x25e5 or 0x23ba<=c<=0x23bd
V='written 1'
FINE={0x2b7e,0x2b7f}      # small arrows: the waves of Ringmend's thick strokes ate their heads
def kind(s,k,st):
    """what to do: '' nothing, 'wedge', 'solid'"""
    c=INV.get(s,{}).get(k); sc=SC.get(s,{}).get(str(k)) if s=='his' else None
    if sc in('Xpeo','Ugar') or sc=='Xsux' and st=='W': return 'wedge'
    if s not in SIGNS: return ''
    if s in WHOLE and c is None: return 'solid'
    return 'solid' if c is not None and CAT.get(c) in('So','Sm','Sk') and not exact(c) else ''
def turned(ss,st,thick=0):
    """W only: straight strokes that climb with the nib. thick: only those that are this thick in the model"""
    if st!='W': return False
    n=False
    for q in ss:
        if q.kind!=STROKE or q.fl&CLOSED or len(q.p)<2 or q.ang<900: continue
        a,b=q.p[0],q.p[-1]; d=math.hypot(b[0]-a[0],b[1]-a[1]); L=sum(math.hypot(v[0]-u[0],v[1]-u[1]) for u,v in zip(q.p,q.p[1:]))
        if d<150 or d<.96*L or thick and sum(v[2] for v in q.p)/len(q.p)<thick: continue
        th=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))%180
        if 24<th<58: q.ang=-20.; n=True
    return n
def prep(s,k,r,st):
    m=kind(s,k,st)
    if m=='wedge': return written.record(wedges.record(s,k,r),st,amount=.8,**({'wave':1.} if st=='R' else {}))
    if m=='solid':
        c=INV.get(s,{}).get(k)
        if c is not None:
            ss=zig.strokes(r)
            if turned(ss,st,0 if 'Arrow' in block(c) or 'Math' in block(c) else 1.5): key,seed,hs,adv,fine,_=struct.unpack_from('<IIffHH',r,0); r=pack(key,ss,adv,hs,seed,fine)
        return written.record(r,st,amount=1.15,**({'wave':1.} if st=='R' and c in FINE else {}))
    return r
def salt(s,k,r,st):
    """so that reink.py knows that the way of writing has changed"""
    m=kind(s,k,st)
    if m=='wedge': return b'wedge 1'
    if m=='solid':
        ss=zig.strokes(r); c=INV.get(s,{}).get(k); am=c is not None and ('Arrow' in block(c) or 'Math' in block(c)); t=c is not None and turned(ss,st,0 if am else 1.5)
        if st=='R' and c in FINE: return b'solid 5'
        return b'solid 4' if t and not am else b'solid 3' if written.big(ss) or t else b''
    return b''
