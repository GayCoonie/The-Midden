"""export.py OUTDIR - the pen paths and the lists for other brushes. One JSON per font (the paths differ a little: widths and fit are per font)."""
import pickle,json,sys,os; from cstore import *; import letters2,variants,signs,numbers2,ctl; from skb import STROKE,DOT,FILL,CUT
KD={STROKE:'stroke',DOT:'dot',FILL:'fill',CUT:'cut'}; out=sys.argv[1]; AR=__import__('arab').table('W')[0]
def base(c):
    if c in letters2.MOVED: return ['copy',letters2.MOVED[c]]
    if c in variants.VB and c not in variants.TR: return ['copy',variants.VB[c]]
    if c in variants.MB and variants.MB[c]: return ['mirror',variants.MB[c]]
    if c in AR: return ['arabic form',*AR[c]]
for st,f in(('W','wodewose'),('R','ringmend')):
    D,src=pickle.load(open(f"/tmp/pua/paths_{st}{__import__('os').environ.get('HAND','')}.pkl",'rb')); J={}
    for c in sorted(D):
        r=D[c]; e={'group':src[c]}; b=base(c)
        for k in('adv','m','mark'):
            if r.get(k) is not None: e[{'adv':'width','m':'margin','mark':'mark'}[k]]=float(r[k]) if k!='mark' else r[k]
        if b: e['from']=[b[0],'%04X'%b[1],*b[2:]]
        if r['k']=='ink': e['class']=r['cls']; e['weight']=r['hs']; e['strokes']=[[KD[q.kind],int(q.st),int(q.en),int(q.fl),float(q.ang or 0),[[round(float(x),1),round(float(y),1),round(float(w),3)] for x,y,w in q.p]] for q in r['ss']]
        elif not b: e['from']=['own outlines, put together in the scripts']
        J['%04X'%c]=e
    json.dump(J,open(f'{out}/pen-paths-{f}.json','w'),separators=(',',':')); print(f,len(J),sum('strokes' in e for e in J.values()),os.path.getsize(f'{out}/pen-paths-{f}.json'))
