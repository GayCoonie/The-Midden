if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
from proof import *
def poly_area(g):
    a0=0;t=0
    for e in g.ends:
        X=g.x[a0:e+1].astype(float);Y=g.y[a0:e+1].astype(float); t-=(X*np.roll(Y,-1)-np.roll(X,-1)*Y).sum()/2; a0=int(e)+1
    return t
