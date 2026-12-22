"""egy10.py - ten hieroglyphs drawn or changed by hand, because the open fonts have the wrong sign, or one drawing for two different signs. Checked against Unicode's chart by eye (egycheck.py finds such cases).
Runs after mendall.py, and takes the ten out of raw_xegy.skb so that a later mending leaves them alone."""
import sys,json
from store import *; from skb import *; from compx import P
K=skb('xegy'); g=lambda c: unpack(K[c])[1]
def q(x,y): return f"{20+4.14*x:.0f},{1036-4.14*y:.0f}"
def L(s): return ' '.join(q(*map(float,t.rstrip('!').split(',')))+('!' if t.endswith('!') else '') for t in s.split())
N={}
N[0x13F55]=(780,P("[c]90,10! 690,10! 690,1010! 90,1010!; [c]220,140! 560,140! 560,880! 220,880!"))
N[0x13F58]=(1090,P("[c]90,10! 1000,10! 1000,1060! 90,1060!; [c]215,135! 875,135! 875,935! 215,935!; 215,610! 400,610! 400,935!; 875,460! 690,460! 690,135!"))
N[0x1393C]=(980,P('~'+L("120,98 110,87 96,76 87,61 96,50 98,32 135,3 170,28 169,60 160,78 164,92 200,102 213,140 220,208!")+'; ~'+L("220,208! 175,214 140,219 110,240 80,246 62,240 73,229 100,221 130,203 190,186!")+'; ~'+L("190,186! 178,140 165,121 140,116 112,122 90,142 60,178 5,210!")+'; ~'+L("5,210! 10,178 28,104 48,58 67,42 76,51 66,80 48,108 40,140 36,162!")+'; ~'+L("120,98 100,107 72,132 36,162!")+'; ~'+L("98,36 125,40 150,31 159,46 153,66 162,78")+'; [c]~'+L("106,43 114,42 116,48 108,49")))
N[0x13981]=(1486,[g(0x13983)[5]]+P("~215,322 480,262 745,248 1010,262 1275,322; ~215,322 430,408 745,452 1060,408 1275,322; ~195,400 440,500 745,540 1050,500 1295,400; ~700,256 652,350 690,430 745,448 800,430 838,350 790,256"))
N[0x143A6]=(660,P("170,1080! 490,1080!; 150,15! 510,15!; ~170,1080 232,800 245,550 226,270 150,15; ~490,1080 428,800 415,550 434,270 510,15"))
import math
c0,r1,r2=(395,327),245,112; ring=lambda r,n,d,o=0: ' '.join(f"{c0[0]+r*math.cos(2*math.pi*i/n+o):.0f},{c0[1]+r*math.sin(2*math.pi*i/n+o):.0f},{d}" for i in range(n))
N[0x14016]=(791,[g(0x14016)[0]]+P(f"o {ring(r1,17,19)}; o {ring(r2,7,19,.3)}"))
N[0x14018]=(1029,g(0x14018)+P('; '.join(f"262,{y} 686,{y}" for y in (645,555,465,375,285,205))))
N[0x14027]=(1250,P("80,30! 1165,30!; ~95,530 190,320 370,150 620,78 870,150 1050,320 1155,520; ~95,530 250,350 420,222 620,172 820,222 1000,350 1155,520; 800,235 800,560; 645,545 1010,215; [c]~1010,215 1090,190 1118,110 1050,95 995,150"))
s=g(0x14067); N[0x14067]=(1237,[z for i,z in enumerate(s) if i not in(3,4)]+P("~592,404 540,325 500,216; ~646,404 698,325 738,216; 592,404 646,404"))
s=g(0x14216); N[0x14216]=(1007,[z for i,z in enumerate(s) if i not in(2,3)]+P("550,384 550,10; ~440,380 392,300 440,238 545,268 645,330 700,380"))
if __name__=='__main__':
    recs=dict(K); how=json.load(open(O+'egy_how.json')); raw=read_skb(O+'raw_xegy.skb')
    for c,(w,ss) in N.items(): recs[c]=pack(c,ss,w); how[str(c)]='composed here'; raw.pop(c,None)
    pr=dict(l.strip().split('=',1) for l in open('params.sh') if '=' in l and l[0]!='#'); rows=[]
    for st in 'WR':
        o=run(st,[recs[c] for c in N],pr['EGY'+st].strip('"')); rows.append([o[c] for c in N])
    sheet(rows,'/home/claude/w/wip/egy_ten.png',size=130,w=1700,lead=1.2)
    if 'try' not in sys.argv: write_skb(O+'sk_xegy.skb',[recs[c] for c in sorted(recs)]); write_skb(O+'raw_xegy.skb',list(raw.values())); json.dump(how,open(O+'egy_how.json','w')); print('stored',len(N))
