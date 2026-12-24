import mstore; from mstore import *; from names import *; import drawgl
out=sys.argv[1]; cols=int(sys.argv[2]); cw,ch=map(int,sys.argv[3].split('x')); C=[]
for a in sys.argv[4:]:
    x,y=(a.split('-')+[a])[:2]; C+=[c for c in range(int(x,16),int(y,16)+1) if c in D]
class E:
    x=[]
drawgl.sheet({},C,out,mpic,orig,cell=(cw,ch//2+0),cols=cols)
