"""pick.py STYLE OUT NAMES(comma) [COLS] - some icons by their full or short names; name_outline gives the outlined form"""
import sys; from look import *; from allcode import *
st,out,ns=sys.argv[1:4]; D={}
for n in ns.split(','):
    s=n.lstrip('-')      # -name: the form without filling
    try: D[n]=(one(s) if re.match(r'(md|fa|cod|oct|fae|seti|dev|linux|custom|weather|pom|ple|pl|extra|indentation|branch)-',s) else full_(s))(n[0]!='-')
    except Exception as e: print('ERR',n,repr(e)[:150])
sheet(st,D,out,s=float(os.environ.get('S','.085')),cols=int(sys.argv[4]) if len(sys.argv)>4 else 18)
