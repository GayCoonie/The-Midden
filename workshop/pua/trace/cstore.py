import numpy as np,csv
Z=np.load('/home/claude/w/pua/trace/pics.npz',allow_pickle=False); KEYS=[str(k) for k in Z['keys']]; INFO={k:v for k,v in zip(KEYS,Z['info'])}
BY={}
for k in KEYS: BY.setdefault(int(k.split('_')[1],16),k)
ROW={}
for r in csv.DictReader(open('/tmp/pua/cat/list2.csv')): ROW.setdefault(int(r['codepoint'],16),r)
K=.4; BASE=1150*K      # pixels to the unit; row of the base line in the picture
FULL={'Block Elements Appendix','Kreative Compatibility','Visual Font Metrics','Glyph Components','Test Glyphs'}
def pic(c,clean=True):
    """the picture; pieces of the neighbours above and below that reach into the cell are taken off"""
    import cv2
    k=BY[c]; h,w=INFO[k][:2]; m=np.unpackbits(zz()[k])[:h*w].reshape(h,w).astype(bool)
    if not clean or ROW[c]['block'] in FULL or not (m[0].any() or m[-1].any()): return m
    n,L,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=8); edge={int(v) for v in np.unique(np.r_[L[0],L[-1]]) if v}; keep=[i for i in range(1,n) if i not in edge and st[i][4]>12]
    if not keep: return m
    return np.isin(L,keep)
_Z={}
def zz():
    """the pictures; every process opens the file for itself"""
    import os
    p=os.getpid()
    if p not in _Z: _Z.clear(); _Z[p]=np.load('/home/claude/w/pua/trace/pics.npz')
    return _Z[p]
