"""ucd.py - Unicode 18 tables"""
import re,json
B='/home/claude/w/data/'
NAME={};CAT={};DEC={};CCC={}
_p=None
for l in open(B+'UnicodeData.txt',encoding='utf8'):
    p=l.rstrip('\n').split(';'); c=int(p[0],16)
    if p[1].endswith(', First>'): _p=(c,p); continue
    if p[1].endswith(', Last>'):
        for k in range(_p[0],c+1): NAME[k]=p[1][1:-7]; CAT[k]=p[2]
        continue
    NAME[c]=p[1]; CAT[c]=p[2]; CCC[c]=int(p[3])
    if p[5]: DEC[c]=p[5]
GRAPHIC=sorted(c for c,v in CAT.items() if v[0] in 'LMNPS' or v=='Zs')
FORMAT=sorted(c for c,v in CAT.items() if v in('Cf','Zl','Zp'))
GSET=set(GRAPHIC)
BLOCKS=[]
for l in open(B+'Blocks.txt'):
    m=re.match(r'([0-9A-F]+)\.\.([0-9A-F]+); (.*)',l)
    if m: BLOCKS.append((int(m[1],16),int(m[2],16),m[3].strip()))
import bisect
_s=[b[0] for b in BLOCKS]
def block(c):
    i=bisect.bisect_right(_s,c)-1
    return BLOCKS[i][2] if i>=0 and BLOCKS[i][0]<=c<=BLOCKS[i][1] else None
def in_block(n):
    for a,b,m in BLOCKS:
        if m==n: return [c for c in range(a,b+1) if c in GSET]
    raise KeyError(n)
