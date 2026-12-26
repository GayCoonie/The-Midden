"""size267b.py FONT ... - the solid recycling sign came out a quarter smaller than its neighbours with the broad nib of Wodewose and Wuduwasa, because the nib rounds off its points. Makes it as wide as U+267A in finished files.
symbols.py writes the path larger for these two hands since then, so a build from the pen paths does not need this."""
import sys,os; from fontTools.ttLib import TTFont; from fontTools.ttLib.tables import otTables as ot
TO=796
def scale(f,n,x0,y0,k):
    g=f['glyf'][n]
    if g.numberOfContours<1: return
    g.expand(f['glyf']) if hasattr(g,'data') else None
    for i,(x,y) in enumerate(g.coordinates): g.coordinates[i]=(round(x0+(x-x0)*k),round(y0+(y-y0)*k))
    g.recalcBounds(f['glyf'])
def paint(p,x0,y0,k,S):
    if p is None: return
    for a in('x0','x1','x2','centerX'):
        if hasattr(p,a): setattr(p,a,round(x0+(getattr(p,a)-x0)*k))
    for a in('y0','y1','y2','centerY'):
        if hasattr(p,a): setattr(p,a,round(y0+(getattr(p,a)-y0)*k))
    for a in('r0','r1'):
        if hasattr(p,a): setattr(p,a,round(getattr(p,a)*k))
    if hasattr(p,'Glyph') and p.Format==ot.PaintFormat.PaintGlyph: S.add(p.Glyph)
    if hasattr(p,'Paint'): paint(p.Paint,x0,y0,k,S)
for P in sys.argv[1:]:
    f=TTFont(P,recalcTimestamp=False); m=f.getBestCmap()
    if 0x267B not in m: print('no sign in',P); continue
    n=m[0x267B]; g=f['glyf'][n]; g.expand(f['glyf']); g.recalcBounds(f['glyf'])
    if 740<g.xMax-g.xMin<840: print('large enough already',P); continue
    K=TO/(g.xMax-g.xMin)
    x0,y0=g.xMin,g.yMin; S={n}
    if 'COLR' in f:
        t=f['COLR']
        if t.version==0: S|={l.name for l in t.ColorLayers.get(n,[])}
        else:
            for r in t.table.BaseGlyphList.BaseGlyphPaintRecord if t.table.BaseGlyphList else []:
                if r.BaseGlyph==n:
                    q=r.Paint; L=t.table.LayerList.Paint[q.FirstLayerIndex:q.FirstLayerIndex+q.NumLayers] if q.Format==ot.PaintFormat.PaintColrLayers else [q]
                    for z in L: paint(z,x0,y0,K,S)
            if t.table.BaseGlyphRecordArray:
                for r in t.table.BaseGlyphRecordArray.BaseGlyphRecord:
                    if r.BaseGlyph==n: S|={l.LayerGlyph for l in t.table.LayerRecordArray.LayerRecord[r.FirstLayerIndex:r.FirstLayerIndex+r.NumLayers]}
    for z in S: scale(f,z,x0,y0,K)
    a,l=f['hmtx'][n]; dw=round((g.xMax-g.xMin)*(1-1/K))
    for z in S: b,_=f['hmtx'][z]; f['hmtx'][z]=(b+dw if b==a else b,f['glyf'][z].xMin if f['glyf'][z].numberOfContours else 0)
    f.save(P+'.t'); os.replace(P+'.t',P); print('done',P.split('/')[-1],len(S),'glyphs',g.xMin,g.yMin,g.xMax,g.yMax,f['hmtx'][n])
