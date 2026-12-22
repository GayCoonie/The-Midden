"""procink.py - inks the characters that are drawn by rule: box drawing, blocks, mosaics, braille, archaic numerals, selectors."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import sys,json
from skb import *; from ucd import *; import proc,cov
from where import isproc
O='/home/claude/w/out/'
PR=dict(l.strip().split('=',1) for l in open('params.sh') if '=' in l and l[0]!='#'); PR={k:v.strip('"') for k,v in PR.items()}
cs=[c for c in GRAPHIC if isproc(c)]; print(len(cs))
for st in 'WR':
    F=cov.FW if st=='W' else cov.FR; A=[];B=[];bad=[]
    for c in cs:
        g=proc.build(c,F)
        if not g or not g.s:
            bad.append(c); continue
        (B if block(c)=='Archaic Cuneiform Numerals' else A).append(pack(c,g.s,g.adv,g.hs))
    par=PR['PRC'+st]+' AXIS=0'
    o=run(st,A,par,'/tmp/pr'+st); q=run(st,B,(par if st=='W' else par.replace('H=52','H=46')),'/tmp/pq'+st); print(st,len(o),len(q),'blank',[hex(c) for c in bad][:10])
    a=open('/tmp/pr'+st+'.oub','rb').read(); b=open('/tmp/pq'+st+'.oub','rb').read()
    import struct
    n=struct.unpack_from('<I',a,4)[0]+struct.unpack_from('<I',b,4)[0]; open(O+st+'_proc.oub','wb').write(b'OUB1'+struct.pack('<I',n)+a[8:]+b[8:])
