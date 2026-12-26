"""reink.py WS STYLE [STORE ...] - inks the pen paths that changed since the outlines were made, and splices them into WS/out/{W|R}_STORE.oub.
Every glyph is remembered by a digest of its path and of the settings of its pen, so a changed pen counts as well. The pen is the one of the store's class (params.sh), unless WS/out/pens.json names another: {store: {number: name of the pen}}.
reink.py WS STYLE --migrate CLASS ... : the digests on file were made without the pen; keep them for these classes, whose pens did not change"""
import sys,json,os,re,struct,subprocess,hashlib,time,pickle; WS,ST=sys.argv[1:3]; sys.path[:0]=[WS+'/code']; os.chdir(WS+'/code'); TMP='/tmp/ri_'+os.path.basename(WS)+'/'; os.makedirs(TMP,exist_ok=True)
from multiprocessing import Pool
from outl import read_skb
from store import O
from egbase import records
assert O.startswith(WS+'/'),O
sys.path.append('/home/claude/w/pua/written'); import prep      # after store: prep puts the base folder first in the path
CLASS={}
for l in open('inkjobs.sh'):
    for m in re.finditer(r'j (\w{3}) ([^;\n]+)',l): CLASS.update({n:m[1] for n in m[2].split()})
CLASS={k:v for k,v in CLASS.items() if k not in('xfLeg','xfSym','xfChess')}|{'han':'HAN','xkhi':'HAN','xgeo':'GEO'}
P=dict(re.findall(r'^(\w+)="([^"]*)"',open('params.sh').read(),re.M)); M=O+'inked/'; os.makedirs(M,exist_ok=True); PENS={s:{int(k):v for k,v in d.items()} for s,d in (json.load(open(O+'pens.json')) if os.path.exists(O+'pens.json') else {}).items()}
COLOR={'NotoEmoji':'emojiax','xcomp':'xcompax','xgw':'xgwax'}       # the colour font wants these with the axis deltas
GEO={int(c):{'sign':'SYM','people':'SYM','letter':'SCR'}.get(v,'LEG') for c,v in json.load(open(O+'geo_kind.json')).items()} if os.path.exists(O+'geo_kind.json') else {}
def pen(s,k):
    n=PENS.get(s,{}).get(k) or (GEO.get(k,'LEG') if CLASS[s]=='GEO' else CLASS[s]); return n
def digests(s): return {k:hashlib.md5(P[pen(s,k)+ST].encode()+d+prep.salt(s,k,d,ST)).digest() for k,d in read_skb(O+f'sk_{s}.skb').items()}
def ink(recs,par,tag):
    a=f'{TMP}{ST}_{tag}.skb'; b=a[:-3]+'oub'
    with open(a,'wb') as f: f.write(b'SKB1'+struct.pack('<I',len(recs))); f.writelines(recs)
    subprocess.run(['./brush',ST,a,b]+par.split(),check=True); r=dict(records(b)[1]); os.remove(a); os.remove(b); return r
def splice(path,new,keep):
    m,old=records(path) if os.path.exists(path) else (b'OUB1',[]); have={k for k,_ in old}; rec=[new.get(k,b) for k,b in old if k in keep]+[new[k] for k in new if k not in have]
    with open(path+'.tmp','wb') as f: f.write(m+struct.pack('<I',len(rec))+b''.join(rec))
    os.replace(path+'.tmp',path); return len(rec)
def part(a):
    s,n,i,ks=a; sk=read_skb(O+f'sk_{s}.skb'); sk={k:prep.prep(s,k,sk[k],ST) for k in ks}; r=ink([sk[k] for k in ks],P[n+ST]+' AXIS=0',f'{s}_{n}_{i}'); x=ink([sk[k] for k in ks],P[n+ST],f'{s}_{n}_{i}ax') if s in COLOR else None; return s,r,x
if __name__=='__main__':
    if sys.argv[3:4]==['--migrate']:
        for s,c in CLASS.items():
            q=M+s+'.md5'
            if (c in sys.argv[4:] ) and os.path.exists(q):
                old=pickle.load(open(q,'rb')); sk=read_skb(O+f'sk_{s}.skb'); new=digests(s); keep={k:new[k] for k,d in sk.items() if old.get(k)==hashlib.md5(d).digest() or old.get(k)==new[k]}; pickle.dump(keep,open(q,'wb')); print(s,len(keep),'of',len(sk),'kept')
        sys.exit()
    T0=time.time(); want=[s for s in (sys.argv[3:] or CLASS) if os.path.exists(O+f'sk_{s}.skb')]; J=[]; now={}; new={}; ax={}; keys={}
    for s in want:
        now[s]=digests(s); old=pickle.load(open(M+s+'.md5','rb')) if os.path.exists(M+s+'.md5') else {}; ch=[k for k,d in now[s].items() if old.get(k)!=d]; by={}
        if not ch and set(old)==set(now[s]): continue
        for k in ch: by.setdefault(pen(s,k),[]).append(k)
        keys[s]=set(now[s]); new[s]={}; ax[s]={}; print(s,{n:len(l) for n,l in by.items()},'of',len(now[s]),flush=True)
        for n,l in by.items(): m=max(1,min(8,len(l)//400)); J+=[(s,n,i,l[i::m]) for i in range(m)]
    J.sort(key=lambda j:-len(j[3])); left={s:sum(1 for j in J if j[0]==s) for s in keys}
    def done(s):
        n=splice(O+f'{ST}_{s}.oub',new[s],keys[s]); s in COLOR and splice(O+f'{ST}_{COLOR[s]}.oub',ax[s],keys[s]); pickle.dump(now[s],open(M+s+'.md5','wb')); print(f'{time.time()-T0:5.0f} s {s}: {len(new[s])} inked, {n} in the file',flush=True)
    for s in keys:
        if not left[s]: done(s)
    with Pool(4) as p:
        for s,r,x in p.imap_unordered(part,J,chunksize=1):
            new[s]|=r; ax[s]|=x or {}; left[s]-=1; left[s] or done(s)
    print('INKED',len(J),flush=True)
