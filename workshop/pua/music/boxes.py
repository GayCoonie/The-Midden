import mstore; from mstore import *; from names import *
def bb(c):
    m=mpic(c); ys,xs=np.nonzero(m); o=D[c][2]; return (xs.min()-o)/160,(1200-ys.max()-1)/160,(xs.max()+1-o)/160,(1200-ys.min())/160
if __name__=='__main__':
    for a in sys.argv[1:]:
        x,y=(a.split('-')+[a])[:2]
        for c in range(int(x,16),int(y,16)+1):
            if c in D: print('%X %s'%(c,N[c]),*['%.2f'%v for v in bb(c)])
