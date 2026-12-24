"""contactn.py STYLE OUT REGEX START COUNT [COLS] - a sheet of drawings by their own names"""
import sys; from look import *; from allcode import *
st,out,rx,a,k=sys.argv[1:6]; L=[n for n in B if re.match(rx,n)]
def safe(n):
    try: return ic.get(n,True)
    except Exception as e: print('ERR',n,repr(e)[:200]); return scene('k R 0 0 100 100')
print(len(L)); L=L[int(a):int(a)+int(k)]; sheet(st,{n:safe(n) for n in L},out,s=float(os.environ.get('S','.085')),cols=int(sys.argv[6]) if len(sys.argv)>6 else 18)
