if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import time,subprocess,sys,pickle
from kage import *; from skb import *; import hangul
t=time.time(); D=Dic(); print('dic',len(D.d),round(time.time()-t,1))
lines=["狸猫龍鬱森山川永","浣熊尾巴妖怪電話","한글너구리꼬리뷁","쇼왜의둬휴찢뺨옳","깨얘꿩흙띄췌쀼않","ひらがなカタカナ々","𠀀𪚥𰻝𲎯𱍐㐀㿿","𗀀𗼇𘆄𘞃𘬁𛅰㍿㌍"]
chars=[c for c in dict.fromkeys(''.join(lines))]
recs=[]
for c in chars:
    if 0xac00<=ord(c)<=0xd7a3: recs.append(pack(ord(c),hangul.syllable(*hangul.decompose(ord(c))),1000)); continue
    raw=D.get('u%04x'%ord(c)); recs.append(pack(ord(c),to_strokes(raw),1000)) if raw else print('no',c,hex(ord(c)))
for st,par,tag in (('R','H=60 HMIN=6 BLUR=1 GAPMIN=10 GAP=0.15 FLARE=0.2 PITCH=0.66 RHO=0.24 AXIS=0 TOOTH=0 CELL=5 TOL=2.4 NMAX=3 MOAT=0 MINA=90','m0'),('R','H=60 HMIN=6 BLUR=1 GAPMIN=10 GAP=0.15 FLARE=0.2 PITCH=0.66 RHO=0.24 AXIS=0 TOOTH=0 CELL=5 TOL=2.4 NMAX=2 MOAT=8 MINA=140','m8'),('W','H=45 FRAC=13 ROUGH=1.0 SLIT=1 RHO=0.30 HMIN=5 R=6.5 AXIS=0 CELL=5 TOL=2.4','w')):
    o=run(st,recs,par,'/tmp/k'); print(st,sum(len(g.x) for g in o.values())/len(o))
    sheet([[o.get(ord(c)) for c in l] for l in lines],f'/home/claude/w/wip/han_{tag}_04.png',size=150,w=1300,lead=1.08)
