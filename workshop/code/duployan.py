"""duployan.py - the one file that stays under the OFL alone: Duployan shorthand. Its joining rules are those of Noto Sans Duployan, because rules of our own got only two thirds of random words right.
It is cut out of the Signs file of version 1.100. Usage: duployan.py OLD_SIGNS.ttf STYLE OUT.ttf"""
import sys
from fontTools import subset
from fontTools.ttLib import TTFont
FAM={'W':'Wodewose','R':'Ringmend'}; VER='1.200'
def make(src,st,out):
    f=TTFont(src,recalcTimestamp=False); cm=f.getBestCmap(); want=[c for c in cm if 0x1bc00<=c<=0x1bcaf or c in(0x20,0xa0,0x2d,0x200b,0x200c,0x200d,0x25cc,0x2620,0x271d)]
    o=subset.Options(); o.layout_features=['*']; o.layout_scripts=['*']; o.name_IDs=['*']; o.name_legacy=True; o.name_languages=['*']; o.notdef_outline=True; o.glyph_names=False; o.recalc_bounds=True; o.drop_tables=['DSIG']
    s=subset.Subsetter(o); s.populate(unicodes=want); s.subset(f); n=f['name']; fam=FAM[st]+' Duployan'
    for r in list(n.names):
        t=r.toUnicode(); u=t.replace(FAM[st]+' Signs',fam).replace(FAM[st]+'Signs',FAM[st]+'Duployan').replace('1.100',VER)
        if r.nameID==0: u=f'Copyright 2026 The {FAM[st]} Project Authors (Coonie). The letter shapes and the joining rules come from Noto Sans Duployan, Copyright 2022 The Noto Project Authors (https://github.com/notofonts/duployan).'
        if u!=t: n.setName(u,r.nameID,r.platformID,r.platEncID,r.langID)
    f['head'].fontRevision=float(VER); f.save(out); return f
if __name__=='__main__':
    f=make(*sys.argv[1:4]); print(sys.argv[3],len(f.getGlyphOrder()),'glyphs',len(f.getBestCmap()),'characters',{r.nameID:r.toUnicode()[:90] for r in f['name'].names})
