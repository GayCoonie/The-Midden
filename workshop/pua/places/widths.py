"""widths.py FAMILY-Regular.ttf NAMES.pkl [OUT.ttf] : signs that reach over the next letter, but stood apart from it.
Until version 1.500 a vowel sign got its overhang only if a text of the lessons had it. The forms of the Devanagari i that carry an anusvara, candrabindu or reph are 75 glyphs, 15 widths for each kind of sign, and the lessons had met about half of them. The others were as wide as their ink, so that किंतु and चिंता fell apart. The same goes for half letters with a nukta. Here all of them get the width of the source sign and stand where their pen path stands"""
import sys,pickle
from fontTools.ttLib import TTFont
SRC='/home/claude/w/out/sub2/liv.ttf'
def room(p):
    """how much room each form takes when the source font is set, and where its ink begins and ends"""
    import uharfbuzz as hb; F=hb.Font(hb.Face(open(p,'rb').read())); F.scale=(1000,1000); R={}
    for i,g in enumerate(TTFont(p,lazy=True).getGlyphOrder()): e=F.get_glyph_extents(i); R[g]=(F.get_glyph_h_advance(i),e.x_bearing if e else 0,e.x_bearing+e.width if e else 0)
    return R
def few(f,nm,dx,R):
    """glyph of ours -> (how far its outline moves, its new width)"""
    gl=f['glyf']; hm=f['hmtx'].metrics; ids=f.getGlyphOrder(); O={}; enc=set(f.getBestCmap().values()); marks={x for l in f['GPOS'].table.LookupList.Lookup for s in map(sub,l.SubTable) if s.LookupType in(4,5,6) for x in (s.Mark1Coverage if s.LookupType==6 else s.MarkCoverage).glyphs}
    for g,q in nm.items():
        if not g.split('.')[0].endswith('-deva') and not g.startswith('I_dv_Repha') or q not in O_: continue
        n=ids[O_[q]]; b=gl[n]; A,x0,x1=R[g]
        if x0==x1 or not b.numberOfContours: continue
        r0,l0=A-x1,x0; r1,l1=hm[n][0]-b.xMax,b.xMin
        if A>40 and (r0<-60 and r1-r0>70 or l0<-60 and l1-l0>70): O[n]=(-round(dx.get(g,0)),round(A),g)
    for g,q in nm.items():      # forms of signs without a width of their own, such as the Coptic line over two letters
        if q in O_ and ids[O_[q]] not in O and g in R and R[g][0]<=40 and hm[ids[O_[q]]][0]>100 and dx.get(g,0)>90 and ids[O_[q]] not in marks and ids[O_[q]] not in enc: O[ids[O_[q]]]=(-round(dx[g]),round(R[g][0]),g)
    cm=f.getBestCmap(); z,a=cm.get(0x6f0),cm.get(0x660)      # the Persian nought is a dot and was as narrow as one, unlike the Arabic one
    if z and a and hm[z][0]<hm[a][0]-40 and gl[z].numberOfContours: b=gl[z]; O[z]=(round((hm[a][0]-(b.xMax-b.xMin))/2)-b.xMin,hm[a][0],'uni06F0')
    return O
def sub(s): return s.ExtSubTable if s.LookupType==9 else s
def coptic(f,nm):
    """the line over Coptic letters (U+FE26) has a form of its own in the source font. Ours had no place on a letter, so it becomes a copy of the common one, with its places"""
    import copy; ids=f.getGlyphOrder(); a='uniFE26'; b=ids[O_[nm['uniFE26.1']]] if nm.get('uniFE26.1') in O_ else None; k=0
    if not b or a not in ids: return None
    f['glyf'][b]=copy.deepcopy(f['glyf'][a]); f['hmtx'].metrics[b]=f['hmtx'].metrics[a]; f['GDEF'].table.GlyphClassDef.classDefs[b]=3
    for l in f['GPOS'].table.LookupList.Lookup:
        for s in map(sub,l.SubTable):
            for cov,arr,rec in(('MarkCoverage','MarkArray','MarkRecord'),('Mark1Coverage','Mark1Array','MarkRecord'),('Mark2Coverage','Mark2Array','Mark2Record')):
                c=getattr(s,cov,None)
                if s.LookupType not in(4,5,6) or not c or a not in c.glyphs or b in c.glyphs: continue
                q=list(zip(c.glyphs,getattr(getattr(s,arr),rec))); q.append((b,copy.deepcopy(dict(q)[a]))); q.sort(key=lambda v:f.getGlyphID(v[0])); c.glyphs=[v[0] for v in q]; setattr(getattr(s,arr),rec,[v[1] for v in q]); k+=1
    return b,k
def chakma(f,nm,wide=320):
    """the Chakma sign 𑄳𑄆 stands to the right of its letter without a width of its own. In the source font the letter before it gets wider by about 320 units, ours did not, so that the sign ran into the next letter. Here the sign itself gets the width, for this script only"""
    import copy; from fontTools.ttLib import newTable; from fontTools.ttLib.tables import otTables as ot; from fontTools.otlLib.builder import buildValue,buildSinglePosSubtable
    if nm.get('shorteiMatra') not in O_: return None
    n=f.getGlyphOrder()[O_[nm['shorteiMatra']]]; G=f['GPOS'].table; S=[r.Script for r in G.ScriptList.ScriptRecord if r.ScriptTag=='cakm']; F=G.FeatureList.FeatureRecord
    if not S or any(r.FeatureTag=='dist' for r in F): return None
    l=ot.Lookup(); l.LookupType=1; l.LookupFlag=0; l.SubTable=[buildSinglePosSubtable({n:buildValue({'XAdvance':wide})},f.getReverseGlyphMap())]; l.SubTableCount=1
    if G.LookupList.Lookup[-1].LookupType==9: e=ot.ExtensionPos(); e.Format=1; e.ExtensionLookupType=1; e.ExtSubTable=l.SubTable[0]; l.LookupType=9; l.SubTable=[e]
    G.LookupList.Lookup.append(l); r=ot.FeatureRecord(); r.FeatureTag='dist'; r.Feature=ot.Feature(); r.Feature.FeatureParams=None; r.Feature.LookupListIndex=[len(G.LookupList.Lookup)-1]; r.Feature.LookupCount=1
    k=next((i for i,q in enumerate(F) if q.FeatureTag>'dist'),len(F)); F.insert(k,r); assert not getattr(G,'FeatureVariations',None)
    for q in G.ScriptList.ScriptRecord:      # the features after it move up by one
        for y in [q.Script.DefaultLangSys]+[v.LangSys for v in q.Script.LangSysRecord]:
            if y: y.FeatureIndex=[i+(i>=k) for i in y.FeatureIndex]; y.ReqFeatureIndex+=(y.ReqFeatureIndex!=0xffff and y.ReqFeatureIndex>=k)
    for c in S:
        for y in [c.DefaultLangSys]+[v.LangSys for v in c.LangSysRecord]: y.FeatureIndex=sorted(y.FeatureIndex+[k]); y.FeatureCount=len(y.FeatureIndex)
    return n,k
def move(f,D):
    gl=f['glyf']; hm=f['hmtx'].metrics; k=0
    for n in f.getGlyphOrder():
        g=gl[n]
        if g.isComposite():
            for c in g.components:
                if c.glyphName in D: c.x-=D[c.glyphName][0]; k+=1
    for n,(d,A,_) in D.items():
        g=gl[n]; g.coordinates.translate((d,0)); g.recalcBounds(gl); hm[n]=(A,g.xMin)
    m=0
    for l in f['GPOS'].table.LookupList.Lookup:
        for s in map(sub,l.SubTable):
            if s.LookupType!=4: continue
            for i,g in enumerate(s.BaseCoverage.glyphs):
                if g in D and D[g][0]:
                    for a in s.BaseArray.BaseRecord[i].BaseAnchor:
                        if a is not None: a.XCoordinate+=D[g][0]; m+=1
    return k,m
if __name__=='__main__':
    p,names=sys.argv[1:3]; out=sys.argv[3] if len(sys.argv)>3 else p; f=TTFont(p,recalcTimestamp=False,recalcBBoxes=False); N=pickle.load(open(names,'rb')); nm,dx,_=N['liv']; A=pickle.load(open(names.replace('own_names','asm'),'rb')); O_={g:i for i,g in enumerate(A['order'])}
    D=few(f,nm,dx,room(SRC)); print(p.split('/')[-1],len(D),'signs',sorted((v[2],v[0],v[1]) for v in D.values())[::9]); print(' '.join(v[2] for v in D.values() if not v[2].split('.')[0].endswith('-deva'))); D={n:v for n,v in D.items() if v[2]!='uniFE26.1'}; print('components, anchors moved',move(f,D)); print('Coptic line',coptic(f,nm)); print('Chakma sign',chakma(f,nm)); f.save(out)
    for n,(d,_,g) in D.items(): dx[g]=dx.get(g,0)+d
    if '--names' in sys.argv: pickle.dump(N,open(names,'wb'))
