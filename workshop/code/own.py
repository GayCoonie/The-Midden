"""own.py - shaping rules, mark places and letter widths of our own for the scripts whose shapes were traced from open script fonts.
The rules lie in rules/sol, one file for each script. auto.py and place.py wrote them: they gave texts to the source font, looked at the glyphs and places that came out, and fitted rules to that.
No table of a source font is read here. The widths come from the ink of this font."""
import pickle,os,sys,json,time
from collections import defaultdict,Counter
import numpy as np
from fontTools import unicodedata as UD
from fontTools.ttLib import TTFont,newTable
from fontTools.ttLib.tables import otTables as ot
from ucd import *
from spacing import sets
RULES='/home/claude/w/rules/'; SOL=os.environ.get('SOL',RULES+'sol/'); O='/home/claude/w/out/'
if RULES not in sys.path: sys.path.append(RULES)
import book,fixrules,rooms; fixrules.install()      # repairs to the stored rules, made when they are read
HEAD={'Deva','Beng','Gong','Guru','Modi','Sylo','Tirh','Gukh','Newa','Ogam'}      # letters hang from one line, or stand on it
JOINED={'Arab','Syrc','Mong','Nkoo','Phag','Mand','Mani','Phlp','Adlm','Rohg','Sogd','Chrs','Ougr'}|HEAD
def scr(c): return UD.script(chr(c))
class Part:
    """one source of shapes: which of its glyphs are needed, what they are called here, and the rules that use them"""
    def __init__(s,i,name,cps):
        s.i=i; s.name=name; t=TTFont(O+f'sub/{name}.ttf',lazy=True); s.order=t.getGlyphOrder(); s.cm=dict(t.getBestCmap()); s.k=1000/t['head'].unitsPerEm; s.cps=set(cps); s.sol={}; by=defaultdict(set)
        for c in cps: by[scr(c)].add(c)
        s.chars={}; s.script=dict(); need=[]
        for sc in sorted(by):
            p=SOL+f'{name}_{sc}.json'
            if os.path.exists(p): s.sol[sc]=book.load(p)
        for c in sorted(cps): s.chars[c]=s.cm[c]
        for sc,d in s.sol.items():
            for c,g in d['CM'].items():
                if c in s.chars: s.chars[c]=g
            for c in d.get('extra',()):
                if c in s.cm: s.chars.setdefault(c,d['CM'].get(c,s.cm[c]))
        seen={}
        def want(g,sc):
            if g not in seen: seen[g]=sc
        for c,g in s.chars.items(): want(g,scr(c))
        for sc,d in s.sol.items():
            for f,k,m in d['seeds']:
                for x,y in m.items(): [want(z,sc) for z in (y if k=='m' else (y,))]
            for m,a,k,_ in d.get('calls',()):      # rules kept as calls: what they can put out
                if m in('single','liga'): [want(y,sc) for y in a[0].values()]
                elif m=='multiple': [want(z,sc) for y in a[0].values() for z in y if s.cm.get(0x25cc)!=z]
            for L in d['layers']:
                for r in (L[0] if isinstance(L,tuple) else L):
                    for g in sorted(r.glyphs()): want(g,sc)
            p=RULES+f'var/{name}_{sc}.json'; d['var']=book.load(p) if os.path.exists(p) else dict(langs={},opt={})      # language forms and optional sets, by variants.py
            for m in [*d['var']['langs'].values(),*d['var']['opt'].values()]:
                for x,y in sorted(m.items()):
                    if x in seen: want(y,sc); x in d['marks'] and d['marks'].add(y)
        s.vs=selected(s,name)
        for (b,_),g in s.vs.items(): want(g,scr(b))
        s.wide={g:e for d in s.sol.values() for g,e in d.get('wide',{}).items()}
        s.seen=seen; s.marks=set().union(*[d['marks'] for d in s.sol.values()]) if s.sol else set(); s.subs=set().union(*[d.get('subs',set()) for d in s.sol.values()]) if s.sol else set()      # subs: lower forms with a width of their own, which the rules treat like marks
def side(v,lo=-40,hi=2): return 'join' if lo<=v<=hi else 'out' if v<lo else 'free'
def widths(st,part,box,seenw):
    """box: {glyph: (x0,x1) of our ink}; seenw: {glyph: (cell, ink from, ink to)} as texts in the source look -> {glyph: (width, shift)}"""
    out={}; how=Counter(); by=defaultdict(list); part.room={}
    for g,sc in part.seen.items():
        if g in part.marks or g not in box or g not in seenw: continue
        by[sc].append(g)
    for sc,G in by.items():
        if sc=='Sgnw':      # signs that are set below each other: every one stands in the middle of a square
            for g in G: x0,x1=box[g]; a=max(1000,x1-x0+40); out[g]=(a,round(a/2-(x0+x1)/2)); how['middle']+=1
            continue
        J=sc in JOINED; L={g:side(seenw[g][1]) if J else ('out' if seenw[g][1]<-15 else 'free') for g in G}; R={g:side(seenw[g][0]-seenw[g][2]) if J else ('out' if seenw[g][0]-seenw[g][2]<-15 else 'free') for g in G}
        med=lambda v,d: float(np.median(v)) if len(v) else d
        jl=med([box[g][0] for g in G if L[g]=='join'],0); jr=med([seenw[g][0]-box[g][1] for g in G if R[g]=='join'],0)      # how far our round pen reaches over the edge where strokes join: one number for the script
        m=round(np.clip(med([box[g][0] for g in G if L[g]=='free']+[seenw[g][0]-box[g][1] for g in G if R[g]=='free'],50),12,90))      # one margin for the whole script
        for g in G:      # a part that hangs over does so as far as it looks in a text, to the nearest ten units
            x0,x1=box[g]; w,a,b,e=seenw[g]
            left={'join':jl,'free':m,'out':10*round((x0+e)/10)}[L[g]]; dx=round(left-x0); right={'join':jr,'free':m,'out':10*round((w-x1-e)/10)}[R[g]]; out[g]=(max(0,round(x1+dx+right)),dx); how[L[g]]+=1; how[R[g]]+=1
        for g in part.seen:      # known to the rules, but in none of the texts: both sides free
            if part.seen[g]==sc and g in box and g not in seenw and g not in part.marks: x0,x1=box[g]; out[g]=(x1-x0+2*m,m-x0); how['unseen']+=1
        for g in part.wide:      # signs beside a letter that take their room from it in the source: a cell of their own
            if part.seen.get(g)==sc and g in box: x0,x1=box[g]; e=part.wide[g]; dx=round((10*round(e/10) if e<-15 else m)-x0); part.room[g]=(dx,round(x1+dx+m))
            if g in out: out[g]=(part.room[g][1],part.room[g][0])
        # figures of one script share a cell, where they do in the source
        dg=[c for c in part.chars if scr(c)==sc and CAT[c]=='Nd' and part.chars[c] in out]
        for k in {c-(c-min(dg))%10 for c in dg} if dg else ():
            q=[part.chars[c] for c in range(k,k+10) if c in part.chars and part.chars[c] in out and c in dg]
            if len(q)<10 or J and any(L[g]=='join' for g in q): continue
            ink=[box[g][1]-box[g][0] for g in q]; cell=max(ink)+2*m
            if max(Counter(seenw[g][0] for g in q if g in seenw).values(),default=0)<8: continue      # the source gives each figure a width of its own
            for g in q: x0,x1=box[g]; out[g]=(cell,round((cell-x1+x0)/2-x0))
    return out,how
def seen_widths(part):
    """cells as they look in a text: shape every character, and every glyph the rules know, once"""
    import uharfbuzz as hb
    p=O+f'own_seen_{part.name}.pkl'
    if os.path.exists(p): return pickle.load(open(p,'rb'))
    raise SystemExit('run seenw.py first: '+p)
def add(st,v,B,want,oub):
    """puts the glyphs into the font under construction. want: [(source, its characters)]"""
    parts=[]
    for i,(name,cps) in enumerate(want):
        P=Part(i,name,[c for c in cps if c not in B.cm]); sw=seen_widths(P); ids={g:k for k,g in enumerate(P.order)}; inv={ids[g]:g for g in P.seen}; art={}
        for k,g in oub(st,name):
            if k in inv: art[inv[k]]=g
        box={n:(int(g.x.min()),int(g.x.max())) for n,g in art.items() if len(g.x)}; W,how=rooms.widen(widths(st,P,box,sw),st,P,art,sw); tiles=sets({c:box[g] for c,g in P.chars.items() if g in box},40); W.update({P.chars[c]:w for c,w in tiles.items()}); P.nm={}; P.dx={}; rev=defaultdict(list)
        for c,g in P.chars.items(): rev[g].append(c)
        for c,g in list(P.chars.items())+list(P.cm.items()):      # what the rules look at and the font already has
            if c in B.cm: P.nm.setdefault(g,B.cm[c])
        n=0; lost=[]
        for g in P.seen:
            if g in P.nm: continue
            cs=rev.get(g,[]); nm='n%d.'%i+('u%04X'%cs[0] if cs else 'x%d'%n); n+=not cs; P.nm[g]=nm; a,dx=W.get(g,(0,0)); q=art.get(g); P.dx[g]=dx
            if g not in P.marks and g not in W and g in sw: a=sw[g][0] if g not in box else a
            if g in box and g not in sw and g not in P.marks: lost.append(g)
            B.add(nm,q if q is not None and len(q.x) else None,a,[c for c in cs if c not in B.cm],dx)
        for c,g in P.chars.items():
            if c not in B.cm: B.cm[c]=P.nm[g]
        if lost: print('   in no text of seenw.py:',name,len(lost),lost[:8],flush=True)
        P.art=box; parts.append(P); print('   part',name,'glyphs',len(P.seen),'of',len(P.order),'chars',len(P.chars),'marks',len(P.marks),'sides',dict(how),flush=True)
    return parts
def replay(L,calls,f,tag,shift):
    """writes logged Layout calls again, with the names of this font"""
    at={}; many=lambda s: [x for x in map(f,s) if x]; sx=lambda g: shift.get(g,0)
    for m,a,k,i in calls:
        k={**k}; 
        if 'scripts' in k: k['scripts']=tag
        if k.get('markset') is not None: k['markset']=set(many(k['markset']))
        if m=='single': a=({f(x):f(y) for x,y in a[0].items() if f(x) and f(y)},)
        elif m=='liga': a=({tuple(map(f,x)):f(y) for x,y in a[0].items() if f(y) and all(map(f,x))},)
        elif m=='multiple': a=({f(x):list(map(f,y)) for x,y in a[0].items() if f(x) and all(map(f,y))},)
        elif m=='chain': a=([(b,q,z,do) for b,q,z,do in (([many(s) for s in b],[many(s) for s in q],[many(s) for s in z],{p:at[l] for p,l in do.items()}) for b,q,z,do in a[0]) if all(b) and all(q) and all(z)],)
        elif m=='markbase': up=k.get('mk'); a=({f(x):(c,p) for x,(c,p) in a[0].items() if f(x)},{f(x):{c:(p[0]+(0 if up else sx(f(x))),p[1]) for c,p in q.items()} for x,q in a[1].items() if f(x)})
        at[i]=getattr(L,m)(*a,**k)
tables=lambda l: len(l.SubTable)
def lay(font,B,parts):
    """writes GSUB, GPOS and GDEF records for all parts"""
    from bb import Layout; import learn,place; learn.TIGHT=learn.SHARE=True; learn.LIM=600      # few tables: a font has room for some thousands
    L=Layout(font); cls={}; circ=B.cm.get(0x25cc); tags=[]
    for P in parts:
        nm=P.nm; f=lambda g: nm.get(g)
        for g in P.seen:
            if g in P.marks or g in P.subs: cls[nm[g]]=3
            else: cls.setdefault(nm[g],1)
        for d in P.sol.values():      # vowel harmony looks past the consonants: they are the only glyphs of class 1 there
            if d.get('cons'):
                for g in P.seen:
                    if P.seen[g]=='Mong' and cls.get(nm[g])==1 and g not in d['cons']: cls[nm[g]]=2
        for sc,d in P.sol.items():
            tag=tuple(d['tag']); tags+=tag; n0=len(L.L['GSUB']); t0=time.time()
            for F,k,m in d['seeds']:
                if hasattr(m,'write'):      # pairs that are left alone behind some glyphs
                    q=m.rename(f); q and q.write(L,feats=(F,),scripts=tag); continue
                if k=='m':
                    q={f(a):[f(x) for x in b] for a,b in m.items() if f(a) and all(f(x) for x in b)}
                    if q: L.multiple(q,feats=(F,),scripts=tag)
                    continue
                if k=='s': q={f(a):f(b) for a,b in m.items()}
                else: q={tuple(f(x) for x in a):f(b) for a,b in m.items()}
                q={a:b for a,b in q.items() if b and a and (k=='s' or None not in a)}
                if q: (L.single if k=='s' else L.liga)(q,feats=(F,),scripts=tag)
            for R in d['layers']:
                R,keep,flag=(*R,0)[:3] if isinstance(R,tuple) else (R,None,0); q=type(R)(x for x in (r.rename(f) for r in R) if x)
                if q: learn.put(L,q,d['late'],tag,flag=flag,keep=None if keep is None else frozenset(f(g) for g in keep if f(g)))
            for F,m in sorted(d['var']['opt'].items()):
                q={f(a):f(b) for a,b in m.items() if f(a) and f(b)}
                if q: L.single(q,feats=(F,),scripts=tag)
            for l,m in sorted(d['var']['langs'].items()):
                q={f(a):f(b) for a,b in m.items() if f(a) and f(b)}
                if q: i=L.single(q); L.langs=getattr(L,'langs',[])+[(c,l,d['late'],i) for c in tag]
            if d.get('calls'): replay(L,d['calls'],f,tag,{nm[g]:P.dx.get(g,0) for g in P.seen})
            if len(L.L['GSUB'])==n0: g=next(iter(nm.values())); L.single({g:g},feats=(d['late'],),scripts=tag)
            if d.get('place'):
                pl=d['place']; q=dict(filter=pl.get('filter'),abvm=pl.get('abvm')); q['own']={f(m):v for m,v in pl['own'].items() if f(m)}; q['own2']={f(m):v for m,v in pl['own2'].items() if f(m)}; q['K']=[{f(b):p for b,p in k.items() if f(b)} for k in pl['K']]; q['K2']=[{f(b):p for b,p in k.items() if f(b)} for k in pl['K2']]; q['sides']=[({f(m):v for m,v in o.items() if f(m)},[{f(b):p for b,p in k.items() if f(b)} for k in K],[f(m) for m in only if f(m)]) for o,K,only in pl.get('sides',())]
                for m in [*d['var']['langs'].values(),*d['var']['opt'].values()]:      # a letter in another form carries its marks where the usual form does
                    for x,y in m.items():
                        if f(x) and f(y):
                            for k in q['K']+q['K2']+[k for _,K,_ in q['sides'] for k in K]:
                                if f(x) in k: k.setdefault(f(y),k[f(x)])
                            for k in[q['own'],q['own2']]+[o for o,_,_ in q['sides']]:
                                if f(x) in k: k.setdefault(f(y),k[f(x)])
                            for _,_,only in q['sides']:
                                if f(x) in only: only.append(f(y))
                shift={nm[g]:P.dx.get(g,0) for g in P.seen}
                if circ and P.cm.get(0x25cc) and nm.get(P.cm[0x25cc])==circ and P.cm[0x25cc] not in P.dx: x=TTFont(O+f'sub/{P.name}.ttf',lazy=True)['glyf'][P.cm[0x25cc]]; b=B.box[circ]; shift[circ]=round((b[0]+b[2])/2-(x.xMin+x.xMax)/2*P.k)      # the dotted circle comes from another part: line up the middles
                q['wide']={nm[g]:v for g,v in P.room.items() if g in P.marks and g in d.get('wide',()) and f(g)}; q['own']={g:v for g,v in q['own'].items() if g not in q['wide']}
                alt=[(f(x),f(y)) for m in [*d['var']['langs'].values(),*d['var']['opt'].values()] for x,y in m.items() if f(x) and f(y)]; ren=lambda Z: (lambda k: k|{y for x,y in alt if x in k})({'|' if g=='|' else f(g) for g in Z}-{None})
                q['nudge']=[[([ren(z) for z in b],[ren(z) for z in o],ren(m),[ren(z) for z in a],v) for b,o,m,a,v in r] for r in pl.get('nudge',())]; q['nudge']=[[x for x in r if x[2]] for r in q['nudge']]      # pushes by the neighbours, from nudge.py
                S=type('S',(),{})(); S.place=q; S.late=d['late']; S.sc=d['sc']; place.put(S,L,tag,shift)
            print('    rules of',P.name,sc,len(L.L['GSUB'])-n0,'lookups',sum(tables(l) for l in L.L['GSUB'][n0:]),'tables',round(time.time()-t0,1),flush=True)
    return L,cls
def merge(font,L,cls):
    """adds the lookups after those that the font already has"""
    if 'GDEF' not in font: t=newTable('GDEF'); t.table=ot.GDEF(); t.table.Version=0x00010000; t.table.GlyphClassDef=ot.GlyphClassDef(); t.table.GlyphClassDef.classDefs={}; t.table.AttachList=t.table.LigCaretList=t.table.MarkAttachClassDef=None; font['GDEF']=t
    gd=font['GDEF'].table; gd.GlyphClassDef=gd.GlyphClassDef or ot.GlyphClassDef(); gd.GlyphClassDef.classDefs=getattr(gd.GlyphClassDef,'classDefs',None) or {}; gd.GlyphClassDef.classDefs.update(cls)
    old=[c.glyphs for c in gd.MarkGlyphSetsDef.Coverage] if getattr(gd,'MarkGlyphSetsDef',None) else []; m0=len(old)
    if L.sets:
        from fontTools.otlLib import builder as OB
        gd.Version=0x00010002; gd.MarkGlyphSetsDef=ot.MarkGlyphSetsDef(); gd.MarkGlyphSetsDef.MarkSetTableFormat=1; gm=font.getReverseGlyphMap(); gd.MarkGlyphSetsDef.Coverage=[OB.buildCoverage(set(x),gm) for x in old+list(L.sets)]; gd.MarkGlyphSetsDef.MarkSetCount=len(gd.MarkGlyphSetsDef.Coverage)
    for tag in('GSUB','GPOS'):
        if not L.L[tag]: continue
        if tag not in font:
            q=newTable(tag); q.table=getattr(ot,tag)(); q.table.Version=0x00010000; q.table.ScriptList=ot.ScriptList(); r=ot.ScriptRecord(); r.ScriptTag='DFLT'; r.Script=ot.Script(); d=r.Script.DefaultLangSys=ot.DefaultLangSys(); d.ReqFeatureIndex=0xffff; d.FeatureIndex=[]; d.LookupOrder=None; r.Script.LangSysRecord=[]; q.table.ScriptList.ScriptRecord=[r]; q.table.FeatureList=ot.FeatureList(); q.table.FeatureList.FeatureRecord=[]; q.table.LookupList=ot.LookupList(); q.table.LookupList.Lookup=[]; font[tag]=q
        t=font[tag].table; n0=len(t.LookupList.Lookup)
        for l in L.L[tag]:
            if l.LookupFlag&16: l.MarkFilteringSet+=m0
            for x in l.SubTable:
                x=getattr(x,'ExtSubTable',x)
                for q in [*(getattr(x,'SubstLookupRecord',None) or ()),*(getattr(x,'PosLookupRecord',None) or ())]: q.LookupListIndex+=n0
                for s in getattr(x,'ChainSubClassSet',None) or getattr(x,'ChainPosClassSet',None) or ():
                    for r in ((getattr(s,'ChainSubClassRule',None) or getattr(s,'ChainPosClassRule',())) if s else ()):
                        for q in getattr(r,'SubstLookupRecord',None) or getattr(r,'PosLookupRecord',()): q.LookupListIndex+=n0
            t.LookupList.Lookup.append(l)
        t.LookupList.LookupCount=len(t.LookupList.Lookup); by=defaultdict(lambda:defaultdict(set)); have={r.ScriptTag for r in t.ScriptList.ScriptRecord}; key={}
        for c,f,i in L.F[tag]: by[c][f].add(i+n0)
        for c in sorted(by):
            if c in have:      # the font has rules for this script already: ours join them, in every language of the script
                r=next(r for r in t.ScriptList.ScriptRecord if r.ScriptTag==c); 
                for d in [r.Script.DefaultLangSys]+[x.LangSys for x in r.Script.LangSysRecord]:
                    if d is None: continue
                    for f,ls in sorted(by[c].items()):
                        now=[i for i in d.FeatureIndex if t.FeatureList.FeatureRecord[i].FeatureTag==f]; q=ot.FeatureRecord(); q.FeatureTag=f; q.Feature=ot.Feature(); q.Feature.FeatureParams=None
                        q.Feature.LookupListIndex=sorted(ls.union(*[t.FeatureList.FeatureRecord[i].Feature.LookupListIndex for i in now])); q.Feature.LookupCount=len(q.Feature.LookupListIndex)
                        d.FeatureIndex=[i for i in d.FeatureIndex if i not in now]+[len(t.FeatureList.FeatureRecord)]; d.FeatureCount=len(d.FeatureIndex); t.FeatureList.FeatureRecord.append(q)
                continue
            r=ot.ScriptRecord(); r.ScriptTag=c; r.Script=ot.Script(); d=r.Script.DefaultLangSys=ot.DefaultLangSys(); d.ReqFeatureIndex=0xffff; d.LookupOrder=None; d.FeatureIndex=[]; r.Script.LangSysRecord=[]; r.Script.LangSysCount=0
            for f,ls in sorted(by[c].items()):
                k=(f,tuple(sorted(ls)))
                if k not in key: q=ot.FeatureRecord(); q.FeatureTag=f; q.Feature=ot.Feature(); q.Feature.FeatureParams=None; q.Feature.LookupListIndex=list(k[1]); q.Feature.LookupCount=len(k[1]); key[k]=len(t.FeatureList.FeatureRecord); t.FeatureList.FeatureRecord.append(q)
                d.FeatureIndex.append(key[k])
            d.FeatureCount=len(d.FeatureIndex); t.ScriptList.ScriptRecord.append(r)
            for c_,l,F,i in sorted(getattr(L,'langs',())) if tag=='GSUB' else ():      # a language has everything that its script has, and one step more
                if c_!=c: continue
                x=ot.LangSysRecord(); x.LangSysTag=l; e=x.LangSys=ot.LangSys(); e.ReqFeatureIndex=0xffff; e.LookupOrder=None; now=[j for j in d.FeatureIndex if t.FeatureList.FeatureRecord[j].FeatureTag==F]
                q=ot.FeatureRecord(); q.FeatureTag=F; q.Feature=ot.Feature(); q.Feature.FeatureParams=None; q.Feature.LookupListIndex=sorted({i+n0}.union(*[t.FeatureList.FeatureRecord[j].Feature.LookupListIndex for j in now])); q.Feature.LookupCount=len(q.Feature.LookupListIndex)
                e.FeatureIndex=[j for j in d.FeatureIndex if j not in now]+[len(t.FeatureList.FeatureRecord)]; e.FeatureCount=len(e.FeatureIndex); t.FeatureList.FeatureRecord.append(q); r.Script.LangSysRecord.append(x); r.Script.LangSysCount=len(r.Script.LangSysRecord)
        t.ScriptList.ScriptRecord.sort(key=lambda r:r.ScriptTag); t.ScriptList.ScriptCount=len(t.ScriptList.ScriptRecord); t.FeatureList.FeatureCount=len(t.FeatureList.FeatureRecord)

def selected(P,name):
    """standardized pairs of a character and U+FE00 that the source draws differently from the character alone: {(character, selector): glyph}. Mongolian has its own selectors, and rules for them"""
    from bb import source; out={}
    if 0xfe00 not in P.cm: return out
    S,t=source(name)
    for l in open('/home/claude/w/data/StandardizedVariants.txt',encoding='utf8'):
        q=[int(x,16) for x in l.split('#')[0].split(';')[0].split()]
        if len(q)!=2 or q[1]!=0xfe00 or q[0] not in P.cps or q[0] not in P.cm: continue
        x=[g[0] for g in S(chr(q[0])+chr(q[1]))]; y=[g[0] for g in S(chr(q[0]))]
        if x and y and x[0]!=y[0]: out[q[0],q[1]]=P.order[x[0]]
    return out
def selectors(parts,B): return {k:Q.nm[g] for Q in parts for k,g in Q.vs.items() if g in Q.nm}
