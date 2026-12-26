"""signs.py - signs that no list of lost bars had, and that read as another sign: punctuation, marks, letters that follow 16-pixel drawings, and the small rings of Bopomofo. They are written anew here, over what mendbars.py left in out/sk_STORE.skb. Run it after mendbars.py.
SIGNS came from Fieldhand, in the units of that font, where letters are .87 times as large. LIST and RINGS are in the units of the stores."""
import sys,os,math,struct,collections; sys.path[:0]=['/home/claude/w/pua/repair','/home/claude/w/code']
import numpy as np, paths
from skb import S,pack,crom,closed_crom,write_skb,DOT; from outl import read_skb; from store import unpack
def dot(x,y,r=44): return (1,[(x,y,r)],0,0)
def line(p,a=0,b=0,round_=True):
    q=crom([(float(x),float(y),1.,0) for x,y in p]) if round_ else p; return (0,[(float(v[0]),float(v[1]),1.) for v in q],a,b)
SIGNS={      # codepoint: (half the pen, strokes)
# U+1807 and U+11945 (Fieldhand changed both) stay: alone, a character gets another form than the plain table says, and that form was right
0xAB5B:(30,[line([(28,756),(66,650),(164,604),(262,650),(300,756)]),line([(28,326),(70,432),(164,478),(258,432),(300,326)])]),      # breve over inverted breve
0x55C:(33,[line([(56,566),(70,650),(130,692),(214,708),(278,756),(296,852)])]),      # Armenian exclamation mark: a wave, or it looks like the emphasis mark
0xAB6B:(32,[line([(40,86),(46,200),(42,318)]),line([(52,204),(214,210)])]),      # right tack
0xA673:(20,[line([(160,712),(20,380),(300,384),(160,712)],round_=False),line([(160,268),(302,600),(18,596),(160,268)],round_=False)]),      # Slavonic asterisk, a star with six points
0x1E6EE:(26,[line([(-350,630),(-224,634),(-98,628)]),line([(-222,762),(-226,630),(-222,498)])]),      # Tai Yo, signs above a letter
0x1E6EF:(25,[line([(-150,842),(-250,822),(-296,770),(-232,716),(-168,712)]),line([(-222,712),(-306,664),(-304,598),(-220,566),(-140,572),(-150,500),(-104,424)])]),
0x1363:(38,[line([(44,484),(168,490),(294,482)]),dot(168,322,48),dot(168,160,48)]),      # Ethiopic comma, semicolon and colon: the dash had become a dot
0x1364:(38,[line([(44,566),(168,572),(294,564)]),dot(168,408,46),dot(168,244,46),line([(40,88),(168,94),(298,86)])]),
0x1365:(38,[dot(168,498,48),line([(38,318),(166,324),(296,316)]),dot(168,146,48)]),
0x10F88:(40,[dot(92,44,52),dot(262,44,52)]),      # Old Uyghur, two dots
0x11175:(42,[line([(98,494),(96,330),(108,150),(136,44)]),line([(136,44),(196,72),(276,150)])]),      # Mahajani, section mark
0x11382:(34,[line([(96,214),(186,218),(256,138),(178,50),(88,92),(62,204),(88,300),(160,372),(238,378),(306,316),(334,238),(336,170)]),line([(340,262),(372,352),(444,394),(512,344),(530,232),(528,92),(540,-8),(588,-60),(680,-66),(772,-58)])]),      # Tulu-Tigalari
0x113BB:(24,[line([(-222,40),(-300,4),(-310,-70),(-240,-120),(-166,-90),(-154,-14),(-232,42)])]),
0x113CA:(28,[line([(44,400),(56,296),(132,252),(212,296),(224,400)])]),
0x113CE:(28,[line([(-364,796),(-348,676),(-258,628),(-168,676),(-152,796)])]),
0x113D2:(28,[line([(-338,-120),(-216,70)],round_=False),line([(-216,70),(-92,-120)],round_=False)]),
0x1094E:(46,[line([(62,20),(66,592)]),line([(66,580),(312,40)]),line([(318,20),(314,598)])]),      # Sidetic: two letters that were much thinner than the others
0x10954:(46,[line([(46,8),(122,330),(188,592)]),line([(192,592),(262,320),(342,8)])]),
0x10353:(44,[line([(240,612),(236,520),(238,420)]),line([(238,432),(150,232),(28,26)]),line([(236,432),(330,240),(452,20)])]),      # Old Permic Doi: a short stem on top of the two legs, it had become a thick point
}

LIST={}
LIST[0x102b7]=[([(62,38),(156,350),(250,650),(356,344),(463,38),(574,350),(684,650),(778,344),(872,38)],0,0),([(884,36),(470,33),(48,36)],0,0)]      # Carian, two triangles: the stored widths made it a double hair
LIST[0x16da]=[([(143,692),(143,520),(143,350),(143,180),(143,20)],0,0),([(150,684),(230,642),(310,594),(368,556)],0,2)]      # rune laguz: the twig had run into the stem
LIST[0x11a67]=[([(12,711),(150,676),(255,672),(384,703),(440,660),(447,513),(447,370),(447,230),(449,90),(467,-4)],0,0),([(210,650),(210,520),(210,385),(210,260),(212,170),(250,66)],0,0),([(48,478),(120,452),(205,430)],0,0),([(48,292),(120,312),(205,330)],0,0),([(218,384),(290,384),(368,384)],0,0)]      # Soyombo: a star of three short strokes on the stem
LIST[0x118c1]=[([(352,528),(300,538),(250,524),(212,482),(199,420),(197,330),(197,220),(196,140),(180,84),(140,48),(95,38),(42,44)],0,0)]      # Warang Citi ngaa, both hooks
ADV={0x102b7:934.,0x16da:396.,0x11a67:570.,0x118c1:392.}
RINGS=[0x31a1,0x31a2,0x31a3,0x31a5,0x31a7,0x31a9,0x31aa,0x31ab,0x31ae,0x31af,0x31b3]      # Bopomofo letters for Minnan and Hakka that end in a small ring. The brush had filled most of the rings, and U+31AA read as U+3127
def rings(store,where,R=84):
    """the ring gets as wide as the brush needs, as one round stroke instead of four quarters. The side that touches the letter stays, and the tail starts at the wider ring"""
    import math; from outl import read_skb; from store import unpack; from skb import closed_crom
    ks=[where[c][1] for c in RINGS if where[c][0]==store]; out={}
    if not ks: return out
    sk=read_skb(f'/home/claude/w/out/prebars/sk_{store}.skb')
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

K=1/.87
FULL={0x1094E,0x10954,0x55C,0x1807}      # strokes at a sharp angle: the brush would make itself thin there
def main():
    import json; ALSO=json.load(open('/home/claude/w/pua/repair/also.json')); W=dict(paths.W)      # a character gets the sign that the rules choose for it (chars.py), not always the one of the plain table
    for n,d in ALSO.items():
        for c in {*SIGNS,*LIST,*RINGS}:
            v=d.get('%X'%c)
            if v and W[c][0]==n: W[c]=(n,v[0]); print('%X stands at'%c,n,v[0])
    by=collections.defaultdict(dict)
    for c,(h,L) in SIGNS.items():
        if c in W: by[W[c][0]][W[c][1]]=('sign',c,h,L)
    for c,L in LIST.items(): by[W[c][0]][W[c][1]]=('line',c,0,L)
    for c in RINGS: by.setdefault(W[c][0],{})
    # letters of the hand-drawn Latin part that lgcfont.py takes from the store lgcx, and makes narrower and lower
    from fontTools.ttLib import TTFont
    t=TTFont(paths.O+'sub/lgcx.ttf',lazy=True); num={g:i for i,g in enumerate(t.getGlyphOrder())}; cm=t.getBestCmap()
    for m,c,h,L in by.pop('core',{}).values(): by['lgcx'][num[cm[c]]]=(m,c,h,[(kd,[(x/.75,y/.95,w) for x,y,w in p],a,b) for kd,p,a,b in L]); print('%X stands at lgcx'%c,num[cm[c]])
    for s,ks in {'liv':(16821,17506),'NotoSerifDivesAkuru':(456,459)}.items():
        q=paths.O+f'sk_{s}.skb'; sk=read_skb(q); old=read_skb(paths.O+f'prebars/sk_{s}.skb'); sk.update({k:old[k] for k in ks}); write_skb(q+'.new',list(sk.values())); os.replace(q+'.new',q)
    for s,D in by.items():
        q=paths.O+f'sk_{s}.skb'; pre=paths.O+'prebars/sk_%s.skb'%s
        if not os.path.exists(pre): import shutil; shutil.copy2(q,pre)
        sk=read_skb(q); old=read_skb(pre)
        for k,(m,c,h,L) in D.items():
            adv,o=unpack(old[k]); hs=struct.unpack_from('<f',old[k],8)[0]; seed=struct.unpack_from('<I',old[k],4)[0]
            if m=='sign':
                ss=[S([(x*K,y*K,(w*K if kd==1 else h/42.)) for x,y,w in p],kd,a,b,16 if c in FULL else 0,999.) for kd,p,a,b in L]; X=[p[0] for q_ in ss for p in q_.p]; Y=[p[0] for q_ in o for p in q_.p]
                d=(min(Y)+max(Y)-min(X)-max(X))/2 if adv<=0 or min(X)<0 else min(Y)-min(X); ss=[q_.map(lambda x,y:(x+d,y)) for q_ in ss]; adv=adv if adv<=0 or min(X)<0 else adv+(max(X)-min(X))-(max(Y)-min(Y))
            else: ss=[S([(x,y,1.) for x,y in p],0,a,b,0,999.) for p,a,b in L]; adv=ADV.get(c,adv)
            sk[k]=pack(k,ss,adv,hs,seed)
        r=rings(s,W) if any(W[c][0]==s for c in RINGS) else {}; sk.update(r); t=q+'.new'; write_skb(t,list(sk.values())); os.replace(t,q); print(s,len(D),'signs',len(r),'rings')
if __name__=='__main__': main()
