import sys,pickle; sys.path.insert(0,'/home/claude/w/pua/trace')
from proof import *; cs,W,R=pickle.load(open(sys.argv[1],'rb')); a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
sheet3(o,cs[a:b],W,R,cols=17,cw=112,s=.092,rows3=(92,92,92))
