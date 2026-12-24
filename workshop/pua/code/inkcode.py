"""inkcode.py PART OF - inks one part of the icons of the Code file in both sizes, for the family of WS and HAND. Result: /tmp/code/ink/ST+HAND.PART.pkl {(size, key): outline}; the part 0 also writes the list {codepoint: key}"""
import sys,os,pickle,hashlib,time; T0=time.time(); part,of=int(sys.argv[1]),int(sys.argv[2]); HAND=os.environ.get('HAND',''); st='R' if not HAND else 'W'; sys.argv=['x',st]
os.environ.setdefault('NIB','20')
from look import *; from allcode import *
C=int(os.environ.get('CELL',{'goth':500}.get(HAND,560))); D,miss=plan(); OUT='/tmp/code/ink/'; os.makedirs(OUT,exist_ok=True)
KB=9.2; KM=(C-14)/100
SIZE={'b':dict(k=KB,y0=335,x0=47*KB+16),'m':dict(k=KM,y0=330,x0=C/2)}
def sig(it): return hashlib.md5(repr([(q.k,[[(round(x,1),round(y,1)) for x,y in p] for p in q.pts] if q.pts is not None else None,q.closed,q.col,round(q.w or 0,1),q.txt,q.box and tuple(round(v,1) for v in q.box),q.turn,q.flip) for q in it]).encode()).hexdigest()[:16]
def heavy(it,k):
    o=[]
    for q in it:
        if q.k=='L': q=Item(q.k,q.pts,q.closed,q.col,(q.w or 1)*k,q.txt,q.box,q.turn,q.flip)
        o.append(q)
    return o
import zlib
names={}; L={'b':{},'m':{}}; err=[]
for c,(n,f) in D.items():
    if zlib.crc32(n.split('-',1)[1].encode())%of!=part: continue      # the same name goes to the same part
    try: it=f(True)
    except Exception as e: err.append((n,repr(e)[:80])); continue
    s=sig(it); names[c]=(n,s)
    if s in L['b'] or not it: continue
    L['b'][s]=strokes(resolve(it),st,small=250,**SIZE['b']); L['m'][s]=strokes(resolve(heavy(it,1.38)),st,small=170,**SIZE['m'])
print(part,'laid',len(names),'different',len(L['b']),'errors',err[:3],round(time.time()-T0),flush=True)
class Q: pass
G={}
for z in 'bm':
    ks=list(L[z]); R=inkall(st,{i:L[z][s] for i,s in enumerate(ks)},f'ic{z}{part}')
    for i,s in enumerate(ks):
        g=R[i]
        if g is None: err.append(('noink',s)); continue
        G[z,s]=(g.ends.copy(),g.on.copy(),g.x.copy(),g.y.copy())
pickle.dump((names,G),open(OUT+f'{st}{HAND}.{part}.pkl','wb')); print(part,'inked',len(G),'errors',len(err),round(time.time()-T0),flush=True)
