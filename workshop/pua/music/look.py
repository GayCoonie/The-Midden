"""look.py STYLE OUT.png COLS WxH CODE[-CODE] ... - the printed signs, and below them the family's"""
from mus import *; import mus,drawgl,drawn
out,cols,cell=sys.argv[2:5]; st=sys.argv[1]; C=[]
for a in sys.argv[5:]: x,y=(a.split('-')+[a])[:2]; C+=[c for c in range(int(x,16),int(y,16)+1) if c in N and (c in D or c in TX or c in drawn.OWN or c in HEADLESS)]
G=inks(st,{c:make(st,c) for c in C}); drawgl.sheet(G,C,out,mus._mp,orig,cell=tuple(map(int,cell.split('x'))),cols=int(cols))
