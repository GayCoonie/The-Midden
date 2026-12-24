"""bb.py - black-box helpers: ask a font what it does with a string, and put rules of our own on the same set of glyphs"""
import sys,io,math; sys.path.insert(0,'/home/claude/w/code')
import uharfbuzz as hb
from fontTools.ttLib import TTFont,newTable
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
O='/home/claude/w/out/'
class Shaper:
    def __init__(s,data,order=None):
        s.f=hb.Font(hb.Face(hb.Blob(data))); s.k=1000/s.f.face.upem; s.o=order
    def __call__(s,t,feat=None,script=None,rtl=None,lang=None):
        b=hb.Buffer(); b.cluster_level=hb.BufferClusterLevel.MONOTONE_CHARACTERS; b.add_str(t)
        if script: b.script=script
        if lang: b.language=lang
        if rtl is not None: b.direction='rtl' if rtl else 'ltr'
        b.guess_segment_properties(); hb.shape(s.f,b,feat or {}); return [(i.codepoint,i.cluster,round(p.x_advance*s.k),round(p.x_offset*s.k),round(p.y_offset*s.k)) for i,p in zip(b.glyph_infos,b.glyph_positions)]
    def ids(s,t,feat=None,**k): return tuple(g[0] for g in s(t,feat,**k))
def source(name):
    p=O+f'sub/{name}.ttf'; d=open(p,'rb').read(); t=TTFont(p); s=Shaper(d,t.getGlyphOrder())
    if name=='liv':      # this font keeps two sets of Devanagari letters and changes from one to the other so late that a shaper misjudges some of them, and ट्र comes apart. In this copy every letter starts as the glyph that it is when it stands alone
        cm=t.getBestCmap(); new={}
        for c in[*range(0x900,0x951),*range(0x955,0x964),*range(0x970,0x980)]:
            r=[g for g in s.ids(chr(c)) if g!=t.getGlyphID(cm[0x25cc])] if c in cm else ()
            if len(r)==1 and r[0]!=t.getGlyphID(cm[c]): new[c]=s.o[r[0]]
        for q in t['cmap'].tables:
            if q.isUnicode() and q.format!=14: q.cmap.update({c:g for c,g in new.items() if c in q.cmap})
        s=Shaper(data(t),s.o); s.first=new      # the fonts of our own have to start with the same glyphs
    return s,t
def bare(t):
    """the font without any layout table"""
    if not hasattr(t,'plain_'):      # packing all the outlines takes seconds, so it is done once
        b=io.BytesIO(); t.save(b); b.seek(0); n=TTFont(b)
        for x in('GSUB','GPOS','GDEF'):
            if x in n: del n[x]
        t.names_=n.getGlyphOrder(); n['post'].formatType=3.0; t.plain_=data(n)      # the names stay here, a shaper has no use for them
    n=TTFont(io.BytesIO(t.plain_)); n.setGlyphOrder(list(t.names_)); return n
def data(t): b=io.BytesIO(); t.save(b); return b.getvalue()
from collections import defaultdict; from itertools import product
from fontTools.otlLib import builder as OB
from fontTools.ttLib.tables import otTables as ot
def logged(f):
    def g(s,*a,**k): i=f(s,*a,**k); s.log.append((f.__name__,a,k,i)); return i
    return g
class Layout:
    """GSUB and GPOS put together from plain Python data. Lookups run in the order they are added; every one goes through an extension record, so size is no worry."""
    def __init__(s,font): s.f=font; s.gm=font.getReverseGlyphMap(); s.L={'GSUB':[],'GPOS':[]}; s.F={'GSUB':[],'GPOS':[]}; s.sets=[]; s.log=[]      # log: the calls, so that the same rules can be written into another font
    def add(s,tag,subs,flag=0,markset=None,feats=(),scripts=()):
        """subs: subtables; feats: feature tags it belongs to; scripts: script tags. returns the lookup's number"""
        typ=subs[0].__class__.LookupType; et={'GSUB':7,'GPOS':9}[tag]; l=ot.Lookup(); l.LookupType=et; l.LookupFlag=flag; l.SubTable=[]
        for x in subs: e=ot.lookupTypes[tag][et](); e.Format=1; e.ExtSubTable=x; l.SubTable.append(e)
        if markset is not None:
            k=tuple(sorted(markset))
            if k not in s.sets: s.sets.append(k)
            l.LookupFlag|=16; l.MarkFilteringSet=s.sets.index(k)
        l.SubTableCount=len(l.SubTable); s.L[tag].append(l); i=len(s.L[tag])-1
        for t in feats:
            for c in scripts: s.F[tag].append((c,t,i))
        return i
    @logged
    def liga(s,m,**k):
        """{(glyph,glyph..): glyph}; longer ones win"""
        K=sorted(m,key=lambda q:(s.gm[q[0]],-len(q))); out=[]; cur={}; n=0; last=None
        for q in K:
            if n>2500 and q[0]!=last: out.append(cur); cur={}; n=0
            cur[q]=m[q]; n+=1; last=q[0]
        out.append(cur); return s.add('GSUB',[OB.buildLigatureSubstSubtable(c) for c in out if c],**k)
    @logged
    def single(s,m,**k): return s.add('GSUB',[OB.buildSingleSubstSubtable(m)],**k)
    @logged
    def multiple(s,m,**k): return s.add('GSUB',[OB.buildMultipleSubstSubtable(m)],**k)
    @logged
    def chain(s,rules,**k):
        """rules: [(before, input, after, {position: lookup})]; each a list of glyph sets; before in reading order"""
        out=[]
        for b,i,a,do in rules:
            x=ot.ChainContextSubst(); x.Format=3; cov=lambda g: OB.buildCoverage(set(g),s.gm)
            x.BacktrackCoverage=[cov(g) for g in reversed(b)]; x.InputCoverage=[cov(g) for g in i]; x.LookAheadCoverage=[cov(g) for g in a]; x.BacktrackGlyphCount=len(b); x.InputGlyphCount=len(i); x.LookAheadGlyphCount=len(a); x.SubstLookupRecord=[]
            for p,l in sorted(do.items()): r=ot.SubstLookupRecord(); r.SequenceIndex=p; r.LookupListIndex=l; x.SubstLookupRecord.append(r)
            x.SubstCount=len(x.SubstLookupRecord); out.append(x)
        return s.add('GSUB',out,**k)
    @logged
    def push(s,rules,**k):
        """rules: [(before, marks, behind, (x,y))]: a mark with these neighbours moves by that much; each neighbour is a set of glyphs, in reading order; the first rule that fits wins"""
        from fontTools.ttLib.tables.otBase import ValueRecord
        # the distances. A mark's first one goes into the first table, its second into the second, and so on. The whole font shares these tables
        pool=s.__dict__.setdefault('dist',[]); at={}; grown=set()
        for b,m,a,d in rules:
            if d==(0,0): continue
            i=next((i for i,(q,_) in enumerate(pool) if all(q.get(g,d)==d for g in m)),None)
            if i is None: i=len(pool); pool.append([{},None])
            if not m<=pool[i][0].keys(): pool[i][0].update(dict.fromkeys(m,d)); grown.add(i)
            at[frozenset(m),d]=i
        for i in sorted(grown):
            v={}
            for g,(x,y) in pool[i][0].items(): v[g]=r=ValueRecord(); r.XPlacement=x; r.YPlacement=y
            n=s.add('GPOS',OB.buildSinglePos(v,s.gm))
            if pool[i][1] is None: pool[i][1]=n
            else: new=s.L['GPOS'].pop(); old=s.L['GPOS'][pool[i][1]]; old.SubTable=new.SubTable; old.SubTableCount=new.SubTableCount
        def rec(m,d):
            if d==(0,0): return []
            r=ot.PosLookupRecord(); r.SequenceIndex=0; r.LookupListIndex=pool[at[frozenset(m),d]][1]; return [r]
        # rules for marks that never meet can stand in any order, so rules for the same marks come together
        home={}
        for _,m,_,_ in rules:
            h={home[g] for g in m if g in home}; z=min(h) if h else len(home)
            if len(h)>1: home={g:z if c in h else c for g,c in home.items()}
            home.update(dict.fromkeys(m,z))
        rules=sorted(rules,key=lambda r:home[next(iter(r[1]))]); cov=lambda g: OB.buildCoverage(set(g),s.gm)
        def kinds(sets):
            """glyphs that no set tells apart are one class -> {glyph: class}, {set: its classes}"""
            by=defaultdict(list); [by[g].append(i) for i,q in enumerate(sets) for g in q]; n={}; c={g:n.setdefault(tuple(v),len(n)+1) for g,v in sorted(by.items())}; return c,{q:sorted({c[g] for g in q}) for q in sets}
        def tables(R):
            """one table of classes for all these rules, or two halves when that would grow too big, or a table of its own for a single rule"""
            if len(R)>1:
                B,I,A=[kinds(list(dict.fromkeys(frozenset(x) for r in R for x in f(r)))) for f in (lambda r:r[0],lambda r:[r[1]],lambda r:r[2])]; z=[(len(b)+len(a),math.prod(len(B[1][frozenset(x)]) for x in b)*math.prod(len(A[1][frozenset(x)]) for x in a)*len(I[1][frozenset(m)])) for b,m,a,_ in R]
                if sum(q*(14+2*c) for c,q in z)>max(1500,150*len(R)) or len(R)>400: h=len(R)//2; return tables(R[:h])+tables(R[h:])
                x=ot.ChainContextPos(); x.Format=2; x.Coverage=cov({g for r in R for g in r[1]}); sets=defaultdict(list)
                for nm,q in(('BacktrackClassDef',B),('InputClassDef',I),('LookAheadClassDef',A)): c=ot.ClassDef(); c.classDefs=dict(q[0]); setattr(x,nm,c)
                for b,m,a,d in R:
                    for i in I[1][frozenset(m)]:
                        for kb in product(*[B[1][frozenset(q)] for q in reversed(b)]):
                            for ka in product(*[A[1][frozenset(q)] for q in a]): r=ot.ChainPosClassRule(); r.Backtrack=list(kb); r.Input=[]; r.LookAhead=list(ka); r.BacktrackGlyphCount=len(kb); r.InputGlyphCount=1; r.LookAheadGlyphCount=len(ka); r.PosLookupRecord=rec(m,d); r.PosCount=len(r.PosLookupRecord); sets[i].append(r)
                x.ChainPosClassSet=[None]*(max(sets)+1); x.ChainPosClassSetCount=len(x.ChainPosClassSet)
                for i,q in sets.items(): c=ot.ChainPosClassSet(); c.ChainPosClassRule=q; c.ChainPosClassRuleCount=len(q); x.ChainPosClassSet[i]=c
                return [x]
            b,m,a,d=R[0]; x=ot.ChainContextPos(); x.Format=3; x.BacktrackCoverage=[cov(g) for g in reversed(b)]; x.InputCoverage=[cov(m)]; x.LookAheadCoverage=[cov(g) for g in a]; x.BacktrackGlyphCount=len(b); x.InputGlyphCount=1; x.LookAheadGlyphCount=len(a); x.PosLookupRecord=rec(m,d); x.PosCount=len(x.PosLookupRecord); return [x]
        out=tables(rules)
        return s.add('GPOS',out,**k)
    @logged
    def markbase(s,marks,bases,mk=False,**k):
        """marks {glyph:(class,(x,y))}, bases {glyph:{class:(x,y)}}"""
        A=lambda p: OB.buildAnchor(round(p[0]),round(p[1])); cl=sorted({c for c,_ in marks.values()}); ix={c:i for i,c in enumerate(cl)}; M={g:(ix[c],A(p)) for g,(c,p) in marks.items()}; B={g:{ix[c]:A(p) for c,p in d.items() if c in ix} for g,d in bases.items()}; B={g:d for g,d in B.items() if d}
        if not M or not B: return None
        x=OB.buildMarkBasePosSubtable(M,B,s.gm)
        if mk:
            y=ot.MarkMarkPos(); y.Format=1; y.ClassCount=x.ClassCount; y.Mark1Coverage=x.MarkCoverage; y.Mark1Array=x.MarkArray; y.Mark2Coverage=x.BaseCoverage; z=y.Mark2Array=ot.Mark2Array(); z.Mark2Record=[]; z.Mark2Count=x.BaseArray.BaseCount
            for r in x.BaseArray.BaseRecord: q=ot.Mark2Record(); q.Mark2Anchor=r.BaseAnchor; z.Mark2Record.append(q)
            x=y
        return s.add('GPOS',[x],**k)
    @logged
    def room(s,m,**k):
        """{glyph: (how far it moves, room it takes)} for signs that a shaper squeezes to nothing because they count as marks"""
        from fontTools.ttLib.tables.otBase import ValueRecord
        d={}
        for g,(x,w) in m.items(): v=ValueRecord(); v.XPlacement=x; v.XAdvance=w; d[g]=v
        return s.add('GPOS',OB.buildSinglePos(d,s.gm),**k)
    def finish(s,classes):
        """classes: {glyph: 1 base, 2 ligature, 3 mark}"""
        for tag in('GSUB','GPOS'):
            if not s.L[tag]: continue
            t=getattr(ot,tag)(); t.Version=0x00010000; t.LookupList=ot.LookupList(); t.LookupList.Lookup=s.L[tag]; t.LookupList.LookupCount=len(s.L[tag]); by={}
            for c,f,i in s.F[tag]: by.setdefault(c,{}).setdefault(f,[]).append(i)
            fl=[]; key={}; t.ScriptList=ot.ScriptList(); t.ScriptList.ScriptRecord=[]
            for f,ls in sorted({(f,tuple(sorted(set(ls)))) for d in by.values() for f,ls in d.items()}):
                r=ot.FeatureRecord(); r.FeatureTag=f; r.Feature=ot.Feature(); r.Feature.FeatureParams=None; r.Feature.LookupListIndex=list(ls); r.Feature.LookupCount=len(ls); key[f,ls]=len(fl); fl.append(r)
            for c in sorted(by):
                r=ot.ScriptRecord(); r.ScriptTag=c; r.Script=ot.Script(); d=r.Script.DefaultLangSys=ot.DefaultLangSys(); d.ReqFeatureIndex=0xffff; d.LookupOrder=None; d.FeatureIndex=sorted(key[f,tuple(sorted(set(l)))] for f,l in by[c].items()); d.FeatureCount=len(d.FeatureIndex); r.Script.LangSysRecord=[]; r.Script.LangSysCount=0; t.ScriptList.ScriptRecord.append(r)
            t.ScriptList.ScriptCount=len(by); t.FeatureList=ot.FeatureList(); t.FeatureList.FeatureRecord=fl; t.FeatureList.FeatureCount=len(fl); q=newTable(tag); q.table=t; s.f[tag]=q
        g=newTable('GDEF'); g.table=ot.GDEF(); g.table.Version=0x00010002 if s.sets else 0x00010000; c=ot.GlyphClassDef(); c.classDefs=dict(classes); g.table.GlyphClassDef=c; g.table.AttachList=g.table.LigCaretList=g.table.MarkAttachClassDef=None; g.table.MarkGlyphSetsDef=OB.buildMarkGlyphSetsDef([set(x) for x in s.sets],s.gm) if s.sets else None; s.f['GDEF']=g
def same(a,b,tol=3):
    g=[x[0] for x in a]==[x[0] for x in b]; return g,g and all(abs(p-q)<=tol for x,y in zip(a,b) for p,q in zip(x[2:],y[2:]))
