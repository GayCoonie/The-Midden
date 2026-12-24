"""tame.py IN.ttf OUT.ttf [VERSION] - takes the stray hairlines out of a finished font.
Until 24 December 2026 the brush program sometimes joined two points of an outline with a curve whose control point lay far beyond the end (fitq in brush.c, mended there). On the page that is a line of one or two units that runs on past a corner. Here such a control point comes back between its two ends. Nothing else changes: same points, same widths."""
import sys,time,numpy as np
from fontTools.ttLib import TTFont
def tame(x,y,on,ends):
    """float arrays, changed in place; how many curves were mended"""
    n=len(x); 
    if n<3: return 0
    st=np.r_[0,np.asarray(ends[:-1],int)+1]; en=np.asarray(ends,int); prv=np.arange(n)-1; prv[st]=en; nxt=np.arange(n)+1; nxt[en]=st; i=np.where(~on)[0]
    if not len(i): return 0
    P=np.c_[x,y]; c=P[i]; A=np.where(on[prv[i]][:,None],P[prv[i]],(P[prv[i]]+c)/2); B=np.where(on[nxt[i]][:,None],P[nxt[i]],(P[nxt[i]]+c)/2); d=B-A; L=np.hypot(d[:,0],d[:,1]); L=np.where(L<1,1,L); u=d/L[:,None]
    q=c-A; t=(q*u).sum(1); h=q[:,0]*u[:,1]-q[:,1]*u[:,0]; o=np.maximum(-t,t-L); m=(o>4)&(o>1.5*abs(h))&(np.hypot(d[:,0],d[:,1])>=1)
    if not m.any(): return 0
    t2=np.clip(t,.12*L,.88*L); new=A+u*t2[:,None]+np.c_[u[:,1],-u[:,0]]*h[:,None]; P[i[m]]=np.round(new[m]); x[:]=P[:,0]; y[:]=P[:,1]; return int(m.sum())
def font(f):
    G=f['glyf']; hm=f['hmtx'].metrics; n=k=0; before={g:G[g].xMin for g in f.getGlyphOrder() if G[g].isComposite()}      # glyphs put together from others: their side bearing has to follow
    for g in f.getGlyphOrder():
        q=G[g]
        if q.numberOfContours<1: continue
        c=q.coordinates; a=np.array(c,float); x,y=a[:,0].copy(),a[:,1].copy(); on=(np.frombuffer(bytes(q.flags),'u1')&1).astype(bool); r=0
        for _ in range(3):
            z=tame(x,y,on,q.endPtsOfContours); r+=z
            if not z: break
        if r:
            for i,(u,v) in enumerate(zip(x.tolist(),y.tolist())): c[i]=(int(u),int(v))
            old=q.xMin; q.recalcBounds(G); w,l=hm[g]; hm[g]=(w,l+q.xMin-old); n+=1; k+=r
    for g,old in before.items():
        q=G[g]; q.recalcBounds(G)
        if q.xMin!=old: w,l=hm[g]; hm[g]=(w,l+q.xMin-old)
    return n,k
if __name__=='__main__':
    t=time.time(); f=TTFont(sys.argv[1]); r=font(f); sys.path.insert(0,'/home/claude/w/pua'); import stops; rm=stops.room(f)
    if len(sys.argv)>3:
        v=sys.argv[3]; f['head'].fontRevision=float(v)
        for z in f['name'].names:
            if z.nameID in(3,5): s=z.toUnicode(); import re; z.string=re.sub(r'\d\.\d{3}',v,s,count=1)
    f.save(sys.argv[2]); print(sys.argv[1].split('/')[-1],'glyphs mended',r[0],'curves',r[1],'stops with room',rm,'%.0f s'%(time.time()-t))
