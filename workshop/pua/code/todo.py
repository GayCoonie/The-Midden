"""todo.py SET [N] - names of a set that nothing draws yet"""
import sys,json,collections; from allcode import *
D,miss=plan()
s=sys.argv[1]; v=[n for n in miss if n.split('-')[0]==s] if s!='all' else miss
print(len(D),'drawn,',len(miss),'missing;',s,len(v)); 
i=int(sys.argv[2]) if len(sys.argv)>2 else 0; k=int(sys.argv[3]) if len(sys.argv)>3 else 100000
print(' '.join(x.split('-',1)[1] for x in v[i:i+k]))
