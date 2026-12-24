"""bases.py SET - the smallest list of drawings that is still missing"""
import sys; from allcode import *
D,miss=plan(); s=sys.argv[1]; v=[n.split('-',1)[1] for n in miss if n.split('-')[0]==s]; V=set(v)
def par(n):
    a=n.split('_')
    for i in range(len(a)-1,0,-1):
        p='_'.join(a[:i])
        if p in V or p in B: 
            return p
    return None
top=[n for n in v if par(n) is None]
ch={}
for n in v:
    p=par(n)
    if p: ch.setdefault(p,[]).append(n)
for n in sorted(set(top)|set(ch)): print(n+(' ['+' '.join(c[len(n)+1:] for c in ch.get(n,[]))+']' if n in ch else ''),end='; ')
