"""what the overview pictures of version 2.000 showed, put right in the rules: accents on the letters of every script, notes and vowels that are
spelled in parts, room for the dot of Hebrew letters whose stem stands at the left edge"""
import copy
from fontTools.ttLib.tables import otTables as ot
from fontTools.otlLib import builder as OB
from assemble import joinfeature,mklookup
real=lambda t: getattr(t,'ExtSubTable',t)
def everywhere(f,n0):
    """v1.900's own places for accents (the first n0 lookups) also serve in a text of any other script: 'a' + accent + accent, a figure with an accent"""
    T=f['GPOS'].table; F=T.FeatureList.FeatureRecord; S=T.ScriptList.ScriptRecord; new=0
    dflt=next(s for s in S if s.ScriptTag=='DFLT').Script.DefaultLangSys
    for tag in('mark','mkmk'):
        own=sorted({l for i in dflt.FeatureIndex if F[i].FeatureTag==tag for l in F[i].Feature.LookupListIndex if l<n0}); done=set()
        for s in S:
            for d in [s.Script.DefaultLangSys]+[x.LangSys for x in s.Script.LangSysRecord]:
                if d is None: continue
                k=next((i for i in d.FeatureIndex if F[i].FeatureTag==tag),None)
                if k is None or k in done: continue
                done.add(k); L=F[k].Feature.LookupListIndex; add=[l for l in own if l not in L]
                if add: F[k].Feature.LookupListIndex=sorted(L+add); F[k].Feature.LookupCount=len(L)+len(add); new+=1
    return new
def spelled(f,B):
    """normalised text holds three vowels of Kirat Rai as two or three signs: they are drawn as the sign that they mean"""
    P={(0x16D67,0x16D67):0x16D68,(0x16D63,0x16D67):0x16D69,(0x16D63,0x16D67,0x16D67):0x16D6A}
    M={tuple(B.cm[c] for c in a):B.cm[b] for a,b in P.items() if b in B.cm and all(c in B.cm for c in a)}
    if M: joinfeature(f,'ccmp',mklookup([OB.buildLigatureSubstSubtable(M)],0,4),'GSUB')
    return len(M),len(P)
def place(f,script,base,mark):
    """where the rules put a mark on a letter: the last lookup that knows both decides, as in a text"""
    T=f['GPOS'].table; F=T.FeatureList.FeatureRecord; s=next(s for s in T.ScriptList.ScriptRecord if s.ScriptTag==script); at=None
    for l in sorted({l for i in s.Script.DefaultLangSys.FeatureIndex if F[i].FeatureTag in('mark','abvm','blwm','dist') for l in F[i].Feature.LookupListIndex}):
        for t in map(real,T.LookupList.Lookup[l].SubTable):
            if type(t).__name__!='MarkBasePos' or mark not in t.MarkCoverage.glyphs or base not in t.BaseCoverage.glyphs: continue
            r=t.MarkArray.MarkRecord[t.MarkCoverage.glyphs.index(mark)]; a=t.BaseArray.BaseRecord[t.BaseCoverage.glyphs.index(base)].BaseAnchor[r.Class]
            if a is not None: at=(a.XCoordinate-r.MarkAnchor.XCoordinate,a.YCoordinate-r.MarkAnchor.YCoordinate); break
    return at
def dagesh(f,B,room=16):
    """vav, zayin, yod and final nun have their dot at the left of the stem, where the next letter begins: they get as much more room as the dot needs"""
    out={}; dots=[B.cm[c] for c in(0x5bc,0x5c9) if c in B.cm]
    for c in range(0x5d0,0x5eb):
        b=B.cm.get(c); at=b and place(f,'hebr',b,dots[0])
        if at: d=round(room-at[0]-B.box[dots[0]][0]); d>0 and out.setdefault(b,d)
    gm=f.getReverseGlyphMap(); T=f['GPOS'].table; one=OB.SinglePosBuilder(f,None)
    for b,d in out.items(): one.add_pos(None,b,OB.buildValue({"XPlacement":d,"XAdvance":d}))
    l=one.build(); T.LookupList.Lookup.append(l); n=len(T.LookupList.Lookup)-1
    q=ot.ChainContextPos(); q.Format=3; q.BacktrackGlyphCount=0; q.BacktrackCoverage=[]; q.InputGlyphCount=1; q.InputCoverage=[OB.buildCoverage(set(out),gm)]; q.LookAheadGlyphCount=1; q.LookAheadCoverage=[OB.buildCoverage(set(dots),gm)]; r=ot.PosLookupRecord(); r.SequenceIndex=0; r.LookupListIndex=n; q.PosCount=1; q.PosLookupRecord=[r]
    joinfeature(f,'mark',mklookup([q],0,8),'GPOS'); return out
def sides(f,B,names):
    """does a sign of a script's own rules stand above or below its letters? The rules say it: where its middle comes to lie on the first letters that they know"""
    out={}; want=set(names)
    for l in f['GPOS'].table.LookupList.Lookup:
        for t in map(real,l.SubTable):
            if type(t).__name__!='MarkBasePos' or not want&set(t.MarkCoverage.glyphs): continue
            R=[(B.box.get(b),r.BaseAnchor) for b,r in list(zip(t.BaseCoverage.glyphs,t.BaseArray.BaseRecord))[:400]]
            for m,r in zip(t.MarkCoverage.glyphs,t.MarkArray.MarkRecord):
                if m not in want or m in out: continue
                b=B.box[m]; q=[a[r.Class].YCoordinate-r.MarkAnchor.YCoordinate+(b[1]+b[3])/2-(x[1]+x[3])/2 for x,a in R if x and a[r.Class]][:9]
                if q: q.sort(); out[m]=0 if q[len(q)//2]>120 else 1 if q[len(q)//2]<-120 else None
    return out
def stack(f,B,acc,letters,own=(),above=17,below=-26):
    """two and more accents on a letter that is new since v1.900: the second stands on the first. v1.900 has its own rule for its own letters, which stays as it is.
    own: signs of the scripts' own rules, such as the dots of Arabic letters. An accent also stands clear of them"""
    gm=f.getReverseGlyphMap(); T=f['GPOS'].table; k0=acc.ClassCount; have={n:r for n,r in zip(acc.MarkCoverage.glyphs,acc.MarkArray.MarkRecord)}; side=sides(f,B,[n for n in own if n not in have and B.box.get(n)]); R={}
    for n,r in have.items():
        if r.Class in(0,1) and B.box.get(n): R[n]=(r.Class,r.MarkAnchor.XCoordinate)
    tall=set(R)
    for n,k in side.items():
        if k is not None: R[n]=(k,round((B.box[n][0]+B.box[n][2])/2))
    q=ot.MarkMarkPos(); q.Format=1; q.ClassCount=k0; q.Mark1Coverage=copy.deepcopy(acc.MarkCoverage); q.Mark1Array=copy.deepcopy(acc.MarkArray); q.Mark2Coverage=OB.buildCoverage(set(R),gm); q.Mark2Array=ot.Mark2Array(); q.Mark2Array.Mark2Record=[]
    for n in q.Mark2Coverage.glyphs:
        k,x=R[n]; b=B.box[n]; z=ot.Mark2Record(); z.Mark2Anchor=[None]*k0; z.Mark2Anchor[k]=OB.buildAnchor(x,b[3]+above if k==0 else b[1]+below); q.Mark2Array.Mark2Record.append(z)
    q.Mark2Array.Mark2Count=len(q.Mark2Array.Mark2Record); T.LookupList.Lookup.append(mklookup([q],0,6)); k=len(T.LookupList.Lookup)-1
    A=OB.buildCoverage(set(have)|set(side),gm); under=OB.buildCoverage(set(R),gm); two=OB.buildCoverage(tall,gm); L=OB.buildCoverage(set(letters),gm); subs=[]
    for n in(1,2,3,4):
        c=ot.ChainContextPos(); c.Format=3; c.BacktrackCoverage=[under]+[A]*(n-1)+[L]; c.BacktrackGlyphCount=n+1; c.InputCoverage=[two]; c.InputGlyphCount=1; c.LookAheadCoverage=[]; c.LookAheadGlyphCount=0; r=ot.PosLookupRecord(); r.SequenceIndex=0; r.LookupListIndex=k; c.PosLookupRecord=[r]; c.PosCount=1; subs.append(c)
    joinfeature(f,'mkmk',mklookup(subs,0,8),'GPOS'); return len(tall),'signs of the scripts',len(side),{w:sum(v==i for v in side.values()) for i,w in((0,'above'),(1,'below'),(None,'beside'))}
