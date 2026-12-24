"""place.py STYLE MAIN.ttf - inks the 2,818 pictures at the sizes that a family's own tiles, cards, chess men and emoji have
-> /tmp/pua/pics_STYLE[HAND].pkl {codepoint: (outline, width, margin, mark, kind, 'pics')}, read by private.py"""
import sys,time,pickle
from font import *
from allpics import D
from signs import LAUNDRY_MARKS
from safety import NFPA
from fontTools.ttLib import TTFont
st=sys.argv[1]; f=TTFont(sys.argv[2],lazy=True); cm=f.getBestCmap(); gl=f['glyf']; hm=f['hmtx'].metrics
def ref(ch): g=gl[cm[ord(ch)]]; return g.xMin,g.yMin,g.xMax,g.yMax,hm[cm[ord(ch)]][0]
TI,TV,CA,CH,DI,MJ,EM=(ref(c) for c in '🀱🁣🂡♔⚀🀫😀')
mid=lambda r:(r[1]+r[3])/2; side=lambda r:(r[4]-(r[2]-r[0]))/2
bb=pickle.load(open(f'/tmp/pua/bb_{st}{HAND}.pkl','rb')); ht=lambda c: bb[c][3]-bb[c][1]; wd=lambda c: bb[c][2]-bb[c][0]
P={}      # codepoint: scale, height of the grid's middle, margin at each side (or None), fixed width, zero width
for c in D:
    if 0xFC100<=c<=0xFC165: h=wd(c)>ht(c); k=(TI[2]-TI[0])/101; P[c]=(k,mid(TI) if h else mid(TV),side(TI),(TI if h else TV)[4],0)
    elif 0xFC170<=c<=0xFC1AA: P[c]=((DI[3]-DI[1])/97,mid(DI),side(DI),None,0)
    elif 0xFC1B0<=c<=0xFC2D5: P[c]=((CA[3]-CA[1])/101,mid(CA),max(24,side(CA)),None,0)
    elif 0xFC2E2<=c<=0xFC3AF: P[c]=((CH[3]-CH[1])/100,mid(CH),side(CH),None,0)
    elif 0xFC400<=c<=0xFC407: P[c]=((MJ[3]-MJ[1])/101,mid(MJ),side(MJ),None,0)
    elif c in range(0xFC840,0xFC894) or c in range(0xFD200,0xFD2D6): P[c]=(8.4,356,46,None,0)
    elif 0xFC8A0<=c<=0xFC8F2: P[c]=(9.4,350,None,1040,c in LAUNDRY_MARKS)
    elif c==0xFC934 or c in NFPA: P[c]=(U,342,None,1140,c in NFPA)
    elif 0xFF300<=c<=0xFF333 or c in range(0xFF056,0xFF070) or (c in range(0xFF08D,0xFF0EC) and c!=0xFF0FE) or c==0xFF084: P[c]=(8.4,356,46,None,0)
    elif 0x100200<=c<=0x1004EE: P[c]=(U,342,None,1300,c>=0x10023E)
    elif c in(0xFF060,): P[c]=(8.4,356,46,None,0)
    else: P[c]=(U,342,60,None,0)
if __name__=='__main__':
    t=time.time(); L={c:lay(st,D[c],k=P[c][0],y0=P[c][1],x0=0 if not P[c][3] else P[c][3]/2*(-1 if P[c][4] else 1),small=600 if 0xFF056<=c<=0xFF0EB or c>=0xFF300 else 250) for c in D}; G=inkall(st,L,'pl'); O={}
    for c,(k,y,m,w,z) in P.items():
        q=G[c]; assert q is not None and len(q.x),hex(c); O[c]=(q,0 if z else (w if w and m is None else None),m if not w else None,None,'ink','pics')
        if w and m is not None: O[c]=(q,w,None,None,'ink','pics')
    pickle.dump(O,open(f'/tmp/pua/pics_{st}{HAND}.pkl','wb')); ys=[(int(q[0].y.min()),int(q[0].y.max())) for q in O.values()]; print(st,HAND,len(O),'zero width',sum(1 for p in P.values() if p[4]),'ink',min(a for a,_ in ys),max(b for _,b in ys),'%.0f s'%(time.time()-t))
    pickle.dump((L,P),open(f'/tmp/pua/picpaths_{st}{HAND}.pkl','wb'))
