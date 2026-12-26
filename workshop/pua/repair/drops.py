"""drops.py - strokes that end in a drop (Gujarati na, Sharada ga). What the path does not cover there is the side of the drop, no lost bar: a pen that presses at the end writes it without help -> drops.json {store: {number: [[x, y, half width of the drop], ...]}}"""
import sys,json,math; sys.path[:0]=['/home/claude/w/pua/repair','/home/claude/w/code']
import numpy as np,cv2,lost as L,zig,paths as fhink; from outl import read_skb; from multiprocessing import Pool
def one(a):
    s,k,b=a
    try: M,ox,oy=L.plain(s,k)
    except Exception: return s,k,None
    if M is None: return s,k,None
    D=cv2.distanceTransform(M,cv2.DIST_L2,3); d3=cv2.dilate(D,np.ones((5,5),np.uint8)); ss=zig.strokes(b); w=[]; P=[]
    for q in ss:
        if q.kind!=0 or len(q.p)<2: continue
        p=L.dense([v[:2] for v in q.p],8); P.append((q,p)); w+=[float(d3[min(max(int(round(-y/4-oy)),0),D.shape[0]-1),min(max(int(round(x/4-ox)),0),D.shape[1]-1)]) for x,y in p]
    if not w: return s,k,None
    med=float(np.median(w)); out=[]
    for q,p in P:
        if q.fl&1: continue
        for e in(p[0],p[-1]):
            if any(np.hypot(*(o-e).T).min()<16 for r,o in P if r is not q): continue      # not a free end
            i,j=int(round(e[0]/4-ox)),int(round(-e[1]/4-oy)); r=float(D[max(0,j-9):j+10,max(0,i-9):i+10].max()) if D[max(0,j-9):j+10,max(0,i-9):i+10].size else 0
            if r>=1.38*med and r*4>=36: out.append([round(float(e[0])),round(float(e[1])),round(r*4)])
    return s,k,out or None
if __name__=='__main__':
    K=json.load(open('/home/claude/w/pua/repair/lost_kinds.json')); J=[]; R={}
    for s,m in K.items():
        sk=read_skb(fhink.O+f'sk_{s}.skb'); J+=[(s,int(k),sk[int(k)]) for k in m if int(k) in sk]
    with Pool(4) as p:
        for s,k,o in p.imap_unordered(one,J,chunksize=60):
            if o: R.setdefault(s,{})[str(k)]=o
    json.dump(R,open('/home/claude/w/pua/repair/drops.json','w')); S=json.load(open('/home/claude/w/pua/repair/scriptof.json')); import collections; c=collections.Counter(S.get(s,{}).get(k) for s in R for k in R[s]); print(len(J),'letters with lost parts,',sum(map(len,R.values())),'of them with a drop:',c.most_common(40))
