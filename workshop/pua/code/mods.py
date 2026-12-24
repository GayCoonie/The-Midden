"""mods.py - the parts of an icon's name that change another icon: a sign in the corner, a slash, a frame, a second copy, and so on."""
from ic import *
G=[]      # generators: function(name) -> text, items or function(solid), or None
def gen(f): G.append(f); return f
def find(n):
    if n in B: return B[n]
    for f in G:
        t=f(n)
        if t is not None: B[n]=t; return t
    return None
import ic
def get(name,solid=True,lw=LW):
    t=find(name)
    if t is None: raise KeyError(name)
    return draw(t,solid,lw)
ic.get=get
add('''
sg_plus: L20 l 50 8 50 92; L20 l 8 50 92 50
sg_minus: L20 l 8 50 92 50
sg_check: L20 l 6 54 36 84 94 18
sg_remove: L20 l 14 14 86 86; L20 l 86 14 14 86
sg_alert: K p 34 0 66 0 60 62 40 62; K c 50 86 13
sg_question: L18 q 22 30 34 10 60 8 78 26 68 46 50 62; K c 50 90 11
sg_info: K c 50 12 13; L22 l 50 40 50 94
sg_up: L18 l 50 94 50 14; L18 l 12 48 50 10 88 48
sg_updown: L16 l 26 88 26 16; L16 l 4 36 26 12 48 36; L16 l 74 12 74 84; L16 l 52 64 74 88 96 64
sg_all: L13 l 50 6 50 94; L13 l 6 50 94 50; L12 l 36 20 50 6 64 20; L12 l 36 80 50 94 64 80; L12 l 20 36 6 50 20 64; L12 l 80 36 94 50 80 64
sg_diag: L15 l 14 86 86 14; L15 l 46 14 86 14 86 54; L15 l 14 46 14 86 54 86
sg_lock: L14 d M26 46 V30 A24 24 0 0 1 74 30 V46; K R 10 44 80 54 9
sg_lock_open: L14 d M26 46 V26 A24 24 0 0 1 72 18; K R 10 44 80 54 9
sg_clock: L13 c 50 50 42; L12 l 50 24 50 52 68 64
sg_heart: K d M50 92 C20 68 4 50 6 30 C8 10 36 4 50 26 C64 4 92 10 94 30 C96 50 80 68 50 92 Z
sg_star: K p 50 2 64 36 98 38 71 60 80 96 50 76 20 96 29 60 2 38 36 36
sg_sync: L14 a 50 50 38 20 170; L14 a 50 50 38 200 350; K p 98 20 98 54 66 44; K p 2 80 2 46 34 56
sg_edit: K p 6 94 12 68 66 14 86 34 32 88; K p 72 8 80 0 100 20 92 28
sg_search: L15 c 40 40 30; L20 l 64 64 92 92
sg_eye: B d M2 50 Q50 -6 98 50 Q50 106 2 50 Z; D c 50 50 16
sg_play: K p 18 4 92 50 18 96
sg_pause: K R 14 8 26 84; K R 60 8 26 84
sg_stop: K R 10 10 80 80
sg_cancel: L14 c 50 50 42; L14 l 20 20 80 80
sg_close_circle: K c 50 50 48; W14 l 32 32 68 68; W14 l 68 32 32 68
sg_key: L13 c 26 50 19; L15 l 46 50 96 50; L13 l 74 50 74 76; L13 l 92 50 92 72
sg_flash: K p 58 0 14 58 44 58 36 100 86 38 54 38 72 0
sg_link: L14 d M44 28 H28 A22 22 0 0 0 28 72 H44 M56 28 H72 A22 22 0 0 1 72 72 H56; L14 l 32 50 68 50
sg_account: K c 50 24 22; K d M4 98 C4 66 24 54 50 54 C76 54 96 66 96 98 Z
sg_marker: K d M50 100 C36 72 16 60 16 34 A34 34 0 0 1 84 34 C84 60 64 72 50 100 Z; W c 50 34 13
sg_text: L14 l 4 18 96 18; L14 l 4 50 96 50; L14 l 4 82 64 82
sg_import: L16 l 4 50 62 50; L16 l 36 24 64 50 36 76; L16 l 92 8 92 92
sg_network: K R 32 4 36 32; L10 l 50 36 50 64 ; L10 l 16 74 16 60 84 60 84 74; K R 2 72 28 26; K R 70 72 28 26
sg_wireless: L14 a 50 88 74 45 135; L14 a 50 88 44 45 135; K c 50 84 14
sg_bluetooth: L13 l 22 28 76 72 50 94 50 6 76 28 22 72
sg_percent: L14 l 86 14 14 86; L11 c 24 24 15; L11 c 76 76 15
sg_download: L17 l 50 4 50 62; L17 l 20 36 50 66 80 36; L15 l 8 92 92 92
sg_upload: L17 l 50 70 50 12; L17 l 20 40 50 10 80 40; L15 l 8 92 92 92
sg_return: L16 l 88 10 88 54 12 54; L16 l 40 26 12 54 40 82
sg_dollar: t 50 50 92 $
''')
SG={'plus':'plus','add':'plus','minus':'minus','subtract':'minus','check':'check','remove':'remove','close':'remove','alert':'alert','question':'question','help':'question','information':'info','info':'info','lock':'lock','lock_open':'lock_open','clock':'clock','time':'clock','heart':'heart','star':'star','sync':'sync','refresh':'sync','edit':'edit','pencil':'edit','search':'search','find':'search','magnify':'search','eye':'eye','view':'eye','play':'play','pause':'pause','stop':'stop','cancel':'cancel','key':'key','flash':'flash','link':'link','account':'account','marker':'marker','text':'text','import':'import','network':'network','wireless':'wireless','bluetooth':'bluetooth','percent':'percent','move':'all','download':'download','upload':'upload','exclamation':'alert','return':'return','dollar':'dollar'}
for k,v in dict(settings='cog',wrench='wrench',cog='cog').items(): SG.setdefault(k,v)
SAME={}
ARW={'arrow_up':('up',0),'arrow_right':('up',90),'arrow_down':('up',180),'arrow_left':('up',270),'arrow_up_down':('updown',0),'arrow_left_right':('updown',90),'arrow_top_right':('up',45),'arrow_bottom_left':('up',225),'arrow_top_left':('up',315),'arrow_bottom_right':('up',135),'arrow_all':('all',0),'arrow_top_right_bottom_left':('diag',0),
 'up':('up',0),'right':('up',90),'down':('up',180),'left':('up',270)}
for k,v in SG.items(): SG[k]=(v,0)
SG.update(ARW)
def slw(size): return LW*(100/size)**.62
def corner(items,sign,size=42,x=77,y=77,turn=0,w=5.5):
    t=place(sign,x,y,size,turn); return [*items,seam(t,w),*t]
def sign(items,key,solid,**kw):
    n,turn=SG[key]; return corner(items,get('sg_'+n,True,LW),turn=turn,**kw)
def obj(items,name,solid,size=46,x=75,y=75): return corner(items,get(name,solid,slw(size)),size,x,y)
def off(items):
    a=scene('w19 l 8 14 90 96'); b=scene('k8 l 8 10 90 92'); return [*items,*a,*b]
FR={'box':('R 7 7 86 86 9',.62),'square':('R 7 7 86 86 9',.62),'rounded_box':('R 7 7 86 86 24',.60),'circle':('c 50 50 44',.56),'rhombus':('p 50 3 97 50 50 97 3 50',.46),'octagon':('p 32 6 68 6 94 32 94 68 68 94 32 94 6 68 6 32',.58),'hexagon':('p 50 4 91 27 91 73 50 96 9 73 9 27',.54),'shield':('d M50 4 L88 18 V48 C88 72 70 88 50 96 C30 88 12 72 12 48 V18 Z',.5),
 'decagram':('p '+' '.join(f'{50+r*math.sin(i*math.pi/10):.1f} {50-r*math.cos(i*math.pi/10):.1f}' for i in range(20) for r in [47 if i%2==0 else 38]),.5),'home':('p 50 6 95 46 84 46 84 92 16 92 16 46 5 46',.44),'folder':('d M5 24 Q5 15 14 15 H37 L47 26 H86 Q95 26 95 35 V79 Q95 87 86 87 H14 Q5 87 5 79 Z',.48),'file':('d M20 5 H60 L84 29 V95 H16 V5 Z',.42)}
OFFY={'home':12,'folder':7,'file':12,'triangle':12,'shield':-3}
def frame(kind,name,solid,k=None):
    """name inside a frame: white on black, or black in an outlined frame"""
    d,s=FR[kind]; s=100*(k or s); it=[*scene(('k ' if solid else f'wk{LW} ')+d)]
    c=get(name,True,slw(s)) if isinstance(name,str) else name
    if any(q.k in 'UV' for q in c): c=[Item('V',**dict(col='k',txt=q.txt,box=q.box,turn=q.turn,flip=q.flip)) if q.k in 'UV' and solid else q for q in c]
    c=place(c,50,50+OFFY.get(kind,0),s); return it+(inv(c) if solid else c)
def multiple(items,k=.80,d=9.5): 
    a=place(items,50-d,50+d,100*k); b=place(items,50+d,50-d,100*k); return [*a,seam(b,6),*b]
def full_(n):
    """one icon from its whole name -> function(solid)"""
    t=n.split('_')
    for i in range(len(t),0,-1):
        b='_'.join(t[:i])
        if find(b) is None: continue
        r=mods(b,t[i:])
        if r: return r
    return None
def mods(b,t):
    if not t: return lambda solid: get(b,solid)
    ops=[]; i=0; out=False
    while i<len(t):
        for j in range(min(len(t),i+6),i,-1):
            k='_'.join(t[i:j])
            if k in('outline','o'): out=True; break
            if k in SG: ops.append(('s',k)); break
            if k in FR and k not in('home','folder','file','shield'): ops.append(('f',k)); break
            if k in('off','slash','disabled'): ops.append(('o',)); break
            if k in('multiple',): ops.append(('m',)); break
            if j-i==len(t)-i-(t[-1]=='outline') and find(k) is not None: ops.append(('b',k)); break
        else: return None
        i=j
    def f(solid):
        s=solid and not out; it=get(b,s); nm=b
        for q in ops:
            if q[0]=='s': it=sign(it,q[1],s)
            elif q[0]=='b': it=obj(it,q[1],s)
            elif q[0]=='o': it=off(it)
            elif q[0]=='m': it=multiple(it)
            elif q[0]=='f': it=frame(q[1],nm if nm else it,s)
            nm=None
        return it
    f.parts=(b,ops,out); return f
