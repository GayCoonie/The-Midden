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
def early(f,cm,keep):
    """The merged Noto maps Devanagari letters to one set of glyphs and swaps them for the right set in 'locl'. Shapers look at the first set to decide
    whether a consonant can hang below another, so ट्र came apart. Here the right set is mapped from the start."""
    tb=f['GSUB'].table; mp={}
    for r in tb.ScriptList.ScriptRecord:
        if r.ScriptTag!='dev2': continue
        for i in r.Script.DefaultLangSys.FeatureIndex:
            fr=tb.FeatureList.FeatureRecord[i]
            if fr.FeatureTag=='locl':
                for li in fr.Feature.LookupListIndex:
                    for s in tb.LookupList.Lookup[li].SubTable: mp.update(getattr(getattr(s,'ExtSubTable',s),'mapping',{}))
    dev=lambda c:0x900<=c<=0x950 or 0x955<=c<=0x963 or 0x970<=c<=0x97f; n=sum(1 for c,g in cm.items() if dev(c) and g in mp)
    print('   Devanagari letters mapped to their own glyphs:',n); go=lambda d:{c:(mp.get(g,g) if dev(c) else g) for c,g in d.items()}; return go(cm),go(keep)
SCRIPTS={1:'tglg tagb rjng tavt hmng hmnp toto nagm onao gara tayo'.split(),2:'mahj yezi tutg'.split()}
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

def controls(st,v,B):
    """Mongolian spells its letter forms with invisible selectors, so its rules must meet the glyphs they know. The selectors keep the labelled box that
    they show when somebody looks at them alone. Shapers hide it in running text."""
    if v!=1: return
    for n,c in (('n0.fvs1',0x180b),('n0.fvs2',0x180c),('n0.fvs3',0x180d),('n0.fvs4',0x180f),('n0.uniFE00',0xfe00)):      # U+FE00 asks for the dotted letters of Khamti and Aiton
        o=nm(c)
        if n in B.met and o in B.raw: B.raw[n]=B.raw[o]; B.met[n]=(0,B.met[o][1]); B.box[n]=B.box[o]; B.cm[c]=n
    if 'n0.uni202F' in B.met: B.met['n0.uni202F']=B.met[B.cm[0x202f]]; B.cm[0x202f]='n0.uni202F'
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
ZNF='/home/claude/w/data/NotoZnamennyMusicalNotation-Regular.ttf'      # a copy from src/noto, so that the fonts can be built without the sources archive
def znamenny(font,B,join):
    """marks on neumes: the anchors of Noto Znamenny, and for the five priznak modifiers, which that font leaves unattached, a place at the side of the neume where Unicode's chart shows them round its dotted circle"""
    from fontTools.ttLib import TTFont
    from fontTools.otlLib.builder import MarkBasePosBuilder,MarkMarkPosBuilder
    from fontTools.feaLib.ast import Anchor
    from fontTools.otlLib import builder as OB
    z=TTFont(ZNF); g=z['GPOS'].table; nm={n:B.cm.get(c) for c,n in z.getBestCmap().items()}; made=[]
    an=lambda a: OB.buildAnchor(int(a.XCoordinate),int(a.YCoordinate))
    for l in g.LookupList.Lookup:
        for t in l.SubTable:
            if type(t).__name__=='ExtensionPos': t=t.ExtSubTable
            k=type(t).__name__
            if k=='MarkBasePos': mk,ba,recs,rows,at=t.MarkCoverage.glyphs,t.BaseCoverage.glyphs,t.MarkArray.MarkRecord,t.BaseArray.BaseRecord,'BaseAnchor'
            elif k=='MarkMarkPos': mk,ba,recs,rows,at=t.Mark1Coverage.glyphs,t.Mark2Coverage.glyphs,t.Mark1Array.MarkRecord,t.Mark2Array.Mark2Record,'Mark2Anchor'
            else: continue
            m={nm[n]:('c%d'%r.Class,an(r.MarkAnchor)) for n,r in zip(mk,recs) if nm.get(n)}; b={nm[n]:{'c%d'%i:an(a) for i,a in enumerate(getattr(r,at)) if a} for n,r in zip(ba,rows) if nm.get(n)}; used={c for c,_ in m.values()}; b={n:{c:a for c,a in d.items() if c in used} for n,d in b.items()}
            q=(MarkBasePosBuilder if k=='MarkBasePos' else MarkMarkPosBuilder)(font,None); q.marks=m; setattr(q,'bases' if k=='MarkBasePos' else 'baseMarks',b); made.append((k,q.build(),len(m),len(b)))
    q=MarkBasePosBuilder(font,None); neum=[B.cm[c] for c in range(0x1CF50,0x1CFC4) if c in B.cm and B.box.get(B.cm[c])]; q.bases={n:{} for n in neum}
    for c in range(0x1CF42,0x1CF47):
        n=B.cm.get(c)
        if not n or not B.box.get(n): continue
        x0,y0,x1,y1=B.box[n]; mx,my=(x0+x1)/2,(y0+y1)/2; q.marks[n]=('p%X'%c,OB.buildAnchor(round(mx),round(my)))
        for b in neum: a0,b0,a1,b1=B.box[b]; q.bases[b]['p%X'%c]=OB.buildAnchor(round((a0+a1)/2+(mx-305)*max(1,(a1-a0)/514)),round((b0+b1)/2+(my-252)*max(1,(b1-b0)/514)))
    made.append(('priznak',q.build(),len(q.marks),len(q.bases)))
    for k,l,*_ in made: join(font,'mkmk' if k=='MarkMarkPos' else 'mark',l,'GPOS')
    print('   Znamenny:',[(k,m,b) for k,_,m,b in made])
