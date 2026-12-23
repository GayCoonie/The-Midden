"""rewrites docs/licence-by-range.csv: characters that sit in a file whose whole content is free carry the whole choice; the last column marks the ones whose shape was read off a picture of an OFL font"""
import csv,sys
from collections import Counter
from fontTools.ttLib import TTFont
FREE='OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0'; vols=sys.argv[1].split(','); p='docs/licence-by-range.csv'
rows=list(csv.reader(open(p,encoding='utf8',newline=''))); head=rows[0][:6]+['the note on shapes in LICENSING.md applies']; out=[]; tot=Counter(); fl=Counter()
have={F:set().union(*(TTFont(f'fonts/{F}{v}.ttf',lazy=True).getBestCmap() for v in vols)) for F in ('Wodewose','Ringmend')}
from itertools import groupby
sys.path.insert(0,'/home/claude/w/code'); from ucd import GRAPHIC
G=sorted(GRAPHIC)
from bisect import bisect_left,bisect_right
for r in rows[1:]:
    F,a,b,n,l,s=r[:6]; cs=G[bisect_left(G,int(a[2:],16)):bisect_right(G,int(b[2:],16))]; assert len(cs)==int(n),(r,len(cs))
    for k,g in groupby(cs,key=lambda c:l=='OFL-1.1' and c in have[F]):
        g=list(g); lic=FREE if k else l; out.append([F,'U+%04X'%g[0],'U+%04X'%g[-1],str(len(g)),lic,s,'yes' if k else '']); tot[F,lic]+=len(g)
        if k: fl[F,s]+=len(g)
with open(p,'w',encoding='utf8',newline='') as f: csv.writer(f,lineterminator='\n').writerows([head]+out)
print(tot); print(fl); print(len(rows)-1,'->',len(out))
