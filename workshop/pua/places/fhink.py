"""fhink.py [STORE ...] - writes every stored pen path with Fieldhand's pen: out/sk_STORE.skb -> out/F_STORE.oub, already in the size it has in Fieldhand.
Only what Fieldhand lacks is inked from stores that are looked up by character; stores with joined forms are inked whole."""
import sys,os,struct,time,pickle,subprocess,json
sys.path.insert(0,'/home/claude/par/fam'); import classes as K, ownline, zig, hand, crowded
from multiprocessing import Pool
import numpy as np
from outl import read_skb; from store import unpack
from skb import pack
O='/home/claude/par/out/'; T='/tmp/fh/'; os.makedirs(T,exist_ok=True); ENV=dict(os.environ,LIB98='/home/claude/par/out/lib98.bin'); EXE='/home/claude/par/brushf'
W=pickle.load(open(O+'where.pkl','rb')); HAVE=set(json.load(open('/home/claude/par/fam/have.json')))
LEVEL=json.load(open('/home/claude/par/fam/level.json')) if os.path.exists('/home/claude/par/fam/level.json') else {}      # level.py
GIDS=['liv','his','NotoSerifTibetan','NotoSerifAhom','NotoSerifDogra','NotoSerifDivesAkuru','NotoSerifYezidi','NotoSerifToto','NotoSerifOldUyghur','NotoSerifMakasar','NotoSerifNPHmong','NotoSerifTodhri','NotoSerifOttomanSiyaq','NotoSansTamilSupplement','NotoSerifKhojki','NotoSansTifinagh','NotoSansSinhala','NotoSansSyriacWestern','NotoNaskhArabic','NotoSansSignWriting','xKirat','xGurung','xOlOnal','xBeria']
JOINED={a:set(b) for a,b in json.load(open('/home/claude/par/fam/joined.json')).items()}      # glyphs whose letters join or hang from a line
def core_signs():
    import re; from fontTools.ttLib import TTFont
    return {i for i,n in enumerate(TTFont(O+'sub/his.ttf',lazy=True).getGlyphOrder()) if re.match(r'u13[0-4][0-9A-F]{2}',n)}
def affine(rec,sx,sy,dx,dy,wide=1.):
    b=bytearray(rec); adv=struct.unpack_from('<f',b,12)[0]; struct.pack_into('<f',b,12,adv*sx); ns=struct.unpack_from('<H',b,18)[0]; o=20
    for _ in range(ns):
        kind,s,e,fl,n,a=struct.unpack_from('<BBBBHf',b,o); o+=10; q=np.frombuffer(bytes(b[o:o+12*n]),'<f4').reshape(-1,3).copy(); q[:,0]=q[:,0]*sx+dx; q[:,1]=q[:,1]*sy+dy
        if kind in(1,3,4): q[:,2]*=min(sx,sy)
        elif kind==0: q[:,2]*=wide
        b[o:o+12*n]=q.astype('<f4').tobytes(); o+=12*n
    return bytes(b)
def ink(a):
    tag,recs,par=a; p=T+tag+'.skb'; q=T+tag+'.oub'
    with open(p,'wb') as f: f.write(b'SKB1'+struct.pack('<I',len(recs))); f.writelines(recs)
    subprocess.run([EXE,'F',p,q]+(K.BASE+par).split(),check=True,env=ENV); d=open(q,'rb').read(); os.remove(p); os.remove(q); return struct.unpack_from('<I',d,4)[0],d[8:]
def jobs(s,only=None):
    if s=='proc':
        import proc,cov; sk={}
        for c,(n,k) in W.items():
            if n=='proc' and c not in HAVE:
                g=proc.build(c,cov.FW)
                if g and g.s: sk[c]=pack(c,g.s,g.adv,g.hs)
    else:
        sk=read_skb(O+f'sk_{s}.skb')
        if s in GIDS and not os.environ.get('NOMEND'):      # short bars and corners that the stored paths had lost, see bars.py
            import bars
            for k in sk:
                r=bars.mend(s,k,sk[k])
                if r is not None: sk[k]=r
        sk.update(ownline.lines(s,W))
    thin=zig.listed(s)&set(sk); sk.update({k:zig.legs(sk[k]) for k in thin}); sk.update(hand.lines(s,W,sk))
    thinner=crowded.pens(s,sk,W,JOINED.get(s,()),only) if s in GIDS else {}
    import bars; clear={} if s not in GIDS or os.environ.get('NOCLEAR') else bars.CLEAR.get(s,{}); inv={}
    for c,(n,k) in W.items():
        if n==s: inv.setdefault(k,[]).append(c)
        elif n=='core' and s=='corex': inv.setdefault(c,[]).append(c)
    by={}; core=core_signs() if s=='his' else ()
    for k,r in sk.items():
        if only is not None and k not in only: continue
        cs=inv.get(k,[])
        if s not in GIDS and s!='jamo' and not [c for c in cs if c not in HAVE]: continue
        adv=struct.unpack_from('<f',r,12)[0]; sx,sy,dx,dy,pen=K.place(s,None if s in GIDS else (cs[0] if cs else None),adv)
        if pen in('SCR','HIS') and k in JOINED.get(s,()): pen='JOI'
        if pen in('SCR','HIS'): pen=thinner.get(k,pen)
        pen=hand.PENS.get((s,k)) or LEVEL.get(s,{}).get(str(k)) or ('ZIG' if k in thin else pen)
        if k in core: by.setdefault('EGB',[]).append(affine(r,sx,sy,dx,dy,1.45)); continue
        q=clear.get(str(k)); par=None      # a thinner pen of its own, see clear.py and settle.py
        if q: r=bars.change(r,q[0],q[1]) if q[0] or q[1] else r; par=bars.pen(K.PEN[pen],q[2]) if q[2] else None
        by.setdefault((pen,q[2]) if par else pen,[]).append(r if (sx,sy,dx,dy)==(1,1,0,0) else affine(r,sx,sy,dx,dy,.5 if pen=='SEG' else 1.))
    J=[]
    for pen,R in by.items():
        n=250 if len(R)>4000 else 60
        name,par=(pen[0]+str(pen[1]),bars.pen(K.PEN[pen[0]],pen[1])) if isinstance(pen,tuple) else (pen,K.PEN[pen])
        for i in range(0,len(R),n): J.append((f'{s}_{name}_{i}',R[i:i+n],par))
    return J
if __name__=='__main__':
    os.chdir('/home/claude/w/code'); t0=time.time()
    with Pool(4) as p:
        for s in sys.argv[1:]:
            J=jobs(s); n=0; out=[]
            for m,b in p.imap(ink,J,chunksize=1): n+=m; out.append(b)
            with open(O+f'F_{s}.oub.tmp','wb') as f: f.write(b'OUB1'+struct.pack('<I',n)); f.writelines(out)
            os.replace(O+f'F_{s}.oub.tmp',O+f'F_{s}.oub'); print('%6.0f s'%(time.time()-t0),s,n,'signs, %.1f MB'%(os.path.getsize(O+f'F_{s}.oub')/1e6),flush=True)
