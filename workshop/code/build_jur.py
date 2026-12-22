"""build_jur.py - Jurchen: GlyphWiki strokes where identity is certain, pen paths traced from Unifont otherwise."""
import json; import kage,px2path; from skb import *; from store import bbox,O; from ucd import *
D=kage.Dic(); pick={int(k):v for k,v in json.load(open(O+'jur_pick.json')).items()}; recs=[]; how={}
for c in in_block('Jurchen'):
    if c in pick: ss=kage.to_strokes(D.get(pick[c])); how[c]='GlyphWiki '+pick[c]
    else:
        a,ss=px2path.glyph(c,59.0); ss=[S([(x+28,y+6,w) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in ss]; how[c]='Unifont'
    recs.append(pack(c,ss,1000))
write_skb(O+'sk_xjur.skb',recs); json.dump(how,open(O+'jur_how.json','w')); print(len(recs),sum(v=='Unifont' for v in how.values()))
if __name__=='__main__':
    pr=dict(l.strip().split('=',1) for l in open('params.sh') if '=' in l and l[0]!='#'); cs=in_block('Jurchen')[300:396]; R=[]; rec=read_skb(O+'sk_xjur.skb') if 'read_skb' in globals() else None
    from outl import read_skb as rs
    rec=rs(O+'sk_xjur.skb')
    for st in 'WR':
        o=run(st,[rec[c] for c in cs],pr['HGL'+st].strip('"')); v=[o[c] for c in cs]; R.append([v[i:i+16] for i in range(0,96,16)])
    rows=[]
    for a,b in zip(*R): rows+=[a,b]
    sheet(rows,'/home/claude/w/wip/jurchen_01.png',size=88,w=1460,lead=1.1)
