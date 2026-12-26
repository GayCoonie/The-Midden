"""look.py OUT.png STORE:SCRIPT[:N[:SEED]] ... - letters whose line was mended: print, then before and after in each font. Reads the outline files of the three workspaces and their copies in out/old150"""
import sys,os,json,random,pickle; sys.path[:0]=['/home/claude/w/pua/repair','/home/claude/w/code']
import numpy as np,cv2,paths; from skb import read_oub
import lost
S=json.load(open('/home/claude/w/pua/repair/scriptof.json')); CH=json.load(open('/home/claude/w/pua/repair/changed.json'))
def flat(g):
    P=np.stack([g.x,g.y],1).astype(float); on=np.array(g.on).astype(int)&1; a=0; out=[]
    for e in g.ends:
        e=int(e); p=P[a:e+1]; o=on[a:e+1]; a=e+1; n=len(p); q=[]
        for i in range(n):
            j=(i+1)%n
            if o[i]: q.append(p[i])
            else:
                s=p[i-1] if o[i-1] else (p[i-1]+p[i])/2; t=p[j] if o[j] else (p[i]+p[j])/2
                for u in(.25,.5,.75,1): q.append((1-u)**2*s+2*u*(1-u)*p[i]+u*u*t)
        out.append(np.array(q))
    return out
def cell(g,w=120,h=130,z=.105):
    im=np.full((h,w),255,np.uint8)
    if g is None or not len(g.x): return im
    x0,x1,y0,y1=g.x.min(),g.x.max(),g.y.min(),g.y.max(); z=min(z,(w-6)/max(1,x1-x0),(h-6)/max(1,y1-y0)); acc=np.zeros((h,w),np.int16)
    for c in flat(g):
        s=np.sum(c[:,0]*np.roll(c[:,1],-1)-np.roll(c[:,0],-1)*c[:,1]); t=np.zeros((h,w),np.uint8); cv2.fillPoly(t,[np.round(np.stack([(c[:,0]-(x0+x1)/2)*z+w/2,h/2-(c[:,1]-(y0+y1)/2)*z],1)*16).astype(np.int32)],1,shift=4); acc+=t.astype(np.int16)*(1 if s>0 else -1)
    im[acc!=0]=0; return im
def pr(s,k,w=120,h=130):
    im=np.full((h,w),255,np.uint8)
    if not os.path.exists(lost.SUB+s+".ttf"): return im
    M,_,_=lost.plain(s,k)
    if M is None: return im
    M=M[13:-13,13:-13]*255; f=min(.42,(w-6)/M.shape[1],(h-6)/M.shape[0]); M=cv2.resize(M,None,fx=f,fy=f,interpolation=cv2.INTER_AREA); y,x=(h-M.shape[0])//2,(w-M.shape[1])//2; im[y:y+M.shape[0],x:x+M.shape[1]]=255-M; return im
_o={}
def oub(w,st,s,old):
    q=f'/home/claude/{w}/out/{"old150/" if old else ""}{st}_{s}.oub'
    if q not in _o: _o[q]={k:g for k,g in read_oub(q)} if os.path.exists(q) else {}
    return _o[q]
if __name__=='__main__':
    L=[]
    for a in sys.argv[2:]:
        s,sc,n,seed=(a.split(':')+['8','1'])[:4] if a.count(':')<3 else a.split(':'); inv={k:c for c,(m,k) in paths.W.items() if m==s}
        ks=[int(x) for x in sc[1:].split(',')] if sc[0]=='#' else random.Random(int(seed)).sample(*(lambda K:(K,min(int(n),len(K))))([k for k in CH.get(s,[]) if S[s].get(str(k))==sc and k in inv] or [k for k in CH.get(s,[]) if S[s].get(str(k))==sc])); L+=[(s,k) for k in ks]; print(a,['%X'%inv[k] if k in inv else f'#{k}' for k in ks])
    rows=[]
    for i in range(0,len(L),14):
        B=L[i:i+14]; R=[np.hstack([pr(s,k) for s,k in B])]
        for w,st in(('ringw','R'),('goth','W'),('ins','W')):
            for old in(1,0): R.append(np.hstack([cell(oub(w,st,s,old).get(k)) for s,k in B])); 
        R=[np.hstack([r,np.full((r.shape[0],14*120-r.shape[1]),255,np.uint8)]) for r in R]; R[0]=np.vstack([np.zeros((5,14*120),np.uint8),R[0]])
        for j in(2,4,6): R[j]=np.vstack([R[j],np.full((2,14*120),160,np.uint8)])
        rows+=R
    cv2.imwrite(sys.argv[1],np.vstack(rows))
