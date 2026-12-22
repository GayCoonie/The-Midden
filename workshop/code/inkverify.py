"""inkverify.py [--fix] [STORE ...] - is every inked outline really made from the pen path that is in the store now? Inks all of them again, in both styles, and compares the bytes.
reink.py only looks at what changed since it last ran, so a store that is rewritten while it runs can end up with old ink. It happened once (Ringmend's chant signs). --fix puts the right ink in."""
import sys,time,json,os,pickle
from multiprocessing import Pool
from reink import *
def pars(st,s,sk,ch):
    """groups of glyphs and the settings each is inked with, as reink.job does it"""
    if CLASS[s]!='GEO': return [(ch,P[CLASS[s]+st]+' AXIS=0')]
    K={int(c):{'sign':'SYM','people':'SYM','letter':'SCR'}.get(v,'LEG') for c,v in json.load(open(O+'geo_kind.json')).items()}; return [([k for k in ch if K[k]==c],P[c+st]+' AXIS=0') for c in sorted({K[k] for k in ch})]
def check(a):
    st,s,out,ks,par,part=a; sk=read_skb(O+f'sk_{s}.skb'); new=ink(st,[sk[k] for k in ks],par,f'v{out}{part}'); old=dict(records(O+f'{st}_{out}.oub')[1]); return st,s,out,len(ks),{k:new[k] for k in ks if new[k]!=old.get(k)}
if __name__=='__main__':
    A=sys.argv[1:]; fix='--fix' in A; want=[a for a in A if a[0]!='-'] or sorted(CLASS,key=lambda s:os.path.getsize(O+f'sk_{s}.skb') if os.path.exists(O+f'sk_{s}.skb') else 0); J=[]; t=time.time(); BAD={}
    eg=dict(records(O+'W_egbase.oub')[1]) if os.path.exists(O+'W_egbase.oub') else {}
    for s in want:
        if not os.path.exists(O+f'sk_{s}.skb'): print('no store',s); continue
        sk=read_skb(O+f'sk_{s}.skb'); ks=[k for k in sk if not(s=='his' and k in eg)]
        for st in 'WR':
            for i,(g,par) in enumerate(pars(st,s,sk,ks)):
                for j in range(0,len(g),6000): J.append((st,s,s,g[j:j+6000],par,f'{i}_{j}'))
            if s in COLOR: J.append((st,s,COLOR[s],ks,P[CLASS[s]+st],'ax'))
    n=0
    with Pool(2) as p:
        for st,s,out,k,bad in p.imap_unordered(check,J,chunksize=1):
            n+=k
            if bad: BAD.setdefault((st,out),{}).update(bad); print(f'{time.time()-t:6.0f} {st} {out}: {len(bad)} of {k} differ',list(bad)[:8],flush=True)
    print('compared',n,'inked outlines in',len(J),'jobs | differ',sum(len(b) for b in BAD.values()),{f'{a}_{b}':len(v) for (a,b),v in BAD.items()},f'{time.time()-t:.0f} s',flush=True)
    if fix:
        for (st,out),bad in BAD.items():
            s=next((k for k,v in COLOR.items() if v==out),out); print('fixed',st,out,splice(O+f'{st}_{out}.oub',bad,set(read_skb(O+f'sk_{s}.skb'))),flush=True)
        for s in {next((k for k,v in COLOR.items() if v==out),out) for _,out in BAD}: pickle.dump(digests(O+f'sk_{s}.skb'),open(M+s+'.md5','wb'))
    print('VERIFYDONE',flush=True)
