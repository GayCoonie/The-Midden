"""precache.py - works out the solid parts and dots of every chart picture once, on several processors"""
import pickle,os; from multiprocessing import Pool; import parts,signs,ctl,variants,numbers2,letters2; from cstore import *
def job(cs): return {(c,'sp'):parts._split(c) for c in cs},{(c,'sk'):parts._specks(c) for c in cs}
if __name__=='__main__':
    P='/tmp/pua/trall.pkl'; T=pickle.load(open(P,'rb')) if os.path.exists(P) else {}
    cs=[c for c in [*signs.CS,*ctl.CS,*variants.CS,*numbers2.CS] if c not in signs.OWN and c not in ctl.OWN and c not in numbers2.OWN and not(c in variants.VB and c not in variants.TR) and (c,'sp') not in T]; print(len(cs),flush=True)
    with Pool(3) as p:
        for a,b in p.imap_unordered(job,[cs[i::40] for i in range(40)]): T.update(a); T.update(b)
    pickle.dump(T,open(P,'wb')); print('ok')
