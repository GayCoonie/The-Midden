"""share.py OUT.json - the lines of the notation signs for other fonts: 400 units to a staff space, signs that are letters only as a layout"""
import mstore; from mstore import *; from names import N; from texts import TX; import drawn,json
import parts
R=pickle.load(open('/tmp/mus/recs_Wodewose.pkl','rb')); K_=['stroke','dot','fill','cut','hair']; O={}
for c,r in sorted(R.items()):
    e={'name':N[c]}
    if c in TX: e['text']={k:v for k,v in TX[c].items()}; O['%04X'%c]=e; continue
    e['drawn']='from its name' if c in drawn.OWN else 'from a picture'
    e['strokes']=[dict(kind=K_[s.kind],start=s.st,end=s.en,flags=s.fl,points=[[round(float(x),1),round(float(y),1),round(float(w),2)] for x,y,w in s.p]) for s in r['ss']]
    if r.get('flat'): e['straight']=[[[round(float(x),1),round(float(y),1)] for x,y in p] for p in r['flat']]
    O['%04X'%c]=e
json.dump(O,open(sys.argv[1],'w'),separators=(',',':'),default=lambda v:float(v) if hasattr(v,'item') else str(v)); print(len(O),sum('text' in e for e in O.values()),'letters',sum('straight' in e for e in O.values()),'straight',os.path.getsize(sys.argv[1]))
