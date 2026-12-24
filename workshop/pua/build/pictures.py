import sys; sys.path.insert(0,'/home/claude/w/pua/pics')
import collections,time,pickle
from font import *; from allpics import D
t=time.time(); st=sys.argv[1]; G=inkall(st,{c:lay(st,D[c]) for c in D},'bb'); print('inked',len(G),time.time()-t); print('empty',['%X'%c for c in G if G[c] is None or not len(G[c].x)])
bb={c:(g.x.min()/U+50,50-(g.y.max()-342)/U,g.x.max()/U+50,50-(g.y.min()-342)/U) for c,g in G.items() if g is not None and len(g.x)}; pickle.dump(bb,open(f'/tmp/pua/bb_{st}{HAND}.pkl','wb')); B=collections.defaultdict(list)
for c,b in bb.items(): B[c>>4<<4 if c<0xFC400 else c>>8].append(b)
for k,v in sorted(B.items()): print('%X'%k,len(v),'x %.0f..%.0f w %.0f-%.0f'%(min(a[0] for a in v),max(a[2] for a in v),min(a[2]-a[0] for a in v),max(a[2]-a[0] for a in v)),'y %.0f..%.0f h %.0f-%.0f'%(min(a[1] for a in v),max(a[3] for a in v),min(a[3]-a[1] for a in v),max(a[3]-a[1] for a in v)))
