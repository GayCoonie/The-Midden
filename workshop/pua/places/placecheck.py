"""placecheck.py [SCRIPT ...] - types every letter with every sign, every pair of joined letters and all clusters of the real texts, in the plain font and in the finished font, and compares glyph by glyph: are they the same glyphs, and do the marks stand where they should? The glyphs of the finished font are known by their code point or by their ink (F_STORE.oub), so both have the names of the plain font.
-> /home/claude/par/tmp/pc/SCRIPT.json: {"font","store","n","bad":[[text, 'G' other glyphs | 'P' other place, plain run, run of the finished font, [glyph, dx, dy] ...]]}. Places are times .87"""
import sys,os,json,collections,itertools,random; A=sys.argv[1:]; sys.argv=['x']; os.environ.setdefault('FHDIR','/home/claude/par/fonts25/'); sys.path[:0]=['/home/claude/par/blind/r4','/home/claude/par/blind','/home/claude/par/fam','/home/claude/w/code','/home/claude/par/draw']
import numpy as np, diag as D, notes4 as N4, setpar as S, pair4 as P4, checkplaces2 as Q; from fontTools import unicodedata as UD; from multiprocessing import Pool; from ucd import CAT
OUT=os.environ.get('PCOUT','/home/claude/par/tmp/pc/'); os.makedirs(OUT,exist_ok=True); FD=os.environ['FHDIR']; K=1.
def nm(c): return Q.nm(c)
def joiner(cs):
    for w in('VIRAMA','CONJOINER','INVISIBLE STACKER','SAKOT','COENG','SUBJOINER'):
        r=[c for c in cs if w in nm(c) and CAT.get(c,'')[0]=='M']
        if r: return r
    return []
def syllables(cs,sc,limit=14000):
    C=chr; L=[c for c in cs if CAT.get(c) in('Lo','Ll','Lu') and not Q.vowel(c)] or [c for c in cs if CAT.get(c,'')[0]=='L']; h=joiner(cs); M=[c for c in cs if CAT.get(c) in('Mn','Mc') and c not in h]; Nu=[c for c in M if 'NUKTA' in nm(c)]; V=[c for c in M if 'VOWEL SIGN' in nm(c) or 'MEDIAL' in nm(c) or sc=='Plrd' and 'VOWEL' in nm(c)]; Z=[c for c in M if c not in Nu and c not in V]; R=random.Random(sc)
    a=[C(x)+C(m) for x in L for m in M]+[C(x)+C(m) for x in cs if Q.vowel(x) and CAT.get(x)=='Lo' for m in Z]; b=[C(x)+C(j)+C(y) for j in h for x in L for y in L]; c=[C(x)+C(m)+C(z) for x in L for m in V for z in Z]+[C(x)+C(n)+C(m) for x in L for n in Nu for m in V+Z]; d=[C(x)+C(h[0])+C(y)+C(m) for x in L for y in L for m in V+Z] if h else []; e=[C(p)+C(x)+(C(m) if m else '') for p in Q.K.PRE.get(sc,()) for x in L for m in [0]+M]
    f=[C(x)+C(m)+C(n)+C(z) for x in L for m in V for n in V for z in Z] if sc=='Plrd' else []
    for q in(c,d,f): R.shuffle(q)
    return a+e+b[:9000]+c[:3500]+d[:3500]+f[:3500]
def wordlist(sc,keys,cs,T,ok):
    """whole words: those of the real texts, and pairs of syllables, because some rules reach across a syllable (Batak: the sign of a closed syllable stands after the closing letter)"""
    W=list(dict.fromkeys(w for k in keys for w in N4.G[k]['text'].replace('|','').split() if 1<len(w)<=40 and all(ok(c) for c in w)))[:4000]; R=random.Random(sc); C=chr
    L=[c for c in cs if CAT.get(c) in('Lo','Ll','Lu')]; h=joiner(cs)+[c for c in cs if 'PANGOLAT' in nm(c) or 'PANONGONAN' in nm(c) or 'KILLER' in nm(c) or 'PURE' in nm(c)]; M=[c for c in cs if CAT.get(c) in('Mn','Mc') and c not in h]; P=[C(x)+C(m)+C(y)+C(j) for x in L for m in M for y in L for j in h] if len(L)*len(M)*len(L)*len(h)<400000 else [C(R.choice(L))+C(R.choice(M))+C(R.choice(L))+C(R.choice(h)) for _ in range(4000)]
    R.shuffle(P); Q_=[R.choice(T)+R.choice(T) for _ in range(5000)] if len(T)>40 else []
    return list(dict.fromkeys(W+P[:4000]+Q_)),set(W)
def run(sc):
    try: return _run(sc)
    except Exception as e:
        import traceback; return sc,'failed: '+traceback.format_exc()[-300:].replace('\n',' | ')
def _run(sc):
    from fontTools.ttLib import TTFont
    keys=[k for k,v in N4.G.items() if v['script']==sc]; cl=collections.Counter()
    for k in keys:
        for w in N4.G[k]['text'].replace('|','').split(): cl.update(N4.clusters(w))
    sig=''.join(cl)[:5000]; cs=[]
    import nearest as NE
    F=[FD+'FieldhandPen5-Regular.ttf',FD+'FieldhandPen5Old-Regular.ttf']; all_=[c for c in range(0x20,0x20000) if UD.script(chr(c))==sc]; ff=max(F,key=lambda p:len(S.cm(p)&set(all_))); have=S.cm(ff)&set(all_)
    rf=P4.printed(sig,None) if sig else None
    if not rf or sum(c in S.cm(rf) for c in have)<.5*len(have): rf=max(NE.REF,key=lambda p:len(S.cm(p)&set(all_)))
    st=os.path.basename(rf)[:-4]; cs=sorted(c for c in have if c in S.cm(rf)); f0,T0,G0,u=D.shaper(rf); f1,T1,G1,_=D.shaper(ff); c0,c1=T0.getBestCmap(),T1.getBestCmap(); byc={}
    for c in cs: byc[c1[c]]=c0[c]
    g0,g1=T0['glyf'],T1['glyf']; u=1000/u*K; old=TTFont('/home/claude/par/fonts/'+os.path.basename(ff),lazy=True); N0=old['maxp'].numGlyphs
    q=f'/home/claude/par/fam/moved_{os.path.basename(ff)[:-4]}.json'; mv=json.load(open(q)) if 'fonts25' in ff and os.path.exists(q) else {}
    can={}; seen={}; box={}
    def canon(n):      # plain glyphs with the same outline count as one
        if n not in can:
            if n not in g0.glyphs: can[n]=n; box[n]=None; return n
            q=g0[n]; co,_,_=q.getCoordinates(g0); k=(tuple(co) if len(co) else n); can[n]=seen.setdefault(k,n); box[n]=(min(p[0] for p in co)*u,max(p[0] for p in co)*u) if len(co) else None
        return can[n]
    def ink(n): canon(n); return box[n]
    def who(g):
        n,dx,dy=D.name(ff,g,st); m=mv.get(g,[0])[0]      # relay.py moved some letters inside their glyphs
        if n==g and g in byc:      # another line than the stored one: moved by as much as its middle
            q=old['glyf'][g] if m else g1[g]; i=ink(byc[g]); return byc[g],((q.xMin+q.xMax)/2-(i[0]+i[1])/2 if i and q.numberOfContours else 0)+m,0,True
        return n,dx+m,dy,n in g0.glyphs
    T=[c for c in cl if len(c)>1 and all(ord(x) in cs or ord(x) in S.JOINERS or UD.script(x) in('Zyyy','Zinh') and ord(x) in S.cm(ff)&S.cm(rf) for x in c)]; real=set(T); T+=[t for t in syllables(cs,sc) if t not in real]; bad=[]; n=0; J=collections.Counter()
    if os.environ.get('PCKIND')=='words': T,real=wordlist(sc,keys,cs,T,lambda c:ord(c) in cs or c in S.JOINERS or ord(c) in S.JOINERS or UD.script(c) in('Zyyy','Zinh') and ord(c) in S.cm(ff)&S.cm(rf))
    for t in T:
        a,_=D.shape(rf,t); b,_=D.shape(ff,t); n+=1
        a=[(p,x*u,y*u,v*u) for p,x,y,v in a if ink(p)]
        if any(p in('.notdef','uni25CC','dottedcircle') or c0.get(0x25cc)==p for p,*_ in a): J['ring']+=1; n-=1; continue
        q=[]
        if any(D.shaper(ff)[1].getGlyphID(g)>=N0 for g,*_ in b): b=[(c.glyphName,x+c.x,y+c.y,(v if i==0 else 0)) if comp else (g,x,y,v) for g,x,y,v in b for comp in [D.shaper(ff)[1].getGlyphID(g)>=N0 and g1[g].isComposite()] for i,c in enumerate(g1[g].components if comp else [0])]
        for g,x,y,v in b:
            if g1[g].numberOfContours==0: continue
            w,dx,dy,ok=who(g); q.append((w,x+dx,y+dy,v,ok,g))
        if any(c1.get(0x25cc)==v[5] for v in q): J['ring in ours only']+=1; bad.append([t,'O',[[p,round(x),round(y)] for p,x,y,_ in a],[[v[0],round(v[1]),round(v[2]),v[5]] for v in q],[]]); continue
        A_=collections.Counter(canon(p) for p,*_ in a); B_=collections.Counter(canon(p) for p,*_ in q)
        if A_!=B_: bad.append([t,'G',[[p,round(x),round(y)] for p,x,y,_ in a],[[v[0],round(v[1]),round(v[2]),v[5]] for v in q],[]]); continue
        # the same glyphs: pair them, look at the places. A mark is measured from the letter it stands on or under
        rest=list(q); pair=[]
        for p,x,y,v in a:
            i=min((i for i,w in enumerate(rest) if canon(w[0])==canon(p)),key=lambda i:abs(rest[i][1]-x)); w=rest.pop(i); pair.append((p,x,y,v,w[1],w[2]))
        base=[p for p in pair if p[3]>40] or pair[:1]; off=[]
        for p,x,y,v,X,Y in pair:
            m=(ink(p)[0]+ink(p)[1])/2+x; z=min(base,key=lambda z:(0 if ink(z[0])[0]+z[1]<=m<=ink(z[0])[1]+z[1] else min(abs(ink(z[0])[0]+z[1]-m),abs(ink(z[0])[1]+z[1]-m)),-z[1])); dx=(X-x)-(z[4]-z[1]); dy=Y-y
            if v>40: dx=0 if abs(X-x)<140+40*len(pair) else X-x
            if abs(dx)>70 or abs(dy)>45: off.append([p,round(dx),round(dy)])
        if off: bad.append([t,'P',[[p,round(x),round(y)] for p,x,y,_ in a],[[v[0],round(v[1]),round(v[2]),v[5]] for v in q],off])
    k=collections.Counter(b[1] for b in bad); kr=collections.Counter(b[1] for b in bad if b[0] in real); json.dump({'font':ff,'store':st,'n':n,'real':[t for t in real],'bad':bad},open(OUT+sc+'.json','w'),ensure_ascii=False)
    return sc,f'{os.path.basename(ff)[13:-12] or "main"} {st} {n} syllables | other glyphs {k["G"]}, other place {k["P"]}, dotted ring {k["O"]} | in real texts {len(real)}: {kr["G"]}, {kr["P"]}, {kr["O"]}'
if __name__=='__main__':
    want=A or sorted({v['script'] for v in N4.G.values()}-{'Latn','Cyrl','Grek','Hans','Hant','Jpan','Kore','Hani','Hira','Kana','Arab','Armn','Geor','Copt'})
    with Pool(4) as p:
        for sc,r in p.imap_unordered(run,want): print(sc,r,flush=True)
