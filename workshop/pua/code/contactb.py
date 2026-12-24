"""contactb.py STYLE OUT FILE START COUNT [COLS] - a sheet of the drawings of one file, by their names in it"""
import sys; from look import *; from allcode import *
st,out,fn,a,k=sys.argv[1:6]; import re
T=open(HEREC+'/'+fn).read(); L=[n for n in B if re.search(r'(^|[,{])\s*'+re.escape(n)+r'\s*[:,]',T,re.M) or any(n.startswith(x) for x in ('face_','layout_','debug_breakpoint_','feed_') if fn=='obj7.py')]
def safe(n):
    try: return ic.get(n,True)
    except Exception as e: print('ERR',n,repr(e)[:200]); return scene('k R 0 0 100 100')
print(len(L)); L=L[int(a):int(a)+int(k)]; sheet(st,{n:safe(n) for n in L},out,s=float(os.environ.get('S','.062')),cols=int(sys.argv[6]) if len(sys.argv)>6 else 20)
