"""extras.py - joins that no source font covers: any accent on any letter, marks for the newest scripts, stacked consonants for Tulu-Tigalari,
copies of the shared accents in the Old volume, and a repair for the way the merged Noto font swaps its Devanagari letters too late."""
import struct,pickle,re,copy
from collections import defaultdict
import numpy as np
from fontTools.ttLib.tables import _g_l_y_f, otTables as ot
from quadrat import cov,f2
from graft import markbase
from ucd import *
O='/home/claude/w/out/'
CCC={int(l.split(';')[0],16):int(l.split(';')[3]) for l in open('/home/claude/w/data/UnicodeData.txt')}
ACCENTS=[c for a,b in ((0x300,0x36f),(0x483,0x489),(0x951,0x954),(0x1ab0,0x1aff),(0x1cd0,0x1cff),(0x1dc0,0x1dff),(0x20d0,0x20f0),(0xfe20,0xfe2f)) for c in range(a,b+1) if CAT.get(c) in('Mn','Me')]
CONTROL=set([*range(0x600,0x606),0x6dd,0x70f,0x890,0x891,0x8e2,0x180e,0xfe00,0x110bd,0x110cd,0x1bca0,0x1bca1,0x1bca2,0x1bca3])      # not counted as graphic characters, but shaping rules look at them or readers see them
TULU=[c for c in range(0x11392,0x113b6) if CAT.get(c)=='Lo']
HEBREW={0x5c8:(0x5b0,'head'),0x5c9:(0x5bc,'heart')}      # the two newest points: which older point each one behaves like
nm=lambda c:('uni%04X' if c<0x10000 else 'u%X')%c
class Q: pass
def core(st):
    M=pickle.load(open(O+f'lgc_{st}.pkl','rb')); D=pickle.load(open(O+f'{st}_lgc.pkl','rb')); A={}
    for n,x,y,k in re.findall(r'markClass (\S+) <anchor (-?\d+) (-?\d+)> @MK_(\w+);',open(O+f'{st}.fea').read()): A[n]=({'top':'top','bot':'bottom','mid':'middle','right':'right','dtop':'over two','dbot':'under two'}[k],(int(x),int(y)))
    return M['UNI'],D,A
def copies(st,W,B,oub):
    """the Old volume gets its own set of accents, because a browser or an app cannot take the letter from one file and its accent from another"""
    U,D,A=core(st); want=defaultdict(list); n=0
    for c in ACCENTS:
        if c in B.cm: continue
        s,k=W[c]
        if s=='core':
            q=Q(); q.adv,q.ends,q.on,q.x,q.y,q.dx,q.dy=D[U[c]]; B.add('m.'+nm(c),q if len(q.x) else None,0,(c,)); n+=1
        else: want[s].append((k,c))
    for s,L in want.items():
        by=defaultdict(list)
        for k,c in L: by[k].append(c)
        for k,g in oub(st,s):
            for c in by.get(k,()): B.add('m.'+nm(c),g if len(g.x) else None,0,(c,)); n+=1
    print('   accents copied into the Old volume:',n)
SCRIPTS={1:'hmnp toto onao gara tayo'.split(),2:'yezi tutg'.split()}
def scripts(font,v):
    """name these scripts in GSUB, so that a shaper treats them as scripts of their own instead of plain text"""
    if v not in SCRIPTS or 'GSUB' not in font: return
    sl=font['GSUB'].table.ScriptList; have={r.ScriptTag:r for r in sl.ScriptRecord}
    for t in SCRIPTS[v]:
        if t in have: continue
        r=ot.ScriptRecord(); r.ScriptTag=t; r.Script=ot.Script(); r.Script.LangSysRecord=[]; r.Script.LangSysCount=0; r.Script.DefaultLangSys=copy.deepcopy(have['DFLT'].Script.DefaultLangSys); sl.ScriptRecord.append(r)
    sl.ScriptRecord.sort(key=lambda r:r.ScriptTag); sl.ScriptCount=len(sl.ScriptRecord)
def stacks(font,B):
    """Tulu-Tigalari: a smaller copy of each consonant that hangs below the one before it, and a small repha"""
    G=B.order; gid={n:i for i,n in enumerate(G)}; glyf=font['glyf']; hm=font['hmtx'].metrics; subs={}; s=.6
    def comp(name,src,s,dx,dy):
        x0,y0,x1,y1=B.box[src]; bx=[round(x0*s)+dx,round(y0*s)+dy,round(x1*s)+dx,round(y1*s)+dy]; glyf.glyphs[name]=_g_l_y_f.Glyph(struct.pack('>hhhhh',-1,*bx)+struct.pack('>HHhhh',0x100B,gid[src],dx,dy,f2(s))); hm[name]=(0,bx[0]); B.order.append(name); B.box[name]=tuple(bx)
    for c in TULU:
        n=B.cm[c]; x0,y0,x1,y1=B.box[n]; comp('s.'+n,n,s,-round((x0+x1)/2*s),-45-round(y1*s)); subs[c]='s.'+n
    dot=B.cm[0x307]; x0,y0,x1,y1=B.box[dot]; comp('s.repha',dot,1.25,-round((x0+x1)/2*1.25),-round(y0*1.25)+60)
    font.setGlyphOrder(B.order); glyf.glyphOrder=B.order; mx=font['maxp']; mx.numGlyphs=len(B.order); mx.maxCompositePoints=max(mx.maxCompositePoints,mx.maxPoints); mx.maxCompositeContours=max(mx.maxCompositeContours,mx.maxContours); mx.maxComponentElements=max(1,mx.maxComponentElements); mx.maxComponentDepth=max(1,mx.maxComponentDepth); return subs
def clone(font,like,new,box,above):
    """let a new mark behave like one that the source font already knows"""
    gid=font.getReverseGlyphMap(); L,N=box[like],box[new]; dx=round((N[0]+N[2]-L[0]-L[2])/2); dy=N[1]-L[1] if above else N[3]-L[3]; dy2=N[3]-L[3] if above else N[1]-L[1]; hits=0
    def shift(a,dy):
        if a is None: return None
        q=ot.Anchor(); q.Format=1; q.XCoordinate=a.XCoordinate+dx; q.YCoordinate=a.YCoordinate+dy; return q
    def put(cv,arr,rec): 
        i=next((i for i,g in enumerate(cv.glyphs) if gid[g]>gid[new]),len(cv.glyphs)); cv.glyphs.insert(i,new); arr.insert(i,rec)
    for lk in font['GPOS'].table.LookupList.Lookup:
        for s in lk.SubTable:
            s=getattr(s,'ExtSubTable',s); k=type(s).__name__
            if k in('MarkBasePos','MarkLigPos'): c1,a1=s.MarkCoverage,s.MarkArray
            elif k=='MarkMarkPos': c1,a1=s.Mark1Coverage,s.Mark1Array
            else: continue
            if like in c1.glyphs and new not in c1.glyphs:
                r=copy.copy(a1.MarkRecord[c1.glyphs.index(like)]); r.MarkAnchor=shift(r.MarkAnchor,dy); put(c1,a1.MarkRecord,r); a1.MarkCount=len(a1.MarkRecord); hits+=1
            if k=='MarkMarkPos' and like in s.Mark2Coverage.glyphs and new not in s.Mark2Coverage.glyphs:
                r=copy.copy(s.Mark2Array.Mark2Record[s.Mark2Coverage.glyphs.index(like)]); r.Mark2Anchor=[shift(a,dy2) for a in r.Mark2Anchor]; put(s.Mark2Coverage,s.Mark2Array.Mark2Record,r); s.Mark2Array.Mark2Count=len(s.Mark2Array.Mark2Record); hits+=1
    mc=getattr(font['GDEF'].table,'MarkAttachClassDef',None) if 'GDEF' in font else None
    if mc and like in mc.classDefs: mc.classDefs[new]=mc.classDefs[like]
    ms=getattr(font['GDEF'].table,'MarkGlyphSetsDef',None) if 'GDEF' in font else None
    if ms:
        for cv in ms.Coverage:
            if cv and like in cv.glyphs and new not in cv.glyphs: cv.glyphs.insert(next((i for i,g in enumerate(cv.glyphs) if gid[g]>gid[new]),len(cv.glyphs)),new)
    return hits
def marks(st,v,font,B,W):
    """every accent and every home-made mark of this volume: {glyph: (side, anchor)}"""
    U,D,A=core(st); M={}; cloned=0
    for c,n in list(B.cm.items()):
        if CAT.get(c) not in('Mn','Me') or not B.box.get(n) or c in range(0x13430,0x13460): continue
        s=W[c][0]; x0,y0,x1,y1=B.box[n]
        if v==1 and s=='core': 
            if n in A and c not in HEBREW: M[n]=A[n]
        elif n.startswith('m.'):
            if U.get(c) in A: M[n]=A[U[c]]
            else:
                k=CCC[c]; side='bottom' if k in(202,218,220,222,233,240) else 'middle' if k==1 or CAT[c]=='Me' else 'top'; M[n]=(side,(round((x0+x1)/2),{'top':min(y0-70,y0),'bottom':y1+60,'middle':round((y0+y1)/2)}[side]))
        elif s in('xpx','xgw','xcomp','xgwax','xcompax') and c!=0x113d0:
            if 0x10ec0<=c<=0x10eff and v==1:
                if clone(font,B.cm[0x64e if CCC[c]==230 else 0x650],n,B.box,CCC[c]==230): cloned+=1; continue
            same={0x11b60:'Sharada'}.get(c&~7,block(c)); R=[(B.box[g],font['hmtx'].metrics[g][0]) for d,g in B.cm.items() if block(d)==same and CAT[d][0]=='L' and B.box.get(g)]
            if not R: print('   no letters for',hex(c)); continue
            med=lambda f:round(float(np.median([f(b,a) for b,a in R]))); side='bottom' if y0<150 else 'top'; M[n]=(side,(med(lambda b,a:(b[0]+b[2])/2-a),med(lambda b,a:b[3]) if side=='top' else med(lambda b,a:min(b[1],0))))
    if v==2 and 's.repha' in B.box:
        for n in B.order:
            if n.startswith('s.u'): M[n]=('bottom',(0,0))
        M['s.repha']=('top',(0,0))
    print('   marks that can sit on any letter:',len(M),'taught to act like fatha and kasra:',cloned); return M
def attach(gb,spots,ms,typ):
    """like graft.markbase, but for many marks of one kind, each with its own anchor"""
    ms=sorted(ms); u=sorted({a for _,a in ms}); h=2+4*len(ms); off={a:h+6*i for i,a in enumerate(u)}
    ma=struct.pack('>H',len(ms))+b''.join(struct.pack('>HH',0,off[a]) for _,a in ms)+b''.join(struct.pack('>Hhh',1,*a) for a in u)
    w=sorted(set(spots)); o={s:2+2*len(gb)+6*i for i,s in enumerate(w)}; ba=struct.pack('>H',len(gb))+struct.pack('>%dH'%len(gb),*[o[s] for s in spots])+b''.join(struct.pack('>Hhh',1,*s) for s in w); assert len(ba)<65536
    c1,c2=cov([g for g,_ in ms]),cov(gb); a=12; b=a+len(c1); c=b+len(c2); d=c+len(ma); assert d<65536; return struct.pack('>HHHHHH',1,a,b,1,c,d)+c1+c2+ma+ba
def rules(st,v,B,tgt,M,subs):
    """entries for graft(): (GSUB, GPOS)"""
    gid={n:i for i,n in enumerate(B.order)}; mine=set(core(st)[1]) if v==1 else set(); bases=[n for n in tgt if n not in mine]; r=lambda x:int(round(x/12)*12); gp=[]; gs=[]
    at={'top':lambda b:(r((b[0]+b[2])/2),b[3]),'bottom':lambda b:(r((b[0]+b[2])/2),min(b[1],0)),'middle':lambda b:(r((b[0]+b[2])/2),r((b[1]+b[3])/2)),'right':lambda b:(b[2],r(b[3]))}
    for side,f in at.items():
        ms=[(gid[n],a) for n,(s,a) in M.items() if s==side]
        if not ms: continue
        gp.append(('mark',None,4,[attach([gid[n] for n in bases[i:i+5000]],[f(B.box[n]) for n in bases[i:i+5000]],ms,4) for i in range(0,len(bases),5000)],True))
        if side in('top','bottom'):
            two=sorted((gid[n],(a[0] if not n.startswith('s.') else 0,B.box[n][3] if side=='top' else B.box[n][1])) for n,(s,a) in M.items() if s==side); gp.append(('mkmk',None,6,[attach([g for g,_ in two],[p for _,p in two],ms,6)],True))
    if subs:
        j=gid[B.cm[0x113d0]]; L=sorted((gid[B.cm[c]],gid[n]) for c,n in subs.items()); n=len(L); h=8; sets=struct.pack('>H',n)+struct.pack('>%dH'%n,*[2+2*n+6*i for i in range(n)])+b''.join(struct.pack('>HHH',g,2,k) for k,g in L)
        gs.append(('ccmp',None,4,[struct.pack('>HHHH',1,h+len(sets),1,h)+sets+cov([j])],True)); rep=gid[B.cm[0x113d1]]; gs.append(('rphf',None,1,[struct.pack('>HHHH',2,8,1,gid['s.repha'])+cov([rep])],True))
    return gs,gp

def sequences(font,B,v,found):
    """a cmap table for standardized variation sequences: a base, a selector, and the glyph that the two make together"""
    from fontTools.ttLib.tables._c_m_a_p import CmapSubtable
    U=dict(found) if v==1 else {}; go=set(B.order)
    for l in open('/home/claude/w/data/StandardizedVariants.txt',encoding='utf8'):
        l=l.split('#')[0].strip()
        if not l: continue
        sq,what=[x.strip() for x in l.split(';')][:2]; b,s=(int(x,16) for x in sq.split())
        if b not in B.cm: continue
        if what.startswith('CJK COMPATIBILITY IDEOGRAPH-'):
            c=int(what.rsplit('-',1)[1],16)
            if c in B.cm: U[b,s]=B.cm[c]
        elif (b,s)==(0x30,0xfe00) and 'uni0030.zero' in go: U[b,s]='uni0030.zero'
    U={k:g for k,g in U.items() if g in go and k[0] in B.cm}
    if not U: return
    t=CmapSubtable.newSubtable(14); t.platformID=0; t.platEncID=5; t.language=0xFF; t.cmap={}; t.uvsDict={}
    for (b,s),g in sorted(U.items()): t.uvsDict.setdefault(s,[]).append((b,None if B.cm[b]==g else g))
    font['cmap'].tables.append(t); font['cmap'].tables.sort(key=lambda t:(t.platformID,t.platEncID)); print('   variation sequences:',len(U))

def circle(st,B,oub):
    """a dotted circle for the kana and Khitan marks to sit on when they stand alone"""
    from store import cmap
    k=cmap('liv')[0x25cc]
    for i,g in oub(st,'liv'):
        if i==k: B.add('uni25CC',g,1000,(0x25cc,),dx=round(500-(int(g.x.min())+int(g.x.max()))/2)); return
def hebrew(font,B):
    """sheva na and dagesh hazaq, which Noto Sans Hebrew does not have yet, sit where the plain sheva and dagesh sit"""
    gid=font.getReverseGlyphMap(); done=[]
    for new,(old,how) in HEBREW.items():
        a,b=B.cm.get(new),B.cm.get(old)
        if not (a and b and B.box.get(a) and B.box.get(b)): print('   no Hebrew twin for',hex(new)); continue
        p,q=B.box[a],B.box[b]; at=lambda r:(round((p[0]+p[2])/2+r.XCoordinate-(q[0]+q[2])/2),round(p[3]+r.YCoordinate-q[3]) if how=='head' else round((p[1]+p[3])/2+r.YCoordinate-(q[1]+q[3])/2))
        for i,l in enumerate(font['GPOS'].table.LookupList.Lookup):
            for t in l.SubTable:
                t=getattr(t,'ExtSubTable',t); k=type(t).__name__
                cv,ar={'MarkBasePos':('MarkCoverage','MarkArray'),'MarkMarkPos':('Mark1Coverage','Mark1Array')}.get(k,(None,None))
                if cv is None: continue
                g=getattr(t,cv).glyphs; R=getattr(t,ar).MarkRecord
                if b not in g or a in g: continue
                r=R[g.index(b)]; m=ot.MarkRecord(); m.Class=r.Class; m.MarkAnchor=ot.Anchor(); m.MarkAnchor.Format=1; m.MarkAnchor.XCoordinate,m.MarkAnchor.YCoordinate=at(r.MarkAnchor)
                j=sum(1 for x in g if gid[x]<gid[a]); g.insert(j,a); R.insert(j,m); getattr(t,ar).MarkCount=len(R); done.append((hex(new),i,l.LookupFlag))
    print('   Hebrew points placed like their twins:',done)
ZNF='/home/claude/w/rules/sol/znamenny.json'      # written by rules/zn.py
def znamenny(font,B,join):
    """marks on neumes: places that zn.py found by looking at texts set with Noto Znamenny, and for the five priznak modifiers, which that font leaves unattached, a place at the side of the neume where Unicode's chart shows them round its dotted circle"""
    import pickle; from fontTools.otlLib.builder import MarkBasePosBuilder,MarkMarkPosBuilder
    from fontTools.otlLib import builder as OB
    import book; P=book.load(ZNF); made=[]; an=lambda p: OB.buildAnchor(round(p[0]),round(p[1])); f=B.cm.get
    for k,own,K in (('MarkBasePos',P['own'],P['K']),('MarkMarkPos',P['own2'],P['K2'])):
        b={}
        for i,q in enumerate(K):
            for c,p in q.items():
                if f(c): b.setdefault(f(c),{})['c%d'%i]=an((p[0]+(B.shift.get(f(c),0) if k=='MarkBasePos' else 0),p[1]))
        q=(MarkBasePosBuilder if k=='MarkBasePos' else MarkMarkPosBuilder)(font,None); q.marks={f(m):('c%d'%i,an(p)) for m,(i,p) in own.items() if f(m)}; used={c for c,_ in q.marks.values()}; b={n:{c:a for c,a in d.items() if c in used} for n,d in b.items()}; setattr(q,'bases' if k=='MarkBasePos' else 'baseMarks',b)
        if q.marks and b: made.append((k,q.build(),len(q.marks),len(b)))
    q=MarkBasePosBuilder(font,None); neum=[B.cm[c] for c in range(0x1CF50,0x1CFC4) if c in B.cm and B.box.get(B.cm[c])]; q.bases={n:{} for n in neum}
    for c in range(0x1CF42,0x1CF47):
        n=B.cm.get(c)
        if not n or not B.box.get(n): continue
        x0,y0,x1,y1=B.box[n]; mx,my=(x0+x1)/2,(y0+y1)/2; q.marks[n]=('p%X'%c,OB.buildAnchor(round(mx),round(my)))
        for b in neum: a0,b0,a1,b1=B.box[b]; q.bases[b]['p%X'%c]=OB.buildAnchor(round((a0+a1)/2+(mx-305)*max(1,(a1-a0)/514)),round((b0+b1)/2+(my-252)*max(1,(b1-b0)/514)))
    made.append(('priznak',q.build(),len(q.marks),len(q.bases)))
    for k,l,*_ in made: join(font,'mkmk' if k=='MarkMarkPos' else 'mark',l,'GPOS')
    print('   Znamenny:',[(k,m,b) for k,_,m,b in made])

# ---- since version 1.320: signs that stood beside their letter instead of on it
BESIDE={0x20dd,0x20de,0x20df,0x20e4,*range(0xfe20,0xfe2e)}      # were spacing signs in the source: no width now, and drawn back over the letter before them
AROUND=(0x20dd,0x20de,0x20df,0x20e0,0x20e2,0x20e3,0x20e4,0x20e7)      # signs around a letter: it gets as much room as they need
GENERAL=[*range(0x20d0,0x20f0),*range(0xfe20,0xfe30)]
HALF={0xfe26:('hm',704),0xfe2d:('hbm',-182),0xfe20:('hl',570),0xfe21:('hr',570),0xfe22:('hl',600),0xfe23:('hr',600),0xfe24:('hl',704),0xfe25:('hr',704),0xfe27:('hbl',-57),0xfe28:('hbr',-57),0xfe29:('hbl',-97),0xfe2a:('hbr',-97),0xfe2b:('hbl',-182),0xfe2c:('hbr',-182),0xfe2e:('hl',704),0xfe2f:('hr',704)}      # halves of a sign over two letters meet at the seam between them. The number is the edge that both halves share
OWNPLACES={'Arab','Hebr','Syrc'}      # rules/sol has places on the letters of these scripts for most of these signs, but not for those in BESIDE
def markmark(own,under,gm):
    """accents on accents, for one side: own {mark: its place}, under {accent below it: the place it offers}"""
    from fontTools.otlLib import builder as OB
    q=ot.MarkMarkPos(); q.Format=1; q.ClassCount=1; q.Mark1Coverage=OB.buildCoverage(set(own),gm); q.Mark1Array=OB.buildMarkArray({n:(0,an(p)) for n,p in own.items()},gm); q.Mark2Coverage=OB.buildCoverage(set(under),gm); q.Mark2Array=ot.Mark2Array(); L=[]
    for n in q.Mark2Coverage.glyphs: r=ot.Mark2Record(); r.Mark2Anchor=[an(under[n])]; L.append(r)
    q.Mark2Array.Mark2Record=L; q.Mark2Array.Mark2Count=len(L); return q
def early(B,liv,glyphs):
    """these come in before the scripts do. Their middle goes where the other accents have theirs"""
    key={liv[c]:c for c in BESIDE if c in liv}; dx={}
    for k,g in glyphs:
        if k in key: c=key[k]; dx[c]=round(-175-(int(g.x.min())+int(g.x.max()))/2); B.add(nm(c),g,0,(c,),dx[c])
    return dx
def anchors(st):
    """where the hand-drawn letters carry their accents: {letter: {kind: (x, y)}} from the feature code, and the accents that can carry another one"""
    t=open(O+f'{st}.fea').read(); at=defaultdict(dict); up={}
    for k,body in re.findall(r'lookup mk_(\w+) \{(.*?)\} mk_\1;',t,re.S):
        for n,x,y in re.findall(r'pos base (\S+) <anchor (-?\d+) (-?\d+)>',body): at[n][k]=(int(x),int(y))
    for k,body in re.findall(r'lookup mm_(\w+) \{(.*?)\} mm_\1;',t,re.S):
        for n,x,y in re.findall(r'pos mark (\S+) <anchor (-?\d+) (-?\d+)>',body): up[n]=(k,(int(x),int(y)))
    return at,up
def an(p):
    from fontTools.otlLib import builder as OB
    return OB.buildAnchor(round(p[0]),round(p[1]))
def general(st,font,B,gd,join,parts):
    """arrows, dots, half marks and enclosing signs, U+20D0 to U+20EF and U+FE20 to U+FE2F, on every letter. Returns entries for graft(), because fontTools needs minutes to pack this many places"""
    from fontTools.otlLib import builder as OB
    from fontTools import unicodedata as UD
    from assemble import mklookup
    at,up=anchors(st); xh=500 if st=='W' else 520; own={}; back={}; f=B.cm.get; tall=at['l']['dtop'][1]
    for c in GENERAL:
        n=f(c)
        if not n or not B.box.get(n): continue
        x0,y0,x1,y1=B.box[n]; cx=round((x0+x1)/2); k=CCC[c]; gd[n]=3
        if c in HALF: s,e=HALF[c]; own[n]=(s,({'l':x1-30,'r':x0+30,'m':cx}[s[-1]],e+88 if s[1]=='b' else e-96))
        elif CAT[c]=='Me' or k==1 or c in AROUND: own[n]=('ring' if c in AROUND else 'mid',(cx,round((y0+y1)/2)))
        elif k==220: own[n]=('bot',(cx,y1+80)); back[n]=('bot',(cx,y0+40))
        else: own[n]=('top',(cx,y0-90)); back[n]=('top',(cx,y1-40))
    bases={}; places=lambda w,cx,cy,t,b: {'ring':(round(w/2+max(-20,min(20,cx-w/2))),cy),'hl':(w,t),'hm':(cx,t),'hr':(0,t),'hbl':(w,b),'hbm':(cx,b),'hbr':(0,b)}      # halves of one sign overlap a little at the seam, where the brush runs thin, and keep one height over all letters that are not taller still
    for n,a in at.items():
        if 'top' in a and n in B.raw: bases[n]={'top':a['top'],'bot':a['bot'],'mid':a['mid'],**places(B.met[n][0],*a['mid'],max(tall,a['dtop'][1]),a['dbot'][1])}
    from own import JOINED
    script={n:UD.script(chr(c)) for c,n in B.cm.items()}; form={P.nm[g]:sc for P in parts for g,sc in P.seen.items() if P.nm[g] not in script}      # form: joined letters and other forms without a code point
    for n in [*(B.cm[c] for c in sorted(B.cm) if CAT.get(c,'')[:1] not in('','M','C','Z')),*form]:
        if n in bases or n in own or not B.box.get(n) or gd.get(n) in(2,3) or not B.met[n][0]: continue
        x0,y0,x1,y1=B.box[n]; cx=round((x0+x1)/2/12)*12; cy=round((y0+y1)/2/12)*12; b=min(y0,0); bases[n]={'top':(cx,y1),'bot':(cx,b),'mid':(cx,cy),**places(B.met[n][0],cx,cy,xh+110 if y1<=xh+110 else max(y1,760),b)}
    gm=font.getReverseGlyphMap(); L=sorted(bases,key=gm.get); gp=[]; theirs=[n for n in L if (script.get(n) or form.get(n)) in OWNPLACES]; rest=set(L)-set(theirs); rest=[n for n in L if n in rest]; new={B.cm[c] for c in BESIDE if c in B.cm}
    for k in('top','bot','mid','ring','hl','hm','hr','hbl','hbm','hbr'):
        for who,ms in((rest,[(gm[n],p) for n,(z,p) in own.items() if z==k]),(theirs,[(gm[n],p) for n,(z,p) in own.items() if z==k and n in new])):
            if ms: gp.append(('mark',None,4,[attach([gm[n] for n in who[i:i+5000]],[bases[n][k] for n in who[i:i+5000]],ms,4) for i in range(0,len(who),5000)],True))
        if k in('top','bot'): under=sorted((gm[n],p) for n,(z,p) in {**{n:v for n,v in up.items() if n in B.raw},**back}.items() if z==k); gp.append(('mkmk',None,6,[attach([g for g,_ in under],[p for _,p in under],[(gm[n],p) for n,(z,p) in own.items() if z==k],6)],True))
    # room for the signs that go round a letter
    by=defaultdict(set); wide=defaultdict(list); pairs={}
    for n in L:
        w=B.met[n][0]
        if 0<w<1400 and form.get(n) not in JOINED: by[-(-w//20)*20].add(n)      # a joined letter keeps its width, or the word would tear
    for c in AROUND:
        n=f(c)
        if n and B.box.get(n): wide[round((B.box[n][2]-B.box[n][0]+90)/20)*20].append(n)
    for w,g in by.items():
        for W,m in wide.items():
            d=(W-w)//2
            if d>0: pairs[tuple(sorted(g,key=gm.get)),tuple(m)]=(OB.buildValue({'XPlacement':d,'XAdvance':2*d}),None)
    join(font,'mark',mklookup([OB.buildPairPosClassesSubtable(pairs,gm)],0,2),'GPOS'); print('   signs around, above and below:',len(own),'on',len(L),'letters and signs; widths',len(by)); return gp
HEADS=[*range(0x1d143,0x1d165),*range(0x1d1b6,0x1d1c1)]; READY=[*range(0x1d15e,0x1d165),*range(0x1d1bb,0x1d1c1)]
def outline(font,B,n):
    """points and ends of a glyph, from a copy, so that the stored one stays packed as it is"""
    g=_g_l_y_f.Glyph(B.raw[n]); g.expand(font['glyf']); return g.getCoordinates(font['glyf'])[:2] if g.numberOfContours else ([],[])
def across(font,B,n,y):
    """where the outline of a glyph crosses the height y"""
    P,E=outline(font,B,n); out=[]; a=0
    for e in E:
        q=P[a:e+1]; a=e+1; out+=[x0+(x1-x0)*(y-y0)/(y1-y0) for (x0,y0),(x1,y1) in zip(q,q[1:]+q[:1]) if (y0>y)!=(y1>y)]
    return out
def music(font,B,gd,join):
    """notes put together from head, stem and flag, and the signs on them. Text in the normal forms of Unicode holds even the plain notes in parts. Where the signs go was seen in notes set with Noto Music"""
    import unicodedata
    from fontTools.otlLib import builder as OB
    from assemble import mklookup
    f=B.cm.get; gm=font.getReverseGlyphMap(); box=B.box; mid=lambda n:(box[n][0]+box[n][2])/2; stem,talk=f(0x1d165),f(0x1d166); half=(box[stem][2]-box[stem][0])/2; flags=[f(c) for c in range(0x1d16e,0x1d173)]
    lig={tuple(f(ord(x)) for x in unicodedata.normalize('NFD',chr(c))):f(c) for c in READY}; join(font,'ccmp',mklookup([OB.buildLigatureSubstSubtable(lig)],8,4),'GSUB')      # 8: a tremolo may stand between head and stem
    pairs={}; pull=lambda a,b,d: pairs.__setitem__((a,b),(OB.buildValue({'XAdvance':round(d)-B.met[a][0]}),None))
    for c in HEADS:
        n=f(c)
        for s in(stem,talk): c in READY or pull(n,s,(mid(n) if c>=0x1d1b6 else box[n][2]-half)-mid(s))      # the stem goes up at the right edge of a round head, and in the middle of an old square one
    for s in(stem,talk):
        for g in flags: pull(s,g,mid(s)-half-box[g][0])
    join(font,'mark',mklookup(OB.buildPairPosGlyphs(pairs,gm),8,2),'GPOS'); own={}; back={}
    for a,b in((0x1d167,0x1d169),(0x1d17b,0x1d182),(0x1d185,0x1d18b),(0x1d1aa,0x1d1ad)):
        for c in range(a,b+1):
            n=f(c); gd[n]=3; k='stem' if c<0x1d16a else 'above' if 0x1d185<=c<=0x1d189 or c>=0x1d1aa else 'below'; own[n]=(k,(mid(n),{'stem':(box[n][1]+box[n][3])/2,'above':box[n][1],'below':box[n][3]}[k]))
            if k!='stem': back[n]=(k,(mid(n),box[n][3]+34 if k=='above' else box[n][1]-34))
    places=lambda head,sx,low,top: {'below':(head,low-44),'above':(sx,top+41),'stem':(sx,627)}; bases={}
    for c in HEADS:
        n=f(c); x0,y0,x1,y1=box[n]; sx=head=mid(n)
        if c in READY:
            sx=min(across(font,B,n,560))+half; head=(x0+sx+half)/2 if c<0x1d1b6 else sx
        bases[n]=places(head,sx,y0,y1)
        if c not in READY and c<0x1d1b6: bases[n]['stem']=(x1-half,627)
    for n,sx in((stem,mid(stem)),(talk,mid(talk)),*((g,box[g][0]+half) for g in flags)): bases[n]=places(sx-140,sx,0,box[stem][3])
    K=['below','above','stem']; ix=K.index
    join(font,'mark',mklookup([OB.buildMarkBasePosSubtable({n:(ix(k),an(p)) for n,(k,p) in own.items()},{n:{ix(k):an(p) for k,p in q.items()} for n,q in bases.items()},gm)],0,4),'GPOS')
    join(font,'mkmk',mklookup([markmark({n:p for n,(z,p) in own.items() if z==k},{n:p for n,(z,p) in back.items() if z==k},gm) for k in('below','above')],0,6),'GPOS')
    print('   notes put together:',len(lig),'pairs',len(pairs),'signs on notes',len(own))
KANA=[*range(0x3041,0x3097),0x309f,*range(0x30a1,0x30fb),0x30ff,*range(0x31f0,0x3200),*range(0x1aff0,0x1afff),*range(0x1b000,0x1b170)]
SMALL={*map(ord,'ぁぃぅぇぉっゃゅょゎゕゖァィゥェォッャュョヮヵヶ'),*range(0x31f0,0x3200),0x1b132,0x1b150,0x1b151,0x1b152,0x1b155,*range(0x1b164,0x1b169)}; UP=(110,130)      # small kana move this far in vertical text
VOICE=(0x3099,0x309a); CORNER=(0x302a,0x302b,0x302c,0x302d); TONE=(0x302e,0x302f)      # voicing signs of kana, tone marks at the corners of an ideograph, tone dots before a Korean syllable
def overlay(c,g):
    """width and shift of a sign that is written back over the character before it, or, for a tone dot, that stands before a syllable, nearer to it than to the one before (shapers move it there)"""
    a,z=int(g.x.min()),int(g.x.max()); return (z-a+50,56-a) if c in TONE else (0,-1000)
def picture(font,B,n):
    """a glyph as a picture of 160 x 160, eight units to the pixel, with the baseline at row 125. Holes are painted too, because a ring must not sit in one"""
    import cv2; im=np.zeros((160,160),np.uint8); P,E=outline(font,B,n); P=np.array(P,float); a=0
    for e in E: cv2.fillPoly(im,[np.round(np.c_[P[a:e+1,0]/8+16,125-P[a:e+1,1]/8]).astype(np.int32)],1); a=e+1
    return im
def voiced(font,B,gd,join,vert):
    """か゚ ト゚ ㇷ゚: a voicing sign sits in the upper right corner of any kana, and moves aside where the kana has a stroke of its own there. vert: {sign: its form in vertical text}"""
    import cv2
    from fontTools.otlLib import builder as OB
    from assemble import mklookup
    ms={}; bases={}; moved=0; both=np.zeros((160,160),np.uint8)
    for c in VOICE:
        n=B.cm[c]; x0,y0,x1,y1=(v+d for v,d in zip(B.box[n],(1000,0,1000,0))); ms[n]=(0,an((0,0))); ms[vert[n]]=(0,an((500,0))); cv2.ellipse(both,(round((x0+x1)/16)+16,round(125-(y0+y1)/16)),(round((x1-x0)/16),round((y1-y0)/16)),0,0,360,1,-1)
    for c in KANA:
        n=B.cm.get(c); b=n and B.box.get(n)
        if not b: continue
        k=cv2.dilate(picture(font,B,n),np.ones((5,5),np.uint8)); sx=max(-60,min(80,b[2]-702)) if c in SMALL else 0; sy=max(-160,min(0,b[3]-628)) if c in SMALL else 0; best=None
        for dx in range(13):
            for dy in range(12):
                hit=int((np.roll(both,(-round(sy/8)-dy,round(sx/8)+dx),(0,1))&k).sum()); cost=hit*3+(dx*dx+dy*dy)**.5
                if best is None or cost<best[0]: best=(cost,dx*8,dy*8)
        moved+=best[1]+best[2]>0; x,y=B.met[n][0]+sx+best[1],sy+best[2]; bases[n]={0:an((x,y))}
        if n in vert: bases[vert[n]]={0:an((x+UP[0],y+UP[1]) if c in SMALL else (x,y))}
    gm=font.getReverseGlyphMap(); join(font,'mark',mklookup([OB.buildMarkBasePosSubtable(ms,bases,gm)],0,4),'GPOS'); print('   kana that take a voicing sign:',len(bases),'of which',moved,'move it aside')
