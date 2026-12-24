"""paths.py STYLE - the lines of every notation sign for one family: /tmp/mus/recs_FAM.pkl, then the ink: /tmp/mus/ink_FAM.pkl"""
from mus import *; import mus,drawn,time
def job(cs): return {c:make(st,c) for c in cs}
st=sys.argv[1]; FAM=os.environ['FAM']; t=time.time(); C=[c for c in N if c in D or c in TX or c in drawn.OWN or c in HEADLESS]
from multiprocessing import Pool
R={}; OLD=None
if len(sys.argv)>2: C=[c for a in sys.argv[2:] for x,y in [(a.split('-')+[a])[:2]] for c in range(int(x,16),int(y,16)+1) if c in C]; OLD=[pickle.load(open(f'/tmp/mus/{k}_{FAM}.pkl','rb')) for k in('recs','ink')]      # only these signs again
with Pool(4) as p:
    for d in p.imap_unordered(job,[C[i::64] for i in range(64)]): R.update(d)
NEW_=R
if OLD: R={**OLD[0],**R}
pickle.dump(R,open(f'/tmp/mus/recs_{FAM}.pkl','wb')); print('lines',len(R),round(time.time()-t),flush=True)
G=inks(st,NEW_); G={**OLD[1],**G} if OLD else G; pickle.dump(G,open(f'/tmp/mus/ink_{FAM}.pkl','wb')); print('ink',len(G),round(time.time()-t),'without ink',['%X'%c for c in G if not len(G[c].x)],'missing',['%X'%c for c in N if c not in G and c not in drawn.BLANK])
