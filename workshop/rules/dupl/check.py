"""check.py FONT.ttf [N] - Duployan: gives texts to our font and to the source font and compares what comes out: the forms, their places among each other, the height on the line and the room at both ends"""
import numpy as np; from machine import *; import uharfbuzz as hb
class Ours:
    def __init__(s,p): d=open(p,'rb').read(); s.f=hb.Font(hb.Face(d)); m=pickle.load(open(p[:-3]+'pkl','rb')); s.o=m['order']; s.q=m['q']
    def __call__(s,t,names=False):
        b=hb.Buffer(); b.add_str(t); b.guess_segment_properties(); hb.shape(s.f,b); x=y=0; r=[]
        for i,p in zip(b.glyph_infos,b.glyph_positions):
            n=s.o[i.codepoint]
            if names: r.append((n,i.cluster,x+p.x_offset,y+p.y_offset,p.x_advance))
            elif s.q.get(n): z=s.q[n]; r.append((i.cluster,z,x+p.x_offset,y+p.y_offset))
            x+=p.x_advance; y+=p.y_advance
        return r,x
def compare(ours,texts,tol=12):
    c=Counter(); ex_=defaultdict(list); L_=[]; R_=[]
    for s in texts:
        x,w=raw(s); r,w2=ours(s); d={i:(z,a,b) for i,z,a,b in r}; c['texts']+=1
        if any(q and q[0][0].startswith('uni25CC') or any('dotted' in z[0] for z in q[1:]) for q in x): c['source breaks off']+=1; continue
        c['compared']+=1; f=[form(q) for q in x]; ok=all((not f[i])==(i not in d) for i in range(len(s))) and all(agree(d[i][0][0] if isinstance(d[i][0][0],str) else d[i][0][0][0],f[i][0]) for i in d if f[i])
        if not ok: c['form']+=1; ex_['form'].append(s); continue
        i0=min(d); X=[(d[i][1]-d[i0][1]-(x[i][0][1]-x[i0][0][1]),d[i][2]-d[i0][2]-(x[i][0][2]-x[i0][0][2])) for i in d]
        if max(abs(a) for a,b in X)>tol or max(abs(b) for a,b in X)>tol: c['place']+=1; ex_['place'].append(s); continue
        c['good']+=1; 
        if abs(d[i0][2]-x[i0][0][2])>tol: c['height']+=1; ex_['height'].append(s)
        L_.append(d[i0][1]-x[i0][0][1]); R_.append(w2-w)
    return c,ex_,L_,R_
if __name__=='__main__':
    O_=Ours(sys.argv[1]); N=int(sys.argv[2]) if len(sys.argv)>2 else 3000; T=[s for s,_ in split()[0]][:N]; t0=time.time(); c,e,l,r=compare(O_,T); print(dict(c),round(time.time()-t0,1)); print('left',np.percentile(l,[2,25,50,75,98]) if l else 0,'width',np.percentile(r,[2,25,50,75,98]) if r else 0)
    for k,v in e.items():
        for s in sorted(v,key=len)[:4]:
            print(k,' '.join('%X'%ord(z) for z in s)); print('   ours  ',[(z if isinstance(z,str) else z[0],a,b) for i,z_,a,b in O_(s)[0] for z in z_[:1]],O_(s)[1]); print('   source',[z for q in raw(s)[0] for z in q[:1]],raw(s)[1])
