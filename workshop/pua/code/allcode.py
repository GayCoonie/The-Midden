"""allcode.py - every icon of the Code file: name -> function(solid)"""
import json,os,sys,importlib
from mods import *
import mods
HEREC=os.path.dirname(os.path.abspath(__file__))
SAME=mods.SAME      # full name in another set -> name in here
BRAND={'fa-'+f[:-4].replace('-','_') for f in os.listdir('/tmp/pua/dl/fa/svgs/brands')} if os.path.isdir('/tmp/pua/dl/fa/svgs/brands') else set()
import fam1
for m in ('fam2','obj1','obj2','obj3','obj4','obj5','obj6','obj7','logos','names','obj8'):
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),m+'.py')): importlib.import_module(m)
NERD=[(int(a,16),b) for a,b in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'nerd.json')))]
MDN={b for a,b in NERD}; KEEP={'close','check','plus','minus','reply','library','collapse_all','expand_all','account_group'}
SAME.setdefault('seti-less','code_braces')
def one(full):
    """an icon from its full name: a drawing of its own, a synonym (SAME), or the drawing of the same name in the Material set"""
    p,n=full.split('-',1)
    if p!='md' and find(p+'-'+n) is not None: return full_(p+'-'+n)
    if p+'-'+n in SAME:
        t=full_(SAME[p+'-'+n])
        if t is None: raise KeyError((full,SAME[p+'-'+n]))
        return t
    if p in('cod','oct'):               # these two sets are drawn in outline, and name the full forms _fill
        for e in('_filled','_fill'):
            if n.endswith(e) and find(n[:-len(e)]) is not None: return full_(n[:-len(e)])
        if n not in KEEP and ('md-'+n+'_outline') in MDN: return full_(n+'_outline')
    if p=='fa' and n.endswith('_o') and ('md-'+n[:-2]+'_outline') in MDN: return full_(n[:-2]+'_outline')
    t=None
    if p=='md' or p+'-'+n not in BRAND: t=full_(n) if p not in('seti','dev','custom','linux') else None
    if t is None and 'logos' in sys.modules:
        q=sys.modules['logos'].logo(full); t=full_(q) if q is not None else None
        if q is not None and t is None: raise KeyError((full,q))
    if t is None and p in('seti','dev','custom'): t=full_(n)
    return t
def plan():
    D={}; miss=[]
    for c,n in NERD:
        f=one(n)
        if f is None: miss.append(n)
        else: D[c]=(n,f)
    return D,miss
_get=ic.get
def anyname(n,solid=True,lw=LW):      # @name in a drawing may also be a name with a sign, such as account_plus
    return _get(n,solid,lw) if find(n) is not None or full_(n) is None else full_(n)(solid)
ic.get=anyname
