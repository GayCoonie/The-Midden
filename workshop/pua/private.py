"""private.py STYLE MAIN.ttf OUT.ttf [VERSION] - puts the private-use characters into the main file of a family, beside everything that is there already.
Outlines: letters.py and pona.py (inked here) and /tmp/pua/all_STYLE.pkl (inked by trace/all.py). Rules: Tengwar signs on their letters, the new combining signs on every Latin, Greek and Cyrillic letter and on each other, the font's own accents on the new letters, and the frame and the long line of Sitelen Pona.
The font's sixteen ornaments stood at E000 to E00F, where every other font has Tengwar. They move to 10FF80 to 10FF8F; the letters a to p with the feature ornm still give them."""
import sys,os,pickle,re,struct,time; WAS=os.getcwd(); sys.path[:0]=[__import__('os').environ.get('WS','/home/claude/w')+'/code','/home/claude/w/pua','/home/claude/w/pua/trace']; P=[os.path.join(WAS,a) for a in sys.argv[2:4]]; os.chdir(__import__('os').environ.get('WS','/home/claude/w')+'/code')
import numpy as np
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables import _g_l_y_f, otTables as ot
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from ttf import Builder
from skb import *
from spacing import SIDE
from assemble import joinfeature,sortfeatures,toext
import letters as L, pona, ink as I, extras; from mended import SECOND
T0=time.time(); log=lambda *a: print('%6.1f'%(time.time()-T0),*a,flush=True)
st=sys.argv[1]; ver=sys.argv[4] if len(sys.argv)>4 else '1.400'; K=I.SX[st]; m=SIDE[st]; HALF=215 if st=='W' else 270; UP,DN=(70,60) if st=='W' else (62,52); ORN=0x10FF80
nm=lambda c:'p.%04X'%c
B=Builder(); sh={}; kind={}      # kind: base, or the side on which a sign sits
# ---- letters.py: spaced by their ink
import same; same.middle(L.MID); TAKEN={**same.SAME,**{c:v for c,v in same.LOW.items()},**same.WITH}      # letters that are a letter of the font (Unifon, Shidinn): no second drawing
for c in list(TAKEN):
    if c not in L.C and not 0xE000<=c<=0xF8FF and not 0xF0000<=c: TAKEN.pop(c)
OWNL=[c for c in sorted(L.C) if c not in pona.C and c not in TAKEN]; g=I.ink(st,OWNL); LOOSE=set(range(0xEB40,0xEB60)); STAFF={*range(0xE770,0xE778),0xE77F}; TIGHT={0xE058}
for c in OWNL:
    q=g[c]; assert len(q.x),hex(c); x0,x1=int(q.x.min()),int(q.x.max())
    if c in L.MARK: B.add(nm(c),q,0,(c,),0); sh[c]=0; kind[c]=L.MARK[c]; continue
    a,b=(-16,-16) if c in STAFF else (m//4,m) if c in TIGHT else (m+34,m+34) if c in LOOSE else (m,m); sh[c]=a-x0; B.add(nm(c),q,x1-x0+a+b,(c,),a-x0); kind[c]='base'
# ---- pona.py: every sign fills the same square, so that frames and lines meet
SP=[c for c in sorted(pona.C)]; gp=I.ink(st,SP); CELL=round(pona.ADV*K); IN=round((pona.ADV-700)/2*K)
for c in SP:
    q=gp[c]; assert len(q.x),hex(c)
    if c in pona.MARK: B.add(nm(c),q,0,(c,),0); sh[c]=0; kind[c]='own'; continue
    w=round(pona.WIDE[c]*K) if c in pona.WIDE else CELL; d=0 if c in pona.WIDE or c==0xF1993 else IN
    if c in(0xF199C,0xF199D): x0,x1=int(q.x.min()),int(q.x.max()); d=2*m-x0; w=x1-x0+4*m
    B.add(nm(c),q,w,(c,),d); sh[c]=d; kind[c]='base'
for c in pona.EMPTY: B.add(nm(c),None,0,(c,))
# ---- trace/all.py: the rest of the Catrinity chart
EX={c:v for c,v in pickle.load(open(f"/tmp/pua/all_{st}{__import__('os').environ.get('HAND','')}.pkl",'rb')).items() if c not in L.C and c not in TAKEN}; NEWL=[]
PX=f"/tmp/pua/pics_{st}{__import__('os').environ.get('HAND','')}.pkl"
if os.path.exists(PX): PI=pickle.load(open(PX,'rb')); both=set(PI)&set(EX); assert not both,sorted(map(hex,both))[:9]; EX.update(PI); log('pictures',len(PI))
for c in sorted(EX):
    q,adv,mm,mark,kd,src=EX[c]
    if not len(q.x): B.add(nm(c),None,adv or 0,(c,)); continue
    x0,x1=int(q.x.min()),int(q.x.max())
    if mark or adv==0: d=-HALF if mark else 0; B.add(nm(c),q,0,(c,),d); sh[c]=d; kind[c]=mark or 'own'; continue
    if adv is not None: B.add(nm(c),q,int(round(adv)),(c,),0); sh[c]=0
    else: a=m if mm is None else mm; B.add(nm(c),q,x1-x0+2*a,(c,),a-x0); sh[c]=a-x0
    kind[c]='base'
    if src=='letters' and not 0x101000<=c<=0x1012FF: NEWL.append(c)
log('drawn',len(B.cm))
# ---- into the font
f=TTFont(P[0],recalcBBoxes=False,recalcTimestamp=False); old=f.getGlyphOrder()[:]; cm=dict(f.getBestCmap()); gl=f['glyf']; hm=f['hmtx'].metrics; new=[n for n in B.order if n!='.notdef']
box=dict(B.box)
def obox(n):
    d=gl.glyphs[n].data if hasattr(gl.glyphs[n],'data') else None
    if d is None: q=gl[n]; return (q.xMin,q.yMin,q.xMax,q.yMax) if q.numberOfContours else None
    return struct.unpack('>hhhh',d[2:10]) if len(d)>10 else None
for n in new: gl.glyphs[n]=_g_l_y_f.Glyph(B.raw[n]); hm[n]=B.met[n]
# ---- characters of the font itself that the chart showed to be wrong (trace/mended.py)
RP=pickle.load(open(f"/tmp/pua/repl_{st}{os.environ.get('HAND','')}.pkl",'rb')); B2=Builder()
for c,(q,adv,mm) in RP.items():
    x0,x1=int(q.x.min()),int(q.x.max()); a=m if mm is None else mm; w,d=(int(round(adv)),0) if adv is not None else (x1-x0+2*a,a-x0); B2.add(nm(c),q,w,(c,),d); n=cm[c]; gl.glyphs[n]=_g_l_y_f.Glyph(B2.raw[nm(c)]); hm[n]=B2.met[nm(c)]; box[n]=B2.box[nm(c)]
print('drawn anew in the font',len(RP))
def spots0(c):
    for l in f['GPOS'].table.LookupList.Lookup:
        for t_ in l.SubTable:
            t_=getattr(t_,'ExtSubTable',t_)
            if type(t_).__name__!='MarkBasePos' or cm[c] not in t_.MarkCoverage.glyphs or cm[0x61] not in t_.BaseCoverage.glyphs: continue
            r=t_.MarkArray.MarkRecord[t_.MarkCoverage.glyphs.index(cm[c])]
            def at(b,t_=t_,r=r): a=t_.BaseArray.BaseRecord[t_.BaseCoverage.glyphs.index(b)].BaseAnchor[r.Class]; return a.XCoordinate-r.MarkAnchor.XCoordinate,a.YCoordinate-r.MarkAnchor.YCoordinate
            return at
# ---- Sitelen Pona inside a frame and over a line: the sign and the frame's piece as two parts of one glyph
FRAMED=[c for c in range(0xF1900,0xF198D)]+list(range(0xF19A0,0xF19BB)); VAR=[]
def pair(n,a,b,dx):
    q=_g_l_y_f.Glyph(); q.numberOfContours=-1; q.components=[]
    for k,(s,x) in enumerate(((a,0),(b,dx))):
        k_=_g_l_y_f.GlyphComponent(); k_.glyphName=s; k_.x,k_.y=x,0; k_.flags=0x0404 if k==0 else 0x0004; q.components.append(k_)
    u,v=box[a],box[b]; q.xMin,q.yMin,q.xMax,q.yMax=min(u[0],v[0]+dx),min(u[1],v[1]),max(u[2],v[2]+dx),max(u[3],v[3]); box[n]=(q.xMin,q.yMin,q.xMax,q.yMax); gl.glyphs[n]=q; hm[n]=(hm[a][0],q.xMin); VAR.append(n)
for c in FRAMED: pair(nm(c)+'.frame',nm(c),nm(0xF1992),CELL); pair(nm(c)+'.line',nm(c),nm(0xF1999),CELL)
# ---- letters of the font under a second address, hung lower, or with an accent
def compo(n,parts,adv):
    q=_g_l_y_f.Glyph(); q.numberOfContours=-1; q.components=[]; u=None
    for k,(s_,x,y_) in enumerate(parts):
        k_=_g_l_y_f.GlyphComponent(); k_.glyphName=s_; k_.x,k_.y=int(x),int(y_); k_.flags=0x0404 if k==0 else 0x0004; q.components.append(k_); b=obox(s_); b=(b[0]+x,b[1]+y_,b[2]+x,b[3]+y_); u=b if u is None else (min(u[0],b[0]),min(u[1],b[1]),max(u[2],b[2]),max(u[3],b[3]))
    q.xMin,q.yMin,q.xMax,q.yMax=map(int,u); box[n]=(q.xMin,q.yMin,q.xMax,q.yMax); gl.glyphs[n]=q; hm[n]=(adv,q.xMin); VAR.append(n)
SAMECM={}
for c,v in TAKEN.items():
    b=cm.get(ord(v if isinstance(v,str) else v[0]))
    if b is None: print('the font has no',v,hex(c)); continue
    if c in same.LOW: compo(nm(c),[(b,0,same.DOWN)],hm[b][0]); SAMECM[c]=nm(c)
    elif c in same.WITH:
        m_=cm[ord(v[1])]; p=spots0(ord(v[1])); compo(nm(c),[(b,0,0),(m_,*p(b))],hm[b][0]); SAMECM[c]=nm(c)
    else: SAMECM[c]=b
print('letters of the font used again',len(SAMECM))
order=old+new+VAR; f.setGlyphOrder(order); gl.glyphOrder=order; assert len(order)<65536,len(order)
# ---- which character has which glyph
there=ORN in cm; orn=[] if there else [cm.pop(0xE000+i) for i in range(16)]; add={**B.cm,**{c:B.cm[u] for c,u in SECOND.items() if u in B.cm},**SAMECM,**{ORN+i:n for i,n in enumerate(orn)}}; clash=[hex(c) for c in add if c in cm]; assert not clash,clash[:9]
for t in f['cmap'].tables:
    if t.format in(4,12):
        for i in range(0 if there else 16): t.cmap.pop(0xE000+i,None)
        t.cmap.update({c:n for c,n in add.items() if t.format==12 or c<0x10000})
if st=='R':      # Ringmend's bands made the small words on these keys unreadable: the filled keys stand at the old addresses as well
    for t in f['cmap'].tables:
        if t.format==12: t.cmap.update({u:nm(c) for u,c in {0x1F192:0x101323,0x1F193:0x101324,0x1F520:0x10132B,0x1F521:0x10132C,0x1F522:0x10132D,0x1F523:0x10132E,0x1F524:0x10132F}.items() if u in t.cmap})
# ---- rules
F=['languagesystem DFLT dflt;']; an={}      # an: where signs sit on a letter: x, height above, height below, middle
def middle(c):
    """Tengwar: x of the middle of the bow in recipe units"""
    if 0xE000<=c<=0xE01F: i=c-0xE000; dbl=(i//4 in(1,3,4)) if i<24 else i>27; side=1 if i%4<2 else -1; return side*(290 if dbl else 165)
    return {0xE029:-165,0xE031:165,0xE035:-150,0xE036:-155,0xE037:-165,0xE038:-165,0xE03A:300,0xE03B:165,0xE03C:140,0xE078:165,0xE079:290}.get(c)
TENG=[c for c in OWNL if c not in L.MARK and 0xE000<=c<=0xE07D]
for c in TENG:
    q=g[c]; mx=middle(c); mx=mx*K if mx is not None else (int(q.x.min())+int(q.x.max()))/2; near=np.abs(q.x-mx)<120; top=max(int(q.y[near].max()) if near.any() else 460,440); low=min(int(q.y[near].min()) if near.any() else 40,40); an[nm(c)]=(round(mx+sh[c]),top,low,250)
BX={}      # x below and x in the middle, where they differ from x above
def put(n,b): an[n]=(round((b[0]+b[2])/2),max(b[3],440),min(b[1],40),250)
for c in NEWL: put(nm(c),box[nm(c)])
from ucd import CAT; gd=f['GDEF'].table.GlyphClassDef.classDefs; A={}      # the font's own accents and where they are held
for n,X,Y,k in re.findall(r'markClass (uni[0-9A-F]{4}|u[0-9A-F]{5}) <anchor (-?\d+) (-?\d+)> @MK_(\w+);',open(__import__('os').environ.get('WS','/home/claude/w')+f'/out/{st}.fea').read()): A[int(n.lstrip('uni'),16)]=({'top':'top','bot':'bottom'}.get(k),(int(X),int(Y)))
def spots(c,k):
    """places for the accent c on every letter that the font's own rule covers, the alternates included: {glyph: (x, y)}"""
    for l in f['GPOS'].table.LookupList.Lookup:
        for s in l.SubTable:
            s=getattr(s,'ExtSubTable',s)
            if type(s).__name__!='MarkBasePos' or cm[c] not in s.MarkCoverage.glyphs or cm[0x61] not in s.BaseCoverage.glyphs: continue
            j=s.MarkArray.MarkRecord[s.MarkCoverage.glyphs.index(cm[c])].Class; o={}
            for n,r in zip(s.BaseCoverage.glyphs,s.BaseArray.BaseRecord):
                if r.BaseAnchor[j]: o[n]=(r.BaseAnchor[j].XCoordinate,r.BaseAnchor[j].YCoordinate)
            return o
S1,S2=spots(0x301,1),spots(0x323,2); log('letters that take accents',len(S1),len(S2))
for n in S1:
    b=obox(n)
    if b: h=S1[n]; l_=S2.get(n,(round((b[0]+b[2])/2),min(b[1],0))); an[n]=(h[0],h[1],l_[1],250); BX[n]=(l_[0],round((b[0]+b[2])/2))
put(cm[0x25CC],obox(cm[0x25CC]))
FIXED=(0xF00A,0xF00B,0xF00C,0xF00D,0xF1C5,0xF1CA)      # MUFI's accents 'with fixed height' or 'in high position': over every letter, low or tall, at the one height
LOST={**dict.fromkeys((0xEF65,0xF0C4,0xF0C5,0xF0C6,0xF0C7),'top'),0xF0D2:'bottom',0xF0D3:'bottom'}      # accents that came in by way of moved.py and had no side
for c in FIXED:
    if kind.get(c)=='top': kind[c]='fixed'
for c,w in LOST.items():
    if kind.get(c)=='own': kind[c]=w
SIDES={'top':1,'bottom':2,'mid':3,'tail':2}; y=lambda c,w:{'top':box[nm(c)][1],'bottom':box[nm(c)][3],'tail':box[nm(c)][3],'mid':250}[w]; MK={c:w for c,w in kind.items() if w in SIDES}
for c,w in MK.items(): F.append('markClass %s <anchor %d %d> @N%s;'%(nm(c),0 if c in L.MARK else -HALF,y(c,w),w))
FX=[c for c in FIXED if kind.get(c)=='fixed']
for c in FX: F.append('markClass %s <anchor %d 0> @NF;'%(nm(c),-HALF))
AC={}      # the font's own accents, with the places that its own rules give them
for c,(w,q) in A.items():
    if c in cm and w and c not in extras.HEBREW and obox(cm[c]): AC[cm[c]]=(w,q); F.append('markClass %s <anchor %d %d> @A%s;'%(cm[c],*q,w))
F.append('feature mark {')
for w,i in SIDES.items():
    if not any(v==w for v in MK.values()): continue
    e={'top':UP,'bottom':-DN,'tail':-DN,'mid':0}[w]; F.append(f' lookup N{w} {{'); F+=['  pos base %s <anchor %d %d> mark @N%s;'%(n,a[0] if i==1 or n not in BX else BX[n][i-2],a[i]+e,w) for n,a in an.items() if i!=2 or w=='bottom' or n not in BX]; F.append(f' }} N{w};')
if FX: F.append(' lookup Nfixed {'); F+=['  pos base %s <anchor %d 0> mark @NF;'%(n,a[0]) for n,a in an.items()]; F.append(' } Nfixed;')
own=[nm(c) for c in TENG+NEWL]
for w,i in(('top',3),('bottom',1)): F.append(f' lookup A{w} {{'); F+=['  pos base %s <anchor %d %d> mark @A%s;'%(n,round((box[n][0]+box[n][2])/2),box[n][3] if w=='top' else min(box[n][1],0),w) for n in own]; F.append(f' }} A{w};')
F.append('} mark;\nfeature mkmk {')
for w in('top','bottom'):
    s=1 if w=='top' else -1; hi=lambda b:b[3] if w=='top' else b[1]; mine=[(nm(c),0 if c in L.MARK else -HALF,hi(box[nm(c)])) for c,v in MK.items() if v==w]; theirs=[(n,a[1][0],hi(obox(n))) for n,a in AC.items() if a[0]==w and obox(n)]
    F.append(f' lookup NN{w} {{'); F+=['  pos mark %s <anchor %d %d> mark @N%s;'%(n,x,h+45*s,w) for n,x,h in mine+theirs]; F.append(f' }} NN{w};')
    F.append(f' lookup AN{w} {{'); F+=['  pos mark %s <anchor %d %d> mark @A%s;'%(n,x,h,w) for n,x,h in mine]; F.append(f' }} AN{w};')
F.append('} mkmk;')
c_=lambda s:'['+' '.join(s)+']'; pl,fr,li=([nm(c)+s for c in FRAMED] for s in('','.frame','.line')); n_=nm
F.append(f"""feature calt {{
 lookup spLongPi {{ sub {n_(0xF194D)}' {n_(0xF1997)} by {n_(0xF1993)}; }} spLongPi;
 lookup spHead {{ sub {c_(pl)}' {n_(0xF1997)} by {c_(li)}; }} spHead;
 lookup spFrame {{ sub [{n_(0xF1990)} {n_(0xF1992)} {' '.join(fr)}] {c_(pl)}' by {c_(fr)}; }} spFrame;
 lookup spLine {{ sub [{n_(0xF1997)} {n_(0xF1999)} {n_(0xF199A)} {n_(0xF199B)} {' '.join(li)}] {c_(pl)}' by {c_(li)}; }} spLine;
}} calt;""")
t=TTFont(sfntVersion='\0\1\0\0'); t.setGlyphOrder(order); t['cmap']=f['cmap']; addOpenTypeFeaturesFromString(t,'\n'.join(F),tables=['GSUB','GPOS']); log('rules compiled')
def move(tag):
    """hang the lookups of the small table t behind those of the font"""
    a,b=f[tag].table,t[tag].table; N=len(a.LookupList.Lookup); L_=b.LookupList.Lookup; at={}
    def fix(o):
        for k in vars(o).values():
            for e in (k if isinstance(k,list) else [k]):
                if isinstance(e,(ot.SubstLookupRecord,ot.PosLookupRecord)): e.LookupListIndex=at_[e.LookupListIndex]
                elif hasattr(e,'__dict__') and e.__class__.__module__.endswith('otTables'): fix(e)
    use={i:r.FeatureTag for r in b.FeatureList.FeatureRecord for i in r.Feature.LookupListIndex}; at_={i:N+i for i in range(len(L_))}
    for l in L_: fix(l)
    for i,l in enumerate(L_):
        if i in use: at[i]=joinfeature(f,use[i],l,tag)
        else: a.LookupList.Lookup.append(l)
        assert len(a.LookupList.Lookup)==N+i+1
    a.LookupList.LookupCount=len(a.LookupList.Lookup); sortfeatures(a); toext(f,tag,N); return N,len(L_)
print(move('GSUB'),move('GPOS'))
for c,w in kind.items(): gd[nm(c)]=1 if w=='base' else 3
for n in VAR: gd[n]=1
# ---- head and tail
mx=f['maxp']; mx.numGlyphs=len(order); mx.maxPoints=max(mx.maxPoints,B.mp); mx.maxContours=max(mx.maxContours,B.mc); mx.maxCompositePoints=max(mx.maxCompositePoints,2*mx.maxPoints); mx.maxCompositeContours=max(mx.maxCompositeContours,2*mx.maxContours); mx.maxComponentElements=max(mx.maxComponentElements,2); mx.maxComponentDepth=max(mx.maxComponentDepth,1)
hd=f['head']; bb=[b for b in box.values() if b]; hd.xMin=min(hd.xMin,*(b[0] for b in bb)); hd.yMin=min(hd.yMin,*(b[1] for b in bb)); hd.xMax=max(hd.xMax,*(b[2] for b in bb)); hd.yMax=max(hd.yMax,*(b[3] for b in bb)); hd.fontRevision=float(ver)
f['hhea'].advanceWidthMax=max(f['hhea'].advanceWidthMax,*(hm[n][0] for n in new)); o=f['OS/2']; print('ink from',min(b[1] for b in bb),'to',max(b[3] for b in bb),'line',o.usWinAscent,-o.usWinDescent); o.usWinAscent=max(o.usWinAscent,max(b[3] for b in bb)); o.usWinDescent=max(o.usWinDescent,-min(b[1] for b in bb)); o.setUnicodeRanges(o.getUnicodeRanges()|{60,90}); o.usMaxContext=max(o.usMaxContext,3)
for r in f['name'].names:
    s=r.toUnicode()
    if r.nameID==5: r.string='Version '+ver+' beta'
    if r.nameID==3: r.string=re.sub(r'^[\d.]+',ver,s)
    if r.nameID==10: r.string=s+' With the private-use characters of the Catrinity chart, more than fifty invented scripts of the Under-ConScript Unicode Registry and of Fairfax HD, Sitelen Pona and Titi Pula, at the codepoints that other fonts use.'
f.save(P[1]); log(P[1],len(order),'glyphs',len(f.getBestCmap()),'characters',os.path.getsize(P[1]))
pickle.dump({c:(n,box.get(n),hm[n][0]) for c,n in add.items()},open(f"/tmp/pua/new_{st}{__import__('os').environ.get('HAND','')}.pkl",'wb'))
