"""finish.py FONT - last touches on a finished main file: the Hangul fillers are blanks (they showed a box), the description of the family"""
import sys; from fontTools.ttLib import TTFont; from fontTools.ttLib.tables import _g_l_y_f
p=sys.argv[1]; f=TTFont(p,recalcBBoxes=False,recalcTimestamp=False); cm=f.getBestCmap(); gl=f['glyf']; n=0
for c,a in {0x115f:0,0x1160:0,0x3164:1000,0xffa0:500}.items():
    g=cm.get(c)
    if not g or sum(1 for x in cm.values() if x==g)>1: print('skipped',hex(c),g); continue
    e=_g_l_y_f.Glyph(); e.numberOfContours=0; e.data=b''; gl.glyphs[g]=e; f['hmtx'].metrics[g]=(a,0); n+=1
if len(sys.argv)>2:
    for r in f['name'].names:
        if r.nameID==10 and 'turned feet, round open bodies' in r.toUnicode(): r.string=r.toUnicode().replace('turned feet, round open bodies','blunt stems, sharp shoulders, after the first page of the Beowulf manuscript')
f.save(p); print(p,'blanks',n)
