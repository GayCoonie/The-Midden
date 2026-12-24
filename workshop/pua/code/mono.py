"""mono.py - the letters of the Code file: every one as wide as one cell.
A letter is the pen path of the main font, made narrower or wider and written again, so its strokes keep their weight. i, j, l, r, 1 and I get feet and heads.
WS and HAND choose the family; CELL gives the width."""
import sys,os,re,math,time; WS=os.environ.get('WS','/home/claude/w'); HAND=os.environ.get('HAND',''); HEREC=os.path.dirname(os.path.abspath(__file__)); st='R' if not HAND else 'W'
CELL=int(os.environ.get('CELL',{'goth':500,'insular':560}.get(HAND,560))); C=CELL
_was=os.getcwd(); sys.path[:0]=[WS+'/code','/home/claude/w/pua']; os.chdir(WS+'/code')
_a=sys.argv; sys.argv=['x',st]
import lgcfont as LG; from lgcfont import *; sys.argv=_a
os.chdir(_was)
def family():
    F=cov.FW if st=='W' else cov.FR; F.cache={}; w=os.getcwd(); os.chdir(WS+'/code'); LG.load_ext(F)
    if hasattr(LG,'give'): LG.give(F)
    os.chdir(w); return F
F=family(); NX=F.nx; XH,CAP=F.xh,F.cap
P=lambda *p,w=1.0,s=1,e=1: S([(float(a),float(b),w) for a,b in p],STROKE,s,e,NOLIM)
def ink_x(g):
    """left and right end of the ink"""
    b=F.box(g); return b[0],b[2]
g_=F.glyph
TGT=C*(.80 if HAND!='goth' else .78); _n=ink_x(g_(ord('n'))); K=TGT/(_n[1]-_n[0]); MAX=C-2*{'goth':16,'insular':16}.get(HAND,14)
def fit(g,w=None,cx=None,hs=1.0):
    """a letter in its cell: w = width of the ink, or as the rule says"""
    x0,x1=ink_x(g); W=x1-x0; n=NX*g.hs; w=w or min(max(W*K,W),MAX); k=max(.35,(w-2*n)/max(1,W-2*n)) if W>2*n+30 else 1.0
    m=(x0+x1)/2 if cx is None else cx; h=max(.74,min(1,k**.42)); r=Gl(C,T(g.s,lambda x,y:((x-m)*k+C/2,y)),g.hs*h*hs,src=g.src)
    r.anc={a:((v[0]-m)*k+C/2,v[1]) if isinstance(v,tuple) else v for a,v in (g.anc if g.anc else {}).items()}; return r
if __name__=='__main__':
    print(HAND or 'ringmend',st,'cell',C,'K',round(K,2),{c:[round(v) for v in ink_x(g_(ord(c)))] for c in 'iljrtfI1namwMW'})
