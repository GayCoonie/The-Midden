if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import json,sys; import kage; from ucd import *; from skb import *; from store import bbox
D=kage.Dic(); L=json.load(open('/home/claude/w/out/left.json'))
pr=dict(l.strip().split('=',1) for l in open('params.sh') if '=' in l and l[0]!='#')
bl=sys.argv[2].split(','); cs=[c for c in L if block(c) in bl and 'u%04x'%c in D.d]
recs=[];i=0; keep=[]
for c in cs:
    raw=D.get('u%04x'%c); ss=kage.to_strokes(raw) if raw else []
    if not ss: continue
    keep.append(c); recs.append(pack(len(keep),ss,1000))
print(len(keep),['%X'%c for c in keep][:60])
R=[]
for st in 'WR':
    o=run(st,recs,pr['SCR'+st].strip('"')); v=[o[i+1] for i in range(len(keep))]; R.append([v[i:i+16] for i in range(0,len(v),16)])
rows=[]
for a,b in zip(*R): rows+=[a,b]
sheet(rows,sys.argv[1],size=88,w=1460,lead=1.1)
