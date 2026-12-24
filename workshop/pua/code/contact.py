"""contact.py STYLE OUT PREFIX START COUNT [COLS] - a sheet of finished icons by name"""
import sys; from look import *; from allcode import *
st,out,pre,a,k=sys.argv[1:6]; D,m=plan(); L=[(n.split('-',1)[1],f) for c,(n,f) in sorted(D.items(),key=lambda z:z[1][0]) if re.match(pre,n)]
if os.environ.get('PLAIN'):      # only icons without a sign in the corner
    L=[(n,f) for n,f in L if not getattr(f,'parts',None) or not f.parts[1] or len(f.parts[1])==0 and not f.parts[2]]
def safe(n,f):
    try: return f(True)
    except Exception as e: print('ERR',n,repr(e)[:200]); return scene('k R 0 0 100 100')
print(len(L)); L=L[int(a):int(a)+int(k)]; sheet(st,{n:safe(n,f) for n,f in L},out,s=float(os.environ.get('S','.062')),cols=int(sys.argv[6]) if len(sys.argv)>6 else 20)
