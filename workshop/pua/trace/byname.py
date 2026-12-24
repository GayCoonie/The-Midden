import sys,os; sys.path[:0]=[__import__('os').environ.get('WS','/home/claude/w')+'/code','/home/claude/w/pua/trace']; os.chdir(__import__('os').environ.get('WS','/home/claude/w')+'/code')
import cov,collections
from cstore import *
FW,FR=cov.FW,cov.FR
def named(F,c):
    nm=ROW[c]['name'].upper()
    if nm.startswith(('(','MATH')): return None
    try: return F.byname(0xE000,chr(0xE000),nm,'')
    except Exception as e: return None
if __name__=='__main__':
    ok=collections.Counter(); al=collections.Counter(); names=collections.defaultdict(list)
    for c in BY:
        b=ROW[c]['block']; al[b]+=1
        g=named(FW,c); h=named(FR,c)
        if g is not None and h is not None: ok[b]+=1; names[b].append('%04X'%c+' '+ROW[c]['name'])
    for b in ok: print(b,ok[b],'of',al[b]); print('   ',' | '.join(names[b][:400]))
