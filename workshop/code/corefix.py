"""corefix.py - the letters put right after the whole hand-drawn core (4,486 signs) was compared, sign by sign, with Unicode 18's charts and with Unifont.

Three kinds of correction live here:
  RECIPES   signs that repeated a neighbour (Greek symbols, script r, a capital turned h ...) and now have their own drawing
  strokes   letters "with stroke", "with oblique stroke", "with middle tilde" ...: the stroke used to hide inside the heavy letter; it now runs past
            the letter on both sides and a narrow white edge keeps it apart from what it crosses
  marks     accents that span two letters, accents that belong below, arrows that had lost their heads
cov.py calls apply() on both faces, so every program that asks a Face for a glyph gets the corrected one."""
import math
from derive import Gl,T
from skb import *
def ink(rec):
    ss=parse(rec)
    for q in ss:
        if q.kind==STROKE: q.fl|=NOLIM
    return ss
# ---------------------------------------------------------------- signs with a drawing of their own
WODE={
 'ϱ':(372,"86,96 86,380 176,458 262,386 262,124 166,42 90,104; [s1]86,130 86,-60 150,-160 262,-170 322,-104"),
 'ϼ':(346,"[e2]90,100 86,-110 60,-226; 86,60 86,380 176,458 260,386 260,124 164,42 90,108; [w.6]-14,-96 190,-80"),
 'ϒ':(470,"[s1]232,400 232,90 280,42; ~46,560 54,640 112,700 176,660 214,540 232,390; ~424,570 410,650 352,702 290,660 250,540 232,390"),
 'ϖ':(520,"168,430 104,372 104,116 166,42 252,120 252,320; 252,120 336,42 406,120 406,372 360,430; [w.85]~14,372 44,446 130,452 370,440 456,452 496,512"),
 'ϐ':(352,"~116,486 214,520 276,600 236,690 150,680 98,560 86,420; 86,460 86,130 172,42 264,130 264,326 180,410 94,320"),
 'ϑ':(400,"~20,300 60,392 112,352 112,150 184,44 274,130 300,330 280,560 214,700 134,650 128,520 210,410 366,392"),
 'ϰ':(372,"~34,392 78,458 128,400 180,250; [w1.05]318,458 188,262 46,42; ~186,250 232,90 288,46 336,112"),
 'φ':(464,"~176,458 92,380 84,210 150,70 250,42 360,120 384,290 330,430 264,450 232,360 232,200; [s1]232,300 232,-220"),
 'Ҝ':(580,"[s1]48,694 118,642 118,90 162,42; [w.6]118,366 360,384; [w.6]236,540 236,206; 350,386 428,690 506,628; [s1]352,372 452,110 530,40"),
 'ҝ':(456,"54,456 86,424 86,60; [w.55]86,256 290,268; [w.55]186,392 186,126; 390,460 280,276; [s1]284,264 364,96 420,46"),
 'ɬ':(258,"92,748 124,716 124,106 180,44; [w.58]~226,348 130,300 48,292 22,350 56,404 110,376 150,306"),
 'ʾ':(190,"[w.62]~50,742 128,720 146,650 116,584 46,560"),'ʿ':(190,"[w.62]~140,742 62,720 44,650 74,584 144,560"),
 '˒':(190,"[w.62]~50,342 128,320 146,250 116,184 46,160"),'˓':(190,"[w.62]~140,342 62,320 44,250 74,184 144,160"),
 'ꭚ':(346,"54,456 86,424 86,116 156,44 262,134; [s1]236,330 262,300 262,66 172,-126 46,-206"),
 '\U0001df37':(300,"60,744 94,712 94,110 150,42 222,92; 94,640 170,718 246,650; [w.8]~222,104 226,0 212,-96 140,-140 84,-100"),
 '\U0001d4c7':(330,"[w.5]~14,176 74,230 142,360 178,452; [w.72]190,456 108,44; [w.62]~128,180 196,370 270,460 322,420"),
 '\U0001d4fb':(360,"[w.7]~14,176 78,230 150,360 188,452; [w1.15]204,456 116,44; [w.95]~138,180 208,370 290,462 348,412"),
}
WODE.update({'ϲ':'c','Ϲ':'C','Ɥ':'Ч'})
RING={
 'ϱ':(470,"~120,100 180,62 290,66 368,150 374,300 300,430 190,446 110,360 94,200 96,40 130,-90 250,-150 380,-110"),
 'ϼ':(470,"~98,-190 94,60 100,320 170,430 280,446 366,340 370,190 290,72 180,66 110,120; [w.45]-14,-96 220,-94"),
 'ϒ':(560,"~280,70 280,240 276,380 236,540 160,634 70,560; ~284,360 330,540 404,634 490,560"),
 'ϖ':(660,"[w.8]~190,420 106,320 100,170 180,68 280,110 326,240; [w.8]~330,240 374,110 474,68 556,170 550,320 466,420; [w.62]~34,392 80,470 200,458 450,458 580,470 632,540"),
 'ϐ':(470,"~250,430 376,520 380,630 262,672 150,590 104,420 88,240 140,96 252,62 362,130 376,270 292,376 170,350"),
 'ϑ':(520,"~44,330 120,404 140,240 190,80 300,66 390,170 408,380 360,590 260,664 170,590 200,460 310,392 474,384"),
 'ϰ':(600,"[w.8]~40,330 84,440 176,440 236,340 282,250; [w.92]~540,452 420,350 280,190 120,68; [w.8]~320,250 360,120 446,62 540,86 566,190"),
 'ϵ':(410,"~352,410 270,448 160,420 96,320 96,200 160,96 270,64 356,110; [w.7]110,258 306,262"),
 'φ':(620,"~196,446 108,350 94,210 174,90 320,62 468,120 524,270 474,420 376,446 328,340 322,120; ~322,240 322,20 318,-190"),
 'ϕ':(580,"[c]~290,450 150,396 94,258 150,118 290,64 430,118 486,258 430,396; ~290,700 290,260 288,-190"),
 'Ҝ':(740,"98,632 98,70; [w.4]130,348 440,352; [w.42]270,540 270,160; ~664,632 540,470 430,356; ~440,344 560,220 694,70"),
 'ҝ':(620,"92,446 92,70; [w.36]120,256 380,260; [w.38]234,410 234,106; ~546,446 460,350 366,264; ~376,250 466,160 574,70"),
 'ɬ':(330,"~150,672 150,250 168,110 254,66; [w.42]~290,392 170,336 70,322 36,390 80,452 146,410 200,340"),
 'ʾ':(260,"[w.4]~62,744 160,720 188,640 160,560 62,534"),'ʿ':(260,"[w.4]~198,744 100,720 72,640 100,560 198,534"),
 '˒':(260,"[w.4]~62,364 160,340 188,260 160,180 62,154"),'˓':(260,"[w.4]~198,364 100,340 72,260 100,180 198,154"),
 'ꭚ':(440,"88,446 220,120; ~322,300 260,140 180,-40 66,-138"),
 '\U0001df37':(420,"~96,690 94,360 108,150 200,72 300,120; ~104,520 160,640 260,686 344,620; [w.66]~300,130 304,-20 250,-120 130,-120"),
 '\U0001d4c7':(400,"[w.34]~20,190 90,260 160,380 196,440; [w.5]~214,446 170,250 126,70; [w.46]~150,220 220,380 300,450 366,400"),
 '\U0001d4fb':(430,"[w.5]~20,190 96,260 170,380 208,440; [w.8]~230,446 184,250 136,70; [w.7]~164,220 236,380 322,450 392,396"),
}
RING.update({'ϲ':'c','Ϲ':'C'})
TITLO={'W':"[w.6]-128,104 -112,158 112,158 128,214",'R':"[w.42]-156,96 -140,160 140,162 156,226"}
# ---------------------------------------------------------------- strokes that cross a letter
def edge(q,F,r):
    """the white edge under a crossing stroke"""
    return S([(x,y,r) for x,y,_ in q.p],CUT)
def across(F,g,P,w,ang=999.0,smooth=False,gap=None):
    """lay a stroke along P over the letter, with its white edge; w = share of the full nib"""
    p=crom([(x,y,w,False) for x,y in P]) if smooth else densify([(x,y,w) for x,y in P],24)
    q=S(p,STROKE,0,0,NOLIM,ang); half=(44*w*.62 if F.st=='W' else 66*w); g.s+= [edge(q,F,half+(gap or (15 if F.st=='W' else 17))),q]; return g
def seat(F,g):
    """leave a little room at both sides, so that the stroke does not run into the neighbours"""
    p=F.nx*.42; X=[x for q in g.s if q.kind==STROKE for x,_,_ in q.p]; lo,hi=min(X)-p,max(X)+p
    if lo<4: g.s=T(g.s,lambda x,y:(x+4-lo,y)); g.adv+=4-lo; hi+=4-lo
    g.adv=max(g.adv,hi+4); return g
def base(F,c):
    g=F.glyph(ord(c) if isinstance(c,str) else c)
    return None if g is None else Gl(g.adv,g.copy().s,g.hs,src=g.src if g.src.startswith('skel') else 'derived')
def dims(F,g,H): b=F.box(g); return b[0],b[2],(b[0]+b[2])/2,b[2]-b[0]
def steep(c,H,cx=None,k=1.0):
    """a slash from below the foot of the letter to above its head"""
    def f(F):
        g=base(F,c); h={'x':F.xh,'c':F.cap,'t':F.xh+96}[H]
        if g is None: return None
        x0,x1,m,w=dims(F,g,h); m=m if cx is None else x0+cx*w; d=min(230,max(118,w*.46+16))*k; return seat(F,across(F,g,[(m-d,-78),(m+d,h+78)],.55 if F.st=='W' else .40,6.0 if F.st=='W' else 999.0))
    return f
def slant(c,H,at=.5,rise=66):
    """the old Latvian stroke: nearly level, a little higher on the right, across the whole letter"""
    def f(F):
        g=base(F,c)
        if g is None: return None
        h=F.xh if H=='x' else F.cap; x0,x1,m,w=dims(F,g,h); y=at*h; r=rise*(.8 if H=='x' else 1); return seat(F,across(F,g,[(x0-46,y-r),(x1+46,y+r)],.5 if F.st=='W' else .38,84.0 if F.st=='W' else 999.0))
    return f
def bar(c,ys,H,left=74,right=112,stem=None,w=None):
    """level bars through the upright on the left (or through `stem`, a share of the width)"""
    def f(F):
        g=base(F,c)
        if g is None: return None
        h={'x':F.xh,'c':F.cap,'a':F.asc}[H]; x0,x1,m,wd=dims(F,g,h); s=x0+F.nx if stem is None else x0+stem*wd
        for y in (ys if isinstance(ys,tuple) else (ys,)): across(F,g,[(s-F.nx-left*(1 if F.st=='W' else .9),y*h-6),(s+right*(1 if F.st=='W' else 1.15),y*h+6)],.55 if F.st=='W' else (w or .42))
        return seat(F,g)
    return f
def leg(c,H,high=False):
    """k with a short stroke across its lower leg, and with the bar through its stem as well"""
    def f(F):
        g=(bar(c,.80 if H=='c' else .82,'c' if H=='c' else 'a')(F) if high else base(F,c))
        if g is None: return None
        h=F.cap if H=='c' else F.xh; q=base(F,c); d=g.adv-q.adv; x0,x1,m,w=dims(F,q,h); cx=x0+d+(.70 if F.st=='W' else .74)*w; cy=.20*h if H=='c' else .22*h; e=84 if H=='c' else 74
        return seat(F,across(F,g,[(cx-e,cy-e*.86),(cx+e,cy+e*.86)],.5 if F.st=='W' else .36,92.0 if F.st=='W' else 999.0))
    return f
def queue(c,H):
    """q with a long pen stroke that comes down its right side and crosses under it"""
    def f(F):
        g=base(F,c)
        if g is None: return None
        h=F.cap if H=='c' else F.xh; x0,x1,m,w=dims(F,g,h); x1=x1 if c!='Q' else x0+.86*w; r=F.nx
        across(F,g,[(x1+10,h*.70),(x1+r+34,h*.66),(x1+r+8,h*.36),(x1-r*1.4,h*.04),(m-r*.6,-148)],.7 if F.st=='W' else .46,smooth=True); g.adv=max(g.adv,x1+r*2+70); return g
    return f
def wave(c,y,H,x=None,half=None):
    """a tilde through the letter"""
    def f(F):
        g=base(F,c)
        if g is None: return None
        h={'x':F.xh,'c':F.cap}[H]; x0,x1,m,w=dims(F,g,h); cx=m if x is None else x(F,x0,x1); e=(w/2+44) if half is None else half; Y=y(F) if callable(y) else y*h; a=34 if F.st=='W' else 38
        across(F,g,[(cx-e,Y-a),(cx-e*.52,Y+a),(cx+e*.42,Y-a*.86),(cx+e,Y+a)],.55 if F.st=='W' else .36,smooth=True)
        return seat(F,g)
    return f
def foot(c,y,H,right):
    """g with a bar low down"""
    def f(F):
        g=base(F,c)
        if g is None: return None
        x0,x1,m,w=dims(F,g,F.cap); s=x1-F.nx; a=130 if right else 116; b=66 if right else 74; return seat(F,across(F,g,[(s-a,y(F)-5),(s+b,y(F)+5)],.55 if F.st=='W' else .42))
    return f
def like(c,k=None,kx=None,turn=None):
    def f(F):
        g=F.glyph(ord(c))
        if g is None: return None
        if k is None: r=base(F,c)
        else: r=F.scaled(g,F.xh/F.cap,kx=kx or .82,hs=.9)
        return r
    return f
def styled(c,sl,hs):
    def f(F):
        g=F.glyph(ord(c)); 
        return None if g is None else Gl(int(g.adv*1.05),T(g.s,lambda x,y:(x*1.05+y*sl-sl*F.xh*.5,y)),hs*g.hs,src='derived')
    return f
def ypsilon(F):
    """upsilon with hooks and its accent at the left, where Greek capitals carry it"""
    g=F.glyph(0x3d2); m=T(F.marks['acute'],lambda x,y:(x*.8,y*.95+F.cap-230)); w=F.nx*2.2; r=Gl(g.adv+w,T(g.s,lambda x,y:(x+w,y))+T(m,lambda x,y:(x+F.nx+18,y)),g.hs,src='derived')
    lo=min(x for q in r.s for x,_,_ in q.p)-F.nx*.6
    if lo<10: r.s=T(r.s,lambda x,y:(x+10-lo,y)); r.adv+=10-lo
    return r
stemd=lambda F,x0,x1: (x0+F.nx if F.st=='W' else x1-F.nx)
STROKES={
 0x23a:steep('A','c'),0x23b:steep('C','c'),0x23c:steep('c','x'),0x23e:steep('T','c',.5),0x246:steep('E','c'),0x247:steep('e','x'),0x2c65:steep('a','x'),0x2c66:steep('t','t'),
 0xa7b8:steep('U','c'),0xa7b9:steep('u','x'),0xa7cc:steep('S','c'),0xa7cd:steep('s','x'),0xa75e:steep('V','c'),0xa75f:steep('v','x'),
 0x24c:bar('R',.44,'c'),0x2c63:bar('P',.66,'c'),0x2c60:bar('L',(.36,.58),'c'),0x2c61:bar('l',(.38,.58),'a',right=92),0xa740:bar('K',.80,'c'),0xa748:bar('L',.80,'c'),0xa749:bar('l',.80,'a',right=92),0xa798:bar('F',.70,'c',right=150),
 0xa742:leg('K','c'),0xa743:leg('k','x'),0xa744:leg('K','c',True),0xa745:leg('k','x',True),
 0xa7a0:slant('G','c'),0xa7a1:slant('g','x',.60),0xa7a2:slant('K','c',.46),0xa7a3:slant('k','x',.52),0xa7a4:slant('N','c'),0xa7a5:slant('n','x'),0xa7a6:slant('R','c',.62),0xa7a7:slant('r','x',.42),0xa7a8:slant('S','c'),0xa7a9:slant('s','x'),
 0xa758:queue('Q','c'),0xa759:queue('q','x'),0x1e9c:slant('ſ','x',.62,74),
 0x1e4:foot('G',lambda F:F.cap*.24,'c',True),0x1e5:foot('g',lambda F:-74,'x',False),
 0x1d6c:wave('b',lambda F:F.xh+104,'x',lambda F,a,b:a+F.nx,128),0x1d6d:wave('d',lambda F:F.xh+104,'x',lambda F,a,b:(b-F.nx if F.st=='R' else (a+b)/2),128),0x1d6e:wave('f',.40,'x'),
 0x1d6f:wave('m',.44,'x'),0x1d70:wave('n',.44,'x'),0x1d71:wave('p',lambda F:-112,'x',lambda F,a,b:a+F.nx,118),0x1d72:wave('r',.40,'x'),0x1d74:wave('s',.5,'x'),0x1d75:wave('t',.44,'x'),0x1d76:wave('z',.5,'x'),
 0xab4b:like('\uab6c',1),0xab4c:like('\uab6d',1),0x3d3:ypsilon,0x1d770:styled('α',0,1.22),0x1d7aa:styled('α',.21,1.22)}
RONLY={0xa78d:like('Ч')}
# ---------------------------------------------------------------- marks
def arrows(kind):
    """below the letter: a two-headed arrow, an arrow that points up, and the long arrow under two letters"""
    def f(F):
        mc=F.mc
        if F.st=='W':
            if kind=='lr': r="[w.42]%d,-140 %d,-140; [w.42]%d,-88 %d,-140 %d,-192; [w.42]%d,-88 %d,-140 %d,-192"%(mc-130,mc+130,mc-74,mc-136,mc-74,mc+74,mc+136,mc+74)
            elif kind=='up': r="[w.42]%d,-236 %d,-92; [w.42]%d,-156 %d,-86 %d,-156"%(mc,mc,mc-64,mc,mc+64)
            else: r="[w.5]-300,-150 286,-150; [w.5]210,-86 298,-150 210,-214"
        else:   # tails this small turn into blobs, so Ringmend's arrows are bare lines
            if kind=='lr': r="[h]%d,-150,15 %d,-150,15; [h]%d,-90,15 %d,-150,17 %d,-210,15; [h]%d,-90,15 %d,-150,17 %d,-210,15"%(mc-150,mc+150,mc-84,mc-156,mc-84,mc+84,mc+156,mc+84)
            elif kind=='up': r="[h]%d,-268,15 %d,-100,15; [h]%d,-170,15 %d,-94,17 %d,-170,15"%(mc,mc,mc-78,mc,mc+78)
            else: r="[w.4]-330,-160 250,-160; [h]236,-84,17 330,-160,22 236,-236,17; [h]230,-160,22 326,-160,20"
        g=Gl(0,ink(r),src='mark')
        g.anc={'mark':(0,0),'cls':'dbot'} if kind=='long' else {'mark':(mc,0),'cls':'bot','mtop':(mc,F.xh+F.mh),'mbot':(mc,-F.mh-70)}; return g
    return f
def tiny(kind,at):
    """plus, tack, number sign and arrows at accent size; at = 'top', 'bot' or 'mod' (a sign of its own in the middle of the line)"""
    def f(F):
        W=F.st=='W'; e=92 if W else 122; x=F.mc if at!='mod' else (136 if W else 172); y={'top':F.xh+92+e,'bot':-86-e,'mod':F.xh/2}[at]; n='[w.5]' if W else '[w.34]'; L=lambda a,b,c,d,q=n: '%s%d,%d %d,%d'%(q,x+a,y+b,x+c,y+d); H=lambda a,b,c,d,k=(12 if W else 15): '[h]%d,%d,%d %d,%d,%d'%(x+a,y+b,k,x+c,y+d,k)
        if kind=='plus': r=[L(-e,-4 if W else 0,e,4 if W else 0),L(0,e,0,-e)]
        elif kind=='minus': r=[L(-e,-3,e,3)]
        elif kind=='up': r=[L(-e,-e*.8,e,-e*.8+6),L(0,e,0,-e*.75)]
        elif kind=='down': r=[L(-e,e*.8,e,e*.8+6),L(0,e*.75,0,-e)]
        elif kind=='hash': r=[H(-e*.42,-e,-e*.26,e),H(e*.26,-e,e*.42,e),H(-e,e*.30,e,e*.36),H(-e,-e*.36,e,-e*.30)]
        elif kind=='arrow up': r=[H(0,-e,0,e*.92,15),H(-e*.62,e*.28,0,e,15),H(0,e,e*.62,e*.28,15)]
        elif kind=='arrow down': r=[H(0,e,0,-e*.92,15),H(-e*.62,-e*.28,0,-e,15),H(0,-e,e*.62,-e*.28,15)]
        ss=ink('; '.join(r))
        if at=='mod': return Gl(int(x*2),ss,src='derived')
        g=Gl(0,ss,src='mark'); g.anc={'mark':(F.mc,F.xh if at=='top' else 0),'cls':at,'mtop':(F.mc,F.xh+92+2*e),'mbot':(F.mc,-86-2*e)}; return g
    return f
def longarrow(F):
    y=F.xh+176; r="[w.5]-300,%d 286,%d; [w.5]210,%d 298,%d 210,%d"%(y,y,y+64,y,y-64) if F.st=='W' else "[w.4]-330,%d 250,%d; [h]236,%d,17 330,%d,22 236,%d,17; [h]230,%d,22 326,%d,20"%(y,y,y+76,y,y-76,y,y)
    g=Gl(0,ink(r),src='mark'); g.anc={'mark':(0,F.xh),'cls':'dtop'}; return g
def dots(rec,cls):
    def f(F):
        g=Gl(0,T(ink(rec),lambda x,y:(x+F.mc,y)),src='mark'); g.anc={'mark':(F.mc,0 if cls=='bot' else F.xh/2),'cls':cls,'mtop':(F.mc,F.xh+F.mh),'mbot':(F.mc,-F.mh)}; return g
    return f
MARKS={0x5c8:dots('o 0,-112,25; o 0,-196,25','bot'),0x5c9:dots('o 0,300,33','mid'),0x31f:tiny('plus','bot'),0x1ac8:tiny('plus','top'),0x2d6:tiny('plus','mod'),0x2d7:tiny('minus','mod'),0x31d:tiny('up','bot'),0x31e:tiny('down','bot'),0x1df5:tiny('up','top'),0x2d4:tiny('up','mod'),0x2d5:tiny('down','mod'),
 0x1ac6:tiny('hash','top'),0x1aea:tiny('arrow up','top'),0x1ab3:tiny('arrow down','top'),0x1aeb:longarrow,0x34d:arrows('lr'),0x34e:arrows('up'),0x362:arrows('long')}
def apply(F):
    A=WODE if F.st=='W' else RING
    for c,v in A.items(): F.A[c]=F.A[v] if isinstance(v,str) else v
    F.marks['titlo']=ink(TITLO[F.st]); F.fix={**STROKES,**MARKS,**(RONLY if F.st=='R' else {})}
