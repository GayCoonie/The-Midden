"""sheet_pages.py PREFIX OUT from to [cols] : lays page pictures side by side for looking over."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import sys
from PIL import Image
pre,out,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); cols=int(sys.argv[5]) if len(sys.argv)>5 else 4
I=[Image.open(f'{pre}{i:02d}.png').convert('RGB') for i in range(a,b+1)]; w,h=I[0].size; rows=-(-len(I)//cols); o=Image.new('RGB',(cols*(w+8),rows*(h+8)),'#777')
for i,x in enumerate(I): o.paste(x,((i%cols)*(w+8),(i//cols)*(h+8)))
o.save(out)
