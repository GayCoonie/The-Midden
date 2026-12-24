"""ic.py - icons for the Code file, drawn from their names.

An icon is one text; the solid and the outlined form both come from it. Statements are those of ../pics/kit.py (grid 100 x 100, y downwards), with these styles in front:
  B      body: solid black, or a white shape with a black line in the outlined form        HB  the same with a white seam around it
  D D5   detail on a body: white (shape, line) in the solid form, black in the outlined one
  L L5   line, always black (width 7 if none is given)        K  black shape in both forms      W W5  white in both
  HL HK  the same with a white seam
  E C [size [x y [turn]]] [f]   the picture C that the family already has (F: with a filled form of its own)
  @NAME x y size [turn] [f]     another icon in here, size 100 = the whole grid; @@NAME with a white seam; @!NAME solid in both forms, @?NAME in the colours of a detail
Modifiers (a plus in the corner, a slash, a box, a second copy behind) are added by the program from the name."""
import sys,os,re,math; sys.path.insert(0,'/home/claude/w/pua/pics')
import kit
from kit import scene,place,resolve,poly,unary_union,shape,Polygon,Item,LineString,Point
LW=7.0
import json
NAMES={b.split('-',1)[1] for a,b in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'nerd.json')))}
def pics(text):
    """name=PICTURE pairs"""
    for z in text.split():
        if z[0]!='#': n,c=z.split('=',1); add(f'{n}: E {c}')
B={}      # base name -> text or function(solid) -> items
def add(text):
    """lines 'name[,name...]: statements'"""
    for l in text.strip().split('\n'):
        l=l.strip()
        if not l or l[0]=='#': continue
        n,t=l.split(':',1)
        for i,m in enumerate(n.split(',')):
            m=m.strip(); 
            if m in B: DUP.append(m)
            B[m]=t.strip() if m+'_outline' not in NAMES else re.sub(r'(^|;)\s*E ',r'\1 F ',t.strip())
DUP=[]
ST=re.compile(r'^(H?)([BDLKW])(\d+(?:\.\d+)?)?$')
HK=None
def setup(st):
    """the family whose letters and pictures the icons may use"""
    global HK; import font; HK=font.Hook(st); kit.HOOK['T']=HK.text; kit.HOOK['U']=HK.pic
def inkof(q):
    """the ink of one item as a shape"""
    if q.k in 'FD': return poly(q.pts)
    if q.k=='L': return LineString(q.pts[0]+(q.pts[0][:1] if q.closed else [])).buffer(q.w/2,quad_segs=6)
    p,s=HK.text(q) if q.k=='T' else HK.pic(q); return unary_union([z.geom() for z in p]+([s] if s is not None else []))
def filled(g): return unary_union([Polygon(z.exterior) for z in (g.geoms if hasattr(g,'geoms') else [g]) if z.geom_type=='Polygon'])
def emoji(ch,solid,size=94,pair=False,x=50,y=50,turn=0,f=False):
    """a picture that the family already has, fitted into the grid. pair: the solid form is its filled shape with the inner lines in white"""
    import font; n=0
    U='T' if len(ch)==1 and (font.WHERE.get(ord(ch),('',))[0]=='core' or 0x370<=ord(ch)<0x400) else 'U'
    q=Item(U,col='k',txt=ch,box=(50,50,94),turn=turn,flip=f); a=inkof(q); X0,Y0,X1,Y1=a.bounds; W,H=X1-X0,Y1-Y0; k=size/max(W,H); h=94*k; cx,cy=(X0+X1)/2-50,(Y0+Y1)/2-50
    q=Item(U,col='k',txt=ch,box=(x-cx*k,y-cy*k,h),turn=turn,flip=f)
    if not(pair and solid): return [q]
    a=inkof(q); S=filled(a.buffer(1.2).buffer(-1.2)); 
    if a.area>.62*S.area: return [q]
    t=7.5; inner=a.intersection(S.buffer(-t)); inner=unary_union([z.buffer(.7) for z in (inner.geoms if hasattr(inner,'geoms') else [inner]) if z.geom_type=='Polygon' and z.area>5]); return [shape(S,'k'),shape(inner,'w')]
def geo(items):
    """the ink of some items as one shape"""
    p,b,d=resolve(items); return unary_union([q.geom() for q in p]+[b]+[Point(x,y).buffer(r) for x,y,r in d])
def full(items):
    """the whole outline of some items, holes filled"""
    g=unary_union([inkof(q) for q in items if q.col!='w' or q.k in 'FD']); return filled(g)
def seam(items,w=5.5): return shape(full(items).buffer(w),'w')
def inv(items):
    o=[]
    for q in items: r=Item(q.k,q.pts,q.closed,{'k':'w','w':'k'}.get(q.col,q.col),q.w,q.txt,q.box,q.turn,q.flip); o.append(r)
    return o
AA=re.compile(r'(H?)([KDW]) t (\S+) (\S+) (\S+) A(?=\s*(;|$))')
def plainA(m):
    '''a letter A that also reads when it is small'''
    x,y,z=float(m[3]),float(m[4]),float(m[5]); w=f'{z*.17:.1f}'; z/=2; c='L' if m[2]=='K' else m[2]
    return f'{m[1]}{c}{w} l {x-z*.8:.1f} {y+z:.1f} {x:.1f} {y-z:.1f} {x+z*.8:.1f} {y+z:.1f}; {c}{w} l {x-z*.5:.1f} {y+z*.36:.1f} {x+z*.5:.1f} {y+z*.36:.1f}'
def draw(text,solid=True,lw=LW,neg=False):
    """text -> items of kit"""
    if callable(text): return text(solid)
    if isinstance(text,list): return text
    o=[]
    text=AA.sub(plainA,text)
    for part in text.split(';'):
        part=part.strip()
        if not part: continue
        h,_,rest=part.partition(' ')
        if h[0]=='@':
            s=solid; se=False; n=h[1:]; iv=False
            while n[0] in '@!?-':
                if n[0]=='@': se=True
                elif n[0]=='!': s=True
                elif n[0]=='-': s=False
                else: iv=True
                n=n[1:]
            v=rest.split(); fl='f' in v; v=[float(a) for a in v if a!='f'] or [50,50,100]; it=place(get(n,s if not iv else True,lw*(100/v[2])**.55),v[0],v[1],v[2],v[3] if len(v)>3 else 0,fl)
            if iv and solid: it=inv(it)
            if se: o.append(seam(it))
            o+=it; continue
        if h in('E','F'):
            v=rest.split(); fl='f' in v[1:]; z=[float(a) for a in v[1:] if a!='f']; o+=emoji(v[0],solid,z[0] if z else 94,h=='F',z[1] if len(z)>2 else 50,z[2] if len(z)>2 else 50,z[3] if len(z)>3 else 0,fl); continue
        m=ST.match(h); assert m,part; hh,c,w=m[1],m[2],m[3]
        if c=='B':
            t=scene(('k ' if solid else f'wk{lw} ')+rest)
            if hh: t=[seam(t,4.5 if solid else 3.5)]+t
        elif c=='D':
            t=scene((f'w{float(w)*1.08:.2f} ' if solid else f'k{w} ')+rest) if w else scene(('w ' if solid else 'k ')+rest)
        elif c=='L':
            t=scene(f'k{w or lw} '+rest)
            if float(w or 0)>=11: t=[shape(LineString(q.pts[0]+(q.pts[0][:1] if q.closed else [])).buffer(q.w/2,cap_style=2,join_style=2),'k') if q.k=='L' else q for q in t]
        elif c=='K': t=scene((f'k{w} ' if w else 'k ')+rest)
        else: t=scene((f'w{w} ' if w else 'w ')+rest)
        if hh and c!='B': t=[seam(t)]+t
        o+=t
    return o
def get(name,solid=True,lw=LW):
    t=B[name]; return draw(t,solid,lw)
