"""scriptof.py - which script does every stored letter belong to, joined forms included? -> scriptof.json {store: {number: script}}
A joined form belongs to the script whose rules (GSUB) lead to it from the script's own letters"""
import sys,json,collections; sys.path[:0]=['/home/claude/w/pua/repair','/home/claude/w/code']
import paths as fhink; from fontTools.ttLib import TTFont; from fontTools import unicodedata as UD
W=fhink.W
def rules(f):
    """{lookup: ([(set of glyphs needed, [glyphs that come out])], nested lookups)}"""
    L=f['GSUB'].table.LookupList.Lookup; R=[]
    for lk in L:
        M=[]; N=set()
        for st in lk.SubTable:
            t=st.LookupType if hasattr(st,'LookupType') else lk.LookupType
            if t==7: st=st.ExtSubTable; t=st.LookupType
            if t==1: M+=[((a,),(b,)) for a,b in st.mapping.items()]
            elif t==2: M+=[((a,),tuple(b)) for a,b in st.mapping.items()]
            elif t==3: M+=[((a,),tuple(b)) for a,b in st.alternates.items()]
            elif t==4: M+=[((a,*x.Component),(x.LigGlyph,)) for a,ls in st.ligatures.items() for x in ls]
            elif t==8: M+=[((a,),(b,)) for a,b in zip(st.Coverage.glyphs,st.Substitute)]
            else:
                def walk(o,d=0):
                    if d>9 or o is None: return
                    if isinstance(o,(list,tuple)):
                        for x in o: walk(x,d+1)
                    elif hasattr(o,'LookupListIndex'): N.add(o.LookupListIndex)
                    elif hasattr(o,'__dict__'):
                        for k,x in list(o.__dict__.items()):
                            if 'Coverage' not in k and 'ClassDef' not in k: walk(x,d+1)
                walk(st)
        R.append((M,N))
    return R
def run(s):
    f=TTFont(f'/home/claude/w/out/sub/{s}.ttf'); o=f.getGlyphOrder(); num={n:i for i,n in enumerate(o)}; out={}; by=collections.defaultdict(set)
    for c,(n,k) in W.items():
        if n==s: sc=UD.script(chr(c)); by[sc].add(o[k])
    own={g for v in by.values() for g in v}; zy=set(by.get('Zyyy',())); zi=set(by.get('Zinh',()))
    if 'GSUB' in f:
        R=rules(f); T=f['GSUB'].table; tags={r.ScriptTag:r.Script for r in T.ScriptList.ScriptRecord}; F=T.FeatureList.FeatureRecord
        for sc,G in by.items():
            if sc in('Zyyy','Zinh'): continue
            lk=set()
            for t in UD.ot_tags_from_script(sc)+['DFLT']:
                S=tags.get(t)
                if S is None: continue
                for ls in [S.DefaultLangSys]+[r.LangSys for r in S.LangSysRecord]:
                    if ls is None: continue
                    for i in list(ls.FeatureIndex)+([ls.ReqFeatureIndex] if ls.ReqFeatureIndex!=0xffff else []): lk|=set(F[i].Feature.LookupListIndex)
            todo=list(lk)
            while todo:
                for n in R[todo.pop()][1]:
                    if n not in lk: lk.add(n); todo.append(n)
            have=set(G)|zy|zi; new=True
            while new:
                new=False
                for i in lk:
                    for a,b in R[i][0]:
                        if not have.issuperset(b) and have.issuperset(a): have|=set(b); new=True
            for g in have-zy-zi:
                if g not in own or g in G: out.setdefault(num[g],[]).append(sc)
    for sc,G in by.items():
        for g in G: out[num[g]]=[sc]
    return {k:v[0] if len(v)==1 else 'Zyyy' for k,v in out.items()},len(o)
if __name__=='__main__':
    Z={}
    for s in fhink.GIDS:
        if s=='NotoSansSignWriting': continue
        try: Z[s],n=run(s)
        except Exception as e: print(s,'failed',repr(e)[:100]); continue
        c=collections.Counter(Z[s].values()); print(s,n,'glyphs,',len(Z[s]),'with a script,',c.get('Zyyy',0),'of several |',' '.join(f'{a}{b}' for a,b in c.most_common(12)))
    json.dump(Z,open('/home/claude/w/pua/repair/scriptof.json','w'))
