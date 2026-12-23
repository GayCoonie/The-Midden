exec(open('/home/claude/w/rules/ar3.py').read().replace("rest|={cm[c]","rest|={cm[c]"))
import numpy as np
sys.path.insert(0,'/home/claude/w/code')
# where marks land: from the origin of the skeleton glyph that carries them
P={}; MN=[c for c in A if CAT[c]=='Mn']
def place(s):
    """[(mark glyph, base glyph, dx, dy, marks between)]"""
    r=[x for x in S(s) if x[0]!=zid]; x=0; pos=[]
    for g,k,a,dx,dy in r: pos.append((o[g],x+dx,dy,k)); x+=a
    seq=list(reversed(pos)); base=None; got=[]
    for g,x,y,k in seq:
        if g in marks:
            if base: got.append((g,base[0],x-base[1],y-base[2],tuple(prevm))); prevm.append(g)
        else: base=(g,x,y); prevm=[]
    return got
T=defaultdict(dict)
for c in LE:
    for l,r in((0,0),(0,1),(1,1),(1,0)):
        if c in none and (l or r) or c in right and r: continue
        for m in [None]+MN[:]:
            for g,b,x,y,pm in place((Z if l else '')+chr(c)+(chr(m) if m else '')+(Z if r else '')):
                if not pm: T[g][b]=(x,y)
bs=sorted({b for d in T.values() for b in d}); print('marks',len(T),'bases',len(bs),'pairs',sum(map(len,T.values())))
# classes: marks whose places differ by the same amount on every base
cls=[]
for g,d in sorted(T.items(),key=lambda x:-len(x[1])):
    for c in cls:
        com=[b for b in d if b in c['b']]
        if len(com)<1: continue
        dl=np.array([(d[b][0]-c['b'][b][0],d[b][1]-c['b'][b][1]) for b in com]); md=np.median(dl,0)
        if abs(dl-md).max()<=2: c['m'][g]=tuple(-md); [c['b'].setdefault(b,(d[b][0]-md[0],d[b][1]-md[1])) for b in d]; break
    else: cls.append({'m':{g:(0,0)},'b':dict(d)})
print('classes',len(cls),[(len(c['m']),len(c['b'])) for c in cls])
for i,c in enumerate(cls): L.markbase({g:('c',p) for g,p in c['m'].items()},{b:{'c':p} for b,p in c['b'].items()},feats=('mark',),scripts=sc)
