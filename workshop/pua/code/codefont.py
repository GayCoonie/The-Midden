"""codefont.py KIND OUT.ttf VERSION - puts the Code file of a family together. KIND: big (icons as tall as the line, wider than a cell) or mono (every icon inside its cell).
Letters: mono.py and monoforms.py. Signs: the main font's pen paths. Cells that join: cells.py. Icons: inkcode.py has inked them."""
import sys,os,pickle,glob,unicodedata; A=[os.path.abspath(a) if i==1 else a for i,a in enumerate(sys.argv[1:4])]; kind,OUT,VER=A; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from monoforms import *; from monolook import inkletters
import cells,struct,store
from ttf import Builder
from fontTools.ttLib import newTable
FAM=os.environ['FAM']; T1=time.time(); log=lambda *a: print('%5.1f'%(time.time()-T1),*a,flush=True)
class Q:
    def __init__(s,e,o,x,y): s.ends,s.on,s.x,s.y=np.asarray(e,np.int64),np.asarray(o,np.uint8),np.asarray(x,np.int32),np.asarray(y,np.int32)
B=Builder(); gnm=lambda c: 'uni%04X'%c if c<0x10000 else 'u%05X'%c
# ---- letters
BL=[(0x21,0x7E),(0xA1,0x377),(0x37A,0x52F),(0x1C80,0x1C88),(0x1D00,0x1DBF),(0x1DC0,0x1DFF),(0x1E00,0x1FFE),(0x2010,0x2027),(0x2030,0x205E),(0x2070,0x209C),(0x20A0,0x20CF),(0x20D0,0x20F0),(0x2100,0x218B),(0x2190,0x2426),(0x2440,0x244A),(0x2460,0x24FF),(0x1D400,0x1D7FF),(0x25A0,0x2BFF),(0x2C60,0x2C7F),(0x2DE0,0x2E5D),(0xA640,0xA69F),(0xA700,0xA7FF),(0xAB30,0xAB6B),(0xFB00,0xFB06),(0xFFFD,0xFFFD),(0x1F130,0x1F1E5),(0x1FBB0,0x1FBF9)]
SYMB=lambda c: 0x2190<=c<=0x24FF or 0x1D400<=c<=0x1D7FF or 0x25A0<=c<=0x2BFF
CP=[c for a,b in BL for c in range(a,b+1) if (b!=0x1FBF9 or c>0x1FBAF) and unicodedata.category(chr(c)) not in('Cn','Cc','Cf','Zs','Zl','Zp') and unicodedata.east_asian_width(chr(c)) not in 'WF']
D={}; MK={}; no=[]
for c in CP:
    if SYMB(c) and (unicodedata.category(chr(c))[0]!='L' or c>=0x1D400) and c not in(0x2190,0x2191,0x2192,0x2193,0x2194,0x2195,0x2260,0x2264,0x2265,0x2248,0x2212,0x221E): continue
    g=g_(c)
    if g is None: no.append(c); continue
    if unicodedata.category(chr(c)) in('Mn','Me'): MK[c]=g; continue
    D[c]=make(c)
D[0x2044]=make(0x2F)
def level(c): Y=[p[1] for q in D[c].s for p in q.p]; return (min(Y)+max(Y))/2
up=level(0x3D)-level(0x2D)      # -> => <= read better when their lines are level
for c in (0x2D,0x2010,0x2011):
    if c in D and D[c] is not None: g=D[c]; a=g.anc; D[c]=Gl(C,T(g.s,lambda x,y:(x,y+up)),g.hs,src=g.src); D[c].anc=a
log('letters',len(D),'marks',len(MK),'none',len(no))
# ---- signs: the pictures and signs of the main font, laid into the cell
WH=pickle.load(open('/home/claude/w/out/where.pkl','rb')); SG={}; H_=52 if st=='R' else 42
FLAT=set(range(0x2190,0x2200))|set(range(0x27F0,0x2800))|set(range(0x2900,0x2980))|set(range(0x2B00,0x2BFF))
for c in CP:
    if c in D or c in MK or 0x2500<=c<0x25A0 or 0x2800<=c<=0x28FF or c not in WH: continue
    n,key=WH[c]; X=[];Y=[]
    if n=='core':
        if g_(c) is None: continue
        ss,hs=g_(c).s,g_(c).hs
    else:
        try: d=store.skb(n)[key]
        except Exception: no.append(c); continue
        hs=struct.unpack_from('<f',d,8)[0]; ss=store.unpack(d)[1]; hs=hs if 0<hs<1.5 else 1.0
    for q in ss:
        r=q.p[0][2] if q.kind==DOT else H_*hs*.9 if q.kind==STROKE else 0
        for x,y,_ in q.p: X+=[x-r,x+r]; Y+=[y-r,y+r]
    if not X: continue
    w=max(X)-min(X); kx=min(1.15,(C-24)/w); kx=min(kx,1.0) if w<C*.9 else kx; ky=max(kx,kx**.45) if c in FLAT or 0x2200<=c<0x2400 or 0x2980<=c<0x2B00 else kx; k=math.sqrt(kx*ky); mx,my=(min(X)+max(X))/2,(min(Y)+max(Y))/2; y0=my if kx>.98 else my*.4+320*.6
    if kx<=0: no.append(c); continue
    o=[S([((x-mx)*kx+C/2,(y-my)*ky+y0,(q_ if q.kind not in(DOT,CUT,HAIR) else q_*k)) for x,y,q_ in q.p],q.kind,q.st,q.en,q.fl|(NOLIM if q.kind==STROKE and k<.75 else 0),q.ang) for q in ss]; SG[c]=Gl(C,o,max(.5,hs*max(.70,k**.75)))
log('signs',len(SG))
# ---- ink
def classed(DD):
    o={}
    for cls,f in (('LAT',lambda g: not lg(g)),('LGX',lg)):
        K_={c:g for c,g in DD.items() if f(g)}; 
        if K_: PRs=PR['LAT'+st]; PR['LAT'+st]=PR[cls+st]; o.update(inkletters(K_,'code'+kind+cls)); PR['LAT'+st]=PRs
    return o
lg=lambda g: g.src.startswith('skel') or (g.src=='composed' and any(not q.fl&NOLIM for q in g.s if q.kind==STROKE))
if st=='R':      # small gaps between the strokes of a narrow letter: keep the full weight
    for g in D.values():
        if g is None: continue
        for q in g.s:
            if q.kind==STROKE: q.fl|=NOLIM
D[0xE0A1]=pair('L','N'); D[0xE0A3]=pair('C','N')
G=classed({**D,**MK})
DASH='_—―‾'
for turn in range(3):      # what the pen adds beside the path can stick out of the cell: write those letters again, narrower
    R={}
    for c,g in D.items():
        q=G.get(c)
        if q is None or not len(q.x) or chr(c) in DASH: continue
        w=int(q.x.max())-int(q.x.min())
        if w>C+10:
            k=max(.6,(C+4)/w); X=[x for z_ in g.s for x,y,_ in z_.p]; m=(min(X)+max(X))/2; a=g.anc; D[c]=Gl(g.a if hasattr(g,'a') else C,T(g.s,lambda x,y: ((x-m)*k+C/2,y)),g.hs*k**.3,src=g.src); D[c].anc={n:((v[0]-m)*k+C/2,v[1]) if isinstance(v,tuple) else v for n,v in (a or {}).items()}; R[c]=D[c]
    log('narrower',len(R))
    if not R: break
    G.update(classed(R))
import cv2
from fontTools.ttLib import TTFont
MAINF=TTFont(os.environ['MAIN'],lazy=True); MCM=MAINF.getBestCmap(); MGL=MAINF['glyf']
def pic(e,on,x,y):
    """the ink at a tenth of its size, as black and white"""
    x,y=np.asarray(x,float),np.asarray(y,float); on=np.asarray(on)&1; a=0; R=[]
    for z in e:
        P=[(x[k],y[k],on[k]) for k in range(a,int(z)+1)]; a=int(z)+1; q=[]
        for u,v in zip(P,P[1:]+P[:1]):
            q.append(u)
            if not u[2] and not v[2]: q.append(((u[0]+v[0])/2,(u[1]+v[1])/2,1))
        c=[]
        for k,(X,Y,o) in enumerate(q):
            if o: c.append((X,Y))
            else: A,B_=q[k-1],q[(k+1)%len(q)]; c+=[((1-t)**2*A[0]+2*t*(1-t)*X+t*t*B_[0],(1-t)**2*A[1]+2*t*(1-t)*Y+t*t*B_[1]) for t in(.33,.67)]
        if len(c)>2: R.append(np.array(c))
    if not R: return None
    al=np.concatenate(R); lo=al.min(0); w,h=((al.max(0)-lo)/7).astype(int)+3; im=np.zeros((h,w),np.int16)
    for c in R:      # the nonzero rule: count the turns
        m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.round((c-lo)/7*16+16).astype(np.int32)],1,shift=4); d=np.roll(c,-1,0); im+=m.astype(np.int16)*(1 if (c[:,0]*d[:,1]-d[:,0]*c[:,1]).sum()<0 else -1)
    return im!=0
def share(a):
    """white between ink and ink, as a part of the ink's own lines and columns"""
    w=t=0
    for q in(a,a.T): l=np.maximum.accumulate(q,1)&np.maximum.accumulate(q[:,::-1],1)[:,::-1]; w+=(l&~q).sum(); t+=l.sum()
    return w/max(t,1)
WANT={}
def filled(c):
    g=G.get(c)
    if g is None or not len(g.x) or c not in MCM: return False
    if c not in WANT:
        q=MGL[MCM[c]]
        if not q.numberOfContours: return False
        xy,e,fl=q.getCoordinates(MGL); a=pic(e,fl,[p[0] for p in xy],[p[1] for p in xy]); WANT[c]=0 if a is None else share(a)
    a=pic(g.ends,g.on,g.x,g.y); return WANT[c]>.12 and a is not None and share(a)<.62*WANT[c]
for turn in range(4):      # letters pressed into a cell with their full weight can lose their white: write those with a finer pen
    R=[c for c in D if c>=0x100 and D[c] is not None and filled(c)]
    if not R: break
    log('letters with a finer pen',len(R),''.join(chr(c) for c in R[:60]))
    for c in R: g=D[c]; a=g.anc; D[c]=Gl(C,g.s,g.hs*.82,src=g.src); D[c].anc=a
    G.update(classed({c:D[c] for c in R}))
PR['LAT'+st]=PR['SYM'+st]+(' R=17' if st=='W' else ''); G.update(inkletters(SG,'codeS'+kind)); log('inked',len(G))
for turn in range(5):
    R=[c for c in SG if filled(c)]
    if not R: break
    log('signs with a finer pen',len(R),''.join(chr(c) for c in R[:60]))
    for c in R: g=SG[c]; SG[c]=Gl(C,[S(q.p,q.kind,q.st,q.en,q.fl|(NOLIM if q.kind==STROKE else 0),q.ang) for q in g.s],g.hs*.8)
    G.update(inkletters({c:SG[c] for c in R},'codeS'+kind))
nd=cells.rings(cells.box(40,-20,C-40,720).difference(cells.box(95,35,C-95,665)))
def poly(rs): e=[];o=[];x=[];y=[]; [ (x.extend(p[0] for p in r),y.extend(p[1] for p in r),o.extend([1]*len(r)),e.append(len(x)-1)) for r in rs]; return Q(e,o,x,y)
B.add('.notdef',poly(nd),C); B.add('space',None,C,(0x20,0xA0,0x2002,0x2003,0x2007,0x2008,0x2009,0x200A,0x202F,0x205F)); B.add('zero_',None,0,(0x200B,0x200C,0x200D,0x2060,0xFEFF,0xFE0E,0xFE0F))
wide=[]
for c in sorted(G):
    g=G[c]
    if not len(g.x): no.append(c); continue
    if c in MK:
        a=MK[c].anc; mx=a.get('mark',(F.mc,0))[0]; B.add(gnm(c),g,C,(c,),round(C/2-mx)); continue      # as wide as a cell, because simple programs drop a sign without a width; the rule NOWIDTH takes it away
    x0,x1=int(g.x.min()),int(g.x.max()); dx=0
    if chr(c) in DASH: pass
    elif x1-x0>C-6: wide.append(chr(c)); dx=round(C/2-(x0+x1)/2)
    else: dx=max(3-x0,0)+min(C-3-x1,0)      # nothing sticks out of the cell
    B.add(gnm(c),g,C,(c,),dx)
log('wider than the cell',len(wide),''.join(wide[:60]))
# ---- cells
CE=cells.make(C,2 if kind=='big' else 1,st)
for c,g in CE.items():
    r=cells.rings(g) if not g.is_empty else []
    if c==0x2800: B.cm[c]='space'; continue
    if gnm(c) in B.raw: continue
    q=poly(r); B.add(gnm(c),q,C,(c,))
B.cm[0xF5D0]=B.cm[0x2500]=gnm(0x2500); B.cm[0xF5D1]=gnm(0x2502)
# ---- icons
NM={}; seen={}; z='b' if kind=='big' else 'm'
for f in sorted(glob.glob(f'/tmp/code/ink/{st}{HAND}.*.pkl')):
    names,I=pickle.load(open(f,'rb'))
    for c,(n,s) in names.items():
        if c in D: NM[c]=n; continue
        NM[c]=n
        if (z,s) not in I: B.cm[c]='space'; continue
        if s in seen: B.cm[c]=seen[s]; continue
        g=Q(*I[z,s]); dx=0
        if kind=='mono': x0,x1=int(g.x.min()),int(g.x.max()); dx=max(2-x0,0)+min(C-2-x1,0) if x1-x0<C-4 else round(C/2-(x0+x1)/2)
        k='i.%04X'%c; B.add(k,g,C,(c,),dx); seen[s]=k
if 0xF0C9 in B.cm and 0x2630 not in B.cm: B.cm[0x2630]=B.cm[0xF0C9]
log('icons',len(NM),'drawings',len(seen),'glyphs',len(B.order))
full='Code' if kind=='big' else 'Code Mono'
DESC=f"{FAM} {full}: {FAM}'s letters, all equally wide, for terminals and code, with the icons of the Nerd Fonts layout, separators and branch drawing at their own codepoints. "+('Icons are as tall as the line and reach over the next cell.' if kind=='big' else 'Every icon stays inside its cell.')
LIC='Licensed under OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0, at your choice. Some glyph shapes were derived from rendered images of OFL fonts, not from their font code. We offer the non-OFL licenses on the understanding that US law does not protect letter shapes. Elsewhere, the original designers may hold rights that we can\'t license, so OFL is the safe choice there. The logos of brands were read from pictures of Font Awesome Free (CC BY 4.0, Fonticons, Inc.) and Font Logos (public domain) or drawn from memory. They are the marks of their owners.'
f=B.font(f'{FAM} {full}',version=VER,win=(950,300),names={0:f'Copyright 2026 The {FAM} Project Authors (Coonie). PROVENANCE.md names the sources of the shapes.',5:f'Version {VER} beta',8:'Coonie',9:'Coonie, drawn by program with Claude',10:DESC,13:LIC,14:'https://github.com/GayCoonie/The-Midden/blob/main/LICENSING.md'},post3=True,xh=round(XH),cap=round(CAP))
f['post'].isFixedPitch=1; o=f['OS/2']; o.xAvgCharWidth=C; p=o.panose; p.bFamilyType,p.bSerifStyle,p.bWeight,p.bProportion=2,0,6 if st=='W' else 8,9; o.ulCodePageRange1=(1<<0)|(1<<1)|(1<<2)|(1<<3)|(1<<4)|(1<<7)|(1<<8); o.ulCodePageRange2=0
# ---- accents: a mark finds its place over or under any letter
fea=['languagesystem DFLT dflt;','languagesystem latn dflt;','languagesystem grek dflt;','languagesystem cyrl dflt;']; cls={}
for c,g in MK.items():
    if gnm(c) not in B.raw or not B.raw[gnm(c)]: continue
    a=g.anc; k=a.get('cls','top')
    if k not in('top','bot','mid'): continue
    m=a['mark']; dx=round(C/2-m[0]); cls.setdefault(k,[]).append(gnm(c)); fea.append(f'markClass {gnm(c)} <anchor {round(m[0]+dx)} {round(m[1])}> @M_{k};')
base=[]; mm=[]
for c,g in D.items():
    if gnm(c) not in B.cm.values() or unicodedata.category(chr(c))[0]!='L' and chr(c) not in '◌-–0123456789': continue
    a=F.anchors(g) if g.s else {}; a={**a,**(g.anc or {})}
    s=''.join(f' <anchor {round(a[k][0])} {round(a[k][1])}> mark @M_{k}' for k in cls if k in a)
    if s: base.append(f'  pos base {gnm(c)}{s};')
for c,g in MK.items():
    if gnm(c) not in sum(cls.values(),[]): continue
    a=g.anc; dx=round(C/2-a['mark'][0]); s=''.join(f' <anchor {round(a[q][0]+dx)} {round(a[q][1])}> mark @M_{k}' for k,q in(('top','mtop'),('bot','mbot')) if k in cls and q in a and a.get('cls')==k); 
    if s: mm.append(f'  pos mark {gnm(c)}{s};')
fea+=['feature mark {',f"  lookup NOWIDTH {{ pos [{' '.join(gnm(c) for c in MK if gnm(c) in B.raw)}] <{-C} 0 {-C} 0>; }} NOWIDTH;"]+base+['} mark;','feature mkmk {']+mm+['} mkmk;']
ii=[c for c in (0x69,0x6A) if c in D]; tops=[n for n in cls.get('top',[])]
fea.insert(4+sum(l.startswith('markClass') for l in fea),f"@TOPS=[{' '.join(tops)}];\nlookup DOTLESS {{ sub {gnm(0x69)} by {gnm(0x131)}; sub {gnm(0x6A)} by {gnm(0x237)}; }} DOTLESS;\nfeature ccmp {{ sub [{gnm(0x69)} {gnm(0x6A)}]' lookup DOTLESS @TOPS; }} ccmp;")
gd=['table GDEF {',f'  GlyphClassDef [{" ".join(gnm(c) for c in D if gnm(c) in B.raw)}],,[{" ".join(gnm(c) for c in MK if gnm(c) in B.raw)}],;','} GDEF;']
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
addOpenTypeFeaturesFromString(f,'\n'.join(fea+gd))
f.save(OUT); log('saved',OUT,os.path.getsize(OUT),'characters',len(B.cm),'without a shape',len(set(no)),''.join(chr(c) for c in sorted(set(no))[:80]))
pickle.dump(NM,open(f'/tmp/code/names.pkl','wb'))
