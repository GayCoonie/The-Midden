"""unif.py - reads Unifont bitmaps"""
import json,numpy as np
U=json.load(open('/home/claude/w/data/unifont.json'))
def key(c):
    for k in (str(c),):
        if k in U: return k
def bm(c):
    h=U.get(str(c))
    if h is None: return None
    w=len(h)//4   # hex chars per row of 16 rows -> *4 px
    n=len(h)//16; a=np.zeros((16,n*4),np.uint8)
    for r in range(16):
        v=int(h[r*n:(r+1)*n],16)
        for x in range(n*4): a[r,x]=v>>(n*4-1-x)&1
    return a
def show(cs,per=8):
    out=[]
    for i in range(0,len(cs),per):
        rows=[bm(c) for c in cs[i:i+per]]
        out.append('  '.join('%-16X'%c for c in cs[i:i+per]))
        for r in range(16): out.append('  '.join(''.join('#' if v else '.' for v in (b[r] if b is not None else [])).ljust(16) for b in rows))
    return '\n'.join(out)
