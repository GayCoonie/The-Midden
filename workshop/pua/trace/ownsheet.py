import sys; from parts import *; from proof import sheet3
def show(path,cs,cols=20,cw=90):
    W={c:own('W',c) for c in cs if c in fam.CM['W']}; R={c:own('R',c) for c in cs if c in fam.CM['R']}; sheet3(path,cs,W,R,cols=cols,cw=cw,s=.075,rows3=(2,92,92))
if __name__=='__main__': show(sys.argv[1],[int(x,16) for x in sys.argv[2:]])
