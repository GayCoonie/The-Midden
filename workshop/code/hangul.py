"""hangul.py - original jamo, drawn as strokes and set into syllable frames.
Every jamo is a list of strokes in a unit box (0..1, y up). Frames depend on the vowel's shape and on whether a final sits below."""
from skb import S
import math
def arc(cx,cy,rx,ry,a0=90,a1=-270,n=20): return [(cx+rx*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+ry*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
RING=arc(.5,.5,.42,.42)[:-1]
C={ # single consonants
'g':[[(.08,.86),(.90,.86),(.86,.50),(.66,.04)]],
'n':[[(.12,.92),(.12,.12),(.94,.14)]],
'd':[[(.10,.88),(.90,.88)],[(.12,.88),(.12,.10),(.94,.12)]],
'r':[[(.10,.92),(.88,.92),(.88,.54),(.12,.52),(.12,.10),(.94,.12)]],
'm':[[(.14,.90),(.14,.10)],[(.14,.88),(.88,.88),(.88,.10)],[(.14,.12),(.88,.12)]],
'b':[[(.14,.95),(.14,.08)],[(.88,.95),(.88,.08)],[(.14,.55),(.88,.55)],[(.14,.10),(.88,.10)]],
's':[[(.52,.94),(.44,.56),(.04,.08)],[(.48,.62),(.74,.36),(.97,.08)]],
'x':[('ring',RING)],
'j':[[(.10,.88),(.90,.88)],[(.54,.86),(.42,.48),(.04,.06)],[(.47,.54),(.74,.30),(.97,.06)]],
'c':[[(.32,1.02),(.70,1.00)],[(.10,.74),(.90,.74)],[(.54,.72),(.42,.40),(.04,.04)],[(.47,.46),(.74,.26),(.97,.04)]],
'k':[[(.08,.88),(.90,.88),(.86,.48),(.66,.02)],[(.10,.50),(.82,.52)]],
't':[[(.12,.92),(.90,.92)],[(.12,.50),(.86,.50)],[(.12,.92),(.12,.08),(.94,.10)]],
'p':[[(.08,.90),(.92,.90)],[(.32,.88),(.34,.12)],[(.68,.88),(.66,.12)],[(.04,.10),(.96,.10)]],
'h':[[(.34,1.04),(.68,1.02)],[(.06,.76),(.94,.76)],('ring',[(a,(b-.5)*.62+.27) for a,b in RING])],
}
def pair(a,b,ra=.5): # side by side
    out=[]
    for src,x0,w in ((a,-.02,ra*.98),(b,ra+.04,(1-ra)*.98)):
        for s in C[src]:
            if s[0]=='ring': out.append(('ring',[(x0+x*w,y) for x,y in s[1]]))
            else: out.append([(x0+x*w,y) for x,y in s])
    return out
CC=dict(C); 
for k,(a,b) in {'gg':'gg','dd':'dd','bb':'bb','ss':'ss','jj':'jj','gs':'gs','nj':'nj','nh':'nh','rg':'rg','rm':'rm','rb':'rb','rs':'rs','rt':'rt','rp':'rp','rh':'rh','bs':'bs'}.items(): CC[k]=pair(a,b)
L=['g','gg','n','d','dd','r','m','b','bb','s','ss','x','j','jj','c','k','t','p','h']
T=[None,'g','gg','gs','n','nj','nh','d','r','rg','rm','rb','rs','rt','rp','rh','m','b','bs','s','ss','x','j','c','k','t','p','h']
# vowels: kind V (stands right), H (lies under), M (both); strokes in the vowel's own box
V=[('V',[[(.34,1),(.34,0)],[(.34,.54),(.98,.54)]]),                                   # a
('V',[[(.18,.96),(.18,.04)],[(.18,.52),(.74,.52)],[(.78,1),(.78,0)]]),                 # ae
('V',[[(.34,1),(.34,0)],[(.34,.68),(.98,.68)],[(.34,.40),(.98,.40)]]),                 # ya
('V',[[(.18,.96),(.18,.04)],[(.18,.64),(.74,.64)],[(.18,.40),(.74,.40)],[(.78,1),(.78,0)]]), # yae
('V',[[(.70,1),(.70,0)],[(.02,.54),(.70,.54)]]),                                       # eo
('V',[[(.44,.96),(.44,.04)],[(-.06,.52),(.44,.52)],[(.88,1),(.88,0)]]),                # e
('V',[[(.70,1),(.70,0)],[(.02,.68),(.70,.68)],[(.02,.40),(.70,.40)]]),                 # yeo
('V',[[(.44,.96),(.44,.04)],[(-.06,.64),(.44,.64)],[(-.06,.40),(.44,.40)],[(.88,1),(.88,0)]]), # ye
('H',[[(.5,1),(.5,.30)],[(0,.24),(1,.24)]]),                                            # o
('Mo',[[(.34,1),(.34,0)],[(.34,.54),(.98,.54)]]),                                      # wa
('Mo',[[(.18,.96),(.18,.04)],[(.18,.52),(.74,.52)],[(.78,1),(.78,0)]]),                # wae
('Mo',[[(.60,1),(.60,0)]]),                                                            # oe
('H',[[(.32,1),(.32,.30)],[(.68,1),(.68,.30)],[(0,.24),(1,.24)]]),                       # yo
('H',[[(0,.80),(1,.80)],[(.5,.78),(.5,.02)]]),                                          # u
('Mu',[[(.70,1),(.70,0)],[(.10,.34),(.70,.34)]]),                                      # weo
('Mu',[[(.44,.96),(.44,.04)],[(-.04,.32),(.44,.32)],[(.88,1),(.88,0)]]),               # we
('Mu',[[(.60,1),(.60,0)]]),                                                            # wi
('H',[[(0,.80),(1,.80)],[(.32,.78),(.32,.02)],[(.68,.78),(.68,.02)]]),                   # yu
('H',[[(0,.5),(1,.5)]]),                                                                # eu
('Me',[[(.60,1),(.60,0)]]),                                                            # ui
('V',[[(.56,1),(.56,0)]])]                                                             # i
def put(ss,box,out,st=0,fl=0):
    x0,y0,x1,y1=box
    for s in ss:
        ring=s[0]=='ring'; p=s[1] if ring else s
        q=[(x0+x*(x1-x0),y0+y*(y1-y0),1.0) for x,y in p]
        out.append(S(q,0,0,0,1 if ring else 0))
def syllable(l,v,t):
    """strokes for one syllable in a 1000-unit cell, baseline at -120"""
    kind,vs=V[v]; out=[]; fin=T[t]; dbl=len(L[l])==2; wide=len(vs)>=3 or v in(3,7)
    top,bot=812,-62
    if fin:
        fh={'h':300,'c':296,'p':262,'m':236,'x':236}.get(fin,250); ft=(118,bot,846,bot+fh); vb=bot+fh+64
    else: vb=bot; ft=None
    if kind=='V':
        vw=300 if not wide else 372; vx=930-vw+ (0 if v not in(20,) else 0)
        lw=vx-(66 if v in(4,5,6,7) else 36)
        lb=(70,vb+(150 if not fin else 26),lw,top-18)
        put(CC[L[l]],lb,out); put(vs,(vx,vb-(0 if not fin else 0),930,top+26),out)
    elif kind=='H':
        vh={8:190,12:190,13:250,17:250,18:120}[v]*(0.92 if not fin else 0.78)
        if v==18: vy0=vb+ (120 if not fin else 0)
        else: vy0=vb+(26 if not fin else -8)
        put(vs,(56,vy0,944,vy0+vh),out)
        lb=(196 if not dbl else 130,vy0+vh+(30 if v not in(8,12) else 34),804 if not dbl else 870,top)
        put(CC[L[l]],lb,out)
    else:
        vw=250 if len(vs)<3 else 330; vx=946-vw; 
        vh=150 if not fin else 118; hy=vb+(70 if not fin else 18)
        hx0,hx1=50,vx-(6 if kind!='Mu' else 34)
        if kind=='Mo': put([[(.5,1),(.5,.12)],[(0,.08),(1,.08)]],(hx0,hy,hx1,hy+vh),out); lb0=hy+vh+34
        elif kind=='Mu': put([[(0,.9),(1,.9)],[(.5,.88),(.5,-.35)]],(hx0,hy+ (26 if not fin else 30),hx1,hy+vh),out); lb0=hy+vh+40
        else: put([[(0,.5),(1,.5)]],(hx0,hy,hx1,hy+vh*.9),out); lb0=hy+vh*.5+58
        put(CC[L[l]],(92,lb0,hx1-46,top-8),out)
        put(vs,(vx,vb,946,top+26),out)
    if fin: put(CC[fin],ft,out)
    return out
def decompose(c): n=c-0xAC00; return n//588,(n%588)//28,n%28
# ---- every jamo in Unicode, read from its name
C['z']=[[(.50,.94),(.10,.10)],[(.50,.94),(.92,.10)],[(.08,.12),(.94,.12)]]           # pansios
C['y']=[[(.50,1.04),(.50,.84)],('ring',[(a,(b-.5)*.86+.42) for a,b in RING])]          # yesieung
C['q']=[[(.10,.90),(.90,.90)],('ring',[(a,(b-.5)*.80+.36) for a,b in RING])]          # yeorinhieuh
C['sl']=[[(.62,.94),(.46,.52),(.02,.02)],[(.50,.60),(.70,.42),(.86,.24)]]
C['sr']=[[(.40,.94),(.34,.60),(.14,.26)],[(.38,.62),(.66,.32),(.99,.02)]]
C['jl']=[[(.10,.88),(.90,.88)],[(.58,.86),(.44,.46),(.02,.02)],[(.49,.52),(.68,.36),(.84,.20)]]
C['jr']=[[(.10,.88),(.90,.88)],[(.46,.86),(.38,.52),(.16,.22)],[(.42,.54),(.68,.26),(.99,.02)]]
C['cl']=[[(.32,1.02),(.70,1.0)]]+[[(x,y*.86) for x,y in s] for s in C['jl']]; C['cr']=[[(.32,1.02),(.70,1.0)]]+[[(x,y*.86) for x,y in s] for s in C['jr']]
C['hh']=pair('h','h')
N={'KIYEOK':'g','NIEUN':'n','TIKEUT':'d','RIEUL':'r','MIEUM':'m','PIEUP':'b','SIOS':'s','IEUNG':'x','CIEUC':'j','CHIEUCH':'c','KHIEUKH':'k','THIEUTH':'t','PHIEUPH':'p','HIEUH':'h','PANSIOS':'z','YESIEUNG':'y','YEORINHIEUH':'q','CHITUEUMSIOS':'sl','CEONGCHIEUMSIOS':'sr','CHITUEUMCIEUC':'jl','CEONGCHIEUMCIEUC':'jr','CHITUEUMCHIEUCH':'cl','CEONGCHIEUMCHIEUCH':'cr'}
def cons(tok):
    dbl=1
    if tok.startswith('SSANG'): tok=tok[5:]; dbl=2
    if tok.startswith('CHITUEUMSSANG'): tok='CHITUEUM'+tok[13:]; dbl=2
    if tok.startswith('CEONGCHIEUMSSANG'): tok='CEONGCHIEUM'+tok[16:]; dbl=2
    if tok.startswith('KAPYEOUNSSANG'): return [('kap',['b','b'])]
    if tok.startswith('KAPYEOUN'): return [('kap',[N[tok[8:]]])]
    return [N[tok]]*dbl
VN=dict(zip('A AE YA YAE EO E YEO YE O WA WAE OE YO U WEO WE WI YU EU YI I'.split(),range(21)))
def cons_strokes(parts):
    out=[]; n=len(parts)
    for i,p in enumerate(parts):
        x0=i/n+(.02 if n>1 else 0); w=1/n-(.05 if n>1 else 0)
        def pl(ss,f):
            for s in ss: out.append(('ring',[f(x,y) for x,y in s[1]]) if s[0]=='ring' else [f(x,y) for x,y in s])
        if isinstance(p,tuple):
            m=len(p[1])
            for j,q in enumerate(p[1]): pl(C[q],lambda x,y,j=j:(x0+(j+x*(.94 if m>1 else 1))/m*w,.46+y*.54))
            pl(C['x'],lambda x,y:(x0+(.12+x*.76)*w,-.02+y*.42))
        else: pl(C[p],lambda x,y:(x0+x*w,y))
    return out
def vowel_strokes(name):
    """vowel in a full syllable cell, 0..1"""
    out=[]
    toks=name.replace('ARAEAE','ARAEA-I').split('-')
    if name=='FILLER': return []
    def one(t,box,where):
        x0,y0,x1,y1=box
        if t in('ARAEA','SSANGARAEA'):
            k=2 if t[0]=='S' else 1
            for i in range(k): out.append(('dot',(x0+x1)/2+(i-(k-1)/2)*.24,(y0+y1)/2)); 
            return
        if t in ('YI',): kind,vs=V[19]
        else: kind,vs=V[VN[t]]
        if kind=='H':
            for s in vs: out.append([(x0+x*(x1-x0),y0+y*(y1-y0)) for x,y in s])
        elif kind=='V':
            for s in vs: out.append([(x0+x*(x1-x0),y0+y*(y1-y0)) for x,y in s])
        else:
            hx=x0+(x1-x0)*.60; base={'Mo':[[(.5,1),(.5,.12)],[(0,.08),(1,.08)]],'Mu':[[(0,.9),(1,.9)],[(.5,.88),(.5,0)]],'Me':[[(0,.5),(1,.5)]]}[kind]
            for s in base: out.append([(x0+x*(hx-x0),y0+(y1-y0)*(.10+y*.30)) for x,y in s])
            for s in vs: out.append([(hx+.04+x*(x1-hx-.04),y0+y*(y1-y0)) for x,y in s])
    def shape(t): return 'H' if t in('O','YO','U','YU','EU') else ('D' if 'ARAEA' in t else ('M' if t not in('YI',) and V[VN[t]][0][0]=='M' else ('M' if t=='YI' else 'V')))
    n=len(toks)
    if n==1:
        sh=shape(toks[0]); one(toks[0],{'H':(.04,.28,.96,.66),'V':(.30,.02,.78,.98),'M':(.04,.04,.94,.96),'D':(.3,.3,.7,.7)}[sh],0)
    else:
        a=shape(toks[0]); hs=[t for t in toks if shape(t) in 'HD']; vs=[t for t in toks if shape(t) not in 'HD']
        if hs and vs and a not in 'HD':   # upright vowel first: it stands on top of the flat one
            for i,t in enumerate(vs): w=.60/len(vs); one(t,(.30+i*w,.42,.30+(i+1)*w-.02,.98),0)
            for i,t in enumerate(hs): one(t,(.04,.02,.96,.32),0)
        elif hs and vs:
            for i,t in enumerate(hs): h=.62/len(hs); one(t,(.02,.04+.30*(len(hs)-1-i),.60,.04+.30*(len(hs)-1-i)+.26),0)
            for i,t in enumerate(vs): w=.36/len(vs); one(t,(.62+i*w,.02,.62+(i+1)*w-.02,.98),0)
        elif vs:
            for i,t in enumerate(vs): w=.92/len(vs); one(t,(.04+i*w,.02,.04+(i+1)*w-.06,.98),0)
        else:
            for i,t in enumerate(hs): one(t,(.04,.52-.46*i,.96,.90-.46*i),0)
    return out
def to_S(ss,box,dotr=62):
    x0,y0,x1,y1=box; out=[]
    from skb import DOT
    for s in ss:
        if s[0]=='dot': out.append(S([(x0+s[1]*(x1-x0),y0+s[2]*(y1-y0),dotr)],DOT)); continue
        ring=s[0]=='ring'; p=s[1] if ring else s
        out.append(S([(x0+x*(x1-x0),y0+y*(y1-y0),1.0) for x,y in p],0,0,0,1 if ring else 0))
    return out
def jamo(cp,name,zero=False):
    """glyph for a single jamo code point. zero=True gives the overlay form used by vjmo/tjmo"""
    m=name.split()[-1]
    if 'FILLER' in name: return []
    if name.startswith('HANGUL CHOSEONG'): return to_S(cons_strokes(sum((cons(t) for t in m.split('-')),[])),(90,-20,910,790) if not zero else (84,250,600,800))
    if name.startswith('HANGUL JONGSEONG'): return to_S(cons_strokes(sum((cons(t) for t in m.split('-')),[])),(90,-20,910,790) if not zero else (118-1000,-62,846-1000,176))
    if name.startswith('HANGUL JUNGSEONG'):
        if not zero: return to_S(vowel_strokes(m),(60,-60,940,830))
        return to_S(vowel_strokes(m),(40-1000,200,960-1000,838))
    if name.startswith('HANGUL LETTER'):
        try: return to_S(vowel_strokes(m),(60,-60,940,830))
        except KeyError: return to_S(cons_strokes(sum((cons(t) for t in m.split('-')),[])),(90,-20,910,790))
