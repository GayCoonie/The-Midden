"""turnpen.py WS STORE ... - letters whose strokes all run along the nib would be nothing but hairlines (Buginese ka, Old Hungarian nothing but a slash). The scribe turns the pen for them, as for Thaana.
Looks at the inked width: only letters thinner than half of their script are changed. Prints what it turned"""
import sys,os,math,pickle,collections; WS=sys.argv[1]; sys.path[:0]=[WS+'/code']; os.chdir(WS+'/code')
import numpy as np
from outl import read_skb; from skb import *; from store import O,unpack; from ucd import block,CAT
W=pickle.load(open(O+'where.pkl','rb')); NIBANG=math.radians(32)
def along(ss):
    """0: every stroke runs along the nib. 1: across it"""
    a=t=0.
    for s in ss:
        if s.kind!=STROKE or s.ang<900: return 9.
        for p,q in zip(s.p,s.p[1:]): l=math.hypot(q[0]-p[0],q[1]-p[1]); a+=l*abs(math.sin(math.atan2(q[1]-p[1],q[0]-p[0])-NIBANG)); t+=l
    return a/t if t else 9.
if __name__=='__main__':
    for s in [a for a in sys.argv[2:] if a!='--dry']:
        q=f'{WS}/out/sk_{s}.skb'; sk=read_skb(q); inv=collections.defaultdict(list); [inv[k].append(c) for c,(n,k) in W.items() if n==s]; done=[]
        for k,r in sk.items():
            adv,ss=unpack(r)
            if not ss or (k in inv and all(CAT[c][0]!='L' for c in inv[k])) or (k not in inv): continue
            v=along(ss)
            if v<.31 and not any(block(c).startswith(('Egyptian','Arabic Pres','Kana')) for c in inv[k]):
                for x in ss: x.ang=-20
                import struct; sk[k]=pack(k,ss,adv,struct.unpack_from('<f',r,8)[0]); done.append((round(v,2),chr(inv[k][0])))
        os.path.exists(q) and '--dry' not in sys.argv and (os.remove(q),write_skb(q,list(sk.values()))); print(s,len(done),done)
