"""mendall.py [STORE ...] - runs mend.py over every store whose pen paths were traced from finished outlines, and rewrites its sk_STORE.skb.
The paths as skel left them stay in out/premend, and every run starts from those, so it can be repeated. out/mended.json lists what was changed and how."""
import sys,json,os,time,random,shutil
from multiprocessing import Pool
from collections import Counter
from fontTools.ttLib import TTFont
from outl import polys,read_skb
from store import unpack
from skb import *
import mend as MD
O='/home/claude/w/out/'; PM=O+'premend/'
GID=['liv','his','NotoSerifTibetan','NotoSerifAhom','NotoSerifDogra','NotoSerifDivesAkuru','NotoSerifYezidi','NotoSerifToto','NotoSerifOldUyghur','NotoSerifMakasar','NotoSerifNPHmong','NotoSerifTodhri','NotoSerifOttomanSiyaq','NotoSansTamilSupplement','NotoSansDuployan','NotoSerifKhojki','NotoSansTifinagh','NotoSansSinhala','NotoSansSyriacWestern','NotoNaskhArabic','NotoSansSignWriting','NotoMusic','NotoZnamennyMusicalNotation','NotoSansSymbols2','NotoSansSymbols','NotoEmoji','NotoSansMono','xKirat','xGurung','xOlOnal','xBeria']
RAW={'xegy':'xegy','sealx':'seal','xkhi':'xkhi','xScheh':'xScheh','xMusic':'xMusic','xfLeg':'xfLeg','xfSym':'xfSym','xfChess':'xfChess'}      # stores kept by code point, with the outlines that were traced
def rawpolys(d):
    a,ss=unpack(d); return [[tuple(p) for p in q.p] for q in ss if q.kind==FILL]
def load(s):
    if not os.path.exists(PM+f'sk_{s}.skb'): os.makedirs(PM,exist_ok=True); shutil.copy2(O+f'sk_{s}.skb',PM+f'sk_{s}.skb')
    sk=read_skb(PM+f'sk_{s}.skb')
    if s in RAW:
        raw=read_skb(O+f'raw_{RAW[s]}.skb'); src=lambda i: rawpolys(raw[i]) if i in raw else None
    else:
        f=TTFont(O+f'sub/{s}.ttf'); gs=f.getGlyphSet(); od=f.getGlyphOrder(); k=1000/f['head'].unitsPerEm; src=lambda i: polys(gs,od[i],k)
    return sk,src
S_=None; USUAL=json.load(open('/home/claude/w/data/usual_width.json')) if os.path.exists('/home/claude/w/data/usual_width.json') else {}      # the stroke widths of the first run, which a new sample would only come near
def init(s):
    global S_; sk,src=load(s); ids=random.Random(1).sample(sorted(sk),min(90,len(sk))); S_=(s,sk,src,USUAL.get(s,{}).get('mend') or MD.usual([(src(i),unpack(sk[i])[1]) for i in ids]))
def work(ids):
    s,sk,src,rad=S_; o=[]
    for i in ids:
        ps=src(i)
        if not ps: continue
        adv,ss=unpack(sk[i]); tr=[]
        try: n=MD.mend(ps,ss,rad,trace=tr)
        except Exception as e: o.append((i,None,'error '+repr(e)[:80])); continue
        if n: o.append((i,pack(i,n,adv,seed=struct.unpack_from('<I',sk[i],4)[0]),tr[0]))
    return o,rad
if __name__=='__main__':
    want=sys.argv[1:] or GID+[s for s in RAW if s!='sealx'];      # seal_clean.py mends the seals itself, before seal_fix.py puts them on the em
    M=json.load(open(O+'mended.json')) if os.path.exists(O+'mended.json') else {}; t0=time.time()
    for s in want:
        sk,_=load(s); ids=sorted(sk); ch=[ids[i:i+150] for i in range(0,len(ids),150)]
        with Pool(2,init,(s,)) as p: R=p.map(work,ch,chunksize=1)
        new={}; how={}; err=[]
        for o,rad in R:
            for i,d,h in o:
                if d is None: err.append((i,h))
                else: new[i]=d; how[i]=h
        write_skb(O+f'sk_{s}.skb',[new.get(i,sk[i]) for i in sk]); M[s]={str(i):h for i,h in how.items()}; json.dump(M,open(O+'mended.json','w'),default=float)
        print(f'{s}: {len(new)} of {len(sk)} mended, usual half width {R[0][1]:.1f}',Counter(x[0] for h in how.values() for x in h).most_common(),'errors',err[:3],round(time.time()-t0),flush=True)
