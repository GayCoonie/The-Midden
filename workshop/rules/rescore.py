import glob; from auto import *
def one(p):
    n,sc=os.path.basename(p)[:-5].rsplit('_',1)
    try: o=again(n,sc); r=rate(o,o); return n,sc,r,len(o.exam[2]),o.nr()
    except Exception as e: return n,sc,(9,repr(e)[:80]),0,0
from multiprocessing import Pool as MP
P=[f'/home/claude/w/rules/sol/{a.replace(":","_")}.json' for a in sys.argv[1:]] or [p for p in glob.glob('/home/claude/w/rules/sol/*.json') if 'znam' not in p and 'Sgnw' not in p]
with MP(3) as m:
    for r in sorted(m.imap_unordered(one,P,1),key=lambda r:r[2]): print(*r)
