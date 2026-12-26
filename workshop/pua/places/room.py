"""room.py make            room.json {codepoint: [left, right]}: how much room signs between words, and narrow number signs, get at their sides. Print gives them far more than letters have; the finished fonts had set all of them as close as letters, so that a tick looked like a part of the next letter
   widen(font, note) lays it into a font (called by relay.py)"""
import json; F='/home/claude/par/fam/room.json'
def make():
    import pickle; rows=pickle.load(open('/home/claude/par/tmp/room.pkl','rb')); R={}      # (c, script, category, print room left, right (times .87), room now left, right, file)
    for c,sc,cat,l0,r0,l,r,_ in rows:
        if sc in('Zyyy','Zinh','Latn','Grek','Cyrl',None) and not 0x10100<=c<=0x10133 and not 0x101D0<=c<=0x101FC: continue
        if cat=='Po' or cat in('No','Nl'):
            a,b=min(l0,64),min(r0,64)
            if a-l>10 or b-r>10: R[c]=[max(a,l),max(b,r),cat]
    json.dump(R,open(F,'w')); print(len(R),'signs')
def widen(f,note=print):
    from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
    R=json.load(open(F)); cm=f.getBestCmap(); g=f['glyf']; h=f['hmtx'].metrics; used=set(); n=0; done=set()
    want={cm[int(c)]:v for c,v in R.items() if int(c) in cm}
    for nm in f.getGlyphOrder():
        q=g[nm]
        if q.isComposite():
            for k in q.components:
                if k.glyphName in want: used.add(k.glyphName)
    for nm,(l,r,cat) in want.items():
        if nm in used or nm in done: continue
        q=g[nm]; done.add(nm)
        if not q.numberOfContours: continue
        w=q.xMax-q.xMin
        if cat!='Po' and w>218: continue
        dl=max(0,round(l-q.xMin)) if q.xMin>-5 else 0; dr=max(0,round(r-(h[nm][0]-q.xMax)))
        if dl+dr<10: continue
        if q.isComposite():
            for k in q.components: k.x+=dl
        elif dl: q.coordinates.translate((dl,0)); 
        q.xMin+=dl; q.xMax+=dl; h[nm]=(h[nm][0]+dl+dr,q.xMin); n+=1
    note(n,'signs between words got more room;',len(used),'left alone because other signs use them'); return n
OUT_={'Hebr','Zyyy','Zinh','Latn','Grek','Cyrl','Hani','Hira','Kana','Hang','Bopo','Arab','Syrc','Mong','Phag','Egyp','Tibt'}
WEDGES={'Xpeo':53,'Ugar':53,'Xsux':28}      # signs made of single wedges: print keeps them far apart
def apart(f,note=print):
    """letters that consist of pieces side by side (Canadian syllables with a dot, Old Persian, number ticks): when the gap inside is as wide as the room between two letters, a piece looks like a part of the neighbour. They get so much room that the gap inside stays the narrower one. A letter that carries marks only gets it at its right side, so that the marks stay in place"""
    import collections; from fontTools import unicodedata as UD
    cm=f.getBestCmap(); g=f['glyf']; h=f['hmtx'].metrics; used=set(); base=set(); n=collections.Counter(); done=set()
    for nm in f.getGlyphOrder():
        q=g[nm]
        if q.isComposite(): used|={k.glyphName for k in q.components}
    for L in f['GPOS'].table.LookupList.Lookup:
        for t in L.SubTable:
            t=getattr(t,'ExtSubTable',t)
            if t.LookupType==4: base|=set(t.BaseCoverage.glyphs)
    for c,nm in cm.items():
        ch=chr(c); sc=UD.script(ch); aeg=0x10107<=c<=0x10133
        if nm in used or nm in done or not aeg and (sc in OUT_ or UD.category(ch)[0] not in 'LN'): continue
        q=g[nm]
        if not q.numberOfContours or not h[nm][0]: continue
        co,e,_=q.getCoordinates(g); a=0; I=[]
        for z in e: x=[p[0] for p in co[a:z+1]]; I.append((min(x),max(x))); a=z+1
        I.sort(); G=0; hi=I[0][1]
        for u,v in I[1:]: G=max(G,u-hi); hi=max(hi,v)
        l,r=I[0][0],h[nm][0]-hi
        if not(8<=l<=103 and 8<=r<=103): continue
        w=max(69 if aeg else WEDGES.get(sc,0),min(103,round(1.35*G)-16) if G>=20 else 0); dl=max(0,round(w-l)) if nm not in base else 0; dr=max(0,round(w-r)); done.add(nm)
        if dl+dr<8: continue
        if q.isComposite():
            for k in q.components: k.x+=dl
        elif dl: q.coordinates.translate((dl,0))
        q.xMin+=dl; q.xMax+=dl; h[nm]=(h[nm][0]+dl+dr,q.xMin); n['numbers' if aeg else sc]+=1
    note('more room beside letters made of pieces:',dict(n)); return sum(n.values())
if __name__=='__main__': make()
