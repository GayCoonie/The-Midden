"""relay.py ink STORE ...      inks every letter again whose line was mended (bars.py) or that got a pen of its own (clear.json); new ink -> relay_STORE.pkl {number: (x,y,on,ends,adv)}. Only scripts that READY allows
   relay.py font IN OUT [WEDGE.pkl ...]   lays them into a finished font. A letter is found by its old outline (F_STORE.oub), also as a part of a larger sign. Letters that stand alone keep the space at their left and right, so the width follows the ink"""
import sys,os,json,pickle,struct,time,collections; A=sys.argv[1:]; sys.argv=['x']; sys.path[:0]=['/home/claude/par/fam','/home/claude/w/code','/home/claude/par/draw']
import numpy as np; from multiprocessing import Pool
P='/home/claude/par/fam/relay_'; O='/home/claude/par/out/'
SC=json.load(open('/home/claude/par/fam/scriptof.json'))
from bars import READ
def todo(s):
    """numbers of the letters of this store that change"""
    import bars; S=SC.get(s,{}); C=set(bars.CLEAR.get(s,{})); K=set()
    for k,X in bars.KIND.get(s,{}).items():
        if S.get(k)=='Arab': continue
        if any(e[0]=='bar' or e[0]=='corner' and S.get(k) not in READ for e in X) or bars.tips(s,k): K.add(k)
    for k in bars.filled(s):      # small filled corners, see bars.bits
        if S.get(k) not in READ: K.add(k)
    import ownline,fhink; K|={str(fhink.W[c][1]) for c in ownline.NEW if fhink.W[c][0]==s}      # own lines that came after v2.400
    return {int(k) for k in K|C}
def ink(stores):
    import fhink; from skb import read_oub; t=time.time()
    with Pool(4) as p:
        for s in stores:
            ks=todo(s)
            if not ks: continue
            out={}
            for i,(n,d) in enumerate(p.imap(fhink.ink,fhink.jobs(s,ks))):
                q=f'/tmp/fh/relay{os.getpid()}.oub'; open(q,'wb').write(b'OUB1'+struct.pack('<I',n)+d)
                for k,g in read_oub(q): out[k]=(np.array(g.x),np.array(g.y),np.array(g.on),np.array(g.ends),float(g.adv))
            pickle.dump(out,open(P+s+'.pkl','wb')); print(s,len(ks),'letters inked anew, %.0f s'%(time.time()-t),flush=True)
def conts(x,y,on,ends):
    a=0; o=[]
    for b in ends: b=int(b); o.append(([(int(round(float(u))),int(round(float(v)))) for u,v in zip(x[a:b+1],y[a:b+1])],[int(v)&1 for v in on[a:b+1]])); a=b+1
    return o
def rel(q): x0,y0=q[0]; return tuple((x-x0,y-y0) for x,y in q)
def font(IN,OUT,wedges):
    from fontTools.ttLib import TTFont; from skb import read_oub; from dpatch import glyph,put; import fhink; from tame import tame
    t=time.time(); W=fhink.W; f=TTFont(IN,recalcTimestamp=False); gs=f['glyf']; cm=f.getBestCmap(); hm=f['hmtx'].metrics; idx=collections.defaultdict(list); by=collections.defaultdict(list); st={}; order=f.getGlyphOrder()
    for n in order:
        g=gs[n]
        if g.numberOfContours<=0: continue
        for q,o in conts(g.coordinates._a[0::2] if hasattr(g.coordinates,'_a') else [p[0] for p in g.coordinates],g.coordinates._a[1::2] if hasattr(g.coordinates,'_a') else [p[1] for p in g.coordinates],g.flags,g.endPtsOfContours):
            if len(q)>=10: idx[hash(rel(q))].append((n,q[0])); by[len(q)].append((n,q))
    print('read %.0f s'%(time.time()-t),flush=True); new={}; stat=collections.Counter(); forced=[]; miss=[]; names=collections.defaultdict(list)
    for c,(s,k) in W.items():
        if c in cm: names[s,k].append(cm[c])
    def lay(n,cs,adv=None):
        x=[p[0] for q,_ in cs for p in q]; y=[p[1] for q,_ in cs for p in q]; on=[v for _,o in cs for v in o]; e=[]; a=0
        for q,_ in cs: a+=len(q); e.append(a-1)
        put(f,n,glyph((x,y,on,e)),adv)
    def near(q):
        """contours of the font that are q but for a few points (tame.py moved those before the letter got its place, or after)"""
        L=len(q)
        if L not in by: return []
        if L not in st: st[L]=np.array([c for _,c in by[L]],float)
        d=st[L]-np.array(q,float)[None]; m=np.median(d,1); ok=(abs(d-m[:,None])<=1.01).all(2).mean(1)>=.9
        return [(by[L][i][0],int(round(m[i,0])),int(round(m[i,1]))) for i in np.where(ok)[0]]
    def alike(a,b,dx,dy): return len(a)==len(b) and np.mean((abs(np.array(b,float)-np.array(a,float)-(dx,dy))<=2.01).all(1))>=(.9 if len(a)>=10 else .7)
    cur={}
    def now(n):
        if n not in cur: g=gs[n]; cur[n]=conts([p[0] for p in g.coordinates],[p[1] for p in g.coordinates],g.flags,g.endPtsOfContours) if g.numberOfContours>0 else []
        return cur[n]
    todo_=collections.defaultdict(list)
    for s in fhink.GIDS:
        if not os.path.exists(P+s+'.pkl'): continue
        N=pickle.load(open(P+s+'.pkl','rb')); old={k:g for k,g in read_oub(O+(f'F_{s}.v2400.oub' if os.path.exists(O+f'F_{s}.v2400.oub') else f'F_{s}.oub')) if k in N}
        for k,(x,y,on,ends,adv) in N.items():
            if SC.get(s,{}).get(str(k))=='Arab': continue
            g=old.get(k)
            if g is None or not len(x): stat['no old ink']+=1; continue
            X_,Y_,O_=np.array(g.x,float).round(),np.array(g.y,float).round(),(np.array(g.on)&1).astype(bool); C0=conts(X_,Y_,O_,g.ends)
            for _ in range(3):      # the finished fonts went through tame.py
                if not tame(X_,Y_,O_,np.array(g.ends,int)): break
            C=conts(X_,Y_,O_,g.ends)
            for C in(C,C0):
                big=max(C,key=lambda q:len(q[0]))
                if len(big[0])>=10 and idx.get(hash(rel(big[0]))): break
            hits=[(n,p[0]-big[0][0][0],p[1]-big[0][0][1]) for n,p in idx.get(hash(rel(big[0])),())] if len(big[0])>=10 else []; D=conts(x,y,on,ends); found=False
            if len(big[0])>=14:      # the same letter once more, some points moved
                have={(n,dx,dy) for n,dx,dy in hits}; more=[h for h in near(big[0]) if not any(h[0]==n and abs(h[1]-dx)<3 and abs(h[2]-dy)<3 for n,dx,dy in have)]; stat['nearly']+=len(more); hits+=more
            for n,dx,dy in hits: todo_[n].append((s,k,dx,dy,C,D)); found=True
            if not found and SC.get(s,{}).get(str(k),'Zyyy') not in('Zyyy','Zinh') and SC.get(s,{}).get(str(k)) not in READ:      # signs that v2.400 wrote with the pen stay
                for n in names.get((s,k),()):
                    G=gs[n]
                    if G.numberOfContours<=0: continue
                    X=[p[0] for q,_ in C for p in q]; w0=max(X)-min(X)
                    if abs((G.xMax-G.xMin)-w0)<90: todo_[n].append((s,k,None,None,C,D)); found=True; forced.append(n)
            stat['found' if found else 'not in this font']+=1; found or miss.append((s,k))
    if os.environ.get('MISS'): pickle.dump(miss,open(os.environ['MISS'],'wb'))
    moved={}      # how far the body of a letter went to the side: its marks have to follow (rulefix.py)
    print('by place only:',dict(collections.Counter(SC.get(L[0][0],{}).get(str(L[0][1])) for n,L in todo_.items() if L[0][2] is None)))
    print(dict(stat),len(todo_),'glyphs, %d of them by their place only, %.0f s'%(len(forced),time.time()-t),flush=True); part=0
    for n,L in todo_.items():
        cs=list(now(n)); G=gs[n]; l0,a0=G.xMin,hm[n][0]; r0=a0-G.xMax; add=[]; hit=0
        for s,k,dx,dy,C,D in L:
            if dx is None:
                X=[p[0] for q,_ in C for p in q]; Y=[p[1] for q,_ in C for p in q]; dx=round((G.xMin+G.xMax)/2-(min(X)+max(X))/2); dy=round((G.yMin+G.yMax)/2-(min(Y)+max(Y))/2); cs=[]
            else:
                gone={(rel(q),(q[0][0]+dx,q[0][1]+dy)) for q,_ in C}; rest=[(q,o) for q,o in cs if (rel(q),q[0]) not in gone and not any(alike(c,q,dx,dy) for c,_ in C)]
                if len(cs)-len(rest)<max(1,.5*len(C)): continue
                cs=rest
            add+=[([(a+dx,b+dy) for a,b in q],o) for q,o in D]; hit+=1
        if not hit: continue
        alone=not [1 for q,_ in cs if len(q)>=10]; part+=not alone; full=cs+add; adv=None
        if alone and hit==1 and a0 and 4<=l0<=70 and 4<=r0<=70 and not any(L[0][1] in fhink.JOINED.get(L[0][0],()) for _ in(0,)):
            x0=min(p[0] for q,_ in full for p in q); x1=max(p[0] for q,_ in full for p in q); m=l0-x0; full=[([(a+m,b) for a,b in q],o) for q,o in full]; adv=x1-x0+l0+r0; moved[n]=[int(m),SC.get(L[0][0],{}).get(str(L[0][1]))]
        lay(n,full,adv); new[n]=1
    for w in wedges:
        for c,v in pickle.load(open(w,'rb')).items():
            if c not in cm: continue
            n=cm[c]; G=gs[n]; l0,a0=G.xMin,hm[n][0]; r0=a0-G.xMax; full=conts(*v[0]); x0=min(p[0] for q,_ in full for p in q); x1=max(p[0] for q,_ in full for p in q); m=l0-x0; lay(n,[([(a+m,b) for a,b in q],o) for q,o in full],x1-x0+l0+r0 if a0 else 0); new[n]=1; stat['wedges']+=1
    import room; stat['more room']=room.widen(f); stat['room for pieces']=room.apart(f)
    json.dump(moved,open('/home/claude/par/fam/moved_'+os.path.basename(OUT)[:-4]+'.json','w')); print(sum(abs(v[0])>=10 for v in moved.values()),'letters whose body moved by 10 or more',flush=True)
    m=f['maxp']; m.recalc(f); h=f['head']; b=[gs[n] for n in order if gs[n].numberOfContours>0]; h.xMin,h.yMin,h.xMax,h.yMax=min(g.xMin for g in b),min(g.yMin for g in b),max(g.xMax for g in b),max(g.yMax for g in b)
    if os.path.islink(OUT): os.unlink(OUT)      # never write through a link into the older fonts
    f.save(OUT); print(OUT,len(new),'glyphs changed,',part,'of them larger signs with other parts;',dict(stat),'%.0f s'%(time.time()-t),flush=True); return new
if __name__=='__main__':
    if A[0]=='ink':
        import fhink; ink(A[1:] or [s for s in fhink.GIDS if s!='NotoSansSignWriting'])
    else: font(A[1],A[2],A[3:])
