"""upright.py - signs that turn in vertical text: the long vowel mark, dashes that wave, and brackets that have no ready vertical character.
The pen path is turned and inked anew, so the nib keeps its slant. Writes out/sk_upright.skb."""
from outl import read_skb
from store import O,unpack
from skb import S,pack,write_skb
TURN=(0x30fc,0x3018,0x3019,0x301a,0x301b,0x301c,0x301d,0x301e,0x301f,0x3030,0x30a0,*range(0xfe59,0xfe5f),0xff5f,0xff60)
if __name__=='__main__':
    sk=read_skb(O+'sk_kana.skb'); R=[]
    for c in TURN: a,ss=unpack(sk[c]); R.append(pack(c,[S([(120+y,880-x,w) for x,y,w in z.p],z.kind,z.st,z.en,z.fl,z.ang if z.ang==999 else z.ang-90) for z in ss],a))
    write_skb(O+'sk_upright.skb',R); print('signs turned for vertical text',len(R))
