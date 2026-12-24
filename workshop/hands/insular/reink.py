"""reink.py - inks only the pen paths that changed since the outlines were made, and splices them into out/{W,R}_STORE.oub.
What an outline file was made from is remembered in out/inked/STORE.md5 (one digest per glyph). Usage: reink.py [STORE ...] (default: every store); reink.py --remember DIR notes the paths in DIR as the ones that are inked now."""
import sys,json,os,re,struct,subprocess,hashlib,time,pickle
from multiprocessing import Pool
from outl import read_skb
from store import O
from egbase import records
CLASS={}
for l in open('inkjobs.sh'):
    for m in re.finditer(r'j (\w{3}) ([^;\n]+)',l): CLASS.update({n:m[1] for n in m[2].split()})
CLASS={k:v for k,v in CLASS.items() if k not in('xfLeg','xfSym','xfChess')}|{'han':'HAN','xkhi':'HAN','xgeo':'GEO'}
P=dict(re.findall(r'^(\w+)="([^"]*)"',open('params.sh').read(),re.M)); M=O+'inked/'; os.makedirs(M,exist_ok=True)
COLOR={'NotoEmoji':'emojiax','xcomp':'xcompax','xgw':'xgwax'}       # the colour font wants these with the axis deltas
dig=lambda d: hashlib.md5(d).digest()
def digests(p):      # the settings of the pen count as well
    s=os.path.basename(p)[3:-4]; salt=(P.get(CLASS.get(s,'')+'W','') or (P['SYMW']+P['SCRW']+P['LEGW'] if CLASS.get(s)=='GEO' else '')).encode(); return {k:dig(salt+d) for k,d in read_skb(p).items()}
def ink(st,recs,par,tag):
    a=f'/tmp/ri_{st}_{tag}.skb'; b=a[:-3]+'oub'
    with open(a,'wb') as f: f.write(b'SKB1'+struct.pack('<I',len(recs))); f.writelines(recs)
    subprocess.run(['./brush',st,a,b]+par.split(),check=True); r=dict(records(b)[1]); os.remove(a); os.remove(b); return r
def splice(path,new,keep):
    m,old=records(path) if os.path.exists(path) else (b'OUB1',[]); have={k for k,_ in old}; rec=[new.get(k,b) for k,b in old if k in keep]+[new[k] for k in new if k not in have]
    with open(path+'.tmp','wb') as f: f.write(m+struct.pack('<I',len(rec))+b''.join(rec))
    os.replace(path+'.tmp',path); return len(rec)
def job(a):
    st,s,ch=a; t=time.time(); sk=read_skb(O+f'sk_{s}.skb'); out=[]
    if CLASS[s]=='GEO':
        K={int(c):{'sign':'SYM','people':'SYM','letter':'SCR'}.get(v,'LEG') for c,v in json.load(open(O+'geo_kind.json')).items()}; new={}
        for c in sorted({K[k] for k in ch}): new|=ink(st,[sk[k] for k in ch if K[k]==c],P[c+st]+' AXIS=0',s+c)
    elif len(ch)>20000:      # the big store in four parts at a time
        from concurrent.futures import ThreadPoolExecutor as T; new={}
        with T(4) as pool:
            for r in pool.map(lambda i: ink(st,[sk[k] for k in ch[i::4]],P[CLASS[s]+st]+' AXIS=0',f'{s}{i}'),range(4)): new|=r
    else: new=ink(st,[sk[k] for k in ch],P[CLASS[s]+st]+' AXIS=0',s)
    assert set(new)==set(ch),(st,s,len(new),len(ch)); n=splice(O+f'{st}_{s}.oub',new,set(sk))
    if s in COLOR: splice(O+f'{st}_{COLOR[s]}.oub',ink(st,[sk[k] for k in ch],P[CLASS[s]+st],s+'ax'),set(sk))
    return st,s,len(ch),n,round(time.time()-t)
if __name__=='__main__':
    if sys.argv[1:2]==['--remember']:
        for f in sorted(os.listdir(sys.argv[2])):
            if f.startswith('sk_'): s=f[3:-4]; pickle.dump(digests(sys.argv[2]+'/'+f),open(M+s+'.md5','wb')); print('remembered',s)
        sys.exit()
    want=[s for s in (sys.argv[1:] or CLASS) if os.path.exists(O+f'sk_{s}.skb')]; J=[]; now={}
    for s in want:
        now[s]=digests(O+f'sk_{s}.skb'); old=pickle.load(open(M+s+'.md5','rb')) if os.path.exists(M+s+'.md5') else {}; ch=[k for k,d in now[s].items() if old.get(k)!=d]
        if not ch and set(old)==set(now[s]): continue
        J+=[(st,s,ch) for st in 'W']; print(s,CLASS[s],'changed',len(ch),'of',len(now[s]),flush=True)
    J.sort(key=lambda j:-len(j[2])*{'HAN':1,'SEA':1}.get(CLASS[j[1]],1.6)); done={}
    with Pool(4) as p:
        for st,s,c,n,t in p.imap_unordered(job,J,chunksize=1):
            print(f'{st} {s}: {c} inked, {n} in the file, {t} s',flush=True); done.setdefault(s,set()).add(st)
            if done[s]=={'W'}: pickle.dump(now[s],open(M+s+'.md5','wb'))
    print('INKED',len(J),flush=True)
