"""hanadd.py REGULAR.ttf HAN.ttf OUT.ttf - signs for everyday East Asian text go into the Han files too, so that a Chinese paragraph needs one file: figures, Latin with the accents of Pinyin, Greek, Cyrillic, punctuation, kana and the symbols of the national standards (GB 2312, Big5, JIS X 0208, KS X 1001).
Outlines and widths are those of the main file. In columns the wide stops and brackets take the upright forms of U+FE10 to U+FE48. Kerning is not copied"""
import sys,copy; from fontTools.ttLib import TTFont; from fontTools.otlLib import builder as OB; from fontTools.ttLib.tables import otTables as ot
VERT={0xFF0C:0xFE10,0xFF1A:0xFE13,0xFF1B:0xFE14,0xFF01:0xFE15,0xFF1F:0xFE16,0x2026:0xFE19,0x2014:0xFE31,0x2013:0xFE32,0xFF3F:0xFE33,0xFF08:0xFE35,0xFF09:0xFE36,0xFF5B:0xFE37,0xFF5D:0xFE38,0xFF3B:0xFE47,0xFF3D:0xFE48}
def wanted():
    o=set(range(0x20,0x7F))|set(range(0xA0,0x17F))|{0x1CD,0x1CE,*range(0x1CF,0x1DD),0x1F8,0x1F9,0x1E3E,0x1E3F,0x261,0x251,0x2C7,0x2CA,0x2CB,0x2D9,0x300,0x301,0x304,0x30C}|set(range(0x2010,0x2028))|{0x2030,0x2032,0x2033,0x2035,0x203B,0x20AC,0xFFE5,0xFFE0,0xFFE1}|set(range(0xFF01,0xFFEF))|set(range(0xFE10,0xFE1A))|set(range(0xFE30,0xFE70))|{0x200B,0x200C,0x200D,0x2060,0xFEFF,0x25CC}
    for enc in('gb2312','big5','shift_jis','euc_kr'):
        for a in range(0x81,0xFF):
            for b in range(0x40,0xFF):
                try: c=bytes((a,b)).decode(enc)
                except UnicodeDecodeError: continue
                if len(c)==1 and not(0x3400<=ord(c)<0xA000 or 0xAC00<=ord(c)<0xD7A4 or 0xF900<=ord(c)<0xFB00 or 0xE000<=ord(c)<0xF900): o.add(ord(c))
    return o
def main(reg,han,out):
    a=TTFont(reg,lazy=True); f=TTFont(han,recalcBBoxes=False,recalcTimestamp=False); A,F=a.getBestCmap(),f.getBestCmap(); cs=sorted(c for c in wanted() if c in A and c not in F); G,H=a['glyf'],f['glyf']; order=f.getGlyphOrder()[:]; have=set(order); names={}
    room=65535-len(order); assert len({A[c] for c in cs})<room,(len(cs),room)
    def take(n):
        if n in names: return names[n]
        m=n if n not in have else n+'.han'; names[n]=m; q=copy.deepcopy(G[n])
        if q.isComposite():
            for k in q.components: k.glyphName=take(k.glyphName)
        order.append(m); have.add(m); H.glyphs[m]=q; f['hmtx'].metrics[m]=a['hmtx'].metrics[n]
        if 'vmtx' in f: f['vmtx'].metrics[m]=(1000,880-(q.yMax if q.numberOfContours else 880))
        return m
    add={c:take(A[c]) for c in cs}; f.setGlyphOrder(order); H.glyphOrder=order; f['maxp'].numGlyphs=len(order)
    for t in f['cmap'].tables:
        if t.format in(4,12): t.cmap.update({c:n for c,n in add.items() if t.format==12 or c<0x10000})
    for k in('maxPoints','maxContours','maxCompositePoints','maxCompositeContours','maxComponentElements','maxComponentDepth'): setattr(f['maxp'],k,max(getattr(f['maxp'],k,0),getattr(a['maxp'],k,0)))
    cd=a['GDEF'].table.GlyphClassDef.classDefs
    if 'GDEF' in f and f['GDEF'].table.GlyphClassDef:
        for n,m in names.items(): f['GDEF'].table.GlyphClassDef.classDefs[m]=cd.get(n,1)
    v={}; cm={**F,**add}
    for x,y in VERT.items():
        if x in add and y in cm: v[add[x]]=cm[y]
    n=0
    if v and 'GSUB' in f:
        g=f['GSUB'].table; tags={r.FeatureTag for r in g.FeatureList.FeatureRecord}
        if 'vert' in tags:
            l=ot.Lookup(); l.LookupFlag=0; l.LookupType=1; l.SubTable=[OB.buildSingleSubstSubtable(v)]; l.SubTableCount=1; g.LookupList.Lookup.append(l); g.LookupList.LookupCount=len(g.LookupList.Lookup)
            for r in g.FeatureList.FeatureRecord:
                if r.FeatureTag=='vert': r.Feature.LookupListIndex.append(g.LookupList.LookupCount-1); r.Feature.LookupCount=len(r.Feature.LookupListIndex); n+=1
    f['OS/2'].recalcUnicodeRanges(f,pruneOnly=False); f.save(out); print(han.split('/')[-1],'added',len(add),'characters,',len(order),'glyphs, upright forms',len(v),'in',n)
if __name__=='__main__': main(*sys.argv[1:4])
