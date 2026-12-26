"""mendbars.py [STORE ...] - puts the short bars, sharp corners and stroke ends that the stored pen paths had lost back into out/sk_STORE.skb, for all our fonts.
lost.py, lostkinds.py and drops.py find them by laying each path over the plain letter, bars.py mends a path. The paths from before stay in out/prebars, so this can run again. Writes changed.json: {store: [numbers]}"""
import sys,os,json,shutil,collections; sys.path[:0]=['/home/claude/w/pua/repair','/home/claude/w/code']
from multiprocessing import Pool
from skb import write_skb; from outl import read_skb; import paths,bars
O=paths.O; PRE=O+'prebars/'
def one(a):
    s,k,r=a
    try: return k,bars.mend(s,k,r)
    except Exception as e: return k,e
def main(stores):
    os.makedirs(PRE,exist_ok=True); out={}; F='/home/claude/w/pua/repair/changed.json'
    if os.path.exists(F): out=json.load(open(F))
    with Pool(4) as p:
        for s in stores:
            q=PRE+f'sk_{s}.skb'
            if not os.path.exists(q): shutil.copy2(O+f'sk_{s}.skb',q)
            sk=read_skb(q); skip=paths.written(s); R=dict(p.map(one,[(s,k,r) for k,r in sk.items() if k not in skip],chunksize=100)); bad={k:v for k,v in R.items() if isinstance(v,Exception)}; new={k:v for k,v in R.items() if v is not None and k not in bad and v!=sk[k]}
            sk.update(new); t=O+f'sk_{s}.new'; write_skb(t,list(sk.values())); os.replace(t,O+f'sk_{s}.skb'); out[s]=sorted(new); c=collections.Counter(bars.SCRIPT.get(s,{}).get(str(k)) for k in new); print(s,len(new),'of',len(sk),'mended',len(bad),'failed',list(bad.items())[:2],c.most_common(14),flush=True)
    json.dump(out,open(F,'w')); print(sum(map(len,out.values())),'in all')
if __name__=='__main__': main(sys.argv[1:] or [s for s in paths.GIDS if s!='NotoSansSignWriting'])
