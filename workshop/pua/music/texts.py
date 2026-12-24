"""texts.py - the notation signs that are letters or numbers. Every font writes them with its own.
TX[code] = dict(p=[(text, options)], l=[(x0,y0,x1,y1,half width)], f=(code of the frame, 'ring'|'fill'), cut=True). All measures are staff spaces.
options: cap= height of the capitals, xh= height of the small letters, box=(y0,y1) the text exactly between two heights, x left edge or mid middle, y base line, sl slant, w weight, gap, rot, mir"""
from names import N,CODE
TX={}
def t(c,*p,**k): TX[c if isinstance(c,int) else CODE[c]]=dict(p=[(s,dict(o)) for s,o in p],**k)
SL=.20
# time signatures
for i in range(10):
    d=str(i); t(0xE080+i,(d,dict(box=(-1,1),x=.08,w=1.3))); t(0xECE0+i,(d,dict(box=(-1,1),x=.08,w=1.3,rot=1))); t(0xECF0+i,(d,dict(box=(-1,1),x=.08,w=1.3,mir=1)))
for c,a,b in((0xE097,'1','4'),(0xE098,'1','2'),(0xE099,'3','4'),(0xE09A,'1','3'),(0xE09B,'2','3')): t(c,(a,dict(box=(0,1),mid=.42,w=1.05)),(b,dict(box=(-1,0),mid=1.32,w=1.05)),l=[(.35,-.85,1.38,.85,.05)])
t(0xEC85,('2',dict(box=(-1,1),x=.08,w=1.3)),lw=[(.5,-1.45,.5,1.45,.06)]); t(0xEC86,('3',dict(box=(-1,1),x=.08,w=1.3)),lw=[(.5,-1.45,.5,1.45,.06)])
t(0xE045,('D.S.',dict(cap=1.75,x=.04))); t(0xE046,('D.C.',dict(cap=1.75,x=.04)))
# octaves
O_=dict(cap=1.85,sl=SL)
for c,s in {0xE510:'8',0xE514:'15',0xE517:'22'}.items(): t(c,(s,dict(box=(0,1.85),sl=SL,x=0)))
def oct_(c,num,su,up): t(c,(num,dict(box=(0,1.85),sl=SL,x=0)),(su,dict(xh=.9,sl=SL,after=.12,y=.9 if up else 0)))
for c,a in {0xE511:('8','va',1),0xE512:('8','va',0),0xE513:('8','ba',0),0xE515:('15','ma',1),0xE516:('15','ma',0),0xE518:('22','ma',1),0xE519:('22','ma',0),0xE51C:('8','vb',0),0xE51D:('15','mb',0),0xE51E:('22','mb',0)}.items(): oct_(c,*a)
t(0xE51F,('bassa',dict(xh=.92,sl=SL,x=0))); t(0xEC90,('loco',dict(xh=.92,sl=SL,x=0)))
for i,ch in enumerate('abmv'): t(0xEC91+2*i,(ch,dict(xh=.92,sl=SL,x=0))); t(0xEC92+2*i,(ch,dict(xh=.92,sl=SL,x=0,y=.88)))
# loud and soft
for n,s in dict(Piano='p',Mezzo='m',Forte='f',Rinforzando='r',Sforzando='s',Z='z',Niente='n',PPPPPP='pppppp',PPPPP='ppppp',PPPP='pppp',PPP='ppp',PP='pp',MP='mp',MF='mf',PF='pf',FF='ff',FFF='fff',FFFF='ffff',FFFFF='fffff',FFFFFF='ffffff',FortePiano='fp',Forzando='fz',Sforzando1='sf',SforzandoPiano='sfp',SforzandoPianissimo='sfpp',Sforzato='sfz',SforzatoPiano='sfzp',SforzatoFF='sffz',Rinforzando1='rf',Rinforzando2='rfz').items(): t('dynamic'+n,(s,dict(xh=1.12,sl=SL,x=-.05,w=1.35)))
t(0xE566,('tr',dict(xh=1.1,sl=SL,x=0,w=1.15)))
# pedal
t(0xE650,('Ped.',dict(cap=2.2,x=0))); t(0xE651,('P',dict(cap=2.2,x=0))); t(0xE652,('e',dict(cap=2.2,x=0))); t(0xE653,('d',dict(cap=2.2,x=0))); t(0xE654,('.',dict(cap=2.2,x=0))); t(0xE659,('Sost.',dict(cap=2.2,x=0))); t(0xE65A,('S',dict(cap=2.2,x=0)))
# numbers in rings, tapping
for i in range(10): t(0xE833+i,(str(i),dict(box=(.48,1.68),mid=1.08)),f=(0xE833,'ring'))
for i in range(4): t(0xE84A+i,(str(10+i),dict(box=(.56,1.60),mid=1.06,gap=-60)),f=(0xE833,'ring'))
t(0xE840,('T',dict(box=(.06,1.06),mid=.795)),f=(0xE840,'ring')); t(0xE841,('T',dict(box=(0,1),x=0)))
# tuplets
for i in range(10): t(0xE880+i,(str(i),dict(box=(0,1.5),x=0,sl=SL,w=1.15)))
# figured bass, fingering
FB={0xEA50:'0',0xEA51:'1',0xEA52:'2',0xEA54:'3',0xEA55:'4',0xEA57:'5',0xEA5B:'6',0xEA5D:'7',0xEA60:'8',0xEA61:'9'}
for c,s in FB.items(): t(c,(s,dict(box=(0,1),x=.08,w=1.2)))
h=.05
for c,s,l in((0xEA53,'2',[(.86,-.30,.86,.38,h)]),(0xEA56,'4',[(.97,-.10,.97,.55,h)]),(0xEA58,'5',[(.93,.62,.93,1.26,h)]),(0xEA59,'5',[(.50,1.24,1.25,.62,h*.6)]),(0xEA5A,'5',[(.05,-.18,1.0,1.18,h)]),(0xEA5C,'6',[(.45,.60,1.45,.10,h*.6)]),(0xEA5E,'7',[(.12,.64,.12,1.24,h)]),(0xEA5F,'7',[(.05,.66,1.15,.22,h*.6)]),(0xEA62,'9',[(-.10,1.05,1.2,.45,h*.6)]),(0xEA6F,'6',[(.10,1.24,.95,.60,h*.6)]),(0xECC0,'7',[(.05,.18,1.05,.60,h)])): t(c,(s,dict(box=(0,1),x=.08,w=1.2)),lw=l)
for c,s in list({0xED10+i:str(i) for i in range(6)}.items())+[(0xED24,'6'),(0xED25,'7'),(0xED26,'8'),(0xED27,'9')]: t(c,(s,dict(box=(0,1),x=.08,w=1.2)))
for i in range(10): t(0xED80+i,(str(i),dict(box=(0,1),x=.05,sl=SL,w=1.1)))
t(0xED16,('T',dict(box=(0,1),x=.08,w=1.1)))
for n,s in dict(PLower='p',TLower='t',ILower='i',MLower='m',ALower='a',CLower='c',XLower='x',ELower='e',OLower='o',QLower='q',SLower='s').items(): t('fingering'+n,(s,dict(xh=1.0,sl=SL,x=0)))
# functional harmony
for i in range(10): t(0xEA70+i,(str(i),dict(box=(0,2.84),x=.08)))
U_=dict(cap=2.9,x=.08); W_=dict(xh=2.12,x=.08)
for n,s in dict(D='D',G='G',N='N',P='P',S='S',T='T',V='V',F='F',I='I',K='K',L='L',M='M').items(): t(f'function{n}Upper',(s,U_)); t(f'function{n}Lower',(s.lower(),W_)) if n!='F' else None
t(0xED03,('r',W_)); t(0xED02,('N',dict(cap=1.5,x=.08,y=1.38)))
t(0xEA7D,('S',dict(cap=2.1,x=.08,y=.92)),('S',dict(cap=2.1,after=-.45,y=-1.05))); t(0xEA7E,('s',dict(xh=1.6,x=.08,y=.60)),('s',dict(xh=1.6,after=-.35,y=-.85)))
t(0xEA81,('D',dict(cap=2.1,x=.08,y=.82)),('D',dict(cap=2.1,after=-.5,y=-1.02))); t(0xEA82,('D',dict(cap=2.1,x=.08,y=.82)),('D',dict(cap=2.1,after=-.5,y=-1.02)),l=[(-.05,.45,1.35,3.15,.06)])
# lute
for c,s in zip(range(0xEBC0,0xEBCD),'abcdefghiklmn'): t(c,(s,dict(xh=.97,x=0)))
t(0xEBCD,('a',dict(xh=.97,x=0)))
for i in range(3): t(0xEBCE+i,('a',dict(xh=.97,x=.72+.43*i)),l=[(.05+.43*j,-.12,.50+.43*j,1.2,.055) for j in range(i+1)])
for i in range(10): t(0xEBE0+i,(str(i),dict(box=(0,1.2),x=.08)))
for c,s in zip(range(0xEC00,0xEC17),'abcdefghiklmnopqrſtvxyz'): t(c,(s,dict(xh=1.38,x=0,w=1.1)))
for c,s in zip(range(0xEC17,0xEC24),'ABCDEFGHIKLMN'): t(c,(s,dict(cap=2.05,x=0,w=1.1)))
# German organ books: c with the sign for "is" is c sharp
for k,(c0,o,cs) in enumerate(((0xEE00,dict(cap=2.38),'CCDDEFFGGABH'),(0xEE0C,dict(xh=1.22),'ccddeffggabh'))):
    for i,ch in enumerate(cs):
        s=ch+('\uA76D' if i in(1,3,6,8) else ''); t(c0+i,(ch,dict(o,x=.1)),*([('\uA76D',dict(o,after=-.02))] if len(s)>1 else []))
# scale steps, proportions
for i in range(9): t(0xEF00+i,(str(i+1),dict(box=(0,1.5),x=.1)),l=[(.10,1.78,.46,2.18,.06),(.46,2.18,.82,1.78,.06)])
for i in range(9): t(0xE926+i if i<4 else 0xEE90+i-4,(str(i+1),dict(box=(-1,1),x=0,w=1.1)))
# note names in the heads
SOL=['Do','Re','Mi','Fa','So','La','Ti','Si']; S2=['Di','Ri','Ra','Me','Fi','Se','Li','Le','Te']; NN=['A♭','A','A♯','B♭','B','B♯','C♭','C','C♯','D♭','D','D♯','E♭','E','E♯','F♭','F','F♯','G♭','G','G♯','H','H♯']
for c0,names in((0xE150,SOL),(0xE168,NN),(0xEEE0,S2)):
    n=len(names)
    for j,(fr,mid) in enumerate(((0xE150,.97),(0xE158,.72),(0xE1AF,.715))):
        for i,s in enumerate(names): t(c0+j*n+i,(s,dict(box=(-.30,.30) if len(s)<2 or s[0] in 'ABCDEFGH' and '♭♯'.find(s[1])>=0 else (-.27,.29),mid=mid,w=.95,maxw=.98 if j<2 else 1.02)),f=(fr,'ring' if j<2 else 'fill'),cut=j==2)
# words on the pictures of instruments, tablature
t(0xE06D,('T',dict(box=(1.14,2.98),mid=.82)),('A',dict(box=(-.92,.92),mid=.82)),('B',dict(box=(-2.98,-1.14),mid=.82)))
t(0xE06E,('T',dict(box=(.76,1.98),mid=.55)),('A',dict(box=(-.61,.61),mid=.55)),('B',dict(box=(-1.98,-.76),mid=.55)))
for c,s,lo,hi,mid,mw in((0xE6A0,'Glsp',.66,2.44,2.36,3.7),(0xE6A1,'Xyl',.55,2.42,2.2,3.0),(0xE6A2,'T Xyl',.60,2.36,2.25,4.0),(0xE6A3,'B Xyl',.60,2.36,2.25,4.0),(0xE6A4,'Xyl',.28,2.05,2.2,3.0),(0xE6A5,'T Xyl',.30,2.0,2.3,3.9),(0xE6A6,'Mar',.86,2.24,2.27,3.4),(0xE6A7,'Vib',.84,2.33,2.27,2.9),(0xE6A8,'Mt',.84,2.22,1.8,2.5),(0xE6AF,'SD',.72,2.30,2.12,2.6),(0xE6B0,'Cel',.80,2.24,1.72,2.5),(0xE6B2,'Tb',.80,2.24,1.6,2.2)): t(c,*([(s,dict(box=(lo,hi),mid=mid,maxw=mw))] if ' ' not in s else [(s[0],dict(box=(lo+.44,hi),mid=.80,maxw=1.15)),(s[2:],dict(box=(lo,hi),mid=2.95,maxw=2.75))]),f=(c,'ring'))
for c,s,mid in((0xE6AA,'G',1.0),(0xE6AB,'X',.9),(0xE6AC,'M',1.07),(0xE6AD,'V',.88)): t(c,(s,dict(box=(0,2.22),mid=mid,maxw=2.1)),f=(c,'ring'))
