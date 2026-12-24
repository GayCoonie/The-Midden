"""ov8.py - repairs after the whole chart was laid beside the finished font (chartcmp.py): letters that showed another letter than the chart, or that could be read as another one.
FIX = the characters this module writes. Everything else in the other modules stays."""
import ov1,ov2,ov3
import ovbase as B
from ovbase import *; from ovbase import _v
N0=set(OV); FIX=[]
def F(c,v,**kw): D(c,v,**kw); FIX.append(c)
def sm(v):
    """a small capital, by the rule of ov5"""
    b=v.b; w=b[2]-b[0]; return small(v,.9 if w<420 else .84 if w<640 else .78,min(.66,455./max(455.,b[3])))
M1=lambda v,dx=0.,dy=0.,s=1.: _v(v).do([s,0.,0.,s,dx,dy])
# ---- a closed u has a round foot and a lid that sticks out, or it is a box
LID=lambda w: path(f'[w.78] -42,470 ~{w*.5:.0f},440 {w+48},478')
F(0xE4A9,path('[w1.04] 38,452 ~34,250 ~62,80 ~150,6 ~262,34 ~322,160 ~334,300 334,458')+LID(372)); F(0xE4AC,path('[w1.02] 34,450 ~32,230 ~56,70 ~130,8 ~205,60 ~236,200 240,456;[w1.02] 240,210 ~262,70 ~336,8 ~416,62 ~446,220 450,458')+LID(484))
F(0xE4AB,path('[w1.04] 36,452 ~32,240 ~48,70 ~110,8 ~172,50 ~204,158;[w1.02] 204,158 ~232,48 ~300,8 ~364,70 ~380,240 380,458')+LID(416))
# ---- slanted to the left, so that one sees it
for i,ch in enumerate('abdəilmnoøœrstuy'): F(0xE430+i,L(ch).sl(-.36))
F(0xE546,L('ı').sl(-.36)); F(0xE4F5,up(L('s').sl(-.36)))
# ---- without a dot
def undot(ch):
    v=L(ch); P=sorted(shapely.get_parts(v.a),key=lambda g:g.bounds[1]); q=P[-1].convex_hull.buffer(7).difference(P[0].buffer(1.5)); q=max(shapely.get_parts(q),key=lambda g:g.area); return v.cutp(*q.exterior.coords[:-1])
F(0xE528,undot('𝐢')); F(0xE52A,undot('𝒊')); m=undot('𝚒'); F(0xE53E,m,adv=620)
# ---- the wide h: one arch, like Һ
H=L('Һ'); hook=head(H,'ɦ'); F(0xEE48,hook); F(0xEE49,tail(H,'ꜧ')); F(0xE50F,flag(H)); lh=peak(H,'l','[w.7] 0,-50 ~-45,22 ~-108,28 ~-165,-22')
for c,v in((0x100D78,lh),(0x100D96,hook),(0x100D97,tail(H,'ꜧ')),(0x100F32,flag(H))): F(c,sm(v))
# ---- strokes that cross the letter where the chart has them
b=L('D').b; DR=L('D')+path('[w.8] -150,-6 112,12',b[2]-26,455); F(0xEE45,DR); F(0x100D93,sm(DR)); x=L('H').leg('l',530)[0]; HL=L('H')+path('[w.8] -108,-8 112,10',x,560); F(0xEE46,HL); F(0x100D94,sm(HL))
F(0xF0C9,over(rcurlc('o'))); F(0x100E2A,sm(L('Ꙋ'))); q=L('ᴊ'); F(0x100EC8,q.mv(500-(q.b[0]+q.b[2])/2),adv=1000)
# ---- Shidinn: three middle letters with a shape of their own, hung lower like the others
DN=-183.
F(0xF1BC2,path('[w1.] 62,690 ~205,722 ~352,690 ~398,570 ~350,440 ~215,372 78,372;[w1.] 84,372 ~86,190 80,0').mv(0,DN)); F(0xF1BC6,(path('[w1.] 402,700 ~230,706 ~90,560 ~62,350 ~120,120 ~262,8 416,4;[w1.] 402,712 ~410,360 412,-10')+path('[w.7] 352,706 474,716;[w.7] 356,-4 478,8')).mv(0,DN))
F(0xF1BD3,path('[w1.] 400,520 ~384,660 ~262,722 ~128,672 ~82,532 ~122,408 ~236,336 ~262,290 ~258,140 256,6;[w.86] 84,-6 ~250,2 448,16').mv(0,DN))
# ---- arrows without a point above them; oblique angles that are as tall as the other angles
F(0xF7E3,V((),[q for q in ST.table()[0xF7E3][0] if min(p[1] for p in q.p)<900]))      # the shared path had a scrap of the chart's text in it
A6='[w.92] 76,560 196,64;[w.92] 186,58 548,68'; A7='[w.92] 588,498 214,492;[w.92] 224,500 82,20'
F(0x29A6,path(A6)); F(0x29A7,path(A7)); F(0x101468,path('[w.92] 24,66 384,58;[w.92] 374,62 500,560')); F(0x101469,path('[w.92] 26,492 396,498;[w.92] 386,500 530,20'))
# ---- the glass whose lens is on the left
F(0x1F50D,L('🔍').mir()); F(0x101340,L('🔍'))
# ---- Arabic: a high hamza is small and stands high; it leaves room for the join
HZ='[w.86] ~262,238 ~196,266 ~118,232 ~92,165 ~128,108 ~222,112;[w.86] 62,10 ~160,52 286,92'
hz=lambda x,y,s: path(HZ).do([s,0.,0.,s,x,y])
F(0x674,hz(-10,352,.8),adv=300)
J=lambda a,b_: path(f'[w.95] {a},26 {b_},38')
F(0x101020,L('ا')+hz(195,352,.8),adv=510); F(0x101021,M1('ﺎ')+J(230,500)+hz(190,352,.8),adv=450); F(0x101022,L('و')+hz(355,352,.8),adv=671); F(0x101023,M1('ﻮ')+J(370,690)+hz(368,352,.8),adv=640)
F(0x101025,M1('ﻮ')+M1('\u064f',90,-90)+J(370,690)+hz(368,352,.8),adv=640)
F(0x101026,L('ى')+hz(700,352,.8),adv=1027); F(0x101027,M1('ﻰ')+J(640,925)+hz(620,330,.8),adv=875); F(0x101028,L('ﯨ')+hz(190,352,.8),adv=510); F(0x101029,M1('ﯩ')+J(240,560)+hz(215,330,.8),adv=510)
# heh with a hamza, and teh marbuta, in the shapes of heh goal
TD=lambda x,y: M1('\ufbb4',x-139,y-535)
F(0x1010C7,L('ﮧ')+hz(130,330,.68)); F(0x1010C8,L('ﮨ')+hz(12,372,.68)); F(0x1010C9,L('ﮩ')+hz(105,190,.68)); F(0x1010CC,L('ﮨ')+TD(124,440)); F(0x1010CD,L('ﮩ')+TD(215,235))
OV[0x1010C7][1]['adv']=440; OV[0x1010C8][1]['adv']=OV[0x1010CC][1]['adv']=227; OV[0x1010C9][1]['adv']=OV[0x1010CD][1]['adv']=385
# a hamza through the line that lengthens words: its foot below the line, its head above
F(0x883,path('[w.95] 0,24 ~180,30 420,36')+path('[w.86] ~262,232 ~196,262 ~116,226 ~86,130 ~96,20 ~150,-44 ~205,-60;[w.86] 58,-124 ~170,-88 300,-58'),adv=365)
if __name__=='__main__': print(len(FIX),' '.join('%X'%c for c in FIX))
