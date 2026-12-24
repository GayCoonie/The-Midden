"""pens.py WS STYLE [--level STORE ...] - which pen writes which letter. Writes WS/out/pens.json, which reink.py reads.
Without --level: letters with small loops (LOO) and letters written leg by leg (ZIG) from newlines/apply.py, and for the blackletter the softer pen (SOF) for scripts with small or dense letters, or whose dots and points matter.
With --level: one hand, one thickness. The pen program picks one weight for a whole letter from its tightest spot, so a small loop could make a whole letter thin beside its neighbours. Letters that came out clearly thinner than their script are tried with pens that care less about that spot (LV1 to LV3). The one nearest to the script is kept, if no white space closes and no piece falls off. Run reink.py before and after"""
import sys,os,json,re,pickle,collections; WS,ST=sys.argv[1:3]; sys.path[:0]=[WS+'/code','/home/claude/w/pua']; os.chdir(WS+'/code')
import numpy as np,cv2; from multiprocessing import Pool
from outl import read_skb; from store import O; from skb import read_oub,run; import own; from ucd import CAT,block
W=pickle.load(open('/home/claude/w/out/where.pkl','rb')); F=O+'pens.json'; PEN=dict(re.findall(r'^(\w+)="([^"]*)"',open('params.sh').read(),re.M))
SOFT={'Olck','Nkoo','Mong','Cher','Cans','Sinh','Khmr','Thai','Laoo','Mtei','Hebr','Arab','Syrc','Thaa','Taml','Mymr','Lana','Tibt','Talu','Tale','Tavt','Adlm','Rohg','Mand','Samr','Vaii','Lisu','Tfng','Bali','Java','Limb','Lepc'}
STORES=['liv','his','NotoSerifTibetan','NotoSerifAhom','NotoSerifDogra','NotoSerifDivesAkuru','NotoSerifYezidi','NotoSerifToto','NotoSerifOldUyghur','NotoSerifMakasar','NotoSerifNPHmong','NotoSerifTodhri','NotoSerifOttomanSiyaq','NotoSansTamilSupplement','NotoSerifKhojki','NotoSansTifinagh','NotoSansSinhala','NotoSansSyriacWestern','NotoNaskhArabic','xKirat','xGurung','xOlOnal','xBeria','xScheh']
NOT={'Mathematical Alphanumeric Symbols','Arabic Mathematical Alphabetic Symbols','Letterlike Symbols','Arabic Presentation Forms-A','Arabic Presentation Forms-B','Bamum Supplement'}
def scripts(s,keys):
    """{number: script}, {number: character}"""
    inv={}
    for c,(n,k) in W.items():
        if n==s: inv.setdefault(k,c)
    if os.path.exists(O+f'sub/{s}.ttf'): P=own.Part(0,s,[c for c,(n,_) in W.items() if n==s]); sc={i:P.seen.get(n) for i,n in enumerate(P.order)}
    else: sc={}
    for k in keys:
        if not sc.get(k) and k in inv: sc[k]=own.scr(inv[k])
    return sc,inv
def width(g):
    a=per=0.; s=0; P=np.stack([g.x,g.y],1).astype(float)
    for e in g.ends: q=P[s:int(e)+1]; s=int(e)+1; r=np.roll(q,-1,0); a+=float((q[:,0]*r[:,1]-r[:,0]*q[:,1]).sum())/2; per+=float(np.hypot(*(r-q).T).sum())
    return 2*abs(a)/max(per,1)
def form(g,f=.2):
    """pieces and white spaces, crumbs and slits not counted"""
    x0,y0=int(g.x.min())-20,int(g.y.min())-20; im=np.zeros((int((g.y.max()-y0+20)*f)+2,int((g.x.max()-x0+20)*f)+2),np.uint8); s=0; L=[]
    for e in g.ends: L.append(np.round((np.stack([g.x[s:e+1]-x0,g.y[s:e+1]-y0],1))*f*16).astype(np.int32)); s=int(e)+1
    cv2.fillPoly(im,L,255,shift=4); n,_,st,_=cv2.connectedComponentsWithStats(im,connectivity=8); m,_,su,_=cv2.connectedComponentsWithStats(255-im,connectivity=4); return sum(1 for i in range(1,n) if st[i][4]>14),sum(1 for i in range(1,m) if su[i][4]>9),float((255-im>0).sum())
def main():
    if '--level' not in sys.argv:
        N=json.load(open('/home/claude/w/out/newpens.json')); J={s:{} for s in N}
        if WS.endswith('goth'):
            for s in STORES:
                sk=read_skb(O+f'sk_{s}.skb'); sc,_=scripts(s,sk); J[s]={str(k):'SOF' for k in sk if sc.get(k) in SOFT}
        for s,d in N.items(): J[s]|=d
        json.dump(J,open(F,'w')); print({s:dict(collections.Counter(d.values())) for s,d in J.items()}); return
    J=json.load(open(F))
    for s in sys.argv[sys.argv.index('--level')+1:] or STORES:
        G={k:g for k,g in read_oub(O+f'{ST}_{s}.oub') if len(g.x)}; sc,inv=scripts(s,G); w={k:width(g) for k,g in G.items()}; by=collections.defaultdict(list); d=J.setdefault(s,{})
        lead={}; last=None
        for k in sorted(G):
            if k in inv: last=block(inv[k])
            lead[k]=last
        ok={k for k in G if sc.get(k) and max(np.ptp(G[k].x),np.ptp(G[k].y))>260 and not(k in inv and (CAT.get(inv[k],'')[:1] in 'PSMZ' or block(inv[k]) in NOT)) and lead[k] not in NOT}
        for k in ok:
            if k in inv: by[sc[k]].append(w[k])
        med={b:float(np.median(v)) for b,v in by.items() if len(v)>7}; thin=[k for k in ok if sc[k] in med and w[k]<.85*med[sc[k]] and d.get(str(k)) not in('LOO',)]
        sk=read_skb(O+f'sk_{s}.skb'); best={}; k0={k:form(G[k]) for k in thin}
        jobs=[(p,thin[i::4],i) for p in('LV1','LV2','LV3') for i in range(4) if thin[i::4]]
        global job
        def job(a):
            p,ks,i=a; R=run(ST,[sk[k] for k in ks],PEN[p+ST]+' AXIS=0',f'/tmp/lv_{os.path.basename(WS)}{s}{p}{i}','./brush'); return [(k,p,width(R[k]),form(R[k])) for k in ks if len(R[k].x)]
        with Pool(4) as pool: res=[x for l in pool.map(job,jobs) for x in l]
        for k,p,v,f in res:
            if f[0]>k0[k][0] or f[1]!=k0[k][1] or v<w[k]*1.05: continue
            e=abs(v/med[sc[k]]-1)
            if k not in best or e<best[k][0]: best[k]=(e,p)
        for k,(e,p) in best.items(): d[str(k)]=p
        print(s,'thin',len(thin),'thicker now',len(best),dict(collections.Counter(p for _,p in best.values())),flush=True)
    json.dump(J,open(F,'w'))
main()
