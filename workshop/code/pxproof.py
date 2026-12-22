if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import sys; from px2path import *; from skb import *; from ucd import *
pr=dict(l.strip().split('=',1) for l in open('params.sh') if '=' in l and l[0]!='#')
blocks=sys.argv[2].split(','); out=sys.argv[1]; cs=[c for b in blocks for c in in_block(b)]
import json; L=set(json.load(open('/home/claude/w/out/left.json'))); cs=[c for c in cs if c in L]
o={}
G=[glyph(c) for c in cs]; print(len(cs),len([g for g in G if g is None]))
rows=[]
import numpy as np
for st in 'WR':
    o=run(st,[pack(i+1,g[1],max(g[0],560) if g[0]<600 else g[0],fine=0) for i,g in enumerate(G) if g],pr['SCR'+st].strip('"'))
    v=[o[i+1] for i,g in enumerate(G) if g]; n=26
    rows.append([v[i:i+n] for i in range(0,len(v),n)])
R=[]
for a,b in zip(*rows): R+= [a,b]
sheet(R,out,size=84,w=1500,lead=1.12)
