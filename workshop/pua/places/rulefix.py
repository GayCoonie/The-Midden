"""rulefix.py IN OUT - repairs to the writing rules of a finished font (main or Old). Run it after relay.py. It reads what placecheck.py found (tmp/pc/SCRIPT.json).
newa    the sign for i took the room of its whole arc, so that the head line had a gap before the letter
miao    a syllable with two vowel signs shows its tone by the place of both. Only the second one moved. Now both do, side by side, and a sign for breath between letter and vowel no longer pushes the vowel away
batak, siddham, a last ra: see there
words   what is still wrong becomes one glyph, put together from the parts at the places that the plain font shows (whole syllables: stacks of three letters, marks that got lost). Longer syllables that begin alike get their own, so that nothing is torn apart"""
import sys,os,json,pickle,collections,io,copy,statistics,time; A=sys.argv[1:]; sys.argv=['x']; sys.path[:0]=['/home/claude/par/blind/r4','/home/claude/par/blind','/home/claude/par/fam','/home/claude/w/code','/home/claude/par/draw']
import numpy as np, diag as D; from otpatch import Rules; from fontTools.ttLib import TTFont,newTable; from fontTools.ttLib.tables import otTables as OT; from fontTools.otlLib import builder as B; from fontTools import unicodedata as UD; from fontTools.ttLib.tables._g_l_y_f import Glyph,GlyphComponent
PC='/home/claude/par/tmp/pc/'; K=1.; O='/home/claude/par/out/'
SKIP_G=('Mong','Laoo','Gong','Plrd','Hebr'); SKIP_P=('Plrd','Diak','Thai','Khoj','Taml','Hebr')
# ---- tables
RU={}
def add(f,T,lookups): return RU[T].add(lookups)
def hang(f,T,sc,ix,want): return RU[T].hang(tags(sc),ix,want)
def tags(sc): return UD.ot_tags_from_script(sc)
# ---- the single repairs
def newa(f,fn):
    hm=f['hmtx'].metrics; d=json.load(open(PC+'Newa.json')); by=collections.defaultdict(list)
    for t,k,a,b,off in d['bad']:
        i=[v for v in b if v[0].startswith('I_dv')]
        if k=='P' and i and off: by[i[0][3]].append(off[0][1])
    for g,L in by.items():
        if len(L)>=2: w,l=hm[g]; m=round(statistics.median(L)); hm[g]=(w-m,l); print('   newa: the sign i',g,'is',m,'narrower now, from',len(L),'syllables')
def miao(f,fn):
    P=O+'sub/liv.ttf'; cm=f.getBestCmap(); C=[c for c in list(range(0x16f00,0x16f4b))+[0x16f50] if c in cm]; V=[c for c in range(0x16f54,0x16f88) if c in cm]; MOD=[c for c in(0x16f4f,0x16f51,0x16f52,0x16f53) if c in cm]; order=f.getReverseGlyphMap(); H=chr; hm=f['hmtx'].metrics; c0=0x16f16
    form={}; wide={}
    for t in(0x16f8f,0x16f90,0x16f91,0x16f92):
        for v in V:
            r,_=D.shape(fn,H(c0)+H(v)+H(t)); assert r[-1][0]!=cm[v],hex(v); form[t,v]=r[-1][0]; q,_=D.shape(P,H(c0)+H(v)+H(v)+H(t)); q=[x for x in q if x[0].startswith('u%X'%v)]; wide[t,v]=(q[1][1]-q[0][1])*K
    # the first vowel follows the second, from the end to the beginning
    sub=[]
    for t in(0x16f8f,0x16f90,0x16f91,0x16f92):
        m={g:form[t,v] for v in V for g in [cm[v]]+[form[q,v] for q in(0x16f8f,0x16f90,0x16f91,0x16f92) if q!=t]}; s=OT.ReverseChainSingleSubst(); s.Format=1; s.Coverage=B.buildCoverage(set(m),order); s.BacktrackCoverage=[]; s.BacktrackGlyphCount=0; s.LookAheadCoverage=[B.buildCoverage({form[t,v] for v in V},order)]; s.LookAheadGlyphCount=1; s.Substitute=[m[g] for g in s.Coverage.glyphs]; s.GlyphCount=len(s.Substitute); sub.append(s)
    L=OT.Lookup(); L.LookupType=8; L.LookupFlag=0; L.SubTable=sub; L.SubTableCount=len(sub); ix=add(f,'GSUB',[L]); print('   miao: rules in',hang(f,'GSUB','Plrd',ix,['pres','rlig','calt']),'places')
    # side by side: above and below the letter the two share its middle
    ink=lambda g:(f['glyf'][g].xMin,f['glyf'][g].xMax); pos=[]
    shift={}      # where the glyph lies in the font against the plain font's own place
    for (t,v),g in form.items(): n,dx,dy=D.name(fn.replace('fonts25','fonts'),g,'liv'); shift[t,v]=dx
    for t in(0x16f91,0x16f92):
        gl=[form[t,v] for v in V]; m1={form[t,v]:(0,B.buildAnchor(round(shift[t,v]),0)) for v in V}; m2={form[t,v]:{0:B.buildAnchor(round(shift[t,v]+wide[t,v]),0)} for v in V}
        s=OT.MarkMarkPos(); s.Format=1; s.Mark1Coverage=B.buildCoverage(m1,order); s.Mark2Coverage=B.buildCoverage(m2,order); s.ClassCount=1; s.Mark1Array=B.buildMarkArray(m1,order); a=OT.Mark2Array(); a.Mark2Record=[]
        for g in s.Mark2Coverage.glyphs: r=OT.Mark2Record(); r.Mark2Anchor=[m2[g][0]]; a.Mark2Record.append(r)
        a.Mark2Count=len(a.Mark2Record); s.Mark2Array=a; pos.append(s)
    M=OT.Lookup(); M.LookupType=6; M.LookupFlag=0; M.SubTable=pos; M.SubTableCount=len(pos)
    # and the first moves to the left by half the second. Widths in steps of 20
    step=collections.defaultdict(set)
    for t in(0x16f91,0x16f92):
        for v in V: step[round(wide[t,v]/2/20)*20].add(form[t,v])
    singles=[]; chain=[]; allv={form[t,v] for t in(0x16f91,0x16f92) for v in V}
    def single(gs,dx):
        s=OT.SinglePos(); s.Format=1; s.Coverage=B.buildCoverage(set(gs),order); s.ValueFormat=1; s.Value=B.buildValue({'XPlacement':int(dx)}); q=OT.Lookup(); q.LookupType=1; q.LookupFlag=0; q.SubTable=[s]; q.SubTableCount=1; singles.append(q); return len(singles)
    def context(back,inp,ahead,k):
        s=OT.ChainContextPos(); s.Format=3; s.BacktrackCoverage=[B.buildCoverage(set(x),order) for x in back]; s.BacktrackGlyphCount=len(back); s.InputCoverage=[B.buildCoverage(set(inp),order)]; s.InputGlyphCount=1; s.LookAheadCoverage=[B.buildCoverage(set(x),order) for x in ahead]; s.LookAheadGlyphCount=len(ahead); r=OT.PosLookupRecord(); r.SequenceIndex=0; r.LookupListIndex=k; s.PosLookupRecord=[r]; s.PosCount=1; return s
    c1=[context([],allv,[gs],(w,'w')) for w,gs in sorted(step.items())]; keys={w:single(allv,-w) for w in step}
    for s in c1: s.PosLookupRecord[0].LookupListIndex=('s',keys[s.PosLookupRecord[0].LookupListIndex[0]])
    # letter, sign for breath, vowel above or below: the vowel stands over the letter, not over the sign
    c2=[]; need=collections.defaultdict(lambda:collections.defaultdict(set)); test=[0x16f54,0x16f5d,0x16f61,0x16f77]
    for m in MOD:
        for t in(0x16f91,0x16f92):
            for c in C:
                d=[]
                for v in test:
                    a,_=D.shape(P,H(c)+H(m)+H(v)+H(t)); b,_=D.shape(fn,H(c)+H(m)+H(v)+H(t)); x=[q[1]*K for q in a if q[0].startswith('u%X'%v)]; y=[q[1] for q in b if q[0]==form[t,v]]; z=[q[1]*K for q in a if q[0].startswith('u%X'%c)]; w=[q[1] for q in b if q[0]==cm[c]]
                    if x and y and z and w: n=D.name(fn.replace('fonts25','fonts'),cm[c],'liv')[1]; d.append((x[0]-z[0])-(y[0]+shift[t,v]-w[0]-n))
                if d and abs(statistics.median(d))>25: need[m,t][round(statistics.median(d)/20)*20].add(cm[c])
    for (m,t),W in need.items():
        for w,gs in sorted(W.items()):
            k=single({form[t,v] for v in V},w); c2.append(context([[cm[m]],gs],{form[t,v] for v in V},[],('s',k)))
    chainL=[]
    for cs in(c1,c2):
        if cs: q=OT.Lookup(); q.LookupType=8; q.LookupFlag=0; q.SubTable=cs; q.SubTableCount=len(cs); chainL.append(q)
    allL=[M]+chainL+singles; base=1+len(chainL)
    for q in chainL:
        for s in q.SubTable: s.PosLookupRecord[0].LookupListIndex=base+s.PosLookupRecord[0].LookupListIndex[1]-1
    ix=add(f,'GPOS',allL); print('   miao: places in',hang(f,'GPOS','Plrd',ix[:base],['mkmk','mark','abvm']),'places;',len(step),'widths,',len(c2),'groups of letters with a sign for breath')
def chain(back,inp,ix,ahead=()):
    """one line of a rule: these glyphs, after those (and before those). ix None: leave them alone. ix may be a list [(place, rule), ...]"""
    s=OT.ChainContextSubst(); s.Format=3; s.BacktrackCoverage=[cov(c) for c in back]; s.BacktrackGlyphCount=len(back); s.InputCoverage=[cov(c) for c in inp]; s.InputGlyphCount=len(inp); s.LookAheadCoverage=[cov(c) for c in ahead]; s.LookAheadGlyphCount=len(ahead); s.SubstLookupRecord=[]
    for p,k in ([] if ix is None else ix if isinstance(ix,list) else [(0,ix)]): q=OT.SubstLookupRecord(); q.SequenceIndex=p; q.LookupListIndex=k; s.SubstLookupRecord.append(q)
    s.SubstCount=len(s.SubstLookupRecord); return s
def rule(kind,subs):
    L=OT.Lookup(); L.LookupType=kind; L.LookupFlag=0; L.SubTable=subs; L.SubTableCount=len(subs); return L
def single(m): q=OT.SingleSubst(); q.mapping=dict(m); return rule(1,[q])
def ligs(f,m): q=B.LigatureSubstBuilder(f,None); q.ligatures=dict(m); L=q.build(); L.LookupFlag=0; return L
def batak(f,fn):
    """a closed syllable is written letter, second letter, vowel, stroke: the vowel sign goes behind the letter that closes the syllable. The learned rules swallowed that letter in three of four cases. These say it for every letter"""
    H_=D.shaper(fn)[0]; cm=f.getBestCmap(); c=lambda *a:''.join(map(chr,a)); L=list(range(0x1bc0,0x1be6)); V=[v for v in range(0x1be7,0x1bf0)]; END=[cm[0x1bf2],cm[0x1bf3]]; NG=cm[0x1bf0]; T=cm[0x1be6]; U=cm[0x1bee]; g=lambda t:[x[0] for x in D.shape(fn,t)[0]]
    if not ORD: ORD.update({n:i for i,n in enumerate(D.shaper(fn)[2])})
    lig={}; simple={}
    for a in L:
        r=g(c(a,0x1bee))
        if len(r)==1: lig[cm[a],U]=r[0]
        elif r[1]!=U: simple[cm[a]]=r[1]
    assert len(set(simple.values()))==1 and len(lig)==18,(len(lig),simple)
    A=[cm[a] for a in L]; vs=[cm[v] for v in V]; R=RU['GSUB']; old=R.lookups(tags('Batk'),'pres'); n=R.drop(tags('Batk'),old)
    # numbers within this group: 0 swap with a closing letter, 1 the sign ng, 2 tompi before u, 3 letter with u, 4 the plain u, then the helpers
    help_=[]; 
    def h(m): help_.append(single(m)); return 4+len(help_)
    toC={a:h({v:a for v in vs}) for a in A}; toV={v:h({x:v for x in A+[T,NG]}) for v in vs}; toT=h({x:T for x in A+[U]}); toNG=h({v:NG for v in vs}); toS=h({U:next(iter(simple.values()))})
    k=OT.ChainContextSubst(); k.Format=2; k.Coverage=cov(set(vs)); cd=lambda m:(lambda q:(setattr(q,'classDefs',m),q)[1])(OT.ClassDef()); kl={v:i+1 for i,v in enumerate(vs)}; kl.update({a:i+10 for i,a in enumerate(A)}); kl[T]=48
    k.BacktrackClassDef=cd({}); k.InputClassDef=cd(kl); k.LookAheadClassDef=cd({e:1 for e in END}); k.ChainSubClassSet=[None]*49; k.ChainSubClassSetCount=49
    for v in vs:
        S=OT.ChainSubClassSet(); S.ChainSubClassRule=[]
        for a in A:
            for inp,act in(([kl[a],48],[(0,toC[a]),(1,toT),(2,toV[v])]),([kl[a]],[(0,toC[a]),(1,toV[v])])):
                q=OT.ChainSubClassRule(); q.Backtrack=[]; q.BacktrackGlyphCount=0; q.Input=inp; q.InputGlyphCount=len(inp)+1; q.LookAhead=[1]; q.LookAheadGlyphCount=1; q.SubstLookupRecord=[]
                for p,n_ in act: z=OT.SubstLookupRecord(); z.SequenceIndex=p; z.LookupListIndex=n_; q.SubstLookupRecord.append(z)
                q.SubstCount=len(act); S.ChainSubClassRule.append(q)
        S.ChainSubClassRuleCount=len(S.ChainSubClassRule); k.ChainSubClassSet[kl[v]]=S
    s0=[k]
    s1=[chain([],[{cm[v]},{NG}],[(0,toNG),(1,toV[cm[v]])]) for v in(0x1be7,0x1bea,0x1beb,0x1bec)]; s2=[chain([{k[0] for k in lig}],[{T},{U}],[(0,toV[U]),(1,toT)])]
    ix=R.add([rule(6,s0),rule(6,s1),rule(6,s2),ligs(f,lig),rule(6,[chain([set(simple)],[{U}],toS)])]+help_); print('   batak:',len(old),'learned rules out of',n,'places,',len(ix),'new ones in',R.hang(tags('Batk'),ix[:5],['pres']))
def siddham(f,fn):
    """the sign ai has a part before the letter and one above it. Taken apart before the signs are set in order: only the first part moves to the front"""
    cm=f.getBestCmap(); r=[x[0] for x in D.shape(fn,chr(0x1158e)+chr(0x115b9))[0]]; assert len(r)==3 and r[0]==cm[0x115b8] and r[1]==cm[0x1158e],r
    # after ra above the letter, the sign has a form of its own in one piece
    v=chr(0x115bf); C_=[chr(c) for c in range(0x1158e,0x115af)]; st=start(f,fn,'Sidd',[chr(0x1158e)+v+c for c in C_]); low={g for q in st.values() for g in q[1:]}; ra={cm[0x115a8]}
    q=OT.MultipleSubst(); q.mapping={cm[0x115b9]:[r[0],r[2]]}; R=RU['GSUB']; ix=R.add([rule(6,[chain([low]*n+[ra],[{cm[0x115b9]}],None) for n in(1,2,3)]+[chain([],[{cm[0x115b9]}],None,[{cm[0x115af]}]),chain([],[{cm[0x115b9]}],1)]),rule(2,[q])])[:1]; have=R.lookups(tags('Sidd'),'cjct'); print('   siddham: ai in',R.hang(tags('Sidd'),ix,['cjct']) if have else R.feature(tags('Sidd'),'cjct',ix),'places')
def marks(f,fn):
    """a letter that got a part back on its left stands further to the right in its glyph now. The marks over and under it move along"""
    mv=json.load(open('/home/claude/par/fam/moved_'+os.path.basename(fn)[:-4]+'.json')); by=collections.defaultdict(lambda:collections.defaultdict(set)); cls=f['GDEF'].table.GlyphClassDef.classDefs; hm=f['hmtx'].metrics; cm=f.getBestCmap(); G=D.shaper(fn)[2]; T=f['GPOS'].table; R=RU['GPOS']; full=[]; todo=[]; shifts={}; aside=[]
    if not ORD: ORD.update({g:i for i,g in enumerate(G)})
    for n,(m,sc) in mv.items():
        if abs(m)>=20 and sc not in(None,'Zyyy','Zinh') and cls.get(n)!=3: by[sc][round(m/16)*16].add(n)
    com={n for c,n in cm.items() if 0x300<=c<0x370 and cls.get(n)==3}
    for sc,W in sorted(by.items()):
        M={n for c,n in cm.items() if UD.script(chr(c))==sc and (cls.get(n)==3 or UD.category(chr(c))=='Mn') and hm[n][0]==0}|com; own={k for k in M if k not in com}; nums=set()
        for t in tags(sc):
            for S in [r.Script.DefaultLangSys for r in T.ScriptList.ScriptRecord if r.ScriptTag==t and r.Script.DefaultLangSys]:
                for i in S.FeatureIndex: nums|=set(T.FeatureList.FeatureRecord[i].Feature.LookupListIndex)
        if not own or not nums: continue
        on=collections.defaultdict(set)      # marks that sit on another mark follow it by themselves
        for i in sorted(nums):
            L=T.LookupList.Lookup[i]
            for q in L.SubTable:
                q=getattr(q,'ExtSubTable',q)
                if type(q).__name__=='MarkMarkPos':
                    for g,r in zip(q.Mark1Coverage.glyphs,q.Mark1Array.MarkRecord):
                        for h,z in zip(q.Mark2Coverage.glyphs,q.Mark2Array.Mark2Record):
                            if z.Mark2Anchor[r.Class] is not None: on[h].add(g)
                elif type(q).__name__=='MarkBasePos': own|=set(q.MarkCoverage.glyphs); M|=set(q.MarkCoverage.glyphs)
        # signs that stand beside the letter went along with its width already
        of=fn.replace('fonts25','fonts'); inv={}
        for c,n in cm.items(): inv.setdefault(n,c)
        some=[(inv[n],mv[n][0]) for m in W for n in sorted(W[m]) if n in inv][:9]
        for g in sorted(M):
            if g not in inv or not some: continue
            k=collections.Counter()
            for c,m in some:
                t=chr(c)+chr(inv[g]); x=[[q[1] for q in D.shape(p,t)[0] if q[0]==g] for p in(of,fn)]
                if len(x[0])==len(x[1])==1: k[abs(m-(x[1][0]-x[0][0]))<.4*abs(m)]+=1
            if k[True]>k[False]: M.discard(g); aside.append(g)
        if not M: continue
        # one table with classes for each script: the letters by how far they moved, the marks by what can sit on what
        M=sorted(M,key=lambda g:ORD[g]); under={h:frozenset(on.get(h,set())&set(M)) for h in M}; up={g:frozenset(h for h in M if g in under[h]) for g in M}; kinds={}
        for g in M: kinds.setdefault((under[g],up[g]),[]).append(g)
        kinds=list(kinds.values()); mc={g:i+1 for i,L in enumerate(kinds) for g in L}; steps=sorted(W); bc=dict(mc); bc.update({g:len(kinds)+1+i for i,m in enumerate(steps) for g in W[m] if g not in mc})
        for m in steps: shifts.setdefault(m,set()).update(M)
        todo.append((sc,M,kinds,mc,bc,steps,under,sum(map(len,W.values()))))
    help_=[]; at={}
    for m,gs in sorted(shifts.items()): q=OT.SinglePos(); q.Format=1; q.Coverage=cov(gs); q.ValueFormat=1; q.Value=B.buildValue({'XPlacement':int(m)}); at[m]=len(todo)+len(help_); help_.append(rule(1,[q]))
    tab=[]
    for sc,M,kinds,mc,bc,steps,under,_ in todo:
        k=OT.ChainContextPos(); k.Format=2; k.Coverage=cov(set(M)); cd=lambda m:(lambda q:(setattr(q,'classDefs',m),q)[1])(OT.ClassDef()); k.BacktrackClassDef=cd(bc); k.InputClassDef=cd(mc); k.LookAheadClassDef=cd({}); k.ChainPosClassSet=[None]*(len(kinds)+1); k.ChainPosClassSetCount=len(kinds)+1
        for j,L in enumerate(kinds):
            S=OT.ChainPosClassSet(); S.ChainPosClassRule=[]
            def line(back,m):
                q=OT.ChainPosClassRule(); q.Backtrack=back; q.BacktrackGlyphCount=len(back); q.Input=[]; q.InputGlyphCount=1; q.LookAhead=[]; q.LookAheadGlyphCount=0; z=OT.PosLookupRecord(); z.SequenceIndex=0; z.LookupListIndex=at[m]; q.PosLookupRecord=[z]; q.PosCount=1; S.ChainPosClassRule.append(q)
            free=[i for i,H in enumerate(kinds) if L[0] not in under[H[0]]]      # marks on which this one does not sit
            for n_,m in enumerate(steps):
                c=len(kinds)+1+n_; line([c],m)
                for i in free: line([i+1,c],m)
                if len(kinds)**3*len(steps)<=900:
                    for i in free:
                        for i2 in range(len(kinds)): line([i+1,i2+1,c],m)
            S.ChainPosClassRuleCount=len(S.ChainPosClassRule); k.ChainPosClassSet[j+1]=S
        tab.append(rule(8,[k]))
    ix=R.add(tab+help_); w=['mark','abvm','blwm','mkmk','kern','dist']
    for (sc,*_,n_),i in zip(todo,ix): R.hang(tags(sc),[i],w); full.append('%s %d'%(sc,n_))
    print('   marks: these went along by themselves:',len(aside),' '.join(aside)[:200])
    print('   marks: they follow letters that moved, in',len(full),'scripts:',' '.join(full))
LASTRA={'Bhks':(0x11c28,0x11c3f),'Kthi':(0x110a9,0x110b9),'Gran':(0x11330,0x1134d),'Nand':(0x119c8,0x119e0),'Newa':(0x1142c,0x11442)}
def cov(c): q=OT.Coverage(); q.glyphs=sorted(c,key=lambda g:ORD[g]); return q
ORD={}
def start(f,fn,sc,T):
    """the run of glyphs of every text at the moment when conjuncts are made (feature cjct): after the letters below others, before the reordering. Only the engines for Indic scripts and for the many others (USE) have it"""
    import uharfbuzz as hb; H_=D.shaper(fn)[0]; G=D.shaper(fn)[2]; r={}
    if not ORD: ORD.update({g:i for i,g in enumerate(G)})
    for x in T:
        B_=hb.Buffer(); B_.add_str(x); B_.guess_segment_properties(); got=[]
        def msg(m):
            if got: return False
            if m in('start reordering USE','start reordering indic final'): got.append(tuple(G[i.codepoint] for i in B_.glyph_infos))
            return True
        B_.set_message_func(msg); hb.shape(H_,B_)
        if got: r[x]=got[0]
    return r
def followers(fn,f,sc,cs):
    """every glyph that a letter of the script can turn into (half forms, joined forms), but no signs"""
    import uharfbuzz as hb; F_=hb.Face(hb.Blob.from_file_path(fn)); i=hb.SubsetInput(); u=i.unicode_set; u.clear(); u.update(cs); p=hb.SubsetPlan(F_,i); G=f.getGlyphOrder(); cl=f['GDEF'].table.GlyphClassDef.classDefs; cm=f.getBestCmap(); no={cm[c] for c in cs if UD.category(chr(c))[0]!='L'}
    return {G[a] for a in p.old_to_new_glyph_mapping if a and a<len(G) and cl.get(G[a])!=3 and G[a] not in no}
T_=time.time()
def words(f,fn,old,which):
    order0=list(f.getGlyphOrder()); g1=f['glyf']; hm=f['hmtx'].metrics; cls=f['GDEF'].table.GlyphClassDef.classDefs; new=list(order0); g1.glyphOrder=new; f.glyphOrder=new
    def put(n,q):
        g1[n]=q
        if new[-1]!=n: new.append(n)
    total=0; idx=None; glyphs={}
    def index():
        D_=collections.defaultdict(list); G=TTFont(old,lazy=True); gs=G['glyf']
        for n in G.getGlyphOrder():
            q=gs[n]
            if q.numberOfContours>0: c=np.array(q.coordinates,float); a,b=D.big(c[:,0],c[:,1],q.endPtsOfContours); D_[b-a,q.numberOfContours].append((n,c[a:b]))
        return D_
    from skb import read_oub; from dpatch import glyph as mk; from relay import conts; from tame import tame
    mv=json.load(open('/home/claude/par/fam/moved_'+os.path.basename(fn)[:-4]+'.json'))      # relay.py moved these letters inside their glyphs
    inkc={}
    def ink(st):
        if st not in inkc:
            q=O+f'F_{st}.v2400.oub'; q=q if os.path.exists(q) else O+f'F_{st}.oub'; N='/home/claude/par/fam/relay_'+st+'.pkl'; inkc[st]=(dict(read_oub(q)),pickle.load(open(N,'rb')) if os.path.exists(N) else {},{n:i for i,n in enumerate(TTFont(O+f'sub/{st}.ttf',lazy=True).getGlyphOrder())})
        return inkc[st]
    where={}
    def part(st,p,byc):
        """the glyph of the finished font for a glyph of the plain font -> name, how far it was moved"""
        nonlocal idx
        if (st,p) in where: return where[st,p]
        if idx is None: idx=index()
        I,N,num=ink(st); k=num[p]; r=None; g=I.get(k)
        if g is not None and len(g.x):
            x,y=np.array(g.x,float),np.array(g.y,float); a,b=D.big(x,y,g.ends)
            for n,c in idx.get((b-a,len(g.ends)),()):
                dx,dy=np.median(c[:,0]-x[a:b]),np.median(c[:,1]-y[a:b])
                if np.mean((abs(c[:,0]-x[a:b]-dx)<=1.6)&(abs(c[:,1]-y[a:b]-dy)<=1.6))>=.85: r=(n,round(dx)+mv.get(n,[0])[0],round(dy)); break
        if r is None and p in byc:
            n=byc[p]; q=g1[n]; T0=D.shaper(O+f'sub/{st}.ttf'); z=T0[1]['glyf'][p]; co,_,_=z.getCoordinates(T0[1]['glyf']); u=1000/T0[3]*K; r=(n,round((q.xMin+q.xMax)/2-(min(c[0] for c in co)+max(c[0] for c in co))/2*u),0)
        if r is None:      # never came into the font: its ink becomes a new glyph
            if k in N: x,y,on,ends,adv=N[k]
            elif g is not None and len(g.x): x,y,on,ends,adv=g.x,g.y,g.on,g.ends,g.adv
            else: return None
            x,y,o=np.array(x,float).round(),np.array(y,float).round(),(np.array(on)&1).astype(bool)
            for _ in range(3):
                if not tame(x,y,o,np.array(ends,int)): break
            n='fix%05d'%len(new); q=mk((x.astype(int).tolist(),y.astype(int).tolist(),o.astype(int).tolist(),[int(e) for e in ends])); put(n,q); q.recalcBounds(g1); hm[n]=(max(0,round(float(adv))),q.xMin); cls[n]=1; r=(n,0,0)
        where[st,p]=r; return r
    for sc in sorted(x[:-5] for x in os.listdir(PC)):
        d=json.load(open(PC+sc+'.json'))
        if (d['font'].endswith('Old-Regular.ttf'))!=(which=='Old') or not d['bad'] and sc not in LASTRA: continue
        real=set(d['real']); st=d['store']; rf=O+f'sub/{st}.ttf'; T0=D.shaper(rf)[1]; c0=T0.getBestCmap(); c1=f.getBestCmap(); byc={c0[c]:c1[c] for c in c1 if c in c0}; u=1000/D.shaper(rf)[3]*K; g0=T0['glyf']; h0=T0['hmtx'].metrics; sits=lambda p: p not in h0 or h0[p][0]*u<=40; E=[]; n=collections.Counter(p for t,k,a,b,off in d['bad'] if k=='P' for p,dx,dy in off)
        for t,k,a,b,off in d['bad']:
            if any(c in t for c in'\u200c\u200d\u0964\u0965'): continue
            if k=='G' and sc not in SKIP_G and not(sc=='Deva' and 'ष्ट' in t): E.append(t)
            if k=='P' and sc not in SKIP_P and any((abs(dy)>=60 or abs(dx)>=110 or t in real and abs(dx)>=90) and (n[p]<=60 or t in real) for p,dx,dy in off if sits(p)) and not(sc=='Newa' and any(v[0].startswith('I_dv') for v in b)): E.append(t)
        if sc=='Batk' or not E and sc not in LASTRA: continue
        force=''.join(map(chr,LASTRA[sc])) if sc in LASTRA else None; fk=None
        if force: E=[t for t in E if t!=force]+[force]
        rtl=UD.script_horizontal_direction(sc,'LTR')=='RTL'; runs={}
        def run(t): r=[g for g,*_ in D.shape(fn,t)[0]]; return tuple(r[::-1] if rtl else r)
        import placecheck as Q; cs=sorted(c for c in c1 if UD.script(chr(c))==sc and c in c0); T=list(dict.fromkeys(list(real)+Q.syllables(cs,sc))); R={t:run(t) for t in T}; ex={}; clash=0
        wrong={x[0] for x in d['bad']}; okr={R[t] for t in T if t not in wrong}; E2=[]; plain={x[0]:x[2] for x in d['bad']}      # a sign that an older rule swallows leaves the run of the syllable without it: such a syllable has to be caught before the rules start
        for t in E:
            r=R.get(t) or run(t)
            if t==force or r in okr or any(run(t[:i]+t[i+1:])==r for i in range(1,len(t))): E2.append(t); continue
            if r in ex and plain[ex[r]]!=plain[t]: clash+=1; E2.append(t); continue
            ex[r]=t
        first=len(ex); starts=set(ex)
        for t,r in R.items():      # what holds one of these runs and is right today gets its own glyph as well
            if r in ex or len(r)<2: continue
            if any(r[i:j] in starts for i in range(len(r)) for j in range(i+1,len(r)+1)): ex[r]=t
        lig={}; lost=0; lig2={}; early={}
        if E2:
            early=start(f,fn,sc,T+E2); ex2={early[t]:t for t in E2 if early.get(t)}; fk=early.get(force) if force else None; k2=set(ex2)-{fk}; follow={q[i+len(fk)] for q in early.values() for i in range(len(q)-len(fk)) if q[i:i+len(fk)]==fk}|followers(fn,f,sc,cs) if fk else set()
            for t in T:
                r=early.get(t)
                if r and r not in ex2 and any(r[i:j] in k2 for i in range(len(r)) for j in range(i+1,len(r)+1)): ex2[r]=t
        for r,t,LG in [(r,t,lig) for r,t in ex.items()]+([(r,t,lig2) for r,t in ex2.items()] if E2 else []):
            a,w=D.shape(rf,t); parts=[]
            for p,x,y,_ in a:
                if len(g0[p].getCoordinates(g0)[0])==0: continue
                q=part(st,p,byc)
                if q is None: lost+=1; parts=None; break
                parts.append((q[0],round(x*u)-q[1],round(y*u)-q[2]))
            if not parts: continue
            comps=[]
            for n_,x,y in parts:
                q=g1[n_]
                if q.isComposite(): comps+=[(c.glyphName,x+c.x,y+c.y) for c in q.components]
                else: comps.append((n_,x,y))
            x0=min(g1[n_].xMin+x for n_,x,y in comps); x1=max(g1[n_].xMax+x for n_,x,y in comps); w=round(w*u); alone=any(abs(part(st,p,byc)[1])>=20 for p,*_ in a[:1] if part(st,p,byc)); 
            if alone: m=14-x0; w=x1-x0+28
            else: m=0
            key=tuple((n_,x+m,y) for n_,x,y in comps)+(w,)
            if key in glyphs: LG[r]=glyphs[key]; continue
            G=Glyph(); G.numberOfContours=-1; G.components=[]
            for i,(n_,x,y) in enumerate(comps):
                c=GlyphComponent(); c.glyphName=n_; c.x=int(x+m); c.y=int(y); c.flags=0x0004|(0x0200 if i==0 else 0); G.components.append(c)
            nn='fix%05d'%len(new); put(nn,G); G.recalcBounds(g1); hm[nn]=(max(0,int(w)),G.xMin); cls[nn]=1; glyphs[key]=nn; LG[r]=nn
        f._reverseGlyphOrderDict={g:i for i,g in enumerate(new)}
        if lig2:
            q=B.LigatureSubstBuilder(f,None); q.ligatures=dict(lig2); L=q.build(); L.LookupFlag=0; vir={c1[c] for c in Q.joiner(cs) if c in c1}; C=OT.Lookup(); C.LookupType=6; C.LookupFlag=0; C.SubTable=[]
            if vir: C.SubTable.append(chain([vir],[{r[0] for r in lig2}],None))      # a letter below another one has its own form
            for r in sorted(lig2,key=lambda r:(-len(r),r)):
                if r==fk: C.SubTable.append(chain([],[{g} for g in r],None,[follow])); print('   words:',sc,'a last ra with its virama, run of',len(fk),'| before',len(follow),'glyphs it stays as it is')
                C.SubTable.append(chain([],[{g} for g in r],1))
            C.SubTableCount=len(C.SubTable); ix=add(f,'GSUB',[C,L]); print('   words:',sc,len(E2),'caught early,',len(lig2)-len({early.get(t) for t in E2}&set(lig2)),'longer ones with them | in',RU['GSUB'].feature(tags(sc),'cjct',ix[:1]),'places')
        elif E2: print('   words:',sc,len(E2),'can not be told apart from others and stay as they are')
        if not lig: continue
        # one rule for each length, the longest first. Before a sign that sits on a letter nothing is put together: the new glyph has no place for that sign
        ln=sorted({len(r) for r in lig},reverse=True); sign={cl_ for cl_ in (g for g in order0 if cls.get(g)==3)}; C=OT.Lookup(); C.LookupType=6; C.LookupFlag=0; C.SubTable=[]; LL=[C]
        for m_ in ln:
            Q_=[r for r in lig if len(r)==m_]; pos=[{r[i] for r in Q_} for i in range(m_)]; q=B.LigatureSubstBuilder(f,None); q.ligatures={r:lig[r] for r in Q_}; q=q.build(); q.LookupFlag=0; LL.append(q)
            C.SubTable.append(chain([],pos,None,[sign])); C.SubTable.append(chain([],pos,len(LL)-1))
        C.SubTableCount=len(C.SubTable); ix=add(f,'GSUB',LL)[:1]; h=hang(f,'GSUB',sc,ix,['pres','rlig','psts','abvs','calt','ccmp']); total+=len(lig); print('   words: %3.0f s'%(time.time()-T_),sc,first,'syllables put right,',len(ex)-first,'longer ones with them, clash',clash,'lost',lost,'| hung in',h,flush=True)
    f['maxp'].numGlyphs=len(new); print('   words:',total,'runs,',len(new)-len(order0),'new glyphs,',len(new),'in all')
    if 'vmtx' in f:
        v=f['vmtx'].metrics
        for g in new[len(order0):]: v[g]=v.get(order0[1],(1000,0))
def phagspa(f,fn):
    """after a turned letter the next one is turned too, and so on to the end of the syllable. The learned rules only turned the first one"""
    T,G,_=(lambda s:(s[1],s[2],s[3]))(D.shaper(O+'sub/his.ttf')); order=f.getReverseGlyphMap(); seen={}
    import itertools; R=[0xA869,0xA86A,0xA86B,0xA86C]; F=[0xA856,0xA85C,0xA85E,0xA85F,0xA860,0xA868]; name={}
    def rec(t):
        for g,*_ in D.shape(fn,t)[0]: name.setdefault(g,D.name(fn.replace('fonts25','fonts'),g,'his')[0])
    for a in F:
        for pre in ('',chr(0xA84A),chr(0xA869),chr(0xA86A),chr(0xA84A)+chr(0xA869)):
            for post in ['',chr(0xA85B)]+[chr(c)+e for c in F for e in('',chr(0xA85B))]: rec(pre+chr(a)+post)
    by={}
    for g,n in name.items(): by.setdefault(n,g)
    m={g:by[n.replace('.med','.mir.med').replace('.fin','.mir.fin')] for g,n in name.items() if '.mir' not in n and ('.med' in n or '.fin' in n) and n.replace('.med','.mir.med').replace('.fin','.mir.fin') in by}
    mir={g for g,n in name.items() if '.mir' in n}; print('   phags-pa:',len(m),'letters turn after a turned one',sorted(name[g] for g in m))
    s1=OT.SingleSubst(); s1.Format=2; s1.mapping=dict(m); L1=OT.Lookup(); L1.LookupType=1; L1.LookupFlag=0; L1.SubTable=[s1]; L1.SubTableCount=1
    s=OT.ChainContextSubst(); s.Format=3; s.BacktrackCoverage=[B.buildCoverage(mir,order)]; s.BacktrackGlyphCount=1; s.InputCoverage=[B.buildCoverage(set(m),order)]; s.InputGlyphCount=1; s.LookAheadCoverage=[]; s.LookAheadGlyphCount=0; r=OT.SubstLookupRecord(); r.SequenceIndex=0; r.LookupListIndex=1; s.SubstLookupRecord=[r]; s.SubstCount=1
    L=OT.Lookup(); L.LookupType=6; L.LookupFlag=0; L.SubTable=[s]; L.SubTableCount=1; ix=add(f,'GSUB',[L,L1]); print('   phags-pa: in',hang(f,'GSUB','Phag',ix[:1],['calt','rlig','ccmp']),'places')
if __name__=='__main__':
    IN,OUT=A[:2]; t=time.time(); which='Old' if 'Old' in os.path.basename(IN) else 'main'; f=TTFont(IN,recalcTimestamp=False); f['GDEF'].table.GlyphClassDef
    RU.update({T:Rules(f,T) for T in('GSUB','GPOS')})
    if which=='main': newa(f,IN); miao(f,IN); batak(f,IN)
    words(f,IN,'/home/claude/par/fonts/'+os.path.basename(IN),which)
    if which=='main': siddham(f,IN)
    else: phagspa(f,IN)
    marks(f,IN)
    for T in RU: print('  ',T,len(RU[T].look),'rules,',RU[T].store(),'bytes')
    print('   ready to save, %.0f s'%(time.time()-t),flush=True)
    if os.path.islink(OUT): os.unlink(OUT)      # never write through a link into the older fonts
    f.save(OUT); print(OUT,'%.0f s'%(time.time()-t))
