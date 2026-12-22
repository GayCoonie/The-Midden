"""handfix.py - single corrections to traced stores, after mendall.py and whole.py. Starts from out/prewhole for Dives Akuru, so it can be run again.
 1. U+2B41 and U+2B49: the math font draws both with the same tilde. The names and Unicode's chart ask for the mirror images of U+2972 and U+2B47.
 2. U+0E90 (Lao pali ttha) had the shape of the digit seven.
 3. U+11937 (Dives Akuru vowel sign ai) and its ligatures: the source font leaves the gap for a second e-loop but never draws it."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import os,shutil
from fontTools.ttLib import TTFont
from store import O,cmap,unpack,bbox
from outl import read_skb
from skb import *
sk=read_skb(O+'sk_liv.skb'); cm=cmap('liv')
for c,like in ((0x2B41,0x2972),(0x2B49,0x2B47)):
    a,ss=unpack(sk[cm[like]]); i=cm[c]; o=[]
    for q in ss:
        P=[(a-x,y,w) for x,y,w in q.p]; P=P[::-1] if q.kind==FILL else P; o.append(S(P,q.kind,q.st,q.en,q.fl,q.ang))
    sk[i]=pack(i,o,a)
a,ss=unpack(sk[cm[0xE94]]); q=max(ss,key=lambda q:len(q.p)); x,y,w=q.p[-1]; assert y<60 and x>450,(x,y)      # Lao pali ttha is the round do with a long tail; the source font drew the digit seven there
sk[cm[0xE90]]=pack(cm[0xE90],[S(z.p if z is not q else q.p+[(x,y-40*i,w) for i in range(1,5)]+[(x+2,y-178,w)],z.kind,z.st,z.en,z.fl,z.ang) for z in ss],a)
write_skb(O+'sk_liv.skb',list(sk.values())); print('mirrored 2B41 2B49, drew E90')
D='NotoSerifDivesAkuru'; PW=O+f'prewhole/sk_{D}.skb'
if not os.path.exists(PW): os.makedirs(O+'prewhole',exist_ok=True); shutil.copy2(O+f'sk_{D}.skb',PW)      # first run: the store as mendall.py left it
sk=read_skb(PW); od=TTFont(O+f'sub/{D}.ttf',lazy=True).getGlyphOrder(); e=unpack(sk[od.index('u11935')])[1]; n=0
for i,g in enumerate(od):
    if g=='u11937' or '_u11937' in g:
        a,ss=unpack(sk[i]); sk[i]=pack(i,ss+[S([(x+350,y,w) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in e],a); n+=1
write_skb(O+f'sk_{D}.skb',list(sk.values())); print('second loop added to',n)
