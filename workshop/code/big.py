if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import sys
from proof import *
which,txt,size,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]
par=sys.argv[5] if len(sys.argv)>5 else (PW if which=='W' else PR)
D=W if which=='W' else R
D2={k:D[k] for k in dict.fromkeys(''.join(txt.split('|'))) if k in D}
o,_=ink(D2,which,par); sheet(lines(o,txt.split('|')),out,size=size,w=int(sys.argv[6]) if len(sys.argv)>6 else 1500,lead=1.25)
