"""all.py - everything outside letters.py, inked for both fonts: /tmp/pua/all_W.pkl and all_R.pkl = {code: (outline, width or None, margin, mark)}"""
import pickle,sys,os; from render import *; import parts
import letters2,boxes,signs,numbers2,ctl,variants
from letters2 import MOVED
from fam import CM
for p in('tr','trs2','trc','trv','trall'):
    try: parts._tr.update(pickle.load(open(f'/tmp/pua/{p}.pkl','rb')))
    except FileNotFoundError: print('no cache',p)
def tables(st):
    parts.presign([c for c in numbers2.CS if (c,'sg') not in parts._tr],2)
    D={}; src={}
    for n,t in (('variants',variants.table(st)),('labels',ctl.table(st)),('signs',signs.table(st)),('numbers',numbers2.table(st)),('boxes',boxes.table(st)),('letters',letters2.table(st,[c for c in letters2.CS if c not in MOVED]))):
        for c,r in t.items(): D[c]=r; src[c]=n
    for c,u in MOVED.items():
        if u in CM[st]: D[c]=copy(st,u); src[c]='moved'
    if st=='R':
        for c,r in numbers2.KEYS.items(): D[c]=numbers2.keycap(r)(st); src[c]='signs'
    import registry; X=registry.table(st); assert not set(X)&set(D),[hex(c) for c in set(X)&set(D)][:9]; D.update(X); src.update({c:registry.KIND[c] for c in X}); print('registry',len(X))
    if os.environ.get('HAND'):      # the letters read from the chart get the habits of the hand; those out of the family's own lines have them
        sys.path.append('/home/claude/w/pua'); import hands; n={}
        for c,r in D.items():
            if src[c] in('letters','registry') and c not in registry.KEEP and r['k']=='ink' and r['ss'] and r['cls'] in('LGX','SCR') and not r.get('mark'): r['ss'],h=hands.take(os.environ['HAND'],r['ss'],c); n[h]=n.get(h,0)+1
        print('hand',n)
    import mended; mended.apply(st,D,src)
    import mufifree; X=mufifree.table(st,set(D)); D.update(X); src.update({c:'letters' for c in X}); print('medieval letters on free places',len(X))
    return D,src
if __name__=='__main__':
    for st in sys.argv[1]:
        D,src=tables(st); pickle.dump((D,src),open(f"/tmp/pua/paths_{st}{__import__('os').environ.get('HAND','')}.pkl",'wb')); G=inked(st,D,'al'); print(st,len(D),'marks',sum(1 for r in D.values() if r.get('mark')),'moved without own',[('%X'%c,'%X'%u) for c,u in MOVED.items() if u not in CM[st]])
        import mended; RP=mended.repl(st); GR=inked(st,{0x200000+c:r for c,r in RP.items()},'rp'); pickle.dump({c:(GR[0x200000+c],RP[c].get('adv'),RP[c].get('m')) for c in RP},open(f"/tmp/pua/repl_{st}{__import__('os').environ.get('HAND','')}.pkl",'wb'))
        pickle.dump({c:(G[c],D[c].get('adv'),D[c].get('m'),D[c].get('mark'),D[c]['k'],src[c]) for c in D},open(f"/tmp/pua/all_{st}{__import__('os').environ.get('HAND','')}.pkl",'wb'))
    pickle.dump(parts._tr,open('/tmp/pua/trall.pkl','wb'))
