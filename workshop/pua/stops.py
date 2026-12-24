"""stops.py - the upright strokes that end a sentence in the scripts of India and its neighbours get room before them. Close behind ा the danda looked like a second stem, and readers took it for a letter.
room(font): moves each stroke to the right inside a wider cell, together with the forms that the rules of a script put in its place. tame.py calls it once per file; a file that has had it is marked in its danda's side bearing, so it does not run twice"""
STOPS={0x964:110,0x965:110,0x1c7e:80,0x1c7f:80,0xabeb:75,0xa9c8:34,0xa9c9:34,0x17d4:80,0x17d5:80,0x104a:70,0x104b:70,0xaaf0:70,0x11141:95,0x11142:95,0x1b5e:40,0x1b5f:40,0x1735:60,0x1736:60,0xa8ce:75,0xa8cf:75,0xa92f:60,0xaa5d:75,0xaa5e:75,0xaa5f:75,
       0x1aa8:60,0x1aa9:60,0x1c3b:60,0x1c3c:60,0x111c5:95,0x111c6:95,0x11238:80,0x11239:80,0x115c2:95,0x115c3:95,0x11641:95,0x11642:95,0x1144b:95,0x1144c:95}
def room(f):
    cm=f.getBestCmap(); G=f['glyf']; hm=f['hmtx'].metrics; name={cm[c]:r for c,r in STOPS.items() if c in cm and G[cm[c]].numberOfContours}; own={}
    if not name: return 0
    rules=type(f)(f.reader.file.name,lazy=True) if f.reader else f      # read from a copy, because a table that was opened gets packed again when the font is saved, and that takes minutes
    for _ in range(2):
        for l in rules['GSUB'].table.LookupList.Lookup if 'GSUB' in f else ():
            for t in l.SubTable:
                t=getattr(t,'ExtSubTable',t)
                if type(t).__name__=='SingleSubst': own.update({b:name.get(a) or own[a] for a,b in t.mapping.items() if (a in name or a in own) and b not in name and G[b].numberOfContours})
    n=0; todo={**name,**own}; used={c.glyphName for g in f.getGlyphOrder() if G[g].isComposite() for c in G[g].components}
    for g,r in todo.items():
        q=G[g]; w,l=hm[g]
        if l>45+r*.6 or w==0: continue      # has its room already
        if q.isComposite() or g in used: continue
        q.coordinates.translate((r,0)); q.recalcBounds(G); hm[g]=(w+r,l+r); n+=1
    return n
