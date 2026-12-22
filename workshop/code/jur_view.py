import numpy as np,json,cv2,sys
src=open('jur_match2.py').read()
exec(src.split("print('candidates',len(N))")[0]); exec(src[src.index('import px2path'):src.index("UP=[")]); UP=[upts(c) for c in xs]
S=np.load(O+'jur_S.npy'); N2=json.load(open(O+'jur_names.json')); assert N2==N
def ic(p,s=1.15):
    o=np.zeros((G,G),np.uint8); o[np.clip(p[:,1].astype(int),0,63),np.clip(p[:,0].astype(int),0,63)]=1; o=cv2.dilate(o,np.ones((2,2),np.uint8)); return 255-cv2.resize(o*255,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
def mont(idx,out,k=4,extra=None):
    cols=[]
    for j in idx:
        c=[ic(ref[xs[j]]),ic(UP[j])]; o=np.argsort(-S[j])[:k]
        for i in o:
            t=ic(A[i]); cv2.putText(t,'%.2f'%S[j,i],(0,9),0,.32,0,1); c.append(t)
        cols.append(np.vstack(c))
    cv2.imwrite(out,np.hstack(cols))
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2]); W=20; rows=[]
    for q in range(a,b,W):
        mont(range(q,min(q+W,b)),'/tmp/_m.png'); rows.append(cv2.imread('/tmp/_m.png',0))
    w=max(r.shape[1] for r in rows); rows=[np.pad(r,((0,8),(0,w-r.shape[1])),constant_values=200) for r in rows]; cv2.imwrite('/tmp/jv.png',np.vstack(rows))
