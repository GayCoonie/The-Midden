"""mtest.py FAM DIR - checks of the finished music file: loads, every name there, boxes in the JSON are those of the drawings, raising and lowering, older addresses, colliders"""
import sys,json,uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen
from PIL import ImageFont
from names import CODE,N
fam,d=sys.argv[1:3]; p=f'{d}/{fam} Music.otf'; f=TTFont(p); J=json.load(open(f'{d}/{fam} Music.json')); cm=f.getBestCmap(); gs=f.getGlyphSet(); hm=f['hmtx'].metrics; bad=[]
miss=[n for n,c in CODE.items() if c not in cm]
for n,b in J['glyphBBoxes'].items():
    g=cm[CODE[n]]; q=BoundsPen(gs); gs[g].draw(q); w=q.bounds
    if w is None or max(abs(w[0]/250-b['bBoxSW'][0]),abs(w[1]/250-b['bBoxSW'][1]),abs(w[2]/250-b['bBoxNE'][0]),abs(w[3]/250-b['bBoxNE'][1]))>.012: bad.append((n,w,b))
    if abs(hm[g][0]/250-J['glyphAdvanceWidths'][n])>.003: bad.append((n,'adv'))
F=hb.Font(hb.Face(hb.Blob.from_file_path(p)))
def sh(s): b=hb.Buffer(); b.add_str(s); b.guess_segment_properties(); hb.shape(F,b); return [(f.getGlyphName(i.codepoint),q.y_offset,q.x_advance) for i,q in zip(b.glyph_infos,b.glyph_positions)]
print(fam,'names',len(CODE),'missing',miss,'| wrong boxes',len(bad),bad[:4]); print('raised',sh('\uEB93\uE0A4\uEB98\uE0A4\uE09E\uE084\uE09F\uE088')); print('U+1D11E is',cm.get(0x1D11E),'U+266F',cm.get(0x266F),'U+1D13D',cm.get(0x1D13D)); im=ImageFont.truetype(p,100); print('freetype',im.getname(),im.getbbox('\uE050'))
print({n:J['glyphsWithAnchors'].get(n) for n in('noteheadBlack','noteheadHalf','noteheadXBlack','accidentalFlat','accidentalSharp','flag8thUp','flag8thDown','flag16thUp','wiggleTrill','dynamicForte')})
