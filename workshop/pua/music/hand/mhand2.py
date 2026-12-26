"""mhand2.py - more signs of music by hand: the accidentals of other tunings, put together from the same flat, natural and sharp as in mhand.py, big and turned time signs, signs that hold letters.
Adds to mhand.P. TX2 {number: [(text, options)]}: Fieldhand's own letters in a sign, options as in mus/mtext.py (staff spaces)"""
import math
import mhand as M
from mhand import sign,at,up,down,P,FINE,FL,NA,SH,G
TX2={}
def s_(c,*r): sign(c,*r,par=FINE)
def stem(x,t,b,w=.6): return '[w%.2f] %d,%d %d,%d'%(w,x,t,x+2,b)
def bowl(x): return '[w1.] ~ %d,14 %d,48 %d,36 %d,-4 %d,-36 %d,-54'%(x+14,x+44,x+82,x+80,x+50,x+13)
def lbowl(x): return '[w1.] ~ %d,14 %d,48 %d,36 %d,-4 %d,-36 %d,-54'%(x+78,x+48,x+10,x+12,x+42,x+79)
def fl(x=0,t=182,b=-48): return stem(x+10,t,b)+' ; '+bowl(x)
def rf(x=0,t=182,b=-48): return stem(x+79,t,b)+' ; '+lbowl(x)
def full(x,l=False): return '[n w1.5] %d,12 %d,18 ; [n w1.6] %d,-12 %d,0 ; [n w1.2] %d,-34 %d,-24'%((x+34,x+66,x+26,x+68,x+24,x+46) if not l else (x+30,x+62,x+24,x+68,x+48,x+72))
def nat(x=0,lt=142,lb=-60,rt=60,rb=-142): return '[w.6] %d,%d %d,%d ; [w.6] %d,%d %d,%d ; [w1.2] %d,-56 %d,-36 ; [w1.2] %d,36 %d,56'%(x+10,lt,x+9,lb,x+66,rt,x+68,rb,x+8,x+68,x+8,x+68)
def sh(x=0,b1=-134,t1=122,b2=-122,t2=140): return '[w.5] %d,%d %d,%d ; [w.5] %d,%d %d,%d ; [w1.3] %d,-55 %d,-27 ; [w1.3] %d,30 %d,57'%(x+28,b1,x+30,t1,x+70,b2,x+72,t2,x+4,x+96,x+4,x+98)
def hs(x=0,b=-134,t=136): return '[w.52] %d,%d %d,%d ; [w1.3] %d,-52 %d,-28 ; [w1.3] %d,32 %d,56'%(x+35,b,x+37,t,x+2,x+70,x+2,x+72)
def s3(x=0,b1=-146,t3=146): return '[w.48] %d,%d %d,130 ; [w.48] %d,-140 %d,140 ; [w.48] %d,-132 %d,%d ; [w1.25] %d,-62 %d,-24 ; [w1.25] %d,24 %d,62'%(x+26,b1,x+27,x+65,x+66,x+104,x+106,t3,x+2,x+130,x+2,x+132)
def ds(x=0,y=0,s=1.): return at('[w1.6] 6,-46 94,48 ; [w.75] 8,46 92,-46',x,y,s)
def tu(x,y,s=1.): return '[n c w.8] %d,%d %d,%d %d,%d ; [n w1.1] %d,%d %d,%d'%(x-22*s,y-44*s,x,y-5*s,x+23*s,y-43*s,x-9*s,y-31*s,x+10*s,y-30*s)
def td(x,y,s=1.): return '[n c w.8] %d,%d %d,%d %d,%d ; [n w1.1] %d,%d %d,%d'%(x-22*s,y+43*s,x,y+5*s,x+23*s,y+44*s,x-9*s,y+30*s,x+10*s,y+31*s)
right=lambda x,y,w=.9: '[w%.2f] %d,%d %d,%d! %d,%d'%(w,x-40,y+25,x,y,x-42,y-24)
dash=lambda x0,y0,x1,y1,w=1.1: '[w%.2f] %d,%d %d,%d'%(w,x0,y0,x1,y1)
# arrows with solid heads
s_(0xE270,fl(t=186),tu(11,218)); s_(0xE271,fl(b=-134),td(12,-168)); s_(0xE272,nat(lt=172),tu(10,204)); s_(0xE273,nat(rb=-176),td(68,-208)); s_(0xE274,sh(t2=180),tu(72,214)); s_(0xE275,sh(b1=-172),td(28,-204))
s_(0xE276,ds(s=.92),stem(86,112,44,.6),tu(87,146,1.15)); s_(0xE277,ds(s=.92),stem(12,-44,-110,.6),td(13,-144,1.15)); s_(0xE278,fl(t=208),fl(74),tu(11,240)); s_(0xE279,fl(b=-130),fl(74),td(12,-164))
s_(0xE27A,stem(36,112,-60,.7),tu(37,150,1.4)); s_(0xE27B,stem(33,158,0,.7),td(34,-37,1.4))
s_(0xE280,rf()); s_(0xE281,rf(),fl(88)); s_(0xE282,hs()); s_(0xE283,s3()); s_(0xE284,at(rf(),sx=.75,sy=1)); s_(0xE285,at(rf(),sx=.75,sy=1),fl(74))
s_(0xE290,rf(t=204),tu(80,238)); s_(0xE291,rf(b=-148),td(81,-182)); s_(0xE292,rf(t=204),full(0,1),tu(80,240)); s_(0xE293,rf(b=-152),full(0,1),td(81,-186))
MB=[lbowl(0),bowl(66)]
s_(0xE294,*MB,stem(78,180,-50),tu(79,212)); s_(0xE295,*MB,stem(78,182,-176),td(80,-210)); s_(0xE296,*MB,stem(78,182,-50),full(0,1)); s_(0xE297,*MB,stem(78,172,-50),full(0,1),tu(79,204)); s_(0xE298,*MB,stem(78,182,-176),full(0,1),td(80,-210))
s_(0xE299,hs(t=184),tu(37,218)); s_(0xE29A,hs(b=-184),td(35,-218)); s_(0xE29B,s3(t3=196),tu(106,230)); s_(0xE29C,s3(b1=-186),td(26,-220))
# one, two, three open arrowheads (Helmholtz-Ellis, Stockhausen)
for n in(1,2,3):
    U=lambda x,y: [up(x,y-42*j,.7) for j in range(n)]; D=lambda x,y: [down(x,y+42*j,.7) for j in range(n)]; k=(n-1)*42; b=0xE2C0+10*(n-1)
    s_(b,fl(),fl(74,b=-124-k),*D(86,-136-k)); s_(b+1,fl(b=-118-k),*D(12,-130-k)); s_(b+2,nat(rb=-150-k),*D(68,-162-k)); s_(b+3,sh(b2=-184-k),*D(70,-196-k)); s_(b+4,ds(0,4,.86),stem(44,-56,-112-k,.55),*D(45,-124-k))
    s_(b+5,fl(t=190+k),fl(74),*U(10,202+k)); s_(b+6,fl(t=196+k),*U(10,208+k)); s_(b+7,nat(lt=150+k),*U(10,162+k)); s_(b+8,sh(t1=182+k),*U(30,196+k)); s_(b+9,ds(0,-6,.86),stem(44,112+k,54,.55),*U(45,124+k))
s_(0xED50,stem(6,92,-56,.9),up(7,102)); s_(0xED51,stem(6,102,-30,.9),down(7,-42)); s_(0xED52,fl(t=196),up(10,208)); s_(0xED53,fl(b=-118),down(12,-130)); s_(0xED54,nat(lt=150),up(10,162)); s_(0xED55,nat(rb=-150),down(68,-162)); s_(0xED56,sh(t1=182),up(30,196)); s_(0xED57,sh(b2=-184),down(70,-196))
s_(0xED58,stem(32,90,-90,.75),dash(4,-6,64,14,1.45)); s_(0xED59,fl(38),dash(4,112,92,136)); s_(0xED5A,'[w.55] 32,-196 34,186','[w.55] 66,-186 68,198',dash(6,-84,94,-58,1.4),dash(6,-14,95,12,1.4),dash(6,56,96,82,1.4))
s_(0xED5B,fl(t=228),dash(10,226,104,228,.9),right(130,229)); s_(0xED5C,fl(t=164),dash(10,162,102,164,.9),right(128,165)); s_(0xED5D,sh(t2=220),dash(68,216,112,218,.9),right(138,219)); s_(0xED5E,sh(t2=170),dash(68,166,112,168,.9),right(138,169))
# with a bar on top
s_(0xE2F0,fl(),fl(74),dash(-44,176,44,181,.9)); s_(0xE2F1,fl(),dash(-44,174,46,179,.9)); s_(0xE2F2,nat(lt=146),dash(-44,144,48,149,.9)); s_(0xE2F3,sh(t1=176),dash(-22,172,82,178,.9)); s_(0xE2F4,ds(0,-4,.94),stem(47,110,52,.6),dash(2,108,96,113,.8)); s_(0xE2F5,rf(),dash(42,176,136,181,.9)); s_(0xE2F6,stem(56,136,-138,.6),dash(16,-8,96,18,1.4),dash(4,134,108,139,.9))
# with flags
fg=lambda x,y: dash(x+2,y,x+54,y+22,1.2)
s_(0xE420,stem(9,132,-156),fg(8,112)); s_(0xE421,stem(9,132,-156),fg(8,112),fg(8,64)); s_(0xE422,hs()); s_(0xE423,hs(t=136),fg(36,114)); s_(0xE424,hs(t=196),fg(36,174),fg(36,124)); s_(0xE425,sh()); s_(0xE426,sh(t2=192),fg(71,170)); s_(0xE427,sh(t2=242),fg(71,220),fg(71,168)); s_(0xE428,s3()); s_(0xE429,s3(t3=188),fg(105,166)); s_(0xE42A,s3(t3=240),fg(105,218),fg(105,166)); s_(0xE430,fl())
s_(0xE440,fl(38),dash(4,96,92,120),dash(4,136,92,160)); s_(0xE441,fl()); s_(0xE442,fl(32),dash(4,112,84,136)); s_(0xE443,rf()); s_(0xE444,hs()); s_(0xE445,sh()); s_(0xE446,stem(66,128,-128,.6),dash(6,-74,130,-38,1.4),dash(6,-18,132,18,1.4),dash(6,38,132,74,1.4)); s_(0xE447,'[w.55] 48,-150 50,142','[w.55] 88,-142 90,150',dash(6,-74,130,-38,1.4),dash(6,-18,132,18,1.4),dash(6,38,132,74,1.4))
s_(0xE460,'[w.65] 10,54 12,-196','[w1.] 12,50 122,-4! 13,-60'); s_(0xE461,'[w.6] 42,-140 44,130','[w.6] 98,-130 100,140','[w1.15] 8,66 182,2! 8,-64')
s_(0xE472,stem(32,130,-148),dash(4,12,62,34,1.45)); s_(0xE473,'[w.6] 32,-146 34,136','[w.6] 64,-138 66,148',dash(4,4,96,30,1.45)); s_(0xE474,'[w.6] 32,-150 34,146','[w.6] 70,-146 72,156','[w.6] 108,-138 110,164',dash(4,-2,142,36,1.45))
s_(0xE478,fl(),full(0)); s_(0xE480,rf(),full(0,1)); s_(0xE47D,ds(0,0,1.42)); s_(0xE481,at(SH,100,0,sx=-1,sy=1)); s_(0xE482,at(NA,76,0,sx=-1,sy=1)); s_(0xE483,rf(),rf(74)); s_(0xE484,at(fl(),94,0,sx=-1,sy=-1)); s_(0xE485,at(fl(),94,0,sx=-1,sy=-1),at(fl(),168,0,sx=-1,sy=-1)); s_(0xE486,fl(4),stem(-8,180,6,.6))
# with a figure
for i,d in enumerate('1235'): s_(0xE450+i,sh()); TX2[0xE450+i]=[(d,dict(box=(1.06,2.08),x=1.08))]
for i,d in enumerate('1234'): s_(0xE454+i,fl()); TX2[0xE454+i]=[(d,dict(box=(.92,1.92),x=.46))]
s_(0xE47E,sh(58)); TX2[0xE47E]=[('4',dict(box=(1.48,2.47),x=.02))]; s_(0xE47F,fl(78,t=138)); TX2[0xE47F]=[('4',dict(box=(1.5,2.55),x=.02))]
for c,d in((0xE48A,'3'),(0xE48C,'6'),(0xE48E,'4')): s_(c,stem(36,166,72,.75),tu(37,202,1.15)); s_(c+1,stem(36,-72,-168,.75),td(37,-204,1.15)); TX2[c]=TX2[c+1]=[(d,dict(box=(-.52,.52),mid=.37))]
# the plain ones again
s_(0xED30,fl(),fl(74)); s_(0xED31,fl(18),stem(4,180,6)); s_(0xED32,fl()); s_(0xED33,fl(38),dash(4,112,92,136)); s_(0xED34,nat()); s_(0xED35,hs()); s_(0xED36,sh()); s_(0xED37,s3()); s_(0xED38,ds())
s_(0xEA63,at(fl(),5,36,.9),at(fl(),58,36,.9)); s_(0xEA64,at(fl(),3,36,.9)); s_(0xEA65,at(nat(),3,47,.75)); s_(0xEA66,at(sh(),3,46,.8)); s_(0xEA67,ds(5,50)); s_(0xECC1,at(fl(),0,36,.9),at(fl(),26,38,.9),at(fl(),52,35,.9)); s_(0xECC2,at(sh(),0,46,.8),ds(84,50,.9))
c_=lambda r,dx,dy,s: at(r,dx,dy,s,1.35); s_(0xED60,c_(fl(),0,74,1.35)); s_(0xED61,c_(nat(),0,148,1.13)); s_(0xED62,c_(sh(),0,146,1.2)); s_(0xED63,ds(0,90,1.8)); s_(0xED64,c_(fl(),0,74,1.3),c_(fl(),98,72,1.3)); s_(0xED65,c_(sh(),0,146,1.2),ds(122,146,1.2)); s_(0xED66,c_(fl(),0,74,1.3),c_(fl(),96,72,1.3),c_(fl(),192,75,1.3))
# time: plus and so on, turned signs, the big ones of the lute books
s_(0xE08C,'[w1.1] 14,-3 214,2','[w1.1] 112,-98 114,100'); s_(0xE08D,'[w.8] 14,-2 124,2','[w.6] 68,-58 70,60'); s_(0xE08F,'[w1.2] 14,-37 212,-34','[w1.2] 14,35 212,39'); s_(0xE090,'[w1.2] 14,-2 210,3'); s_(0xE091,'[w1.35] 18,-70 162,74','[w1.] 20,72 160,-72'); s_(0xE09C,'[w1.3] 24,-150 178,152','[w1.] 20,152 182,-150')
C8=P[0xE08A][0]; C9=P[0xE08B][0]
s_(0xECEA,at(C8,184,0,sx=-1,sy=-1)); s_(0xECEB,at(C9,184,0,sx=-1,sy=-1)); s_(0xECFA,at(C8,184,0,sx=-1,sy=1)); s_(0xECFB,at(C9,184,0,sx=-1,sy=1))
s_(0xEBEC,at(C8,-14,0,2.25,1.5)); s_(0xEBED,at(C8,-14,0,2.25,1.5),'[w1.] 214,-300 218,304')
RI='[c w1.5] ~ 318,176 214,222 94,184 18,74 14,-60 80,-172 206,-222 338,-184 424,-80 432,48 372,140'; s_(0xEBEA,RI,'[w1.] 224,-304 228,304'); TX2[0xEBEF]=[('3',dict(box=(-2.25,2.25),x=.05,w=1.5))]; P[0xEBEF]=('',FINE)
# clefs that are a G, the small one of Petrucci, the drum
for c,b in((0xE900,(-.92,.92)),(0xEA24,(0,2.12))): P[c]=('',FINE); TX2[c]=[('G',dict(box=b,x=.03,w=1.2))]
s_(0xE901,at(G,0,95,.64,.85)); s_(0xED70,'o 128,-116,20','o 134,78,18'); TX2[0xED70]=[('8',dict(box=(-2.05,1.75),x=.05,w=1.2))]
# letters over the music
CR=lambda x: '[w.95] %d,206 %d,290! %d,292'%(x+8,x+9,x+112)
s_(0xE862,CR(0)); s_(0xE863,'[w.95] 6,292 111,291! 112,206'); o=dict(box=(0,2.06),x=.04,w=1.05)
for c,t,x in((0xE860,'H',146),(0xE861,'N',130),(0xE86A,'CH',294),(0xE86B,'RH',284)): s_(c,CR(x)); TX2[c]=[(t,o)]
for c,t,k in((0xE864,'Th',{}),(0xE865,'Th',dict(mir=1)),(0xE866,'Th',dict(rot=1)),(0xE867,'Th',dict(rot=1,mir=1)),(0xE868,'T',{}),(0xE869,'T',dict(rot=1,mir=1)),(0xE848,'C',dict(box=(-.05,1.9))),(0xE849,'½C',dict(box=(-.1,2.))),(0xEC58,'N',dict(box=(-.47,.47))),(0xEDEE,'L',dict(box=(1.83,2.72))),(0xEDEF,'R',dict(box=(1.81,2.72))),(0xE2B6,'13',dict(box=(-.43,.43),maxw=.76)),(0xE2B7,'13',dict(box=(-.43,.43),maxw=.76,rot=1))): P[c]=('',FINE); TX2[c]=[(t,dict(o,**k))]
for i,W in enumerate((164,191,250,304,366)): n=i+2; s_(0xE8CD+i,'[w.7] 6,238 8,286! %d,289! %d,240'%(W-9,W-6),*['o %d,%d,17'%(W/2+(j-(n-1)/2)*min(62,(W-30)/(n-.99)),8+3*(j%2)) for j in range(n)]); TX2[0xE8CD+i]=[(str(n),dict(box=(.62,2.02),mid=W/200,w=1.1))]
# some that the automatic way (mrest.py) can't do
s_(0xE0AA,ds()); s_(0xE0AB,'[c w.42] ~ 92,46 62,66 26,58 2,26 0,-20 24,-56 62,-66 96,-46 112,-8 108,24',at('[w1.15] 6,-46 94,48 ; [w.6] 8,46 92,-46',18,0,.74))
s_(0xE2B2,'[n w.72] 12,50 14,-60','[w.95] 10,-62 62,-53'); s_(0xE2B3,'[w.95] 6,58 58,66','[n w.72] 54,66 52,-50'); s_(0xE2E3,'[w.6] 54,140 56,-140',dash(4,-14,106,20,1.3)); s_(0xE2E5,'[w.6] 38,-140 40,152','[w.6] 72,-134 74,160',dash(4,-12,108,24,1.3))
s_(0xE9E0,'[w.75] 12,164 14,-22','[w1.1] ~ 14,28 44,56 80,42 84,2 56,-34 18,-50')
for c,d in((0xEA32,'N'),(0xEA36,'I'),(0xEA3E,'X')): P[c]=('',FINE); TX2[c]=[(d,dict(box=(0,1.47),x=.05,sl=.2,w=1.25))]
s_(0xEDA8,'[w.95] 6,98 102,127','[w.42] 51,78 57,148'); s_(0xEDA9,'[n w.95] 8,239 78,241','[n w.95] 8,250 78,253')
def turn(pts,a,dx,dy): c,s=math.cos(a),math.sin(a); return ' '.join('%.0f,%.0f%s'%(x*c-y*s+dx,x*s+y*c+dy,e) for x,y,e in pts)
W8=[]
for i in range(8):      # open arrows and arrowheads in the eight directions, clockwise from up; they begin at 0 and stand on the line
    a=-math.pi/4*i
    for c,L in((0xEB70,[[(1,-98,''),(-1,94,'')],[(-43,32,''),(0,96,'!'),(46,34,'')]]),(0xEB88,[[(-38,-42,''),(0,42,'!'),(41,-40,'')]])):
        q=[(x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a)) for l in L for x,y,_ in l]; x0=8-min(x for x,_ in q); y0=103 if c==0xEB70 else 50; 
        for l in L: # a line is as thick in every direction: more pressure where the nib is thin
            for u,v in zip(l,l[1:]): W8.append((c+i,turn([u,v],a,x0,y0),u,v,a))
def even(u,v,a,want):
    d=math.degrees(math.atan2(v[1]-u[1],v[0]-u[0])+a)%180; D=[0,15,30,45,60,75,90,105,120,135,150,165,180]; H=[61,52,47,39,49,74,84,95,97,94,80,69,61]; j=min(11,int(d//15)); return want/(H[j]+(H[j+1]-H[j])*(d-15*j)/15)
ARR={}
for c,s,u,v,a in W8: ARR.setdefault(c,[]).append('[n w%.2f] %s'%(even(u,v,a,62 if c<0xEB80 else 68),s.replace('!','')))
for c,r in ARR.items(): s_(c,*r)

NEW=[c for c in P if isinstance(c,int)]
