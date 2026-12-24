"""monolook.py OUT [S] - some lines of text in cells, straight from the pen paths"""
import sys; from mono import *; import cairocffi as cairo
def inkletters(D,tag='mono'):
    """{key: Gl} -> outlines"""
    ks=list(D); par=PR['LAT'+st]; return {n:g for n,g in ((ks[k],v) for k,v in run(st,[pack(i,[S(densify(q.p,24) if q.kind==STROKE and len(q.p)<4 else q.p,q.kind,q.st,q.en,q.fl,q.ang) for q in D[n].s],C,D[n].hs,seed=hash_(str(n)),fine=1) for i,n in enumerate(ks)],par,f'/tmp/{tag}{HAND}{os.getpid()}').items())}
TXT='''abcdefghijklmnopqrstuvwxyz
ABCDEFGHIJKLMNOPQRSTUVWXYZ
0123456789 Il1| O0oQ S5$ B8
{}[]()<> /\\ ;:,.'"`~!?@#%^&*
if (i != j) return list[1];
fn main() -> Result<String, E>
þðæßſŋłøœ ÅÉÜÑçñîėųẤ ΑΩαβγλμπω
ЖШЩЮЯбгджфщыюя «»„“” —–… €£¥'''
if __name__=='__main__':
    out=sys.argv[1]; s=float(sys.argv[2]) if len(sys.argv)>2 else .1
    try: import monoforms; mk=monoforms.make
    except ImportError: mk=lambda c: fit(g_(c)) if g_(c) else None
    cs=sorted({ord(c) for c in TXT if c not in ' \n'}); D={c:mk(c) for c in cs}; print('none',[chr(c) for c in cs if D[c] is None]); D={c:v for c,v in D.items() if v}; G=inkletters(D)
    L=TXT.split('\n'); LH=1250; W=int(max(map(len,L))*C*s)+10; H=int(len(L)*LH*s)+10; sf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); cr=cairo.Context(sf); cr.set_source_rgb(1,1,1); cr.paint()
    for r,l in enumerate(L):
        y=5+(r*LH+950)*s
        for i,ch in enumerate(l):
            cr.set_source_rgb(.88,.92,1) if (i+r)%2 else cr.set_source_rgb(1,1,1); cr.rectangle(5+i*C*s,5+r*LH*s,C*s,LH*s); cr.fill()
        for i,ch in enumerate(l):
            if ord(ch) in G: cr.set_source_rgb(0,0,0); cpath(cr,G[ord(ch)],5+i*C*s,y,s); cr.fill()
    sf.write_to_png(out)
