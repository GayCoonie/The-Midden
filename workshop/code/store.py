"""store.py - find the pen paths of any character we already have, whatever store it lives in"""
import json,struct,numpy as np,os,glob
from functools import lru_cache
from fontTools.ttLib import TTFont
from outl import read_skb
from skb import S
O='/home/claude/w/out/'
def unpack(d):
    ns=struct.unpack_from('<H',d,18)[0]; adv=struct.unpack_from('<f',d,12)[0]; o=20; out=[]
    for _ in range(ns):
        k,s,e,fl,n,a=struct.unpack_from('<BBBBHf',d,o); o+=10; q=np.frombuffer(d,'<f4',3*n,o).reshape(-1,3); o+=12*n; out.append(S([tuple(map(float,p)) for p in q],k,s,e,fl,a))
    return adv,out
_sk={}; _cm={}
def skb(name):
    if name not in _sk: _sk[name]=read_skb(O+f'sk_{name}.skb')
    return _sk[name]
def cmap(name):
    if name not in _cm:
        t=TTFont(O+f'sub/{name}.ttf',lazy=True); ids={g:i for i,g in enumerate(t.getGlyphOrder())}; _cm[name]={c:ids[g] for c,g in t.getBestCmap().items()}
    return _cm[name]
ORDER=['NotoMusic','NotoSansSymbols2','NotoSansSymbols','NotoEmoji','liv','his','lgcx','NotoSansMono']
def get(c,where=None):
    for n in ([where] if where else ORDER):
        m=cmap(n)
        if c in m and m[c] in skb(n): return unpack(skb(n)[m[c]])
    return None
def bbox(ss):
    X=[];Y=[]
    for q in ss:
        r=q.p[0][2] if q.kind in(1,3) else 0
        for x,y,*_ in q.p: X+=[x-r,x+r]; Y+=[y-r,y+r]
    return tuple(round(v) for v in (min(X),min(Y),max(X),max(Y))) if X else None
