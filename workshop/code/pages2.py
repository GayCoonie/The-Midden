"""pages2.py FAMILY OUT p1 p2 ... : lays chart pages side by side at reduced size, for looking over."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import sys
from PIL import Image
f,o=sys.argv[1:3]; P=[int(x) for x in sys.argv[3:]]
I=[Image.open(f'/home/claude/w/docs/charts/{f}/p{p:03d}.png').convert('L').resize((1290,1772),Image.LANCZOS) for p in P]
W=Image.new('L',(1290*len(I),1772),255)
for i,x in enumerate(I): W.paste(x,(1290*i,0))
W.save(o)
