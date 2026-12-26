"""ownline.py - signs whose stored path is a double line. Two lines that run side by side make the pen go thin, to keep the white between them open, so the stroke came out as two hairs.
These get one line through the middle. thin.py finds such signs: it measures how thick every character is beside its neighbours"""
import sys; sys.path.insert(0,'/home/claude/w/code'); from skb import pack,S
TICK=([(318,800),(345,772),(370,738),(392,700),(410,655)],0,0)
HOOK=[(405,690),(403,645),(403,600),(402,500),(403,400),(408,300),(418,200),(433,115),(452,50),(482,5),(525,-30),(580,-47),(640,-46),(695,-32),(740,-5),(768,35),(778,90),(778,145),(774,201)]
LIST={0x3121:[([(216,566),(300,577),(400,598),(500,615),(600,632),(690,648),(724,650)],0,0),([(726,640),(690,535),(645,446),(593,364),(536,288),(473,219),(403,156),(328,99),(247,49),(160,5)],0,2),
              ([(316,399),(380,374),(441,344),(498,311),(550,277),(598,243),(640,207),(676,167),(706,122),(730,76)],2,0)],
      0x191cd:[TICK,(HOOK,0,2)],
      0x191ce:[TICK,(HOOK,0,2),([(563,480),(508,415),(449,353),(389,293),(326,234),(294,205)],0,2)],
      0x191cf:[TICK,(HOOK,0,2),([(495,446),(535,422),(568,396),(595,367),(622,318)],2,0)]}
LIST[0x102b7]=[([(62,38),(156,350),(250,650),(356,344),(463,38),(574,350),(684,650),(778,344),(872,38)],0,0),([(884,36),(470,33),(48,36)],0,0)]      # Carian, two triangles: the stored widths made it a double hair
LIST[0x16da]=[([(143,692),(143,520),(143,350),(143,180),(143,20)],0,0),([(150,684),(230,642),(310,594),(368,556)],0,2)]      # rune laguz: the twig had run into the stem
LIST[0x11a67]=[([(12,711),(150,676),(255,672),(384,703),(440,660),(447,513),(447,370),(447,230),(449,90),(467,-4)],0,0),([(210,650),(210,520),(210,385),(210,260),(212,170),(250,66)],0,0),([(48,478),(120,452),(205,430)],0,0),([(48,292),(120,312),(205,330)],0,0),([(218,384),(290,384),(368,384)],0,0)]      # Soyombo: a star of three short strokes on the stem
LIST[0x118c1]=[([(352,528),(300,538),(250,524),(212,482),(199,420),(197,330),(197,220),(196,140),(180,84),(140,48),(95,38),(42,44)],0,0)]      # Warang Citi ngaa, both hooks
ADV={0x102b7:934.,0x16da:396.,0x11a67:570.,0x118c1:392.}; NEW=[0x102b7,0x16da,0x11a67,0x118c1]
def lines(store,where):
    return {where[c][1]:pack(where[c][1],[S([(x,y,1.) for x,y in p],0,a,b,0,999.) for p,a,b in L],ADV.get(c,1000.)) for c,L in LIST.items() if where[c][0]==store}
RINGS=[0x31a1,0x31a2,0x31a3,0x31a5,0x31a7,0x31a9,0x31aa,0x31ab,0x31ae,0x31af,0x31b3]      # Bopomofo letters for Minnan and Hakka that end in a small ring. The brush had filled most of the rings, and U+31AA read as U+3127
def rings(store,where,R=84):
    """the ring gets as wide as the brush needs, as one round stroke instead of four quarters. The side that touches the letter stays, and the tail starts at the wider ring"""
    import math; from outl import read_skb; from store import unpack; from skb import closed_crom
    ks=[where[c][1] for c in RINGS if where[c][0]==store]; out={}
    if not ks: return out
    sk=read_skb(f'/home/claude/par/out/sk_{store}.skb')
    for k in ks:
        adv,L=unpack(sk[k]); C={}
        for i,q in enumerate(L):      # quarters of a circle: from the middle straight up or down to the middle straight left or right
            if len(q.p)!=12: continue
            (x0,y0),(x1,y1)=q.p[0][:2],q.p[-1][:2]
            for cx,cy,r in((x0,y1,abs(y1-y0)),(x1,y0,abs(y1-y0))):
                if 35<r<75 and all(abs(math.hypot(x-cx,y-cy)-r)<.09*r for x,y,_ in q.p): C.setdefault((round(cx/6),round(cy/6)),[]).append((i,cx,cy,r)); break
        C=[v for v in C.values() if len(v)>=3]
        if len(C)!=1: raise ValueError(f'{store} {k}: {len(C)} rings')
        v=C[0]; arcs={i for i,*_ in v}; cx,cy,r=(sum(a[j] for a in v)/len(v) for j in(1,2,3)); rest=[q for i,q in enumerate(L) if i not in arcs]; tail=[q for q in rest if abs(math.hypot(q.p[0][0]-cx,q.p[0][1]-cy)-r)<13 and len(q.p)==10]
        near=min(((math.hypot(x-cx,y-cy),x,y) for q in rest if q not in tail for x,y,_ in q.p),key=lambda t:abs(t[0]-r)); d=max(1.,near[0]); s=(R-r)/d; nx,ny=cx+(cx-near[1])*s,cy+(cy-near[2])*s
        for q in tail:
            n=len(q.p); a=math.atan2(q.p[0][1]-cy,q.p[0][0]-cx); mx,my=nx+R*math.cos(a)-q.p[0][0],ny+R*math.sin(a)-q.p[0][1]; q.p=[(x+mx*(1-j/(n-1)),y+my*(1-j/(n-1)),w) for j,(x,y,w) in enumerate(q.p)]
        a0=math.atan2(near[2]-ny,near[1]-nx); ring=[(nx+R*1.04*math.cos(a0+2*math.pi*j/14),ny+R*.98*math.sin(a0+2*math.pi*j/14),1.) for j in range(15)]
        out[k]=pack(k,rest+[S(ring,0,0,0,0,999.)],adv); 
    return out
lines0=lines
def lines(store,where): return {**lines0(store,where),**rings(store,where)}
