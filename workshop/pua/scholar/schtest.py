"""schtest.py FONT... - every character of the Scholar set there and inked, texts come out whole, ss20 gives the Greek"""
import sys; sys.path[:0]=['/home/claude/w/pua/scholar']
from fontTools.ttLib import TTFont; import uharfbuzz as hb
from plan_tab import CSVN,WIKI; import greek_list as GR
W=WIKI|set(CSVN)|GR.ALL
for p in sys.argv[1:]:
    f=TTFont(p); cm=f.getBestCmap(); g=f['glyf']; miss=sorted(c for c in W if c not in cm); empty=[c for c in W if c in cm and not g[cm[c]].numberOfContours]; F=hb.Font(hb.Face(hb.Blob.from_file_path(p))); go=f.getGlyphOrder()
    def sh(s,ft={}): b=hb.Buffer(); b.add_str(s); b.guess_segment_properties(); hb.shape(F,b,ft); return [go[i.codepoint] for i in b.glyph_infos],[(q.x_offset,q.y_offset) for q in b.glyph_positions]
    texts=['Hwæt! We Gardena in geardagum, þeodcyninga þrym gefrunon','Μῆνιν ἄειδε θεὰ Πηληϊάδεω Ἀχιλῆος','ⲁⲛⲟⲕ ⲡⲉ','въ начѧлѣ бѣ слово','q\uF1CC ẽ m̄ ꝑ ꝓ ꝗ ⁊ ꝯ','\uE1B8\uEAF0\uEAF2\uEAF3']
    from fontTools.pens.recordingPen import DecomposingRecordingPen as RP
    gs=f.getGlyphSet()
    def out(n): q=RP(gs); gs[n].draw(q); return q.value
    dup=[hex(c) for c in(0xE1B8,0xEAF0,0xEAF2,0xEAF3) if out(cm[c])==out(sh(chr(c),{'ss20':True})[0][0])]
    if dup: print('ss20 gives the same shape:',dup)
    nd=[t for t in texts if '.notdef' in sh(t)[0]]; a=sh(texts[-1])[0]; b=sh(texts[-1],{'ss20':True})[0]
    print(p.split('/')[-1],f['name'].getDebugName(4),f['name'].getDebugName(5),len(go),'glyphs',len(cm),'characters, set',len(W)-len(miss),'of',len(W),'empty',['%X'%c for c in empty],'broken texts',nd,'ss20',a!=b and all(x!=y for x,y in zip(a,b)),'MUFI missing',[hex(c) for c in miss if c in WIKI|set(CSVN)])
