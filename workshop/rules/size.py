import sys,os,collections
sys.path.insert(0,'/home/claude/w/code'); os.chdir('/home/claude/w/code')
from ucd import *
from fontTools.ttLib import TTFont
from fontTools import subset
import io
# per script: chars, glyphs reachable only through rules
import unicodedata
SC={}
for l in open('/home/claude/w/data/Scripts.txt',encoding='utf8'):
    l=l.split('#')[0].strip()
    if l:
        a,s=[x.strip() for x in l.split(';')]; r=a.split('..')
        for c in range(int(r[0],16),int(r[-1],16)+1): SC[c]=s
for name in ('liv','his'):
    p=f'/home/claude/w/out/sub/{name}.ttf'; cm=TTFont(p).getBestCmap(); by=collections.defaultdict(list)
    for c in cm: by[SC.get(c,'?')].append(c)
    print('#####',name)
    for s,cs in sorted(by.items(),key=lambda x:-len(x[1])):
        f=TTFont(p); o=subset.Options(); o.layout_features=['*']; o.drop_tables+=['glyf','loca','hmtx','post']; o.drop_tables=['post']; o.notdef_outline=True; o.glyph_names=False
        u=subset.Subsetter(o); u.populate(unicodes=cs+([0x25cc] if s not in('Common','Inherited') else [])); u.subset(f)
        gs=f['GSUB'].table if 'GSUB' in f else None; gp=f['GPOS'].table if 'GPOS' in f else None
        L=lambda t:len(t.LookupList.Lookup) if t and t.LookupList else 0
        fe=lambda t:sorted({r.FeatureTag for r in t.FeatureList.FeatureRecord}) if t and t.FeatureList else []
        print('%-24s chars %5d glyphs %5d GSUB %4d %s | GPOS %4d %s'%(s,len(cs),len(f.getGlyphOrder()),L(gs),' '.join(fe(gs)),L(gp),' '.join(fe(gp))),flush=True)
