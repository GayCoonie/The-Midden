"""drawgl.py - pictures of inked outlines beside the printed sign they were traced from"""
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
def raster(q,h,w,k,x0,base,ss=4):
    """TrueType outline -> grey picture, k pixels to the unit"""
    im=np.zeros((h*ss,w*ss),np.int32); a=0; P=[]
    for e in q.ends:
        e=int(e); xs,ys,on=q.x[a:e+1],q.y[a:e+1],q.on[a:e+1]&1; a=e+1; n=len(xs); pts=[]
        for i in range(n):
            x,y,o=xs[i],ys[i],on[i]; j=(i+1)%n
            pts.append((x,y,o)); 
            if not o and not on[j]: pts.append(((x+xs[j])/2,(y+ys[j])/2,1))
        s=next((i for i,p in enumerate(pts) if p[2]),0); pts=pts[s:]+pts[:s]+[pts[s]]; out=[]; i=0
        while i<len(pts):
            if pts[i][2]: out.append(pts[i][:2]); i+=1
            else:
                p0=out[-1]; p1=pts[i]; p2=pts[i+1] if i+1<len(pts) else pts[0]
                for t in (.25,.5,.75): out.append(((1-t)**2*p0[0]+2*t*(1-t)*p1[0]+t*t*p2[0],(1-t)**2*p0[1]+2*t*(1-t)*p1[1]+t*t*p2[1]))
                i+=1
        P.append(np.array([((x0+x*k)*ss,(base-y*k)*ss) for x,y in out]))
    acc=np.zeros((h*ss,w*ss),np.int16)
    for p in P:      # winding number, contour by contour
        m=np.zeros((h*ss,w*ss),np.uint8); cv2.fillPoly(m,[np.rint(p).astype(np.int32)],1); area=np.sum(p[:-1,0]*p[1:,1]-p[1:,0]*p[:-1,1]); acc+=m.astype(np.int16)*(1 if area>0 else -1)
    return 255-np.uint8(cv2.resize((acc!=0).astype(np.float32),(w,h),interpolation=cv2.INTER_AREA)*255)
def sheet(G,C,out,mpic=None,orig=None,cell=(110,120),cols=16,k=None,names=None):
    lab=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',10); cw,ch=cell; two=2 if mpic and G else 1; rows=-(-len(C)//cols); im=Image.new('L',(cols*cw,rows*(ch*two+12)),255); d=ImageDraw.Draw(im)
    for i,c in enumerate(C):
        X,Y=i%cols*cw,i//cols*(ch*two+12); d.rectangle((X,Y,X+cw,Y+ch*two+12),outline=205); d.text((X+3,Y),'%X'%c+(' '+names[c][:14] if names else ''),font=lab,fill=90)
        if mpic:
            try: m=mpic(c)
            except KeyError: m=None
            if m is not None:
                ys,xs=np.nonzero(m); m=m[ys.min():ys.max()+1,xs.min():xs.max()+1]; kk=min((cw-8)/m.shape[1],(ch-8)/m.shape[0],.45); q=cv2.resize(np.where(m,0,255).astype(np.uint8),(max(1,int(m.shape[1]*kk)),max(1,int(m.shape[0]*kk))),interpolation=cv2.INTER_AREA); im.paste(Image.fromarray(q),(X+4,Y+14))
        q=G.get(c)
        if q is None or not len(q.x): continue
        x0,x1,y0,y1=q.x.min(),q.x.max(),q.y.min(),q.y.max(); kk=min((cw-8)/(x1-x0+1),(ch-8)/(y1-y0+1),.45*.4); w,h=int((x1-x0)*kk)+3,int((y1-y0)*kk)+3; im.paste(Image.fromarray(raster(q,h,w,kk,-x0*kk+1,y1*kk+1)),(X+4,Y+(ch if mpic else 0)+14))
    im.save(out); print(out,im.size)
