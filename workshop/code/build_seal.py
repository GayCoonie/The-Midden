"""build_seal.py - Small Seal: the Kaiyuan tracings (OFL) of Chen Changzhi's 1873 Shuowen become even-width pen paths."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import os,re,sys,random,subprocess,struct,json
import numpy as np
from fontTools.svgLib.path import parse_path
from fontTools.pens.transformPen import TransformPen
from outl import *; from skb import *
D='/home/claude/w/src/ky/glyphs/'; O='/home/claude/w/out/'
recs=[]
for f in sorted(os.listdir(D)):
    if not f.endswith('.svg'): continue
    c=int(f[1:-4],16); t=open(D+f).read(); p=Flat(None,1.0)
    for d in re.findall(r'<path[^>]* d="([^"]+)"|<path d="([^"]+)"',t): parse_path(d[0] or d[1],TransformPen(p,(1,0,0,-1,0,0)))
    q=[[(x,y,1.0) for x,y in r] for r in p.c if len(r)>2]
    if q: recs.append((c,q,1000))
print(len(recs))
from build_extra_rref import rref
rr=rref(recs,160); print('rref',rr)
write_skb(O+'raw_seal.skb',[packpoly(c,q,a,rr,4) for c,q,a in recs]); subprocess.run(['./skel',O+'raw_seal.skb',O+'sk_seal.skb','SM=0.9','PRUNE=1.7'],check=True)
