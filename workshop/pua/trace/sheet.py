"""python3 sheet.py OUT.png cols CELLW CELLH scale CODES|FIRST LAST : the chart's pictures side by side"""
import sys,numpy as np,cv2; from cstore import *
o,cols,cw,ch,s=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); A=sys.argv[6:]
cs=[int(x,16) for x in A[0].split(',')] if len(A)==1 else [c for c in BY if int(A[0],16)<=c<=int(A[1],16)]
rows=-(-len(cs)//cols); I=np.full((rows*ch,cols*cw),255,np.uint8)
for i,c in enumerate(cs):
    m=(~pic(c)).astype(np.uint8)*255; m=cv2.resize(m,None,fx=s/K,fy=s/K,interpolation=cv2.INTER_AREA); X,Y=i%cols*cw,i//cols*ch; h=min(m.shape[0],ch-12); w=min(m.shape[1],cw-2); y0=max(0,(m.shape[0]-h)//2); x0=max(0,(m.shape[1]-w)//2)
    I[Y+12:Y+12+h,X+1:X+1+w]=m[y0:y0+h,x0:x0+w]; cv2.line(I,(X,Y),(X,Y+ch),200,1); cv2.line(I,(X,Y),(X+cw,Y),200,1); cv2.putText(I,'%04X'%c,(X+2,Y+10),cv2.FONT_HERSHEY_PLAIN,.7,0,1)
cv2.imwrite(o,I); print(I.shape,len(cs))
