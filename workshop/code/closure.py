"""closure.py - which glyphs a set of characters can turn into by the rules of a font. HarfBuzz works this out by itself when it cuts a font, but it gives up after 35,000 steps, and scripts with thousands of joined letters (Sinhala, Tibetan, Newa, Odia) need more. So webfonts.py names the glyphs to it.
A rule that looks at its neighbors only counts when glyphs of the set can stand in each of its places."""
import os,pickle,hashlib,collections,tempfile; from fontTools.ttLib import TTFont
def table(path):
    """per lookup: [(glyphs, what they turn into)] and [(sets of glyphs that have to be there, [(lookup, glyphs it is for)])]; then {script tag: lookups} and {character: glyph}. Reading them takes a minute, so they are kept"""
    st=os.stat(path); k=hashlib.sha256(f'5 {os.path.basename(path)} {st.st_size} {hashlib.sha256(open(path,"rb").read()).hexdigest()}'.encode()).hexdigest()[:12]; q=os.path.join(tempfile.gettempdir(),f'closure_{k}.pkl')
    if os.path.exists(q): return pickle.load(open(q,'rb'))
    f=TTFont(path,lazy=True); g=f['GSUB'].table; ID={n:i for i,n in enumerate(f.getGlyphOrder())}; o=[]; U={}; same=lambda s: U.setdefault(s,s); ids=lambda c: same(frozenset(ID[x] for x in c.glyphs))      # equal sets are kept once
    def calls(rec,inp): return [(r.LookupListIndex,inp[r.SequenceIndex] if n==0 else None if None in inp else same(frozenset().union(*inp))) for n,r in enumerate(rec)]      # after the first change the places can have moved, so any place of the rule will do, and what stands there by then (see glyphs)
    for L in g.LookupList.Lookup:
        R=[]; C=[]
        for s in L.SubTable:
            s=getattr(s,'ExtSubTable',s); n=type(s).__name__
            if n=='SingleSubst': R+=[((ID[a],),(ID[b],)) for a,b in s.mapping.items()]
            elif n=='ReverseChainSingleSubst': R+=[((ID[a],),(ID[b],)) for a,b in zip(s.Coverage.glyphs,s.Substitute)]
            elif n=='MultipleSubst': R+=[((ID[a],),tuple(ID[x] for x in b)) for a,b in s.mapping.items()]
            elif n=='AlternateSubst': R+=[((ID[a],),tuple(ID[x] for x in b)) for a,b in s.alternates.items()]
            elif n=='LigatureSubst': R+=[((ID[a],*(ID[x] for x in l.Component)),(ID[l.LigGlyph],)) for a,v in s.ligatures.items() for l in v]
            elif n=='ChainContextSubst' and s.Format==3:
                i=[ids(c) for c in s.InputCoverage]; C.append(([ids(c) for c in list(s.BacktrackCoverage or [])+list(s.LookAheadCoverage or [])]+i,calls(s.SubstLookupRecord or [],i)))
            elif n=='ChainContextSubst' and s.Format==2:
                def cl(d):
                    m=collections.defaultdict(set)
                    for a,b in (d.classDefs if d else {}).items(): m[b].add(ID[a])
                    return {a:same(frozenset(b)) for a,b in m.items()}
                B,I,A=cl(s.BacktrackClassDef),cl(s.InputClassDef),cl(s.LookAheadClassDef); cov=ids(s.Coverage); inn=frozenset().union(*I.values()) if I else frozenset()
                for c0,S in enumerate(s.ChainSubClassSet or []):
                    if not S: continue
                    first=same(cov&I.get(c0,frozenset()) if c0 else cov-inn)
                    for r in S.ChainSubClassRule:
                        i=[first]+[I.get(c) if c else None for c in r.Input or []]; C.append(([x for x in i+[B.get(c,frozenset()) if c else None for c in r.Backtrack or []]+[A.get(c,frozenset()) if c else None for c in r.LookAhead or []] if x is not None],calls(r.SubstLookupRecord or [],i)))
            else:      # rare kinds: take every lookup that they name
                st=[s]; seen=set()
                while st:
                    x=st.pop()
                    if id(x) in seen: continue
                    seen.add(id(x))
                    if hasattr(x,'LookupListIndex') and hasattr(x,'SequenceIndex'): C.append(([],[(x.LookupListIndex,None)])); continue
                    if isinstance(x,(list,tuple)): st+=[y for y in x if y is not None and not isinstance(y,(int,str))]
                    elif hasattr(x,'__dict__'): st+=[y for y in vars(x).values() if y is not None and not isinstance(y,(int,str,dict))]
        o.append((R,C))
    T=collections.defaultdict(set)
    for r in g.ScriptList.ScriptRecord:
        for l in [r.Script.DefaultLangSys]+[x.LangSys for x in r.Script.LangSysRecord]:
            if l:
                for i in l.FeatureIndex: T[r.ScriptTag]|=set(g.FeatureList.FeatureRecord[i].Feature.LookupListIndex)
    r=(o,dict(T),{c:ID[n] for c,n in f.getBestCmap().items()}); pickle.dump(r,open(q,'wb')); return r
def glyphs(path,cps,tags):
    L,T,cm=table(path); by={}
    def out(i,s):
        if i not in by:
            by[i]=collections.defaultdict(set)
            for a,b in L[i][0]: by[i][a[0]].update(b)
        return frozenset().union(*(by[i][x] for x in s if x in by[i]))
    def follow(call):
        more=frozenset()
        for i,s in call:
            if s is not None: s=None if more is None else s|more
            yield i,s; more=None if s is None or L[i][1] else more|out(i,s)
    G={cm[c] for c in cps if c in cm}; on={}; new=[(i,None) for t in tags for i in T.get(t,())]; wait=[]; n=-1
    while new or n!=len(G):
        for i,s in new:      # a lookup is on for all glyphs (None) or for some
            if i in on: on[i]=None if s is None or on[i] is None else on[i]|s
            else: on[i]=s; wait+=L[i][1]
        n=len(G); new=[]; w=[]
        for need,call in wait:
            if all(not x.isdisjoint(G) for x in need): new+=[(i,s) for i,s in follow(call) if not(i in on and (on[i] is None or s is not None and s<=on[i]))]
            else: w.append((need,call))
        wait=w
        for i,s in on.items():
            for a,b in L[i][0]:
                if (s is None or a[0] in s) and a[0] in G and all(x in G for x in a[1:]): G.update(b)
    return G
