"""inks everything a table of characters asks for: {code: (Wodewose record, Ringmend record)}"""
from parts import *; from proof import PR,sheet3
def inked(st,D,tag='rd'):
    out={}; by={}
    for c,r in D.items():
        if r['k']=='copy': out[c]=r['g']
        else: by.setdefault(r['cls'],[]).append(pack(c,r['ss'],r['adv'] or 1000,r['hs']))
    for cls,rs in by.items(): out.update(run(st,rs,PR[cls+st]+' AXIS=0',f"/tmp/{tag}{st}{cls}{__import__('os').environ.get('HAND','')}"))
    return out
