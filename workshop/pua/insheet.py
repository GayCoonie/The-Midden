import sys,os,pickle,re; sys.path[:0]=['/home/claude/w/code','/home/claude/w/pua']; os.chdir('/home/claude/w/code')
from skb import *; from store import unpack,skb as SKB; import insular as N, letters as L, ink as I, cairocffi as cairo
W=pickle.load(open('../out/where.pkl','rb')); PAR=os.environ.get("PAR","H=42 FRAC=0 ROUGH=0.8 SPLAT=0 CELL=4 TOL=1.3 SLIT=0 RHO=0.40 ANG=32 HMIN=17")
def paths(c):
    if c in L.C: r=parse(L.C[c]); X=[p[0] for q in r for p in q.p]; m=62; return [S([(x-min(X)+m,y,w) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in r],max(X)-min(X)+2*m
    s,k=W[c]
    if s=='core': return None
    a,ss=unpack(SKB(s)[k]); return ss,a
def latin(rows,out,s=.12,w=1900):
    recs=[pack(ord(c),N.habits(parse(r)),a) for c,(a,r) in {**N.L,'ı':(212,'100,440 100,40')}.items()]; g=run('W',recs,PAR+' AXIS=0','/tmp/in0'); h=int(1000*s); sf=cairo.ImageSurface(cairo.FORMAT_RGB24,w,h*len(rows)+20); cr=cairo.Context(sf); cr.set_source_rgb(1,1,1); cr.paint(); cr.set_source_rgb(0,0,0)
    for i,t in enumerate(rows):
        x=20;y=i*h+int(780*s)+10
        for ch in t:
            if ch==' ': x+=230*s; continue
            q=g.get(ord(ch))
            if q is None: x+=300*s; continue
            cpath(cr,q,x,y,s); cr.fill(); x+=(q.adv)*s
    sf.write_to_png(out)
if __name__=='__main__': latin(['abcdefghijklmnopqrstuvwxyzþðæƿ','ꞃꞅꝼ⁊ 0123456789 .,!?:-','ABCDEFGHIJKLMNOPQRS','TUVWXYZÞÐÆ','Hwæt! We Gardena in geardagum','The wild man of the woods writes quickly,','just a boxful of dozen vague jokes.'],sys.argv[1])
