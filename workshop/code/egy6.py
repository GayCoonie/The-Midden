"""egy6.py - six hieroglyphs no open font has, put together from their nearest relatives."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
from store import *; from skb import *; from compx import TR,P
K=skb('xegy'); g=lambda c: unpack(K[c])[1]
N={}
a=TR(g(0x1372E),.86,.84,0,0); 
N[0x1372D]=(820,a+P("[c]395,915! 545,915! 535,955! 405,955!; ~410,960 340,1010 350,1080; ~530,960 600,1010 590,1080; [c]~440,965 425,1040 450,1100 470,1040 465,965; [c]~480,965 475,1040 495,1100 520,1040 505,965"))
a=TR(g(0x13805),.80,.78,30,0); cx=385; y=835
N[0x13806]=(700,a+P(f"{cx-75},{y} {cx+75},{y}; {cx+75},{y} {cx+100},{y+190}! {cx+66},{y+190}! {cx+52},{y+80}; ~{cx-70},{y+6} {cx-62},{y+110} {cx-12},{y+205} {cx+14},{y+250} {cx+40},{y+200} {cx+44},{y+80}; ~{cx-60},{y+90} {cx-125},{y+150} {cx-150},{y+105}"))
N[0x13AAC]=(1250,P("~300,700 420,640 560,680 760,660 960,690 1080,640 1110,520 1070,400 1110,250 1085,60 1015,40; ~1015,40 1030,240 960,350 760,300 600,330; ~905,325 900,200 865,50 795,40 830,200 800,310; ~600,330 565,180 590,50 520,40 505,200 470,380; ~470,380 440,320 430,200 340,90 295,115 360,240 370,420 330,520 300,640; ~300,640 200,600 120,580 110,630 200,690 260,760 330,760 390,690; o 240,690,15; ~330,740 420,775 465,735 360,700; ~268,765 330,900 480,990 650,985; ~310,765 370,870 490,935 610,925; ~185,600 170,520 225,495; ~1080,640 1140,725 1175,655"))
N[0x13B9E]=(1144,g(0x13B9D)+P("[c]600,285! 890,285! 890,425! 600,425!; 600,355 890,355"))
N[0x13CCE]=(1420,TR(g(0x13CCD),1,1,60,0)+P("[c]~505,770 495,880 525,990 560,880 545,770; ~150,40 70,150 60,290 120,330 150,270"))
N[0x13E12]=(1110,P("~60,250 200,240 340,170; ~70,20 200,80 340,170; 340,170 1010,170; 890,260 1010,170 890,80; ~470,170 540,95 650,80; ~560,170 640,240 740,255"))
import json
recs=dict(K); how=json.load(open(O+'egy_how.json'))
for c,(w,ss) in N.items(): recs[c]=pack(c,ss,w); how[str(c)]='composed here'
write_skb(O+'sk_xegy.skb',[recs[c] for c in sorted(recs)]); json.dump(how,open(O+'egy_how.json','w')); print(len(recs))
pr=dict(l.strip().split('=',1) for l in open('params.sh') if '=' in l and l[0]!='#'); rows=[]
for st in 'WR':
    o=run(st,[recs[c] for c in N],pr['HIS'+st].strip('"')); rows.append([o[c] for c in N])
sheet(rows,'/home/claude/w/wip/egy_six.png',size=150,w=1100,lead=1.15)
