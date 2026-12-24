"""regexport.py OUTDIR W|R - the pen paths of registry.py and mended.py without any hand's habits, as JSON (same form as pen-paths-*.json)"""
import sys,json,lzma; from parts import *; import registry,mended; from skb import STROKE,DOT,FILL,CUT
KD={STROKE:'stroke',DOT:'dot',FILL:'fill',CUT:'cut'}; out,st=sys.argv[1:3]; J={}
for g,D in(('registry',registry.table(st)),('mended',mended.table(st))):
    for c,r in sorted(D.items()):
        e={'group':g}
        if c in registry.M: e['set'],e['name']=registry.M[c]
        for k,q in(('adv','width'),('m','margin')):
            if r.get(k) is not None: e[q]=float(r[k]) if not isinstance(r[k],(tuple,list)) else [float(x) for x in r[k]]
        if r.get('mark'): e['mark']=r['mark']
        if r['k']=='ink': e['class']=r['cls']; e['weight']=float(r['hs']); e['strokes']=[[KD[q.kind],int(q.st),int(q.en),int(q.fl),float(q.ang or 0),[[round(float(x),1),round(float(y),1),round(float(w),3)] for x,y,w in q.p]] for q in r['ss']]
        else: e['from']=['own outlines, put together in mended.py']
        J['%04X'%c]=e
n={'W':'wodewose','R':'ringmend'}[st]
with lzma.open(f'{out}/pen-paths-registry-{n}.json.xz','wt') as f: json.dump(J,f,separators=(',',':'))
print(n,len(J),sum('strokes' in e for e in J.values()))
